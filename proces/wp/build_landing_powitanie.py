# Landing Procesu + strona powitalna: pliki Joanny -> blok wp:html (#tr), nasze grafiki, humor Joanny, cena £247
import re
U='https://letyoursoulglow.net/wp-content/uploads/2026/12/'
SYM='"Segoe UI Symbol","Apple Symbols","Noto Sans Symbols 2","DejaVu Sans",serif'
REG='https://letyoursoulglow.net/regulamin-twoj-ruch-proces/'
PRIV='https://letyoursoulglow.net/polityka-prywatnosci/'
D='/home/user/JunoAI-Influencer/proces/'

def load(fn):
    s=open(D+fn,encoding='utf-8').read()
    return re.sub(r'data:image/[a-z]+;base64,[A-Za-z0-9+/=]+','DATAIMG',s)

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
        j=css.index('{',i);k=css.index('}',j)
        yield ('rule',css[i:j].strip(),css[j:k+1]);i=k+1

def scope(css):
    out=[]
    for t,h,b in blocks(css):
        if t=='at':
            if 'prefers-reduced-motion' in h: continue
            out.append(h+'{'+scope(b)+'}'); continue
        sels=[]
        for x in h.split(','):
            x=x.strip()
            if x==':root': sels.append('#tr')
            elif x=='*': sels+=['#tr','#tr *']
            elif x=='html': sels.append('html')
            elif x=='body': sels.append('#tr')
            else: sels.append('#tr '+x)
        out.append(','.join(sels)+b)
    return ''.join(out)

def css_of(s):
    c=s[s.index('<style>')+7:s.index('</style>')]
    c=re.sub(r'@font-face\{[^}]*\}','',c)
    c=c.replace('Chess,Georgia,serif',SYM).replace('Cormorant,Georgia,serif','var(--serif)')
    assert 'Chess' not in c and 'Cormorant,' not in c, re.findall(r'.{20}(?:Chess|Cormorant).{20}',c)
    c=c.replace('Manrope,Arial,sans-serif','var(--sans)')
    reset=('#tr{--serif:"Cormorant Garamond",Georgia,serif;--sans:Manrope,Arial,sans-serif;margin-left:calc(50% - 50vw);margin-right:calc(50% - 50vw);text-align:left}'
           '#tr h1,#tr h2,#tr h3{color:inherit;text-transform:none;padding:0}#tr ul{margin:0}#tr a{background-image:none}'
           '#tr .button,#tr button{box-shadow:none;text-transform:none;letter-spacing:normal}#tr img{max-width:100%;border-radius:0}')
    extra=('#tr .quip{font:italic 27px/1.3 var(--serif);color:var(--wine);margin-top:16px}#tr .dark .quip{color:var(--gold-light)}#tr .section-head p.quip{color:var(--wine)}'
           '#tr .closing .crown-line{font:italic clamp(26px,3vw,34px)/1.25 var(--serif);color:var(--gold-light)}'
           '#tr .offer-price .included{font-size:14px}#tr .offer-price .included em{font-style:italic}#tr .offer-price .small a{color:var(--wine);text-decoration:underline}'
           '#tr .for-grid a{color:var(--wine);text-decoration:underline}#tr .welcome-hero .hero-picture{object-position:92% center}')
    return reset+scope(c)+extra

def body_of(s):
    b=s[s.index('<body>')+6:s.index('</body>')]
    b=re.sub(r'<script>.*?</script>','',b,flags=re.S)
    for g in '♛♞♟':
        b=b.replace('>'+g+'<','>'+g+'&#xFE0E;<')
    return b

def imgs(b,lst):
    parts=b.split('src="DATAIMG"')
    assert len(parts)==len(lst)+1,(len(parts)-1,len(lst))
    out=parts[0]
    for (src,alt),p in zip(lst,parts[1:]):
        p=re.sub(r'^ alt="[^"]*"',' alt="'+alt+'"',p)
        out+='src="'+U+src+'" loading="lazy"'+p
    return out

def rep(b,a,c):
    assert a in b, a[:80]
    return b.replace(a,c)

def wrap(css,body,script=''):
    return ('<!-- wp:html -->\n<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;1,400&family=Manrope:wght@400;700&display=swap" rel="stylesheet"><style>'
            +css+'</style>\n<div class="tr-wp" id="tr">'+body.strip()+'\n'+script+'</div>\n<!-- /wp:html -->')

