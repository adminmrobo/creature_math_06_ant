// 영상 페이지(window.VID.frame)를 한 장면씩 찍어 mp4로 만든다.
// 사용: NODE_PATH=$(npm root -g) node build/record_video.js <주소> <출력.mp4> [가로] [세로] [처음 장면] [끝 장면]
// 예: python3 -m http.server 8806 을 켠 뒤
//     node build/record_video.js "http://localhost:8806/video/render.html?capture" video/ant_build.mp4 720 1280
const { chromium } = require('playwright');
const { spawn } = require('child_process');
(async () => {
  const [url, out, W = 720, H = 1280, from = 0, to] = process.argv.slice(2);
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: +W, height: +H } });
  p.on('pageerror', e => console.error('page error:', e.message));
  await p.goto(url); await p.waitForFunction(() => window.VID && window.VID.ready !== false, null, { timeout: 30000 });
  await p.waitForTimeout(800);
  const { TOTAL, FPS } = await p.evaluate(() => ({ TOTAL: window.VID.TOTAL, FPS: window.VID.FPS }));
  const last = to ? +to : TOTAL;
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'medium', '-crf', '23', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const el = await p.$('#frame');
  for (let n = 0; n < last; n++) {
    await p.evaluate(k => window.VID.frame(k), n);
    if (n < +from) continue;
    const buf = await el.screenshot({ type: 'jpeg', quality: 90 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (n % 150 === 0) console.log(out, n, '/', last);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
  await b.close();
})();
