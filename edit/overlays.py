"""Overlay layer for v3: Hinglish subtitles + sticker moments. Imported by build.py."""

SUBS = [
    (0.15, 2.40, 'Dheeraj sir, set ready hai!'),
    (2.55, 3.35, 'Bro…'),
    (3.37, 4.85, 'aaj shoot cancel kar de…'),
    (5.10, 7.85, 'meri bua ke bete ke kutte ka <b>birthday</b> hai.'),
    (8.15, 9.50, '<b>Kutte</b> ka birthday?'),
    (10.70, 13.05, 'Sir, ring light ke <b>pandrah hazaar</b> extra lagenge.'),
    (13.40, 15.25, 'Do baje ke baad <b>AC bund!</b>'),
    (17.80, 19.30, 'Bhagwan utha le mujhe…'),
    (20.05, 22.25, 'is se achha <b>Data Entry</b> ka job kar leta!'),
    (22.30, 23.40, 'Bhai, kya hua?'),
    (24.45, 25.60, 'Tension kyun le raha hai?'),
    (26.40, 27.90, 'Main hoon na.'),
    (36.90, 38.10, 'Bina actor ke <b>Paris?!</b>'),
    (38.15, 40.40, 'Actor birthday pe gaya, ad Paris gaya.'),
    (41.25, 43.20, 'Bhai tu kaunsa <b>kaala jaadu</b> seekh ke aaya hai?'),
    (43.95, 44.95, 'Kaala jaadu nahi.'),
    (45.45, 46.40, '<b>The Only Workshop.</b>'),
    (47.20, 48.50, 'AI Ad Creation. Sunday ko.'),
    (49.25, 51.35, 'Bro… birthday ho gaya…'),
    (51.55, 52.40, 'aa jaun?'),
    (52.75, 54.20, 'Rehne de. <b>Kutte ko wish kar dena.</b>'),
]

CSS = """
@font-face { font-family: "Anton"; src: url("assets/Anton.ttf"); }
.sub { position:absolute; left:0; right:0; bottom:58px; text-align:center; pointer-events:none; }
.sub span { font-family:"DM Sans",sans-serif; font-size:50px; font-weight:800; color:#fff; line-height:1.2;
  -webkit-text-stroke:7px #000; paint-order:stroke fill; letter-spacing:0.01em; word-spacing:0.16em; }
.sub b { color:#FFD23F; font-weight:800; }
.ov { position:absolute; inset:0; pointer-events:none; }
.stk { position:absolute; transform-origin:50% 50%; }
.pill { position:absolute; font-family:"Anton",sans-serif; font-size:52px; color:#111; background:#fff;
  padding:6px 24px 10px; border-radius:18px; box-shadow:0 8px 18px rgba(0,0,0,0.28); white-space:nowrap; letter-spacing:0.02em; }
.pill.y { background:#FFD23F; }
.pill.r { background:#E63946; color:#fff; }
/* Excel daydream */
#dream .cloud { position:absolute; left:1190px; top:36px; width:690px; height:410px; background:#fff; border-radius:70px;
  box-shadow:0 14px 34px rgba(0,0,0,0.28); overflow:hidden; }
#dream .dot { position:absolute; background:#fff; border-radius:50%; box-shadow:0 8px 18px rgba(0,0,0,0.22); }
#dream .bar { height:62px; background:#1D6F42; color:#fff; font-family:"DM Sans"; font-weight:700; font-size:28px;
  display:flex; align-items:center; padding:0 34px; gap:14px; }
#dream table { border-collapse:collapse; margin:22px 34px; width:622px; font-family:"DM Sans"; font-size:27px; color:#222; }
#dream th { background:#E8F1EC; font-weight:700; text-align:left; padding:9px 14px; border:2px solid #cfdcd4; }
#dream td { padding:9px 14px; border:2px solid #dfe6e2; height:30px; }
#dream td span { display:inline-block; }
/* thermometer */
#thermo .tube { position:absolute; left:1650px; top:520px; width:78px; height:330px; background:#fff; border:7px solid #222;
  border-radius:40px; overflow:hidden; }
#thermo .fill { position:absolute; left:0; right:0; bottom:0; height:22%; background:#E63946; }
#thermo .bulb { position:absolute; left:1620px; top:808px; width:140px; height:140px; border-radius:50%; background:#E63946; border:7px solid #222; }
"""