# ================= LANDING =================
s=load('Twoj_ruch_Proces_Landing.html'); css=css_of(s); b=body_of(s)
b=imgs(b,[
 ('proces-krolowa-lustro.webp','Pionek przed lustrem, w którym odbija się królowa'),
 ('proces-tydzien-4-ruch.jpg','Złota królowa na skraju szachownicy, w ciepłym świetle'),
 ('proces-sesja-1-plansza.jpg','Złota królowa wśród czarnych figur na bordowej szachownicy'),
 ('proces-sesja-2-za-kurtyna.jpg','Szachownica za uchyloną bordową kurtyną'),
 ('proces-tydzien-3-pomiedzy-ruchami.jpg','Filiżanka kawy, otwarty notes i jasna królowa przy oknie'),
 ('proces-tydzien-4-ruch.jpg','Złota królowa gotowa do ruchu'),
 ('proces-tydzien-5-strategia.jpg','Złota królowa obok notesu z rozpisanymi partiami'),
 ('proces-tydzien-6-twoja-gra.jpg','Jasna królowa na jasnej szachownicy'),
 ('proces-krolowa-jedwab.webp','Złota figura królowej pod delikatnym szampańskim jedwabiem'),
 ('proces-sesja-1-plansza.jpg','Szachownica z figurami, motyw mapy życia'),
 ('proces-szafa-z-rolami.webp','Dziewięć strojów z szafy z rolami'),
 ('krolewska-talia-podglad.webp','Podgląd kart królewskiej talii'),
])
b=b.replace('src="'+U+'proces-krolowa-lustro.webp" loading="lazy"','src="'+U+'proces-krolowa-lustro.webp" fetchpriority="high"',1)
# 1. Opis procesu
b=rep(b,'<p>Przez sześć tygodni będziemy przyglądać się konkretnym sytuacjom z Twojego życia. Tym, w których chcesz coś zmienić, a jednak wciąż robisz tak samo.</p>',
 '<p>Przez sześć tygodni zajrzymy na Twoją życiową szachownicę, za kurtynę, a nawet do Twojej szafy.</p><p class="quip">Spokojnie. Nie będziemy oceniać Twojej kolekcji sukienek. Interesują nas stroje, które zakładasz, gdy ktoś czegoś od Ciebie potrzebuje.</p><p>Będziemy przyglądać się konkretnym sytuacjom z Twojego życia. Tym, w których chcesz coś zmienić, a jednak wciąż robisz tak samo.</p>')
# 3. Sesje
b=rep(b,'Możesz odmówić wykonania ćwiczenia lub je przerwać.</p>',
 'Możesz odmówić wykonania ćwiczenia lub je przerwać.</p><p class="quip">Nie będziemy szukać w Tobie kolejnych rzeczy do naprawienia. Nie jesteś przecież pralką na gwarancji.</p>')
# 2. Materiały
b=rep(b,'<p>Otrzymasz osobiste materiały do samodzielnej refleksji, które możesz uzupełniać, zapisywać, drukować i wykorzystywać po spotkaniach. To nie są kolejne wykłady do odhaczenia.</p>',
 '<div><p>Otrzymasz własną szachownicę, dziennik obserwacji, garderobę pełną ról, osobistą strategię i królewską talię. Możesz je uzupełniać, zapisywać, drukować i wracać do nich po spotkaniach. To nie są kolejne wykłady do odhaczenia.</p><p class="quip">Pałac i służba we własnym zakresie.</p></div>')
# 4. Rezultaty
b=rep(b,'Jeśli potrzebujesz takiego wsparcia, warto skorzystać z odpowiednio wykwalifikowanego specjalisty.</li></ul></article></div>',
 'Jeśli potrzebujesz takiego wsparcia, warto skorzystać z odpowiednio wykwalifikowanego specjalisty.</li></ul></article></div><p class="bigline" style="text-align:center;max-width:820px;margin-left:auto;margin-right:auto">Nie musisz rzucać pracy, zmieniać partnera ani kupować biletu na Bali. Zaczniemy od spraw, które dzieją się w Twoim życiu teraz. Bali może poczekać.</p>')
# 5. Cena
b=rep(b,'<div class="amount">£250</div>','<div class="amount">£247</div><p class="included">W cenie cztery indywidualne spotkania, sześć tygodni procesu i wszystkie materiały. <em>Korzystanie z własnego zdrowego rozsądku bez dodatkowych opłat.</em></p>')
b=rep(b,'<!-- Przed publikacją dodaj tutaj linki do regulaminu i polityki prywatności. --><p class="small">Przed zakupem zapoznaj się z warunkami uczestnictwa i zasadami rezerwacji sesji.</p>',
 '<p class="small">Przed zakupem zapoznaj się z <a href="'+REG+'">regulaminem</a> (warunki uczestnictwa, rezerwacji sesji i zwrotów) oraz <a href="'+PRIV+'">polityką prywatności</a>.</p>')
