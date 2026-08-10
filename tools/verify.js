const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const dir = require('path').resolve(__dirname, '..', 'src').split('\\').join('/');
  const url = 'file:///' + encodeURI(dir + '/index.html');
  const browser = await chromium.launch();

  const errors = [];
  for (const [name, w, h] of [['desktop', 1440, 1000], ['mobile', 390, 844]]) {
    const page = await browser.newPage({ viewport: { width: w, height: h } });
    page.on('pageerror', e => errors.push(name + ': ' + e.message));
    page.on('console', m => { if (m.type() === 'error') errors.push(name + ' console: ' + m.text()); });
    await page.goto(url, { waitUntil: 'networkidle' });
    await page.evaluate(async () => {
      // force le chargement des images lazy pour détecter les fichiers cassés
      document.querySelectorAll('img[loading="lazy"]').forEach(i => { i.loading = 'eager'; });
      await new Promise(r => setTimeout(r, 300));
      await Promise.all([...document.images].map(i => i.decode().catch(() => {})));
    });
    await page.waitForTimeout(1200);
    await page.screenshot({
      path: require('path').resolve(__dirname, '..', 'docs', 'captures', `apercu-${name}.png`),
      fullPage: true
    });

    const audit = await page.evaluate(() => {
      const h1 = [...document.querySelectorAll('h1')].map(e => e.textContent.trim());
      const imgs = [...document.querySelectorAll('img')];
      return {
        title: document.title,
        h1Count: h1.length,
        h2Count: document.querySelectorAll('h2').length,
        imgsMissingAlt: imgs.filter(i => !i.hasAttribute('alt')).length,
        brokenImgs: imgs.filter(i => i.complete && i.naturalWidth === 0).map(i => i.getAttribute('src')),
        overflow: document.documentElement.scrollWidth > window.innerWidth + 1
          ? document.documentElement.scrollWidth : 0,
        jsonld: [...document.querySelectorAll('script[type="application/ld+json"]')]
          .map(s => { try { JSON.parse(s.textContent); return 'OK'; } catch (e) { return 'INVALID: ' + e.message; } }),
        anchorsBroken: [...document.querySelectorAll('a[href^="#"]')]
          .map(a => a.getAttribute('href'))
          .filter(h => h !== '#' && !document.querySelector(h)),
      };
    });
    console.log(name, JSON.stringify(audit, null, 1));
    await page.close();
  }
  console.log('ERRORS:', errors.length ? errors : 'none');
  await browser.close();
})();
