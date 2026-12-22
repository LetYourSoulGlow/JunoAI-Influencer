# Dopasowanie landingu Procesu (1972) i strony zapisów wyzwania (1853) do PEP v2.1.
import sys
def rep(s,a,b):
    assert s.count(a)==1,(a[:60],s.count(a)); return s.replace(a,b)

# ---------- Landing Procesu ----------
f='proces/wp/proces-landing.txt'; s=open(f,encoding='utf-8').read()
s=rep(s,'<div class="hero-name">A kiedy przychodzi kolej na Ciebie?</div>',
 '<div class="hero-name">A kiedy ostatnio zrobiłaś coś, co od dawna planowałaś dla siebie?</div>')
# Piętro II
a=s.index('<section class="section narrow"><div class="kicker">Znasz tę sytuację?</div>'); b=s.index('</section>',a)+len('</section>')
s=s[:a]+('<section class="section narrow"><div class="kicker">Znasz tę sytuację?</div><h2>Inni wiedzą, że mogą <em>na Ciebie liczyć.</em></h2>'
 '<p>Od miesięcy chcesz zapisać się na kurs, wrócić do swojej pasji albo regularnie robić coś dla siebie. Ale gdy tylko pojawia się kolejna sprawa w domu, Twój plan znów wypada z kalendarza.</p>'
 '<p>Łatwiej zrobić samej, niż prosić, czekać i przypominać. Inni wiedzą, że mogą na Ciebie liczyć. A Ty kolejny rok odkładasz to, co naprawdę chcesz zrobić.</p>'
 '<p class="bigline">Możesz kupić jeszcze jeden planer i sprawniej organizować wszystkie obowiązki. Ale jeśli Twoje plany nadal ustępują miejsca potrzebom innych, będziesz po prostu bardziej wydajna w odkładaniu siebie na później.</p></section>')+s[b:]
# Piętro III
a=s.index('<div><div class="kicker">To nie jest kolejna lista obowiązków</div>'); b=s.index('</div></div></section>',a)
s=s[:a]+('<div><div class="kicker">To nie jest kwestia organizacji</div><h2>Odzyskaj wpływ na to, <em>czemu dajesz pierwszeństwo.</em></h2>'
 '<p>Zamiast sprawniej ogarniać wszystko, przyjrzyj się temu, co decyduje za Ciebie.</p>'
 '<p>Nazywam to <strong>pułapką dawnego bezpieczeństwa</strong>: sposób działania, który kiedyś mógł pomagać utrzymać spokój albo akceptację, może dziś ograniczać Twoje wybory.</p>'
 '<ul class="feature-list"><li>Rozpoznanie ukrytej reguły pozwala oddzielić to, co rzeczywiście trzeba zrobić, od tego, co bierzesz na siebie z przyzwyczajenia.</li>'
 '<li>Uwzględnienie własnych planów w decyzjach daje Ci inne możliwości niż automatyczne „ja to zrobię”.</li>'
 '<li>Sprawdzenie nowych reakcji w życiu pokazuje, co jest wykonalne w Twojej sytuacji.</li></ul>'
 '<p class="quip">Nie chodzi o to, żebyś robiła mniej dla innych. Chodzi o to, żeby o kolejności decydował Twój wybór, a nie dawna reguła.</p>'
 '<p style="margin-top:16px;font-size:13px;color:#d6c8bc">Nie każda trudność wynika z dawnej reguły. Uwzględniamy również rzeczywisty brak czasu i wsparcia.</p>')+s[b:]
