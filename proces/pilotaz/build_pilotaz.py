# Wstawia okienka pilotażu: "przed" (sesja I) i "po" (tydzień VI). Idempotentne (znaczniki PIL).
import re, sys
WP = '/home/user/JunoAI-Influencer/proces/wp/'
CSS = '''<style>#tr .pil{background:var(--black);color:var(--cream);padding:96px 0}#tr .pil .pw{width:min(720px,calc(100% - 48px));margin:auto}#tr .pil .pe{font-size:.69rem;font-weight:700;letter-spacing:.25em;text-transform:uppercase;color:var(--gold)}#tr .pil h2{font-family:var(--serif);font-weight:400;font-size:clamp(2.6rem,5vw,4rem);line-height:1.02;letter-spacing:-.02em;color:var(--cream);margin:14px 0 20px}#tr .pil h2 em{color:#d7ba83}#tr .pil .pl{color:#d1c5b6;max-width:620px}#tr .pil .pl+.pl{margin-top:1em}#tr .pil form{margin-top:30px;border:1px solid #bca06d66;background:#ffffff08;padding:30px 28px}#tr .pil .pq{display:block;font-family:var(--serif);font-size:1.45rem;line-height:1.25;color:#efe3cf;margin:24px 0 8px}#tr .pil .pq:first-child{margin-top:0}#tr .pil .pq small{font-family:var(--sans);font-size:.72rem;color:#b9ab98}#tr .pil textarea,#tr .pil input[type=text]{width:100%;font:inherit;font-size:1rem;padding:12px 14px;border:1px solid #bca06d80;background:#ffffff12;color:#fff;border-radius:0;display:block}#tr .pil textarea{min-height:90px;resize:vertical}#tr .pil ::placeholder{color:#cfc3b2;opacity:.7}#tr .pil textarea:focus,#tr .pil input:focus{outline:2px solid var(--gold);outline-offset:2px}#tr .pil .pch{display:flex;flex-wrap:wrap;gap:8px}#tr .pil .pch button{font:inherit;font-size:.88rem;padding:9px 15px;border:1px solid #bca06d99;background:transparent;color:#efe3cf;cursor:pointer;border-radius:0;line-height:1.4}#tr .pil .pch button:hover{border-color:var(--gold);background:#bca06d22;color:#fff}#tr .pil .pch button[aria-pressed=true],#tr .pil .pch button[aria-pressed=true]:hover,#tr .pil .pch button[aria-pressed=true]:focus{background:var(--gold);border-color:var(--gold);color:var(--black);font-weight:700;opacity:1}#tr .pil .php{position:absolute;left:-9999px;height:0;overflow:hidden}#tr .pil .pgo{display:inline-flex;align-items:center;gap:18px;margin-top:26px;padding:15px 25px;border:1px solid var(--gold);background:var(--gold);color:var(--black);font-weight:700;font-size:.85rem;cursor:pointer}#tr .pil .pgo:hover{background:#dfc79b}#tr .pil .pgo:disabled{opacity:.6;cursor:wait}#tr .pil .perr{color:#ffb4a8;font-size:.88rem;margin-top:10px;min-height:1em}#tr .pil .perr a{color:#e7cda2;text-decoration:underline}#tr .pil .pn{font-size:.78rem;color:#b9ab98;margin-top:14px;line-height:1.6}#tr .pil .pcard{margin-top:30px;background:var(--paper);color:var(--ink);border-left:3px solid var(--gold);padding:26px 28px}#tr .pil .pcard small{display:block;font-size:.66rem;letter-spacing:.2em;text-transform:uppercase;font-weight:700;color:#756759;margin-bottom:6px}#tr .pil .pcard p,#tr .pil .pok .pcard p{font-family:var(--serif);font-size:clamp(1.6rem,3vw,2.1rem);line-height:1.15;color:var(--burgundy)}#tr .pil .pcard .ps{font-family:var(--sans);font-size:.9rem;color:#5b4d43;margin-top:8px}#tr .pil .pok{margin-top:30px;text-align:center;border:1px solid #bca06d66;padding:30px 24px}#tr .pil .pok .pt{font-family:var(--serif);font-size:2.2rem;color:#e7cda2;line-height:1.1;margin-bottom:10px}#tr .pil .pok>p{color:#d1c5b6}#tr .pil .pok button{margin-top:14px;background:none;border:0;color:#b9ab98;text-decoration:underline;font-size:.8rem;cursor:pointer}@media(max-width:600px){#tr .pil{padding:64px 0}#tr .pil form{padding:22px 16px}#tr .pil .pcard{padding:20px 18px}}</style>'''

