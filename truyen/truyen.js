// Truyện tranh lật trang: giờ của tệp tiếng quyết định mọi thứ (trang nào, khung nào lên màu, chữ nào sáng)
// Chạy được ở hai nơi: trang riêng truyen/index.html và màn Xem phim của app (js/steps/watch.js). Nằm trong shadow DOM nên kiểu chữ, màu không lẫn với app.
const KHUNG = `<header id="kieu"><div role="tablist" aria-label="Kiểu hình"><button role="tab" data-k="truyen" aria-selected="true">Dạng sách</button><button role="tab" data-k="moi" aria-selected="false">Từng cảnh</button></div><p id="chu"></p></header>
<main id="ban"><div id="sach" aria-live="off"></div>
<div id="phim" hidden><div id="mang"></div><canvas id="bayhat"></canvas><div id="pde" lang="en"></div></div></main>
<div id="tua" role="slider" tabindex="0" aria-label="Tua" aria-valuemin="0" aria-valuemax="100"><i></i></div>
<nav id="dk" aria-label="Điều khiển">
<button id="doi"><svg viewBox="0 0 24 24"><path class="a" d="M12 6c-3-2-6-2-9-1v13c3-1 6-1 9 1 3-2 6-2 9-1V5c-3-1-6-1-9 1zM12 6v13"/><path class="b" d="M3 6h18v12H3zM7 6v12M17 6v12M3 10h4M3 14h4M17 10h4M17 14h4"/></svg></button>
<button id="lui" aria-label="Trang trước"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button>
<button id="phat" aria-label="Đọc hoặc dừng"><svg viewBox="0 0 24 24"><path class="p" d="M8 5l11 7-11 7z"/><path class="d" d="M8 5v14M16 5v14"/></svg></button>
<button id="toi" aria-label="Trang sau"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button>
<button id="vi" aria-label="Lời tiếng Việt" aria-pressed="true">VI</button>
<button id="cham" aria-label="Tốc độ đọc">1x</button>
</nav>`;
/** Mở sách trong ô `cho_`. o: goc đường dẫn thư mục truyen/, tap 'ep01', tieng tệp tiếng khác, nhung đang nằm trong app, vi, cham (1 hoặc 0.75),
 *  url đổi đường dẫn, tu(chữ, ô chữ) khi chạm một từ, tien(0..1), luu(tên, giá trị), xong() khi nghe hết. Trả về { A, doi, lat, den, hien, tat } */
