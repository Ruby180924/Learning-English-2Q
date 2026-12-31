// Chụp ảnh từng câu của một tập phim: node tools/anh_canh.cjs ep01 [mức] [từ câu] [đến câu] [thời điểm trong câu, 0 đến 1]
// Câu nào có ô anh trong kịch bản (cùng cách ghi mốc như do, cuts) thì chụp đúng mốc đó; không có thì chụp ở thời điểm chung.
// Ra img/<tập>/00.webp, 01.webp… (560x350), dùng cho máy không có 3D, cho bài đọc, câu đố, ảnh bìa.
// Ảnh bìa: node tools/anh_canh.cjs ep02 bia ⇒ img/ep02/bia.webp, dàn cảnh ở tools/content/<tập>.bia.json (một cảnh, một câu trống).
// Mức có phim riêng (ô phim trong danh mục): TIENG=ep01 node tools/anh_canh.cjs ep01a a ⇒ mốc lấy ở audio/ep01/a.json, ảnh ra img/ep01a.
// Chạy SAU khi đã trộn tiếng (cần audio/<tập>/<mức>.json). Cần Playwright: NODE_PATH=$(npm root -g) nếu cài chung.
const fs = require('fs'), path = require('path'), http = require('http'), { chromium } = require('playwright');
const ROOT = path.join(__dirname, '..'), [, , id = 'ep01', _lv = 'a', from = 0, to = 999, khi = .6] = process.argv, bia = _lv === 'bia', lv = bia ? 'a' : _lv, KH = bia ? [800, 500] : [560, 350];
const T = { '.js': 'text/javascript', '.json': 'application/json', '.html': 'text/html', '.css': 'text/css', '.webp': 'image/webp', '.png': 'image/png', '.woff2': 'font/woff2' };
const PAGE = `<!doctype html><meta charset=utf8><style>body{margin:0;background:#000}canvas{display:block;width:100vw;height:100vh}</style><canvas id=c></canvas><script type=module>
import { Stage } from '/js/stage/stage.js'; import { Film, moc } from '/js/stage/film.js';
const S = new Stage(c, { keep: 1, dpr: 1 }), [ep, tl] = await Promise.all(${bia} ? [fetch('/tools/content/${id}.bia.json').then(r => r.json()), { d: 4, s: [{ t: 0, e: 4, b: [{ t: 0, q: .2, d: 2.6, e: 4, w: [], m: '' }] }] }] : [fetch('/content/${id}.json').then(r => r.json()), fetch('/audio/${process.env.TIENG || id}/${lv}.json').then(r => r.json())]);
const F = new Film(S); await F.load(ep, tl, '${lv}'); window.n = F.beats.length;
window.shot = async i => { const b = F.beats[i]; await F.still(b.anh ? moc(b.anh, b, '${lv}') : b.d ? b.q + b.d * ${khi} : b.t + (b.e - b.t) * ${khi}); }; // nhịp không lời: tính theo cả nhịp
window.nho = async u => { const b = await createImageBitmap(await (await fetch(u)).blob(), { resizeWidth: ${KH[0]}, resizeHeight: ${KH[1]}, resizeQuality: 'high' }), k = new OffscreenCanvas(${KH}); k.getContext('2d').drawImage(b, 0, 0); const v = new Uint8Array(await (await k.convertToBlob({ type: 'image/webp', quality: .8 })).arrayBuffer()); let s = ''; for (const x of v) s += String.fromCharCode(x); return btoa(s); };
window.ready = 1;</script>`;
(async () => {
  const sv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]); if (u === '/_phim') return r.writeHead(200, { 'content-type': 'text/html' }).end(PAGE);
    const f = path.join(ROOT, path.normalize(u)); if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) return r.writeHead(404).end(); r.writeHead(200, { 'content-type': T[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
  await new Promise(k => sv.listen(0, k));
  const B = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await B.newPage({ viewport: { width: 1120, height: 700 } });
  p.on('pageerror', e => console.log('LỖI', e.message));
  await p.goto(`http://localhost:${sv.address().port}/_phim`); await p.waitForFunction('window.ready', null, { timeout: 60000 });
  const n = Math.min(+to, await p.evaluate('n')), out = path.join(ROOT, 'img', id); fs.mkdirSync(out, { recursive: true });
  for (let i = +from; i < n; i++) { await p.evaluate(i => shot(i), i); const png = await p.screenshot(), b = await p.evaluate(u => nho(u), 'data:image/png;base64,' + png.toString('base64')); fs.writeFileSync(path.join(out, (bia ? 'bia' : String(i).padStart(2, '0')) + '.webp'), Buffer.from(b, 'base64')); }
  console.log(`xong ${n - from} ảnh trong img/${id}`); await B.close(); sv.close();
})();
