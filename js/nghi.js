// Giờ học của em: đếm phút học, giới hạn mỗi ngày, giờ nghỉ, màn nghỉ và tấm "Giờ học" mở từ Cài đặt.
import { $, $$, ic, me, store, sfx, sheet } from './ui.js';

const DEF = { max: 0, quiet: { on: false, from: '20:30', to: '06:00' } }; // max: số phút học mỗi ngày, 0 là không giới hạn
export const limits = () => { const l = store.get('limits', {}); return { ...DEF, ...l, quiet: { ...DEF.quiet, ...l.quiet } }; };
export const muc = (L = limits()) => L.max ? `${L.max} phút mỗi ngày` : 'Không giới hạn';

// ---- ba hàm cho khung bài học (js/app.js): tick đếm phút học, rest cho biết khi nào cần nghỉ, nap vẽ màn nghỉ
const iso = (d = new Date()) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`, mins = s => { const [a, b] = s.split(':'); return a * 60 + +b; }, hm = m => { m = (m + 1440) % 1440; return `${String(m / 60 | 0).padStart(2, '0')}:${String(m % 60).padStart(2, '0')}`; };
export function tick(min = 1) { const M = store.get('minutes', {}), k = iso(); M[k] = +((M[k] || 0) + min).toFixed(2); return store.set('minutes', M)[k]; }
export function rest(now = new Date()) {
  if (me.role === 'teacher') return null;
  const L = limits(), used = store.get('minutes', {})[iso(now)] || 0, t = now.getHours() * 60 + now.getMinutes(), a = mins(L.quiet.from), b = mins(L.quiet.to);
  if (L.quiet.on && (a < b ? t >= a && t < b : t >= a || t < b)) return { why: 'quiet', title: 'Quy đi ngủ rồi', text: `Em nghỉ nhé. Từ ${L.quiet.to} em học tiếp nhé.` };
  if (L.max && used >= L.max) return { why: 'max', title: 'Hôm nay đủ rồi', text: `Em đã học ${Math.round(used)} phút. Mai em học tiếp nhé.` }; return null;
}
export async function nap(setView, T3, stop) {
  const q = stop.why === 'quiet', bg = q ? '#2c2453' : '#ffc02e', e = await setView(`<div class="nap ${q ? 'night' : ''}" style="--b:${bg}"><div class="p3d"></div>${q ? '<div class="zz" aria-hidden="true"><b>z</b><b>z</b><b>z</b></div>' : ''}<div class="ntx"><h1>${stop.title}</h1><p>${stop.text}</p><a class="btn big paper" href="#home">Hành trình</a></div></div>`, 'nap-scr');
  if (!T3.init()) return; T3.mount($('.p3d', e)); T3.S.run(); const A = (await T3.show('quy', { spin: false, bg, act: q ? 'sit' : 'wave', cam: innerWidth > innerHeight ? [-.95, .85, 3.9, -.95, .62, 0, 27] : [0, 1.0, 4.1, 0, .62, 0, 21] }))?.userData.actor;
  if (!q || !A) return; if (e.isConnected) { A.face('shut', 'tiny'); A.look.set(.1, .26); addEventListener('hashchange', () => { A.face('open', 'smile'); A.look.set(0, 0); }, { once: true }); }
}

// ---- tấm "Giờ học": chọn là lưu ngay
export const congTac = (k, on, nhan) => `<button class="sw" role="switch" data-sw="${k}" aria-checked="${!!on}" aria-label="${nhan}"><i></i></button>`;
const gio = (k, nhan) => `<div class="g-hang"><span>${nhan}</span><div class="tm"><button data-st="${k},-1" aria-label="Lùi 30 phút">${ic('back')}</button><b data-tv="${k}"></b><button data-st="${k},1" aria-label="Tiến 30 phút">${ic('next')}</button></div></div>`;
const dai = n => n < 60 ? '30\xa0phút' : `${n / 60 | 0}\xa0tiếng${n % 60 ? '\xa0rưỡi' : ''}`;
export function gioHoc(onclose) {
  const L = limits(), s = sheet(`<h2>Giờ học</h2>
    <section><h3>Thời gian học mỗi ngày</h3><div class="picks">${[15, 20, 30, 45, 0].map(v => `<button data-v="${v}">${v ? `${v} phút` : 'Không giới hạn'}</button>`).join('')}</div><p class="muted" data-du></p></section>
    <section><div class="c-hang"><h3>Giờ nghỉ</h3>${congTac('quiet', L.quiet.on, 'Giờ nghỉ')}</div><div class="g-gio">${gio('from', 'Từ')}${gio('to', 'Đến')}</div><p class="muted" data-qt></p></section>
    <div class="c-xong"><button class="btn jade wide" data-x>Xong</button></div>`, { onclose }), e = s.el; e.classList.add('cai-dat');
  const ve = () => {
    const q = L.quiet; $$('[data-v]', e).forEach(b => { const on = +b.dataset.v === L.max; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    $('[data-du]', e).textContent = L.max ? `Học đủ ${L.max} phút, em phải chờ đến hôm sau mới mở được bài học.` : ''; $('[data-du]', e).hidden = !L.max;
    $('[data-sw]', e).setAttribute('aria-checked', q.on); $('.g-gio', e).hidden = !q.on; $('[data-tv=from]', e).textContent = q.from; $('[data-tv=to]', e).textContent = q.to;
    $('[data-qt]', e).textContent = q.on ? `Trong ${dai((mins(q.to) - mins(q.from) + 1440) % 1440)} nghỉ này, em không mở được bài học.` : 'Bật giờ nghỉ để em không mở được bài học vào giờ ngủ.';
  }, luu = () => { store.set('limits', L); ve(); };
  $$('[data-v]', e).forEach(b => b.onclick = () => { sfx('tap'); L.max = +b.dataset.v; luu(); });
  $('[data-sw]', e).onclick = () => { L.quiet.on = !L.quiet.on; sfx('tap'); luu(); };
  $$('[data-st]', e).forEach(b => b.onclick = () => { const [k, d] = b.dataset.st.split(','), kia = L.quiet[k === 'from' ? 'to' : 'from']; let v = mins(L.quiet[k]) + 30 * d; if (hm(v) === kia) v += 30 * d; L.quiet[k] = hm(v); sfx('tap'); luu(); }); ve();
}
