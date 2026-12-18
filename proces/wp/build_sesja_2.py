import re, sys
SRC='/root/.claude/uploads/75144f64-dc31-5915-b5c5-107f91ba2fd3/1a367570-Twoj_ruch_Sesja_2_Za_kurtyna_1.html'
D1='/home/user/JunoAI-Influencer/wyzwanie/wp/twoj-ruch-dzien-1.txt'
OUT='/home/user/JunoAI-Influencer/proces/wp/proces-sesja-2.txt'
IMG=sys.argv[1] if len(sys.argv)>1 else 'https://letyoursoulglow.net/wp-content/uploads/2026/12/proces-sesja-2-za-kurtyna.jpg'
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
      .replace('Chess,serif',SYM))
tc=re.sub(r'(\d)px Cormorant\b',r'\1px var(--serif)',tc); tc=re.sub(r'(\d)px Manrope\b',r'\1px var(--sans)',tc)
tc=re.sub(r'/[\d.]+ Manrope\b',lambda m:m.group(0).replace('Manrope','var(--sans)'),tc)
tc=re.sub(r'/1(\.\d+)? Cormorant\b',lambda m:m.group(0).replace('Cormorant','var(--serif)'),tc)
assert 'Cormorant' not in tc and 'Manrope' not in tc and 'Chess' not in tc, re.findall(r'.{30}(?:Cormorant|Manrope|Chess).{10}',tc)
# rename classes that clash with the WP base
tc=tc.replace('.section-head','.zhead').replace('.section','.zsec').replace('.footer-quote','.zquote').replace('.footer','.zfoot').replace('.privacy','.zprivacy')
DROPSEL=('*','html','body','h1','.brand','.brand small','.brand strong','.top','.week','.zfoot','a')
DROPPFX=('.hero','.kicker{')
PRINTMAP={'.top':'#tr .topbar','.hero':'#tr .hero','.zfoot':'#tr .foot','body':'body','.page':'#tr .zk .page'}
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

# ---- markup
main=src[src.index('<main>')+6:src.index('</main>')]
main=(main.replace('class="section"','class="zsec"').replace('class="section-head"','class="zhead"')
      .replace('class="footer-quote"','class="zquote"').replace('class="privacy"','class="zprivacy"'))
main=main.replace('<p class="zprivacy">','<p class="zprivacy">🔒 ')

# ---- JS (no ampersands for WordPress)
js=src[src.index('<script>')+8:src.index('</script>')]
reps=[
("if(x.depth!==undefined&&(!Array.isArray(x.depth)||!x.depth.every(id=>ids.has(id))))return false;","if(x.depth!==undefined?(!Array.isArray(x.depth)||!x.depth.every(id=>ids.has(id))):false)return false;"),
("if(x.focus!==null&&!x.selected.includes(x.focus))return false;","if(x.focus!==null?!x.selected.includes(x.focus):false)return false;"),
("return fields.every(id=>typeof x.notes[id]==='string'&&x.notes[id].length<=10000)&&Object.keys(x.answers).every(id=>ids.has(id)&&Array.isArray(x.answers[id])&&x.answers[id].length===5&&x.answers[id].every(v=>typeof v==='string'&&v.length<=10000))",
 "const okS=v=>typeof v==='string'?v.length<=10000:false;if(!fields.every(id=>okS(x.notes[id])))return false;return Object.keys(x.answers).every(id=>ids.has(id)?(Array.isArray(x.answers[id])?(x.answers[id].length===5?x.answers[id].every(okS):false):false):false)"),
("create('span','sym',r.symbol)","create('span','sym',r.symbol+'\\uFE0E')"),
]
for a,b in reps:
    assert a in js, a
    js=js.replace(a,b)
assert '&' not in js, re.findall(r'.{20}&.{20}',js)

html=f'''<!-- wp:html -->
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Manrope:wght@400;700&display=swap" rel="stylesheet"><style>{base}{vars_css}{zk}{page_css}</style>
<div class="tr-wp" id="tr"><header class="topbar"><div class="wrap"><div class="brand">LET YOUR SOUL GLOW</div><div class="dots" aria-label="Sesja 2 z 4"><em style="font-style:normal;margin-right:6px">Proces</em><i class="on">I</i><i class="on">II</i><i>III</i><i>IV</i></div></div></header><main>
<section class="hero"><img src="{IMG}" alt="Złota królowa na szachownicy za uchyloną bordową kurtyną" fetchpriority="high"><div class="wrap hero-inner"><div class="eyebrow gold">Sesja II z IV · przygotowanie</div><h1>Za<br><em>kurtyną.</em></h1><p class="tagline">Nie wszystkie reguły, według których grasz, sama wybrałaś.</p><p class="intro">Przed nami kolejny etap. Przyjrzymy się temu, co dzieje się pomiędzy sytuacją a Twoją reakcją. Z ciekawością, nie z oceną.</p><a class="button" href="#checkin">Odsłoń kolejny fragment <span aria-hidden="true">↓</span></a></div></section>
<div class="zk">{main}</div>
</main><footer class="foot">LET YOUR SOUL GLOW · Joanna Dorobisz<br>© 2026 Joanna Dorobisz · Let Your Soul Glow. Materiały Procesu są przeznaczone wyłącznie dla uczestniczek.</footer>
<script>{js}</script></div>
<!-- /wp:html -->'''
open(OUT,'w').write(html)
print(len(html))
