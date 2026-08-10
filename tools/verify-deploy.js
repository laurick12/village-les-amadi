const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const root = path.resolve(__dirname, '..');
const dir = path.join(root, 'src').split('\\').join('/');

(async () => {
  const wf = fs.readFileSync(path.join(root, '.github/workflows/azure-static-web-apps.yml'), 'utf8');
  console.log('workflow app_location=src :', wf.includes('app_location: "src"'));
  console.log('workflow skip_app_build   :', wf.includes('skip_app_build: true'));

  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 800 } });
  const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  await p.goto('file:///' + encodeURI(dir + '/404.html'), { waitUntil: 'networkidle' });
  await p.waitForTimeout(600);
  console.log('404 titre  :', await p.title());
  console.log('404 h1     :', await p.$eval('h1', e => e.textContent.trim()));
  console.log('404 robots :', await p.$eval('meta[name=robots]', e => e.content));
  console.log('404 images cassées :', await p.evaluate(() =>
    [...document.images].filter(i => i.complete && i.naturalWidth === 0).length));
  console.log('404 erreurs:', errs.length ? errs : 'aucune');
  await p.screenshot({ path: path.join(root, 'docs/captures/vue-404.png') });
  await b.close();
})();
