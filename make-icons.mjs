import puppeteer from '/u/node_modules/puppeteer-core/lib/esm/puppeteer/puppeteer-core.js';
import fs from 'node:fs';
const svg = fs.readFileSync('/out/icon.svg', 'utf8');
const b = await puppeteer.launch({ executablePath: '/usr/bin/chromium-browser', args: ['--no-sandbox'], headless: true });
const p = await b.newPage();
// size, Anteil des Motivs an der Kachel, Hintergrund (null = transparent)
const jobs = [['icon-192.png', 192, 1, null], ['icon-512.png', 512, 1, null], ['icon-maskable-512.png', 512, 0.62, '#120f26'], ['apple-touch-icon.png', 180, 0.86, '#120f26']];
for (const [name, size, scale, bg] of jobs) {
  await p.setViewport({ width: size, height: size, deviceScaleFactor: 1 });
  const inner = Math.round(size * scale);
  await p.setContent(`<html><body style="margin:0;width:${size}px;height:${size}px;display:grid;place-items:center;background:${bg || 'transparent'}"><div style="width:${inner}px;height:${inner}px">${svg.replace('<svg ', '<svg width="100%" height="100%" ')}</div></body></html>`);
  await p.screenshot({ path: '/out/' + name, omitBackground: !bg });
  console.log('ok', name);
}
await b.close();
