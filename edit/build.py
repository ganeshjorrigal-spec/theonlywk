"""Cut list -> HyperFrames index.html for "Kutte Ka Birthday" v4 (Gemini v3 review blueprint).
Each video: (id, file, T_start, src_in, src_out, volume or None=muted, scale, origin, extra_css)
"""
V = [
    ("s01",   "S01_v4m.mp4",    0.00, 0.60, 3.10, 1.76, 1.15, "20% 0%", ""),   # red apple logos inpainted
    ("s01i",  "S01i_cid2.mp4",  2.50, 0.00, 4.70, None, 1.25, "0% 0%", ""),
    ("shA",   "ShotA.mp4",      7.20, 2.15, 3.95, 1.30, 1.25, "45% 0%", ""),   # punch hides Veo's burned-in subtitle
    ("runA1", "RunA_v2.mp4",    9.00, 0.55, 3.00, 1.06, 1.15, "20% 0%", ""),
    ("runA2", "RunA_v2.mp4",   11.45, 4.62, 6.55, 0.48, 1.60, "72% 30%", ""),
    ("s05",   "S05_v2.mp4",    13.38, 3.40, 4.70, None, 1.15, "20% 0%", ""),
    ("runB",  "RunB1_v2.mp4",  14.68, 2.15, 5.47, None, 1.15, "50% 0%", ""),   # audio via RunB1_v2_audio.wav
    ("shB",   "ShotB.mp4",     18.00, 2.11, 3.41, None, 1.15, "20% 0%", ""),   # audio via ShotB_audio.wav (L-cut)
    ("s10",   "S10_fast.mp4",  19.30, 0.00, 3.17, None, 1.12, "50% 50%", ""),
    ("s12a",  "RunC.mp4",      22.47, 1.00, 2.90, None, 1.12, "50% 50%", ""),
    ("s12b",  "S12b.mp4",      24.37, 1.60, 3.00, None, 1.12, "50% 50%", ""),
    ("s12c",  "RunC.mp4",      25.77, 4.60, 5.90, None, 1.12, "50% 50%", ""),
    ("shC",   "ShotC_m.mp4",   27.07, 0.10, 2.65, 1.10, 1.15, "20% 0%", ""),   # laptop logo removed
    ("shD",   "ShotD_m.mp4",   29.62, 0.10, 4.03, 1.10, 1.32, "85% 25%", ""),  # tighter on Sunny so the join reads as a cut-in
    ("s18",   "S18.mp4",       33.80, 1.00, 4.30, None, 1.12, "50% 50%", ""),
    ("shE",   "ShotE.mp4",     37.10, 1.05, 3.75, 1.20, 1.15, "20% 0%", ""),
]
END_T = 39.80
TOTAL = 48.10
OFFB = 15.89   # ShotB audio offset: "Tension mat le" (src 1.11) lands at T17.00, over Varun's slump
# (id, file, T_start, src_in, duration, volume, fade_in, fade_out)
A = [
    ("dheeraj1", "v4_dheeraj_line1_phone.wav",  2.15, 0.0, 4.91, 1.0, 0, 0.1),   # J-cut: "Bro" lands 0.2s before the phone shot
    ("runBa",    "RunB1_v2_audio.wav",         14.68, 2.15, 2.40, 0.84, 0, 0.15),
    ("acsfx",    "v4_sfx_ac_clunk.mp3",        13.98, 0.0, 1.60, 0.75, 0, 0.4),
    ("shehnai",  "S06_music_shehnai_sting.mp3",14.75, 0.0, 2.25, 0.22, 0, 0.0),   # hard stop on Sunny's first word
    ("shBa",     "ShotB_audio.wav",            16.89, 1.00, 2.20, 1.45, 0.05, 0.15),
    ("g1",       "S09_music_groove.mp3",       19.09, 0.0, 3.21, 0.32, 0.05, 0.0),  # groove only on the timelapse
    ("click",    "v4_sfx_click_chime.mp3",     22.22, 0.0, 1.00, 0.70, 0, 0.1),
    ("paris",    "v4_music_paris_B.mp3",       22.47, 2.0, 4.60, 0.50, 0, 0.12),
    ("spray",    "spray.wav",                  24.45, 0.0, 1.30, 0.80, 0, 0.3),
    ("g2",       "S09_music_groove.mp3",       30.60, 4.0, 2.80, 0.06, 0.4, 0.15),  # low bed under the brand line
    ("ring",     "S17_sfx_phone_ring.mp3",     33.40, 0.0, 0.90, 0.22, 0, 0.3),
    ("dheeraj17","v4_dheeraj_line17_phone.wav",33.60, 0.0, 3.32, 1.0, 0, 0.1),
    ("bark",     "bark.wav",                   36.95, 0.0, 0.50, 0.80, 0, 0.05),
    ("hangup",   "v4_sfx_hangup.mp3",          39.10, 0.0, 0.55, 0.30, 0, 0.15),
    ("vo",       "v4_vo_endcard.mp3",          40.00, 0.0, 7.08, 1.0, 0, 0.1),
    ("g3",       "S09_music_groove.mp3",       END_T, 6.0, 7.30, 0.15, 0.4, 0.0),
    ("g4",       "S09_music_groove.mp3",       END_T + 7.30, 13.3, TOTAL - END_T - 7.30, 0.26, 0.0, 0.8),
]

