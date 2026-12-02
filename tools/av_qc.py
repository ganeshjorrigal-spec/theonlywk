"""Multi-track QC for a generated clip: picture, sound and time together.

Usage: python3 -I av_qc.py CLIP.mp4 OUT_DIR
Outputs in OUT_DIR: <name>_sheet.jpg (frames at 6 fps with timestamps),
<name>_timeline.png (speech activity, loudness, mouth motion on one time axis),
<name>_qc.json (speech segments, pauses, lip-sync offset estimate).
"""
import json, os, subprocess, sys, wave
import numpy as np, cv2, webrtcvad

clip, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
name = os.path.splitext(os.path.basename(clip))[0]

# 1. Contact sheet: 6 fps, timestamp burned in, 8 columns
sheet = os.path.join(out, f"{name}_sheet.jpg")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", clip, "-vf",
    "fps=6,scale=320:-1,drawtext=text='%{pts\\:hms}':x=5:y=5:fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=8x6",
    "-frames:v", "1", sheet], check=True)

# 2. Audio: 16 kHz mono, voice activity in 30 ms frames, loudness envelope
wav = os.path.join(out, f"{name}.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", clip, "-ac", "1", "-ar", "16000", wav], check=True)
with wave.open(wav) as w:
    pcm = w.readframes(w.getnframes())
x = np.frombuffer(pcm, np.int16).astype(np.float32)
vad = webrtcvad.Vad(3)
fl = 480  # 30 ms
n = len(x) // fl
speech = np.array([vad.is_speech(pcm[i*fl*2:(i+1)*fl*2], 16000) for i in range(n)])
rms = np.array([np.sqrt(np.mean(x[i*fl:(i+1)*fl]**2)) for i in range(n)])
t_a = np.arange(n) * 0.03
# smooth speech flags (fill gaps < 150 ms, drop blips < 120 ms)
def runs(flags):
    r, s = [], None
    for i, f in enumerate(flags):
        if f and s is None: s = i
        if not f and s is not None: r.append([s, i]); s = None
    if s is not None: r.append([s, len(flags)])
    return r
segs = runs(speech)
merged = []
for a, b in segs:
    if merged and a - merged[-1][1] <= 5: merged[-1][1] = b
    else: merged.append([a, b])
merged = [[a*0.03, b*0.03] for a, b in merged if (b-a) >= 4]
pauses = [[round(merged[i][1], 2), round(merged[i+1][0], 2), round(merged[i+1][0]-merged[i][1], 2)] for i in range(len(merged)-1)]

# 3. Mouth motion: largest face per frame, lower third crop, frame difference
cap = cv2.VideoCapture(clip)
fps = cap.get(cv2.CAP_PROP_FPS)
face_det = cv2.CascadeClassifier(os.environ.get("HAAR_FACE", os.path.join(os.path.dirname(os.path.abspath(__file__)), "haar_face.xml")))
prev, motion, box = None, [], None
while True:
    ok, fr = cap.read()
    if not ok: break
    g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
    faces = face_det.detectMultiScale(g, 1.2, 5, minSize=(60, 60))
    if len(faces): box = max(faces, key=lambda f: f[2]*f[3])
    if box is None: motion.append(np.nan); prev = None; continue
    fx, fy, fw, fh = box
    m = cv2.resize(g[fy+int(fh*0.62):fy+fh, fx+int(fw*0.2):fx+int(fw*0.8)], (96, 48))
    motion.append(np.nan if prev is None else float(np.mean(np.abs(m.astype(float)-prev))))
    prev = m.astype(float)
motion = np.array(motion)
t_v = np.arange(len(motion)) / fps

# 4. Lip-sync offset: correlate mouth motion with loudness over -0.6..+0.6 s lags
env = np.interp(t_v, t_a, rms)
mv = np.nan_to_num(motion - np.nanmean(motion))
ev = env - env.mean()
best, lags = None, []
for lag in range(-int(0.6*fps), int(0.6*fps)+1):
    a, b = (mv[lag:], ev[:len(ev)-lag]) if lag >= 0 else (mv[:lag], ev[-lag:])
    if len(a) > 10 and np.std(a) > 0 and np.std(b) > 0:
        c = float(np.corrcoef(a, b)[0, 1]); lags.append((lag/fps, c))
if lags: best = max(lags, key=lambda z: z[1])

# 5. Timeline plot
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(3, 1, figsize=(10, 4.5), sharex=True)
ax[0].fill_between(t_a, speech.astype(int), step="post", color="tab:green"); ax[0].set_ylabel("speech")
for a, b in merged: ax[0].axvspan(a, b, color="tab:green", alpha=0.2)
ax[1].plot(t_a, rms, color="tab:blue"); ax[1].set_ylabel("loudness")
ax[2].plot(t_v, motion, color="tab:red"); ax[2].set_ylabel("mouth motion")
ax[2].set_xlabel("seconds"); ax[2].set_xticks(np.arange(0, t_v[-1]+0.5, 0.5))
for a in ax: a.grid(alpha=0.3)
fig.suptitle(name); fig.tight_layout()
fig.savefig(os.path.join(out, f"{name}_timeline.png"), dpi=90)

rep = {"clip": name, "duration_s": round(len(x)/16000, 2),
       "speech_segments_s": [[round(a, 2), round(b, 2)] for a, b in merged],
       "first_word_s": round(merged[0][0], 2) if merged else None,
       "last_word_s": round(merged[-1][1], 2) if merged else None,
       "pauses_s": pauses,
       "face_found_frames_pct": round(100*np.mean(~np.isnan(motion)), 1),
       "lipsync_best_lag_s": round(best[0], 3) if best else None,
       "lipsync_corr": round(best[1], 2) if best else None}
json.dump(rep, open(os.path.join(out, f"{name}_qc.json"), "w"), indent=1)
print(json.dumps(rep))
