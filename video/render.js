// usage: node render.js manifest.json   (manifest = [{html, png, w, h, transparent}])
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const items = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  for (const it of items) {
    const page = await browser.newPage({ viewport: { width: it.w, height: it.h }, deviceScaleFactor: 1 });
    await page.goto('file://' + it.html);
    await page.screenshot({ path: it.png, omitBackground: !!it.transparent });
    await page.close();
  }
  await browser.close();
})();
