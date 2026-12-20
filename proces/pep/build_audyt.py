import json, html
d = json.load(open('pep-v1.json'))
css = open('/root/.claude/plugins/synced/b76baf50-9aa5-4873-802a-d7671a89025b_e9367371-f080-40d6-b822-a177cc2b172c/pietrowy-elevator-pitch/skills/pietrowy-elevator-pitch/SKILL.md').read().split('<style>',1)[1].split('</style>',1)[0]; css='<style>'+css+'</style>'
e = html.escape
DEMO = '<span class="mk demo">Przykład demonstracyjny — do weryfikacji</span>'
HIP = '<span class="mk hip">Hipoteza robocza — do potwierdzenia</span>'
BRAK = '<span class="mk brak">Brak danych — do uzupełnienia</span>'
ST = {'M': ('mocne', 'Mocne'), 'D': ('dop', 'Do dopracowania'), 'S': ('slabe', 'Słabe')}

def paras(txt, hook=False):
    out = []
    for blk in txt.split('\n\n'):
        lines = [e(l) for l in blk.split('\n')]
        out.append('<p>' + '<br>'.join(lines) + '</p>')
    return '<div class="txt%s">%s</div>' % (' hook' if hook else '', ''.join(out))

def vi_table(txt):
    blocks = txt.split('\n\n')
    rows, tail = [], []
    for b in blocks:
        ls = b.split('\n')
        if len(ls) == 3 and ls[1].startswith('Dlaczego:'):
            rows.append((ls[0], ls[1][9:].strip(), ls[2].split(':', 1)[1].strip()))
        else:
            tail.append(b)
    t = '<div class="tw"><table><tr><th>Krok</th><th>Opis</th><th>Rezultat cząstkowy</th></tr>'
    t += ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % tuple(map(e, r)) for r in rows) + '</table></div>'
    if tail:
        t += paras('\n\n'.join(tail))
    return t

