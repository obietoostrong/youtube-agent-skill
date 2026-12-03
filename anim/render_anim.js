// usage: node render_anim.js timeline.json out.mp4 audio.wav [--stills 1,5,9 --dir /path]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs'), path = require('path');
(async () => {
  const [tlPath, out, audio, ...rest] = process.argv.slice(2);
  const TL = JSON.parse(fs.readFileSync(tlPath, 'utf8'));
  const si = rest.indexOf('--stills'); const stills = si >= 0 ? rest[si + 1].split(',').map(Number) : null;
  const dir = rest.indexOf('--dir') >= 0 ? rest[rest.indexOf('--dir') + 1] : '.';
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: +(process.env.VW||1080), height: +(process.env.VH||1920) }, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.error('PAGEERR', e.message));
  await page.addInitScript(tl => { window.TIMELINE = tl; }, TL);
  await page.goto('file://' + path.resolve(__dirname, process.env.ENGINE||'engine.html'));
  if (stills) { for (const t of stills) { await page.evaluate(t => window.frame(t), t); await page.screenshot({ path: `${dir}/still_${t}.png` }); } await browser.close(); return; }
  const fps = 30, n = Math.ceil(TL.total * fps);
  const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-', '-i', audio,
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < n; i++) {
    await page.evaluate(t => window.frame(t), i / fps);
    const buf = await page.screenshot({ type: 'jpeg', quality: 90 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 300 === 0) console.log('frame', i, '/', n);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await browser.close(); console.log('done', out);
})();
