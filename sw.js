// 2Q English: mở được khi mất mạng, vẫn luôn dùng bản mới nhất khi có mạng.
//  - Trang, mã, kịch bản (.html .js .css content/*.json): hỏi mạng trước, mạng chậm quá 4 giây hoặc mất mạng thì dùng bản đã lưu.
//  - Tiếng, mô hình 3D, ảnh, phông chữ (audio/ models/ img/ fonts/): dùng bản đã lưu, chưa có mới tải.
//    ĐỔI một tệp trong 4 thư mục này thì TĂNG SỐ ở MEDIA, nếu không máy đã mở app vẫn dùng tệp cũ.
//    (audio/*.json là mốc thời gian đi kèm tệp tiếng, nên lưu cùng kiểu với tệp tiếng.)
//  - Phim: máy chỉ giữ trọn bộ (tiếng, ảnh, nhân vật) của phim đầu tiên trong content/catalog.json và các phim em đã mở. Thêm phim mới không phải sửa tệp này.
//    Sửa mã trong js/ hoặc css/ thì tăng số ở CODE để máy đã cài lấy lại đủ bộ mã.
//
// GỠ BỎ khi cần: thay toàn bộ tệp này bằng 5 dòng dưới rồi đăng lên. Mỗi máy tự gỡ ở lần mở kế tiếp.
//   self.addEventListener('install', () => self.skipWaiting());
//   self.addEventListener('activate', e => e.waitUntil((async () => {
//     for (const k of await caches.keys()) if (k.startsWith('2q-')) await caches.delete(k);
//     await self.registration.unregister(); for (const c of await self.clients.matchAll()) c.navigate(c.url);
//   })()));
const CODE = '2q-code-23', MEDIA = '2q-media-18', SLOW = 4000;
const ROOT = new URL('./', self.location).href, at = p => new URL(p, ROOT).href;
const STEPS = ['watch', 'words', 'listen', 'sound', 'speak', 'read', 'grammar', 'write', 'quiz'].map(s => `js/steps/${s}.js`); // app.js mở các tệp này theo tên ghép
const COMMON = ['props', 'quan', 'queenie', 'quy', 'hush', 'buffalo', 'king', 'horse', 'giong', 'giongkid', 'foe', 'smith']; // nhân vật 3D cho phần học của tập chưa vẽ tranh mới
const SAN = ['san/troi', 'san/nui', 'san/may', 'san/dong', 'san/co', 'san/trong', 'san/nha', 'nguoi/quy-sleep', 'nguoi/gb-dung', ...['band', 'non', 'wrap', 'crown', 'helmet'].map(m => 'nguoi/mu-' + m), 'mieng-nen', 'mieng-ham', 'mieng-tren', 'mieng-duoi', ...['dung', 'mung', 'nghi', 'chao', 'jump', 'buon'].flatMap(d => ['quan', 'quee', 'quy'].flatMap(a => a === 'quy' ? [`nguoi/${a}-${d}`] : [`nguoi/${a}-${d}`, `nguoi/${a}-${d}-m`]))].map(x => `img/sach/${x}.webp`); // Đấu trường, tủ đồ, màn nghỉ (js/san.js, js/nguoi.js)
const isMedia = u => /^(audio|models|img|fonts|truyen\/\w+\/hinh)\//.test(u.href.slice(ROOT.length)), boQua = u => /^truyen\/.+\.(mp4|mp3)$/.test(u.href.slice(ROOT.length)); // phim câm của sách lật nặng 45 MB: chỉ lưu tranh tĩnh, mất mạng vẫn đọc được sách

