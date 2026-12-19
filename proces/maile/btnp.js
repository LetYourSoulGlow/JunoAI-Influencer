const {chromium}=require('playwright');
const B=[['przycisk-wchodze-do-gry','Wchodzę do swojej gry','g'],['przycisk-otwieram-plansze','Otwieram swoją planszę','g'],['przycisk-kontynuuje','Kontynuuję swoją partię','g'],['przycisk-koncze','Na tym etapie kończę','o'],['przycisk-zagladam-za-kurtyne','Zaglądam za kurtynę','g'],['przycisk-otwieram-tydzien','Otwieram ten tydzień','g']];
const css=`@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@700&display=swap');*{margin:0;box-sizing:border-box}body{background:transparent}
.b{display:inline-flex;align-items:center;justify-content:center;gap:22px;width:320px;height:56px;font-family:Manrope;font-weight:700;font-size:15px;letter-spacing:.01em}
.g{background:#bca06d;color:#141110;border:1px solid #bca06d}.o{background:#ffffff;color:#632238;border:1.5px solid #632238}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2});
for(const [f,t,c] of B){await p.setContent(`<style>${css}</style><div class="b ${c}">${t}${c=='g'?' <span>→</span>':''}</div>`,{waitUntil:'networkidle'});await p.waitForTimeout(300);
await p.locator('.b').screenshot({path:process.argv[2]+'/'+f+'.png',omitBackground:true});}
await b.close()})();