CHOICE = lambda f, opts: '<div class="pch" data-f="%s">%s</div>' % (f, ''.join('<button type="button" data-v="%s">%s</button>' % (v, l) for v, l in opts))
HP = '<div class="php" aria-hidden="true"><input type="text" name="www" tabindex="-1" autocomplete="off"></div>'
CROWN = '♛&#xFE0E;'

PRZED = '''<section class="pil" id="pilotaz"><div class="pw"><div class="pe">Twój punkt startu</div><h2>Zanim ruszysz <em>pierwszą figurą.</em></h2><p class="pl">Ten Proces jest pilotażowy, więc Twoje słowa są dla mnie bardzo cenne. Trzy krótkie pytania. Za sześć tygodni, w tygodniu VI, wrócisz do nich na tej samej planszy i zobaczysz, co się zmieniło.</p><p class="pl">Nie ma tu dobrych ani złych odpowiedzi. Jest tylko Twój punkt na mapie.</p>
<form novalidate><label class="pq" for="p_plan">Jaki jeden plan odkładasz najdłużej?</label><textarea id="p_plan" name="plan" maxlength="1500" placeholder="Np. kurs ceramiki, powrót do pianina, własna strona internetowa…"></textarea>
<label class="pq" for="p_od">Od kiedy na Ciebie czeka?</label><input type="text" id="p_od" name="od_kiedy" maxlength="200" placeholder="Np. od trzech lat, od narodzin dzieci, od zawsze">
<label class="pq" for="p_wyg">Co zwykle z nim wygrywa? <small>(opcjonalnie)</small></label><textarea id="p_wyg" name="co_wygrywa" maxlength="1500" style="min-height:70px" placeholder="Np. praca po godzinach, cudze sprawy, zmęczenie wieczorem…"></textarea>
<label class="pq" for="p_im">Twoje imię <small>(żebym mogła połączyć Twoje odpowiedzi z tygodnia I i VI)</small></label><input type="text" id="p_im" name="imie" maxlength="80" autocomplete="given-name">''' + HP + '''
<button class="pgo" type="submit">Zapisz i wyślij do Joanny <span aria-hidden="true">✉</span></button><p class="perr" role="alert"></p>
<p class="pn">🔒 Odpowiedź zapisuje się w tej przeglądarce, żebyś mogła do niej wrócić w tygodniu VI, i trafia tylko do mnie. Niczego nie publikuję. O zgodę na pokazanie Twoich słów zapytam dopiero na końcu Procesu i to Ty zdecydujesz.</p></form>
<div class="pok" hidden><div class="pt">Zapisane. ''' + CROWN + '''</div><p>Twój punkt startu jest na mapie. Wrócimy do niego w tygodniu VI.</p><div class="pcard" style="text-align:left"><small>Mój plan, który czeka</small><p data-o="plan"></p><div class="ps" data-o="od_kiedy"></div></div><button type="button" class="pedit">Chcę zmienić odpowiedź</button></div></div></section>'''

