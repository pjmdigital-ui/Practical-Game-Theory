// usage: node render.js LIVE_DIR OUT_DIR  -> OUT_DIR/chNN/NNN.jpg for every slide in order
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const live = process.argv[2], out = process.argv[3];
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  for (const d of fs.readdirSync(live).sort()) {
    const dir = path.join(live, d, 'project');
    if (!fs.existsSync(path.join(dir, 'deck.json'))) continue;
    const deck = JSON.parse(fs.readFileSync(path.join(dir, 'deck.json'), 'utf8'));
    const fonts = Object.values(deck.faces || {}).map(f => `<link rel="stylesheet" href="${f.href}">`).join('');
    fs.mkdirSync(path.join(out, d), { recursive: true });
    let n = 0;
    for (const id of deck.order) {
      n++;
      let html = fs.readFileSync(path.join(dir, 'slides', id + '.html'), 'utf8').replace(/<aside>[\s\S]*?<\/aside>/, '');
      html = html.replace(/style="/, 'style="position:relative;box-sizing:border-box;width:1920px;height:1080px;overflow:hidden;');
      const doc = `<!doctype html><html><head><meta charset="utf-8">${fonts}<style>*{margin:0;padding:0;box-sizing:border-box}body{width:1920px;height:1080px;overflow:hidden}table{border-collapse:collapse;width:100%}th,td{text-align:left;padding:14px 18px;border-bottom:2px solid rgba(0,0,0,.12);vertical-align:top}th{font-family:Montserrat,Arial,sans-serif;font-weight:700}ol,ul{padding-left:48px}x-shape{display:block;clip-path:polygon(0 30%,60% 30%,60% 0,100% 50%,60% 100%,60% 70%,0 70%)}</style></head><body>${html}</body></html>`;
      await page.setContent(doc, { waitUntil: 'networkidle' }).catch(() => {});
      await page.evaluate(() => document.fonts.ready);
      await page.screenshot({ path: path.join(out, d, String(n).padStart(3, '0') + '.jpg'), type: 'jpeg', quality: 82 });
    }
    console.log(d, n);
  }
  await browser.close();
})();
