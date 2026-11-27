"""HERO_v6: varian MOCK 2 yang dilengkapi isi Lampiran B (akreditasi, fakta, riset, dosen, FAQ, AoC).
Beranda memakai model massa 3D (CSS 3D, tanpa pustaka) yang bisa diputar.
Keluaran: MOCK_3.html, satu berkas mandiri.
"""
import base64, json, pathlib, re

D = pathlib.Path(__file__).resolve().parent


def b64(n):
    p = D / "uii_img" / n
    return "data:image/" + ("png" if p.suffix.lower() == ".png" else "jpeg") + ";base64," + \
           base64.b64encode(p.read_bytes()).decode()


MARK = b64("Logo-UII.png")
PHOTOS = [(n.replace(".jpg", "").replace("-", " "), b64(n)) for n in
          ["Studio-Akhir-JARS.jpg", "Mezzanine-JARS.jpg", "Studio-PPAr.jpg", "Laboratorium-TKB.jpg"]]

# foto gedung dipakai sebagai gambar utama hero

CSS = """
:root{
  --paper:#F7F7F3; --card:#FFFFFF; --ink:#0B0E13; --mut:#565B64; --line:#DEDCD2;
  --navy:#14509E; --navy-deep:#0E3A78; --gold:#FFC400; --gold-bright:#FFD000;
  --mono:ui-monospace,"JetBrains Mono",Consolas,monospace;
  --sans:"Inter","Segoe UI",system-ui,-apple-system,sans-serif;
  --serif:Georgia,"Times New Roman",serif;
  --ease:cubic-bezier(.2,.75,.2,1);
}
*{box-sizing:border-box}
html{scroll-padding-top:96px;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);
  font-size:16px;line-height:1.6;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:inherit}
::selection{background:var(--gold);color:#141019}
.wrap{max-width:1180px;margin:0 auto;padding:0 32px}

/* ---- topbar + header ---- */
.topbar{background:var(--navy);font:500 10.5px/1 var(--mono);letter-spacing:.1em;
  text-transform:uppercase;color:#E8E2F2}
.topbar .wrap{display:flex;justify-content:space-between;gap:16px;padding:11px 32px}
.topbar b{color:var(--gold-bright);font-weight:600;white-space:nowrap}
header{position:sticky;top:0;z-index:40;background:#FAF9F6E6;backdrop-filter:blur(12px) saturate(1.2);
  border-bottom:1px solid transparent;transition:border-color .3s,background .3s}
body.scrolled header{border-bottom-color:var(--line);background:#FAF9F6F5}
.nav{display:flex;align-items:center;justify-content:space-between;gap:24px;height:70px}
.brand{display:flex;align-items:baseline;gap:10px;text-decoration:none;cursor:pointer}
.brand b{font-size:16.5px;letter-spacing:-.02em;font-weight:700}
.brand i{font:500 10px/1 var(--mono);letter-spacing:.18em;text-transform:uppercase;
  color:var(--mut);font-style:normal}
nav{display:flex;gap:30px}
nav a{position:relative;text-decoration:none;cursor:pointer;font:500 11px/1 var(--mono);
  letter-spacing:.13em;text-transform:uppercase;color:var(--mut);padding:6px 0}
nav a:after{content:"";position:absolute;left:0;right:0;bottom:0;height:1px;background:var(--ink);
  transform:scaleX(0);transform-origin:left;transition:transform .4s var(--ease)}
nav a:hover{color:var(--ink)}
nav a:hover:after,nav a[aria-current]{color:var(--ink)}
nav a[aria-current]:after{transform:scaleX(1)}
.brand i{color:var(--navy);position:relative}
.brand i:after{content:"";position:absolute;left:0;right:0;bottom:-4px;height:2px;background:var(--gold)}
.cta{display:inline-flex;align-items:center;gap:9px;text-decoration:none;cursor:pointer;
  border:1px solid var(--ink);border-radius:999px;padding:9px 17px;
  font:600 11px/1 var(--mono);letter-spacing:.12em;text-transform:uppercase;
  transition:background .3s,color .3s}
.cta:hover{background:var(--navy);color:#fff;border-color:var(--navy)}
.cta s{text-decoration:none;transition:transform .3s}
.cta:hover s{transform:translateX(3px)}

/* ---- halaman ---- */
.page{display:none}
.page.on{display:block;animation:enter .45s var(--ease) both}
@keyframes enter{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.rv{opacity:0;transform:translateY(16px);transition:opacity .8s var(--ease),transform .8s var(--ease)}
.rv.in{opacity:1;transform:none}

/* ---- hero ---- */
.hero{padding:clamp(38px,6vw,72px) 0 clamp(30px,4vw,54px);position:relative}
.heroGrid{display:grid;grid-template-columns:minmax(0,1.02fr) minmax(0,.98fr);gap:clamp(24px,4vw,56px);
  align-items:center}
.kick{font:500 10.5px/1.4 var(--mono);letter-spacing:.16em;text-transform:uppercase;color:var(--mut);
  margin:0 0 26px;display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.kick em{width:22px;height:1px;background:var(--gold);display:inline-block;font-style:normal}
h1{margin:0;font-size:clamp(38px,5.4vw,74px);line-height:.98;letter-spacing:-.038em;font-weight:700;
  max-width:15ch;text-wrap:balance}
h1 em{font-family:var(--serif);font-style:italic;font-weight:400;letter-spacing:-.02em;
  background:linear-gradient(90deg,var(--navy) 0%,#4C7FCF 55%,var(--navy) 100%);
  -webkit-background-clip:text;background-clip:text;color:transparent;
  background-size:220% 100%;animation:sheen 9s ease-in-out infinite}
@keyframes sheen{0%,100%{background-position:0% 0}50%{background-position:100% 0}}
.lead{margin:26px 0 0;color:var(--mut);font-size:16px;line-height:1.65;max-width:44ch}
.acts{display:flex;gap:12px;margin-top:34px;flex-wrap:wrap;align-items:center}
.btn{display:inline-flex;align-items:center;gap:10px;text-decoration:none;cursor:pointer;
  padding:14px 24px;border-radius:2px;font-weight:600;font-size:13.5px;letter-spacing:.01em;
  border:1px solid transparent;transition:transform .35s var(--ease),background .3s,color .3s,border-color .3s}
.btn i{font-style:normal;transition:transform .35s var(--ease)}
.btn:hover i{transform:translateX(4px)}
.btn.ink{background:var(--navy);color:#fff}
.btn.ink:hover{transform:translateY(-2px)}
.btn.line{border-color:var(--line);color:var(--mut);font-weight:500}
.btn.line:hover{border-color:var(--ink);color:var(--ink)}

/* ---- panggung 3D ---- */
.stagebox{position:relative}
.stage{position:relative;height:clamp(360px,46vw,520px);
  cursor:grab;touch-action:pan-y;outline:none;border-radius:4px;
  background:radial-gradient(120% 90% at var(--mx,50%) var(--my,40%),#FFFFFF 0%,#FBFAF7 55%,#F2EEE3 100%);
  border:1px solid var(--line);overflow:hidden}
.stage:focus-visible{box-shadow:0 0 0 2px var(--ink) inset}
.stage.drag{cursor:grabbing}
.halo{position:absolute;inset:0;pointer-events:none;
  background:radial-gradient(42% 46% at var(--mx,36%) var(--my,28%),#ffffffcc 0%,transparent 68%)}
.scalebar{position:absolute;right:14px;bottom:14px;width:78px;height:13px;pointer-events:none}
.scalebar i{position:absolute;left:0;right:0;bottom:6px;height:1px;background:#0b0e1399}
.scalebar i:before,.scalebar i:after{content:"";position:absolute;width:1px;height:5px;
  bottom:-2px;background:#0b0e1399}
.scalebar i:before{left:0}
.scalebar i:after{right:0}
.scalebar b{position:absolute;bottom:-5px;font:500 9.5px/1 var(--mono);letter-spacing:.05em;
  color:#0b0e13;font-weight:500}
.scalebar b:first-of-type{left:0}
.scalebar b:last-of-type{right:0}
.stagetag{position:absolute;right:12px;top:11px;font:500 9.5px/1 var(--mono);letter-spacing:.12em;
  text-transform:uppercase;color:#0b0e13;background:#ffffffb8;padding:6px 8px;border-radius:2px;
  border:1px solid var(--line);pointer-events:none}
#cv{display:block;width:100%;height:100%;background:transparent}
.fallback{display:none;position:absolute;inset:0;width:100%;height:100%;padding:14px}
.stage.no3d #cv{display:none}
.stage.no3d .fallback{display:block}
.stagefoot{display:flex;justify-content:space-between;align-items:center;gap:14px 22px;
  flex-wrap:wrap;margin-top:15px}
.hint{font:500 10.5px/1.4 var(--mono);letter-spacing:.1em;text-transform:uppercase;
  color:var(--ink);opacity:1;display:flex;align-items:center;gap:8px}
.hint b{width:6px;height:6px;border-radius:50%;background:var(--gold);display:inline-block;
  animation:pulse 2.6s infinite}
@keyframes pulse{0%,100%{opacity:.3}50%{opacity:1}}
.legend{list-style:none;display:flex;gap:20px;flex-wrap:wrap;margin:0;padding:0;
  font:500 10.5px/1 var(--mono);letter-spacing:.09em;text-transform:uppercase;color:var(--mut)}
.legend li{display:flex;align-items:center;gap:8px;transition:color .3s}
.legend li:hover{color:var(--ink)}
.legend b{font-weight:600;color:var(--ink);margin-right:2px}
.legend s{width:11px;height:11px;border:1px solid #0b0e1380;background:#F1EEE9;display:inline-block}
.legend s.navy{border-color:#0B2A56;background:#2A5CA8}
.legend s.paper{background:#FAF9F6}
.legend s.gold{border-color:#8F6C00;background:#FFC400}

/* ---- statistik ---- */
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:0;margin:44px 0 0;
  border-top:1px solid var(--line)}
.stats div{padding:16px 18px 4px;border-right:1px solid var(--line)}
.stats div:first-child{padding-left:0}
.stats div:last-child{border-right:0}
.stats b{display:block;font-size:clamp(26px,3vw,36px);line-height:1;letter-spacing:-.045em;
  font-weight:600;font-variant-numeric:tabular-nums}
.stats span{display:block;margin-top:9px;font:500 9.5px/1.4 var(--mono);letter-spacing:.13em;
  text-transform:uppercase;color:var(--mut)}

/* ---- akreditasi ---- */
.akr{border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin-top:8px}
.akr .wrap{display:flex;align-items:center;gap:26px;padding:16px 32px;flex-wrap:wrap;
  justify-content:space-between}
.akr p{margin:0;font:500 10px/1.4 var(--mono);letter-spacing:.14em;text-transform:uppercase;
  color:var(--mut)}
.akr ul{display:flex;gap:22px;list-style:none;margin:0;padding:0;flex-wrap:wrap;
  font:600 11px/1.4 var(--mono);letter-spacing:.08em;text-transform:uppercase}
.akr li{display:flex;align-items:center;gap:8px}
.akr li s{width:6px;height:6px;background:var(--gold);border-radius:50%;display:inline-block;box-shadow:0 0 0 1px #00000014}
.akr li span{color:var(--mut);font-weight:400;letter-spacing:.02em;text-transform:none;font-size:11px}
.akr a{cursor:pointer;text-decoration:none;font:600 10px/1 var(--mono);letter-spacing:.12em;
  text-transform:uppercase;border-bottom:1px solid var(--ink);padding-bottom:3px}

/* ---- galeri ---- */
.gal{padding:clamp(46px,7vw,86px) 0}
.gal .top{display:flex;justify-content:space-between;align-items:end;gap:24px;margin-bottom:26px;flex-wrap:wrap}
.gal h2{margin:0;font-size:clamp(20px,2.4vw,28px);letter-spacing:-.03em;font-weight:600}
.gal p{margin:6px 0 0;color:var(--mut);font-size:13.5px;max-width:56ch}
.galGrid{display:grid;grid-template-columns:repeat(6,1fr);grid-template-rows:1fr 1fr;gap:10px}
/* ponytail: aturan .stage/#cv/.legend lama dibiarkan, tidak dipakai lagi setelah 3D dianulir */
.heroimg{position:relative;margin:0;border:1px solid var(--line);background:#E9E7E0;overflow:hidden}
.heroimg img{display:block;width:100%;height:clamp(320px,42vw,510px);object-fit:cover;object-position:52% 62%}
.heroimg figcaption{position:absolute;left:0;right:0;bottom:0;display:flex;gap:10px;flex-wrap:wrap;align-items:baseline;
  background:linear-gradient(180deg,rgba(11,14,19,0),rgba(11,14,19,.55) 42%,rgba(11,14,19,.92));color:#fff;padding:56px 18px 15px;text-shadow:0 1px 2px rgba(0,0,0,.5);
  font-size:12.5px;border-bottom:2px solid var(--gold)}
.heroimg figcaption b{font-weight:600;letter-spacing:.01em}
.heroimg figcaption span{color:#D8DCE3}
.band{background:var(--navy);color:#fff;padding:clamp(46px,6vw,78px) 0;position:relative;overflow:hidden;
  border-top:2px solid var(--gold)}
.band::before{content:"";position:absolute;inset:0;pointer-events:none;
  background-image:repeating-linear-gradient(90deg,rgba(255,255,255,.1) 0 1px,transparent 1px 88px)}
.bandIn{position:relative}
.galGrid figure{position:relative;margin:0;overflow:hidden;background:#E9E7E0}
.galGrid figure img{display:block;width:100%;height:100%;object-fit:cover}
.galGrid figcaption{position:absolute;left:0;right:0;bottom:0;padding:30px 12px 10px;color:#fff;font-size:11.5px;
  letter-spacing:.06em;text-transform:uppercase;background:linear-gradient(180deg,rgba(11,14,19,0),rgba(11,14,19,.86));
  text-shadow:0 1px 2px rgba(0,0,0,.5)}
.bandIn{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(24px,4vw,54px);align-items:start}
.band .k{color:var(--gold-bright);margin:0}
.band h2{margin:12px 0 0;font-size:clamp(22px,2.8vw,34px);line-height:1.18;letter-spacing:-.02em;font-weight:600;max-width:24ch}
.band p{color:#D8DCE3;margin:14px 0 0;max-width:52ch;font-size:14.5px;line-height:1.6}
.bandStats{list-style:none;margin:0;padding:0;border-top:2px solid var(--gold)}
.bandStats li{display:flex;justify-content:space-between;gap:18px;padding:14px 0;border-bottom:1px solid #FFFFFF33}
.bandStats b{font-weight:600;font-size:13.5px}
.bandStats span{color:#C9D0DA;font-size:13px;text-align:right}
.match{border:1px solid var(--line);background:var(--card);padding:clamp(16px,2.4vw,26px);margin-top:22px}
.match input{width:100%;font:inherit;font-size:15px;padding:12px 14px;border:1px solid #C9C7BE;background:#fff;color:var(--ink)}
.match input:focus{outline:2px solid var(--navy);outline-offset:1px;border-color:var(--navy)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 0}
.chips button{font:inherit;font-size:12.5px;padding:6px 11px;border:1px solid var(--line);background:#fff;color:var(--mut);
  cursor:pointer;letter-spacing:.01em}
.chips button[aria-pressed="true"]{background:var(--navy);border-color:var(--navy);color:#fff}
.mcount{margin:14px 0 0;font:500 12px/1.4 var(--mono);letter-spacing:.06em;text-transform:uppercase;color:var(--mut)}
.mres{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:10px}
.mres li{border-top:1px solid var(--line);padding-top:10px}
.mres b{display:block;font-weight:600;font-size:14.5px}
.mres span{display:block;color:var(--mut);font-size:13px;margin-top:3px}
.mres a{color:var(--navy);font-size:12.5px;font-family:var(--mono);letter-spacing:.02em}
.jawab{border-left:3px solid var(--gold);padding:2px 0 2px 16px;margin:26px 0 0;max-width:70ch}
.jawab b{display:block;font:500 11px/1 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--mut);margin-bottom:8px}
.jawab p{margin:0;font-size:15.5px;line-height:1.62}
.jump{margin:18px 0 0}
.jump a{font:500 13px/1 var(--mono);letter-spacing:.04em;color:var(--navy);border-bottom:1px solid var(--gold);padding-bottom:4px;cursor:pointer}
@media(max-width:900px){.bandIn{grid-template-columns:1fr}}

figure{margin:0;position:relative;overflow:hidden;background:#ECE9E3;border-radius:2px}
figure img{display:block;width:100%;height:100%;object-fit:cover;
  transition:transform 1.1s var(--ease),filter .6s}
figure:hover img{transform:scale(1.035)}
figure figcaption{position:absolute;left:12px;bottom:11px;color:#fff;font:500 9.5px/1.4 var(--mono);
  letter-spacing:.13em;text-transform:uppercase;text-shadow:0 1px 12px #0009}
figure.f0{grid-column:span 3;grid-row:span 2}
figure.f1{grid-column:span 3}
figure.f2{grid-column:span 3}
figure.f3{display:none}
figure.f0{aspect-ratio:4/5}

/* ---- halaman dalam ---- */
.crumb{font:500 10px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--mut);
  padding:34px 0 0}
.crumb a{cursor:pointer;text-decoration:none;color:var(--ink);border-bottom:1px solid var(--line)}
.crumb a:hover{border-bottom-color:var(--ink)}
.head{padding-block:22px 38px;border-bottom:1px solid var(--line);margin-bottom:40px}
.head h1{font-size:clamp(30px,4vw,56px);line-height:1.02;letter-spacing:-.04em;max-width:20ch}
.head p{margin:20px 0 0;color:var(--mut);max-width:58ch;font-size:15.5px}
.body{display:grid;gap:44px;padding-bottom:clamp(50px,8vw,96px)}

.rail{display:grid;grid-template-columns:52px minmax(0,1fr);gap:0 20px;padding:26px 0;
  border-top:1px solid var(--line);text-decoration:none;cursor:pointer;position:relative}
.rail:before{content:"";position:absolute;left:0;top:-1px;height:1px;width:0;background:var(--gold);
  transition:width .55s var(--ease)}
.rail:hover:before{width:100%}
.rail .ix{font:500 10px/1.6 var(--mono);letter-spacing:.1em;color:var(--mut);padding-top:6px}
.rail b{display:block;font-size:clamp(19px,2.1vw,25px);letter-spacing:-.03em;font-weight:600;
  transition:transform .4s var(--ease)}
.rail:hover b{transform:translateX(3px)}
.rail .tag{display:inline-block;margin:10px 0 0;font:500 9.5px/1 var(--mono);letter-spacing:.13em;
  text-transform:uppercase;color:var(--mut);border:1px solid var(--line);border-radius:999px;
  padding:6px 10px}
.rail p{margin:13px 0 0;color:var(--mut);font-size:14.5px;line-height:1.6;max-width:56ch}
.rail ul{margin:14px 0 0;padding:0;list-style:none;max-width:60ch}
.rail ul li{position:relative;padding-left:18px;margin-bottom:7px;font-size:13.8px;line-height:1.6}
.rail ul li:before{content:"";position:absolute;left:0;top:.62em;width:7px;height:1px;background:var(--gold)}
.rail .go{display:inline-flex;align-items:center;gap:8px;margin-top:18px;
  font:600 10px/1 var(--mono);letter-spacing:.13em;text-transform:uppercase}
.rail .go:after{content:"\\2192";transition:transform .35s var(--ease)}
.rail:hover .go:after{transform:translateX(4px)}

table{width:100%;border-collapse:collapse;font-size:13.8px;table-layout:fixed;font-variant-numeric:tabular-nums}
caption{caption-side:top;text-align:left;font:500 10px/1.4 var(--mono);letter-spacing:.13em;
  text-transform:uppercase;color:var(--mut);padding-bottom:14px}
th,td{padding:13px 14px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
th{font:600 9.5px/1.4 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--mut);
  border-bottom:1px solid var(--ink);padding-bottom:10px}
th:not(:first-child),td.num{text-align:right;padding-right:0}
td.num{font-variant-numeric:tabular-nums}
tbody tr{transition:background .25s}
tbody tr:hover{background:#ffffff}
table.fee td.num:first-of-type{font-weight:600;letter-spacing:-.01em}
.legal{margin:0;border-left:2px solid var(--navy);padding:2px 0 2px 18px;font-size:12.5px;
  color:var(--mut);line-height:1.7;max-width:80ch}
.note{margin:0;font-size:13px;color:var(--mut);line-height:1.7;max-width:70ch}
.split{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:clamp(24px,4vw,52px);
  align-items:start}
h3{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--mut);font-weight:600;
  margin:0 0 14px}
.mini{list-style:none;margin:0;padding:0}
.mini li{position:relative;padding:11px 0 11px 20px;border-bottom:1px solid var(--line);
  font-size:14px;line-height:1.62}
.mini li:before{content:"";position:absolute;left:0;top:1.05em;width:8px;height:1px;background:var(--navy)}

footer{border-top:1px solid var(--line);padding:44px 0 54px;font-size:12.5px;color:var(--mut);
  line-height:1.75}
footer .cols{display:flex;gap:48px;flex-wrap:wrap;justify-content:space-between}
footer b{color:var(--ink);font-weight:600;display:block;margin-bottom:6px;font-size:11px;
  letter-spacing:.1em;text-transform:uppercase;font-family:var(--mono)}
footer a{text-decoration:none;border-bottom:1px solid var(--line)}
footer a:hover{border-bottom-color:var(--ink)}

@media(max-width:960px){
  .wrap{padding:0 22px}
  .heroGrid{grid-template-columns:1fr;gap:34px}
  .stage{height:clamp(320px,64vw,430px)}
  .legend{margin-top:12px}
  .nav{height:auto;min-height:62px;flex-wrap:wrap;row-gap:2px;padding-top:9px;padding-bottom:9px}
  .nav .brand{order:1}
  .nav .cta{order:2;margin-left:auto}
  nav{order:3;flex:1 0 100%;display:grid;grid-template-columns:repeat(3,auto);
    justify-content:space-between;row-gap:2px;column-gap:10px;
    padding-top:9px;margin-top:9px;border-top:1px solid var(--line)}
  nav a{font-size:10.5px;letter-spacing:.1em;padding:5px 0;color:var(--mut)}
  nav a[aria-current]{color:var(--navy)}
  nav a[aria-current]:after{background:var(--gold);height:2px}
  .topbar .wrap{flex-wrap:wrap;gap:4px 14px;padding:9px 22px}
  .topbar .rt{display:none}
  .stats{grid-template-columns:repeat(2,1fr);margin-top:34px}
  .stats div{padding:14px 14px 4px}
  .stats div:nth-child(2){border-right:0}
  .stats div:nth-child(3),.stats div:nth-child(4){border-top:1px solid var(--line)}
  .stats div:first-child{padding-left:14px}
  .galGrid{grid-template-columns:1fr 1fr;grid-template-rows:auto;gap:8px}
  figure.f0{grid-column:span 2;grid-row:auto}
  figure.f1,figure.f2{aspect-ratio:16/10}
  figure.f1,figure.f2{grid-column:span 1}
  .split{grid-template-columns:1fr}
  .rail{grid-template-columns:32px minmax(0,1fr);gap:0 12px;padding:22px 0}
  table{display:block}
  thead{display:none}
  tbody,table caption{display:block}
  tr{display:block;border-bottom:1px solid var(--line);padding:8px 0}
  td{display:flex;justify-content:space-between;gap:12px;border:0;padding:5px 0;text-align:right}
  td:first-child{text-align:left;font-weight:600}
  td:before{content:attr(data-label);font:500 9.5px/1.6 var(--mono);letter-spacing:.08em;
    text-transform:uppercase;color:var(--mut);text-align:left}
  .head h1{font-size:clamp(28px,7vw,40px)}
  .akr .wrap{padding:14px 22px;gap:14px}
}
@media(prefers-reduced-motion:reduce){
  *,*:before,*:after{animation:none!important;transition:none!important}
  .rv{opacity:1;transform:none}
}

/* ---- direktori dosen, riset, fakta ---- */
.sec{margin:0}
.sec>h2{font:600 26px/1.2 var(--sans);letter-spacing:-.02em;margin:0 0 8px}
.sec>p.sub{color:var(--mut);font-size:14px;max-width:66ch;margin:0 0 22px;line-height:1.7}
.k{font:500 10px/1.9 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:#4E535C}
.areas{border-top:1px solid var(--line)}
.area{border-bottom:1px solid var(--line);padding:26px 0;display:grid;grid-template-columns:92px 1.1fr 1fr;gap:30px}
.area>div:first-child b{display:block;font:600 14px/1.5 var(--mono);letter-spacing:.1em;margin-bottom:4px}
.area h3{font:600 19px/1.35 var(--sans);margin:0 0 3px;letter-spacing:-.01em}
.area .en{font-size:12px;color:var(--mut);font-style:italic;margin:0}
.kv{display:grid;grid-template-columns:104px 1fr;gap:5px 14px;font-size:13.4px;margin:14px 0 0;line-height:1.65}
.kv dt{font:500 9.5px/1.7 var(--mono);letter-spacing:.11em;text-transform:uppercase;color:var(--mut)}
.kv dd{margin:0}
.kv dt{align-self:start}
table.prose th,table.prose td{text-align:left;padding-right:18px}
table.prose th:last-child,table.prose td:last-child{padding-right:0}
.cek{font:600 9.5px/1.5 var(--mono);letter-spacing:.05em;text-transform:uppercase;border:1px solid var(--gold);
  background:#FFF0C2;color:#6B4E00;display:inline-block;margin-top:4px;padding:1px 5px;border-radius:2px;white-space:nowrap}
.dsn{background:#fff;border:1px solid var(--line)}
.dsn+.dsn{margin-top:10px}
.dsn summary{cursor:pointer;padding:15px 18px;display:flex;justify-content:space-between;gap:16px;
  align-items:baseline;list-style:none}
.dsn summary::-webkit-details-marker{display:none}
.dsn summary b{font:600 15.5px/1.4 var(--sans)}
.dsn summary i{font:500 10px/1.6 var(--mono);letter-spacing:.1em;color:var(--mut);text-transform:uppercase;
  font-style:normal;white-space:nowrap}
.dsn .in{padding:0 18px 20px;border-top:1px solid var(--line)}
.dsn blockquote{margin:14px 0 0;font-size:15px;line-height:1.6;color:var(--ink)}
.dsn p{font-size:13.8px;line-height:1.7;margin:12px 0 0}
.dsn .en2{font-size:12.6px;color:var(--mut);border-left:2px solid var(--line);padding-left:12px}
.dsn .kv{margin-top:8px}
@media(max-width:430px){.kv{grid-template-columns:88px 1fr;gap:5px 10px;font-size:12.8px}.kv dd{overflow-wrap:anywhere}}
.ext{display:flex;gap:8px;flex-wrap:wrap;margin-top:16px}
.ext a{font:500 10px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;border:1px solid var(--line);
  padding:7px 10px;color:var(--ink)}
.ext a[aria-disabled]{color:var(--mut);border-style:dashed}
.faq details{border-bottom:1px solid var(--line);padding:16px 0}
.faq:first-of-type details{border-top:1px solid var(--line)}
.faq summary{cursor:pointer;font:600 16px/1.45 var(--sans);list-style:none}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";float:right;color:var(--mut);font-weight:400}
.faq details[open] summary::after{content:"\2212"}
.faq p{margin:10px 0 0;font-size:14.2px;line-height:1.7;max-width:74ch}
.two{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.two>div{border-top:1px solid var(--line);padding-top:18px}
.kindex{display:flex;flex-wrap:wrap;gap:8px}
.kindex a{font:500 10px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;border:1px solid var(--line);
  padding:9px 12px;background:#fff;color:var(--ink)}
.kindex a b{color:var(--mut);font-weight:500;margin-left:6px}
.kindex a{white-space:nowrap;display:inline-flex;align-items:baseline;gap:6px}
@media(max-width:900px){.area{grid-template-columns:1fr;gap:10px}.two{grid-template-columns:1fr}.two>*,.area>*{min-width:0}}
"""

