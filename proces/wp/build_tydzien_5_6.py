"""Tydzień V (Strategia królowej) i VI (Twoja gra) -> treść stron WordPress.
Używa tej samej konwersji CSS co tydzień IV (kod czytany z build_tydzien_4.py).
Skrypt strony jest zapisany w base64, bo WordPress psuje znak & w skryptach.
Użycie: python3 build_tydzien_5_6.py <url-grafiki-5> <url-grafiki-6> <url-podgladu-talii> <url-pdf-talii>
"""
import re, sys, base64, os
HERE=os.path.dirname(os.path.abspath(__file__))
P=os.path.dirname(HERE)
D1='/home/user/JunoAI-Influencer/wyzwanie/wp/twoj-ruch-dzien-1.txt'
U='https://letyoursoulglow.net/wp-content/uploads/2026/12/'
IMG5,IMG6,GIFT,PDF=(sys.argv[1:5] if len(sys.argv)>4 else
  [U+'proces-tydzien-5-strategia.jpg',U+'proces-tydzien-6-twoja-gra.jpg',U+'krolewska-talia-podglad.webp',U+'Twoj_ruch_Krolewska_talia.pdf'])

T4=open(os.path.join(HERE,'build_tydzien_4.py'),encoding='utf-8').read()
SEG=T4[T4.index('SYM='):T4.index('vars_css=')]

def convert(src):
    g={'re':re,'d1':open(D1).read(),'src':src}
    exec(SEG,g)
    return g['base'],g['root'],g['zk']

def markup(src):
    main=src[src.index('<main>')+6:src.index('</main>')]
    main=(main.replace('class="button','class="zbtn').replace('class="page section"','class="page zsec"').replace('class="section"','class="zsec"')
          .replace('class="section-head"','class="zhead"').replace('class="footer-quote"','class="zquote"').replace('class="privacy"','class="zprivacy"'))
    main=re.sub(r'<span class="chess">([♔-♟])</span>',r'<span class="chess">\1&#xFE0E;</span>',main)
    return main

def script(src,reps=()):
    js=src[src.rindex('<script>')+8:src.rindex('</script>')]
    for a,b in reps:
        assert a in js, a[:80]
        js=js.replace(a,b)
    b64=base64.b64encode(js.encode('utf-8')).decode()
    return ("<script>(function(){var b=atob('"+b64+"'),u=new Uint8Array(b.length);"
            "for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i);(0,eval)(new TextDecoder().decode(u))})()</script>")

def page(src,dots_on,week_no,hero,page_css='',reps=(),mreps=()):
    base,root,zk=convert(src)
    vars_css='#tr .zk{'+root+';font-size:14px;line-height:1.65;background:var(--cream);color:var(--ink)}#tr .zk h2,#tr .zk h3{font-family:var(--serif);font-weight:400;line-height:1.08;margin:0}#tr .zk p{margin:0}#tr .zk ::placeholder{color:#a39385;opacity:1}'
    common_css='''#tr .hero .eyebrow{display:inline-flex}
@media(min-width:851px){#tr .hero img{left:auto;right:0;width:60%}#tr .hero:before{background:linear-gradient(90deg,#141110 0%,#141110 40%,#141110b0 52%,#14111000 70%),linear-gradient(0deg,#141110a0,transparent 35%)}}
@media print{#tr .topbar,#tr .foot,#tr .hero{display:none!important}}
#tr .hero h1{font-size:clamp(3.6rem,6.6vw,6.4rem);line-height:.9;max-width:780px}
#tr .zk .page.zsec{padding-left:32px;padding-right:32px}
@media(max-width:600px){#tr .hero h1{font-size:clamp(3rem,12.5vw,4.2rem)}#tr .zk .page.zsec{padding-left:16px;padding-right:16px}}'''
    main=markup(src)
    for a,b in mreps:
        assert a in main, a[:80]
        main=main.replace(a,b)
    dots=''.join(f'<i class="on">{r}</i>' if i<dots_on else f'<i>{r}</i>' for i,r in enumerate(['I','II','III','IV']))
    js=script(src,reps)
    assert '&' not in main.replace('&#xFE0E;',''), re.findall(r'.{30}&.{30}',main)
    return f'''<!-- wp:html -->
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Manrope:wght@400;700&display=swap" rel="stylesheet"><style>{base}{vars_css}{zk}{common_css}{page_css}</style>
<div class="tr-wp" id="tr"><header class="topbar"><div class="wrap"><div class="brand">LET YOUR SOUL GLOW</div><div class="dots" aria-label="Tydzień {week_no} z 6"><em style="font-style:normal;margin-right:6px">Proces</em>{dots}</div></div></header><main>
{hero}
<div class="zk">{main}<div id="printNotes" class="print-notes"></div></div>
</main><footer class="foot">LET YOUR SOUL GLOW · Joanna Dorobisz<br>© 2026 Joanna Dorobisz · Let Your Soul Glow. Materiały Procesu są przeznaczone wyłącznie dla uczestniczek.</footer>
{js}</div>
<!-- /wp:html -->'''

