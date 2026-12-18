import re, sys
SRC='/home/user/JunoAI-Influencer/proces/Twoj_ruch_Tydzien_4_Nowy_ruch.html'
D1='/home/user/JunoAI-Influencer/wyzwanie/wp/twoj-ruch-dzien-1.txt'
OUT='/home/user/JunoAI-Influencer/proces/wp/proces-tydzien-4.txt'
IMG=sys.argv[1] if len(sys.argv)>1 else 'https://letyoursoulglow.net/wp-content/uploads/2026/12/proces-tydzien-4-ruch.jpg'
src=open(SRC,encoding='utf-8').read(); d1=open(D1).read()
SYM='"Segoe UI Symbol","Apple Symbols","Noto Sans Symbols 2","DejaVu Sans",serif'

# ---- base CSS from Day 1 (shared layout: topbar, hero, foot, buttons)
st=d1[d1.index('<style>')+7:d1.index('</style>')]
KEEP=re.compile(r'(^#tr$|#tr (h[1-4]|p|ol|ul|dl|dd|figure|a|button|input|textarea|img|dt|\*)\b|^:root|^html|^body|\.wrap|\.narrow|\.eyebrow|\.gold\b|\.muted|\.topbar|\.brand|\.dots|\.hero|\.button|\.foot\b)')
def blocks(css):
    i=0
    while i<len(css):
        while i<len(css) and css[i].isspace(): i+=1
        if i>=len(css): return
        if css[i]=='@':
            j=css.index('{',i);depth=1;k=j+1
            while depth:
                depth+={'{':1,'}':-1}.get(css[k],0);k+=1
            yield ('at',css[i:j].strip(),css[j+1:k-1]);i=k;continue
        if '{' not in css[i:]: return
        j=css.index('{',i);k=css.index('}',j)
        yield ('rule',css[i:j].strip(),css[j:k+1]);i=k+1
def filt(css):
    out=[]
    for t,h,b in blocks(css):
        if t=='at':
            if h.startswith('@media'):
                inner=filt(b)
                if inner: out.append(h+'{'+inner+'}')
        elif all(KEEP.search(x.strip()) for x in h.split(',')): out.append(h+b)
    return ''.join(out)
base=filt(st)

# ---- Joanna's CSS scoped to #tr .zk
tc=src[src.index('<style>')+7:src.index('</style>')]
tc=re.sub(r'@font-face\{[^}]*\}','',tc)
root=re.search(r':root\{([^}]*)\}',tc).group(1); tc=re.sub(r':root\{[^}]*\}','',tc)
tc=(tc.replace('Cormorant,Georgia,serif','var(--serif)').replace('Manrope,Arial,sans-serif','var(--sans)')
      .replace(' Cormorant;',' var(--serif);').replace(' Cormorant}',' var(--serif)}').replace(' Cormorant,serif',' var(--serif)')
      .replace('Cormorant}','var(--serif)}').replace(' Manrope;',' var(--sans);').replace(' Manrope}',' var(--sans)}')
      .replace('Chess,serif',SYM).replace('Chess,Georgia,serif',SYM))
tc=re.sub(r'(\d)px Cormorant\b',r'\1px var(--serif)',tc); tc=re.sub(r'(\d)px Manrope\b',r'\1px var(--sans)',tc)
tc=re.sub(r'/[\d.]+ Manrope\b',lambda m:m.group(0).replace('Manrope','var(--sans)'),tc)
tc=re.sub(r'/1(\.\d+)? Cormorant\b',lambda m:m.group(0).replace('Cormorant','var(--serif)'),tc)
assert 'Cormorant' not in tc and 'Manrope' not in tc and 'Chess' not in tc, re.findall(r'.{30}(?:Cormorant|Manrope|Chess).{10}',tc)
# rename classes that clash with the WP base
tc=tc.replace('.button','.zbtn').replace('.section-head','.zhead').replace('.section','.zsec').replace('.footer-quote','.zquote').replace('.footer','.zfoot').replace('.privacy','.zprivacy')
DROPSEL=('*','html','body','h1','.hero-copy h1','.tagline','.brand','.brand small','.brand strong','.top','.week','.zfoot','a')
DROPPFX=('.hero','.kicker{')
PRINTMAP={'main':'#tr .zk>:not(.print-notes)','.top':'#tr .topbar','.hero':'#tr .hero','.zfoot':'#tr .foot','body':'body','.page':'#tr .zk .page'}
def scope(css,pm=False):
    out=[]
    for t,h,b in blocks(css):
        if t=='at':
            if h.startswith('@page'): out.append(h+'{'+b+'}')
            elif 'prefers-reduced-motion' in h: continue
            else:
                inner=scope(b,'print' in h)
                if inner: out.append(h+'{'+inner+'}')
            continue
        res=[]
        for x in h.split(','):
            x=x.strip()
            if not x: continue
            if pm and x in PRINTMAP: res.append(PRINTMAP[x]); continue
            if x in DROPSEL or x.startswith('.hero') or x.startswith('h1') or x.startswith('html') or x=='.hero p': continue
            if x=='[hidden]': res.append('#tr [hidden]'); continue
            res.append('#tr .zk '+x)
        if res: out.append(','.join(res)+b)
    return ''.join(out)
