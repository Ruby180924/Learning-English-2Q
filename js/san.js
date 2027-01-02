// Sân đấu bằng tranh nhiều lớp: trời, núi trồi lên theo điểm, vòng mây, đồng ruộng, bãi cỏ gần người xem. Lớp tranh do tools/sach/san.py tách ra từ tranh "mountain".
import { $, url } from './ui.js';
import { nguoi } from './nguoi.js';
const W0 = 1536, H0 = 1024, DX = 809, DY = 26, CHIM = 372; // bức tranh gốc, đỉnh núi, núi chìm sâu nhất bao nhiêu
const ngang = () => innerWidth / innerHeight > 1, ep = (v, a, b) => Math.min(b, Math.max(a, v));
const A = n => url(`img/sach/san/${n}.webp`);
// mỗi cảnh: máy nhìn vào điểm (x, y) của tranh, điểm ấy nằm ở (sx, sy) màn hình, phóng z; day: bãi cỏ cao hơn đáy màn hình bao nhiêu phần; cao: chiều cao nhân vật theo phần màn hình
const CANH = {
  leo: () => ({ theo: 1, sx: .5, sy: ngang() ? .40 : .36, z: 1.08, co: 0, cao: ngang() ? .28 : .2 }),
  dinh: () => ({ theo: 1, sx: ngang() ? .70 : .5, sy: ngang() ? .62 : .36, z: 1.25, co: 0, cao: ngang() ? .40 : .24 }),
  nui: () => ({ y: DY, sx: .5, sy: ngang() ? .34 : .31, z: 1, co: 1, cao: ngang() ? .25 : .17, day: ngang() ? .02 : .06 }),
  buc: () => ({ y: DY, sx: .5, sy: ngang() ? .30 : .30, z: 1, co: 1, cao: ngang() ? .33 : .23, day: ngang() ? .02 : .05 }),
  cho: () => ({ y: DY, sx: ngang() ? .66 : .5, sy: ngang() ? .24 : .13, z: 1, co: 1, cao: ngang() ? .33 : .108, day: ngang() ? .02 : .70 }),
  vao: () => ({ y: DY, sx: ngang() ? .36 : .5, sy: ngang() ? .24 : .16, z: 1, co: 1, cao: ngang() ? .52 : .30, day: ngang() ? .02 : .40 }),
};
export function san() {
  let e, W = 0, H = 0, raf = 0, last = 0, C = null, c = null, k = 0, kTo = 0; const L = new Map(); let day = null; // day: bãi cỏ đặt theo bố cục thật của màn (điểm ảnh tính từ đáy)
  const dung = () => {
    if (e) return; e = document.createElement('div'); e.className = 'san';
    e.innerHTML = `<div class="san-tg" aria-hidden="true"><i class="san-tr"></i><i class="san-tr2"></i><div class="san-nui"><img src="${A('nui')}" alt=""></div><img class="san-may" src="${A('may')}" alt=""><img class="san-may m2" src="${A('may')}" alt=""><img class="san-dong" src="${A('dong')}" alt=""><div class="san-dinh"></div></div><div class="san-co" aria-hidden="true"><img src="${A('co')}" alt=""><img class="g" src="${A('co')}" alt=""></div><div class="san-ng"></div><div class="san-fx" aria-hidden="true"></div>`;
    e.style.setProperty('--tr', `url(${A('troi')})`);
  };
  const ve = () => { // đặt các lớp theo máy nhìn c và độ cao núi k
    const s = Math.max(W / W0, H / H0) * c.z, dy = (1 - k) * CHIM, y = c.theo ? DY + dy - 30 : c.y, x = ep(c.sx * W - DX * s, W - W0 * s, 0), t = Math.max(c.sy * H - y * s, H - H0 * s), g = e.firstChild;
    g.style.transform = `translate3d(${x}px,${t}px,0) scale(${s})`; for (const q of [e.querySelector('.san-nui'), e.querySelector('.san-dinh')]) q.style.transform = `translate3d(0,${dy}px,0)`; e.style.setProperty('--s', s);
    const b = e.querySelector('.san-co'); b.style.transform = `translate3d(0,${(1 - c.co) * 60 - (c.day || 0) * 100}%,0)`; b.style.opacity = c.co; e.style.setProperty('--cao', c.cao * H + 'px'); e.style.setProperty('--day', (c.day || 0) * H + 'px');
  };
  const nhip = n => {
    raf = 0; if (!e?.isConnected || !C) return; const dt = Math.min(.05, (n - last) / 1000 || .016); last = n; if (e.clientWidth !== W || e.clientHeight !== H) { W = e.clientWidth; H = e.clientHeight; } const to = { ...C(), ...(day != null && { day: day / H }) }, m = 1 - Math.exp(-dt * 2.8); c ||= { ...to }; let d = Math.abs(kTo - k);
    k += Math.sign(kTo - k) * Math.min(d, dt * Math.max(.06, d * 1.25)); e.classList.toggle('dang', kTo - k > .0015); for (const i of ['sx', 'sy', 'z', 'co', 'cao', 'day', 'y']) { const u = to[i] ?? (i === 'y' ? DY : 0), v = c[i] ?? u; c[i] = Math.abs(u - v) < .0008 ? u : v + (u - v) * m; if (c[i] !== u) d = 1; } c.theo = to.theo; ve(); if (d > .0008) chay();
  }, chay = () => { raf ||= requestAnimationFrame(nhip); }, lai = () => { c = null; chay(); };
  const D = {
    on: false, L, get el() { return e; },
    /** mở sân ở cảnh `ten`; snap: nhảy thẳng tới, không lia máy */
    enter(ten, snap, d = null) { day = d; dung(); if (!e.isConnected) { $('#app').prepend(e); addEventListener('resize', lai); snap = true; } D.on = true; D.cam(ten, snap); return true; },
    cam(ten, snap) { C = CANH[ten] || CANH.nui; e.dataset.c = ten; if (snap) c = null; last = performance.now(); W = 0; if (snap) nhip(last); else chay(); },
    lift(v, snap) { kTo = ep(v, 0, 1); if (snap) k = kTo; if (e?.isConnected) snap && C ? nhip(performance.now()) : chay(); },
    /** thêm nhân vật. o: { dinh: đứng trên đỉnh núi, buc: 0|1|2 bục trống đồng, x: phần trăm bề ngang, lui: lùi sau bao nhiêu phần, s: tỉ lệ, act, giay: làm mấy giây rồi đứng lại, lab: nhãn tên, pop } */
    async add(id, who, o = {}) {
      if (!D.on || L.has(id)) return L.get(id); const N = nguoi(who, o.act || 'idle'), a = { A: N, lab: o.lab, spot: o.spot }; L.set(id, a); N.el.classList.toggle('nv-pop', o.pop !== false); N.el.style.setProperty('--sc', o.s || 1);
      if (o.dinh) $('.san-dinh', e).append(N.el); else { const b = document.createElement('div'); b.className = 'san-o' + (o.buc == null ? '' : ' buc b' + o.buc); b.style.cssText = `left:${o.x ?? 50}%;--lui:${o.lui || 0};z-index:${100 - Math.round((o.lui || 0) * 100)}`; if (o.buc != null) b.innerHTML = `<img class="san-tg-d" src="${A('trong')}" alt="">`; b.append(N.el); if (o.lab) b.append(o.lab); $('.san-ng', e).append(b); a.o = b; }
      await N.san; if (o.giay) N.action(o.act, o.giay); return a;
    },
    drop(id) { const a = L.get(id); if (!a) return; L.delete(id); a.A.tat(); a.lab?.remove(); a.o?.remove(); }, empty() { [...L.keys()].forEach(D.drop); },
    act(id, v, s) { L.get(id)?.A.action(v, s); }, all(v, s) { L.forEach(a => a.A.action(v, s)); },
    /** pháo hoa giấy ở (x, y) phần trăm màn hình */
    burst(x = 50, y = 40, n = 22, mau = ['#ffe07a', '#ff8fae', '#fffdf6', '#9be3ff']) { const f = e && $('.san-fx', e); if (!f || !D.on) return; for (let i = 0; i < n; i++) { const b = document.createElement('b'), g = Math.random() * 6.28, r = 60 + Math.random() * 150; b.style.cssText = `left:${x}%;top:${y}%;--x:${(Math.cos(g) * r).toFixed()}px;--y:${(Math.sin(g) * r * .8 - 60).toFixed()}px;--r:${Math.random() * 720 | 0}deg;--m:${[mau].flat()[i % [mau].flat().length]};animation-duration:${(.9 + Math.random() * .7).toFixed(2)}s`; f.append(b); setTimeout(() => b.remove(), 1700); } },
    off() { D.empty(); D.on = false; cancelAnimationFrame(raf); raf = 0; removeEventListener('resize', lai); e?.remove(); }
  }; return D;
}
