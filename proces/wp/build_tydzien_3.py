import re, sys
SRC='/root/.claude/uploads/75144f64-dc31-5915-b5c5-107f91ba2fd3/d6c86562-Twoj_ruch_Tydzien_3_Pomiedzy_ruchami.html'
D1='/home/user/JunoAI-Influencer/wyzwanie/wp/twoj-ruch-dzien-1.txt'
OUT='/home/user/JunoAI-Influencer/proces/wp/proces-tydzien-3.txt'
IMG=sys.argv[1] if len(sys.argv)>1 else 'https://letyoursoulglow.net/wp-content/uploads/2026/12/proces-tydzien-3-pomiedzy-ruchami.jpg'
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
@media print{#tr .topbar,#tr .foot,#tr .hero{display:none!important}}'''

page_css+='#tr .zk .page.zsec{padding-left:32px;padding-right:32px}@media(max-width:600px){#tr .zk .page.zsec{padding-left:16px;padding-right:16px}}'
# ---- markup
main=src[src.index('<main>')+6:src.index('</main>')]
main=(main.replace('class="button','class="zbtn').replace('class="page section"','class="page zsec"').replace('class="section prep"','class="zsec prep"').replace('class="section"','class="zsec"').replace('class="section-head"','class="zhead"')
      .replace('class="footer-quote"','class="zquote"').replace('class="privacy"','class="zprivacy"'))
main=main.replace('<span class="chess">♛</span>','<span class="chess">♛&#xFE0E;</span>')
# ---- fakt czy film + kolejny ruch (dodane 18.12)
OPT_OLD='<label class="field"><span>Jaką inną możliwość widzę?</span><small>Nie musisz jej realizować. Możesz też nie mieć jeszcze odpowiedzi.</small><textarea id="option" placeholder="Np. mogłam zapytać, gdzie ostatnio je widział…" maxlength="10000"></textarea></label>'
OPT_NEW=('<label class="field"><span>Co dopowiedziała moja głowa?</span><small>Fakt to to, co nagrałaby kamera. Reszta to dopowiedzenia: przypuszczenia, czarne scenariusze, „na pewno pomyśli, że…”.</small><textarea id="story" placeholder="Np. „Na pewno się obrazi i do wieczora będzie cisza.”" maxlength="10000"></textarea></label>'
 '<p class="film-note">Gratulacje. Twój umysł właśnie wyprodukował pełnometrażowy film na podstawie jednego zdania. Sprawdźmy, czy scenariusz jest zgodny z rzeczywistością.</p>'
 '<label class="field wide"><span><span class="knight" aria-hidden="true">♞&#xFE0E;</span> Jakiego ruchu jeszcze nie rozważyłam?</span><small>Mogę poczekać. Mogę ustalić konkretną godzinę. Mogę sprawdzić, czy moje przewidywania rzeczywiście się potwierdzą. Nie musisz niczego realizować; możesz też nie mieć jeszcze odpowiedzi.</small><textarea id="option" placeholder="Np. mogłam zapytać, gdzie ostatnio je widział…" maxlength="10000"></textarea></label>')
assert OPT_OLD in main
main=main.replace(OPT_OLD,OPT_NEW)
page_css+='#tr .zk .film-note{grid-column:1/-1;font:italic 21px/1.35 var(--serif);color:var(--wine);background:#f6eee3;border-left:3px solid var(--gold);padding:14px 18px}#tr .zk .field.wide{grid-column:1/-1}#tr .zk .knight{font-family:'+SYM+';color:var(--gold);font-weight:400}@media(max-width:760px){#tr .zk .film-note{font-size:19px}}'

# ---- JS (no ampersands for WordPress)
js=src[src.index('<script>')+8:src.index('</script>')]
VALID_OLD=re.search(r'const valid=v=>[^\n]*?;\nlet state',js).group(0)[:-10]
VALID_NEW="const valid=v=>{if(!v||v.version!==1||!Number.isInteger(v.day)||v.day<0||v.day>6)return false;if(!Array.isArray(v.days)||v.days.length!==7)return false;if(!v.days.every(d=>d?fields.every(f=>str(d[f])):false))return false;if(!Array.isArray(v.selected)||v.selected.length>6)return false;if(!v.selected.every(i=>Number.isInteger(i)?(i>=0?i<cards.length:false):false))return false;if(new Set(v.selected).size!==v.selected.length)return false;if(!['summary','manual','topic'].every(f=>str(v[f])))return false;return v.choice==='manual'||(Number.isInteger(v.choice)?(v.choice>=0?v.choice<7:false):false)};"
reps=[
("fields=['situation','reaction','notice','option'],labels=['Co się wydarzyło?','Jak zareagowałam?','Co tym razem zauważyłam?','Jaką inną możliwość widzę?'];","fields=['situation','reaction','notice','story','option'],labels=['Co się wydarzyło?','Jak zareagowałam?','Co tym razem zauważyłam?','Co dopowiedziała moja głowa?','Jakiego ruchu jeszcze nie rozważyłam?'];const norm=v=>{if(v)if(Array.isArray(v.days))v.days.forEach(d=>{if(d)if(typeof d==='object')fields.forEach(f=>{if(d[f]===undefined)d[f]=''})});return v};"),
("if(valid(v))state=v","if(valid(norm(v)))state=v"),
("if(!valid(v))throw Error();","if(!valid(norm(v)))throw Error();"),
("const str=v=>typeof v==='string'&&v.length<=10000;","const str=v=>typeof v==='string'?v.length<=10000:false;"),
(VALID_OLD,VALID_NEW),
("if(state.choice!=='manual'&&!filled(state.choice))state.choice='manual';","if(state.choice!=='manual'?!filled(state.choice):false)state.choice='manual';"),
("if(state.choice!=='manual'&&filled(state.choice)){","if(state.choice!=='manual'?filled(state.choice):false){"),
]
for a,b in reps:
    assert a in js, a
    js=js.replace(a,b)
assert '&' not in js, re.findall(r'.{20}&.{20}',js)

html=f'''<!-- wp:html -->
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Manrope:wght@400;700&display=swap" rel="stylesheet"><style>{base}{vars_css}{zk}{page_css}</style>
<div class="tr-wp" id="tr"><header class="topbar"><div class="wrap"><div class="brand">LET YOUR SOUL GLOW</div><div class="dots" aria-label="Tydzień 3 z 6"><em style="font-style:normal;margin-right:6px">Proces</em><i class="on">I</i><i class="on">II</i><i>III</i><i>IV</i></div></div></header><main>
<section class="hero"><img src="{IMG}" alt="Filiżanka kawy, otwarty notes i jasna szachowa królowa w ciepłym świetle" fetchpriority="high"><div class="wrap hero-inner"><div class="eyebrow gold">Tydzień III · czas dla Ciebie</div><h1>Pomiędzy<br><em>ruchami.</em></h1><p class="tagline">Nie każdy ruch trzeba wykonać natychmiast.</p><p class="intro">Po dwóch spotkaniach czas na chwilę oddechu. Zobacz, co z naszych rozmów pojawia się w Twojej zwykłej codzienności.</p><a class="button" href="#journal">Otwórz swój dziennik <span aria-hidden="true">↓</span></a></div></section>
<div class="zk">{main}<div id="printNotes" class="print-notes"></div></div>
</main><footer class="foot">LET YOUR SOUL GLOW · Joanna Dorobisz<br>© 2026 Joanna Dorobisz · Let Your Soul Glow. Materiały Procesu są przeznaczone wyłącznie dla uczestniczek.</footer>
<script>{js}</script></div>
<!-- /wp:html -->'''
open(OUT,'w').write(html)
print(len(html))
