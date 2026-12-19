# Strony potwierdzenia decyzji po sesji I (na bazie proces-decyzja.txt)
import re
base=open('proces-decyzja.txt').read()
extra='#tr .steps{margin-top:40px;display:grid;gap:12px}#tr .step{background:#fff;border:1px solid var(--line);border-left:3px solid var(--gold);padding:18px 22px;font-size:.95rem;color:#5d5048}#tr .step b{color:var(--ink)}#tr .sign{font-family:var(--serif);font-style:italic;font-size:2.3rem;color:var(--burgundy);margin-top:34px}'
base=base.replace('</style>',extra+'</style>',1)
GO='''<section class="dec"><div class="wrap narrow"><div class="eyebrow gold">Proces · kontynuuję</div>
<h1>Gramy <em>dalej.</em> <span style="color:var(--gold);font-size:.6em" aria-hidden="true">♛&#xFE0E;</span></h1>
<p class="lead">Dziękuję za Twoją decyzję. Kolejny ruch należy do Ciebie i właśnie go wykonałaś.</p>
<p>Wybrane wcześniej terminy sesji II–IV zostają bez zmian. Materiały drugiego tygodnia są już w drodze do Twojej skrzynki, ale możesz zajrzeć do nich od razu.</p>
<p class="key">Za kurtyną czeka kilka reguł, które warto poznać bliżej.</p>
<div class="steps"><div class="step"><b>♟ Tydzień II:</b> przygotowanie do sesji II „Za kurtyną”. Wystarczy kilkanaście minut przed spotkaniem.</div><div class="step"><b>♞ Terminy:</b> gdyby któryś przestał pasować, odpowiedz na dowolnego maila ode mnie, a znajdziemy inny.</div></div>
<a class="button" href="https://letyoursoulglow.net/proces-sesja-2/">Zaglądam za kurtynę <span aria-hidden="true">→</span></a>
<p class="sign">Do zobaczenia, Joanna</p>
</div></section>'''
STOP='''<section class="dec"><div class="wrap narrow"><div class="eyebrow gold">Proces · kończę na etapie I</div>
<h1>Dziękuję za <em>tę partię.</em></h1>
<p class="lead">Twoja decyzja jest przyjęta. Nie musisz jej nikomu tłumaczyć, także mnie.</p>
<p>Czasem jedna partia wystarczy, żeby zobaczyć planszę inaczej. Czasem po prostu nie jest to właściwy moment. Obie odpowiedzi są w porządku.</p>
<div class="steps"><div class="step"><b>Zwrot:</b> zatrzymuję £75 za etap I (sesję I i materiały), a £172 zwracam w ciągu 14 dni, tą samą metodą płatności.</div><div class="step"><b>Terminy:</b> odwołuję zarezerwowane sesje II–IV. Nie musisz niczego robić w kalendarzu.</div><div class="step"><b>Potwierdzenie:</b> dostaniesz ode mnie krótkiego maila, gdy zwrot zostanie zlecony.</div></div>
<p class="key">Twoja plansza zostaje z Tobą. Notatki i mapa też.</p>
<p class="note">Kliknęłaś przez pomyłkę? Odpowiedz na mojego ostatniego maila albo napisz na contact@letyoursoulglow.net, a wszystko odkręcimy.</p>
<p class="sign">Z serdecznością, Joanna</p>
</div></section>'''
for name,sec,dots in [('proces-kontynuuje.txt',GO,'Po sesji 1 z 4'),('proces-koncze.txt',STOP,'Po sesji 1 z 4')]:
    out=re.sub(r'<section class="dec">.*?</section>',lambda m:sec,base,flags=re.S)
    assert out!=base and 'mailto:' not in out and '<script' not in sec
    open(name,'w').write(out)