PO = '''<section class="pil" id="pilotaz"><div class="pw"><div class="pe">Twój punkt startu · sześć tygodni później</div><h2>Co się stało <em>z Twoim planem?</em></h2><p class="pl">Na początku Procesu zapisałaś plan, który odkładasz najdłużej. Spójrz na niego jeszcze raz. Nie po to, żeby się rozliczać. Po to, żeby zobaczyć, gdzie dziś stoi Twoja figura.</p>
<div class="pcard" id="p_przed" hidden><small>Sześć tygodni temu napisałaś</small><p data-o="plan"></p><div class="ps" data-o="od_kiedy"></div></div>
<form novalidate><div id="p_brak" hidden><label class="pq" for="p_plan">Jaki plan wtedy odkładałaś?</label><textarea id="p_plan" name="plan" maxlength="1500" style="min-height:70px" placeholder="Nie widzę tu zapisu z tygodnia I (może to inne urządzenie). Wpisz go z pamięci."></textarea></div>
<div class="pq">Gdzie dziś jest ten plan?</div>''' + CHOICE('status', [('zaczęłam','Zaczęłam go realizować'),('pierwszy krok','Zrobiłam pierwszy krok'),('ma termin','Ma już termin'),('jeszcze czeka','Jeszcze czeka'),('zmieniłam plan','Wybrałam inny plan')]) + '''
<label class="pq" for="p_co">Co się wydarzyło? <small>(kilka zdań)</small></label><textarea id="p_co" name="co_sie_stalo" maxlength="2000" placeholder="Np. zapisałam się na pierwsze zajęcia, w środy wieczorem jestem po prostu niedostępna…"></textarea>
<label class="pq" for="p_inaczej">Co robisz dziś inaczej, kiedy ktoś prosi Cię o pomoc?</label><textarea id="p_inaczej" name="inaczej" maxlength="2000" placeholder="Np. najpierw sprawdzam, czy mam na to miejsce, a dopiero potem odpowiadam."></textarea>
<label class="pq" for="p_zd">Jedno zdanie dla kobiety, która zastanawia się nad Procesem <small>(opcjonalnie)</small></label><textarea id="p_zd" name="zdanie" maxlength="1000" style="min-height:70px" placeholder="Co powiedziałabyś jej przy kawie?"></textarea>
<label class="pq" for="p_im">Twoje imię</label><input type="text" id="p_im" name="imie" maxlength="80" autocomplete="given-name">
<div class="pq">Czy mogę pokazać Twoje słowa innym kobietom?</div>''' + CHOICE('zgoda', [('z imieniem','Tak, z imieniem'),('bez imienia','Tak, bez imienia'),('tylko dla Joanny','Nie, to tylko dla Ciebie')]) + HP + '''
<button class="pgo" type="submit">Zapisz i wyślij do Joanny <span aria-hidden="true">✉</span></button><p class="perr" role="alert"></p>
<p class="pn">🔒 Odpowiedź zostaje też w tej przeglądarce. Do mnie trafia tylko to, co tu wpiszesz. Jeśli nie wybierzesz zgody, Twoje słowa zostają między nami.</p></form>
<div class="pok" hidden><div class="pt">Dziękuję. ''' + CROWN + '''</div><p>Przeczytam każde słowo. Dzięki Tobie kolejne kobiety będą wiedziały, czego mogą się spodziewać.</p><button type="button" class="pedit">Chcę zmienić odpowiedź</button></div></div></section>'''