zk=scope(tc)
vars_css='#tr .zk{'+root+';font-size:14px;line-height:1.65;background:var(--cream);color:var(--ink)}#tr .zk h2,#tr .zk h3{font-family:var(--serif);font-weight:400;line-height:1.08;margin:0}#tr .zk p{margin:0}#tr .zk .card-main .sym{line-height:1}#tr .zk ::placeholder{color:#a39385;opacity:1}'
page_css='''#tr .hero .eyebrow{display:inline-flex}
@media(min-width:851px){#tr .hero img{left:auto;right:0;width:60%}#tr .hero:before{background:linear-gradient(90deg,#141110 0%,#141110 40%,#141110b0 52%,#14111000 70%),linear-gradient(0deg,#141110a0,transparent 35%)}}
@media print{#tr .topbar,#tr .foot,#tr .hero{display:none!important}}
#tr .hero img{transform:scaleX(-1)}#tr .hero h1{font-size:clamp(3.6rem,6.6vw,6.4rem);line-height:.9;max-width:780px}
#tr .zk .move-field{display:block;margin:0 0 22px}#tr .zk .move-field textarea{min-height:80px}#tr .zk .journal-bg .move-field small{color:#d5c6bd}
@media(max-width:600px){#tr .hero h1{font-size:clamp(3rem,12.5vw,4.2rem)}}'''

page_css+='#tr .zk .page.zsec{padding-left:32px;padding-right:32px}@media(max-width:600px){#tr .zk .page.zsec{padding-left:16px;padding-right:16px}}'
# ---- markup
main=src[src.index('<main>')+6:src.index('</main>')]
main=(main.replace('class="button','class="zbtn').replace('class="page section"','class="page zsec"').replace('class="section"','class="zsec"').replace('class="section-head"','class="zhead"')
      .replace('class="footer-quote"','class="zquote"').replace('class="privacy"','class="zprivacy"'))
main=main.replace('<span class="chess">♛</span>','<span class="chess">♛&#xFE0E;</span>')
MREPS=[
('<p>Przyjrzyj się różnym odpowiedziom na tę samą sytuację. Możesz przełączać się między kartami i zapisywać własne wersje. Nie chodzi o znalezienie odpowiedzi idealnej, tylko takiej, która pasuje do Ciebie.</p></div>',
 '<p>W wyzwaniu poznałaś figury z pudełka. Tutaj niczego z pudełka nie wybieramy. Bierzemy ruch, który pojawił się na Twojej planszy podczas sesji, i przymierzamy go w trzech rozmiarach. Nie chodzi o odpowiedź idealną, tylko o krok, który jest dziś dla Ciebie wykonalny.</p></div>\n<label class="field move-field"><span>Mój ruch z sesji</span><small>Jednym zdaniem: co zobaczyłam, że mogę zrobić inaczej?</small><textarea id="move" maxlength="10000" placeholder="Np. przestaję organizować weekend za wszystkich."></textarea></label>'),
('<p class="kicker">Przymierz ten ruch</p>','<p class="kicker">Przymierz tę wersję</p>'),
('Wybieram ten ruch do sprawdzenia →','Wybieram tę wersję do sprawdzenia →'),
('aria-label="Wybór ruchu do przećwiczenia"','aria-label="Wybór wersji ruchu do przećwiczenia"'),
('Każda karta zachowuje własne notatki.','Każda wersja zachowuje własne notatki.'),
]
for a,b in MREPS:
    assert a in main, a
    main=main.replace(a,b)