// lần đầu: đọc index.html rồi lần theo các dòng import để lưu đủ mã, không phải kê tay từng tệp
async function crawl() {
  const c = await caches.open(CODE), seen = new Set(), todo = [ROOT, at('manifest.webmanifest'), at('content/catalog.json'), at('content/class.json'), at('truyen/truyen.css'), ...STEPS.map(at)];
  while (todo.length) {
    const batch = todo.splice(0, 8).map(u => u.split('#')[0]).filter(u => u.startsWith(ROOT) && !seen.has(u) && seen.add(u));
    await Promise.allSettled(batch.map(async u => {
      const m = isMedia(new URL(u)), r = await fetch(u, m ? {} : { cache: 'no-cache' }); if (!r.ok) return; await (m ? await caches.open(MEDIA) : c).put(u, r.clone()); if (m || +r.headers.get('content-length') > 3e5 || !/html|javascript|css|json/.test(r.headers.get('content-type') || '')) return;
      const t = await r.text(), find = re => { for (const x of t.matchAll(re)) todo.push(new URL(x[1], u).href); };
      if (u === at('content/catalog.json')) return void todo.push(...[...t.matchAll(/"(img\/[\w./-]+)"/g)].filter(x => /\.\w+$/.test(x[1])).map(x => at(x[1]))); // ảnh bìa, ảnh chọn độ tuổi: vài chục KB, có sẵn thì mất mạng vẫn đủ hình
      if (/html/.test(r.headers.get('content-type'))) find(/(?:src|href)="([^"#:]+)"/g); else if (/css/.test(r.headers.get('content-type'))) find(/url\(['"]?([^'")]+\.woff2)['"]?\)/g); else if (/javascript/.test(r.headers.get('content-type'))) find(/(?:from|import)\s*\(?\s*['"](\.{1,2}\/[^'"]+\.js)['"]/g);
    }));
  }
}
// ---- giữ trọn bộ một phim để xem khi mất mạng: kịch bản, bài học, tiếng các mức, ảnh từng câu, nhân vật có trong phim
const json = async (p, o) => { const r = await fetch(at(p), o); if (!r.ok) throw Error(p); await (await caches.open(CODE)).put(at(p), r.clone()); return r.json(); };
const busy = {}; async function film(id) {
  const cat = await json('content/catalog.json', { cache: 'no-cache' }).catch(() => ({})), all = (Array.isArray(cat.episodes) ? cat.episodes : []).filter(e => e?.ready && e.id), e = id ? all.find(e => e.id === id) : all[0]; if (!e || busy[e.id] || navigator.connection?.saveData && !id) return; busy[e.id] = 1;
  try {
    const lv = e.levels || (cat.levels || []).map(l => l.id), rieng = lv.map(l => e.phim?.[l]?.id).filter(Boolean), [ep, , ...them] = await Promise.all([json(`content/${e.id}.json`), json(`content/${e.id}.lesson.json`), ...rieng.map(f => json(`content/${f}.json`))]), c = await caches.open(MEDIA); // rieng: mức có phim riêng
    const P = [[ep, e.stills || 'img/' + e.id], ...them.map((x, i) => [x, 'img/' + rieng[i]])], co = await json('content/tranh-bai.json').catch(() => ({})), ve3d = !co[e.id] || lv.some(l => !e.phim?.[l]?.sach) /* tập đã vẽ tranh mới hết thì khỏi lưu mô hình 3D */, m = new Set(!ve3d ? [] : P.flatMap(([x]) => x.scenes.flatMap(s => Object.entries(s.cast || {}).map(([k, c]) => c.m || k)))), anh = P.flatMap(([x, thu]) => Array.from({ length: x.scenes.reduce((s, z) => s + z.beats.length, 0) }, (_, i) => `${thu}/${String(i).padStart(2, '0')}.webp`));
    const L = [...lv.flatMap(l => [`${l}.json`, `${l}.mp3`, `${l}-v.mp3`]), 'dict.json', 'words.mp3', 'extra.mp3'].map(f => `audio/${e.id}/${f}`).concat(anh, (ve3d ? [...new Set([...COMMON, ...m])] : []).map(k => `models/${k}.json`), e.cover || []); for (const x of Object.values(e.phim || {})) if (x.sach) { const R = await json(`truyen/${x.sach}/truyen.json`); L.push(...[...new Set([R.bia || 'bia', ...R.trang.flat().flatMap(k => [k.tranh, k.rong])])].filter(Boolean).map(k => `truyen/${(k.includes('/') ? k : `${x.sach}/hinh/${k}`).replace('/hinh/', '/hinh/n/')}.webp`)); }
    for (const t of co[e.id] || []) L.push(t.includes('/') ? t : `img/sach/bai/${t}.webp`); L.unshift(...SAN); // tranh của các phần học và sân đấu, nhân vật (đã có thì bỏ qua)
    while (L.length) await Promise.allSettled(L.splice(0, 2).map(async p => { if (await c.match(at(p))) return; const r = await fetch(at(p), { priority: 'low' }); if (r.status === 200) await c.put(at(p), r); }));
  } finally { delete busy[e.id]; }
}
// cài chỉ lưu mã cho nhanh; phim (vài MB) lưu sau, khi app nhắn: '' là phim đầu tiên, còn lại là phim em vừa mở. Tải dở thì lần sau tải tiếp
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(crawl().catch(() => { })); });
self.addEventListener('message', e => { if (typeof e.data?.film === 'string') e.waitUntil(film(e.data.film).catch(() => { })); });
self.addEventListener('activate', e => e.waitUntil((async () => { for (const k of await caches.keys()) if (k.startsWith('2q-') && k !== CODE && k !== MEDIA) await caches.delete(k); await self.clients.claim(); })()));

async function fresh(req, ev) {
  const c = await caches.open(CODE), key = [ROOT, at('index.html')].includes(req.url.split(/[?#]/)[0]) ? ROOT : req, net = fetch(req).then(r => { if (r.ok && r.type === 'basic') ev.waitUntil(c.put(key, r.clone())); if (r.status >= 500) throw r; return r; }); net.catch(() => { });
  const old = await c.match(key, { ignoreSearch: true }); if (!old) return net.catch(x => { if (x instanceof Response) return x; throw x; });
  return Promise.race([net.catch(() => old), new Promise(r => setTimeout(() => r(old), SLOW))]);
}
// thẻ <audio> xin từng đoạn (Range): cắt đoạn đó từ bản đã lưu đủ
async function part(res, range) {
  const b = await res.arrayBuffer(), m = /bytes=(\d*)-(\d*)/.exec(range) || [], n = b.byteLength; let a = m[1] ? +m[1] : m[2] ? n - m[2] : 0, z = m[1] && m[2] ? Math.min(+m[2], n - 1) : n - 1; if (a >= n) return new Response(null, { status: 416, headers: { 'Content-Range': `bytes */${n}` } });
  return new Response(b.slice(a, z + 1), { status: 206, headers: { 'Content-Type': res.headers.get('content-type') || 'audio/mpeg', 'Content-Range': `bytes ${a}-${z}/${n}`, 'Content-Length': String(z - a + 1), 'Accept-Ranges': 'bytes' } });
}
async function kept(req, ev) {
  const c = await caches.open(MEDIA), range = req.headers.get('range'), hit = await c.match(req.url, { ignoreSearch: true }); if (hit) return range ? part(hit, range) : hit;
  if (range) return fetch(req); // lần đầu phát ngay từ mạng; bản đủ do film() lưu sau, khi mạng đã rảnh
  const r = await fetch(req); if (r.status === 200) ev.waitUntil(c.put(req.url, r.clone())); return r;
}
self.addEventListener('fetch', e => { const u = new URL(e.request.url); if (e.request.method !== 'GET' || !u.href.startsWith(ROOT) || boQua(u)) return; e.respondWith(isMedia(u) ? kept(e.request, e) : fresh(e.request, e)); });
