// Checks the interactive presentation (presentations/2026-12-dimo-lab-talk/index.html):
// opens every slide on a laptop and a phone size, clicks the interactive parts,
// reports script errors and overflow, and prints the live simulation numbers.
// Run from the repo root:  node tools/test_presentation.js   (needs Playwright)
const path = require('path'), os = require('os');
const { chromium } = require('playwright');
const PAGE = 'file://' + path.resolve(__dirname, '../presentations/2026-12-dimo-lab-talk/index.html');
const OUT = path.join(os.tmpdir(), 'presentation_check');
require('fs').mkdirSync(OUT, { recursive: true });
(async () => {
  const b = await chromium.launch(); let ok = true;
  for (const [w, h, tag] of [[1440, 900, 'laptop'], [400, 860, 'phone']]) {
    const p = await b.newPage({ viewport: { width: w, height: h } }); const errs = [];
    p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    await p.goto(PAGE); await p.waitForTimeout(1500);
    const n = await p.evaluate(() => document.querySelectorAll('.slide').length);
    for (let i = 0; i < n; i++) {
      await p.evaluate(i => document.querySelectorAll('.slide')[i].scrollIntoView({ inline: 'start', block: 'nearest' }), i);
      await p.waitForTimeout(i === 4 ? 2600 : 700);
      if (tag === 'laptop') {
        if (i === 2) await p.click('#lyRun');
        if (i === 5) { await p.click('#futAdd'); await p.click('#futAdd'); }
        if (i === 6) await p.click('.vote[data-g="1"]');
        if (i === 8) { await p.click('#mqRand'); await p.waitForTimeout(4000); }
        if (i === 9) await p.click('.vote2:nth-child(3)');
        await p.waitForTimeout(900);
      }
      await p.screenshot({ path: path.join(OUT, `${tag}_${String(i + 1).padStart(2, '0')}.png`) });
      const o = await p.evaluate(i => { const s = document.querySelectorAll('.slide')[i]; return { x: document.documentElement.scrollWidth > innerWidth + 1, y: s.scrollHeight > s.clientHeight + 1 }; }, i);
      if (o.x) errs.push(`slide ${i + 1}: sideways overflow`);
      if (o.y && tag === 'laptop') errs.push(`slide ${i + 1}: needs scrolling on a laptop`);
    }
    const v = await p.evaluate(() => ({ smooth: mqDet.textContent, random: mqRandAvg.textContent, band: covLive.textContent }));
    console.log(`${tag}: ${n} slides, ${errs.length ? 'PROBLEMS: ' + errs.join('; ') : 'no problems'}`, v);
    ok = ok && !errs.length;
  }
  await b.close(); console.log(ok ? 'PRESENTATION OK' : 'PRESENTATION HAS PROBLEMS', '- screenshots in', OUT); process.exit(ok ? 0 : 1);
})();
