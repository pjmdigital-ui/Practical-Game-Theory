// Render every slide of a deck at 1920x1080 and report overflow.
// usage: NODE_PATH=$(npm root -g) node fitcheck.js DECK_DIR [SHOT_DIR]
// Flags any flow element whose box ends below y=924 (into the footer band) or right of x=1796.
// SHOT_DIR (optional) saves a PNG per slide so you can look at a few.
// Needs the `playwright` npm package and a Chromium (cloud sessions have one preinstalled).
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const dir = path.join(process.argv[2], 'project');
  const shots = process.argv[3];
  const deck = JSON.parse(fs.readFileSync(path.join(dir, 'deck.json'), 'utf8'));
  const fonts = Object.values(deck.faces || {}).map(f => `<link rel="stylesheet" href="${f.href}">`).join('');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  const bad = [];
  for (const id of deck.order) {
    let html = fs.readFileSync(path.join(dir, 'slides', id + '.html'), 'utf8').replace(/<aside>[\s\S]*?<\/aside>/, '');
    html = html.replace(/style="/, 'style="position:relative;box-sizing:border-box;width:1920px;height:1080px;overflow:hidden;');
    const doc = `<!doctype html><html><head><meta charset="utf-8">${fonts}<style>*{margin:0;padding:0;box-sizing:border-box}table{border-collapse:collapse;width:100%}th,td{text-align:left;padding:12px 16px;border-bottom:2px solid #E2DED3;vertical-align:top}ol{padding-left:48px}x-shape{display:block;clip-path:polygon(0 30%,60% 30%,60% 0,100% 50%,60% 100%,60% 70%,0 70%)}</style></head><body>${html}</body></html>`;
    await page.setContent(doc, { waitUntil: 'networkidle' }).catch(() => {});
    const r = await page.evaluate(() => {
      const out = [];
      document.querySelectorAll('section *').forEach(el => {
        if (getComputedStyle(el).position === 'absolute' || el.closest('[style*="position:absolute"]')) return;
        const b = el.getBoundingClientRect();
        if (b.bottom > 924 || b.right > 1796) out.push(`${el.tagName} bottom=${Math.round(b.bottom)} right=${Math.round(b.right)}`);
      });
      return out.slice(0, 3);
    });
    if (r.length) bad.push(`${id}: ${r.join('; ')}`);
    if (shots) { fs.mkdirSync(shots, { recursive: true }); await page.screenshot({ path: path.join(shots, id + '.png') }); }
  }
  await browser.close();
  console.log(bad.length ? 'OVERFLOW:\n' + bad.join('\n') : `fit OK (${deck.order.length} slides)`);
})();
