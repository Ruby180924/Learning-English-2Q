// Chụp ảnh từng câu của một tập phim: node tools/anh_canh.cjs ep01 [mức] [từ câu] [đến câu] [thời điểm trong câu, 0 đến 1]
// Ra img/<tập>/00.webp, 01.webp… (560x350), dùng cho máy không có 3D, cho bài đọc, câu đố, ảnh bìa.
// Chạy SAU khi đã trộn tiếng (cần audio/<tập>/<mức>.json). Cần Playwright: NODE_PATH=$(npm root -g) nếu cài chung.
const fs = require('fs'), path = require('path'), http = require('http'), { chromium } = require('playwright');
const ROOT = path.join(__dirname, '..'), [, , id = 'ep01', lv = 'a', from = 0, to = 999, khi = .6] = process.argv;
const T = { '.js': 'text/javascript', '.json': 'application/json', '.html': 'text/html', '.css': 'text/css', '.webp': 'image/webp', '.png': 'image/png', '.woff2': 'font/woff2' };
const PAGE = `<!doctype html><meta charset=utf8><style>body{margin:0;background:#000}canvas{display:block;width:100vw;height:100vh}</style><canvas id=c></canvas><script type=module>
import { Stage } from '/js/stage/stage.js'; import { Film } from '/js/stage/film.js';
const S = new Stage(c, { keep: 1, dpr: 1 }), [ep, tl] = await Promise.all([fetch('/content/${id}.json').then(r => r.json()), fetch('/audio/${id}/${lv}.json').then(r => r.json())]);
const F = new Film(S); await F.load(ep, tl, '${lv}'); window.n = F.beats.length;
window.shot = async i => { const b = F.beats[i]; await F.still(b.q + b.d * ${khi}); };
window.nho = async u => { const b = await createImageBitmap(await (await fetch(u)).blob(), { resizeWidth: 560, resizeHeight: 350, resizeQuality: 'high' }), k = new OffscreenCanvas(560, 350); k.getContext('2d').drawImage(b, 0, 0); const v = new Uint8Array(await (await k.convertToBlob({ type: 'image/webp', quality: .8 })).arrayBuffer()); let s = ''; for (const x of v) s += String.fromCharCode(x); return btoa(s); };
window.ready = 1;</script>`;
(async () => {
  const sv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]); if (u === '/_phim') return r.writeHead(200, { 'content-type': 'text/html' }).end(PAGE);
    const f = path.join(ROOT, path.normalize(u)); if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) return r.writeHead(404).end(); r.writeHead(200, { 'content-type': T[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
  await new Promise(k => sv.listen(0, k));
  const B = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await B.newPage({ viewport: { width: 1120, height: 700 } });
  p.on('pageerror', e => console.log('LỖI', e.message));
  await p.goto(`http://localhost:${sv.address().port}/_phim`); await p.waitForFunction('window.ready', null, { timeout: 60000 });
  const n = Math.min(+to, await p.evaluate('n')), out = path.join(ROOT, 'img', id); fs.mkdirSync(out, { recursive: true });
  for (let i = +from; i < n; i++) { await p.evaluate(i => shot(i), i); const png = await p.screenshot(), b = await p.evaluate(u => nho(u), 'data:image/png;base64,' + png.toString('base64')); fs.writeFileSync(path.join(out, String(i).padStart(2, '0') + '.webp'), Buffer.from(b, 'base64')); }
  console.log(`xong ${n - from} ảnh trong img/${id}`); await B.close(); sv.close();
})();