# ---- JS (no ampersands for WordPress)
js=src[src.index('<script>')+8:src.index('</script>')]
MOVES_OLD=js[js.index('const moves=['):js.index('].map(')]
MOVES_NEW="""const moves=[
['small','♟\\uFE0E','Na rozgrzewkę','Najmniejsza wersja Twojego ruchu. Taka, którą zrobisz nawet w gorszy dzień, bez wielkiej odwagi.','Np. zamiast od razu powiedzieć „tak”: „Dam Ci znać wieczorem.”'],
['test','♞\\uFE0E','Do sprawdzenia','Wersja średnia. Trochę uwiera, ale wiesz, że dasz radę.','Np. „W sobotę robię zakupy. Obiad jest po Twojej stronie.”'],
['full','♛\\uFE0E','Pełny ruch','Ruch w całości, taki, jaki zobaczyłaś na sesji. Może jeszcze nie na ten tydzień, i to też jest w porządku.','Np. „W tym roku nie organizuję weekendu. Chętnie przyjadę, jeśli ktoś inny się tym zajmie.”']
"""
VALID_OLD=js[js.index('function valid(v){'):js.index('let state=fresh()')]
VALID_NEW="function valid(v){if(!v||v.version!==1||!v.notes)return false;if(!fields.every(f=>str(v.notes[f])))return false;if(typeof v.source!=='string'||v.source.length>45000)return false;if(v.active!==null?!known(v.active):false)return false;if(v.choice!==null?!known(v.choice):false)return false;if(!v.practice||typeof v.practice!=='object')return false;if(!Object.keys(v.practice).every(k=>known(k)?(v.practice[k]?rehearsal.every(f=>str(v.practice[k][f])):false):false))return false;return v.result===null||resultOptions.includes(v.result)}\n"
reps=[
(MOVES_OLD,MOVES_NEW),
("const fields=['situation','old','want','block','seen','possible',","const fields=['situation','old','want','block','seen','possible','move',"),
("'Wybrałam inny ruch'","'Wybrałam inną wersję'"),
("const str=x=>typeof x==='string'&&x.length<=10000,","const str=x=>typeof x==='string'?x.length<=10000:false,"),
(VALID_OLD,VALID_NEW),
("state.choice===m.id?'✓ Wybrany do sprawdzenia':state.active===m.id?'Otwarta karta':'Przymierz ruch'","state.choice===m.id?'✓ Wybrana do sprawdzenia':state.active===m.id?'Otwarta karta':'Przymierz tę wersję'"),
("$('choose').textContent=state.choice===m.id?'✓ Wybrany do sprawdzenia':'Wybieram ten ruch do sprawdzenia →'","$('choose').textContent=state.choice===m.id?'✓ Wybrana do sprawdzenia':'Wybieram tę wersję do sprawdzenia →'"),
("$('planName').textContent=m?m.title:'Jeszcze nie wybrałam ruchu.'","$('planName').textContent=m?'Wersja: '+m.title:'Jeszcze nie wybrałam wersji ruchu.'"),
("[['Sytuacja',state.notes.situation],","[['Mój ruch z sesji',state.notes.move],['Sytuacja',state.notes.situation],"),
("let d=Number.isInteger(w.choice)&&w.choice>=0&&w.choice<7&&Array.isArray(w.days)?w.days[w.choice]:null;","let okc=Number.isInteger(w.choice)?(w.choice>=0?(w.choice<7?Array.isArray(w.days):false):false):false;let d=okc?w.days[w.choice]:null;"),
("if(d&&!keys.every(k=>str(d[k])))d=null;","if(d?!keys.every(k=>str(d[k])):false)d=null;"),
("if(!d&&!manual.trim()){","if(d?false:!manual.trim()){"),
("if((state.notes.situation||state.notes.old||state.source)&&!confirm(","if((state.notes.situation||state.notes.old||state.source)?!confirm("),
("dotychczasowego ruchu oraz podgląd poprzedniego wpisu.'))return;","dotychczasowego ruchu oraz podgląd poprzedniego wpisu.'):false)return;"),
("section('Próba ruchu');","section('Próba ruchu');entry('Mój ruch z sesji',state.notes.move);"),
("if(!rehearsal.some(f=>p[f].trim())&&m.id!==state.choice)return;","if(rehearsal.some(f=>p[f].trim())?false:m.id!==state.choice)return;"),
("(state.choice===m.id?' — wybrany ruch':'')","(state.choice===m.id?' — wybrana wersja':'')"),
]
for a,b in reps:
    assert a in js, a
    js=js.replace(a,b)
assert '&' not in js, re.findall(r'.{30}&.{30}',js)
assert '&' not in main.replace('&#xFE0E;',''), re.findall(r'.{30}&.{30}',main)

html=f'''<!-- wp:html -->
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Manrope:wght@400;700&display=swap" rel="stylesheet"><style>{base}{vars_css}{zk}{page_css}</style>
<div class="tr-wp" id="tr"><header class="topbar"><div class="wrap"><div class="brand">LET YOUR SOUL GLOW</div><div class="dots" aria-label="Tydzień 4 z 6"><em style="font-style:normal;margin-right:6px">Proces</em><i class="on">I</i><i class="on">II</i><i class="on">III</i><i>IV</i></div></div></header><main>
<section class="hero"><img src="{IMG}" alt="Złota szachowa królowa na brzegu szachownicy, przed nią pusty, jasny stół" fetchpriority="high"><div class="wrap hero-inner"><div class="eyebrow gold">Tydzień IV · sesja III</div><h1>Ruch, którego nie brałaś <em>pod uwagę.</em></h1><p class="tagline">Co, jeśli masz więcej możliwości, niż do tej pory widziałaś?</p><p class="intro">Wiesz już trochę więcej o swojej planszy i regułach, według których grasz. Czas sprawdzić, jakie ruchy są dziś dostępne dla Ciebie.</p><a class="button" href="#situationSection">Sprawdź możliwości <span aria-hidden="true">↓</span></a></div></section>
<div class="zk">{main}<div id="printNotes" class="print-notes"></div></div>
</main><footer class="foot">LET YOUR SOUL GLOW · Joanna Dorobisz<br>© 2026 Joanna Dorobisz · Let Your Soul Glow. Materiały Procesu są przeznaczone wyłącznie dla uczestniczek.</footer>
<script>{js}</script></div>
<!-- /wp:html -->'''
open(OUT,'w').write(html)
print(len(html))
