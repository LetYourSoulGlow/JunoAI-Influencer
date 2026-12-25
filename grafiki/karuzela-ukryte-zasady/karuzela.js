// Karuzela „Ukryte zasady” – 8 slajdów 1080x1350, styl jak slajdy Joanny.
// Uruchom: node karuzela.js  → PNG w ./gotowe/
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const D = __dirname;
const OV = process.env.OVERLAY === '1'; // nakładki do rolki: przezroczysta góra na wideo
const VID = { '02': 1, '04': 1, '05': 1, '07': 1 };
const img = n => 'file://' + path.join(D, 'src', `foto-${n}.jpg`);

const H = { '01': 700, '02': 620, '04': 620, '05': 560, '07': 560, '08': 500 };
const S = [
  { foto: '01', eb: 'Joanna Dorobisz', h: 'Całe życie uczę się zasad,', em: 'których nikt nie zapisał.',
    p: ['Skąd w moich materiałach szachownica i niebieski motyl? Opowiem Ci w kilku slajdach.'] },
  { foto: '02', eb: 'Przy stole', h: '„Tak nie możesz!”', em: 'A skąd oni to wiedzą?',
    p: ['Raz w tygodniu tata grał z kolegą w szachy. Przekrzykiwali się: „zły ruch!”, „szach-mat!”, „przegrywasz!”.',
        'Znałam warcaby: proste zasady, wszystko jasne. A szachy miały reguły, których nikt nigdzie nie zapisał. Oni po prostu je znali.'] },
  { jasny: true, eb: 'Za zamkniętymi drzwiami', h: 'W domu też obowiązywały', em: 'niepisane zasady.',
    p: ['Z zewnątrz byliśmy wzorową rodziną: dobre stopnie, niedzielny kościół, rosół na obiad.',
        'W środku zasady zmieniały się z dnia na dzień. Raz mogłam się bawić, a raz było to surowo zabronione. Były krzyki i ciche dni.',
        'Wracając ze szkoły, zgadywałam, w jakim nastroju będzie tata.'] },
  { jasny: true, ikona: true, eb: 'Praca magisterska', h: 'Nawet na studiach wybrałam', em: 'świat ukrytych reguł.',
    p: ['Napisałam pracę magisterską o masonerii. To świat, w którym zasady znają tylko wtajemniczeni, a z zewnątrz widać niewiele.',
        'Wtedy myślałam, że to po prostu ciekawy temat. Dziś widzę, że to nie był przypadek.'] },
  { foto: '04', eb: 'Londyn', h: 'Nowy kraj,', em: 'nowe niepisane zasady.',
    p: ['Przyjechałam do Anglii z jedną walizką i kilkoma zdaniami po angielsku. Znowu uczyłam się gry, w której inni znali reguły od dziecka.'] },
  { foto: '05', eb: 'Efekt motyla', h: 'Mały trzepot skrzydeł', em: 'może wywołać tsunami.',
    p: ['Drobna zmiana w jednym miejscu może zmienić bardzo wiele gdzie indziej. Tak było w moim życiu: jedna mała decyzja prowadziła do kolejnej.',
        'Dlatego w moich materiałach jest niebieski motyl.'] },
  { foto: '07', eb: 'Dziś', h: 'Ukryte zasady długo', em: 'decydowały za mnie.',
    p: ['Dziś pomagam kobietom je zobaczyć. W ustawieniach systemowych patrzymy na Twoje życie jak na planszę: kto gdzie stoi, jakie reguły obowiązują i który ruch jest naprawdę Twój.'] },
  { foto: '08', eb: 'Twój ruch', h: 'Królową poznajemy po ruchach,', em: 'a nie po koronie. ♛',
    p: ['Czujesz czasem, że grasz w grę bez instrukcji? Zacznij od 5-dniowego wyzwania „Twój ruch”.',
        'Link znajdziesz w opisie.'] },
];

const css = `
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:transparent}
body{width:1080px;height:1350px;font-family:Lato,Arial,sans-serif;-webkit-font-smoothing:antialiased}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;background:#170f0d;color:#f2e8dc}
.s.j{background:#f6ead8;color:#3a2a22}
.f{position:absolute;left:0;top:0;width:1080px;background-size:1080px auto;background-position:center top;background-repeat:no-repeat}
.f:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 55%,#170f0d 98%)}
.t{position:absolute;left:72px;right:72px;bottom:150px}
.s.j .t{top:120px;bottom:auto}
.eb{font-size:25px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:#d6b26e;margin-bottom:26px}
.s.j .eb{color:#8e2b2b}
h1{font-family:"Playfair Display",Georgia,serif;font-weight:400;font-size:74px;line-height:1.14;color:#f6ede2;font-variant-numeric:lining-nums}
.s.j h1{color:#2c1f19}
h1 em{display:block;font-style:italic;color:#d6b26e}
.s.j h1 em{color:#8e2b2b}
.p{margin-top:40px;font-size:37px;line-height:1.5;color:#e8ddd0}
.s.j .p{color:#3a2a22;margin-top:64px;font-size:40px}
.s.j h1{font-size:82px}
.p p+p{margin-top:28px}
.ft{position:absolute;left:72px;right:72px;bottom:64px;display:flex;justify-content:space-between;font-size:21px;letter-spacing:.22em;text-transform:uppercase;color:#a89482}
.s.j .ft{color:#9b7b5e}
.ft b{font-weight:400;letter-spacing:.08em}
.ik{position:absolute;right:72px;bottom:150px;width:150px;opacity:.9}
`;
const key = `<svg class="ik" viewBox="0 0 100 100" fill="none" stroke="#b08a4e" stroke-width="2.2"><circle cx="50" cy="50" r="46"/><circle cx="50" cy="40" r="11"/><path d="M44 49 L40 74 H60 L56 49"/></svg>`;

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  fs.mkdirSync(path.join(D, 'gotowe'), { recursive: true });
  fs.mkdirSync(path.join(D, 'rolka/nakladki'), { recursive: true });
  for (let i = 0; i < S.length; i++) {
    const s = S[i], nr = String(i + 1).padStart(2, '0');
    const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital@0;1&family=Lato:wght@400;700&display=block" rel="stylesheet">
<style>${css}</style></head><body><div class="s ${s.jasny ? 'j' : ''}" style="${OV && VID[s.foto] ? 'background:transparent' : ''}">
${s.foto && OV && VID[s.foto] ? `<div class="f" style="height:608px"></div><div style="position:absolute;left:0;right:0;top:607px;bottom:0;background:#170f0d"></div>` : s.foto ? `<div class="f" style="height:${H[s.foto]}px;background-image:url('${img(s.foto)}')"></div>` : ''}
${s.ikona ? key : ''}
<div class="t"><div class="eb">${s.eb}</div><h1>${s.h}<em>${s.em}</em></h1><div class="p">${s.p.map(x => `<p>${x}</p>`).join('')}</div></div>
<div class="ft"><span>Let Your Soul Glow</span><b>${nr} / ${String(S.length).padStart(2, '0')}</b></div>
</div></body></html>`;
    const f = path.join(D, 'gotowe', `_tmp.html`);
    fs.writeFileSync(f, html);
    await pg.goto('file://' + f, { waitUntil: 'load' });
    await pg.evaluate(() => document.fonts.ready);
    await pg.screenshot({ path: path.join(D, OV ? 'rolka/nakladki' : 'gotowe', `${nr}.png`), omitBackground: OV });
  }
  fs.unlinkSync(path.join(D, 'gotowe', '_tmp.html'));
  await b.close();
})();