SYMJS="{queen:'♛\\uFE0E',pawn:'♟\\uFE0E',knight:'♞\\uFE0E',rook:'♜\\uFE0E',bishop:'♝\\uFE0E',king:'♚\\uFE0E'}"

# ---------- Tydzień V
s5=open(os.path.join(P,'Twoj_ruch_Tydzien_5_Strategia_krolowej.html'),encoding='utf-8').read()
SZAFA=U+'proces-szafa-z-rolami.webp'
s5=re.sub(r"background-image:url\('data:image/webp;base64,[A-Za-z0-9+/=]+'\)","background-image:url('"+SZAFA+"')",s5)
assert 'data:image' not in s5[:s5.index('</style>')]
hero5=f'''<section class="hero"><img src="{IMG5}" alt="Złota szachowa królowa na szachownicy obok otwartego notesu z rozpisanymi partiami" fetchpriority="high"><div class="wrap hero-inner"><div class="eyebrow gold">Tydzień V · sesja IV</div><h1>Strategia <em>królowej.</em></h1><p class="tagline">Jeden ruch może zmienić sytuację. Strategia pomaga zmienić sposób, w jaki układasz swoje życie.</p><p class="intro">Nie chodzi o to, żeby mieć wszystko pod kontrolą. Chodzi o to, żeby Twoje potrzeby, plany i wybory miały na planszy swoje stałe miejsce.</p><a class="button" href="#start">Ułóż swoją strategię <span aria-hidden="true">↓</span></a></div></section>'''
w5=page(s5,4,5,hero5,mreps=[('class="section wardrobe"','class="zsec wardrobe"')])
open(os.path.join(HERE,'proces-tydzien-5.txt'),'w').write(w5); print('V',len(w5))

# ---------- Tydzień VI
s6=open(os.path.join(P,'Twoj_ruch_Tydzien_6_Twoja_gra.html'),encoding='utf-8').read()
s6=re.sub(r"atob\('[A-Za-z0-9+/=]{1000,}'\)","atob('')",s6)
hero6=f'''<section class="hero"><img src="{IMG6}" alt="Jasna szachowa królowa na planszy w ciepłym, spokojnym świetle" fetchpriority="high"><div class="wrap hero-inner"><div class="eyebrow gold">Tydzień VI · integracja</div><h1>Twoja plansza. <em>Twoja gra.</em></h1><p class="tagline">Nie musisz zaczynać od nowa. Możesz zobaczyć, gdzie jesteś dzisiaj.</p><p class="intro">Sześć tygodni temu zaczęłaś przyglądać się swojej planszy. Teraz możesz do niej wrócić i zauważyć, co zmieniło się w Twoich wyborach, myśleniu lub codziennym życiu.</p><a class="button" href="#returnBoard">Wróć do planszy <span aria-hidden="true">↓</span></a></div></section>'''
giftimg=re.search(r'<img class="gift-img" src="([^"]+)"',s6).group(1)
s6=s6.replace(giftimg,GIFT)
reps6=[
("const shapes={queen:'♛',pawn:'♟',knight:'♞',rook:'♜',bishop:'♝',king:'♚'}","const shapes="+SYMJS),
(s6[s6.index("$('downloadDeck').addEventListener"):s6.index("$('upload').addEventListener")],""),
]
mreps6=[('<button id="downloadDeck" class="zbtn" type="button">Pobierz swoją talię (PDF) ↓</button>',
         f'<a id="downloadDeck" class="zbtn" href="{PDF}" download="Twoj_ruch_Krolewska_talia.pdf">Pobierz swoją talię (PDF) ↓</a>')]
page6_css='#tr .hero img{object-position:30% center}'
w6=page(s6,4,6,hero6,page6_css,reps6,mreps6)
open(os.path.join(HERE,'proces-tydzien-6.txt'),'w').write(w6); print('VI',len(w6))
