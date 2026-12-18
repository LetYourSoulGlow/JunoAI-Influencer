import re, sys
SRC='/root/.claude/uploads/75144f64-dc31-5915-b5c5-107f91ba2fd3/cb318d29-Twoj_ruch_Interaktywna_mapa_zycia.html'
D1='/home/user/JunoAI-Influencer/wyzwanie/wp/twoj-ruch-dzien-1.txt'
OUT='/home/user/JunoAI-Influencer/proces/wp/proces-sesja-1.txt'
IMG=sys.argv[1] if len(sys.argv)>1 else 'https://letyoursoulglow.net/wp-content/uploads/2026/12/proces-sesja-1-plansza.jpg'
src=open(SRC).read(); d1=open(D1).read()

# ---- base CSS from Day 1 (only shared layout rules)
st=d1[d1.index('<style>')+7:d1.index('</style>')]
KEEP=re.compile(r'(^#tr$|#tr (h[1-4]|p|ol|ul|dl|dd|figure|a|button|input|textarea|img|dt|\*)\b|^:root|^html|^body|\.wrap|\.narrow|\.eyebrow|\.gold\b|\.muted|\.section\b|\.topbar|\.brand|\.dots|\.hero|\.button|\.foot\b)')
def filt(css):
    out=[];i=0
    while i<len(css):
        while i<len(css) and css[i].isspace(): i+=1
        if i>=len(css): break
        if css.startswith('@media',i):
            j=css.index('{',i);depth=1;k=j+1
            while depth:
                depth+= {'{':1,'}':-1}.get(css[k],0);k+=1
            inner=filt(css[j+1:k-1])
            if inner: out.append(css[i:j+1]+inner+'}')
            i=k;continue
        if '{' not in css[i:]: break
        j=css.index('{',i);k=css.index('}',j)
        sel=css[i:j].strip();body=css[j:k+1]
        sels=[x.strip() for x in sel.split(',')]
        if all(KEEP.search(x) for x in sels): out.append(sel+body)
        i=k+1
    return ''.join(out)
base=filt(st)

# ---- tool CSS from Joanna's file, scoped to #tr .mz
tc=src[src.index('<style>')+7:src.index('</style>')]
chess=re.search(r"@font-face\{font-family:Chess;[^}]*\}",tc).group(0)
tc=re.sub(r'@font-face\{[^}]*\}','',tc)
tc=re.sub(r':root\{[^}]*\}','',tc)
tc=tc.replace('Cormorant,Georgia,serif','var(--serif)').replace('Manrope,Arial,sans-serif','var(--sans)').replace('font:24px Cormorant','font:24px var(--serif)').replace('font:10px Manrope','font:10px var(--sans)').replace('Chess,serif','"Segoe UI Symbol","Apple Symbols","Noto Sans Symbols 2","DejaVu Sans",serif').replace("Chess,'DejaVu Sans',serif",'"Segoe UI Symbol","Apple Symbols","Noto Sans Symbols 2","DejaVu Sans",serif')
DROP=('body','header','main','.brand','h1','h1 em','.intro','.intro p','.intro-quote','footer','*','h1,h2,h3,p','.eyebrow','.print-only h1','.header-label','.brand strong','.brand{')
def scope(css,printmode=False):
    out=[];i=0
    while i<len(css):
        while i<len(css) and css[i].isspace(): i+=1
        if i>=len(css): break
        if css.startswith('@',i):
            j=css.index('{',i);depth=1;k=j+1
            while depth:
                depth+={'{':1,'}':-1}.get(css[k],0);k+=1
            head=css[i:j]
            if head.startswith('@page'): out.append(css[i:k])
            else: out.append(head+'{'+scope(css[j+1:k-1],'print' in head)+'}')
            i=k;continue
        if '{' not in css[i:]: break
        j=css.index('{',i);k=css.index('}',j)
        sel=css[i:j].strip();body=css[j:k+1];i=k+1
        res=[]
        for x in sel.split(','):
            x=x.strip()
            if not x: continue
            if printmode and x in ('header','.intro','footer','body','main'):
                res.append({'header':'#tr .topbar','.intro':'#tr .hero','footer':'#tr .foot','body':'body','main':'#tr main'}[x]);
                if x=='.intro': res+=['#tr .before','#tr .section-head']
                continue
            if x in DROP or x.split(' ')[0] in ('body','header','main','footer'): continue
            if x=='button' or x.startswith('button') or x.startswith('input') or x.startswith('textarea') or x.startswith('select') or x.startswith('a,'):
                res.append('#tr .mz '+x)
            elif x=='[hidden]': res.append('#tr [hidden]')
            else: res.append('#tr .mz '+x)
        if res: out.append(','.join(res)+body)
    return ''.join(out)
