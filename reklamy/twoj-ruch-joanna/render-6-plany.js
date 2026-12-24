const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:675},deviceScaleFactor:2});
const img=fs.readFileSync('6-plany-tlo.jpg').toString('base64');
await p.setContent(`<style>@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;1,500&family=Manrope:wght@500;700&display=swap');
*{margin:0;box-sizing:border-box}body{width:540px;height:675px}
.c{position:relative;width:540px;height:675px;overflow:hidden;background:url(data:image/jpeg;base64,${img}) center/cover}
.c:before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#0d0605f2 0%,#0d0605c0 22%,#0d060500 38%,#0d060500 78%,#0d0605d0 92%,#0d0605f0 100%)}
.top{position:absolute;top:26px;left:0;right:0;text-align:center;color:#f3e2bd}
.k{font:700 12px Manrope;letter-spacing:.42em}
h1{font:500 50px/1 'Cormorant Garamond';margin-top:14px;letter-spacing:-.01em}
h1 i{font-style:italic}
.s{font:italic 500 21px 'Cormorant Garamond';margin-top:10px;color:#e9d3a6}
.bot{position:absolute;bottom:22px;left:0;right:0;text-align:center;color:#f3e2bd}
.pr{font:500 27px Manrope}.br{font:700 10.5px Manrope;letter-spacing:.42em;margin-top:8px}
.tab{position:absolute;left:284px;top:393px;width:32px;white-space:nowrap;text-align:center;font:600 7px Georgia,serif;color:#24120a;letter-spacing:0}
</style><div class="c"><div class="top"><div class="k">TWÓJ RUCH</div><h1>Ile lat mają już<br><i>Twoje plany?</i></h1><div class="s">Niektóre osiągnęły już pełnoletność.</div></div>

<div class="bot"><div class="pr">5 dni online &nbsp;·&nbsp; £6.99</div><div class="br">LET YOUR SOUL GLOW</div></div></div>`,{waitUntil:'networkidle'});await p.waitForTimeout(900);
await p.screenshot({path:'6-plany.png'});await b.close()})();
