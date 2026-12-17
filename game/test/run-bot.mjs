// Aufruf: node run-bot.mjs "w-i,w-i,..." [stufe]   (w,i ab 1)  -> JSON je Level
import puppeteer from '/u/node_modules/puppeteer-core/lib/esm/puppeteer/puppeteer-core.js';
import fs from 'node:fs';
const ids = (process.argv[2] || '1-1').split(',');
const stufe = process.argv[3] || 'normal';
const b = await puppeteer.launch({ executablePath: '/usr/bin/chromium-browser', args: ['--no-sandbox'], headless: true, protocolTimeout: 1800000 });
const p = await b.newPage();
p.on('pageerror', e => console.log('PAGEERROR', e.message));
await p.goto('http://127.0.0.1:8099/index.html?test=1');
await p.waitForFunction(() => window.__bs, { timeout: 20000 });
await p.addScriptTag({ content: fs.readFileSync('/t/bot.js', 'utf8') });
for (const id of ids) {
  const [w, i] = id.split('-').map(Number);
  const t0 = Date.now();
  const r = await p.evaluate((w, i, stufe) => {
    const B = window.__bs, L = B.buildLevel(w - 1, i - 1, stufe);
    const res = window.botLib.solve(L);
    res.name = B.LEVELS[w - 1][i - 1].n; res.ammo = L.socks.join('');
    return res;
  }, w, i, stufe);
  r.id = id; r.sek = Math.round((Date.now() - t0) / 1000);
  console.log(JSON.stringify(r));
}
await b.close();
