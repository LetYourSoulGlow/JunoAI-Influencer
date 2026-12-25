const {chromium}=require('playwright');
let dots='';let seed=3;const rnd=()=>{seed=(seed*9301+49297)%233280;return seed/233280};
for(let i=0;i<40;i++){const s=(2+rnd()*5).toFixed(1),o=(.3+rnd()*.7).toFixed(2);dots+=`<i style="left:${(rnd()*100).toFixed(1)}%;top:${(rnd()*100).toFixed(1)}%;width:${s}px;height:${s}px;opacity:${o}"></i>`}
const html=`<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&family=Manrope:wght@400;700&display=swap" rel="stylesheet"><style>
*{box-sizing:border-box;margin:0;padding:0}body{font-variant-numeric:lining-nums;font-feature-settings:"lnum";width:836px;height:471px;overflow:hidden;background:#141110;font-family:Manrope,sans-serif;color:#f3e6d0}
.bg{position:absolute;inset:-50px;background:url(https://letyoursoulglow.net/wp-content/uploads/2026/11/andrzejki-02.jpg) center 45%/cover;filter:blur(26px) saturate(1.25);opacity:.45}
.veil{position:absolute;inset:0;background:linear-gradient(90deg,#141110f2 0%,#141110cc 55%,#14111088 100%)}
.l i{position:absolute;border-radius:50%;background:#ffd99a;box-shadow:0 0 8px 2px #ffcf7aa6,0 0 20px 6px #ffcf7a33}
.t{position:absolute;inset:18px;border:1px solid #bca06d;border-radius:4px;-webkit-mask:radial-gradient(circle 16px at 0 50%,#0000 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 16px at 100% 50%,#0000 98%,#000) right/51% 100% no-repeat}
.stub{position:absolute;top:18px;bottom:18px;left:612px;border-left:1px dashed #bca06d99}
.m{position:absolute;left:58px;top:52px;width:520px}
.eb{font-size:11px;font-weight:700;letter-spacing:.3em;text-transform:uppercase;color:#bca06d}
h1{font-family:"Cormorant Garamond",serif;font-weight:400;font-size:54px;line-height:.98;margin-top:14px;letter-spacing:-.02em}h1 em{color:#d7ba83}
.tag{display:inline-block;margin-top:20px;padding:7px 16px;border:1px solid #bca06d;background:#bca06d22;font-size:12px;font-weight:700;letter-spacing:.24em;text-transform:uppercase;color:#e7cda2}
.row{display:flex;gap:30px;margin-top:24px}.row div{font-size:13px;color:#e1d7cb;line-height:1.5}.row b{display:block;font-family:"Cormorant Garamond",serif;font-weight:500;font-size:25px;color:#f3e6d0;line-height:1.15}
.free{position:absolute;left:58px;bottom:40px;font-size:12px;color:#bfb1a0}.free b{color:#e7cda2}
.s{position:absolute;left:612px;right:18px;top:18px;bottom:18px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.s .eb{font-size:10px}.s .day{font-family:"Cormorant Garamond",serif;font-size:92px;line-height:1;color:#d7ba83;margin:6px 0 4px}.s .mo{font-size:13px;font-weight:700;letter-spacing:.25em;text-transform:uppercase;color:#e7cda2}.s .h{font-family:"Cormorant Garamond",serif;font-size:30px;margin-top:14px}
.sig{margin-top:22px;font-family:"Cormorant Garamond",serif;font-style:italic;font-size:18px;color:#d7ba83}.sig small{display:block;font-family:Manrope;font-style:normal;font-size:8px;letter-spacing:.28em;color:#bfb1a0;margin-top:2px}
</style></head><body><div class="bg"></div><div class="veil"></div><div class="l" style="position:absolute;inset:0">${dots}</div><div class="t"></div><div class="stub"></div>
<div class="m"><div class="eb">Przestrzeń Kobiet · UK, Essex</div><h1>Kawa, rozmowa<br><em>i wieczór dla siebie</em></h1><div class="tag">Twój darmowy bilet</div>
<div class="row"><div><b>sobota, 30.01.2027</b>start 18:00</div><div><b>Orleto Lounge</b>Basildon, obok kina Vue</div></div></div>
<div class="free"><b>Wstęp wolny</b> · płacisz tylko za to, co zamówisz</div>
<div class="s"><div class="eb">Bilet</div><div class="day">30</div><div class="mo">stycznia</div><div class="h">18:00</div><div class="sig">Joanna Dorobisz<small>LET YOUR SOUL GLOW</small></div></div>
</body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:836,height:471},deviceScaleFactor:2});await p.setContent(html,{waitUntil:'networkidle'});await p.waitForTimeout(600);await p.screenshot({path:'bilet-30-01.png'});await b.close()})();
