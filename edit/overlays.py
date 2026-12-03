"""Overlay layer for v3: Hinglish subtitles + sticker moments. Imported by build.py."""

SUBS = [
    (0.15, 2.30, 'Dheeraj sir, set ready hai!'),
    (2.32, 3.10, 'Bro…'),
    (3.20, 4.35, 'shoot <b>cancel</b>.'),
    (4.50, 7.15, 'Meri bua ke bete ke kutte ka <b>birthday</b> hai.'),
    (7.45, 8.95, '<b>Kutte</b> ka… birthday?'),
    (9.18, 11.45, 'Sir, ring light ke <b>pandrah hazaar</b> extra lagenge.'),
    (11.55, 13.30, 'Do baje ke baad <b>AC band hoga!</b>'),
    (14.75, 16.95, 'Is se achha <b>Data Entry</b> ka job kar leta!'),
    (17.00, 18.10, 'Tension mat le.'),
    (18.25, 19.25, 'Main hoon na.'),
    (27.20, 28.05, 'Ek raat mein… <b>Paris?!</b>'),
    (28.15, 28.65, 'Haan.'),
    (28.75, 29.60, 'Kaunsa <b>kaala jaadu</b> hai yeh?'),
    (29.75, 31.40, 'Kaala jaadu nahi. <b>The Only Workshop.</b>'),
    (31.45, 33.50, 'AI Ad Creation, har <b>Sunday</b> live.'),
    (34.15, 35.90, 'Bro… <b>cake cut gaya.</b>'),
    (36.10, 36.95, 'Aa jaun?'),
    (37.33, 39.10, 'Rehne de. <b>Kutte ko wish kar dena.</b>'),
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
<div id="chain" class="clip ov" data-start="4.80" data-duration="2.40">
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
<div id="tagov" class="clip ov" data-start="10.15" data-duration="1.30">
  <div id="tag" class="pill r" style="left:820px;top:120px;font-size:84px;transform-origin:10% 50%">+&#8377;15,000</div>
</div>"""
    thermo = """
<div id="thermo" class="clip ov" data-start="13.38" data-duration="1.30">
  <div class="tube"><div class="fill"></div></div>
  <div class="bulb"></div>
  <div id="temp" class="pill" style="left:1360px;top:560px;font-size:70px">24&deg;C</div>
  <img id="hot" class="stk" src="assets/st/hot.png" style="left:1380px;top:700px;width:200px">
</div>"""
    rows = [("Ramesh", "98201 xxxxx", "&#8377;500"), ("Suresh", "98692 xxxxx", "&#8377;750"), ("Mahesh", "99300 xxxxx", "&#8377;420")]
    trs = "".join(
        "<tr>" + "".join(f'<td><span class="cell r{i}">{c}</span></td>' for c in r) + "</tr>" for i, r in enumerate(rows))
    dream = f"""
<div id="dream" class="clip ov" data-start="14.90" data-duration="2.10">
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
<div id="later" class="clip ov" data-start="19.35" data-duration="2.80">
  <img id="clk" class="stk" src="assets/st/clock.png" style="left:60px;top:50px;width:170px">
  <div id="l_later" class="pill" style="left:240px;top:95px;font-size:60px">6 ghante baad&hellip;</div>
</div>"""
    return subs + chain + tag + thermo + dream + later

JS = """
const pop=(s,t,d=0.35)=>tl.fromTo(s,{scale:0,rotation:-14,opacity:0},{scale:1,rotation:0,opacity:1,duration:d,ease:"back.out(2.4)"},t);
const slide=(s,t)=>tl.fromTo(s,{x:-30,opacity:0},{x:0,opacity:1,duration:0.25,ease:"power3.out"},t);
// Bua chain, on Dheeraj's v4 word timings
pop("#c_bua",4.85); slide("#l_bua",4.97);
pop("#c_beta",5.33); slide("#l_beta",5.45);
pop("#c_kutta",5.89); slide("#l_kutta",6.01);
pop("#c_cake",6.42,0.40); pop("#c_pop",6.52); pop("#l_cake",6.57);
tl.to("#c_pop",{rotation:14,duration:0.12,yoyo:true,repeat:3,ease:"sine.inOut"},6.85);
// price tag swing
pop("#tag",10.20,0.35);
tl.to("#tag",{rotation:-7,duration:0.16,yoyo:true,repeat:3,ease:"sine.inOut"},10.60);
// thermometer, compressed into the 1.3s AC beat
pop("#thermo .tube",13.40,0.25); pop("#thermo .bulb",13.40,0.25); pop("#temp",13.48,0.25);
tl.fromTo("#thermo .fill",{height:"22%"},{height:"94%",duration:0.75,ease:"power1.in"},13.75);
const T={v:24}; const tempEl=document.querySelector("#temp");
tl.fromTo(T,{v:24},{v:41,duration:0.75,ease:"power1.in",onUpdate:()=>{tempEl.innerHTML=Math.round(T.v)+"&deg;C";}},13.75);
pop("#hot",14.35,0.25);
// Excel daydream
pop("#dream .d1",14.92,0.2); pop("#dream .d2",14.99,0.2); pop("#dream .d3",15.06,0.2);
tl.fromTo("#dream .cloud",{scale:0.2,opacity:0,transformOrigin:"0% 60%"},{scale:1,opacity:1,duration:0.35,ease:"back.out(1.8)"},15.11);
tl.fromTo("#dream .cell",{opacity:0,x:-10},{opacity:1,x:0,duration:0.1,stagger:0.07,ease:"none"},15.50);
pop("#d_chai",15.85); pop("#d_relief",16.05); pop("#d_ac",16.25);
// time-skip label
pop("#clk",19.40); slide("#l_later",19.55);
tl.to("#clk",{rotation:12,duration:0.12,yoyo:true,repeat:5,ease:"sine.inOut"},19.80);
"""
