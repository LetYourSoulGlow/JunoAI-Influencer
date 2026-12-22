const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const H=[
 ['fb-zegary','Czas dla siebie.','Przewidywany termin realizacji: <em>nieustalony.</em>','foto-zegary.jpg','50%'],
 ['fb-klucze','Odpowiedzialna<br>za wszystko.','Łącznie z rzeczami, o których jeszcze nie wie.','foto-klucze.jpg','50%'],
 ['fb-wniosek','Wniosek o wolne<br>popołudnie.','W trakcie rozpatrywania.','foto-wniosek.jpg','70%'],
 ['fb-lezak','Królestwo<br>przetrwało.','Sprawdzono empirycznie.','foto-lezak.jpg','45%'],
 ['fb-szafa','Nie wszystkie role','są w Twoim rozmiarze.','foto-szafa.jpg','50%'],
 ['fb-pralka','Pralka wiruje.','Królowa <em>nie musi.</em>','foto-pralka.jpg','50%'],
 ['fb-walizka','Cudze oczekiwania.','Nadbagaż.','foto-walizka.jpg','75%'],
];
const css=`@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Manrope:wght@400;700&display=swap');
*{margin:0;box-sizing:border-box}body{width:540px;height:675px;background:#141110}
.h{position:relative;width:540px;height:675px;overflow:hidden;background:#141110;font-family:Manrope}
.h img{position:absolute;left:0;top:0;width:100%;height:62%;object-fit:cover}
.h:before{content:"";position:absolute;left:0;right:0;top:0;height:62%;z-index:1;background:linear-gradient(0deg,#141110 0%,#14111000 35%)}
.t{position:absolute;z-index:2;left:40px;right:40px;bottom:58px}
h1{font-family:'Cormorant Garamond';font-weight:400;font-size:50px;line-height:.95;letter-spacing:-.03em;color:#bca06d;margin:0 0 14px}
h1 em{color:#d7ba83}
p{font-family:'Cormorant Garamond';font-style:italic;font-size:21px;color:#ead5b2;line-height:1.2}
.b{position:absolute;z-index:2;left:40px;bottom:24px;font-size:9px;letter-spacing:.2em;color:#8e8170}
.line{position:absolute;z-index:2;left:0;right:0;bottom:0;height:4px;background:linear-gradient(90deg,#bca06d,#632238)}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:675},deviceScaleFactor:2});
for(const [f,t,s,img,pos] of H){const d=fs.readFileSync(path.join(__dirname,img)).toString('base64');
await p.setContent(`<style>${css}</style><div class="h"><img style="object-position:${pos} center" src="data:image/jpeg;base64,${d}"><div class="t"><h1>${t}</h1><p>${s}</p></div><div class="b">LET YOUR SOUL GLOW</div><div class="line"></div></div>`,{waitUntil:'networkidle'});await p.waitForTimeout(600);
await p.screenshot({path:path.join(__dirname,f+'.png')});}
await b.close()})();
