import os
G="https://www.facebook.com/groups/1551421283585283"
U="https://letyoursoulglow.net/wp-content/uploads/2026/12/"
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"bloki")
CSS=('<style>#tr .zd{background:var(--cream);color:var(--ink);padding:84px 0}#tr .zd .wrap{max-width:760px}'
'#tr .zd .ey{font-size:.72rem;letter-spacing:.2em;text-transform:uppercase;font-weight:700;color:#9a7a45}'
'#tr .zd h3{font-family:var(--serif);font-style:italic;font-weight:400;font-size:clamp(2rem,3.8vw,2.8rem);line-height:1.12;color:var(--burgundy);margin:8px 0 22px}'
'#tr .zd figure{margin:0 0 26px}#tr .zd img{display:block;width:100%;height:auto;border-radius:4px;box-shadow:0 18px 40px #3026201f}'
'#tr .zd p{color:#5b4d43;margin:0 0 14px}#tr .zd .wink{font-style:italic;color:#756759}'
'#tr .zd .go{display:inline-flex;gap:14px;align-items:center;margin-top:14px;padding:15px 24px;background:var(--burgundy);color:#fff;font-size:.88rem;font-weight:700;text-decoration:none;transition:background .25s}'
'#tr .zd .go:hover{background:#4d1a2b}#tr .zd .note{font-size:.8rem;color:#8a7b6d;margin-top:16px}'
'@media(max-width:600px){#tr .zd{padding:60px 0}#tr .zd .wrap{width:calc(100% - 40px)}}</style>')
BTN=f'<a class="go" href="{G}" target="_blank" rel="noopener">Przejdź do grupy na Facebooku <span aria-hidden="true">→</span></a>'
NOTE='<p class="note">Udział w grupie jest dobrowolny i wliczony w cenę wyzwania.</p>'
def script(anchor,where):
    return ('<script>(function(){var z=document.getElementById("zadanie-domowe"),a=document.querySelector("'+anchor+'");'
            'if(z&&a){a.parentNode.insertBefore(z,'+('a.nextSibling' if where=='after' else 'a')+')}})();</script>')
def wrap(inner,anchor,where):
    return '<!-- wp:html -->\n'+CSS+'<section class="zd" id="zadanie-domowe"><div class="wrap">'+inner+'</div></section>'+script(anchor,where)+'\n<!-- /wp:html -->\n'
ALT={1:"Złoty pionek w czapce detektywa z lupą przy pralce",2:"Złoty pionek w peruce sędziego przy wielkiej księdze przepisów",3:"Złoty pionek w okularach przy kasie z długim rachunkiem",4:"Złoty pionek w goglach laboratoryjnych przy kolbach i zmywarce",5:"Złoty pionek w koronie przy dokumencie z pieczęcią i gęsim piórze"}
# powitanie: tekst Joanny słowo w słowo
pow=('<div class="ey">Po godzinach</div><h3>A po godzinach… zadania domowe.</h3>'
 f'<figure><img src="{U}twoj-ruch-zadania-okladka.webp" alt="Twój ruch – złoty pionek z niebieskim motylem i królowa na szachownicy" width="1200" height="626" loading="lazy"></figure>'
 '<p>Spokojnie. Tym razem nikt nie będzie sprawdzał zeszytów czerwonym długopisem.</p>'
 '<p>Każdego dnia czeka na Ciebie mały eksperyment, odrobina absurdu i okazja do przyjrzenia się własnej codzienności z nieco innej perspektywy.</p>'
 '<p>Być może przeprowadzisz dochodzenie. Być może odkryjesz przepisy, których nigdy nie uchwalałaś, a których od lat przestrzegasz. Niewykluczone również, że wystawisz komuś rachunek.</p>'
 '<p>W prywatnej grupie na Facebooku będziesz mogła podzielić się efektami swoich działań, poznać inne uczestniczki i przekonać się, jak wiele nas łączy.</p>'
 '<p>Ja również tam będę. I również będę odrabiać zadania domowe.</p>'
 '<p class="wink">W końcu ktoś musi dawać dobry przykład.</p>'+BTN+NOTE)
open(f"{OUT}/powitanie.txt","w").write(wrap(pow,"#tr section#jak","after"))
for d in range(1,6):
    inner=(f'<div class="ey">Po godzinach · Dzień {d}</div><h3>Zadanie domowe</h3>'
     f'<figure><img src="{U}twoj-ruch-zadanie-dzien-{d}.webp" alt="{ALT[d]}" width="1200" height="675" loading="lazy"></figure>'
     '<p>Dzisiejsze zadanie domowe czeka na Ciebie w naszej prywatnej grupie. Wykonaj je i podziel się swoimi przemyśleniami.</p>'
     '<p>Bo jeśli tylko w głowie zobaczymy swoją planszę i rozwiążemy zadania w myślach, nic się w naszym życiu nie zmieni. Wszystko zostanie w głowie. Chodzi o to, żeby coś wydarzyło się naprawdę: żeby te kroki zrobić w zwykłym, codziennym dniu.</p>'
     '<p>Nawet jeśli wydają się śmieszne i banalne. Zmiana przychodzi tylko przez działanie. Jeśli zostaniemy w głowie, nasz świat też zostanie tylko w głowie.</p>'
     '<p>Wrzuć do grupy zdjęcie albo kilka słów. Nie musi być ładnie ani mądrze. Liczy się to, że zrobiłaś, a nie to, jak to wygląda.</p>'
     '<p>A potem zajrzyj do innych i zostaw komentarz pod wpisem przynajmniej jednej uczestniczki. Wystarczy „u mnie też tak jest” albo uśmiech. Czasem jedno zdanie od kogoś, kto rozumie, znaczy więcej niż cały poradnik.</p>'
     +('<p class="wink">Spokojnie. Nikt nie będzie sprawdzał zeszytów czerwonym długopisem.</p>' if d in (1,3,5) else '<p class="wink">Ja też odrabiam. W końcu ktoś musi dawać dobry przykład.</p>')
     +BTN+NOTE)
    open(f"{OUT}/dzien-{d}.txt","w").write(wrap(inner,"#tr section.closing","after"))
print("ok")