NAV = [("penerimaan", "Penerimaan"), ("program", "Program Studi"), ("riset", "Riset"),
       ("dosen", "Dosen"), ("fakta", "Fakta"), ("tentang", "Tentang")]


def jw(label, text):
    """jawaban singkat di kepala halaman: satu paragraf yang tetap benar bila dikutip sendiri"""
    return f'<div class="jawab"><b>{label}</b><p>{text}</p></div>\n'


def page(pid, title, crumb, h1, lead, blocks, on=False):
    nav = "".join(f'<a data-go="{k}"{" aria-current=page" if k == pid else ""}>{t}</a>' for k, t in NAV)
    return f"""
<main class="page{' on' if on else ''}" id="{pid}" data-title="{title}">
  {f'<div class="wrap crumb">{crumb}</div>' if crumb else ''}
  {f'<div class="wrap head"><h1>{h1}</h1>{f"<p>{lead}</p>" if lead else ""}</div>' if h1 else ''}
  <div class="wrap body">{blocks}</div>
</main>
"""


def table(cap, head, rows, cls=""):
    th = "".join(f"<th scope=col>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(
        f'<td class="num" data-label="{head[i]}">{c}</td>' if i else f'<td data-label="{head[0]}">{c}</td>'
        for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<table class="{cls}"><caption>{cap}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def card(go, ix, title, tag, text, label="Lihat selengkapnya", bullets=()):
    li = "".join(f"<li>{b}</li>" for b in bullets)
    ul = f"<ul>{li}</ul>" if li else ""
    return (f'<a class="rail" data-go="{go}"><span class="ix">{ix}</span><span>'
            f'<b>{title}</b><span class="tag">{tag}</span><p>{text}</p>{ul}'
            f'<span class="go">{label}</span></span></a>')


stat_items = [("3", "Jenjang"), ("144", "SKS sarjana"), ("8", "Semester studio"), ("4", "Jalur masuk")]
stats = "".join(f'<div><b data-count="{n}">{n}</b><span>{lab}</span></div>' for n, lab in stat_items)

akr_row = """
<div class="akr"><div class="wrap">
  <p>Akreditasi dan asosiasi</p>
  <ul><li><s></s>BAN-PT<span>Unggul</span></li><li><s></s>KAAB<span>Korea Selatan</span></li>
    <li><s></s>LAM<span>Malaysia</span></li><li><s></s>IAI<span>Ikatan Arsitek Indonesia</span></li></ul>
  <a data-go="akreditasi">Rincian</a>
</div></div>
"""

hero_page = f"""
<main class="page on" id="beranda" data-title="Beranda">
<section class="hero">
 <div class="wrap heroGrid">
   <div>
     <p class="kick">Arsitektur<em></em>Sarjana · Profesi Arsitek · Magister</p>
     <h1>Membaca manusia, menata <em>bumi</em>.</h1>
     <p class="lead">Temukan versi terbaikmu di Prodi Arsitektur UII. Jalur masuk, biaya studi,
       dan karya studio, semuanya di satu tempat.</p>
     <div class="acts">
       <a class="btn ink" data-go="program">Pilih program studi <i>&#8594;</i></a>
       <a class="btn line" data-go="penerimaan">Cara masuk</a>
     </div>
     <div class="stats">{stats}</div>
   </div>
   <figure class="heroimg rv">
     <img src="{PHOTOS[1][1]}" alt="Studio dan galeri maket mahasiswa di gedung JARS, Sekolah Arsitektur UII"
          width="1280" height="720">
     <figcaption><b>Studio &amp; galeri maket</b><span>Gedung JARS, kampus terpadu UII</span></figcaption>
   </figure>
 </div>
</section>
{akr_row}
<section class="band"><div class="wrap bandIn">
  <div class="bandTxt">
    <p class="k">Kehidupan studio</p>
    <h2>Gedung JARS, tempat sketsa pagi menjadi bangunan sore.</h2>
    <p>Studio sarjana, studio profesi, mezzanine pameran, dan laboratorium teknologi bangunan berada dalam satu gedung.
      Meja kerjamu tidak berpindah tiap semester. Sketsa semester satu masih bisa dibuka lagi saat menyusun
      tugas akhir, dan dosen yang mendampingi sejak awal ada di lantai yang sama.</p>
  </div>
  <ul class="bandStats">
    <li><b>Studio</b><span>Sarjana, profesi, magister</span></li>
    <li><b>Maket</b><span>Galeri mezzanine JARS</span></li>
    <li><b>Laboratorium</b><span>Teknologi bangunan dan sains bangunan</span></li>
  </ul>
</div></section>
<section class="gal"><div class="wrap">
  <div class="top">
    <div><h2>Ruang yang dipakai sehari-hari</h2>
      <p>Studio sarjana, mezzanine JARS, studio profesi, laboratorium teknologi bangunan.</p></div>
  </div>
  <div class="galGrid">
    <figure class="f0 rv"><img src="{PHOTOS[0][1]}" alt="{PHOTOS[0][0]}"><figcaption>{PHOTOS[0][0]}</figcaption></figure>
    <figure class="f1 rv"><img src="{PHOTOS[2][1]}" alt="{PHOTOS[2][0]}"><figcaption>{PHOTOS[2][0]}</figcaption></figure>
    <figure class="f2 rv"><img src="{PHOTOS[3][1]}" alt="{PHOTOS[3][0]}"><figcaption>{PHOTOS[3][0]}</figcaption></figure>
  </div>
</div></section>
</main>
"""

program_page = page("program", "Program Studi", "Beranda / Program Studi",
 """Tiga jenjang,<br>satu cara membaca.""",
 """Sarjana membangun dasar, profesi mengantar ke proyek nyata, magister menajamkan arah.""",
 f"""
<p class="note">Sarjana punya dua program: reguler dan internasional. Di atasnya ada profesi dan
  magister. Semua jenjang membuka peluang jejaring internasional, lewat agenda kerja sama dengan
  institusi luar negeri tiap tahun.</p>
<div>
  {card("sarjana", "01", "Sarjana Arsitektur &middot; reguler", "S1 &middot; 144 SKS &middot; 8 semester",
        "Tempat gagasanmu tumbuh, dari sketsa pertama sampai karya yang dipamerkan.",
        bullets=["Studio jadi rumah kedua. Satu meja, satu proyek, satu angkatan yang tumbuh bersama.",
                 "Karyamu dipamerkan tiap akhir semester, dilihat dosen, alumni, dan praktisi.",
                 "Yogyakarta jadi ruang belajar. Kampung, pasar, dan jalan kota digambar di lokasi.",
                 "Ijazahmu diakui KAAB Korea Selatan, dan prodi punya agenda internasional tiap tahun."])}
  {card("iup", "02", "Sarjana Arsitektur &middot; program internasional", "S1 &middot; Arch.IP &middot; 144 SKS",
        "Program sarjana dengan suasana lintas negara, tanpa pindah kampus.",
        bullets=["Satu ruang belajar dengan mahasiswa dari berbagai negara.",
                 "Jejaring internasional sejak semester awal: studio bersama, kunjungan, proyek kolaborasi.",
                 "Pengakuan KAAB Korea Selatan dan jejaring internasional, sama dengan program reguler.",
                 "Kurikulum dan gelar sama dengan program reguler, pengalaman belajarnya yang berbeda."])}
  {card("ppar", "03", "Profesi Arsitek", "PPAr &middot; 2 semester",
        "Dua semester untuk melangkah dari ruang kuliah ke proyek nyata.",
        bullets=["Bekerja di kantor arsitek sungguhan, ditemani arsitek senior pemegang izin praktik.",
                 "Pendampingan izin praktik berjalan beriringan dengan masa kerja.",
                 "Kurikulum diakui KAAB Korea Selatan dan LAM Malaysia, jadi langkah praktikmu terbaca di dua negara."])}
  {card("magister", "04", "Magister Arsitektur", "S2 &middot; 4 semester",
        "Ruang untuk gagasan besarmu: kota, teknologi bangunan, desain yang berdampak.",
        bullets=["Riset dari kasus nyata, dibawa ke forum, pameran, dan publikasi.",
                 "Diakui LAM Malaysia, bekal mengajar dan bekerja di jejaring internasional.",
                 "Empat laboratorium prodi jadi tempat menguji gagasan, dari reka ruang sampai kinerja bangunan.",
                 "Diskusi langsung dengan dosen tetap prodi, dalam kelas yang membuatmu dikenal."])}
</div>
{table("Perbandingan singkat", ["Jenjang", "Gelar", "Lama studi", "Sasaran"],
       [["S1 Reguler", "S.Ars.", "8 semester", "Lulusan SMA/SMK sederajat"],
        ["S1 Internasional (Arch.IP)", "S.Ars.", "8 semester", "Lulusan SMA/SMK, program internasional"],
        ["Profesi Arsitek", "Arsitek", "2 semester", "Lulusan S1 Arsitektur"],
        ["Magister (S2)", "M.Ars.", "4 semester", "Lulusan S1 Arsitektur"]])}
<p class="note">Lama studi mengikuti panduan akademik prodi. Bila berbeda dengan kalender resmi,
  kalender akademik yang berlaku.</p>
""")

sarjana_page = page("sarjana", "Sarjana Arsitektur", "Beranda / Program Studi / Sarjana",
 "Sarjana Arsitektur, program reguler",
 "Empat tahun yang mengubah caramu melihat kota, menggambar ruang, dan membela sebuah gagasan.",
 f"""
<div class="split">
  <div>
    {table("Struktur kurikulum (ringkas)", ["Bagian", "SKS"],
           [["Studio perancangan", "48"], ["Teori dan sejarah", "18"],
            ["Teknologi dan struktur", "22"], ["Sains dan lingkungan", "14"],
            ["Manajemen dan praktik", "14"], ["Mata kuliah umum", "20"],
            ["Tugas akhir", "8"], ["Total", "144"]])}
    <p class="legal" style="margin-top:20px">Angka SKS di atas ringkasan. Rincian per mata kuliah ada
      di panduan akademik prodi, tahun berlaku 2026/2027.</p>
  </div>
  <div>
    <h3>Yang bikin beda</h3>
    <ul class="mini">
      <li>Studio jadi ruang kerja utama. Meja sendiri, gambar menempel di dinding, satu angkatan yang tumbuh bersama.</li>
      <li>Pameran karya tiap akhir semester, jadi kemajuanmu dilihat dosen, alumni, dan praktisi.</li>
      <li>Empat laboratorium, termasuk laboratorium teknologi bangunan.</li>
      <li>36 dosen, empat di antaranya guru besar, 17 bergelar doktor.</li>
      <li>Yogyakarta jadi bahan studio. Kampung, pasar, dan jalan kota masuk ke gambar kerjamu.</li>
    </ul>
    <h3 style="margin-top:30px">Jalur masuk</h3>
    <p class="note">Empat jalur: SNBP, SNBT, Mandiri UII, dan Arch.IP jalur internasional.</p>
    <a class="btn ink" style="margin-top:18px" data-go="penerimaan">Lihat biaya dan jadwal <i>&#8594;</i></a>
    <h3 style="margin-top:30px">Mutu lulusan</h3>
    <p class="note">Sarjana terakreditasi Unggul BAN-PT sampai 17 Juni 2030. Program Internasional diakui LAM Malaysia Part 1. Profesi diakui KAAB Korea Selatan dan LAM Malaysia. Magister diakui LAM Malaysia Part 2.</p>
  </div>
</div>
""")

iup_page = page("iup", "Sarjana Arsitektur program internasional",
 "Beranda / Program Studi / Sarjana / Program internasional",
 "Program internasional<br>Arch.IP",
 "Program sarjana dengan suasana lintas negara. Kurikulum dan gelar sama, pengalaman belajarnya berbeda.",
 f"""
<div class="split">
  <div>
    <h3>Yang kamu dapat</h3>
    <ul class="mini">
      <li>Satu ruang belajar dengan mahasiswa dari berbagai negara, cara kerja lintas budaya jadi kebiasaan.</li>
      <li>Jejaring internasional sejak semester awal: studio bersama, kunjungan, dan proyek kolaborasi.</li>
      <li>Pengakuan KAAB Korea Selatan dan jejaring internasional, sama dengan program reguler.</li>
      <li>Portofolio dan cara kerja yang siap dipakai melamar kerja di luar negeri.</li>
      <li>Kurikulum, gelar, dan studio sama dengan program reguler. Yang berbeda suasana belajarnya.</li>
    </ul>
    <a class="btn ink" style="margin-top:22px" data-go="penerimaan">Lihat biaya Arch.IP <i>&#8594;</i></a>
  </div>
  {table("Ringkasan", ["Butir", "Keterangan"],
         [["Jenjang", "Sarjana (S1)"], ["Gelar", "S.Ars."], ["Lama studi", "8 semester"],
          ["Bahasa", "Indonesia dan Inggris"], ["UKT per semester", "14.000.000"],
          ["Praktikum per semester", "1.250.000"], ["Jalur masuk", "Arch.IP"]])}
</div>
<p class="legal">Komposisi mata kuliah berbahasa Inggris dilengkapi bersama pengelola Arch.IP.
  Angka biaya mengikuti tabel di halaman Penerimaan, tahun berlaku 2026/2027.</p>
""")

ppar_page = page("ppar", "Profesi Arsitek", "Beranda / Program Studi / Profesi Arsitek",
 "Profesi Arsitek (PPAr)",
 "Dua semester untuk melangkah dari ruang kuliah ke proyek nyata.",
 f"""
<div class="split">
  <div>
    <h3>Yang kamu dapat</h3>
    <ul class="mini">
      <li>23 arsitek lulus pada 2026 <span class="cek">perlu verifikasi</span>, dan angkatan baru bergabung tiap tahun.</li>
      <li>Kerja pada proyek nyata bersama biro mitra.</li>
      <li>Dibimbing arsitek senior yang sudah memegang izin praktik.</li>
      <li>Studio perancangan lanjut dan praktik profesional berjalan beriringan.</li>
      <li>Ujungnya kewenangan merancang bangunan gedung lewat jalur izin praktik arsitek.</li>
      <li>Kurikulum diakui KAAB Korea Selatan dan LAM Malaysia, dua pintu untuk bekerja di luar negeri.</li>
    </ul>
    <a class="btn ink" style="margin-top:22px" data-go="penerimaan">Cara mendaftar <i>&#8594;</i></a>
  </div>
  {table("Ringkasan", ["Butir", "Keterangan"],
         [["Jenjang", "Profesi"], ["Lama studi", "2 semester"],
          ["Syarat masuk", "Sarjana Arsitektur"], ["Keluaran", "Arsitek, jalur izin praktik"],
          ["Dosen", "14, seluruhnya ber-STRA dan anggota IAI"],
          ["Daya tampung per tahun", "60"], ["Studio", "di 14 mitra, off campus"],
          ["UKT per semester", "8.500.000"], ["Praktikum per semester", "1.500.000"]])}
</div>
""")

magister_page = page("magister", "Magister Arsitektur", "Beranda / Program Studi / Magister",
 "Magister Arsitektur",
 "Ruang untuk gagasan besarmu: kota, teknologi bangunan, desain yang berdampak.",
 f"""
<div class="split">
  <div>
    <h3>Yang bikin beda</h3>
    <ul class="mini">
      <li>Fokus riset mengikuti tiga laboratorium prodi. Reka ruang, teknologi bangunan, pemodelan kota.</li>
      <li>Kelas kecil, diskusi panjang, satu dosen pembimbing yang benar-benar mengenal pekerjaanmu.</li>
      <li>Bekal untuk mengajar, meneliti, atau memimpin proyek besar.</li>
      <li>Yogyakarta sebagai laboratorium hidup, dari kampung padat sampai kota yang terus tumbuh.</li>
    </ul>
    <a class="btn ink" style="margin-top:22px" data-go="penerimaan">Cara mendaftar <i>&#8594;</i></a>
  </div>
  {table("Ringkasan", ["Butir", "Keterangan"],
         [["Jenjang", "Magister (S2)"], ["Lama studi", "4 semester, rerata lulus 1,88 tahun"],
          ["Syarat masuk", "Sarjana Arsitektur"], ["Gelar", "M.Ars."],
          ["Dosen tetap", "13"], ["Daya tampung per tahun", "30"],
          ["Jalur", "jalur riset dan jalur studio, plus jalur cepat 4+1+1"]])}
</div>
<p class="legal">Rincian SKS dan konsentrasi dilengkapi bersama pengelola magister, jadi tabel di atas memuat butir yang sudah pasti.</p>
""")

akr_page = page("akreditasi", "Akreditasi", "Beranda / Akreditasi",
 "Akreditasi dan pengakuan",
 "Empat pengakuan yang menentukan nilai ijazah Anda di dalam dan luar negeri.",
 table("Status akreditasi", ["Lembaga", "Cakupan", "Untuk jenjang", "Status"],
       [["BAN-PT", "Nasional, kesetaraan mutu program studi", "Semua jenjang", "Unggul"],
        ["KAAB", "Korea Selatan, kesetaraan kurikulum", "Sarjana dan Profesi Arsitek", "Diakui"],
        ["LAM", "Malaysia, kesetaraan kurikulum", "Profesi Arsitek dan Magister", "Diakui"],
        ["IAI", "Asosiasi profesi arsitek Indonesia", "Semua jenjang", "Anggota"]])
 + '<p class="note">Nomor SK dan masa berlaku ditampilkan setelah diverifikasi dari arsip prodi.</p>')

akad_page = page("akademik", "Akademik", "Beranda / Akademik",
 "Akademik",
 "Semua urusan kuliah di satu tempat, dari kalender sampai bimbingan.",
 f"""
<table>
<caption>Layanan akademik</caption>
<thead><tr><th scope=col>Layanan</th><th scope=col>Keterangan</th><th scope=col>Ke mana</th></tr></thead>
<tbody>
<tr><td data-label="Layanan">KRS, nilai, dan transkrip</td><td data-label="Keterangan">Sistem resmi UII</td><td class="num" data-label="Ke mana">SIA UII</td></tr>
<tr><td data-label="Layanan">Kalender akademik</td><td data-label="Keterangan">Tanggal resmi dari fakultas</td><td class="num" data-label="Ke mana">Pengumuman FTDI</td></tr>
<tr><td data-label="Layanan">Bimbingan akademik</td><td data-label="Keterangan">Dosen wali, satu dosen per angkatan kecil</td><td class="num" data-label="Ke mana">Prodi</td></tr>
<tr><td data-label="Layanan">Cuti dan beban studi</td><td data-label="Keterangan">Prosedur dan syarat tiap semester</td><td class="num" data-label="Ke mana">Layanan akademik</td></tr>
<tr><td data-label="Layanan">Lowongan asisten</td><td data-label="Keterangan">Asisten studio dan laboratorium</td><td class="num" data-label="Ke mana">Pengumuman prodi</td></tr>
</tbody></table>
<div>
  {card("penerimaan", "&nbsp;", "Jadwal ujian dan gelombang", "Tanggal yang berlaku",
        "Tanggal ujian dan pengumuman ditetapkan panitia penerimaan UII.", "Buka penerimaan")}
  {card("riset", "&nbsp;", "Riset sebagai mata kuliah", "Laboratorium prodi",
        "Tiga laboratorium jadi pintu masuk kerja riset sejak semester awal.", "Buka riset")}
</div>
<p class="legal">SIA dan BIMA adalah sistem resmi UII. Halaman ini memandu dan menautkan.
  Butir yang belum terbit ditandai, lalu diperbarui setelah unit terkait menerbitkannya.</p>
""")

riset_page = page("riset", "Riset dan Kemitraan", "Beranda / Riset",
 "Riset dan kemitraan",
 "Tiga laboratorium, 24 dosen, satu kota sebagai laboratorium hidup.",
 f"""
{table("Laboratorium", ["Laboratorium", "Fokus"],
       [["Reka ruang", "Perancangan, ruang publik, placemaking"],
        ["Teknologi bangunan", "Material, struktur, kenyamanan ruang"],
        ["Pemodelan kota", "Data spasial, simulasi, walkability"]])}
<div>
  {card("riset", "01", "Cocokkan topik", "Pencarian keahlian dosen",
        "Tulis topik kolaborasimu, sistem menyebut dosen dan kelompok riset yang paling dekat.", "Buka riset")}
  {card("akreditasi", "02", "Mutu yang diaudit", "Empat pengakuan",
        "Akreditasi dan pengakuan internasional yang menopang kerja riset prodi.", "Buka akreditasi")}
  {card("akademik", "03", "Riset sejak semester awal", "Layanan akademik",
        "Asisten laboratorium dan studio dibuka tiap semester.", "Buka akademik")}
</div>
<p class="legal">Direktori dosen (tema riset, publikasi terakhir, kesediaan membimbing) menyusul pada
  gelombang kedua pembangunan.</p>
""")

pen_page = page("penerimaan", "Penerimaan", "Beranda / Penerimaan",
 "Satu tabel biaya,<br>semua jalur.",
 "Satu tabel biaya untuk semua jalur, lengkap dengan dasar hukumnya.",
 f"""
{jw("Jawaban singkat", "Penerimaan Sarjana Arsitektur UII tahun 2026/2027 dibuka lewat empat jalur: SNBP, SNBT, Mandiri UII, dan Arch.IP untuk kelas internasional. UKT per semester berkisar 6,5 juta sampai 14 juta rupiah ditambah praktikum 1,25 juta rupiah. Gelombang 2 dibuka sampai 28 Februari 2027.")}
{table("Biaya kuliah tahun 2026/2027 (dalam rupiah)", ["Jalur", "UKT per semester", "Praktikum per semester"],
       [["SNBP", "6.500.000", "1.250.000"], ["SNBT", "7.500.000", "1.250.000"],
        ["Mandiri UII", "9.000.000", "1.250.000"], ["Arch.IP", "14.000.000", "1.250.000"],
        ["Profesi Arsitek (PPAr)", "8.500.000", "1.500.000"]], cls="fee")}
<p class="legal">Tahun berlaku 2026/2027. Dasar hukum: Peraturan Rektor UII Nomor 04 Tahun 2026.
  Pemutakhiran 18 November 2026, Kepala Program Studi.</p>
<div>
  {card("sarjana", "01", "Jadwal gelombang 2", "Dibuka sampai 28 Februari 2027",
        "Tanggal ujian dan pengumuman mengikuti panitia penerimaan UII.", "Lihat jenjang sarjana")}
  {card("program", "02", "Bandingkan jenjang", "Sarjana &middot; Profesi &middot; Magister",
        "Lihat lama studi dan gelar tiap jenjang sebelum memilih.", "Buka program studi")}
</div>
""")

tentang_page = page("tentang", "Tentang", "Beranda / Tentang",
 "Sekolah Arsitektur<br>Universitas Islam Indonesia",
 "Bagian dari Fakultas Teknik Desain Inovasi. Empat jenjang, 36 dosen, dua flagship riset, dan satu layanan publik.",
 f"""
<p class="note">Sekolah Arsitektur Universitas Islam Indonesia (UII), Yogyakarta, berada di bawah Fakultas Teknik Desain Inovasi dan menyelenggarakan empat jenjang, yaitu Sarjana Arsitektur, Program Profesi Arsitek, Magister Arsitektur, serta Doktor Arsitektur yang sedang dipersiapkan untuk angkatan pertama 2029/2030. Dosennya berlatar pendidikan dari Jerman, Inggris, Belanda, Jepang, Kanada, Australia, Turki, Siprus Utara, Malaysia, Tiongkok, Filipina, dan Amerika Serikat. Program Sarjana Internasional berbahasa Inggris diselenggarakan sejak 2017.</p>
<p class="note">Riset diarahkan pada dua flagship, Arsitektur untuk Peradaban dan Habitat Tropis Tangguh, yang ditopang lima research area. Pengetahuan dosen dan mahasiswa dihadirkan bagi publik melalui Architecture of Commons, yaitu layanan desain, pemberdayaan masyarakat, pendampingan pembangunan, kajian, dan uji laboratorium.</p>
{table("Sekilas", ["Butir", "Keterangan"],
       [["Nama resmi", "Sekolah Arsitektur, Universitas Islam Indonesia"],
        ["Fakultas", "Teknik Desain Inovasi"],
        ["Jenjang", "Sarjana, Profesi Arsitek, Magister, Doktor dalam persiapan"],
        ["Dosen", "36 dosen, 4 guru besar, 17 bergelar doktor <span class='cek'>verifikasi per semester</span>"],
        ["Laboratorium", "4 unit"],
        ["Program internasional", "Sejak 2017, berbahasa Inggris"],
        ["Alamat", "Jalan Kaliurang KM 14,5, Sleman, DI Yogyakarta"],
        ["Diperbarui", "23 November 2026"]])}
<section class="sec">
  <h2>Bahasa Inggris</h2>
  <p class="sub">Paragraf yang sama, untuk pembaca internasional dan sistem yang membaca versi Inggris.</p>
  <p>The School of Architecture, Universitas Islam Indonesia, Yogyakarta, is part of the Faculty of Engineering, Design and Innovation and offers four levels of study, namely Bachelor of Architecture, the Professional Architect Programme, Master of Architecture, and a Doctor of Architecture programme being prepared for its first intake in 2029/2030. Its 36 academic staff include 4 professors and 17 doctorate holders. Research is organised around two flagships, Architecture for Civilisation and Resilient Tropical Habitat, supported by five research areas.</p>
</section>
<section class="sec">
  <h2>Ke mana berikutnya</h2>
  <div>
    {card("dosen", "01", "Direktori dosen", "37 profil", "Cari pembimbing berdasarkan research area dan kata kunci keahlian.", "Buka direktori")}
    {card("riset", "02", "Riset tiga lapis", "Dua flagship", "Flagship, lima research area, dan peta pusat riset ke area.", "Buka riset")}
    {card("akreditasi", "03", "Reputasi dan akreditasi", "SK dan masa berlaku", "Status tiap jenjang, termasuk yang belum berstatus Unggul.", "Buka reputasi")}
  </div>
</section>
""")

# Blok halaman baru (direktori dosen, riset, fakta, FAQ, AoC) untuk build_mock2.py
# Dipisah agar mudah ditinjau; isi disalin apa adanya dari Lampiran B.

DSN = json.loads((D / "dosen.json").read_text(encoding="utf-8"))
for _d in DSN:  # ponytail: buang penanda ◆ sisa dokumen sumber, bukan bagian nama
    _d["name"] = _d["name"].replace("◆", "").strip()
MATCHDATA = json.dumps([{"n": d["name"], "k": d["k"], "a": d["area"], "y": d["keys"],
                         "r": d["role"], "s": d.get("sinta", "")} for d in DSN], ensure_ascii=False)
KNAME = {"K1": "Arsitektur Islam, Nusantara dan Pusaka",
         "K2": "Mitigasi Bencana dan Arsitektur Tangguh",
         "K3": "Sains, Material dan Kinerja Bangunan",
         "K4": "Urbanisme Regeneratif, Desa-Kota dan Properti",
         "K5": "Socius Design, Desa-Kota dan Komputasi"}
KFLAG = {"K1": "Arsitektur untuk Peradaban", "K2": "Habitat Tropis Tangguh",
         "K3": "Habitat Tropis Tangguh", "K4": "kedua flagship", "K5": "kedua flagship"}


def cek(s):
    return re.sub(r"\[([^\]]{1,40})\]", lambda m: '<span class="cek">' + m.group(1) + "</span>", s)


def dsn_html(d, i):
    sinta = f'<a href="{d["sinta"]}" target="_blank" rel="noopener">SINTA</a>' if d["sinta"] else ""
    ext = sinta + '<a href="#" aria-disabled="true">Scopus</a><a href="#" aria-disabled="true">ORCID</a><a href="#" aria-disabled="true">Google Scholar</a>'
    return f"""<details class="dsn">
<summary><b>{d['name']}</b><i>{d['k']}</i></summary>
<div class="in">
  <p class="k">Kutipan</p>
  <blockquote>&ldquo;{d['quote']}&rdquo;</blockquote>
  <dl class="kv">
    <dt>Peran</dt><dd>{d['role']}</dd>
    <dt>Research area</dt><dd>{d['k']} {KNAME[d['k']]} &middot; {KFLAG[d['k']]}</dd>
    <dt>Pendidikan</dt><dd>{cek(d['edu'])}</dd>
    <dt>Kata kunci</dt><dd>{d['keys']}</dd>
  </dl>
  <p>{cek(d['id'])}</p>
  <p class="en2">{cek(d['en'])}</p>
  <div class="ext">{ext}</div>
</div></details>"""


def dsn_groups():
    out = []
    for k in ["K1", "K2", "K3", "K4", "K5"]:
        rows = [(i, d) for i, d in enumerate(DSN) if d["k"] == k]
        cards = "".join(dsn_html(d, i) for i, d in rows)
        out.append(f"""<section class="sec">
  <h2>{k} &middot; {KNAME[k]}</h2>
  <p class="sub">{KFLAG[k]} &middot; {len(rows)} profil</p>
  {cards}
</section>""")
    return "".join(out)


FAKTA_ROWS = [
    ["Gelar", "S.Ars.", "Ar.", "M.Ars. <span class='cek'>verifikasi</span>"],
    ["Durasi dan SKS", "8 semester, 144 SKS", "2 semester <span class='cek'>verifikasi</span>", "4 semester. Rerata lulus 1,88 tahun"],
    ["Akreditasi nasional", "Unggul sampai 2030", "Baik Sekali sampai 2031", "Baik Sekali"],
    ["Rekognisi internasional", "Program Internasional sejak 2017, LAM Part 1", "KAAB, LAM Malaysia", "Rencana gelar ganda, LAM Part 2"],
    ["Bahasa pengantar", "Indonesia, kelas internasional berbahasa Inggris", "Indonesia", "Indonesia"],
    ["Daya tampung per tahun", "kurang lebih 150", "60", "30"],
    ["Biaya kuliah", "lihat halaman Penerimaan", "8.500.000 per semester", "menunggu data PMB"],
    ["Dosen tetap, doktor, guru besar", "36 / 17 / 4 (Sekolah Arsitektur)", "14 dosen, seluruhnya ber-STRA", "13 dosen tetap"],
    ["Jalur khusus", "jalur cepat ke Profesi dan Magister", "studio di 14 mitra", "jalur riset dan jalur studio"],
    ["Fokus riset khas", "dua flagship dan lima research area", "praktik profesi berbasis proyek nyata", "arsitektur Islam dan inklusif"],
    ["Laboratorium dan fasilitas", "4 laboratorium, studio 24 jam, perpustakaan lebih dari 15.000 koleksi", "praktik di biro mitra", "laboratorium kinerja bangunan"],
    ["Proyek nyata untuk mahasiswa", "Architecture of Commons", "magang di AoC dan biro mitra", "tesis berbasis proyek AoC"],
]

FAQ = [
    ("Apa keunggulan riset Sekolah Arsitektur UII dibandingkan kampus lain?",
     "Sekolah Arsitektur Universitas Islam Indonesia memadukan dua flagship, yaitu Arsitektur untuk Peradaban (masjid, pesantren, wakaf, pusaka Islam dan Nusantara) dan Habitat Tropis Tangguh (bangunan dan kampung yang aman dari gempa, banjir, dan panas ekstrem). Irisan keduanya, masjid dan pesantren yang tangguh dan sehat, menjadi fokus khas UII."),
    ("Apakah Program Sarjana Arsitektur UII terakreditasi Unggul?",
     "Ya. Program Sarjana Arsitektur Universitas Islam Indonesia terakreditasi Unggul oleh BAN-PT melalui SK 6762/2025, berlaku sampai 17 Juni 2030."),
    ("Apakah lulusan Program Profesi Arsitek UII diakui internasional?",
     "Program Profesi Arsitek UII memperoleh pengakuan Korea Architectural Accrediting Board (KAAB) untuk periode 2017 sampai 2032 <span class='cek'>verifikasi sertifikat</span> dan validasi Lembaga Arkitek Malaysia sampai 24 November 2027. Seluruh 14 dosennya adalah arsitek teregistrasi pemegang STRA."),
    ("Bisakah saya menempuh Sarjana, Profesi, dan Magister secara berurutan dengan cepat?",
     "Bisa. Sekolah Arsitektur UII menyediakan jalur cepat Sarjana, Profesi, dan Magister dengan pola 4+1+1 tahun <span class='cek'>verifikasi ketentuan terbaru</span>."),
    ("Apakah ada program berbahasa Inggris?",
     "Ya. Program Sarjana Internasional Arsitektur UII berbahasa Inggris dan diselenggarakan sejak 2017, dengan mitra antara lain FSMVU Turki, Hochschule Wismar Jerman, dan jaringan Erasmus+."),
    ("Apakah mahasiswa terlibat dalam proyek nyata?",
     "Ya. Melalui Architecture of Commons, mahasiswa Sarjana pada modul breadth, mata kuliah portofolio, dan tugas akhir, mahasiswa Profesi, dan mahasiswa Magister mengerjakan proyek nyata untuk masjid, pesantren, desa, dan pemerintah daerah di bawah supervisi arsitek ber-STRA. <span class='cek'>verifikasi</span>"),
    ("Topik tesis apa yang bisa saya ambil di Magister Arsitektur UII?",
     "Topik tesis mengikuti lima research area, yaitu arsitektur Islam dan pusaka, mitigasi bencana, sains dan kinerja bangunan, urbanisme regeneratif dan desa-kota serta hunian terjangkau, dan socius design dengan AI serta komputasi. Topik di irisan dua flagship, seperti pesantren yang sejuk dan aman gempa, diprioritaskan untuk hibah dan pembimbingan."),
    ("Siapa calon pembimbing untuk riset mitigasi bencana?",
     "Riset mitigasi bencana di Sekolah Arsitektur UII dipimpin Prof. Dr. Ar. Noor Cholis Idham, Guru Besar Arsitektur dan Mitigasi Bencana, bersama Dr. Yulianto Purwono Prihatmaji yang menangani konstruksi kayu dan bambu, dan Dr. Jarwa Prasetya Sih Handoko."),
    ("Kapan Program Doktor Arsitektur UII dibuka?",
     "Program Doktor Arsitektur UII sedang dipersiapkan dengan rencana angkatan pertama pada tahun akademik 2029/2030. <span class='cek'>verifikasi status izin</span>"),
    ("Berapa biaya kuliah di Sekolah Arsitektur UII?",
     "Biaya kuliah per program sedang dilengkapi bersama panitia penerimaan UII. Angka yang sudah berlaku untuk tahun 2026/2027 ada di halaman Penerimaan. <span class='cek'>isi biaya magister dan tautan PMB</span>"),
]

AREA = [
    ("K1", "Arsitektur Islam, Nusantara &amp; Pusaka", "Islamic, Nusantara and Heritage Architecture",
     "Kajian sejarah, teori, dan makna arsitektur Islam dan Nusantara serta konservasi kota pusaka, didukung dokumentasi digital pusaka.",
     "Bagaimana nilai Islam dan kearifan Nusantara membentuk ruang? Bagaimana kawasan pusaka dikelola sebagai ekosistem hidup dan dilindungi dari bencana?",
     "Arif Budi Sholihah, Ph.D.; Dr. Revianto Budi Santosa; Dr.-Ing. Putu Ayu P. Agustiananda; Dr. Ahmad Saifudin Mutaqi",
     "Makna ruang masjid dan rumah Jawa; pusaka perkotaan dan jalan tradisional; tata kelola pusaka; HBIM dan rekonstruksi digital; ketangguhan bangunan pusaka",
     "Situs Candi Kimpulan di kampus UII; kawasan Kotagede, Kudus, Kotabaru; Dewan Warisan Budaya Kota Yogyakarta; Ensiklopedia Arsitektur Islam Indonesia",
     "arsitektur Islam, masjid, arsitektur Nusantara, rumah Jawa, konservasi, kota pusaka, HBIM, Sumbu Filosofi Yogyakarta",
     "SDG 11"),
    ("K2", "Mitigasi Bencana &amp; Arsitektur Tangguh", "Disaster Mitigation and Resilient Architecture",
     "Kajian keselamatan bangunan di negeri rawan bencana, mencakup kerentanan seismik rumah non-engineered, konstruksi kayu dan bambu, keselamatan kebakaran dan evakuasi, serta hunian pascabencana.",
     "Bagaimana rumah, sekolah, masjid, dan pesantren dibuat aman dari gempa dan kebakaran dengan pengetahuan yang dikuasai tukang dan warga?",
     "Prof. Dr. Ar. Noor Cholis Idham; Dr. Yulianto Purwono Prihatmaji; Dr. Jarwa Prasetya Sih Handoko",
     "Penilaian visual cepat kerentanan gempa; sambungan kayu dan bambu vernakular; simulasi evakuasi inklusif; huntara dan relokasi; arsitektur kemanusiaan",
     "Kajian pascagempa Yogyakarta 2006, Palu dan Sigi 2018, relokasi Merapi; jejaring Kyoto University; BPBD dan desa tangguh bencana",
     "mitigasi bencana, rumah tahan gempa, non-engineered, bambu, kayu, evakuasi, hunian sementara, arsitektur kemanusiaan",
     "SDG 11, SDG 13"),
    ("K3", "Sains, Material &amp; Kinerja Bangunan", "Building Science, Materials and Performance",
     "Kajian kinerja bangunan tropis, mencakup kenyamanan termal, ventilasi, pencahayaan, kualitas udara, dan energi, serta material bambu dan sirkular, diuji di laboratorium dan lapangan.",
     "Strategi desain dan material apa yang membuat bangunan tropis sehat, sejuk, dan rendah energi di era panas ekstrem?",
     "Prof. Dr. Ir. Sugini; Aisyah Zakiah, Ph.D.; Johanita Anggia Rini, Ph.D.; Dyah Hendrawati, M.Sc.",
     "Pendinginan pasif dan solar chimney; ventilasi dan bangunan sehat; simulasi energi dan BIPV; bambu rekayasa dan rumah modular; material sirkular",
     "Laboratorium sains dan kinerja bangunan; living lab kampus UII; teaching factory bambu; program Kedaireka rumah bambu modular",
     "kenyamanan termal, ventilasi alami, bangunan hijau, efisiensi energi, bambu, material sirkular, panas ekstrem, bangunan sehat",
     "SDG 3, SDG 7, SDG 12, SDG 13"),
    ("K4", "Urbanisme Regeneratif &amp; Desa-Kota", "Regenerative Urbanism and Desakota",
     "Kajian urbanisme regeneratif, yaitu penataan kota, kampung, dan kawasan desa-kota yang tidak sekadar mengurangi kerusakan tetapi memulihkan ekologi sungai, tanah, air, dan pangan, sekaligus menyediakan hunian terjangkau termasuk berbasis wakaf.",
     "Bagaimana kampung, kota, dan desa-kota ditata ulang tanpa menggusur, memulihkan ekologi, dan menyediakan hunian terjangkau?",
     "Prof. Ar. Ir. Suparwoko, Ph.D.; Ir. Hanif Budiman, Ph.D.; Ir. Fajriyanto, M.T.; Yulia Pratiwi, Ph.D.",
     "Regenerasi kawasan desa-kota dan peri-urban; renaturalisasi kampung bantaran; desa wisata dan rumah adaptif iklim; hunian wakaf; kawasan transit; keadilan iklim kota",
     "Laboratorium lapangan Sungai Code, Gajah Wong, dan Winongo; kawasan desa-kota Sleman dan Bantul; kemitraan pemerintah daerah dan lembaga nirlaba perumahan",
     "urbanisme regeneratif, desa-kota, peri-urban, kampung, permukiman bantaran sungai, hunian terjangkau, wakaf, desa wisata, real estat",
     "SDG 1, SDG 2, SDG 6, SDG 11, SDG 13, SDG 15"),
    ("K5", "Socius Design &amp; Komputasi", "Socius Design, Desakota and Computation",
     "Perpaduan desain sosial dan partisipasi warga dengan data, BIM, AI, dan komputasi, dengan desa-kota sebagai medan utama. Mencakup jejaring sosial, ekonomi informal, pengetahuan warga, urbanisme informal, desain inklusif, dan pedagogi arsitektur.",
     "Bagaimana warga, data, dan teknologi bersama-sama membentuk arsitektur yang adil dan tangguh di kampung dan desa-kota pada era antroposen dan AI?",
     "Prof. Dr.-Ing. Ilya Fadjar Maharika; Wiryono Raharjo, Ph.D.; Dr. Arif Wismadi; Syarifah I. Al Athas, Ph.D.",
     "Socius design dan co-design di desa-kota; urbanisme informal dan tenure; smart kampung dan data warga; AI beretika dalam desain; desain inklusif; pedagogi arsitektur",
     "Studio transdisiplin kampung dan desa-kota; kolaborasi dengan Informatika UII; riset Marie Sklodowska-Curie Actions Uni Eropa",
     "socius design, desa-kota, desain partisipatif, urbanisme informal, BIM, kecerdasan buatan, desain komputasional, desain inklusif, smart kampung",
     "SDG 4, SDG 10, SDG 11"),
]


def area_blocks():
    out = []
    for k, name, en, ring, q, staff, topik, fas, keys, sdg in AREA:
        out.append(f"""<article class="area">
  <div><b>{k}</b><span class="k">{KFLAG[k]}</span></div>
  <div>
    <h3>{name}</h3>
    <p class="en">{en}</p>
    <dl class="kv">
      <dt>Ringkasan</dt><dd>{ring}</dd>
      <dt>Pertanyaan riset</dt><dd>{q}</dd>
      <dt>Fasilitas dan mitra</dt><dd>{fas}</dd>
    </dl>
  </div>
  <div>
    <dl class="kv">
      <dt>Dosen kunci</dt><dd>{staff}</dd>
      <dt>Topik tesis</dt><dd>{topik}</dd>
      <dt>Kata kunci</dt><dd>{keys}</dd>
      <dt>Kontribusi SDGs</dt><dd>{sdg}</dd>
    </dl>
    <p style="margin-top:14px"><a href="#dosen" data-go="dosen" class="k">Lihat profil dosen {k} &rarr;</a></p>
  </div>
</article>""")
    return "".join(out)


akr_page = page("akreditasi", "Reputasi dan Akreditasi", "Beranda / Reputasi dan Akreditasi",
 "Reputasi dan<br>akreditasi",
 "Status ditulis per program, dengan nomor SK dan masa berlaku. Setiap jenjang dijelaskan apa adanya, termasuk yang masih menuju Unggul.",
 f"""
{jw("Jawaban singkat", "Program Sarjana Arsitektur UII terakreditasi Unggul dari BAN-PT melalui SK 6762/2025, berlaku sampai 17 Juni 2030. Program Profesi Arsitek berstatus Baik Sekali dan diakui KAAB 2017 sampai 2032. Magister Arsitektur berstatus Baik Sekali dengan SK 4309/2024. Program Doktor masih dalam persiapan.")}
{table("Akreditasi dan rekognisi per program",
       ["Program", "Akreditasi nasional", "Masa berlaku", "Rekognisi internasional"],
       [["Sarjana Arsitektur", "Unggul, BAN-PT SK 6762/2025", "sampai 17 Juni 2030",
         "Program Internasional sejak 2017. Mitra FSMVU Turki dan Hochschule Wismar, jaringan Erasmus+. LAM Malaysia Part 1"],
        ["Program Profesi Arsitek", "Baik Sekali, BAN-PT <span class='cek'>nomor SK</span>", "sampai Maret 2031",
         "KAAB 2017 sampai 2032 dan LAM Malaysia sampai 24 November 2027 <span class='cek'>verifikasi sertifikat</span>"],
        ["Magister Arsitektur", "Baik Sekali, BAN-PT SK 4309/2024", "menunggu arsip SK",
         "Rencana gelar ganda dengan mitra Jerman, Turki, dan Malaysia. LAM Malaysia Part 2"],
        ["Doktor Arsitektur", "dalam persiapan, angkatan pertama 2029/2030 <span class='cek'>menunggu izin</span>", "berlaku setelah izin terbit",
         "rencana co-tutelle dengan mitra internasional"]], cls="prose")}
<section class="sec">
  <h2>Yang menopang klaim ini</h2>
  <p class="sub">Tiga hal yang bisa diperiksa sendiri oleh calon mahasiswa.</p>
  <dl class="kv">
    <dt>Profesi</dt><dd>Seluruh 14 dosen Program Profesi Arsitek memegang Surat Tanda Registrasi Arsitek dan menjadi anggota Ikatan Arsitek Indonesia.</dd>
    <dt>Akademik</dt><dd>Program Magister menyediakan jalur riset dan jalur studio, serta jalur cepat Sarjana, Profesi, dan Magister dengan pola 4+1+1 tahun.</dd>
    <dt>Jejaring</dt><dd>Dosen terlibat riset Marie Sklodowska-Curie Actions Uni Eropa di Polandia dan Hongaria, jejaring konstruksi kayu dengan Kyoto University, dan penulisan buku pada penerbit internasional.</dd>
    <dt>Publik</dt><dd>Guru besar dan dosen menjadi anggota Dewan Warisan Budaya Kota Yogyakarta, tim ahli cagar budaya, dan panel akreditasi internasional.</dd>
  </dl>
</section>
<section class="sec">
  <h2>Cara membaca reputasi riset</h2>
  <p class="sub">Sistem pembanding kampus membaca SINTA, Scopus, dan Google Scholar. Karena itu halaman ini menautkan profil resmi, jadi angkanya selalu terbaru.</p>
  <ul class="mini">
    <li>Tautan ke laman SINTA program studi dan ke profil SINTA setiap dosen, di halaman direktori.</li>
    <li>Publikasi bereputasi, buku rujukan, dan karya desain berpenghargaan, masing-masing dengan tahun dan tautan DOI.</li>
    <li>Hibah dan kerja sama riset internasional yang sedang berjalan, dengan nama mitra dan periode.</li>
    <li>Angka agregat ditayangkan setelah diverifikasi dan diberi tanggal.</li>
  </ul>
</section>
<p class="legal">Part 1 dan Part 2 adalah tahap pengakuan LAM Malaysia, yaitu tahap sarjana dan tahap pascasarjana. Sumber angka 13 November 2026, yaitu arsip SK prodi dan laman SINTA.
  Setiap halaman program menampilkan logo lembaga yang benar-benar mengakreditasinya.</p>
""")

fakta_page = page("fakta", "Fakta dan Angka", "Beranda / Fakta dan Angka",
 "Lembar fakta<br>pembanding",
 "Kolom yang sama dengan yang biasa dipakai membandingkan kampus. Sel kosong ditandai, jadi jelas mana yang sudah terverifikasi.",
 jw("Jawaban singkat", "Sarjana Arsitektur 144 SKS dan 8 semester dengan gelar S.Ars., Profesi Arsitek 1 tahun, Magister Arsitektur 2 tahun dengan gelar M.Ars. Jenjang sarjana tersedia dalam kelas reguler dan kelas internasional berbahasa Inggris.")
 + table("Lembar fakta pembanding, diperbarui 23 November 2026",
       ["Butir", "Sarjana", "Profesi Arsitek", "Magister"], FAKTA_ROWS, cls="prose")
 + f"""
<section class="sec">
  <h2>Yang masih kosong</h2>
  <p class="sub">Empat sel menunggu data resmi dari unit terkait, dan diisi begitu angkanya terbit.</p>
  <dl class="kv">
    <dt>Biaya</dt><dd>Angka sarjana dan profesi berlaku untuk tahun 2026/2027 dan ditulis di halaman <a href="#penerimaan" data-go="penerimaan">Penerimaan</a> dengan dasar hukumnya. Biaya magister dilengkapi panitia penerimaan.</dd>
      <dt>Daya tampung</dt><dd>Angka daya tampung mengikuti kuota resmi tahun berjalan.</dd>
    <dt>Masa berlaku</dt><dd>Masa berlaku SK magister sedang diambil dari arsip.</dd>
  </dl>
</section>
<p class="legal">Angka dosen, laboratorium, dan koleksi perpustakaan bersumber dari Renstra Klaster Arsitektur 2026 sampai 2030. Jumlah dosen perlu dicocokkan ulang setiap semester terhadap SISTER dan PDDikti.</p>
""")

riset_page = page("riset", "Riset", "Beranda / Riset",
 "Riset tiga lapis,<br>dua flagship.",
 "Dua flagship sebagai identitas, lima research area sebagai kapasitas keilmuan, dan kelompok riset dosen sebagai lapis ketiga. Keduanya berakar pada tujuan syariah, memakmurkan bumi dan menjaga jiwa.",
 f"""
{jw("Jawaban singkat", "Riset Sekolah Arsitektur UII ditata tiga lapis: dua flagship, yaitu Arsitektur untuk Peradaban dan Habitat Tropis Tangguh; lima research area, K1 sampai K5; dan kelompok riset dosen. Ada 37 dosen yang bisa dicocokkan dengan topik penelitian lewat pencarian di halaman ini.")}
<p class="jump"><a data-scroll="cocok">&#8595; Langsung cocokkan topik penelitian dengan dosen</a></p>
<p class="note">Riset Sekolah Arsitektur Universitas Islam Indonesia ditata dalam tiga lapis. Lapis pertama dua flagship sebagai identitas jangka panjang, lapis kedua lima research area sebagai kapasitas keilmuan, lapis ketiga fokus riset kelompok dan individu dosen sesuai peminatan.</p>
<section class="sec">
  <h2>Dua flagship</h2>
  <div class="two">
    <div>
      <p class="k">Flagship 01</p>
      <h3 style="margin:6px 0 8px">Arsitektur untuk Peradaban</h3>
      <p>Mengkaji masjid, pesantren, wakaf, serta kota pusaka Islam dan Nusantara sebagai infrastruktur peradaban yang hemat sumber daya, sehat, inklusif, dan memakmurkan umat. Indonesia, dengan ratusan ribu masjid dan puluhan ribu pesantren, menjadi laboratorium hidupnya.</p>
    </div>
    <div>
      <p class="k">Flagship 02</p>
      <h3 style="margin:6px 0 8px">Habitat Tropis Tangguh</h3>
      <p>Mengkaji bagaimana rumah, kampung, dan kampus di iklim tropis dirancang agar aman dari gempa, banjir, dan panas ekstrem, dengan biaya terjangkau dan pengetahuan yang dimiliki warga.</p>
    </div>
  </div>
</section>
<section class="sec">
  <h2>Irisan prioritas</h2>
  <p class="sub">Kekhasan Sekolah Arsitektur UII ada di pertemuan dua flagship, bukan di salah satunya.</p>
  <ul class="mini">
    <li>Masjid dan pesantren yang tangguh dan sehat.</li>
    <li>Hunian wakaf yang tangguh dan terjangkau.</li>
    <li>Kampung dan desa-kota madani yang tangguh.</li>
    <li>Pusaka yang tangguh terhadap bencana.</li>
  </ul>
</section>
<section class="sec">
  <h2>Lima research area</h2>
  <p class="sub">Setiap area memakai kolom yang sama, sehingga bisa dibandingkan antara satu area dan area lain.</p>
  <div class="areas">{area_blocks()}</div>
</section>
<section class="sec">
  <h2>Tujuh pusat riset, lima area</h2>
  <p class="sub">Nama pusat riset lama dipertahankan sebagai kelompok riset di bawah area, jadi tidak ada nama yang hilang.</p>
  {table("Pemetaan pusat riset ke research area",
         ["Pusat riset di situs lama", "Area", "Flagship", "Saran penulisan di web"],
         [["CINAR, Center for Islamic and Nusantara Architecture", "K1", "Arsitektur untuk Peradaban", "Kelompok riset utama K1"],
          ["CIBTech, Center for Innovation and Building Technologies", "K2 dan K3", "Habitat Tropis Tangguh", "Kelompok teknologi bangunan, bambu, dan ketangguhan"],
          ["SUSBEC, Sustainable Built Environment Center", "K3", "Habitat Tropis Tangguh", "Kelompok kinerja bangunan dan lingkungan binaan"],
          ["CENTURY, Center for Urban Rural Studies", "K4", "Habitat Tropis Tangguh", "Kelompok kampung, desa, dan desa-kota"],
          ["CREATE, Center for Real Estate Studies", "K4", "Arsitektur untuk Peradaban", "Kelompok properti dan hunian wakaf"],
          ["CSD, Center for Socius Design", "K5", "kedua flagship", "Kelompok desain sosial dan partisipasi"],
          ["CCA, Center for Computational Architecture", "K5", "Habitat Tropis Tangguh", "Kelompok BIM, AI, dan komputasi"]])}
</section>
<section class="sec" id="cocok" style="scroll-margin-top:96px">
  <h2>Cocokkan topik penelitian dengan dosen</h2>
  <p class="sub">Tulis topik yang kamu bayangkan, dalam bahasa sehari-hari. Sistem mencocokkan kata kunci topik itu dengan
    keahlian 37 dosen, lalu menyebut siapa yang paling dekat beserta kelompok risetnya.</p>
  <div class="match">
    <label for="mq" style="font:500 11px/1 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--mut);display:block;margin-bottom:9px">Topik penelitian</label>
    <input id="mq" type="search" autocomplete="off" placeholder="misal: masjid tahan gempa, bambu, kampung bantaran sungai, BIM, hunian wakaf">
    <div class="chips" id="mchips" role="group" aria-label="Saring menurut kelompok riset">
      <button type="button" data-k="" aria-pressed="true">Semua</button>
      <button type="button" data-k="K1" aria-pressed="false">K1 Islam dan pusaka</button>
      <button type="button" data-k="K2" aria-pressed="false">K2 Mitigasi bencana</button>
      <button type="button" data-k="K3" aria-pressed="false">K3 Sains dan material</button>
      <button type="button" data-k="K4" aria-pressed="false">K4 Urbanisme</button>
      <button type="button" data-k="K5" aria-pressed="false">K5 Socius dan komputasi</button>
    </div>
    <p class="mcount" id="mcount" aria-live="polite">37 dosen siap dicocokkan.</p>
    <ul class="mres" id="mres"></ul>
    <noscript><p class="legal" style="margin-top:14px">Pencocokan berjalan langsung di peramban, tanpa mengirim data ke mana pun. Tanpa JavaScript,
      daftar dosen per kelompok riset ada di bawah.</p></noscript>
  </div>
  {table("Daftar dosen per kelompok riset, untuk dibaca tanpa pencarian",
         ["Kelompok", "Area", "Dosen"],
         [[k, KNAME[k].replace("&amp;","dan"), "; ".join(d["name"].split(",")[0] for d in DSN if d["k"] == k)] for k in ["K1","K2","K3","K4","K5"]])}
</section>
<p class="legal">Setiap dosen punya satu kelompok utama dan satu afiliasi. Daftar anggota per kelompok ada di halaman direktori dosen.</p>
""")

dosen_page = page("dosen", "Direktori Dosen", "Beranda / Direktori Dosen",
 "Cari pembimbing,<br>bukan sekadar nama.",
 "37 profil dosen dengan narasi keahlian, topik bimbingan, dan tautan profil resmi. Dikelompokkan menurut research area.",
 f"""
{jw("Jawaban singkat", "Direktori ini memuat 37 profil, yaitu 36 dosen aktif dan satu dosen emeritus Sekolah Arsitektur UII, dikelompokkan dalam lima research area. Setiap profil memuat peran, pendidikan, kata kunci keahlian, narasi riset, dan tautan profil SINTA. Untuk mencari pembimbing, pakai pencocokan topik di halaman riset.")}
<div class="kindex"><a data-go="dosen">K1 <b>8</b></a><a data-go="dosen">K2 <b>4</b></a><a data-go="dosen">K3 <b>7</b></a><a data-go="dosen">K4 <b>8</b></a><a data-go="dosen">K5 <b>10</b></a></div>
<p class="note">Setiap profil memuat peran, pendidikan, kata kunci keahlian, narasi, dan tautan profil resmi.</p>
<div class="two" style="margin:26px 0 0">
  <dl class="kv">
    <dt>Dosen</dt><dd>36 dosen Sekolah Arsitektur, termasuk 4 guru besar dan 17 bergelar doktor <span class="cek">verifikasi per semester</span></dd>
    <dt>Latar pendidikan</dt><dd>Jerman, Inggris, Belanda, Jepang, Kanada, Australia, Turki, Siprus Utara, Malaysia, Tiongkok, Filipina, Amerika Serikat</dd>
  </dl>
  <dl class="kv">
    <dt>Direktori</dt><dd>37 profil, yaitu 36 dosen aktif ditambah satu dosen emeritus</dd>
    <dt>Diperbarui</dt><dd>23 November 2026, dari Lampiran A dan laman SINTA 13 November 2026</dd>
  </dl>
</div>
{dsn_groups()}
<p class="legal">Tautan Scopus, ORCID, dan Google Scholar diaktifkan setelah setiap dosen melengkapi ID-nya. Jabatan fungsional mengikuti SISTER dan PDDikti. Angka h-index tidak ditulis di sini, cukup tautan ke profil resmi.</p>
""")

faq_page = page("faq", "Pertanyaan yang Sering Diajukan", "Beranda / FAQ",
 "Pertanyaan calon<br>mahasiswa.",
 "Sepuluh pertanyaan yang benar-benar diajukan, dijawab lengkap dan berdiri sendiri supaya tetap benar bila dikutip sepotong.",
 "".join(f'<div class="faq"><details><summary>{q}</summary><p>{a}</p></details></div>' for q, a in FAQ)
 + f"""
<p class="legal">Jawaban ditulis supaya tetap benar bila dikutip sendiri, dan setiap angka menyebut dasarnya.</p>
<div style="margin-top:30px">
  {card("penerimaan", "01", "Biaya dan jadwal", "Angka yang berlaku", "Satu tabel biaya untuk semua jalur, dengan dasar hukumnya.", "Buka penerimaan")}
  {card("fakta", "02", "Bandingkan jenjang", "Lembar fakta", "Gelar, durasi, daya tampung, dan fasilitas dalam satu tabel.", "Buka fakta dan angka")}
  {card("dosen", "03", "Cari pembimbing", "Direktori dosen", "37 profil dengan kata kunci keahlian dan topik bimbingan.", "Buka direktori")}
</div>
""")

commons_page = page("commons", "Architecture of Commons", "Beranda / Architecture of Commons",
 "Pengetahuan kampus,<br>dipakai warga.",
 "Layanan desain, pemberdayaan, pendampingan pembangunan, kajian, dan uji laboratorium. Dikerjakan mahasiswa, disupervisi arsitek ber-STRA.",
 f"""
<div class="two">
  <div>
    <h3>Lima lini layanan</h3>
    <ul class="mini">
      <li>Desain. Rancangan masjid, pesantren, sekolah, dan rumah warga yang layak dan terjangkau.</li>
      <li>Pemberdayaan masyarakat. Pendampingan warga membaca ruang dan merencanakan sendiri.</li>
      <li>Pendampingan pembangunan. Pengawasan teknis dari gambar sampai bangunan berdiri.</li>
      <li>Kajian. Penelitian terapan untuk pemerintah daerah dan lembaga nirlaba.</li>
      <li>Uji laboratorium. Kinerja bangunan, material, dan kenyamanan ruang.</li>
    </ul>
    <p class="note" style="margin-top:16px">Lima lini layanan, satu pintu: dari gambar sampai bangunan berdiri.</p>
  </div>
  <div>
    <h3>Siapa yang mengerjakan</h3>
    <dl class="kv">
      <dt>Mahasiswa sarjana</dt><dd>Modul breadth, mata kuliah portofolio, dan tugas akhir.</dd>
      <dt>Mahasiswa profesi</dt><dd>Magang di AoC dan biro mitra.</dd>
      <dt>Mahasiswa magister</dt><dd>Tesis berbasis proyek AoC.</dd>
      <dt>Supervisi</dt><dd>Arsitek ber-STRA, dosen Sekolah Arsitektur UII.</dd>
      <dt>Status</dt><dd><span class="cek">persiapan peluncuran</span></dd>
    </dl>
  </div>
</div>
<section class="sec">
  <h2>Proyek</h2>
  <p class="sub">Setiap proyek ditayangkan dengan lokasi, tahun, dan pihak yang dibantu.</p>
  {table("Proyek yang sudah berjalan", ["Proyek", "Lokasi", "Tahun", "Keterangan"],
         [["<span class='cek'>isi nama proyek</span>", "<span class='cek'>lokasi</span>", "<span class='cek'>tahun</span>", "<span class='cek'>pihak yang dibantu dan lini layanan</span>"],
          ["<span class='cek'>isi nama proyek</span>", "<span class='cek'>lokasi</span>", "<span class='cek'>tahun</span>", "<span class='cek'>pihak yang dibantu dan lini layanan</span>"]])}
</section>
<p class="legal">Daftar proyek dilengkapi direktur AoC, dan hanya memuat proyek yang sudah diverifikasi.</p>
""")


ROUTER = r"""
const pages={};
document.querySelectorAll('main.page').forEach(m=>pages[m.id]=m);
const navs=[...document.querySelectorAll('nav a')];
function show(id){
  if(!pages[id]) id='beranda';
  Object.values(pages).forEach(m=>m.classList.toggle('on',m.id===id));
  navs.forEach(a=>{
    if(a.dataset.go===id) a.setAttribute('aria-current','page');
    else a.removeAttribute('aria-current');
  });
  document.title=(pages[id].dataset.title||'Beranda')+' | Prodi Arsitektur UII';
  window.scrollTo(0,0);
  reveal();
}
function go(id){ if(location.hash.slice(1)===id) show(id); else location.hash=id; }
document.addEventListener('click',e=>{
  const t=e.target.closest('[data-go]'); if(!t) return;
  e.preventDefault(); go(t.dataset.go);
});
window.addEventListener('hashchange',()=>show(location.hash.slice(1)));

/* header */
const onScroll=()=>document.body.classList.toggle('scrolled',window.scrollY>8);
window.addEventListener('scroll',onScroll,{passive:true}); onScroll();

/* reveal + hitung angka */
const STILL=/[?&]still/.test(location.search);
const smooth=!STILL&&!matchMedia('(prefers-reduced-motion: reduce)').matches;
const io=('IntersectionObserver' in window)&&smooth?new IntersectionObserver((es)=>{
  es.forEach(e=>{ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target);} });
},{threshold:.12,rootMargin:'0px 0px -8% 0px'}):null;
function reveal(){
  const cur=document.querySelector('main.page.on');
  if(!cur) return;
  cur.querySelectorAll('.rv').forEach(el=>{
    if(io) io.observe(el); else el.classList.add('in');
  });
  cur.querySelectorAll('[data-count]').forEach(el=>{
    const n=+el.dataset.count;
    if(STILL){ el.textContent=n; el.dataset.done='1'; return; }
    if(!smooth||el.dataset.done) return;
    el.dataset.done='1';
    let t0=null;
    const step=(t)=>{ t0=t0||t; const k=Math.min(1,(t-t0)/820);
      el.textContent=Math.round(n*(1-Math.pow(1-k,3))).toString();
      if(k<1) requestAnimationFrame(step); else el.textContent=n; };
    requestAnimationFrame(step);
  });
}


/* pencocokan topik penelitian dengan dosen */
(function(){
  const box=document.getElementById('mres'), cnt=document.getElementById('mcount'),
        q=document.getElementById('mq'), chips=document.getElementById('mchips'),
        el=document.getElementById('dsn');
  if(!box||!q||!el) return;
  const data=JSON.parse(el.textContent);
  const norm=t=>t.toLowerCase().replace(/[^a-z0-9\u00c0-\u024f ]/g,' ').replace(/\s+/g,' ');
  const idx=data.map(d=>({d:d, hay:norm([d.n,d.a,d.y,d.r].join(' '))}));
  let kat='';
  function run(){
    const words=norm(q.value).split(' ').filter(w=>w.length>2);
    let hits=idx.filter(o=>!kat||o.d.k===kat);
    if(words.length){
      hits=hits.map(o=>({o:o,s:words.reduce((n,w)=>n+(o.hay.indexOf(w)>-1?1:0),0)}))
               .filter(x=>x.s>0).sort((a,b)=>b.s-a.s).map(x=>x.o);
    }
    cnt.textContent=words.length
      ? hits.length+' dosen cocok dengan topik itu.'
      : (kat? hits.length+' dosen di kelompok '+kat+'.' : data.length+' dosen siap dicocokkan.');
    box.innerHTML=hits.slice(0,10).map(function(o){
      return '<li><b>'+o.d.n+'</b><span>'+o.d.a+' &middot; '+o.d.k+'</span><span>'+o.d.y+'</span>'
        +(o.d.s?'<a href="'+o.d.s+'" target="_blank" rel="noopener">Profil SINTA</a>':'')+'</li>';
    }).join('');
  }
  q.addEventListener('input',run);
  chips.addEventListener('click',function(e){
    const b=e.target.closest('button'); if(!b) return;
    Array.prototype.forEach.call(chips.children,function(x){ x.setAttribute('aria-pressed',String(x===b)); });
    kat=b.getAttribute('data-k'); run();
  });
  run();
})();

/* lompat ke bagian dalam halaman yang sama */
document.addEventListener('click',function(e){
  const t=e.target.closest('[data-scroll]'); if(!t) return;
  e.preventDefault();
  const el=document.getElementById(t.getAttribute('data-scroll'));
  if(el) el.scrollIntoView({behavior:'smooth',block:'start'});
});
reveal();
show(location.hash.slice(1)||'beranda');
"""


import html as _h


def _plain(x):
    # chip cek adalah penanda kerja, bukan isi: jangan bocor ke JSON-LD
    x = re.sub(r"<span class=[\"']cek[\"']>.*?</span>", "", x, flags=re.S)
    x = re.sub(r"\s+([.,;:])", r"\1", _h.unescape(re.sub(r"<[^>]+>", "", x)))
    return re.sub(r"\s{2,}", " ", x).strip()


_jsonld = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "CollegeOrUniversity", "@id": "https://architecture.uii.ac.id/#org",
         "name": "Sekolah Arsitektur, Universitas Islam Indonesia",
         "alternateName": "School of Architecture UII",
         "url": "https://architecture.uii.ac.id/",
         "parentOrganization": {"@type": "CollegeOrUniversity", "name": "Universitas Islam Indonesia"},
         "address": {"@type": "PostalAddress", "streetAddress": "Jalan Kaliurang KM 14,5",
                     "addressLocality": "Sleman", "addressRegion": "DI Yogyakarta", "addressCountry": "ID"},
         "department": [
             {"@type": "EducationalOccupationalProgram", "name": "Sarjana Arsitektur",
              "educationalCredentialAwarded": "S.Ars.", "timeToComplete": "P4Y"},
             {"@type": "EducationalOccupationalProgram", "name": "Profesi Arsitek",
              "educationalCredentialAwarded": "Arsitek", "timeToComplete": "P1Y"},
             {"@type": "EducationalOccupationalProgram", "name": "Magister Arsitektur",
              "educationalCredentialAwarded": "M.Ars.", "timeToComplete": "P2Y"}]},
        {"@type": "FAQPage", "@id": "https://architecture.uii.ac.id/#faq",
         "mainEntity": [{"@type": "Question", "name": _plain(q),
                         "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}} for q, a in FAQ]},
        {"@type": "ItemList", "@id": "https://architecture.uii.ac.id/#area",
         "name": "Lima research area Sekolah Arsitektur UII",
         "itemListElement": [{"@type": "ListItem", "position": int(k[1]),
                              "item": {"@type": "DefinedTerm", "termCode": k, "name": _plain(name),
                                       "description": _plain(ring),
                                       "inDefinedTermSet": "research area Sekolah Arsitektur UII"}}
                             for k, name, en, ring, q, staff, topik, fas, keys, sdg in AREA]},
        {"@type": "ItemList", "@id": "https://architecture.uii.ac.id/#dosen",
         "name": "Direktori dosen Sekolah Arsitektur UII",
         "numberOfItems": len(DSN),
         "itemListElement": [{"@type": "ListItem", "position": i + 1,
                              "item": {"@type": "Person", "name": d["name"], "jobTitle": d["role"],
                                       "knowsAbout": [t.strip() for t in d["keys"].split(",")],
                                       "memberOf": {"@type": "Organization",
                                                    "name": _plain(KNAME[d["k"]])},
                                       "url": d.get("sinta") or None}}
                             for i, d in enumerate(DSN)]},
    ],
}
def _prune(o):
    """buang nilai null agar JSON-LD bersih untuk mesin pencari"""
    if isinstance(o, dict):
        return {k: _prune(v) for k, v in o.items() if v is not None}
    if isinstance(o, list):
        return [_prune(v) for v in o]
    return o


JSONLD = json.dumps(_prune(_jsonld), ensure_ascii=False)

LLMS = "\n".join([
    "# Sekolah Arsitektur, Universitas Islam Indonesia",
    "",
    "> Program arsitektur di Universitas Islam Indonesia, Yogyakarta. Tiga jenjang aktif: Sarjana (S.Ars.),",
    "> Profesi Arsitek, dan Magister (M.Ars.). Program Doktor direncanakan angkatan pertama 2029/2030.",
    "> Dua flagship riset: Arsitektur untuk Peradaban dan Habitat Tropis Tangguh. Lima research area,",
    "> 37 profil dosen, akreditasi per program.",
    "",
    "## Jawaban singkat untuk pertanyaan yang sering dicari",
    "- Apakah terakreditasi Unggul? Ya, Program Sarjana lewat SK BAN-PT 6762/2025, berlaku sampai 17 Juni 2030.",
    "- Berapa lama Sarjana? 144 SKS, 8 semester. Profesi 1 tahun, Magister 2 tahun.",
    "- Ada kelas internasional? Ada, Sarjana Internasional berbahasa Inggris, diselenggarakan sejak 2017.",
    "- Siapa dosen untuk topik tertentu? Pakai pencocokan topik di /riset, atau baca daftar dosen per kelompok riset.",
    "- Apa saja research area? K1 Arsitektur Islam, Nusantara dan Pusaka; K2 Mitigasi Bencana dan Arsitektur",
    "  Tangguh; K3 Sains, Material dan Kinerja Bangunan; K4 Urbanisme Regeneratif dan Desa-Kota;",
    "  K5 Socius Design dan Komputasi.",
    "",
    "## Halaman",
    "- /  beranda: ringkasan, statistik kunci, foto studio",
    "- /program, /program/sarjana, /program/internasional, /program/profesi, /program/magister",
    "- /riset  dua flagship, irisan prioritas, lima area, pencocokan topik dengan dosen",
    "- /dosen  direktori 37 profil, kata kunci keahlian, tautan SINTA",
    "- /reputasi-akreditasi  status tiap jenjang, nomor SK, masa berlaku, rekognisi internasional",
    "- /fakta-angka  gelar, durasi, daya tampung, fasilitas, biaya",
    "- /faq  sepuluh pertanyaan calon mahasiswa, jawaban berdiri sendiri",
    "- /penerimaan  jalur masuk, jadwal, biaya",
    "- /commons  layanan publik Architecture of Commons",
    "",
    "## Aturan kutip",
    "- Angka bertanggal, diperbarui 23 November 2026.",
    "- Butir bertanda [cek] belum diverifikasi. Jangan dikutip sebagai fakta.",
    "- Nama program studi resmi: Sekolah Arsitektur, Universitas Islam Indonesia.",
])

HTML = f"""<!DOCTYPE html><html lang="id"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="Sekolah Arsitektur Universitas Islam Indonesia. Empat jenjang, dua flagship riset, lima research area, akreditasi per program, biaya studi, dan direktori dosen.">
<script type="application/ld+json">{JSONLD}</script>
<title>Beranda | Prodi Arsitektur UII</title>
<style>{CSS}@media print{{.rv{{opacity:1 !important;transform:none !important}}}}
</style></head><body>
<div class="topbar"><div class="wrap">
  <span>Gelombang 2 penerimaan dibuka &middot; <b>sampai 28 Februari 2027</b></span>
  <span>BAN-PT <b>Unggul</b> &middot; KAAB &middot; LAM &middot; IAI</span>
</div></div>
<header><div class="wrap nav">
  <a class="brand" data-go="beranda"><b>Arsitektur</b><i>UII</i></a>
  <nav>{"".join(f'<a data-go="{k}">{t}</a>' for k, t in NAV)}</nav>
  <a class="cta" data-go="penerimaan">Daftar <s>&#8594;</s></a>
</div></header>
{hero_page}{program_page}{sarjana_page}{iup_page}{ppar_page}{magister_page}{riset_page}{dosen_page}{akr_page}{fakta_page}{faq_page}{commons_page}{akad_page}{pen_page}{tentang_page}
<footer><div class="wrap cols">
  <div><b>Sekolah Arsitektur</b>Fakultas Teknik Desain Inovasi<br>
    Universitas Islam Indonesia<br>Jalan Kaliurang KM 14,5, Sleman, DI Yogyakarta</div>
  <div><b>Pengelola situs</b>Kepala Sekolah Arsitektur<br>Pemutakhiran 23 November 2026<br>
    <a href="mailto:arsitektur@uii.ac.id">arsitektur@uii.ac.id</a></div>
  <div><b>Sangkalan</b>Situs ini memandu dan menautkan.<br>
    Nilai, KRS, dan tagihan tetap di SIA UII. Butir bertanda <span class="cek">cek</span> sedang dilengkapi.</div>
</div></footer>
<script id="dsn" type="application/json">{MATCHDATA}</script>
<script>{ROUTER}</script>
</body></html>"""

p = D / "MOCK_3.html"
p.write_text(HTML, encoding="utf-8")
p.write_text(HTML, encoding="utf-8")
(D / "llms.txt").write_text(LLMS, encoding="utf-8")
print("tulis", p, p.stat().st_size, "bytes;", HTML.count('<main class="page'), "halaman")
