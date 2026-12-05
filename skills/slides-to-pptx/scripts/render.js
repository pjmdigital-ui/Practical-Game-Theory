// node render.js SLIDES_ROOT OUT_DIR [mNN ...] : renders each slide of each deck to JPEG at 1920x1080
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [root, out, ...only] = process.argv.slice(2);
const CSS = `html,body{margin:0;padding:0;background:#000}
section{width:1920px;height:1080px;box-sizing:border-box;position:relative;overflow:hidden}
section *{margin:0;box-sizing:border-box}
section aside{display:none}
section ol,section ul{padding-left:1.3em}
section table{border-collapse:collapse;width:100%}
section th{text-align:left;font-family:Inter,Arial,sans-serif;font-weight:700;padding:16px 20px;border-bottom:3px solid currentColor}
section td{padding:16px 20px;border-bottom:2px solid #E2DED3;vertical-align:top}
section hr{border:0;border-top-style:solid}`;
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  const decks = only.length ? only : fs.readdirSync(root).filter(d => /^m\d\d$/.test(d)).sort();
  for (const d of decks) {
    const proj = path.join(root, d, 'project');
    const deck = JSON.parse(fs.readFileSync(path.join(proj, 'deck.json'), 'utf8'));
    const faces = Object.values(deck.faces || {}).map(f => `<link rel="stylesheet" href="${f.href}">`).join('');
    fs.mkdirSync(path.join(out, d), { recursive: true });
    for (const [i, sid] of deck.order.entries()) {
      const html = fs.readFileSync(path.join(proj, 'slides', sid + '.html'), 'utf8');
      await page.setContent(`<!doctype html><html><head><meta charset="utf-8">${faces}<style>${CSS}</style></head><body>${html}</body></html>`, { waitUntil: 'networkidle' });
      await page.evaluate(() => document.fonts.ready);
      await page.locator('section').first().screenshot({ path: path.join(out, d, `${String(i + 1).padStart(3, '0')}-${sid}.jpg`), type: 'jpeg', quality: 88 });
    }
    console.log(d, deck.order.length);
  }
  await browser.close();
})();