b=b.replace('<!-- KONFIGURACJA: wstaw prawdziwy adres Stripe w href, usuń aria-disabled i ustaw data-ready="true". -->','')
STRIPE='https://buy.stripe.com/3cI28sflo32K2vj8VkgMw0h'
b=rep(b,'Po zapisie otrzymasz wiadomość powitalną oraz instrukcje rezerwacji pierwszej sesji. Kolejne spotkania będziemy planować w trakcie procesu.','Po zapisie od razu wybierzesz terminy wszystkich czterech sesji. Dostaniesz też ode mnie wiadomość powitalną z materiałami pierwszego tygodnia.')
b=rep(b,'Terminy ustalamy w trakcie procesu.','Terminy wybierasz sama w kalendarzu zaraz po zapisie.')
b=rep(b,'<a class="button" id="checkout" href="#zapis" aria-disabled="true" data-ready="false">Dołączam do procesu →</a><p id="checkout-note" class="small">Link do płatności zostanie dodany przed uruchomieniem zapisów.</p>',
 '<a class="button" id="checkout" href="'+STRIPE+'" data-ready="true">Dołączam do procesu →</a><p id="checkout-note" class="small" hidden>Link do płatności zostanie dodany przed uruchomieniem zapisów.</p>')
b=rep(b,'<div class="kicker">Proces indywidualny</div><h2>Twój ruch.</h2>',
 '<div class="kicker">6 tygodni świadomej zmiany</div><h2>Twój ruch.</h2><p class="offer-motto">Głęboka praca. Lekka forma.</p><p class="quip">Poważne podejście do człowieka, ale niekoniecznie do całej królewskiej ceremonii.</p>')
# 6. Zakończenie
b=rep(b,'<p>Nie musisz przebudowywać całego życia w sześć tygodni. Możesz zacząć od tego, że Twoje wybory znów będą miały w nim swoje miejsce.</p>',
 '<p>Być może przez lata byłaś królową organizacji cudzego życia.</p><p class="crown-line">Sprawdźmy, jak Ci pójdzie z własnym.</p><p class="rules-line">Proces jest nauką grania według własnych zasad. <span aria-hidden="true">♛&#xFE0E;</span></p>')
b=b.replace('<footer class="footer">LET YOUR SOUL GLOW · TWÓJ RUCH</footer>','<footer class="footer">LET YOUR SOUL GLOW · TWÓJ RUCH · © 2026 Joanna Dorobisz</footer>')
assert '£250' not in b and 'DATAIMG' not in b
js="<script>(function(){var c=document.getElementById('checkout');if(!c)return;var ok=c.dataset.ready==='true'?/^https:\\/\\//i.test(c.getAttribute('href')):false;if(ok){c.removeAttribute('aria-disabled');document.getElementById('checkout-note').hidden=true}else{c.addEventListener('click',function(e){e.preventDefault()})}})()</script>"
L=wrap(css+'#tr .offer-motto{font:28px/1.2 var(--serif);color:var(--gold-light);margin:14px 0 0}#tr .rules-line{margin-top:18px;font-size:.78rem;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--gold)}',b,js); assert '&&' not in js
open(D+'wp/proces-landing.txt','w').write(L)

# ================= POWITANIE =================
s=load('Twoj_ruch_Proces_Powitanie.html'); b=body_of(s)
b=imgs(b,[('proces-tydzien-3-pomiedzy-ruchami.jpg','Filiżanka kawy, otwarty notes i jasna królowa przy oknie'),
          ('proces-krolowa-jedwab.webp','Złota figura królowej pod delikatnym szampańskim jedwabiem')])
