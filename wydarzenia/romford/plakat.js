const {chromium}=require('playwright');const path=require('path');(async()=>{const b=await chromium.launch();
const bg='tlo-b.png';
const css=`@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Manrope:wght@400;700&display=swap');
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden}
.p{position:relative;width:1080px;height:1350px;background:#141110 url(${bg}) center 62%/cover;font-family:Manrope;color:#f5efe5;text-align:center}
.p:before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#141110f0 0,#14111099 30%,transparent 46%,transparent 70%,#141110e6 86%,#141110 100%)}
.t{position:absolute;left:0;right:0;top:78px;padding:0 90px}
.ey{font-size:20px;font-weight:700;letter-spacing:.3em;text-transform:uppercase;color:#bca06d}
h1{font-family:'Cormorant Garamond';font-weight:400;font-size:132px;line-height:.92;letter-spacing:-.02em;color:#f6ead6;margin:26px 0 24px}h1 em{color:#e2c48f}
.s{font-family:'Cormorant Garamond';font-style:italic;font-size:38px;line-height:1.2;color:#e6d8c6;max-width:820px;margin:auto}
.tags{margin-top:26px;font-size:19px;font-weight:700;letter-spacing:.28em;text-transform:uppercase;color:#bca06d}
.b{position:absolute;left:70px;right:70px;bottom:62px;border-top:1px solid #bca06d99;padding-top:30px}
.d{font-family:'Cormorant Garamond';font-size:52px;line-height:1.1;color:#f6ead6}.d span{color:#bca06d}
.w{margin-top:16px;font-size:20px;letter-spacing:.06em;color:#cdbfae}.w b{color:#f5efe5}`;
const h=`<style>${css}</style><div class="p"><div class="t"><div class="ey">Her United Collective zaprasza na warsztat</div><h1>To, co <em>niewidzialne</em></h1><p class="s">Co wpływa na nasze emocje, relacje i wybory,<br>choć często tego nie dostrzegamy.</p><div class="tags">Relacje · Emocje · Wybory</div></div><div class="b"><div class="d">Wtorek, 19 stycznia 2027 <span>·</span> 18:00 <span>·</span> Romford</div><div class="w">Prowadzi <b>Joanna Dorobisz</b> · Let Your Soul Glow</div></div></div>`;
require('fs').writeFileSync(path.join(__dirname,'plakat.html'),'<meta charset=utf-8>'+h);const p=await b.newPage({viewport:{width:1080,height:1350}});await p.goto('file://'+path.join(__dirname,'plakat.html'),{waitUntil:'networkidle'});await p.waitForTimeout(800);
await p.screenshot({path:path.join(__dirname,'romford-plakat-4x5.png')});
await p.setViewportSize({width:1080,height:1350});await b.close()})();
