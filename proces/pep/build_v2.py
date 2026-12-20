import json, html
d = json.load(open('pep-v2.json'))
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

exec(open('v2_content.py').read())