import overlays as OV
def f(x): return f"{x:.3f}".rstrip("0").rstrip(".")

vids = []
for (i, fn, t, a, b, vol, sc, org, css) in V:
    aud = f'data-has-audio="true" data-volume="{f(vol)}"' if vol else "muted"
    vids.append(
        f'<video id="{i}" class="clip shot" src="assets/{fn}" data-start="{f(t)}" data-duration="{f(b-a)}" '
        f'data-media-start="{f(a)}" {aud} playsinline style="transform:scale({sc});transform-origin:{org};{css}"></video>')
auds = []
for (i, fn, t, a, d, vol, fi, fo) in A:
    extra = (f' data-fade-in="{f(fi)}"' if fi else "") + (f' data-fade-out="{f(fo)}"' if fo else "")
    auds.append(f'<audio id="{i}" src="assets/{fn}" data-start="{f(t)}" data-duration="{f(d)}" data-media-start="{f(a)}" data-volume="{f(vol)}"{extra}></audio>')

html = f"""<!doctype html>
<html lang="en" data-resolution="landscape">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<script src="node_modules/gsap/dist/gsap.min.js"></script>
<style>
@font-face {{ font-family: "DM Sans"; src: url("assets/DMSans.ttf"); font-weight: 100 1000; }}
@font-face {{ font-family: "Cardo"; src: url("assets/Cardo.ttf"); }}
:root {{ --ground:#000; --card:#F5F3EE; --ink:#141414; --muted:#5b5b5b; --accent:#C8641E; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:1920px; height:1080px; overflow:hidden; background:var(--ground); }}
#root {{ position:relative; width:1920px; height:1080px; overflow:hidden; font-family:"DM Sans", sans-serif; }}
.shot {{ position:absolute; inset:0; width:100%; height:100%; object-fit:cover; }}
#saanjh {{ position:absolute; left:70px; top:490px; text-align:left; color:#F3D9A4; font-family:"Cardo",serif; font-size:62px; letter-spacing:0.25em; text-shadow:0 2px 18px rgba(0,0,0,0.6); }}
#endcard {{ position:absolute; inset:0; background:var(--card); display:flex; flex-direction:column; align-items:center; justify-content:center; gap:34px; }}
#logo {{ width:1150px; mix-blend-mode:multiply; }}
#prod {{ font-size:92px; font-weight:750; color:var(--ink); letter-spacing:-0.02em; }}
#facts {{ font-size:44px; font-weight:450; color:var(--muted); }}
#facts b {{ color:var(--accent); font-weight:700; }}
#url {{ font-size:38px; font-weight:600; color:var(--ink); border-top:2px solid #d8d4cc; padding-top:22px; }}
#flash {{ position:absolute; inset:0; background:#FFD27A; opacity:0.85; mix-blend-mode:screen; }}
#fadeblack {{ position:absolute; inset:0; background:#000; opacity:0; }}
{OV.CSS}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{f(TOTAL)}" data-width="1920" data-height="1080" data-fps="24">
{chr(10).join(vids)}
<div id="saanjh" class="clip" data-start="24.55" data-duration="1.22">SAANJH</div>
<div id="flash" class="clip" data-start="22.47" data-duration="0.09"></div>
{OV.html()}
<div id="endcard" class="clip" data-start="{f(END_T)}" data-duration="{f(TOTAL-END_T)}">
  <img id="logo" src="assets/logo.png" alt="The Only Workshop" />
  <div id="prod">AI Ad Creation Live</div>
  <div id="facts">Har Sunday &middot; Live on Zoom &middot; <b>Rs 499 se</b> &middot; No design skills needed</div>
  <div id="url">go.theonlyworkshop.com/school</div>
</div>
<div id="fadeblack" class="clip" data-start="{f(TOTAL-0.6)}" data-duration="0.6"></div>
{chr(10).join(auds)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
tl.fromTo("#s01i", {{ scale: 1.25 }}, {{ scale: 1.34, duration: 4.70, ease: "none" }}, 2.50);
tl.fromTo("#saanjh", {{ opacity: 0, scale: 1.06 }}, {{ opacity: 1, scale: 1, duration: 0.6, ease: "power2.out" }}, 24.55);
tl.fromTo("#logo", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, {f(END_T+0.05)});
tl.fromTo("#prod", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, {f(END_T+0.35)});
tl.fromTo("#facts", {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, {f(END_T+0.75)});
tl.fromTo("#url", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, {f(END_T+1.15)});
tl.fromTo("#fadeblack", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6, ease: "none" }}, {f(TOTAL-0.6)});
{OV.JS}
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
"""
open("/home/claude/ed/hf/film/index.html", "w").write(html)
print("ok", len(V), "shots", len(A), "audio")