F = [
 ('I', 'Połączenie', 'Czym się zajmujesz?', 'D', None,
  'Pierwsze zdanie jest bardzo mocne. Odbiorczyni słyszy w nim samą siebie i od razu wie, że chodzi o przejmowanie, a nie o zmęczenie. Drugie zdanie przesuwa oś. „Kiedy ostatnio zrobiłaś coś dla siebie?” to pytanie, którym otwiera się połowa komunikatów o dbaniu o siebie. Przenosi uwagę z automatu przejmowania na ogólną troskę o siebie. Przez to Połączenie traci niepodmienialność, którą dało mu pierwsze zdanie.',
  '„Dobra, zostaw, ja to zrobię.” Mówisz to innym. A swoim planom mówisz: „jeszcze nie teraz”.' + DEMO),
 ('II', 'Wyzwanie widowni', 'Okej, powiedz mi więcej.', 'M', None,
  'Widać scenę, napięcie i koszt („kolejny rok odkładasz”). Kontrast z planerem jest celny: nazywa typową błędną próbę i jej skutek („bardziej wydajna w odkładaniu siebie na później”). Dwie drobne rzeczy. Odbiorca to kobieta „w pracy i w domu”, a scena dzieje się tylko w domu, więc jedno zdanie o pracy (nadgodziny, cudze zadania) poszerzy rozpoznanie. Na końcu brakuje też sygnału przyczyny: jednego zdania, które zapowie, że to nie brak organizacji, tylko reguła. Wtedy Piętro III nie musi jej wprowadzać od zera.',
  None),
 ('III', 'Rozwiązanie', 'Jak rozwiązujesz ten problem?', 'D', None,
  'Kierunek jest dobry i stoi w kontrapunkcie do Piętra II: nie sprawniej ogarniać, tylko odzyskać wpływ na pierwszeństwo. Są jednak dwa problemy. Po pierwsze, trzy punkty (rozpoznanie, uwzględnienie, sprawdzenie) to w praktyce kroki drogi, więc Piętro III zaczyna dublować Piętro V. Punkty powinny tłumaczyć, dlaczego ten kierunek działa, a nie w jakiej kolejności się idzie. Po drugie, zdanie „Nie każda trudność wynika z dawnej reguły” jest uczciwe, ale osłabia tezę na końcu piętra. Lepiej wpisać warunek w samą tezę, niż rozmiękczać ją dopiskiem.',
  'Nie chodzi o to, żebyś robiła mniej dla innych. Chodzi o to, żeby o tym, czyja sprawa idzie pierwsza, decydował Twój wybór, a nie dawna reguła.' + DEMO),
 ('IV', 'Dowód', 'Możesz to potwierdzić?', 'D', None,
  'Historia jest prawdziwa, konkretna i dotyczy dokładnie tej osi. Jest kontrast przed i po, i jest humor („Sprawdzałam.”). Zakres dowodu jest jednak węższy niż obietnica. Piętro III obiecuje zmianę u odbiorczyni, a Piętro IV pokazuje zmianę u autorki. Zdanie „To moja osobista historia, nie wynik uczestniczki” jest uczciwe, ale w tym miejscu działa jak hamulec. Zdanie o fortepianie i garncarstwie nie jest dowodem, tylko zapowiedzią Korzyści, więc lepiej przenieść je na Piętro VII. Dowodu od klientek nie dopisuję, bo go jeszcze nie ma.',
  'Tak to zadziałało u mnie. Proces jest nowy, więc nie pokażę Ci jeszcze wyników uczestniczek. Dlatego pierwszy tydzień możesz sprawdzić, zanim zdecydujesz o reszcie.' + DEMO),
 ('V', 'Proces', 'Jak do tego dochodzisz?', 'D', None,
  'Kolejność jest logiczna i pokazuje przemianę, a nie etapy projektu. Nazwy kroków to jednak prawie dokładnie nazwy dni wyzwania: Twoja pozycja, Ukryte reguły, Nowy ruch, Twoja gra. Strony Procesu mają inne nazwy: Twoje miejsce na planszy, Za kurtyną, Pomiędzy ruchami, Ruch, którego nie brałaś pod uwagę, Strategia królowej, Twoja plansza. Twoja gra. Jeśli Start prowadzi przez wyzwanie, odbiorczyni po wyzwaniu zobaczy w Procesie te same nazwy i zapyta, za co płaci £247. To najważniejszy zgrzyt w całym PEP.',
  '1. Twoje miejsce na planszy: widzisz, gdzie dziś stoisz i w którym momencie znikają Twoje plany.<br>2. Za kurtyną: odkrywasz regułę, która decyduje za Ciebie.<br>3. Pomiędzy ruchami: przyglądasz się jej w codzienności, zanim cokolwiek zmienisz.<br>4. Ruch, którego nie brałaś pod uwagę: wybierasz i sprawdzasz inną reakcję.<br>5. Strategia królowej: układasz miejsce dla swojej sprawy obok ról, które pełnisz.' + DEMO),
 ('VI', 'Wdrożenie', 'Co konkretnie robicie?', 'D', 'VI',
  'Układ krok, opis, rezultat jest dobry, a rezultaty cząstkowe są konkretne i różne od kroków. Dwie rzeczy do poprawy. Po pierwsze, kolumna opisu opisuje czynność („Sprawdzasz…”, „Przyglądasz się…”), a powinna odpowiadać na pytanie, dlaczego ten obszar ma znaczenie. Po drugie, kroki mają te same nazwy co Piętro V, więc Wdrożenie powtarza Proces zamiast pokazać obszary pracy. Akapit o formacie (sesje, tygodnie, decyzja po tygodniu I) jest potrzebny, ale decyzja po pierwszym tygodniu to element bezpieczeństwa, który lepiej pracuje na Piętrze VIII.',
  'Opis dla pierwszego kroku: „Twoje plany nie znikają naraz. Wypadają w konkretnych momentach. Dopóki ich nie widzisz, każda zmiana jest zgadywaniem.”' + DEMO),
 ('VII', 'Korzyści', 'Co mi to da?', 'M', None,
  'Korzyść wynika z Piętra II i rozwiązuje to samo napięcie: pojawia się cudza potrzeba, a własny plan nie musi zniknąć. Jest konkret („najpierw sprawdzić, czy masz przestrzeń”) i dobra puenta w języku marki. Można ją wzmocnić jednym obrazem z życia, na przykład zapisanym kursem albo pierwszą lekcją, czyli zdaniem przeniesionym z Piętra IV (fortepian, taniec, garncarstwo).',
  None),
 ('VIII', 'Start', 'Jak zaczynamy?', 'D', 'VIII',
  'Start jest prosty, ale prowadzi do innego produktu. Odbiorczyni, która przeszła Piętra I–VII o Procesie, chce wiedzieć, jak zacząć Proces, a dostaje kolejny krok pośredni. Twój Proces ma już świetny bezpiecznik zmniejszający ryzyko: rezerwację terminów od razu, decyzję po sesji I i zwrot £172. To jest naturalny Start. Wyzwanie lepiej pasuje do Piętra IX (Doświadczenie): odbiorczyni sama sprawdza fragment rozwiązania, zanim podejmie decyzję. Tak zresztą sama to nazwałaś.',
  '1. Dołączasz do Procesu.<br>2. Od razu wybierasz terminy czterech sesji.<br>3. Po pierwszej sesji decydujesz, czy grasz dalej. Jeśli nie, zwracam £172.<br><br>Piętro IX · Doświadczenie: Nie wiesz jeszcze? Sprawdź jeden ruch w pięciodniowym wyzwaniu za £6.99.' + DEMO),
]
cnt = {'M': 0, 'D': 0, 'S': 0}
for f in F: cnt[f[3]] += 1

