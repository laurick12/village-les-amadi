const { chromium } = require('playwright');
const dir = require('path').resolve(__dirname, '..', 'src').split('\\').join('/');
const url = 'file:///' + encodeURI(dir + '/index.html');

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 } });
  await p.goto(url, { waitUntil: 'networkidle' });
  await p.waitForTimeout(900);

  await p.click('.nav-bascule');
  await p.waitForTimeout(350);
  const ouvert = await p.getAttribute('.nav-bascule', 'aria-expanded');
  await p.click('.nav__lien[href="#services"]');
  await p.waitForTimeout(900);
  const ferme = await p.getAttribute('.nav-bascule', 'aria-expanded');

  // Le contenu FAQ doit être lisible sans interaction
  const faqVisible = await p.evaluate(() =>
    [...document.querySelectorAll('.faq__item p')].every(e => e.offsetHeight > 0));

  // Validation : soumission à vide doit bloquer et afficher des messages FR
  await p.evaluate(() => document.querySelector('#reservation').scrollIntoView());
  await p.waitForTimeout(500);
  await p.click('.formulaire button[type="submit"]');
  await p.waitForTimeout(400);
  const erreurs = await p.evaluate(() =>
    [...document.querySelectorAll('.champ__erreur')].map(e => e.textContent).filter(Boolean));
  const focusId = await p.evaluate(() => document.activeElement && document.activeElement.id);

  // Après saisie valide, l'erreur disparaît
  await p.fill('#nom', 'Kabemba Mwamba');
  await p.fill('#telephone', '0812345678');
  await p.waitForTimeout(300);
  const erreursApres = await p.evaluate(() =>
    [...document.querySelectorAll('.champ__erreur')].map(e => e.textContent).filter(Boolean));

  // Toutes les révélations finissent visibles
  await p.evaluate(async () => {
    for (let y = 0; y < document.body.scrollHeight; y += 600) {
      window.scrollTo(0, y); await new Promise(r => setTimeout(r, 90));
    }
  });
  await p.waitForTimeout(900);
  const cachees = await p.evaluate(() =>
    [...document.querySelectorAll('.reveler')].filter(e => getComputedStyle(e).opacity < 0.9).length);

  const petites = await p.evaluate(() =>
    [...document.querySelectorAll('a.btn, button, .nav__lien, .barre-mobile a')]
      .filter(e => e.getBoundingClientRect().height > 0 && e.getBoundingClientRect().height < 44).length);

  console.log(JSON.stringify({
    menuOuvert: ouvert, menuRefermeApresClic: ferme,
    faqLisibleSansClic: faqVisible,
    messagesErreurFR: erreurs, focusApresErreur: focusId,
    erreursApresSaisie: erreursApres,
    revelationsRestantesCachees: cachees,
    ciblesTactilesTropPetites: petites
  }, null, 1));
  await b.close();
})();
