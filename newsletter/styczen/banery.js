const {chromium}=require('playwright');const path=require('path');
const D='file://'+__dirname+'/';
const H=[
 ['tydzien-1-zostaw','Newsletter · styczeń','Zostaw,<br><em>ja to zrobię.</em>','Powiedziane po raz 4712. W tym roku.','foto-krolowa-pranie.jpg'],
 ['tydzien-2-teczka','Newsletter · styczeń','Teczka:<br><em>moje plany</em>','Status: na później. Termin: kiedyś.','foto-ministerstwo.jpg'],
 ['tydzien-3-instrukcja','Newsletter · styczeń','Instrukcja<br><em>obsługi życia</em>','Do pralki dołączono. Do życia – nie.','foto-instrukcja.jpg'],
 ['tydzien-4-warsztat','Zaproszenie na warsztat','Jedno krzesło<br><em>jest wolne.</em>','Herbata już nalana.','foto-herbata.jpg'],
];
const css=`@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Manrope:wght@400;700&display=swap');
*{margin:0;box-sizing:border-box}body{width:600px;height:260px;background:#141110}
.h{position:relative;width:600px;height:260px;overflow:hidden;background:#141110;color:#f5efe5;font-family:Manrope}
.h img{position:absolute;right:0;top:0;width:70%;height:100%;object-fit:cover;object-position:right center}
.h:before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,#141110 0%,#141110 38%,#141110bb 52%,#14111000 72%)}
.t{position:absolute;z-index:2;left:36px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;width:330px}
.e{font-size:9.5px;letter-spacing:.25em;text-transform:uppercase;font-weight:700;color:#bca06d;display:flex;align-items:center;gap:9px}
.e:before{content:"";width:20px;height:1px;background:#bca06d}
h1{font-family:'Cormorant Garamond';font-weight:400;font-size:40px;line-height:.95;letter-spacing:-.03em;color:#bca06d;margin:14px 0 12px}
h1 em{color:#d7ba83}
p{font-family:'Cormorant Garamond';font-style:italic;font-size:17px;color:#ead5b2;line-height:1.2;max-width:250px}
.b{position:absolute;z-index:2;left:36px;bottom:16px;font-size:8px;letter-spacing:.2em;color:#8e8170}
.line{position:absolute;z-index:2;left:0;right:0;bottom:0;height:3px;background:linear-gradient(90deg,#bca06d,#632238)}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:600,height:260},deviceScaleFactor:2});
for(const [f,e,t,s,img] of H){await p.setContent(`<style>${css}</style><div class="h"><img src="data:image/jpeg;base64,${require('fs').readFileSync(path.join(__dirname,img)).toString('base64')}"><div class="t"><div class="e">${e}</div><h1>${t}</h1><p>${s}</p></div><div class="b">LET YOUR SOUL GLOW</div><div class="line"></div></div>`,{waitUntil:'networkidle'});await p.waitForTimeout(600);
await p.screenshot({path:path.join(__dirname,f+'.png')});}
await b.close()})();