lift = ''
for no, name, q, s, *_ in F:
    c, l = ST[s]
    lift += '<div class="fl"><span class="no">%s</span><div>%s<span class="q">%s</span></div><span class="st %s">%s</span></div>' % (no, name, e(q), c, l)
    if no == 'III':
        lift += '<div class="gap">Tu odbiorczyni może wysiąść: obietnica dotyczy jej zmiany, a dowód pokazuje tylko zmianę autorki.</div>'
    if no == 'VII':
        lift += '<div class="gap">Tu odbiorczyni może wysiąść: zamiast startu Procesu dostaje inny produkt, a po wyzwaniu widzi w Procesie te same nazwy kroków.</div>'

cards = ''
for no, name, q, s, kind, diag, prop in F:
    c, l = ST[s]
    body = vi_table(d[no]) if kind == 'VI' else paras(d[no], hook=(no == 'I'))
    cards += '<div class="card"><div class="chead"><span class="n">Piętro %s · %s</span><span>„%s”</span><span class="st %s">%s</span></div>%s' % (no, name, e(q), c, l, body)
    cards += '<div class="row"><div>Diagnoza</div><div>%s</div></div>' % e(diag)
    if prop:
        cards += '<div class="row"><div>Propozycja</div><div>%s</div></div>' % prop
    cards += '</div>'

def li(items):
    return ''.join('<li><div><span class="t">%s</span><span class="lead">%s</span></div></li>' % (a, b) for a, b in items)

luki = li([
 ('Przepływ: Piętro III · Rozwiązanie → Piętro IV · Dowód', 'Obietnica dotyczy zmiany u odbiorczyni, a dowód pokazuje zmianę u autorki. Część odbiorczyń zatrzyma się na pytaniu: „a u innych też działa?”.'),
 ('Przepływ: Piętro VII · Korzyści → Piętro VIII · Start', 'Odbiorczyni gotowa na Proces dostaje inny produkt. Po wyzwaniu widzi w Procesie te same nazwy kroków i traci poczucie, że Proces daje coś więcej.'),
 ('Funkcje pięter: Piętro III · Rozwiązanie, Piętro V · Proces, Piętro VI · Wdrożenie', 'Wszystkie trzy opowiadają tę samą sekwencję tymi samymi słowami. Piętro III powinno mówić, dlaczego to działa, Piętro V w jakiej kolejności, a Piętro VI nad czym konkretnie pracujecie i dlaczego to ważne.'),
 ('Oś: Piętro I · Połączenie', 'Drugie zdanie przesuwa oś z automatu przejmowania na ogólne dbanie o siebie. W tej formie pasowałoby też do salonu spa albo aplikacji do medytacji.'),
 ('Spójność z ofertą: Piętro V · Proces', 'Nazwy kroków w PEP różnią się od nazw tygodni na stronach Procesu. Komunikacja i produkt mówią dwoma językami.'),
])
pri = li([
 ('Piętro V · Proces: nazwy kroków z tygodni Procesu, nie z dni wyzwania', 'Ta jedna zmiana porządkuje też Piętro VI i usuwa zgrzyt przy Starcie. Nazwy już istnieją na Twoich stronach.'),
 ('Piętro VIII · Start → Start Procesu z bezpiecznikiem po sesji I; wyzwanie jako Piętro IX · Doświadczenie', 'Odbiorczyni gotowa na Proces nie dostaje kroku pośredniego, a niezdecydowana ma swoje tańsze wejście.'),
 ('Piętro IV · Dowód: zebrać dowód od klientek i przestawić zdanie o granicy', 'Bez tego przejście do Procesu opiera się wyłącznie na zaufaniu do autorki.'),
 ('Piętro VI · Wdrożenie: kolumna opisu jako „dlaczego to ważne”', 'Wtedy Wdrożenie przestaje powtarzać Proces.'),
 ('Piętro III · Rozwiązanie: punkty jako logika, warunek w tezie', 'Rozdziela Piętro III od Piętra V i usuwa osłabiający dopisek.'),
 ('Piętro I · Połączenie: drugie zdanie na osi przejmowania', 'Drobna zmiana, ale wzmacnia niepodmienialność od pierwszego kontaktu.'),
])
dop = li([
 ('Rezultaty klientek' + BRAK, 'Czy masz już jakąkolwiek zmianę u klientki na tej samej osi, na przykład z wcześniejszych ustawień, warsztatów albo z wyzwania? Liczy się konkret przed i po, nawet jeden przypadek.'),
 ('Rola wyzwania' + HIP, 'Wyzwanie jako Piętro IX (Doświadczenie), a nie Piętro VIII (Start). Do Twojej decyzji.'),
 ('Stawka: upływające lata i odkładane plany' + HIP, 'Czy to stawka, która skłania do zakupu? Do sprawdzenia w rozmowach.'),
 ('Oś komunikacji' + HIP, 'Potwierdź, że odczytuję ją tak samo jak Ty (sekcja Oś komunikacji).'),
])

