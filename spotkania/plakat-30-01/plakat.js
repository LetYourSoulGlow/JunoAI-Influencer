const {chromium}=require('playwright');
function html(w,h,story){
let dots='';let seed=7;const rnd=()=>{seed=(seed*9301+49297)%233280;return seed/233280};
for(let i=0;i<(story?70:55);i++){const s=(2+rnd()*6).toFixed(1),o=(.25+rnd()*.75).toFixed(2);dots+=`<i style="left:${(rnd()*100).toFixed(1)}%;top:${(rnd()*100).toFixed(1)}%;width:${s}px;height:${s}px;opacity:${o}"></i>`}
return `<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&family=Manrope:wght@400;700&display=swap" rel="stylesheet"><style>
*{box-sizing:border-box;margin:0;padding:0}body{font-variant-numeric:lining-nums;font-feature-settings:"lnum";width:${w}px;height:${h}px;overflow:hidden;background:#141110;font-family:Manrope,sans-serif;color:#f3e6d0}
.bg{position:absolute;inset:-60px;background:url(https://letyoursoulglow.net/wp-content/uploads/2026/11/andrzejki-02.jpg) center 45%/cover;filter:blur(34px) saturate(1.25);opacity:.5}
.veil{position:absolute;inset:0;background:radial-gradient(ellipse 80% 60% at 50% 45%,#14111066,#141110e8 75%),linear-gradient(0deg,#141110 0%,transparent 35%)}
.l i{position:absolute;border-radius:50%;background:#ffd99a;box-shadow:0 0 10px 3px #ffcf7aa6,0 0 26px 8px #ffcf7a33}
.frame{position:absolute;inset:${story?60:44}px;border:1px solid #bca06d99}.frame:after{content:"";position:absolute;inset:10px;border:1px solid #bca06d33}
.c{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 ${story?110:100}px}
.eb{font-size:${story?24:20}px;font-weight:700;letter-spacing:.3em;text-transform:uppercase;color:#bca06d;display:flex;align-items:center;gap:18px}.eb:before,.eb:after{content:"";width:50px;height:1px;background:#bca06d}
.cup{margin:${story?70:44}px 0 ${story?40:26}px;filter:drop-shadow(0 0 18px #ffcf7a66)}
h1{font-family:"Cormorant Garamond",serif;font-weight:400;font-size:${story?118:104}px;line-height:.98;letter-spacing:-.03em}h1 em{color:#d7ba83}
.sub{font-family:"Cormorant Garamond",serif;font-style:italic;font-size:${story?46:40}px;color:#e7cda2;margin-top:${story?34:22}px}
.date{margin-top:${story?80:48}px;border-top:1px solid #bca06d80;border-bottom:1px solid #bca06d80;padding:${story?34:24}px ${story?20:10}px;width:100%}
.date .d{font-size:${story?27:23}px;font-weight:700;letter-spacing:.24em;text-transform:uppercase;color:#bca06d}
.date .big{font-family:"Cormorant Garamond",serif;font-size:${story?86:74}px;line-height:1.05;margin-top:8px}
.date .pl{font-size:${story?30:26}px;color:#e1d7cb;margin-top:10px}
.free{margin-top:${story?54:34}px;font-size:${story?28:24}px;color:#e1d7cb}.free b{color:#e7cda2}
.foot{margin-top:${story?70:38}px;font-size:${story?24:20}px;line-height:1.6;color:#bfb1a0}.foot b{color:#e7cda2;font-weight:700}
</style></head><body><div class="bg"></div><div class="veil"></div><div class="l" style="position:absolute;inset:0">${dots}</div><div class="frame"></div>
<div class="c"><div class="eb">Przestrzeń Kobiet · UK, Essex</div>
<svg class="cup" width="${story?120:96}" height="${story?120:96}" viewBox="0 0 24 24" fill="none" stroke="#e7cda2" stroke-width=".9" stroke-linecap="round"><path d="M4 9h12v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5V9z"/><path d="M16 11h1.5a2.5 2.5 0 0 1 0 5H16"/><path d="M8 3c0 1.5 1 1.5 1 3M12 3c0 1.5 1 1.5 1 3"/><path d="M3 21h14"/></svg>
<h1>Kawa, rozmowa<br><em>i wieczór dla siebie</em></h1><p class="sub">Spotkanie dla Polek w Essex</p>
<div class="date"><div class="d">Sobota · od 18:00</div><div class="big">30 stycznia 2027</div><div class="pl">Orleto Lounge, Basildon</div></div>
<p class="free"><b>Bezpłatnie</b> · płacisz tylko za swoją kawę</p>
<p class="foot">Możesz przyjść sama. Przywitam Cię przy stole.<br>Szczegóły w grupie <b>„Przestrzeń kobiet – UK, Essex”</b> na Facebooku<br>letyoursoulglow.net/spotkania</p></div></body></html>`}
(async()=>{const b=await chromium.launch();for(const [n,w,h,st] of [['plakat-spotkanie-30-01-post-4x5',1080,1350,0],['plakat-spotkanie-30-01-story-9x16',1080,1920,1]]){const p=await b.newPage({viewport:{width:w,height:h}});await p.setContent(html(w,h,st),{waitUntil:'networkidle'});await p.waitForTimeout(800);await p.screenshot({path:n+'.png'});}await b.close()})();