# Piętro IV (nowa sekcja przed procesem)
iv=('<div class="page"><section class="section narrow"><div class="kicker">Moja historia</div><h2>Doba nadal ma 24 godziny. <em>Sprawdzałam.</em></h2>'
 '<p>Kiedyś regularnie brałam nadgodziny. Kiedy inni nie zdążyli wykonać swoich obowiązków, zostawałam dłużej, żeby im pomóc. Wydawało mi się to naturalne. Przecież byłam zaradna, pomocna i można było na mnie liczyć. Tylko że kiedy wracałam do domu, na moje własne plany zostawało coraz mniej czasu i energii.</p>'
 '<p>Podczas pracy nad sobą zaczęłam dostrzegać, które sprawy rzeczywiście należały do moich obowiązków. Przyjrzałam się też temu, dlaczego tak trudno było mi pozostawić niektóre sprawy innym.</p>'
 '<p>Dzisiaj nadal pracuję i pomagam ludziom, a jednocześnie mam przestrzeń na własne życie. Zaczęłam malować, nauczyłam się pływać, ukończyłam triatlon, organizuję spotkania dla kobiet i rozwijam własny biznes.</p>'
 '<p class="bigline">Zmieniło się to, czemu daję w dniu pierwszeństwo. Ty możesz wybrać zupełnie inne zajęcia i plany.</p>'
 '<p class="muted" style="margin-top:18px">To moja osobista historia. Sześciotygodniowy proces jest obecnie w wersji pilotażowej.</p></section></div>\n')
s=rep(s,'<div class="page"><section class="section" id="proces">',iv+'<div class="page"><section class="section" id="proces">')
# Piętra V + VI
a=s.index('<div class="kicker">Jak wygląda proces</div>'); b=s.index('<div class="roadmap">',a)
s=s[:a]+('<div class="kicker">Jak wygląda proces</div><h2>Trzy kroki. <em>Jedna Twoja droga.</em></h2></div>'
 '<p>Wyobraź sobie, że zaplanowałaś dla siebie wolne popołudnie. Nagle ktoś potrzebuje Twojej pomocy i zanim zdążysz się zastanowić, całe popołudnie wypełniają cudze sprawy. Właśnie od takich sytuacji zaczniemy.</p></div>'
 '<div class="next-steps" style="margin-bottom:46px">'
 '<article><div class="chess">1</div><h3>Zobaczyć, co decyduje za Ciebie</h3><p>Kiedy koleżanka prosi Cię o pomoc tuż przed końcem pracy, Twój plan może wypaść z kalendarza, zanim zdążysz się zastanowić. Przyglądamy się takim sytuacjom z Twojego życia i sprawdzamy, za co naprawdę odpowiadasz.</p><p class="muted" style="margin-top:10px"><strong>Rezultat:</strong> rozpoznajesz moment, w którym automatycznie przejmujesz cudzą sprawę.</p></article>'
 '<article><div class="chess">2</div><h3>Osłabić wpływ dawnej reguły</h3><p>Czasem wystarczy pomyśleć, że ktoś będzie rozczarowany, aby od razu powiedzieć „dobra, ja to zrobię”. Sprawdzamy, czego kiedyś nauczyłaś się o byciu potrzebną i pomocną i czy te zasady nadal Ci służą.</p><p class="muted" style="margin-top:10px"><strong>Rezultat:</strong> rozumiesz, co utrudnia Ci inny wybór, i widzisz możliwe odpowiedzi.</p></article>'
 '<article><div class="chess">3</div><h3>Odzyskać wpływ na to, czemu dajesz pierwszeństwo</h3><p>Na przykładach z Twojego życia przygotowujemy możliwe reakcje. Sprawdzasz je między sesjami, a potem wspólnie omawiamy, co się wydarzyło.</p><p class="muted" style="margin-top:10px"><strong>Rezultat:</strong> masz za sobą konkretną próbę świadomego wyboru i wiesz, co działa w Twojej sytuacji.</p></article></div>'
 '<div class="section-head"><div><div class="kicker">Jak to wygląda w czasie</div><h2>Sześć tygodni. <em>Cztery sesje.</em></h2></div><p>Pracujemy podczas czterech indywidualnych spotkań online w ciągu sześciu tygodni. Tygodnie trzeci i szósty dają przestrzeń na refleksję i pracę własną. Po pierwszej sesji decydujesz, czy grasz dalej.</p></div>')+s[b:]
