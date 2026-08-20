const { chromium } = require('playwright');
const path = require('path');
const dir = path.resolve(__dirname, '..', 'src').split('\\').join('/');
const url = 'file:///' + encodeURI(dir + '/index.html');

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 1000 } });
  await p.goto(url, { waitUntil: 'networkidle' });
  await p.evaluate(async () => {
    for (let y = 0; y < document.body.scrollHeight; y += 500) {
      window.scrollTo(0, y); await new Promise(r => setTimeout(r, 60));
    }
  });
  await p.waitForTimeout(700);

  const r = await p.evaluate(() => {
    const compte = (t) => (t.match(/[^\W\d_][\w'\u2019-]*/gu) || []).length;
    // offsetHeight ment pour le contenu d'un <details> replié (content-visibility).
    // checkVisibility() est la seule mesure fiable.
    const visible = (el) => el.checkVisibility({
      contentVisibilityAuto: true,
      opacityProperty: true,
      visibilityProperty: true
    });
    const secs = [...document.querySelectorAll('main section')].map(sec => {
      // innerText ne renvoie que le texte réellement rendu
      const mots = compte(sec.innerText || '');
      const imgs = [...sec.querySelectorAll('img')].filter(visible).length;
      const puces = [...sec.querySelectorAll('li')].filter(visible).length;
      return { id: sec.id || '(sans id)', mots, imgs, puces,
               hauteur: Math.round(sec.getBoundingClientRect().height) };
    });
    return {
      secs,
      totalMots: compte(document.querySelector('main').innerText || ''),
      totalImgs: [...document.querySelectorAll('main img')].filter(visible).length,
      totalPuces: [...document.querySelectorAll('main li')].filter(visible).length,
      hauteurPage: document.body.scrollHeight
    };
  });

  console.log('TEXTE REELLEMENT VISIBLE (contenu replie exclu)\n');
  console.log('SECTION'.padEnd(22) + 'MOTS'.padStart(6) + 'IMG'.padStart(5) + 'PUCES'.padStart(7));
  console.log('-'.repeat(46));
  for (const s of r.secs) {
    const flag = (s.mots > 120 && s.imgs === 0) ? '  <-- dense' : '';
    console.log(s.id.padEnd(22) + String(s.mots).padStart(6) + String(s.imgs).padStart(5)
      + String(s.puces).padStart(7) + flag);
  }
  console.log('-'.repeat(46));
  console.log('TOTAL MOTS VISIBLES :', r.totalMots);
  console.log('IMAGES VISIBLES     :', r.totalImgs);
  console.log('PUCES VISIBLES      :', r.totalPuces);
  console.log('HAUTEUR DE PAGE     :', r.hauteurPage, 'px');
  await b.close();
})();