tool_css=scope(tc).replace('.foot{','.mzfoot{').replace('.foot,','.mzfoot,').replace(' .foot',' .mzfoot').replace('.privacy','.mzprivacy')
vars_css='#tr .mz{--muted:#756759;--wine:#632238;--gold-light:#d7ba83;--panel:#fffdf9;--shadow:0 10px 32px #442c1c12;font-size:14px;line-height:1.6}'
# remove Day-1 margins reset conflicts for headings inside tool
fix='#tr .mz h2{font-size:32px;line-height:1.1;letter-spacing:0}#tr .mz h3{font-size:25px;line-height:1.15}#tr .mz .btn{border-radius:5px}#tr .mz .chip{border-radius:999px}#tr .mz select,#tr .mz input,#tr .mz textarea{border-radius:6px}#tr .mz .sq{border-radius:0}'

page_css='''#tr .before{background:var(--paper);padding:90px 0 70px}
#tr .before .lead{font-family:var(--serif);font-size:clamp(1.7rem,2.6vw,2.2rem);line-height:1.25;color:var(--ink);margin:18px 0 22px}
#tr .before .rules{font-family:var(--serif);font-style:italic;font-size:clamp(1.9rem,3vw,2.6rem);color:var(--burgundy);border-left:1px solid var(--gold);padding-left:22px;margin:30px 0 0;line-height:1.15}
#tr .steps{margin-top:46px;display:grid;gap:12px}
#tr .steps-hint{font-size:.9rem;color:#756759;margin-top:44px}
#tr details.step{background:#fff;border:1px solid var(--line);border-left:3px solid var(--gold)}
#tr details.step[open]{border-left-color:var(--burgundy)}
#tr details.step summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:18px;padding:20px 24px;-webkit-tap-highlight-color:transparent}
#tr details.step summary::-webkit-details-marker{display:none}
#tr details.step summary:focus-visible{outline:2px solid var(--gold);outline-offset:3px}
#tr .step .num{font-family:var(--serif);font-size:2rem;color:var(--gold);width:38px;flex-shrink:0;line-height:1}
#tr .step .ttl{font-family:var(--serif);font-size:clamp(1.5rem,2.2vw,1.9rem);line-height:1.15;flex:1}
#tr .step .ttl small{display:block;font-family:var(--sans);font-size:.78rem;color:#756759;margin-top:4px;letter-spacing:.02em}
#tr .step .chev{width:30px;height:30px;border:1px solid var(--line);border-radius:50%;display:flex;align-items:center;justify-content:center;color:var(--burgundy);transition:transform .25s;flex-shrink:0;font-size:.8rem}
#tr details.step[open] .chev{transform:rotate(180deg)}
#tr .step .body{padding:0 24px 26px 80px}
#tr .step .body ul{margin:14px 0;padding-left:20px}
#tr .step .body li{margin:4px 0}
#tr .step .pause{background:var(--cream);border-left:3px solid var(--burgundy);padding:18px 20px;margin-top:20px}
#tr .step .pause b{font-family:var(--serif);font-weight:400;font-size:1.45rem;display:block;margin-bottom:6px;color:var(--burgundy)}
#tr .step .wink{font-style:italic;color:#756759}
#tr .step table{width:100%;border-collapse:collapse;margin:16px 0;font-size:.95rem}
#tr .step th,#tr .step td{border-bottom:1px solid var(--line);padding:10px 8px;text-align:left;vertical-align:top}
#tr .step th{font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:#756759;font-weight:700}
#tr .step td:first-child{font-weight:700;width:38%}
@media(min-width:851px){#tr .hero img{left:auto;right:0;width:60%}#tr .hero:before{background:linear-gradient(90deg,#141110 0%,#141110 40%,#141110b0 52%,#14111000 70%),linear-gradient(0deg,#141110a0,transparent 35%)}}
#tr .tool{background:var(--cream);padding:80px 0 70px}
#tr .tool .wrap{width:min(1280px,calc(100% - 60px))}
#tr .section-head{max-width:760px;margin-bottom:28px}
#tr .section-head h2{margin-top:10px}
#tr .section-head p{margin-top:14px;color:#5d5048}
#tr .after{background:var(--black);color:var(--cream);padding:80px 0;text-align:left}
#tr .after h2{color:#e7cda2}
#tr .after p{color:#d6cabb;margin-top:16px}
#tr .after .signature{font-family:var(--serif);font-style:italic;font-size:1.8rem;color:#e7cda2;margin-top:28px}
@media(max-width:600px){#tr .step .body{padding:0 18px 22px 18px}#tr details.step summary{padding:16px 18px;gap:12px}#tr .before{padding:60px 0 50px}#tr .tool{padding:50px 0}#tr .tool .wrap{width:calc(100% - 24px)}#tr .step td:first-child{width:42%}}
@media print{#tr .before,#tr .after,#tr .topbar,#tr .foot,#tr .hero{display:none!important}#tr .tool{padding:0;background:#fff}}
'''

