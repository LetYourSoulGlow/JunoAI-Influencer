(function(){var mf=document.querySelector('#om .mf');if(!mf)return;var pg=[].slice.call(mf.children).filter(function(e){return e.classList.contains('fr2')});if(pg.length<2)return;
pg.forEach(function(p){p.classList.remove('rv')});
var bk=document.createElement('div');bk.className='mbook rv';mf.parentNode.insertBefore(bk,mf);bk.appendChild(mf);
var ctl=document.createElement('div');ctl.className='ctl';ctl.innerHTML='<button type="button" class="pv" aria-label="Poprzednia strona">← Poprzednia</button><span class="cnt" aria-live="polite"></span><button type="button" class="nx" aria-label="Następna strona">Następna →</button>';bk.appendChild(ctl);
var h=document.createElement('p');h.className='hint';h.textContent='Kliknij kartkę albo przesuń palcem, żeby przewrócić stronę.';bk.appendChild(h);
var i=0,n=pg.length,pv=ctl.querySelector('.pv'),nx=ctl.querySelector('.nx'),cnt=ctl.querySelector('.cnt');
mf.classList.add('book');
function fit(){var m=0;pg.forEach(function(p){p.style.position='relative';p.style.inset='auto';m=Math.max(m,p.offsetHeight);p.style.position='';p.style.inset=''});var cap=Math.max(360,window.innerHeight-(window.innerWidth<700?150:170));mf.style.height=Math.min(m,cap)+'px'}
function z(){pg.forEach(function(p,k){p.style.zIndex=n-k})}
function show(){pg.forEach(function(p,k){var g=k<i;p.classList.toggle('gone',g);p.setAttribute('aria-hidden',k===i?'false':'true');if(g){setTimeout(function(){if(p.classList.contains('gone'))p.classList.add('hid')},900)}else p.classList.remove('hid')});cnt.textContent=(i+1)+' / '+n;pv.disabled=i===0;nx.disabled=i===n-1}
function go(k){if(k<0||k>=n||k===i)return;i=k;show()}
nx.addEventListener('click',function(){go(i+1)});pv.addEventListener('click',function(){go(i-1)});
pg.forEach(function(p,k){p.addEventListener('click',function(e){if(e.target.closest('a'))return;var r=p.getBoundingClientRect();if(e.clientX-r.left<r.width*.3)go(i-1);else go(i+1)})});
var sx=null;mf.addEventListener('touchstart',function(e){sx=e.touches[0].clientX},{passive:true});mf.addEventListener('touchend',function(e){if(sx===null)return;var dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40)go(dx<0?i+1:i-1);sx=null});
bk.tabIndex=-1;bk.addEventListener('keydown',function(e){if(e.key==='ArrowRight')go(i+1);if(e.key==='ArrowLeft')go(i-1)});
z();show();fit();window.addEventListener('resize',fit);window.addEventListener('load',fit);mf.querySelectorAll('img').forEach(function(im){im.addEventListener('load',fit)});
})();