# Piętro VII (przed „Czy to jest dla mnie?”)
vii=('<section class="section divider narrow"><div class="kicker">Wyobraź sobie</div><h2>Piątek. <em>Część weekendu jest Twoja.</em></h2>'
 '<p>Kończysz pracę i wracasz do domu z poczuciem, że część weekendu należy również do Ciebie. Twój plan stoi w kalendarzu i nie wypada z niego, kiedy w domu pojawia się kolejna sprawa.</p>'
 '<p>Nie musisz robić wszystkiego sama. Możesz poprosić o pomoc i poczekać, aż ktoś zrobi to po swojemu. Inni nadal mogą na Ciebie liczyć. A Ty możesz liczyć również na siebie.</p>'
 '<p>Kiedy pojawia się kolejna prośba, masz przestrzeń na zastanowienie się, na co rzeczywiście chcesz i możesz się zgodzić. Możesz zapisać się na kurs, na który czekasz od miesięcy, wrócić do dawnej pasji albo po prostu odpocząć.</p>'
 '<p class="bigline">W tym roku Twój plan nie czeka na końcu kolejki.</p></section>\n')
s=rep(s,'<section class="section divider" id="dla-kogo">',vii+'<section class="section divider" id="dla-kogo">')
# Start: blok „Bez gwarancji. Z zasadami.” + wejście przez wyzwanie
bg=('<div class="rules-box" style="border-left:3px solid var(--gold);padding:4px 0 4px 16px"><p style="font:28px/1.1 var(--serif);color:var(--wine);margin-bottom:8px">Bez gwarancji. Z zasadami.</p>'
 '<p style="font-size:14px">Ten proces nie ma gwarancji, że w cztery sesje zmienisz całe życie. Nikt uczciwy Ci tego nie obieca.</p>'
 '<p style="font-size:14px;margin-top:8px">Ma za to jasne zasady. Jeśli zrezygnujesz przed pierwszą sesją, oddaję całość. Jeśli po pierwszej sesji poczujesz, że to nie Twoja gra, zatrzymuję £75 i oddaję resztę. Bez tłumaczenia się.</p>'
 '<p style="font-size:14px;margin-top:8px">Jedno powiem szczerze: to nie jest kurs do obejrzenia w wolnej chwili. Tutaj ruszamy figurami, Twoimi, w Twoim życiu.</p>'
 '<p style="font:italic 19px/1.3 var(--serif);color:var(--gold);margin-top:10px">Uwaga: ruchy na planszy mogą wywołać lekkie wstrząsy w dotychczasowym układzie. Nie odpowiadam za zdziwienie domowników, którzy nagle sami znajdą swoje skarpetki.</p>'
 '<p style="font:italic 17px/1.3 var(--serif);color:var(--gold);margin-top:6px">Skutki uboczne mogą obejmować: więcej czasu dla siebie, mniej „Dobra, zostaw, ja to zrobię” i lekkie zdziwienie rodziny.</p>'
 '<p style="font:italic 17px/1.3 var(--serif);color:var(--gold);margin-top:6px">Ostrzeżenie: przesunięcie jednej figury bywa zaraźliwe. Reszta planszy też może zechcieć się ruszyć.</p></div>')
s=rep(s,'<a class="button" id="checkout"',bg+'<a class="button" id="checkout"')
s=rep(s,'<p class="small">Przed zakupem zapoznaj się',
 '<p class="small">Wolisz najpierw spróbować? Zacznij od pięciodniowego wyzwania <a href="https://letyoursoulglow.net/twoj-ruch-zapisy/?src=proces-landing">„Twój ruch” za £6.99</a>.</p><p class="small">Przed zakupem zapoznaj się')
assert '&' not in s[s.index('<script>'):]
open(f,'w',encoding='utf-8').write(s)

# ---------- Strona zapisów wyzwania ----------
f='wyzwanie/wp/twoj-ruch-zapisy.txt'; z=open(f,encoding='utf-8').read()
z=rep(z,'<p class="pull">Tylko jakim cudem, oszczędzając tyle czasu, ciągle go dla siebie nie masz?</p>',
 '<p class="pull">Tylko jakim cudem, oszczędzając tyle czasu, ciągle go dla siebie nie masz?</p><p>Możesz kupić jeszcze jeden planer. Ale jeśli Twoje plany nadal ustępują miejsca potrzebom innych, będziesz po prostu bardziej wydajna w odkładaniu siebie na później.</p>')
z=rep(z,'<p>Nadal robię pranie,','<p>Doba nadal ma 24 godziny. Sprawdzałam. Zmieniło się to, czemu daję w dniu pierwszeństwo.</p><p>Nadal robię pranie,')
open(f,'w',encoding='utf-8').write(z)
print('ok')
