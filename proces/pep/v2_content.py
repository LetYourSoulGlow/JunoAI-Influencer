F = [
 ('I','Połączenie','Czym się zajmujesz?','M',None,
  'Oba zdania stoją teraz na jednej osi: przejmowanie cudzych spraw i odkładanie własnych planów. Pierwsze zdanie odbiorczyni zna z własnych ust, drugie pokazuje koszt tego samego nawyku. Tego Połączenia nie da się przenieść do salonu spa ani aplikacji do medytacji.'),
 ('II','Wyzwanie widowni','Okej, powiedz mi więcej.','M',None,
  'Scena obejmuje teraz dom i pracę („cudze zadanie w pracy”). Ostatnie zdanie zapowiada przyczynę: to nie organizacja, tylko reguła. Dzięki temu Piętro III odpowiada na pytanie, które Piętro II już postawiło.'),
 ('III','Rozwiązanie','Jak rozwiązujesz ten problem?','M',None,
  'Teza ma wpisany warunek („nie chodzi o to, żebyś robiła mniej dla innych”), więc nie potrzebuje osłabiającego dopisku. Trzy punkty tłumaczą, dlaczego ten kierunek działa, a nie w jakiej kolejności się idzie. Piętro III nie dubluje już Piętra V.'),
 ('IV','Dowód','Możesz to potwierdzić?','D',None,
  'Dowód jest uczciwy i mocniejszy niż w szkicu: historia przed i po, humor, jasne zdanie o pilotażu i krótki test, który odbiorczyni może zrobić sama jutro. Test nie dowodzi, że Proces działa. Dowodzi, że reguła, o której mówisz, działa także u niej, a to podtrzymuje Piętra II i III. Piętro zostaje „do dopracowania” tylko z jednego powodu: nie ma jeszcze zmiany u uczestniczki. Tego nie da się dopisać. Trzeba to zebrać w pilotażu (plan niżej).'),
 ('V','Proces','Jak do tego dochodzisz?','M',None,
  'Kroki noszą nazwy tygodni z Twoich stron Procesu, więc PEP i produkt mówią jednym językiem. Nazwy nie powtarzają dni wyzwania, więc po wyzwaniu odbiorczyni widzi, że Proces prowadzi dalej. Każdy krok kończy się zmianą u niej, a nie czynnością.'),
 ('VI','Wdrożenie','Co konkretnie robicie?','M','VI',
  'Wdrożenie pokazuje teraz obszary pracy, a nie kroki Procesu. Kolumna opisu odpowiada na pytanie, dlaczego dany obszar ma znaczenie. Rezultaty cząstkowe są konkretne i różne od nazw. Akapit o formacie mówi, jak pracujecie, bez obietnic ponad to, co dowozisz.'),
 ('VII','Korzyści','Co mi to da?','M',None,
  'Korzyść rozwiązuje napięcie z Piętra II: cudza potrzeba się pojawia, a własny plan nie musi znikać. Obraz z fortepianem i garncarstwem przeniesiony z Dowodu daje odbiorczyni konkret, w którym może się zobaczyć.'),
 ('VIII','Start','Jak zaczynamy?','M',None,
  'Start prowadzi do tego samego produktu, o którym mówią Piętra I–VII. Trzy kroki są proste, a bezpiecznik po sesji I (£75 / £172) zmniejsza ryzyko pierwszej decyzji. Kwoty zgadzają się z regulaminem Procesu.'),
]
IX = ('IX','Doświadczenie','Mogę najpierw spróbować?',
  'Wyzwanie stoi tam, gdzie powinno: jako tańsze wejście dla niezdecydowanej, a nie jako zastępstwo Startu. Odbiorczyni sprawdza fragment rozwiązania na własnej planszy, zanim zdecyduje o Procesie.')
cnt = {'M':0,'D':0,'S':0}
for f in F: cnt[f[3]] += 1
lift = ''
for no,name,q,s,*_ in F:
    c,l = ST[s]
    lift += '<div class="fl"><span class="no">%s</span><div>%s<span class="q">%s</span></div><span class="st %s">%s</span></div>' % (no,name,e(q),c,l)
    if no == 'III':
        lift += '<div class="gap">Tu część odbiorczyń zapyta: „a u innych też działa?”. Odpowiedź przyjdzie z pilotażu.</div>'
