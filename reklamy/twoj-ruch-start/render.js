// Kreacje reklamowe wyzwania „Twój ruch” (start 29.12): 2 grafiki 4:5 + nakładka tekstu do rolki 9:16
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const R=path.join(__dirname,'..','..');
const S=[
 ['statyczna-1-zostaw','Zostaw,<br><em>ja to zrobię.</em>','Powiedziane po raz 4712. W tym roku.',R+'/newsletter/styczen/foto-krolowa-pranie.jpg','88%'],
 ['statyczna-2-role','Nie wszystkie role','są w Twoim rozmiarze.',R+'/grafiki/seria-krolowa/foto-szafa.jpg','50%'],
];
const font=`@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Manrope:wght@400;700&display=swap');`;
const css=font+`*{margin:0;box-sizing:border-box}body{width:540px;height:675px;background:#141110}
.h{position:relative;width:540px;height:675px;overflow:hidden;background:#141110;font-family:Manrope}
.h img{position:absolute;left:0;top:0;width:100%;height:60%;object-fit:cover}
.h:before{content:"";position:absolute;left:0;right:0;top:0;height:60%;z-index:1;background:linear-gradient(0deg,#141110 0%,#14111000 35%)}
.t{position:absolute;z-index:2;left:40px;right:40px;bottom:92px}
h1{font-family:'Cormorant Garamond';font-weight:400;font-size:50px;line-height:.95;letter-spacing:-.03em;color:#bca06d;margin:0 0 14px}
h1 em{color:#d7ba83}
p{font-family:'Cormorant Garamond';font-style:italic;font-size:21px;color:#ead5b2;line-height:1.2}
.o{position:absolute;z-index:2;left:40px;right:40px;bottom:30px;display:flex;justify-content:space-between;align-items:center;border-top:1px solid #bca06d55;padding-top:14px}
.o b{font-size:12.5px;letter-spacing:.06em;color:#f3e6d0;font-weight:700}.o b span{color:#bca06d}
.o i{font-style:normal;font-size:8.5px;letter-spacing:.2em;color:#8e8170}
.line{position:absolute;z-index:2;left:0;right:0;bottom:0;height:4px;background:linear-gradient(90deg,#bca06d,#632238)}`;
const offer=`<b>Wyzwanie „Twój ruch” <span>·</span> 5 dni <span>·</span> £6.99</b><i>LET YOUR SOUL GLOW</i>`;
const ov=font+`*{margin:0;box-sizing:border-box}body{width:540px;height:960px;background:transparent}
.v{position:relative;width:540px;height:960px;font-family:Manrope}
.g{position:absolute;left:0;right:0;top:470px;bottom:0;background:linear-gradient(180deg,#14111000 0,#141110 70px)}
.t{position:absolute;left:40px;right:40px;top:575px}
h1{font-family:'Cormorant Garamond';font-weight:400;font-size:60px;line-height:.95;letter-spacing:-.03em;color:#bca06d;margin:0 0 16px}
p{font-family:'Cormorant Garamond';font-style:italic;font-size:30px;color:#ead5b2;line-height:1.15}p em{color:#d7ba83}
.o{margin-top:30px;border-top:1px solid #bca06d55;padding-top:16px;font-size:15px;letter-spacing:.05em;color:#f3e6d0;font-weight:700}.o span{color:#bca06d}
.br{margin-top:10px;font-size:9px;letter-spacing:.22em;color:#8e8170}`;
(async()=>{const b=await chromium.launch();let p=await b.newPage({viewport:{width:540,height:675},deviceScaleFactor:2});
for(const [f,t,s,img,pos] of S){const d=fs.readFileSync(img).toString('base64');
await p.setContent(`<style>${css}</style><div class="h"><img style="object-position:${pos} center" src="data:image/jpeg;base64,${d}"><div class="t"><h1>${t}</h1><p>${s}</p></div><div class="o">${offer}</div><div class="line"></div></div>`,{waitUntil:'networkidle'});await p.waitForTimeout(700);
await p.screenshot({path:path.join(__dirname,f+'.png')});}
p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
await p.setContent(`<style>${ov}</style><div class="v"><div class="g"></div><div class="t"><h1>Pralka wiruje.</h1><p>Królowa <em>nie musi.</em></p><div class="o">Wyzwanie „Twój ruch” <span>·</span> 5 dni <span>·</span> £6.99</div><div class="br">LET YOUR SOUL GLOW</div></div></div>`,{waitUntil:'networkidle'});await p.waitForTimeout(700);
await p.screenshot({path:path.join(__dirname,'rolka-1-pralka-napis.png'),omitBackground:true});
await p.setContent(`<style>${ov}</style><div class="v"><div class="g"></div><div class="t"><h1>Czas dla siebie.</h1><p>Przewidywany termin realizacji: <em>nieustalony.</em></p><div class="o">Wyzwanie „Twój ruch” <span>·</span> 5 dni <span>·</span> £6.99</div><div class="br">LET YOUR SOUL GLOW</div></div></div>`,{waitUntil:'networkidle'});await p.waitForTimeout(700);
await p.screenshot({path:path.join(__dirname,'rolka-2-zegary-napis.png'),omitBackground:true});
await b.close()})();