b=b.replace('src="'+U+'proces-tydzien-3-pomiedzy-ruchami.jpg" loading="lazy"','src="'+U+'proces-tydzien-3-pomiedzy-ruchami.jpg" fetchpriority="high"',1)
b=rep(b,'i nie musisz jednocześnie załatwiać innych spraw.','i nie musisz jednocześnie załatwiać innych spraw. Pranie poczeka. Ono zawsze czeka.')
b=rep(b,'<p>To nie jest kurs, który trzeba zdać. Korzystaj z materiałów na tyle, na ile są Ci w danym momencie potrzebne.</p>','<div><p>To nie jest kurs, który trzeba zdać. Korzystaj z materiałów na tyle, na ile są Ci w danym momencie potrzebne.</p><p class="quip">Nikt nie będzie sprawdzał zeszytów czerwonym długopisem.</p></div>')
b=rep(b,'w otrzymanych informacjach i regulaminie.','w otrzymanych informacjach i <a href="'+REG+'">regulaminie</a>.')
b=rep(b,'style="font:italic 32px Cormorant,Georgia,serif;color:var(--gold-light)"','class="crown-line"')
TC='https://tidycal.com/jdorobisz/zycie-z-wieksza-swoboda'
b=rep(b,'<a class="button" href="#pierwsze">Zobacz, od czego zaczynamy ↓</a>',
 '<a class="button" href="'+TC+'" target="_blank" rel="noopener">Zarezerwuj swoje sesje →</a><a class="hero-sub" href="#pierwsze">Najpierw zobacz, od czego zaczynamy ↓</a>')
b=rep(b,'<article><div class="chess">♟&#xFE0E;</div><h3>Sprawdź skrzynkę</h3><p>W wiadomości powitalnej znajdziesz informacje dotyczące rozpoczęcia procesu. Jeśli jej nie widzisz, sprawdź Spam i Oferty.</p></article><article><div class="chess">♞&#xFE0E;</div><h3>Umów pierwsze spotkanie</h3><p>Skorzystaj z linku do kalendarza przesłanego w wiadomości. Na razie zajmij się tylko pierwszą sesją. Kolejne będziemy planować zgodnie z przebiegiem procesu.</p></article>',
 '<article class="book"><div class="chess">♟&#xFE0E;</div><h3>Zarezerwuj swoje cztery sesje</h3><p>Od razu wybierzesz terminy wszystkich spotkań. Najlepiej w takim rytmie:</p><ul class="rhythm"><li><b>Tydzień 1</b> sesja I</li><li><b>Tydzień 2</b> sesja II</li><li class="off"><b>Tydzień 3</b> przerwa, praca własna</li><li><b>Tydzień 4</b> sesja III</li><li><b>Tydzień 5</b> sesja IV</li></ul><p class="tiny">Wygodnie jest wybrać ten sam dzień tygodnia. Gdyby któryś termin przestał pasować, napisz do mnie, a znajdziemy inny.</p><a class="button" href="'+TC+'" target="_blank" rel="noopener">Wybieram terminy →</a></article><article><div class="chess">♞&#xFE0E;</div><h3>Sprawdź skrzynkę</h3><p>Po rezerwacji TidyCal wyśle Ci potwierdzenie terminów. Ode mnie dostaniesz też krótką wiadomość z dostępem do materiałów pierwszego tygodnia. Jeśli jej nie widzisz, sprawdź Spam i Oferty.</p></article>')
b=rep(b,'Sprawdź wiadomość ode mnie, wybierz termin pierwszej sesji i daj sobie trochę przestrzeni.',
 'Zarezerwuj terminy, zajrzyj do skrzynki i daj sobie trochę przestrzeni.')
b=b.replace('<footer class="footer">LET YOUR SOUL GLOW · TWÓJ RUCH</footer>','<footer class="footer">LET YOUR SOUL GLOW · TWÓJ RUCH · © 2026 Joanna Dorobisz</footer>')
assert 'DATAIMG' not in b and 'Cormorant,' not in b
W=wrap(css+'#tr .hero-sub{font-size:13px;color:var(--wine);text-decoration:underline;text-underline-offset:3px}#tr .next-steps .book{border-color:var(--gold);box-shadow:0 10px 25px #442c1112}#tr .rhythm{list-style:none;padding:0;margin:12px 0;display:grid;gap:4px;font-size:13px}#tr .rhythm li{display:flex;gap:10px;padding:5px 0;border-bottom:1px dashed var(--line)}#tr .rhythm b{min-width:78px;color:var(--wine);font-weight:700}#tr .rhythm li.off{color:var(--muted);font-style:italic}#tr .rhythm li.off b{color:var(--muted)}#tr .next-steps .tiny{font-size:12px;color:var(--muted)}#tr .next-steps .book .button{margin-top:14px}',b)
import zapis_ok
W=zapis_ok.inject(W,zapis_ok.PROCES)
open(D+'wp/proces-powitanie.txt','w').write(W)
print(len(L),len(W))