def html():
    subs = "\n".join(
        f'<div class="clip sub" data-start="{a:.2f}" data-duration="{b-a:.2f}"><span>{t}</span></div>' for a, b, t in SUBS)
    chain = """
<div id="chain" class="clip ov" data-start="5.12" data-duration="2.73">
  <img id="c_bua" class="stk" src="assets/st/bua.png" style="left:90px;top:70px;width:210px">
  <div id="l_bua" class="pill" style="left:310px;top:140px">Bua</div>
  <img id="c_beta" class="stk" src="assets/st/beta.png" style="left:90px;top:320px;width:210px">
  <div id="l_beta" class="pill" style="left:310px;top:390px">&#8627; unka beta</div>
  <img id="c_kutta" class="stk" src="assets/st/kutta.png" style="left:90px;top:570px;width:210px">
  <div id="l_kutta" class="pill" style="left:310px;top:640px">&#8627; bete ka kutta</div>
  <img id="c_cake" class="stk" src="assets/st/cake.png" style="left:1470px;top:60px;width:300px">
  <img id="c_pop" class="stk" src="assets/st/popper.png" style="left:1700px;top:20px;width:170px">
  <div id="l_cake" class="pill y" style="left:1415px;top:380px;font-size:64px">ka BIRTHDAY!!</div>
</div>"""
    tag = """
<div id="tagov" class="clip ov" data-start="11.70" data-duration="1.40">
  <div id="tag" class="pill r" style="left:820px;top:120px;font-size:84px;transform-origin:10% 50%">+&#8377;15,000</div>
</div>"""
    thermo = """
<div id="thermo" class="clip ov" data-start="15.45" data-duration="2.35">
  <div class="tube"><div class="fill"></div></div>
  <div class="bulb"></div>
  <div id="temp" class="pill" style="left:1360px;top:560px;font-size:70px">24&deg;C</div>
  <img id="hot" class="stk" src="assets/st/hot.png" style="left:1380px;top:700px;width:200px">
</div>"""
    rows = [("Ramesh", "98201 xxxxx", "&#8377;500"), ("Suresh", "98692 xxxxx", "&#8377;750"), ("Mahesh", "99300 xxxxx", "&#8377;420")]
    trs = "".join(
        "<tr>" + "".join(f'<td><span class="cell r{i}">{c}</span></td>' for c in r) + "</tr>" for i, r in enumerate(rows))
    dream = f"""
<div id="dream" class="clip ov" data-start="20.15" data-duration="2.10">
  <div class="dot d1" style="left:1085px;top:330px;width:34px;height:34px"></div>
  <div class="dot d2" style="left:1120px;top:270px;width:52px;height:52px"></div>
  <div class="dot d3" style="left:1160px;top:200px;width:72px;height:72px"></div>
  <div class="cloud">
    <div class="bar">&#9638; data_entry_job.xlsx</div>
    <table><tr><th>Naam</th><th>Phone</th><th>Amount</th></tr>{trs}</table>
  </div>
  <img id="d_chai" class="stk" src="assets/st/chai.png" style="left:1150px;top:330px;width:150px">
  <img id="d_relief" class="stk" src="assets/st/relief.png" style="left:1760px;top:0px;width:140px">
  <div id="d_ac" class="pill" style="left:1600px;top:400px;font-size:40px">AC chalu &#10052;</div>
</div>"""
    later = """
<div id="later" class="clip ov" data-start="28.15" data-duration="2.80">
  <img id="clk" class="stk" src="assets/st/clock.png" style="left:60px;top:50px;width:170px">
  <div id="l_later" class="pill" style="left:240px;top:95px;font-size:60px">6 ghante baad&hellip;</div>
</div>"""
    return subs + chain + tag + thermo + dream + later

JS = """
const pop=(s,t,d=0.35)=>tl.fromTo(s,{scale:0,rotation:-14,opacity:0},{scale:1,rotation:0,opacity:1,duration:d,ease:"back.out(2.4)"},t);
const slide=(s,t)=>tl.fromTo(s,{x:-30,opacity:0},{x:0,opacity:1,duration:0.25,ease:"power3.out"},t);
// Bua chain, on Dheeraj's words
pop("#c_bua",5.18); slide("#l_bua",5.30);
pop("#c_beta",5.68); slide("#l_beta",5.80);
pop("#c_kutta",6.18); slide("#l_kutta",6.30);
pop("#c_cake",6.95,0.45); pop("#c_pop",7.05); pop("#l_cake",7.10);
tl.to("#c_pop",{rotation:14,duration:0.15,yoyo:true,repeat:3,ease:"sine.inOut"},7.45);
// price tag swing
pop("#tag",11.72,0.4);
tl.to("#tag",{rotation:-7,duration:0.18,yoyo:true,repeat:3,ease:"sine.inOut"},12.15);
// thermometer
pop("#thermo .tube",15.50); pop("#thermo .bulb",15.50); pop("#temp",15.62);
tl.fromTo("#thermo .fill",{height:"22%"},{height:"94%",duration:1.2,ease:"power1.in"},16.45);
const T={v:24}; const tempEl=document.querySelector("#temp");
tl.fromTo(T,{v:24},{v:41,duration:1.2,ease:"power1.in",onUpdate:()=>{tempEl.innerHTML=Math.round(T.v)+"&deg;C";}},16.45);
pop("#hot",17.25);
// Excel daydream
pop("#dream .d1",20.17,0.2); pop("#dream .d2",20.24,0.2); pop("#dream .d3",20.31,0.2);
tl.fromTo("#dream .cloud",{scale:0.2,opacity:0,transformOrigin:"0% 60%"},{scale:1,opacity:1,duration:0.4,ease:"back.out(1.8)"},20.36);
tl.fromTo("#dream .cell",{opacity:0,x:-10},{opacity:1,x:0,duration:0.12,stagger:0.09,ease:"none"},20.80);
pop("#d_chai",21.15); pop("#d_relief",21.35); pop("#d_ac",21.55);
// time-skip label
pop("#clk",28.20); slide("#l_later",28.35);
tl.to("#clk",{rotation:12,duration:0.12,yoyo:true,repeat:5,ease:"sine.inOut"},28.6);
"""
