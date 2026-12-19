# Ramka „Gotowe, jesteś zapisana” pokazywana tylko po przejściu z formularza Systeme (?zapis=1).
import sys
CSS = ('<style>#tr .zapis-ok{background:#1b1516;color:#f3eae0;border-top:2px solid #ddc28b;border-bottom:2px solid #ddc28b}'
       '#tr .zapis-ok[hidden]{display:none}#tr .zapis-ok .zi{max-width:860px;margin:auto;padding:22px 56px 22px 24px;position:relative}'
       '#tr .zapis-ok .zt{font:italic 30px/1.15 "Cormorant Garamond",Georgia,serif;color:#ddc28b;margin:0 0 6px}'
       '#tr .zapis-ok p{margin:0;font-size:14px;line-height:1.65;color:#eee2d5}'
       '#tr .zapis-ok button{position:absolute;top:14px;right:16px;background:none;border:0;color:#ddc28b;font-size:26px;line-height:1;cursor:pointer;padding:4px 8px}</style>')
JS = ("<script>(function(){if(location.search.indexOf('zapis=1')<0)return;var z=document.getElementById('zapis-ok');"
      "if(!z)return;z.hidden=false;z.querySelector('button').onclick=function(){z.hidden=true};})()</script>")
def banner(text):
    return (CSS + '<div class="zapis-ok" id="zapis-ok" hidden role="status"><div class="zi">'
            '<p class="zt">Gotowe, jesteś zapisana. <span aria-hidden="true">♛&#xFE0E;</span></p><p>' + text +
            '</p><button type="button" aria-label="Zamknij">×</button></div></div>' + JS)
def inject(html, text):
    if 'id="zapis-ok"' in html:
        return html
    i = html.index('</header>') + len('</header>')
    return html[:i] + banner(text) + html[i:]
WYZWANIE = 'Za chwilę dostaniesz maila powitalnego, a potem codziennie link do kolejnego dnia wyzwania. Jeśli maila nie widać, zajrzyj do folderu Oferty lub Spam.'
PROCES = 'Za chwilę dostaniesz maila powitalnego z materiałami pierwszego tygodnia. Teraz wybierz poniżej terminy swoich czterech sesji. Jeśli maila nie widać, zajrzyj do folderu Oferty lub Spam.'
if __name__ == '__main__':
    for path, text in (('wyzwanie/wp/twoj-ruch.txt', WYZWANIE), ('proces/wp/proces-powitanie.txt', PROCES)):
        t = open(path).read(); open(path, 'w').write(inject(t, text))