export async function mo(cho_, o = {}) {
const U = o.url || (p => (o.goc || '') + p), G = document.createElement('div'); G.id = 'goc'; G.classList.toggle('nhung', !!o.nhung); G.innerHTML = KHUNG;
const TAP = o.tap || 'ep01', [R, css] = await Promise.all([fetch(U(TAP + '/truyen.json')).then(r => r.json()), fetch(U('truyen.css')).then(r => r.text())]), bong_ = cho_.attachShadow({ mode: 'open' }), st = document.createElement('style'); st.textContent = css; bong_.append(st, G);
const $ = (s, e = G) => e.querySelector(s), A = new Audio(); A.preload = 'auto'; A.preservesPitch = true; let tat = 0; const rut = [], nghe = (t, ten, f) => { t.addEventListener(ten, f); rut.push(() => t.removeEventListener(ten, f)); };
const sach = $('#sach'), ban = $('#ban'), IT = matchMedia('(prefers-reduced-motion:reduce)').matches, esc = s => s.replace(/[&<>"]/g, c => `&#${c.charCodeAt()};`);
const N = R.trang.length, KH = R.trang.flatMap((p, i) => p.map((k, j) => ({ ...k, p: i + 1, j }))), DAU = R.trang.map(p => p[0].t ?? Infinity);     // trang 0 là bìa, 1..N là truyện, N+1 là bìa sau
const P2 = R.trang.at(-1)[0], HET = KH.filter(k => k.e).at(-1).e; let kieu = o.kieu || 'truyen', doi = 1, W = 0, H = 0, cho = 0, dang = 0, chay = 0, el = [], cuoi = 0, rate = o.cham || 1, mot = 0;
const LAP = TAP.startsWith('ep01') ? ['bia', '36', '36p'] : ['bia'], DG = k => k.includes('/') ? k : `${TAP}/hinh/${k}`, mo_ = k => R.mo?.[k] ? 'data:image/webp;base64,' + R.mo[k] : '', nhe_ = k => U(DG(k).replace('/hinh/', '/hinh/n/') + '.webp'), lop = k => `<video class="lop" muted playsinline preload="none" data-h="${k}" ${/^ep\d+b/.test(k) ? '' : LAP.includes(k.split('/').pop()) ? 'loop' : ''} data-src="${U(DG(k) + '.mp4')}" style="background-image:url('${mo_(k)}')"></video>`;   // tranh mờ nằm sẵn trong truyen.json nên khung nào cũng có hình ngay, tranh rõ rồi tới phim câm thay vào sau
const chu = (k, f = y => y) => k.chu ? `<b class="chu" lang="en" style="left:${k.chu[1]}%;top:${f(k.chu[2])}%;font-size:${k.chu[3]}em">${k.chu[0]}</b>` : '', bong = k => !k.en ? '' : `<div class="bt an ${k.vai === 'nar' ? 'nar' : k.bong[3]}" role="button" tabindex="0" lang="en" style="left:${k.bong[0]}%;${k.bong[1] < 0 ? `bottom:${-k.bong[1]}` : `top:${k.bong[1]}`}%;max-width:${k.bong[2]}%">${k.en.split(' ').map(w => `<i>${esc(w)}</i>`).join(' ')}${k.vi === k.en ? '' : `<small lang="vi">${esc(k.vi)}</small>`}${k.vai === 'nar' || !k.bong[3] ? '' : '<svg viewBox="0 0 24 18"><path d="M2 0C4 8 3 13 -2 18C8 16 15 9 17 0"/></svg>'}</div>`;
function trang(i) {
  const d = document.createElement('div'); d.className = 'tr'; d.dataset.i = i;
  if (i === 0) { d.className += ' bia'; d.innerHTML = `<div class="kh" style="height:100%;border:0">${lop(R.bia || 'bia')}</div><h1 lang="en">${esc(R.ten[0])}<small lang="vi">${esc(R.ten[1])}</small></h1><button id="mo" aria-label="Mở sách"><svg viewBox="0 0 24 24"><path d="M6 3l15 9-15 9z"/></svg></button>`; }
  else if (i > N) { d.className += ' giay het'; d.innerHTML = `<button data-lai>Đọc lại từ đầu</button>`; }
  else { const p = R.trang[i - 1], to = p.length === 1; if (to) d.className += ' tran to'; d.innerHTML = p.map((k, j) => `<div class="kh cho" data-j="${j}" style="${k.lech ? `--lech:${k.lech}%;` : ''}${to ? 'height:100%' : 'flex:1 1 0'}">${lop(k.tranh)}<canvas></canvas>${chu(k)}${bong(k)}</div>`).join(''); }
  return d;
}
const giay = () => { const d = document.createElement('div'); d.className = 'tr giay'; return d; };
// cặp trang đang mở: khổ ngang mở hai trang, khổ dọc một trang. c là số lần đã lật
const cap = c => doi ? [c ? 2 * c - 1 : -1, 2 * c <= N + 1 ? 2 * c : -1] : [-1, c], lanCuoi = () => doi ? Math.floor((N + 2) / 2) : N + 1, lanCua = p => doi ? Math.ceil(p / 2) : p;
function dat(d, x, trai) { d.style.cssText += `;left:${x}px;width:${W}px;height:${H}px`; d.classList.toggle('trai', !!trai); return d; }
function bay() {      // bày lại sách theo khổ màn hình
  const w = ban.clientWidth - 20, h = ban.clientHeight - 24; doi = w / h > 1.05 ? 1 : 0; H = Math.min(h, (doi ? w / 2 : w) * 1.4); W = Math.floor(H / 1.4); H = Math.floor(W * 1.4);
  sach.style.cssText = `width:${doi ? 2 * W : W}px;height:${H}px;font-size:${W / 23}px`; if (!el.length) el = Array.from({ length: N + 2 }, (_, i) => trang(i)); cho = Math.min(cho, lanCuoi()); hien(cho);
}
function lech(c) { G.classList.toggle('obia', c === 0); sach.classList.toggle('bia1', !!doi && c === 0); sach.style.translate = doi ? (c === 0 ? -W / 2 : c === lanCuoi() && (N + 2) % 2 === 0 ? W / 2 : 0) + 'px 0' : '0 0'; }
// Thứ tự tải: tranh của trang đang mở, tranh hai trang kế, phim câm đang cần, rồi mới tới phần còn lại. Lật sang trang khác thì xếp lại hàng, việc chưa bắt đầu bị bỏ.
const ANH = {}, KHO = {}, CO = new Set(); let hang = [], ban__ = 0;      // CO: tranh rõ đã tải xong
const gan = (v, k) => { v.dataset.ro = 1; v.style.backgroundImage = `url('${nhe_(k)}')`; };
const napAnh = v => { const k = v.dataset.h; if (v.dataset.ro) return null; if (CO.has(k)) { gan(v, k); return null; } return () => (ANH[k] ||= new Promise((ok, loi) => { const i = new Image(); i.fetchPriority = 'high'; i.onload = ok; i.onerror = loi; i.src = nhe_(k); })).then(() => { CO.add(k); gan(v, k); }).catch(() => { delete ANH[k]; }); };
// phim câm tải trọn thành blob để luôn tua được; cùng một phim chỉ tải một lần
const napPhim = v => v.dataset.nap || IT ? null : () => { if (v.dataset.nap) return Promise.resolve(); v.dataset.nap = 1; const u = v.dataset.src; return (KHO[u] ||= fetch(u, { priority: 'low' }).then(r => { if (!r.ok) throw r; return r.blob(); }).then(b => URL.createObjectURL(b))).then(x => { if (tat) return; v.preload = 'auto'; v.src = x; }).catch(() => { delete KHO[u]; delete v.dataset.nap; }); };
const chayHang = () => { while (!tat && ban__ < 3 && hang.length) { const f = hang.shift(); ban__++; f().finally(() => { ban__--; chayHang(); }); } }, xep = ds => { hang = ds.filter(Boolean); chayHang(); };
function hien(c) {
  cho = c; const phimO = i => { const [a, b] = cap(i); return [a, b].flatMap(p => p >= 0 && el[p] ? [...el[p].querySelectorAll('video')] : []); }, M = d => phimO(c + d).map(napAnh), F = d => phimO(c + d).map(napPhim);
  xep([...M(0), ...M(1), ...F(0), ...M(2), ...F(1), ...M(-1), ...M(3), ...F(2), ...M(4), ...M(5)]); const [a, b] = cap(c); sach.replaceChildren(); if (a >= 0 && el[a]) sach.append(dat(el[a], 0, 1)); if (b >= 0 && el[b]) sach.append(dat(el[b], doi ? W : 0, 0)); lech(c); ve(1);
}
/* lật: tờ giấy chia dải, mỗi dải cong tiếp dải trước nên giấy uốn như thật */
function xoat() { try { const c = xoat.c ||= new AudioContext(), n = c.sampleRate * .42, b = c.createBuffer(1, n, c.sampleRate), d = b.getChannelData(0); for (let i = 0; i < n; i++) { const t = i / n; d[i] = (Math.random() * 2 - 1) * Math.sin(Math.PI * t) ** 2 * (.5 + .5 * Math.sin(t * 46)); } const s = c.createBufferSource(), f = c.createBiquadFilter(), g = c.createGain(); f.type = 'bandpass'; f.Q.value = .7; f.frequency.setValueAtTime(900, c.currentTime); f.frequency.linearRampToValueAtTime(3400, c.currentTime + .4); g.gain.value = .22; s.buffer = b; s.connect(f).connect(g).connect(c.destination); s.start(); } catch { } }
function lat(toi) {
  if (dang || toi === cho || toi < 0 || toi > lanCuoi()) return Promise.resolve(); const xuoi = toi > cho, c0 = Math.min(cho, toi), c1 = Math.max(cho, toi), [a0, b0] = cap(c0), [a1, b1] = cap(c1); if (IT) { hien(toi); return Promise.resolve(); }
  dang = 1; xoat(); ve(1); const truoc = el[b0] || giay(), sau = doi ? el[a1] : null, S = 14, sw = W / S, ban_ = t => { const k = t ? t.cloneNode(true) : giay(), G = t ? [...t.querySelectorAll('video')] : []; k.querySelectorAll('canvas').forEach(x => x.remove()); k.querySelectorAll('video').forEach((x, i) => { const v = G[i], w = v.videoWidth; if (v.readyState < 2) { const a = new Image(); a.src = x.dataset.ro ? nhe_(x.dataset.h) : mo_(x.dataset.h); a.className = 'lop'; a.style.transform = x.style.transform; return x.replaceWith(a); } const c = document.createElement('canvas'); c.width = Math.min(w, 760); c.height = c.width * v.videoHeight / w; c.getContext('2d').drawImage(v, 0, 0, c.width, c.height); c.className = 'lop'; c.style.transform = x.style.transform; x.replaceWith(c); }); k.querySelectorAll('[id]').forEach(x => x.removeAttribute('id')); return k; };
  const L = document.createElement('div'); L.className = 'lat'; L.style.cssText = `left:${doi ? W : 0}px;width:${W}px;height:${H}px`; let cha = L; const D = [];
  for (let i = 0; i < S; i++) {
    const d = document.createElement('div'); d.className = 'dai'; d.style.cssText = `width:${sw + .6}px;height:${H}px;${i ? `left:${sw}px` : ''}`;
    const m1 = document.createElement('div'), m2 = document.createElement('div'); m1.className = 'mat'; m2.className = 'mat sau'; const f = dat(ban_(truoc), -i * sw, 0), g = dat(ban_(sau), -(W - (i + 1) * sw), 1); m1.append(f, document.createElement('u')); m2.append(g, document.createElement('u')); d.append(m1, m2); cha.append(d); cha = d; D.push([d, m1.lastChild, m2.lastChild]);
  }
  sach.replaceChildren(); if (a0 >= 0) sach.append(dat(el[a0], 0, 1)); if (b1 >= 0 && el[b1]) sach.append(dat(el[b1], doi ? W : 0, 0)); sach.append(L); lech(toi);
  return new Promise(xong => { const t0 = performance.now(), T = 900; (function k(n) {
    const u = Math.min(1, (n - t0) / T), e = u < .5 ? 2 * u * u : 1 - (2 - 2 * u) ** 2 / 2, p = xuoi ? e : 1 - e, cong = Math.sin(Math.PI * p) * (xuoi ? 78 : -52) / S; let g = -180 * p;
    D.forEach(([d, x, y], i) => { const r = i ? cong : -180 * p; if (i) g += cong; d.style.transform = `rotateY(${Math.max(-180, r)}deg)`; const s = Math.abs(Math.sin(g * Math.PI / 180)); x.style.opacity = s * .34; y.style.opacity = s * .26; });
    if (u < 1) return requestAnimationFrame(k); dang = 0; hien(toi); xong(); })(t0); });
}
/* hạt bay trong khung đang đọc */
const HAT = { la: [9, '#c9a13a', '#7f9a3c', '#dcc067'], bui: [26, '#ffe9b0', '#fff6d8'], sang: [38, '#ffe28a', '#fff8dc'], lua: [34, '#ff8a2a', '#ffc24a', '#ff5a1f'], mua: [46, '#dcecff', '#a9cdf5'] };
function hat(cv, loai, n) {
  const h = HAT[loai]; if (!h || IT) return; const dpr = Math.min(2, devicePixelRatio), w = cv.clientWidth, H_ = cv.clientHeight; if (!w) return; if (cv.width !== Math.round(w * dpr)) { cv.width = w * dpr; cv.height = H_ * dpr; } const c = cv.getContext('2d'); c.setTransform(dpr, 0, 0, dpr, 0, 0); c.clearRect(0, 0, w, H_); const s = n / 1000, rn = (i, k) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
  for (let i = 0; i < h[0]; i++) {
    const v = .5 + rn(i, 1), m = h[1 + Math.floor(rn(i, 2) * (h.length - 1))]; let x, y; c.fillStyle = m;
    if (loai === 'la') { x = ((rn(i, 3) + s * .035 * v) % 1.2 - .1) * w; y = ((rn(i, 4) + s * .05 * v) % 1.2 - .1) * H_; c.save(); c.translate(x + Math.sin(s * v + i) * 12, y); c.rotate(Math.sin(s * v * 1.4 + i) * 1.3 + i); c.globalAlpha = .9; c.beginPath(); c.ellipse(0, 0, w * .016 * v, w * .0045, 0, 0, 7); c.fill(); c.restore(); continue; }
    if (loai === 'mua') { const q = (rn(i, 4) + s * 1.5 * v) % 1; x = (rn(i, 3) * 1.15 - q * .09) * w; c.globalAlpha = .38; c.fillRect(x, q * 1.1 * H_ - H_ * .06, Math.max(1, w * .0022), H_ * .07 * v); continue; }
    const len = loai === 'bui' ? .012 : loai === 'sang' ? .03 : .11; x = ((rn(i, 3) + Math.sin(s * .4 * v + i) * .03 + (loai === 'lua' ? s * .05 * v : 0)) % 1) * w; const q = (rn(i, 4) + s * len * v) % 1; y = (1 - q) * H_; c.globalAlpha = Math.sin(q * Math.PI) * (loai === 'bui' ? .5 : .85) * (.6 + .4 * Math.sin(s * 3 * v + i * 2)); const r = w * (loai === 'bui' ? .0032 : .0045) * v; c.shadowColor = m; c.shadowBlur = r * 4; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.shadowBlur = 0;
  } c.globalAlpha = 1;
}
const sang = (e, k, t) => { let m = -1; k.w.forEach((w, j) => { if (t >= k.q + w[0] - .03) m = j; }); if (A.paused || m >= 0 && t > k.q + k.w[m][1] + .15) m = -1; e.querySelectorAll('i').forEach((x, j) => x.classList.toggle('s', j === m)); };
/* vẽ theo giờ t */
function ve(ep) {
  const t = A.currentTime, n = performance.now(); $('#tua i').style.width = Math.min(100, t / HET * 100) + '%'; o.tien?.(Math.min(1, t / HET)); if (kieu !== 'truyen') return chieu(t, n); if (!ep && dang) return;
  const [a, b] = cap(cho); for (const i of [a, b]) {
    if (i === 0) { may(el[0].firstChild, { may: [1.02, 1.07, 0, 0] }, (Math.sin(n / 4200) + 1) / 2); khopPhim($('video', el[0])); continue; } if (i < 1 || i > N) continue;
    el[i].querySelectorAll('.kh').forEach((e, j) => {
      const k = R.trang[i - 1][j], t0 = k.t ?? HET, on = cuoi || t >= t0 - .05, dur = (k.e ?? t0 + 9) - t0; e.classList.toggle('cho', !on); may(e, k, Math.max(0, Math.min(1, (t - t0) / dur)) + Math.sin(n / 2600 + j * 2) * .06); khopPhim($('video', e), { t: t0, e: k.e ?? 1e9 }, t); const dangDoc = on && (t < (k.e ?? 1e9) || cuoi);
      const cv = $('canvas', e); cv.style.opacity = dangDoc ? 1 : on ? .6 : 0; if (on) hat(cv, k.hat, n);
      if (k.en) { const bt = $('.bt', e); bt.classList.toggle('an', !(cuoi || t >= k.q - .18)); sang(bt, k, t); }
    });
  }
}
const may = (e, k, u) => { const [z0, z1, mx, my] = k.may, z = 1.01 + (z0 + (z1 - z0) * u - 1) * .6; e.querySelector('.lop').style.transform = `translate(${((mx || 0) * (.5 - u)).toFixed(2)}%,${((my || 0) * (.5 - u)).toFixed(2)}%) scale(${z.toFixed(4)})`; };
// phim câm trong khung chạy theo đúng giờ của tệp tiếng
function khopPhim(v, k, t) {
  if (v.loop) { if (v.paused && !IT) v.play().catch(() => { }); return; } const d = (v.duration || 1) - .05, m = Math.max(0, Math.min(d, t - k.t)), chay = !A.paused && t >= k.t && t < k.e && !IT; if (v.readyState < 1 || v.seeking) return; v.playbackRate = rate;
  if (chay) { if (Math.abs(v.currentTime - m) > .22) v.currentTime = m; if (v.paused && m < d) v.play().catch(() => { }); } else { if (!v.paused) v.pause(); if (Math.abs(v.currentTime - m) > .08) v.currentTime = m; }
}
const trangCua = t => { if (t >= HET - .05) return N; let p = 1; DAU.forEach((d, i) => { if (t >= d - .05) p = i + 1; }); return p; };
function vong() {
  if (tat) return; requestAnimationFrame(vong); ve();
  giuTieng();
  if (!A.paused) { const t = A.currentTime; if (mot && t >= mot) { mot = 0; A.pause(); } else if (!dang && !mot && kieu === 'truyen') { const c = lanCua(trangCua(t + .55)); if (c !== cho && c > cho) lat(cho + 1); } }
  else if (A.ended && cuoi && !dang && kieu === 'truyen' && cho < lanCua(N)) lat(cho + 1);
  G.classList.toggle('chay', !A.paused);
}
// mạng chậm: tranh của khung sắp đọc chưa tới thì giọng đọc đợi một chút (tối đa 6 giây), không đọc trước hình
let giu = 0; const BO = new Set(), quay = on => $('#phat').classList.toggle('doi', !!on);
function giuTieng() {
  const t = A.currentTime, k = KH.find(k => k.e && t >= k.t - .02 && t < k.e), ten = k && (kieu === 'truyen' ? k.tranh : k.rong || k.tranh), thieu = k && !CO.has(ten) && !BO.has(ten);
  if (giu) { if (!thieu || performance.now() - giu > 6000) { giu = 0; quay(0); if (thieu) BO.add(ten); A.play().catch(() => { }); } return; }
  if (!A.paused && !dang && thieu && !mot && t < (k.q ?? k.t + .3)) { giu = performance.now(); quay(1); A.pause(); }
}
async function phat() {
  if (!A.src) { quay(1); await tiengXong; quay(0); if (tat) return; } giu = 0; mot = 0; if (A.ended || A.currentTime >= HET - .1 || kieu === 'truyen' && cho > lanCua(N)) { A.currentTime = 0; if (kieu === 'truyen' && cho) hien(0); } cuoi = 0; A.playbackRate = rate; try { await A.play(); } catch { } if (cho === 0 && kieu === 'truyen') lat(1); }
function den(c) { if (dang || c < 0 || c > lanCuoi()) return; const p = doi ? Math.max(1, 2 * c - 1) : Math.max(1, c), t = c === 0 ? 0 : p > N ? HET : Math.min(DAU[p - 1], HET); if (c === 0) A.pause(); mot = 0; cuoi = t >= HET ? 1 : 0; A.currentTime = t + (t && t < HET ? .01 : 0); lat(c); }
A.onended = () => { cuoi = 1; if (kieu === 'truyen') if (cho < lanCua(N)) lat(lanCua(N)); setTimeout(() => tat || o.xong?.(), 1100); };
$('#phat').onclick = () => giu ? (giu = 0, quay(0)) : A.paused ? phat() : A.pause(); const CCAU = KH.filter(k => k.e), cau = d => { const t = A.currentTime, C = CCAU, i = C.findIndex(k => t < k.e - .05), j = Math.max(0, Math.min(C.length - 1, (i < 0 ? C.length : i) + d)); cuoi = 0; mot = 0; A.currentTime = C[j].t + .01; };
$('#toi').onclick = () => { if (o.xong && (kieu === 'truyen' ? cho >= lanCua(N) : A.currentTime >= CCAU.at(-1).t)) { A.pause(); return o.xong(); } kieu !== 'truyen' ? cau(1) : cho === 0 ? phat() : den(cho + 1); }; $('#lui').onclick = () => kieu !== 'truyen' ? cau(-1) : den(cho - 1);
$('#vi').onclick = e => { const on = e.currentTarget.getAttribute('aria-pressed') !== 'true'; e.currentTarget.setAttribute('aria-pressed', on); G.classList.toggle('khongvi', !on); o.luu?.('sub', on ? 1 : 0); };
const ghiCham = () => $('#cham').textContent = rate === 1 ? '1x' : '0,75x'; $('#cham').onclick = () => { rate = rate === 1 ? .75 : 1; A.playbackRate = rate; ghiCham(); o.luu?.('rate', rate); }; ghiCham(); if (o.vi === 0) { $('#vi').setAttribute('aria-pressed', 'false'); G.classList.add('khongvi'); }
const nghelai = k => { A.currentTime = k.q; A.playbackRate = rate; mot = k.q + k.w.at(-1)[1] + .25; A.play(); }; let x0 = null; sach.onpointerdown = e => { x0 = e.clientX; };
sach.onpointerup = e => {
  const dx = x0 === null ? 0 : e.clientX - x0; x0 = null; if (Math.abs(dx) > 40) return dx < 0 ? $('#toi').click() : den(cho - 1); const q = e.target.closest('.bt'); if (e.target.closest('[data-lai]')) { cuoi = 0; A.currentTime = 0; A.pause(); hien(0); return phat(); } if (cho === 0) return phat();
  if (q && o.tu && e.target.closest('.bt>i')) { A.pause(); return o.tu(e.target.closest('.bt>i').textContent, e.target.closest('.bt>i')); }
  if (q) { const i = +q.closest('.tr').dataset.i, k = R.trang[i - 1][+q.closest('.kh').dataset.j]; return nghelai(k); } A.paused ? phat() : A.pause();
};
nghe(window, 'keydown', e => { const m = e.composedPath()[0]; if (m.closest?.('input,textarea,.sheet')) return; if (e.key === 'ArrowRight') $('#toi').click(); else if (e.key === 'ArrowLeft') $('#lui').click(); else if (e.key === ' ' && !m.closest?.('button,[role=button]')) { e.preventDefault(); $('#phat').click(); } else if (e.key === 'Enter' && m.matches?.('.bt')) { const i = +m.closest('.tr').dataset.i; nghelai(R.trang[i - 1][+m.closest('.kh').dataset.j]); } });
/* xem từng cảnh khổ ngang, chạy cùng tệp tiếng nên đổi kiểu vẫn đúng giây đang xem */
const phim = $('#phim'), mang = $('#mang'), pde = $('#pde'), CHU = { truyen: 'Tự lật trang theo giọng đọc. Chạm bóng thoại để nghe lại.', moi: 'Xem từng cảnh khổ ngang, có phụ đề.' };
const CANH = KH.map(k => { const d = document.createElement('div'), m = k.tranh; d.className = 'canh'; d.innerHTML = lop(k.rong || m) + chu(k, y => (y - 7.8) / .844); mang.append(d); return d; }); let dangChieu = -1, dangCau = null;
function chieu(t, n) {
  let i = KH.findIndex(k => t < (k.e ?? 1e9)); if (cuoi || t >= HET - .05) i = KH.length - 1;
  if (i !== dangChieu) { const C = d => CANH[i + d] && $('video', CANH[i + d]), M = d => C(d) && napAnh(C(d)), F = d => C(d) && napPhim(C(d)); xep([M(0), M(1), F(0), M(2), F(1), M(3), M(4), F(2), M(5), M(6)]); } khopPhim($('video', CANH[i]), { t: KH[i].t ?? HET, e: KH[i].e ?? 1e9 }, t); if (i !== dangChieu) { dangChieu = i; CANH.forEach((c, j) => c.classList.toggle('on', j === i)); } const k = KH[i], t0 = k.t ?? HET; may(CANH[i], { may: k.may.map((z, j) => j < 2 ? 1 + (z - 1) * 1.1 : z || (j === 2 ? (i % 2 ? 1 : -1) : 0)) }, k.e ? Math.max(0, Math.min(1, (t - t0) / (k.e - t0))) : (1 - Math.cos(n / 5000)) / 2); hat($('#bayhat'), k.hat, n);
  const c = !cuoi ? KH.find(k => k.en && t >= k.q - .15 && t < k.e) : null; if (c !== dangCau) { dangCau = c; pde.innerHTML = c ? `<b>${c.en.split(' ').map(w => `<i>${esc(w)}</i>`).join(' ')}</b>${c.vi === c.en ? '' : `<small lang="vi">${esc(c.vi)}</small>`}` : ''; } if (c) sang(pde, c, t);
}
const tenDoi = () => { $('#doi').ariaLabel = $('#doi').title = kieu === 'truyen' ? 'Xem từng cảnh' : 'Xem dạng sách'; }; $('#doi').onclick = () => doi_(kieu === 'truyen' ? 'moi' : 'truyen');
function doi_(k) {
  if (dang || k === kieu) return; kieu = k; G.dataset.kieu = k; o.luu?.('kieu', k); tenDoi(); G.querySelectorAll('#kieu [data-k]').forEach(b => b.setAttribute('aria-selected', b.dataset.k === k)); $('#chu').textContent = CHU[k]; phim.hidden = k === 'truyen'; sach.hidden = k !== 'truyen'; el.forEach(x => x.querySelectorAll('video').forEach(v => v.pause())); dangCau = null; pde.innerHTML = '';
  if (k === 'truyen') { mot = 0; CANH.forEach(c => $('video', c).pause()); bay(); hien(A.currentTime > .05 || !A.paused ? lanCua(trangCua(A.currentTime)) : 0); } ve(1);
}
$('#kieu').onclick = e => { const b = e.target.closest('[data-k]'); if (b) doi_(b.dataset.k); }; $('#chu').textContent = CHU.truyen; phim.onclick = () => A.paused ? phat() : A.pause();
const tua = $('#tua'), keo = e => { const r = tua.getBoundingClientRect(), t = Math.max(0, Math.min(.999, (e.clientX - r.left) / r.width)) * HET; cuoi = 0; mot = 0; A.currentTime = t; if (kieu === 'truyen' && !dang) { const c = lanCua(trangCua(t)); if (c !== cho) hien(c); } }; tua.onpointerdown = e => { tua.setPointerCapture(e.pointerId); keo(e); }; tua.onpointermove = e => e.buttons && keo(e);
// Nơi lưu trữ cho tải từng đoạn thì phát ngay, vừa nghe vừa tải. Nơi không cho thì tải trọn tệp rồi mới phát, để còn tua được
const tieng = o.tieng || U(R.tieng), tiengXong = (async () => { const r = await fetch(tieng, { headers: { Range: 'bytes=0-1' } }).catch(() => null); if (tat) return; if (!r || r.status === 206) { A.src = tieng; return; } const b = r.ok ? await r.blob().catch(() => null) : null; if (!tat) A.src = b && b.size > 100 ? URL.createObjectURL(b) : tieng; })();
const ro = new ResizeObserver(() => { if (!dang && kieu === 'truyen') bay(); }); ro.observe(ban); G.dataset.kieu = kieu; tenDoi(); if (kieu === 'truyen') bay(); else { const k = kieu; kieu = ''; doi_(k); } vong();
return window.truyen = { A, R, goc: G, doi: doi_, lat, den, hien, get cho() { return cho; }, tat() { tat = 1; A.onended = null; A.pause(); rut.forEach(f => f()); ro.disconnect(); if (A.src.startsWith('blob:')) URL.revokeObjectURL(A.src); A.removeAttribute('src'); Object.values(KHO).forEach(p => p.then(x => URL.revokeObjectURL(x)).catch(() => { })); } };
}
