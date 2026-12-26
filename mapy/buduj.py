import os,sys
D=os.path.dirname(os.path.abspath(__file__));OUT=D+"/bloki"
BASE=sys.argv[1] if len(sys.argv)>1 else "https://letyoursoulglow.net/wp-content/uploads/2026/12/"
CSS=('<style>#tr .mp{background:#faf7f1;padding:26px 0 0;font-family:Manrope,Arial,sans-serif}#tr .mp .mpw{max-width:760px;width:calc(100% - 48px);margin:0 auto}'
'#tr .mp details{background:#fffdf9;border:1px solid #e3d4c1;border-radius:6px;box-shadow:0 10px 28px #30262012}'
'#tr .mp summary{display:flex;align-items:center;gap:16px;padding:12px 16px;cursor:pointer;list-style:none}#tr .mp summary::-webkit-details-marker{display:none}'
'#tr .mp summary img{width:64px;height:64px;object-fit:cover;object-position:top;border-radius:4px;flex:none;border:1px solid #e3d4c1}'
'#tr .mp .t{flex:1;text-align:left}#tr .mp .k{display:block;font-size:.68rem;letter-spacing:.18em;text-transform:uppercase;font-weight:700;color:#9a7a45}'
'#tr .mp .h{display:block;font-family:"Cormorant Garamond",Georgia,serif;font-size:1.35rem;line-height:1.2;color:#702b40}'
'#tr .mp .ar{font-size:.8rem;font-weight:700;color:#702b40;white-space:nowrap}#tr .mp .ar:after{content:" ▾"}#tr .mp details[open] .ar:after{content:" ▴"}'
'#tr .mp .big{padding:0 16px 18px}#tr .mp .big img{display:block;width:100%;max-width:560px;height:auto;margin:0 auto;border-radius:4px}'
'@media(max-width:600px){#tr .mp .mpw{width:calc(100% - 32px)}#tr .mp summary img{width:52px;height:52px}#tr .mp .h{font-size:1.15rem}#tr .mp .ar{font-size:0}#tr .mp .ar:after{font-size:1rem}}</style>')
def blok(img,kick,head,alt):
    src=BASE+img
    return ('<!-- wp:html -->\n'+CSS+'<section class="mp" id="mapa-drogi"><div class="mpw"><details><summary>'
      f'<img src="{src}" alt="" aria-hidden="true" width="64" height="64"><span class="t"><span class="k">{kick}</span><span class="h">{head}</span></span><span class="ar">Pokaż mapę</span></summary>'
      f'<div class="big"><img src="{src}" alt="{alt}" loading="lazy"></div></details></div></section>'
      '<script>(function(){var z=document.getElementById("mapa-drogi"),a=document.querySelector("#tr section.hero");if(z&&a){a.parentNode.insertBefore(z,a.nextSibling)}})();</script>\n<!-- /wp:html -->\n')
W={1:"Twoja pozycja",2:"Ukryte reguły",3:"Cena gry",4:"Nowy ruch",5:"Twoja gra"}
P={1:"Twoje miejsce na planszy",2:"Za kurtyną",3:"Pomiędzy ruchami",4:"Ruch, którego nie brałaś pod uwagę",5:"Strategia królowej",6:"Twoja plansza. Twoja gra."}
open(OUT+"/wyzwanie-0.txt","w").write(blok("mapa-wyzwanie-0.webp","Twoja mapa","Tak wygląda Twoja droga przez 5 dni","Mapa wyzwania Twój ruch: 5 dni, 5 ruchów na Twojej planszy"))
for d in W: open(OUT+f"/wyzwanie-{d}.txt","w").write(blok(f"mapa-wyzwanie-{d}.webp",f"Jesteś tutaj · Dzień {d} z 5",W[d],f"Mapa wyzwania Twój ruch. Jesteś tutaj: dzień {d}, {W[d]}"))
open(OUT+"/proces-0.txt","w").write(blok("mapa-proces-0.webp","Twoja mapa","Tak wygląda Twoja droga przez 6 tygodni","Mapa procesu Twój ruch. Twoja gra.: 6 tygodni, 4 spotkania indywidualne"))
for t in P: open(OUT+f"/proces-{t}.txt","w").write(blok(f"mapa-proces-{t}.webp",f"Jesteś tutaj · Tydzień {t} z 6",P[t],f"Mapa procesu. Jesteś tutaj: tydzień {t}, {P[t]}"))
print("ok")