cards = ''
for no,name,q,s,kind,diag in F:
    c,l = ST[s]
    body = vi_table(d[no]) if kind=='VI' else paras(d[no], hook=(no=='I'))
    cards += '<div class="card"><div class="chead"><span class="n">Piętro %s · %s</span><span>„%s”</span><span class="st %s">%s</span></div>%s' % (no,name,e(q),c,l,body)
    cards += '<div class="row"><div>Diagnoza</div><div>%s</div></div>' % e(diag)
    if no == 'IV':
        cards += '<div class="row"><div>Brakuje</div><div>Zmiana u co najmniej jednej uczestniczki na tej samej osi.%s</div></div>' % BRAK
    cards += '</div>'
no,name,q,diag = IX
cards += '<div class="card"><div class="chead"><span class="n">Piętro %s · %s (opcjonalne)</span><span>„%s”</span><span class="st mocne">Mocne</span></div>%s<div class="row"><div>Diagnoza</div><div>%s</div></div></div>' % (no,name,e(q),paras(d['IX']),e(diag))
def li(items):
    return ''.join('<li><div><span class="t">%s</span><span class="lead">%s</span></div></li>' % (a,b) for a,b in items)
zmiany = li([
 ('Piętro I · Połączenie','Drugie zdanie wróciło na oś przejmowania.'),
 ('Piętro II · Wyzwanie widowni','Dopisana praca i zdanie zapowiadające regułę.'),
 ('Piętro III · Rozwiązanie','Warunek w tezie, punkty jako „dlaczego to działa”, bez osłabiającego dopisku.'),
 ('Piętro IV · Dowód','Bez hamulca „to nie wynik uczestniczki”, za to z uczciwym zdaniem o pilotażu i testem do zrobienia samej. Fortepian przeniesiony na Piętro VII.'),
 ('Piętro V · Proces','Nazwy tygodni z Twoich stron Procesu, sześć kroków.'),
 ('Piętro VI · Wdrożenie','Nowe nazwy obszarów pracy i opisy „dlaczego to ważne”.'),
 ('Piętro VIII · Start','Start Procesu z bezpiecznikiem po sesji I.'),
 ('Piętro IX · Doświadczenie','Nowe piętro: wyzwanie jako tańsze wejście.'),
])
dowod = li([
 ('Na start każdej uczestniczki: jedno pytanie','„Jaki jeden plan odkładasz najdłużej i od kiedy?” Zapisujesz odpowiedź jej słowami. To jest Twoje „przed”.'),
 ('Po tygodniu VI: to samo pytanie z drugiej strony','„Co się stało z tym planem? Co robisz inaczej, kiedy ktoś prosi o pomoc?” To jest Twoje „po”.'),
 ('Zgoda na cytat','Pytasz, czy możesz użyć jej słów, z imieniem albo anonimowo. Bez zgody nic nie publikujesz.'),
 ('Wyzwanie jako pierwsze sygnały','Odpowiedzi z dnia 5 wyzwania (jeśli uczestniczka się zgodzi) mogą dać krótkie cytaty o rozpoznaniu reguły. To nie dowód zmiany, ale dowód rozpoznania.'),
])
dop = li([
 ('Nowe brzmienia pięter I, II, III, VI, VIII i IX'+HIP,'Są napisane Twoim językiem na podstawie szkicu. Sprawdź, czy brzmią jak Ty, i popraw, co trzeba.'),
 ('Rezultaty klientek'+BRAK,'Czy masz jakąkolwiek zmianę u klientki na tej samej osi, na przykład z wcześniejszych ustawień albo warsztatów? Nawet jeden przypadek przed i po.'),
 ('Opis formatu na Piętrze VI'+HIP,'Czy „interaktywne materiały i karty” oraz ustawienia systemowe na sesjach dokładnie opisują to, co dajesz w Procesie?'),
 ('Stawka: upływające lata i odkładane plany'+HIP,'Czy to stawka, która skłania do zakupu? Do sprawdzenia w rozmowach z pierwszymi uczestniczkami.'),
])
out = '''<!doctype html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Piętrowy Elevator Pitch · Twój ruch. Twoja gra. · Po poprawkach</title>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,wght@0,400;0,700;1,700&display=swap" rel="stylesheet">
''' + css + '''
</head>
<body><div class="wrap">
<div class="eb">Piętrowy Elevator Pitch · Po poprawkach</div>
<h1>Odbiorczyni jedzie teraz jedną osią od „ja to zrobię” do Startu Procesu. Brakuje tylko dowodu od uczestniczek, który zbierzesz w pilotażu.</h1>
<div class="meta">
<div>Marka <b>Let Your Soul Glow · Twój ruch. Twoja gra.</b></div><div>Etap <b>Wersja 2 po poprawkach</b></div><div>Data <b>20.12.2026</b></div>
<div>Piętra <b>8/8 + IX</b></div><div>Do potwierdzenia <b>4</b></div>
<div class="full">Odbiorca <b>Kobieta sprawnie funkcjonująca w pracy i domu, która odkłada własne zamierzenia na rzecz spraw innych, dostrzega koszt i chce zmiany.</b></div>
</div>
<section>
<div class="eb">Wynik</div>
<div class="score">
<div class="big">%d<small>/8</small></div>
<div class="bands">
<div><span>Mocne</span><b>%d</b></div><div><span>Do dopracowania</span><b>%d</b></div>
<div><span>Słabe</span><b>%d</b></div><div><span>Brak danych</span><b>0</b></div>
<div><span>Brak piętra</span><b>0</b></div>
</div>
</div>
<p class="lead">PEP jest gotowy do użycia na stronie i w rozmowach. Jedyny otwarty punkt to Dowód od uczestniczek. Tego nie da się napisać, trzeba go zebrać, a pilotaż jest do tego idealnym momentem.</p>
</section>
<section>
<div class="eb">Oś komunikacji</div>
<div class="row"><div>Oś</div><div>Sprawna kobieta automatycznie przejmuje cudze sprawy, więc jej własne plany przegrywają z każdym nowym obowiązkiem.</div></div>
<div class="row"><div>Problem</div><div>Własny plan wypada z kalendarza za każdym razem, gdy pojawia się cudza potrzeba. Przyczyną jest dawna reguła („pułapka dawnego bezpieczeństwa”), a nie brak organizacji.</div></div>
<div class="row"><div>Kierunek</div><div>Odzyskać wpływ na to, czemu daje się pierwszeństwo, i zacząć realizować jedną własną sprawę obok obowiązków.</div></div>
</section>
<section>
<div class="eb">Winda</div>
<div class="lift">''' % (cnt['M'],cnt['M'],cnt['D'],cnt['S']) + lift + '''</div>
<p class="lead" style="font-size:13px">Czytaj od dołu: odbiorca wsiada na Piętrze I i jedzie do Startu.</p>
</section>
<section>
<h2>Piętra</h2>
''' + cards + '''
</section>
<section>
<div class="eb">Co zmieniło się od audytu</div>
<ol class="pri">''' + zmiany + '''</ol>
</section>
<section>
<div class="eb">Dowód w pilotażu: jak go zebrać</div>
<ol class="pri">''' + dowod + '''</ol>
</section>
<section>
<div class="eb">Do potwierdzenia</div>
<ol class="pri">''' + dop + '''</ol>
</section>
<section>
<div class="eb">Następny krok</div>
<p class="call">Czy dopisać dwa pytania o „przed” i „po” do maili Procesu (powitanie i tydzień VI), żeby dowód zbierał się sam od pierwszej uczestniczki?</p>
</section>
<footer>Piętrowy Elevator Pitch · Twój ruch. Twoja gra. · Wersja 2 po poprawkach · 20.12.2026</footer>
</div></body></html>'''
open('pep-twoj-ruch.html','w').write(out)
print(cnt)