# ---- tool markup
body=src[src.index('<main>')+6:src.index('<script>')]
body=re.sub(r'<section class="intro">.*?</section>','',body,flags=re.S)
body=re.sub(r'<footer>.*?</footer>','',body,flags=re.S)
body=body.replace('</main>','').replace('class="foot"','class="mzfoot"').replace('class="privacy"','class="mzprivacy"')
body=body.replace('<p class="mzprivacy">','<p class="mzprivacy">🔒 ')

# ---- tool JS (no ampersands for WordPress)
js=src[src.index('<script>')+8:src.index('</script>')]
reps=[("s.notes.every(n=>typeof n==='string'&&n.length<=10000)","s.notes.every(n=>typeof n==='string'?n.length<=10000:false)"),
("Number.isInteger(p.pos)&&p.pos>=0&&p.pos<64&&!ps.has(p.pos)","(Number.isInteger(p.pos)?(p.pos>=0?(p.pos<64?!ps.has(p.pos):false):false):false)"),
("if(p&&p.id===selected)","if(p?p.id===selected:false)"),
("q.pos===pos&&q.id!==id","q.pos===pos?q.id!==id:false"),
("if(state.future.length&&!confirm(","if(state.future.length?!confirm("),
("if(p&&p.pos!==null){","if(p?p.pos!==null:false){"),
("function glyph(p){return el('span','glyph '+p.color,shapes[p.shape][0])}","function glyph(p){return el('span','glyph '+p.color,shapes[p.shape][0]+'\\uFE0E')}")]
for a,b in reps:
    assert a in js, a
    js=js.replace(a,b)
js=js.replace("if(state.future.length?!confirm('Zastąpić obecny układ drugiej planszy kopią pierwszej?'))return;","if(state.future.length?!confirm('Zastąpić obecny układ drugiej planszy kopią pierwszej?'):false)return;")
assert '&' not in js, [m for m in re.findall(r'.{20}&.{20}',js)]
# keep the page's own reset button working: Day footer not used here

