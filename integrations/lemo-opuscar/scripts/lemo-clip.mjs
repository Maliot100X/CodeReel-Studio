// Render a time window of any lemo-opuscar demo page to MP4 (headless Chrome frame capture + ffmpeg).
// usage: node lemo-clip.mjs <demo-dir> --from 0 --to 8 [--fps 24] [--audio file.wav] --out out.mp4
import fs from 'fs'; import path from 'path'; import { spawn } from 'child_process';
const LIB = process.env.LEMO_OPUSCAR_HOME || '/workspace/anim-kits/lemo-opuscar';
const { openDemo, closeServer } = await import(path.join(LIB, 'core/render/page.mjs'));
const a = process.argv.slice(2), opt = (k, d) => { const i = a.indexOf(k); return i >= 0 ? a[i + 1] : d; };
const dir = path.resolve(a[0]), FPS = +opt('--fps', 24), T0 = +opt('--from', 0), T1 = +opt('--to', 8), out = path.resolve(opt('--out', 'clip.mp4')), audio = opt('--audio', '');
process.chdir(LIB);
const { browser, page } = await openDemo(path.relative(LIB, dir), { w: 1920, h: 1080, q: '' });
const args = ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-'];
if (audio) args.push('-ss', String(T0), '-t', String(T1 - T0), '-i', audio, '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '192k', '-af', `afade=t=out:st=${T1 - T0 - 0.6}:d=0.6`, '-shortest');
args.push('-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out);
fs.mkdirSync(path.dirname(out), { recursive: true });
const ff = spawn('ffmpeg', args, { stdio: ['pipe', 'inherit', 'inherit'] });
const n = Math.round((T1 - T0) * FPS);
for (let i = 0; i < n; i++) {
  await page.evaluate(t => window.render(t), T0 + i / FPS);
  const buf = await page.screenshot({ type: 'jpeg', quality: 95 });
  if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  if (i % 24 === 0) console.log(`frame ${i}/${n}`);
}
ff.stdin.end(); await new Promise(r => ff.on('close', r)); await browser.close(); closeServer?.();
console.log('wrote', out);
