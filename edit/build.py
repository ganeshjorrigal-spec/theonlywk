"""Cut list -> HyperFrames index.html for "Kutte Ka Birthday" v1.
Each video: (id, file, T_start, src_in, src_out, volume or None=muted, scale, origin, extra_css)
"""
V = [
    ("s01",   "S01.mp4",        0.00, 0.60, 4.20, 1.15, 1.12, "50% 50%", ""),
    ("s01i",  "S01i_cid.mp4",   3.60, 0.20, 3.55, None, 1.25, "0% 0%", ""),   # baked caller-ID, src offset into the 0.8s-start bake
    ("s02",   "S02.mp4",        6.95, 0.00, 2.40, 0.94, 1.12, "50% 50%", ""),
    ("runA",  "RunA.mp4",       9.35, 0.70, 5.70, 1.17, 1.12, "50% 50%", ""),
    ("s05",   "S05.mp4",       14.35, 4.30, 6.30, None, 1.12, "50% 50%", "filter:saturate(0.72) brightness(1.03);"),
    ("s06",   "RunB1.mp4",     16.35, 0.00, 3.60, 1.29, 1.12, "50% 50%", ""),
    ("s07",   "RunB2.mp4",     19.95, 0.20, 1.40, 0.90, 1.20, "50% 50%", ""),
    ("s08",   "RunB1.mp4",     21.15, 3.60, 5.80, None, 1.12, "50% 50%", ""),
    ("s09",   "S09.mp4",       23.35, 3.80, 6.40, None, 1.12, "50% 50%", ""),
    ("s10",   "S10_fast.mp4",  26.00, 0.00, 3.17, None, 1.12, "50% 50%", ""),
    ("s12a",  "RunC.mp4",      29.17, 1.00, 3.20, None, 1.12, "50% 50%", ""),
    ("s12b",  "S12b.mp4",      31.37, 1.60, 3.20, None, 1.12, "50% 50%", ""),
    ("s12c",  "RunC.mp4",      32.97, 4.60, 6.40, None, 1.12, "50% 50%", ""),
    ("runD",  "RunD.mp4",      34.77, 0.00, 5.60, 0.97, 1.12, "50% 50%", ""),
    ("runE",  "RunE.mp4",      40.37, 0.20, 6.60, 1.05, 1.25, "50% 0%", ""),
    ("s17",   "RunF.mp4",      46.77, 1.80, 3.40, None, 1.27, "50% 0%", ""),
    ("s18",   "S18.mp4",       48.37, 1.00, 3.40, None, 1.12, "50% 50%", ""),
    ("s19",   "RunF.mp4",      50.77, 5.90, 7.60, 2.34, 1.27, "50% 0%", ""),
]
END_T = 52.47
TOTAL = 59.20
G0 = 24.49  # groove drop on "Main hoon na"
# (id, file, T_start, src_in, duration, volume, fade_in, fade_out)
A = [
    ("dheeraj1", "S01_dheeraj_line1_phone.wav", 1.95, 0.0, 5.60, 1.0, 0, 0.1),
    ("acsfx",    "S05_sfx_ac_shutdown.mp3",     14.45, 0.0, 1.90, 0.70, 0, 0.3),
    ("shehnai",  "S06_music_shehnai_sting.mp3", 16.45, 0.0, 3.50, 0.25, 0, 0.0),
    ("crunch",   "S07_sfx_chip_crunch.mp3",     19.90, 0.0, 0.80, 0.90, 0, 0.1),
    ("s08aud",   "S08_audio.wav",               21.15, 0.0, 1.20, 1.29, 0, 0.15),
    ("s09aud",   "S09_audio.wav",               22.35, 2.75, 3.65, 1.55, 0, 0.2),
    ("g1", "S09_music_groove.mp3", G0,    0.0,          26.00 - G0, 0.16, 0.05, 0),
    ("g2", "S09_music_groove.mp3", 26.00, 26.00 - G0,   34.77 - 26.00, 0.30, 0, 0),
    ("g3", "S09_music_groove.mp3", 34.77, 34.77 - G0,   END_T - 34.77, 0.11, 0, 0.3),
    ("g4", "S09_music_groove.mp3", END_T, 6.0,          TOTAL - END_T, 0.17, 0.4, 1.2),
    ("chime",    "chime.wav",                   29.05, 0.0, 0.65, 0.60, 0, 0.1),
    ("spray",    "spray.wav",                   31.50, 0.0, 1.60, 0.80, 0, 0.3),
    ("ring",     "S17_sfx_phone_ring.mp3",      46.72, 0.0, 1.00, 0.20, 0, 0.3),
    ("dheeraj17","S17_dheeraj_line17_phone.wav",47.45, 0.0, 3.12, 1.0, 0, 0.1),
    ("bark",     "bark.wav",                    50.30, 0.0, 0.50, 0.80, 0, 0.05),
    ("vo",       "vo_tight.wav",                52.75, 0.0, 5.89, 1.0, 0, 0.1),
]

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
#fadeblack {{ position:absolute; inset:0; background:#000; opacity:0; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{f(TOTAL)}" data-width="1920" data-height="1080" data-fps="24">
{chr(10).join(vids)}
<div id="saanjh" class="clip" data-start="31.6" data-duration="1.37">SAANJH</div>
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
tl.fromTo("#s01i", {{ scale: 1.25 }}, {{ scale: 1.33, duration: 3.35, ease: "none" }}, 3.60);
tl.fromTo("#saanjh", {{ opacity: 0, scale: 1.06 }}, {{ opacity: 1, scale: 1, duration: 0.6, ease: "power2.out" }}, 31.6);
tl.fromTo("#logo", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, {f(END_T+0.05)});
tl.fromTo("#prod", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, {f(END_T+0.35)});
tl.fromTo("#facts", {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, {f(END_T+0.75)});
tl.fromTo("#url", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, {f(END_T+1.15)});
tl.fromTo("#fadeblack", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6, ease: "none" }}, {f(TOTAL-0.6)});
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
"""
open("/home/claude/ed/hf/film/index.html", "w").write(html)
print("ok", len(V), "shots", len(A), "audio")