html=f'''<!-- wp:html -->
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Manrope:wght@400;700&display=swap" rel="stylesheet"><style>{base}{vars_css}{tool_css}{fix}{page_css}</style>
<div class="tr-wp" id="tr"><header class="topbar"><div class="wrap"><div class="brand">LET YOUR SOUL GLOW</div><div class="dots" aria-label="Sesja 1 z 4"><em style="font-style:normal;margin-right:6px">Proces</em><i class="on">I</i><i>II</i><i>III</i><i>IV</i></div></div></header><main>
<section class="hero"><img src="{IMG}" alt="Złota królowa na szachownicy, otoczona ciasno ustawionymi czarnymi figurami" fetchpriority="high"><div class="wrap hero-inner"><div class="eyebrow gold">Sesja I z IV · przygotowanie</div><h1>Twoje miejsce<br><em>na planszy.</em></h1><p class="tagline">Gdyby Twoje życie było szachownicą…</p><p class="intro">Wyobraź sobie, że wszystko, co zajmuje miejsce w Twoim życiu, możesz przedstawić za pomocą figur.</p><a class="button" href="#zanim">Zaczynamy <span aria-hidden="true">↓</span></a></div></section>
<section class="before" id="zanim"><div class="wrap narrow"><div class="eyebrow muted">Zanim zaczniesz</div><p class="lead">Twoja praca. Rodzina. Pieniądze. Odpoczynek. Relacje. Obowiązki. Plany, które realizujesz, i te, które od dawna czekają na swoją kolej.</p><p>Na tej planszy znajdzie się również jedna szczególnie ważna figura – Ty.</p><p>Zazwyczaj patrzysz na swoje życie od środka. Dzisiaj spróbujesz spojrzeć na nie z góry.</p><p>Nie będziemy rozgrywać partii szachów. Nie musisz znać zasad gry. Nie grozi Ci również szach-mat.</p><p class="rules">Tym razem to Ty ustalasz reguły.</p>
<p class="steps-hint">Ćwiczenie ma trzy części. Otwieraj je po kolei, kiedy będziesz gotowa.</p>
<div class="steps">
<details class="step"><summary><span class="num">I</span><span class="ttl">Jak jest teraz?<small>Ułóż swoją obecną planszę</small></span><span class="chev" aria-hidden="true">▾</span></summary><div class="body">
<p>Zacznij od figury, która reprezentuje Ciebie. Wybierz dla niej miejsce na planszy.</p><p>Następnie dodawaj kolejne figury reprezentujące osoby, sprawy, obowiązki, pragnienia lub obszary Twojego życia.</p><p>Możesz wybrać gotowe propozycje albo stworzyć własne. Samodzielnie decydujesz, jaki kształt i kolor będzie miała każda figura.</p>
<p><b>Zastanów się:</b></p><ul><li>Co znajduje się najbliżej Ciebie?</li><li>Co zajmuje najwięcej Twojej uwagi?</li><li>Co chciałabyś mieć bliżej, ale obecnie znajduje się daleko?</li><li>Czy są rzeczy, dla których w ogóle zabrakło miejsca na planszy?</li><li>Czy masz wystarczająco dużo przestrzeni dla siebie?</li></ul>
<p>Nie układaj planszy tak, jak powinna wyglądać. Ułóż ją tak, jak odczuwasz swoje życie dzisiaj.</p><p>Nie musisz uzasadniać każdego położenia figury. Możesz też zmienić zdanie w trakcie ćwiczenia.</p>
<div class="pause"><b>Zatrzymaj się na chwilę</b>Spójrz na swoją planszę. Gdybyś zobaczyła taki układ po raz pierwszy i nie wiedziała, że przedstawia Twoje życie, co zwróciłoby Twoją uwagę?</div>
</div></details>
<details class="step"><summary><span class="num">II</span><span class="ttl">Jak chcę, żeby było?<small>Ułóż planszę, którą chciałabyś stworzyć</small></span><span class="chev" aria-hidden="true">▾</span></summary><div class="body">
<p>Przejdź do drugiej planszy. Możesz skopiować swój dotychczasowy układ albo zacząć od pustej szachownicy.</p><p>Tym razem nie musisz odtwarzać rzeczywistości. Możesz stworzyć jej inną wersję.</p><p>Przesuwaj figury. Dodawaj nowe. Zdejmuj te, których nie chciałabyś już uwzględniać w swoim układzie.</p><p>Być może praca znajdzie się w innym miejscu. Być może pojawi się figura symbolizująca własny biznes, naukę języka, podróże albo zwyczajnie święty spokój.</p><p>Może wreszcie na planszy znajdzie się miejsce na coś, co od lat odkładasz.</p><p>Nie musisz na tym etapie wiedzieć, jak to osiągnąć.</p>
<p class="wink">I spokojnie – przesunięcie figury symbolizującej pracę nie jest równoznaczne ze złożeniem wypowiedzenia. Dział kadr nie został powiadomiony.</p>
</div></details>
<details class="step"><summary><span class="num">III</span><span class="ttl">Dwie plansze. Dwie perspektywy.<small>Porównaj oba układy</small></span><span class="chev" aria-hidden="true">▾</span></summary><div class="body">
<p>Teraz porównaj oba układy.</p>
<table><thead><tr><th>Przyjrzyj się</th><th>Zapytaj siebie</th></tr></thead><tbody><tr><td>Swojemu miejscu</td><td>Czy moja pozycja się zmieniła?</td></tr><tr><td>Pozostałym figurom</td><td>Które przesunęłam i dlaczego?</td></tr><tr><td>Nowym figurom</td><td>Czego wcześniej brakowało?</td></tr><tr><td>Wolnym polom</td><td>Na co zrobiłam przestrzeń?</td></tr><tr><td>Różnicom</td><td>Co utrudnia mi przejście od pierwszego układu do drugiego?</td></tr></tbody></table>
<p>Zapisz swoje spostrzeżenia pod planszą.</p><p>Nie szukaj jeszcze wszystkich odpowiedzi. Nie interpretuj automatycznie położenia figur według gotowych schematów. To Ty nadajesz im znaczenie.</p><p>Podczas naszego spotkania wspólnie przyjrzymy się temu, co zauważyłaś, oraz temu, co może utrudniać Ci dokonanie wybranych zmian.</p>
</div></details>
</div>
<a class="button" href="#mapa">Przejdź do planszy <span aria-hidden="true">↓</span></a>
</div></section>
<section class="tool" id="mapa"><div class="wrap"><div class="section-head"><div class="eyebrow gold">Moja mapa życia</div><h2>Twoja plansza</h2><p>Ułóż to, co dziś zajmuje miejsce w Twoim życiu. Potem sprawdź, jak chciałabyś to ułożyć inaczej. Nie ma właściwego układu ani zasad szachowych.</p></div>
<div class="mz">{body}</div></div></section>
<section class="after"><div class="wrap narrow"><div class="eyebrow gold">Na sesję</div><h2>Nie musisz od razu zmieniać całego życia.</h2><p>Na początek wystarczy, że zobaczysz, jakie ruchy masz do dyspozycji.</p><p>Weź ze sobą swoje plansze i notatki. Możesz je wydrukować albo zapisać jako PDF przyciskiem pod planszą.</p><div class="signature">Do zobaczenia, Joanna</div></div></section>
</main><footer class="foot">LET YOUR SOUL GLOW · Joanna Dorobisz<br>© 2026 Joanna Dorobisz · Let Your Soul Glow. Materiały Procesu są przeznaczone wyłącznie dla uczestniczek.</footer>
<script>{js}</script></div>
<!-- /wp:html -->'''
import os; os.makedirs(os.path.dirname(OUT),exist_ok=True)
open(OUT,'w').write(html)
print(len(html))