# Skrypt bez znaku ampersand (zasada stron WP).
JS = r'''<script>
(function(){var R=document.getElementById('pilotaz');if(!R)return;var TYP=R.getAttribute('data-typ'),KEY='lysg-pilotaz-proces',F=R.querySelector('form'),E=R.querySelector('.perr'),OK=R.querySelector('.pok'),S={};
try{S=JSON.parse(localStorage.getItem(KEY)||'{}')||{}}catch(x){S={}}
if(!S.pid){S.pid=Date.now().toString(36)+Math.random().toString(36).slice(2,8)}
var save=function(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(x){}};
var D={typ:TYP,pid:S.pid,status:'',zgoda:''};
var fill=function(box,o){if(!box)return;box.querySelectorAll('[data-o]').forEach(function(el){var k=el.getAttribute('data-o'),v=o[k]||'';el.textContent=(k==='od_kiedy'?(v?'Czeka: '+v:''):v)})};
R.querySelectorAll('.pch').forEach(function(g){var f=g.getAttribute('data-f');g.querySelectorAll('button').forEach(function(b){b.setAttribute('aria-pressed','false');b.addEventListener('click',function(){var on=b.getAttribute('aria-pressed')==='true';g.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed','false')});if(!on){b.setAttribute('aria-pressed','true')}D[f]=on?'':b.getAttribute('data-v')})})});
var set=function(n,v){var el=F.querySelector('[name='+n+']');if(el)el.value=v||''};
var przed=S.przed||null;
if(TYP==='przed'){if(przed){['plan','od_kiedy','co_wygrywa','imie'].forEach(function(n){set(n,przed[n])});if(przed.wyslane){F.hidden=true;OK.hidden=false;fill(OK,przed)}}}
else{if(przed){fill(document.getElementById('p_przed'),przed);document.getElementById('p_przed').hidden=false}else{document.getElementById('p_brak').hidden=false}set('imie',(S.po||{}).imie||(przed||{}).imie);
 var po=S.po;if(po){['co_sie_stalo','inaczej','zdanie','plan'].forEach(function(n){set(n,po[n])});['status','zgoda'].forEach(function(f){if(po[f]){D[f]=po[f];var b=R.querySelector('.pch[data-f='+f+'] button[data-v="'+po[f]+'"]');if(b)b.setAttribute('aria-pressed','true')}});if(po.wyslane){F.hidden=true;OK.hidden=false}}}
R.querySelectorAll('.pedit').forEach(function(b){b.addEventListener('click',function(){OK.hidden=true;F.hidden=false;F.querySelector('textarea:not([hidden])').focus()})});
var names=TYP==='przed'?['plan','od_kiedy','co_wygrywa','imie','www']:['plan','co_sie_stalo','inaczej','zdanie','imie','www'];
var mail=function(){var t=Object.keys(D).filter(function(k){return D[k]}).map(function(k){return k+': '+D[k]}).join('\n');return 'mailto:'+['contact','letyoursoulglow.net'].join('@')+'?subject='+encodeURIComponent('Proces – pilotaż ('+TYP+')')+String.fromCharCode(38)+'body='+encodeURIComponent(t)};
F.addEventListener('input',function(){var o=S[TYP]||{};names.forEach(function(n){var el=F.querySelector('[name='+n+']');if(el)o[n]=el.value});o.status=D.status;o.zgoda=D.zgoda;S[TYP]=o;save()});
F.addEventListener('submit',function(ev){ev.preventDefault();E.textContent='';names.forEach(function(n){var el=F.querySelector('[name='+n+']');D[n]=el?el.value.trim():''});
 if(TYP==='po'){if(przed){D.plan_przed=przed.plan||'';D.od_kiedy=przed.od_kiedy||''}}
 var need=TYP==='przed'?['plan','imie']:['co_sie_stalo','imie'];var miss=need.filter(function(n){return !D[n]});
 if(TYP==='po'){if(!D.status){E.textContent='Wybierz, gdzie dziś jest Twój plan.';return}}
 if(miss.length){E.textContent=miss[0]==='imie'?'Wpisz swoje imię, żebym wiedziała, od kogo jest odpowiedź.':'Napisz choć jedno zdanie.';var el=F.querySelector('[name='+miss[0]+']');if(el)el.focus();return}
 var btn=F.querySelector('.pgo');btn.disabled=true;
 fetch('/?rest_route=/lysg/v1/proces-pilotaz',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(D)}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(){var o={};names.forEach(function(n){if(n!=='www')o[n]=D[n]});o.status=D.status;o.zgoda=D.zgoda;o.wyslane=new Date().toISOString();S[TYP]=o;save();btn.disabled=false;F.hidden=true;OK.hidden=false;if(TYP==='przed')fill(OK,o)}).catch(function(){btn.disabled=false;E.innerHTML='';E.append('Nie udało się wysłać. ');var a=document.createElement('a');a.href=mail();a.textContent='Wyślij to samo mailem';E.append(a)})});
})();
</script>'''

def block(html, typ):
    html = html.replace('<section class="pil" id="pilotaz">', '<section class="pil" id="pilotaz" data-typ="%s">' % typ, 1)
    return '<!--PIL-->' + CSS + html + JS + '<!--/PIL-->'

def put(fname, anchor, typ, html):
    p = WP + fname
    s = open(p).read()
    s = re.sub(r'<!--PIL-->.*?<!--/PIL-->\n?', '', s, flags=re.S)
    assert s.count(anchor) == 1, (fname, s.count(anchor))
    b = block(html, typ)
    assert '&' not in JS
    s = s.replace(anchor, b + '\n' + anchor)
    assert s.count('<div') == s.count('</div>'), fname
    open(p, 'w').write(s)
    print(fname, 'ok')

put('proces-sesja-1.txt', '<section class="after">', 'przed', PRZED)
put('proces-tydzien-6.txt', '<section class="zsec" id="gift">', 'po', PO)
