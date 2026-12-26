import os
G="https://www.facebook.com/groups/1213154817798232"
U="https://letyoursoulglow.net/wp-content/uploads/2026/12/"
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"bloki")
CSS=('<style>#tr .pg{background:#f5efe5;color:#302620;padding:84px 0;font-family:Manrope,Arial,sans-serif}#tr .pg .pgw{max-width:760px;width:calc(100% - 48px);margin:0 auto}'
'#tr .pg .ey{font-size:.72rem;letter-spacing:.2em;text-transform:uppercase;font-weight:700;color:#9a7a45}'
'#tr .pg h3{font-family:"Cormorant Garamond",Georgia,serif;font-style:italic;font-weight:400;font-size:clamp(2rem,3.8vw,2.8rem);line-height:1.12;color:#702b40;margin:8px 0 22px}'
'#tr .pg figure{margin:0 0 26px}#tr .pg img{display:block;width:100%;height:auto;border-radius:4px;box-shadow:0 18px 40px #3026201f}'
'#tr .pg p{color:#5b4d43;line-height:1.8;margin:0 0 14px}'
'#tr .pg .wait{border-left:2px solid #bca06d;padding:14px 20px;background:#fffdf9;margin:22px 0;color:#4a3d35}'
'#tr .pg .go{display:inline-flex;gap:14px;align-items:center;margin-top:14px;padding:15px 24px;background:#702b40;color:#fff;font-size:.88rem;font-weight:700;text-decoration:none;transition:background .25s}'
'#tr .pg .go:hover{background:#561f31}#tr .pg .note{font-size:.8rem;color:#8a7b6d;margin-top:16px}'
'@media(max-width:600px){#tr .pg{padding:60px 0}#tr .pg .pgw{width:calc(100% - 40px)}}</style>')
BTN=f'<a class="go" href="{G}" target="_blank" rel="noopener">Przejdź do grupy na Facebooku <span aria-hidden="true">→</span></a>'
NOTE='<p class="note">Udział w grupie jest dobrowolny. To, co bardzo osobiste, możesz zachować na nasze spotkanie.</p>'
WAIT=('<p class="wait">W grupie są już wpisy do wszystkich sześciu tygodni. Poczekaj zawsze na mail z danym tygodniem. '
      'Pytanie i Twoje przemyślenia nabiorą sensu dopiero wtedy, gdy dostaniesz dostęp do tego tygodnia. Dlatego zaglądaj do wpisu z numerem tygodnia, który właśnie dostałaś.</p>')
def script(anchor,where):
    return ('<script>(function(){var z=document.getElementById("grupa-procesu"),a=document.querySelector("'+anchor+'");'
            'if(z&&a){a.parentNode.insertBefore(z,'+('a.nextSibling' if where=='after' else 'a')+')}})();</script>')
def wrap(inner,anchor,where):
    return '<!-- wp:html -->\n'+CSS+'<section class="pg" id="grupa-procesu"><div class="pgw">'+inner+'</div></section>'+script(anchor,where)+'\n<!-- /wp:html -->\n'
ALT={1:"Złoty pionek przy mapie ogrodu, kompasie i walizce",2:"Złoty pionek zagląda za uchyloną kurtynę do ogrodu",3:"Złoty pionek z motylem przy herbacie, kwiatach i otwartym dzienniku",4:"Złoty pionek i trzy strzałki w różnych kierunkach",5:"Pionek, fotel z niebieską poduszką i królowa na szachownicy",6:"Pionek przed lustrem, w którym odbija się królowa"}
pow=('<div class="ey">Grupa uczestniczek</div><h3>Nie zostajesz z tym sama w mailach.</h3>'
 f'<figure><img src="{U}proces-grupa-okladka.webp" alt="Twój ruch. Twoja gra. Pionek z motylem i królowa przed ogrodem" width="1200" height="626" loading="lazy"></figure>'
 '<p>Na czas procesu jest dla Ciebie prywatna grupa na Facebooku „Twój ruch. Twoja gra.” To miejsce, gdzie możesz podzielić się przemyśleniami, pokazać, co zrobiłaś z zadaniem, albo po prostu poczytać, jak idzie innym.</p>'
 '<p>Co tydzień zostawię tam jedno pytanie albo mały eksperyment. Możesz odpowiedzieć zdjęciem, jednym zdaniem albo tylko poczytać. Ja też tam jestem, na żywo.</p>'
 +WAIT+
 '<p>Każda z nas pracuje we własnym tempie. Jeśli w czyjejś historii rozpoznasz kawałek swojej, możesz napisać choćby „U mnie też tak jest”. Czasem właśnie na te cztery słowa ktoś czeka.</p>'
 +BTN+NOTE)
open(f"{OUT}/powitanie.txt","w").write(wrap(pow,"#tr section#droga","after"))
for t in range(1,7):
    inner=(f'<div class="ey">Grupa uczestniczek · Tydzień {t}</div><h3>Podziel się przemyśleniami</h3>'
     f'<figure><img src="{U}proces-grupa-tydzien-{t}.webp" alt="{ALT[t]}" width="1200" height="675" loading="lazy"></figure>'
     f'<p>W grupie czeka wpis „Tydzień {t}” z jednym pytaniem albo małym eksperymentem. Możesz zostawić w komentarzu zdjęcie, jedno zdanie albo po prostu poczytać.</p>'
     '<p>Jeśli chcesz dodać coś od siebie w tym tygodniu, przemyślenie, pytanie albo to, co zrobiłaś z zadaniem, tam też jest na to miejsce.</p>'
     +WAIT+
     '<p>Zajrzyj też do innych. Jeśli w czyjejś historii rozpoznasz kawałek swojej, wystarczy „U mnie też tak jest”.</p>'
     +BTN+NOTE)
    open(f"{OUT}/tydzien-{t}.txt","w").write(wrap(inner,"#tr footer.foot","before"))
print("ok")
