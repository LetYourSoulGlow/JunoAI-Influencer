const {chromium}=require('playwright');
const U='https://letyoursoulglow.net/wp-content/uploads/2026/12/';
const H=[
 ['00-witaj','Warsztat · 28 lutego 2027','Twoje <em>krzesło</em>','już na Ciebie czeka.','warsztat-herbata.jpg'],
 ['01-przypomnienie','Warsztat · niedziela, 28 lutego','Do <em>zobaczenia</em>','Herbata nalana. Plansza rozłożona.','warsztat-hero-fotel.webp'],
];
const css=`@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Manrope:wght@400;700&display=swap');
*{margin:0;box-sizing:border-box}body{width:600px;height:260px;background:#141110}
.h{position:relative;width:600px;height:260px;overflow:hidden;background:#141110;color:#f5efe5;font-family:Manrope}
.h img{position:absolute;right:0;top:0;width:62%;height:100%;object-fit:cover}
.h:before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,#141110 0%,#141110 40%,#141110cc 55%,#14111000 85%)}
.t{position:absolute;z-index:2;left:36px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;width:330px}
.e{font-size:9.5px;letter-spacing:.25em;text-transform:uppercase;font-weight:700;color:#bca06d;display:flex;align-items:center;gap:9px}
.e:before{content:"";width:20px;height:1px;background:#bca06d}
h1{font-family:'Cormorant Garamond';font-weight:400;font-size:58px;line-height:.9;letter-spacing:-.04em;color:#bca06d;margin:14px 0 12px;white-space:nowrap;display:inline-block}
h1 em{color:#d7ba83}
p{font-family:'Cormorant Garamond';font-style:italic;font-size:19px;color:#ead5b2;line-height:1.15}
.b{position:absolute;z-index:2;left:36px;bottom:16px;font-size:8px;letter-spacing:.2em;color:#8e8170}
.line{position:absolute;z-index:2;left:0;right:0;bottom:0;height:3px;background:linear-gradient(90deg,#bca06d,#632238)}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:600,height:260},deviceScaleFactor:2});
for(const [f,e,t,s,img] of H){await p.setContent(`<style>${css}</style><div class="h"><img src="${U+img}"><div class="t"><div class="e">${e}</div><div><h1>${t}</h1></div><p>${s}</p></div><div class="b">LET YOUR SOUL GLOW</div><div class="line"></div></div>`,{waitUntil:'networkidle'});await p.waitForTimeout(500);
const r=await p.evaluate(()=>{const h=document.querySelector('h1');let fs=58;while(h.getBoundingClientRect().width>360&&fs>36){fs--;h.style.fontSize=fs+'px'}const i=document.querySelector('img');return fs+' img:'+i.naturalWidth});console.log(f,r);
await p.screenshot({path:process.argv[2]+'/'+f+'.png'});}
await b.close()})();