out = '''<!doctype html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Piętrowy Elevator Pitch · Twój ruch. Twoja gra. · Audyt</title>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,wght@0,400;0,700;1,700&display=swap" rel="stylesheet">
''' + css + '''
</head>
<body><div class="wrap">
<div class="eb">Piętrowy Elevator Pitch · Audyt</div>
<h1>Odbiorczyni wsiada pewnie, ale może wysiąść przy Dowodzie i przy Starcie, który prowadzi do innego produktu.</h1>
<div class="meta">
<div>Marka <b>Let Your Soul Glow · Twój ruch. Twoja gra.</b></div><div>Etap <b>Audyt szkicu v1</b></div><div>Data <b>20.12.2026</b></div>
<div>Piętra <b>8/8</b></div><div>Do potwierdzenia <b>4</b></div>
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
<p class="lead">PEP nie jest jeszcze gotowy. Wszystkie piętra istnieją i trzymają jedną oś, ale Dowód jest węższy niż obietnica, a Proces i Start mieszają się z wyzwaniem.</p>
</section>
<section>
<div class="eb">Oś komunikacji</div>
<div class="row"><div>Oś</div><div>Sprawna kobieta automatycznie przejmuje cudze sprawy, więc jej własne plany przegrywają z każdym nowym obowiązkiem.</div></div>
<div class="row"><div>Problem</div><div>Własny plan wypada z kalendarza za każdym razem, gdy pojawia się cudza potrzeba. Przyczyną jest dawna reguła („pułapka dawnego bezpieczeństwa”), a nie brak organizacji.</div></div>
<div class="row"><div>Kierunek</div><div>Odzyskać wpływ na to, czemu daje się pierwszeństwo, i zacząć realizować jedną własną sprawę obok obowiązków.</div></div>
</section>
<section>
<div class="eb">Winda</div>
<div class="lift">''' % (cnt['M'], cnt['M'], cnt['D'], cnt['S']) + lift + '''</div>
<p class="lead" style="font-size:13px">Czytaj od dołu: odbiorca wsiada na Piętrze I i jedzie do Startu.</p>
</section>
<section>
<h2>Piętra</h2>
''' + cards + '''
</section>
<section>
<div class="eb">Luki i elementy do dopracowania</div>
<ol class="pri">''' + luki + '''</ol>
</section>
<section>
<div class="eb">Co poprawić najpierw</div>
<ol class="pri">''' + pri + '''</ol>
</section>
<section>
<div class="eb">Do potwierdzenia</div>
<ol class="pri">''' + dop + '''</ol>
</section>
<section>
<div class="eb">Następny krok</div>
<p class="call">Zaczynamy od Piętra V · Proces: czy kroki mają nosić nazwy tygodni z Twoich stron Procesu (Twoje miejsce na planszy, Za kurtyną…), żeby wyraźnie odróżnić je od dni wyzwania?</p>
</section>
<footer>Piętrowy Elevator Pitch · Twój ruch. Twoja gra. · Audyt szkicu v1 · 20.12.2026</footer>
</div></body></html>'''
open('pep-twoj-ruch.html', 'w').write(out)
print(cnt)
