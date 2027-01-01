// Bộ câu hỏi dùng chung cho mọi bước: ask() hỏi một câu, runSet() chạy cả nhóm rồi ôn lại câu sai.
// Sai lần đầu thì Quy gợi ý, sai lần hai thì hiện đáp án kèm lời giải.
import { $, $$, h, ic, esc, sfx, sayWord, sayX, sayBeat, shuffle, norm, wait, still, artOf, dict } from '../ui.js';
import { T3 } from '../three3d.js';
import { song, vai } from '../tranh-song.js';
import { coTranh, tranhTu } from '../tranh-bai.js';
export const calm = () => matchMedia('(prefers-reduced-motion:reduce)').matches;
const VN = /[ăâđêôơưàáạảãằắặẳẵầấậẩẫèéẹẻẽềếệểễìíịỉĩòóọỏõồốộổỗờớợởỡùúụủũừứựửữỳýỵỷỹ]/i, lang = t => VN.test(t) ? 'vi' : 'en';
export const pick = a => a[Math.random() * a.length | 0];
const YES = ['Đúng rồi!', 'Chính xác!', 'Giỏi lắm!', 'Chuẩn rồi!'];

// ---- khung vẽ 3D: cất đi trước khi thay nội dung, nếu không khung vẽ sẽ mất theo
const cv = () => document.getElementById('stage3d');
export function park() { const c = cv(); if (!c) return; document.getElementById('app').prepend(c); c.style.display = 'none'; T3.S?.stop(); T3.mode = ''; }
export function put(host, ...kids) { if (host.contains(cv())) park(); host.replaceChildren(...kids); }
export function stage3d(el) { if (!T3.init()) return false; T3.mount(el); T3.S.run(); return true; }
// đặt nhân vật vào bối cảnh trong phim (village, forge, peak, field) thay cho bục trưng bày; em thoát giữa chừng thì thôi, không đè lên bản đồ
export async function world(name, ctx) { if (!T3.init()) return false; T3.clear(); await T3.S.load(name); if (ctx && !ctx.alive) return false; await T3.S.use(name); if (ctx && !ctx.alive) return false; T3.mode = 'show'; return true; }
// máy quay tự lùi cho vừa khung: h, w = khoảng cần thấy, y = tâm nhìn, up = máy cao hơn tâm bao nhiêu
export function camOf(el, { h = 1.4, w = 1.3, y = .56, up = .32, x = 0, f = 17 } = {}) { const c = [x, y + up, 4, x, y, 0, 30], m = Math.tan(f * Math.PI / 180), fit = () => { const a = (el.clientWidth || 1) / (el.clientHeight || 1); c[2] = Math.max(h / 2 / m, w / 2 / (m * a)); c[6] = 2 * Math.atan(m / (a >= 1.45 ? 1 : Math.min(1.45 / a, 2.1))) * 180 / Math.PI; }; fit(); new ResizeObserver(fit).observe(el); return c; }
export const SIZE = { giongkid: { h: 1.32, w: 1.25, y: .5 }, baby: { h: 1.0, w: 1.05, y: .38 }, giong: { h: 1.75, w: 1.5, y: .74 }, quy: { h: 1.25, w: 1.3, y: .47 }, horse: { h: 1.55, w: 1.75, y: .6 }, sontinh: { h: 1.75, w: 1.5, y: .74 }, thuytinh: { h: 1.8, w: 1.5, y: .76 }, minuong: { h: 1.65, w: 1.35, y: .66 }, elephant: { h: 1.65, w: 1.95, y: .6 }, horse9: { h: 1.55, w: 1.75, y: .6 }, rooster: { h: 1.45, w: 1.45, y: .54 }, hero: { h: 1.4, w: 1.3, y: .54 }, rod: { h: 1.35, w: 1.3, y: .6 } };
// Bạn đồng hành 3D: đứng cạnh câu hỏi, vui khi đúng, nghĩ cùng khi sai
export async function buddy(el, who = 'quy', o = {}) {
  if (coTranh(dict.ep)) { let t = 0; const T = await song(el, 'qu'), A = vai(T), act = (a, ms = 1800) => { A.action(a); clearTimeout(t); t = setTimeout(() => A.action('idle'), ms); }; return { A, act, ok() { act('cheer', 2200); }, no() { act('think', 2600); } }; }
  if (!stage3d(el)) { el.classList.add('flat'); return { ok() { }, no() { }, act() { } }; }
  const g = await T3.show(who, { spin: false, cam: camOf(el, SIZE[who] || {}), ...(T3.mode === 'show' ? {} : { bg: '#ffc02e', bg2: '#ffe08a' }), ...o }), A = g?.userData.actor; let t = 0; if (!A) return { ok() { }, no() { }, act() { } };
  const back = (ms, f) => { clearTimeout(t); t = setTimeout(f, ms); };
  return { A, g, act(a, ms = 1800) { A.action(a, { restart: 1 }); back(ms, () => A.action(o.act || 'idle')); }, ok() { this.act(pick(['cheer', 'jump', 'clap']), 2200); }, no() { this.act('think', 2600); } };
}

// ---- hiệu ứng nhỏ
const STAR = ['#ffc02e', '#fffdf6', '#ff8fae', '#8fdc6a'];
export function burst(x, y, n = 14, cs = STAR, far = 90) { if (calm()) return; const w = h('<div class="dz-burst" aria-hidden="true"></div>'); document.body.append(w); for (let i = 0; i < n; i++) { const s = document.createElement('i'), a = i / n * 6.28 + Math.random() * .5, r = far * (.45 + Math.random() * .75), k = 9 + Math.random() * 15; s.style.cssText = `left:${x - k / 2}px;top:${y - k / 2}px;width:${k}px;height:${k}px;background:${cs[i % cs.length]}`; w.append(s); s.animate([{ transform: 'scale(.2)', opacity: 1 }, { transform: `translate(${Math.cos(a) * r}px,${Math.sin(a) * r}px) scale(1) rotate(${r}deg)`, opacity: 1, offset: .55 }, { transform: `translate(${Math.cos(a) * r * 1.12}px,${Math.sin(a) * r * 1.12 + 34}px) scale(.1) rotate(${r * 2}deg)`, opacity: 0 }], { duration: 620 + Math.random() * 320, easing: 'cubic-bezier(.15,.7,.4,1)', fill: 'both' }); } setTimeout(() => w.remove(), 1000); }
export const burstAt = (el, n, cs, far) => { const r = el.getBoundingClientRect(); burst(r.left + r.width / 2, r.top + r.height / 2, n, cs, far); };
// dời chỗ mượt: nhớ vị trí cũ, đổi, rồi chạy từ chỗ cũ tới chỗ mới
export function flip(list, fn, from) { const a = list.map(e => [e, from?.get(e) || e.getBoundingClientRect()]); fn(); if (calm()) return; for (const [e, r] of a) { const q = e.getBoundingClientRect(), x = r.left - q.left, y = r.top - q.top; if (!q.width || !r.width || Math.abs(x) + Math.abs(y) < 1) continue; e.animate([{ transform: `translate(${x}px,${y}px)`, zIndex: 9 }, { transform: 'none', zIndex: 9 }], { duration: 270, easing: 'cubic-bezier(.2,1.25,.4,1)' }); } }
// một bản sao bay vòng cung tới chỗ mới
export function fly(el, to, o = {}) { if (calm()) return Promise.resolve(); const a = el.getBoundingClientRect(), b = to.getBoundingClientRect(), c = el.cloneNode(true), ms = o.ms || 430, x = b.left + b.width / 2 - a.left - a.width / 2, y = b.top + b.height / 2 - a.top - a.height / 2; c.classList.add('dz-fly'); c.style.cssText += `;left:${a.left}px;top:${a.top}px;width:${a.width}px;height:${a.height}px`; document.body.append(c); c.animate([{ transform: 'none' }, { transform: `translate(${x * .55}px,${y * .55 - (o.arc ?? 46)}px) scale(${o.mid || 1.14}) rotate(-5deg)`, offset: .55 }, { transform: `translate(${x}px,${y}px) scale(${o.k || .92})` }], { duration: ms, easing: 'cubic-bezier(.45,.05,.35,1)', fill: 'both' }); return wait(ms).then(() => c.remove()); }
// chạm hoặc kéo một thẻ
export function grab(el, { tap, drop, over, can = () => true }) {
  let d = null, skip = 0; el.classList.add('grab');
  el.addEventListener('pointerdown', e => { if (e.button || !can()) return; d = { x: e.clientX, y: e.clientY }; try { el.setPointerCapture(e.pointerId); } catch { } });
  el.addEventListener('pointermove', e => { if (!d) return; const x = e.clientX - d.x, y = e.clientY - d.y; if (!d.m) { if (Math.hypot(x, y) < 8) return; d.m = 1; el.classList.add('lift'); } el.style.transform = `translate(${x}px,${y}px) rotate(${Math.max(-9, Math.min(9, x * .05))}deg) scale(1.08)`; over?.(e.clientX, e.clientY); });
  const end = e => { if (!d) return; const m = d.m; d = null; el.classList.remove('lift'); if (!m) return; const r = el.getBoundingClientRect(); el.style.transform = ''; skip = 1; setTimeout(() => skip = 0, 30); over?.(null); e.type === 'pointerup' ? drop?.(e.clientX, e.clientY, r) : drop?.(-999, -999, r); };
  el.addEventListener('pointerup', end); el.addEventListener('pointercancel', end); el.addEventListener('click', () => { if (!skip && can()) tap?.(); });
}
// câu sáng dần theo giọng đọc; thời điểm mỗi từ ước theo độ dài từ và dấu câu
export function aloud(els, text, len, o = {}) {
  const W = text.split(/\s+/), g = W.map(w => 1.1 + w.replace(/\W/g, '').length * .42 + (/[.!?]["”]?$/.test(w) ? 2.7 : /[,;:]$/.test(w) ? 1.5 : 0)), S = g.reduce((a, b) => a + b, 0) - 1.6; let c = 0, on = -1, raf = 0; const at = g.map(x => { const v = c / S * len; c += x; return v; }), t0 = performance.now(), stop = () => { cancelAnimationFrame(raf); els.forEach(e => e?.classList.remove('lit', 'read')); };
  const f = n => { const t = (n - t0) / 1000; if (t > len + .15) { stop(); o.end?.(); return; } let i = -1; while (i + 1 < at.length && at[i + 1] <= t + .03) i++; if (i !== on) { els.forEach((e, j) => { e?.classList.toggle('lit', j === i); e?.classList.toggle('read', j < i); }); on = i; o.word?.(i); } raf = requestAnimationFrame(f); }; raf = requestAnimationFrame(f); return stop;
}
export const lenOf = (id, t = '') => dict.x[id]?.[1] || .5 + t.split(/\s+/).length * .38;
export const warm = () => { const k = Object.keys(dict.x)[0]; if (k) sayX(k, '', { vol: 0, fx: 1 }).catch(() => { }); }; // nạp sẵn tệp tiếng để bấm là nghe ngay

// ---- lời gợi ý của Quy ở chân trang
export function hint(ctx, html) { let b = $('.dz-hint', ctx.foot); if (!b) { b = h('<div class="dz-hint" role="status"><span class="dz-quy" aria-hidden="true"></span><p></p></div>'); ctx.foot.prepend(b); } $('p', b).innerHTML = html; b.style.visibility = ''; b.style.animation = 'none'; void b.offsetWidth; b.style.animation = ''; }
export const quyBg = () => `url("${artOf('quy')}")`;
document.documentElement.style.setProperty('--quy', quyBg());
const keys = (q, f) => { const k = e => { if (e.target.closest?.('input,textarea,.sheet') || e.metaKey || e.ctrlKey || e.altKey) return; f(e); }, off = () => removeEventListener('keydown', k); addEventListener('keydown', k); q.ctx.onleave(off); return off; };

const KIND = { mc, hear, build, spell, pic, tf };
/** Hỏi một câu. o: { again, on: {ok(it, first), no(it, lần)}, tip(it) => lời gợi ý riêng, show(m) => hiện vật 3D ở chỗ khác } */
export async function ask(ctx, it, host, o = {}) {
  ctx.clear(); const box = h(`<div class="dq k-${esc(it.k)}">${o.again ? `<span class="dq-re">${ic('replay')}Ôn lại</span>` : ''}</div>`); put(host, box);
  const q = {
    ctx, it, box, o, tries: 0, add: s => { const t = document.createElement('template'); t.innerHTML = s; box.append(t.content); },
    miss(t) { q.tries++; o.on?.no?.(it, q.tries); if (q.tries > 1) return false; sfx('no'); hint(ctx, o.tip?.(it) || t); return true; },
    async right(title, why = it.why) { o.on?.ok?.(it, !q.tries); await ctx.verdict(true, title || pick(YES), why ? esc(why) : ''); return { ok: true, first: !q.tries }; },
    async tell(title, why = it.why) { await ctx.verdict(false, title, why ? esc(why) : ''); return { ok: false, first: false }; },
  };
  return await (KIND[it.k] || mc)(q);
}
/** Chạy cả nhóm. o: như ask, thêm { host, from, to, next(it, i, again) }. Trả số câu đúng ngay lần đầu. */
export async function runSet(ctx, items, o = {}) {
  const host = o.host || ctx.el, a = o.from ?? 0, b = o.to ?? 1, redo = []; let first = 0, done = 0, bar = a; const step = () => { done++; bar = Math.max(bar, a + (b - a) * done / (items.length + redo.length)); ctx.bar(bar); };
  for (const [i, it] of items.entries()) { o.next?.(it, i, false); const r = await ask(ctx, it, host, o); if (!ctx.alive) return first; if (r.first) first++; else redo.push(it); step(); }
  for (const [i, it] of redo.entries()) { o.next?.(it, items.length + i, true); await ask(ctx, it, host, { ...o, again: true }); if (!ctx.alive) return first; step(); }
  return first;
}

// ---- chọn một đáp án
const choices = (list, o = {}) => { const m = Math.max(...list.map(x => x.t.length)), cls = m <= 12 && list.length <= 3 ? 'short' : m <= 22 ? 'mid' : 'long'; return `<div class="dq-os ${cls}" data-n="${list.length}">${list.map((x, i) => `<button class="dq-o" data-i="${i}"><kbd aria-hidden="true">${i + 1}</kbd><span lang="${lang(x.t)}">${esc(x.t)}</span></button>`).join('')}</div>`; };
const mixOpts = it => { const L = it.o.map((t, i) => ({ t, ok: i === it.a })); return L.length > 2 ? shuffle(L) : L; };
function choose(q, L, wrongTip, onright) { // dùng chung cho mc, hear, pic, tf
  const B = $$('[data-i]', q.box); return new Promise(res => {
    const go = async i => { const b = B[i]; if (!b || b.disabled) return; if (L[i].ok) { off(); B.forEach(x => { x.disabled = true; if (x !== b) x.classList.add('gone'); }); b.classList.add('ok'); burstAt(b, 14); res(await onright(b, true)); } else { b.disabled = true; b.classList.add('no', 'shake'); if (!q.miss(wrongTip(L[i]))) { off(); const g = B[L.findIndex(x => x.ok)]; B.forEach(x => { x.disabled = true; if (x !== g && x !== b) x.classList.add('gone'); }); g.classList.add('ok', 'tell'); res(await onright(g, false)); } } };
    const off = keys(q, e => { const n = +e.key; if (n >= 1 && n <= B.length) go(n - 1); }); B.forEach((b, i) => b.onclick = () => go(i));
  });
}
async function mc(q) {
  const { it, ctx } = q, gap = /_{2,}/.test(it.q), late = ctx.teen && gap && it.vi, L = mixOpts(it), ans = it.o[it.a], T = esc(it.q).replace(/^(&#34;.+?[.!?]&#34;) /, '$1<br>').replace(/ (gì|nào|đâu|không)\?$/, '&nbsp;$1?').replace(/_{2,}(?:\s*([.,!?]+))?/, (_, p) => `<span class="nb"><span class="dq-gap"><i></i></span>${p || ''}</span>`);
  q.add(`<h2 class="dq-t" lang="${lang(it.q)}">${T}</h2>${it.vi ? `<p class="dq-vi" ${late ? 'hidden' : ''}>${esc(it.vi)}</p>` : ''}${choices(L)}`); const vi = $('.dq-vi', q.box), G = $('.dq-gap', q.box);
  const cut = (it.why || '').split(':')[0].replace(/\.$/, ''), clue = cut.length > 12 && !new RegExp(`\\b${norm(ans).replace(/[^a-z ]/g, '.')}\\b`).test(norm(cut)) ? esc(cut) + '.' : L.length === 2 && it.why ? esc(it.why) : late ? 'Xem nghĩa tiếng Việt ở dưới câu nhé.' : vi ? 'Gần đúng rồi. Xem lại dòng tiếng Việt nhé.' : 'Gần đúng rồi. Bạn đọc lại câu hỏi.';
  return choose(q, L, () => { if (vi) { vi.hidden = false; vi.classList.add('wink'); } return clue; }, async (b, ok) => { if (G) { await fly($('span', b), G); G.classList.add('full', ok ? 'good' : 'tell'); G.innerHTML = `<b>${esc(ans)}</b>`; if (ok) burstAt(G, 10); } if (!ctx.alive) return { ok, first: false }; if (lang(ans) === 'en' && ans.split(' ').length < 3) sayWord(ans).catch(() => { }); else if (ok) ctx.praise('ok')?.catch?.(() => { }); return ok ? q.right('', it.why || (late ? it.vi : '')) : q.tell(`Đáp án: ${esc(ans)}`, it.why || it.vi); });
}
const EAR = `<div class="dq-ear"><button class="big-ear" data-s aria-label="Nghe">${ic('sound')}<i></i><i></i></button><button class="btn paper round sm" data-l aria-label="Nghe chậm">${ic('slow')}</button></div>`;
function ears(q, play) { const b = $('[data-s]', q.box); let n = 0; const go = r => { const k = ++n; b.classList.add('on'); Promise.resolve(play(r)).catch(() => { }).then(() => k === n && b.classList.remove('on')); }; b.onclick = () => go(1); $('[data-l]', q.box).onclick = () => go(.78); go(1); return go; }
async function hear(q) {
  const { it, ctx } = q, L = mixOpts(it), vn = lang(it.o.join(' ')) === 'vi'; q.add(`<h2 class="dq-t sm">${vn ? 'Nghe rồi chọn nghĩa đúng' : 'Bạn nghe được câu nào?'}</h2>${EAR}<p class="dq-vi" lang="en" hidden>${esc(it.t)}</p>${choices(L)}`); const say = ears(q, r => sayX(it.x, it.t, { rate: r }));
  return choose(q, L, () => { say(.78); if (vn) $('.dq-vi', q.box).hidden = false; return vn ? 'Đọc câu tiếng Anh rồi nghe lại nhé.' : 'Quy đọc chậm lại. Bạn nghe từng từ.'; }, async (b, ok) => { say(1); return ok ? q.right(`<span lang="en">${esc(it.t)}</span>`, it.why || (vn ? it.o[it.a] : '')) : q.tell(`<span lang="en">${esc(it.t)}</span>`, it.why || it.o[it.a]); });
}
async function pic(q) {
  const { it, ctx } = q, b = ctx.beats[it.b], L = shuffle(it.o).map(i => ({ i, ok: i === it.b })); q.add(`<h2 class="dq-t sm">Nghe rồi chọn đúng tranh</h2>${EAR}<p class="dq-vi" lang="en" hidden>${esc(b.en)}</p><div class="dq-pics">${L.map((x, i) => `<button class="dq-p" data-i="${i}" aria-label="Tranh ${i + 1}"><img src="${still(x.i, ctx.epId, ctx.lv)}" alt=""><kbd aria-hidden="true">${i + 1}</kbd></button>`).join('')}</div>`); const say = ears(q, r => sayBeat(b, ctx.lv, { rate: r }));
  return choose(q, L, () => { say(.82); $('.dq-vi', q.box).hidden = false; return 'Đọc câu ở trên rồi nghe lại nhé.'; }, (x, ok) => ok ? q.right(`<span lang="en">${esc(b.en)}</span>`, b.vi) : q.tell(`<span lang="en">${esc(b.en)}</span>`, b.vi));
}
async function tf(q) {
  const { it, ctx } = q, L = [{ t: 'True', ok: it.a === true }, { t: 'False', ok: it.a === false }]; q.add(`<h2 class="dq-t sm">Câu này đúng hay sai?</h2>${EAR}<p class="dq-say" lang="en">${esc(it.t)}</p>${it.vi ? `<p class="dq-vi" hidden>${esc(it.vi)}</p>` : ''}<div class="dq-tf"><button data-i="0" class="yes">${ic('check')}<b lang="en">True</b><small>Đúng</small></button><button data-i="1" class="nay">${ic('x')}<b lang="en">False</b><small>Sai</small></button></div>`); const v = $('.dq-vi', q.box); ears(q, r => sayX(it.x, it.t, { rate: r }));
  return choose(q, L, () => { if (v) v.hidden = false; return 'Nhớ lại trong truyện nhé.'; }, (b, ok) => ok ? q.right('', it.why) : q.tell(it.a ? 'Câu này đúng' : 'Câu này sai', it.why));
}

// ---- ghép câu: chạm hoặc kéo các thẻ từ
const NAME = /^(i|i'm|i'll|i've|i'd|giong|quy|quan|queenie|king|soc|phu|dong|hush|vietnam|sunday|monday)$/i;
async function build(q) {
  const { it, ctx, box } = q, end = (it.t.match(/[.!?]+$/) || [''])[0], W = it.t.slice(0, it.t.length - end.length).split(/\s+/), up = w => w[0].toUpperCase() + w.slice(1), low = w => NAME.test(w) ? w : w[0].toLowerCase() + w.slice(1), key = w => w.toLowerCase(), G = W.map(key); let mix; const all = [...W.map((w, i) => i ? w : low(w)), ...(it.extra || [])]; do mix = shuffle(all); while (W.length > 2 && mix.slice(0, W.length).map(key).join() === G.join());
  q.add(`<h2 class="dq-t sm">Ghép thành câu</h2><p class="dq-vi big">${esc(it.vi || '')}</p><div class="dq-line" lang="en"></div><div class="dq-tray" lang="en">${mix.map((w, i) => `<span class="dz-hm"><button class="tile" data-k="${i}">${esc(w)}</button></span>`).join('')}</div>`);
  const line = $('.dq-line', box), T = $$('.tile', box).map((el, i) => ({ el, w: mix[i], home: el.parentNode })); let S = [], lock = 0, over = false; const dot = h(`<b class="dot">${esc(end)}</b>`); requestAnimationFrame(() => T.forEach(t => { t.home.style.width = t.el.offsetWidth + 'px'; t.home.style.height = t.el.offsetHeight + 'px'; }));
  const go = ctx.cta('Kiểm tra', () => check(), { off: 1 });
  const draw = from => flip(T.map(t => t.el), () => { T.forEach(t => { const i = S.indexOf(t); if (i < 0) { if (t.el.parentNode !== t.home) t.home.append(t.el); t.el.classList.remove('good', 'bad'); } t.el.textContent = i === 0 ? up(t.w) : t.w; }); line.replaceChildren(...S.map(t => t.el), ...Array.from({ length: Math.max(0, W.length - S.length) }, () => h('<i class="dq-gh"></i>')), dot); S.forEach((t, i) => t.el.classList.toggle('good', i < lock)); go.disabled = over || S.length < W.length; }, from);
  const add = (t, i = S.length) => { S = S.filter(x => x !== t); S.splice(Math.max(lock, Math.min(i, S.length)), 0, t); }, spot = (x, y, me) => { const o = S.filter(t => t !== me); const i = o.findIndex(t => { const b = t.el.getBoundingClientRect(); return y < b.top - 5 || (y <= b.bottom + 5 && x < b.left + b.width / 2); }); return i < 0 ? o.length : i; };
  T.forEach(t => grab(t.el, { can: () => !over && !(S.indexOf(t) > -1 && S.indexOf(t) < lock), tap() { sfx('tap'); T.forEach(x => x.el.classList.remove('bad')); S.includes(t) ? S.splice(S.indexOf(t), 1) : add(t); draw(); }, over(x, y) { line.classList.toggle('aim', x != null && inLine(y)); }, drop(x, y, r) { T.forEach(z => z.el.classList.remove('bad')); if (inLine(y)) add(t, spot(x, y, t)); else S = S.filter(z => z !== t); sfx('tap'); draw(new Map([[t.el, r]])); } })); const inLine = y => { const b = line.getBoundingClientRect(); return y > b.top - 26 && y < b.bottom + 26; }; draw();
  let end2; const out = new Promise(r => end2 = r); const say = async () => { over = true; off(); go.disabled = true; line.classList.add('fused'); T.filter(t => !S.includes(t)).forEach(t => t.home.classList.add('gone')); };
  async function check() {
    if (over) return; const A = S.map(t => key(t.w)); if (A.join(' ') === G.join(' ')) { await say(); burstAt(line, 18, STAR, 150); aloud(S.map(t => t.el), it.t, lenOf(it.x, it.t)); sayX(it.x, it.t).catch(() => { }); end2(await q.right('', it.why || it.t)); return; }
    let k = 0; while (k < G.length && A[k] === G[k]) k++; const ex = (it.extra || []).find(x => A.includes(key(x)) && !G.includes(key(x))); S.slice(k).forEach(t => { t.el.classList.add('bad'); }); line.classList.remove('shake'); void line.offsetWidth; line.classList.add('shake');
    if (q.miss(ex ? `Câu này không cần từ <b lang="en">${esc(ex)}</b>.` : k ? `${k} từ đầu đúng rồi. Xem lại các từ sau nhé.` : `Câu bắt đầu bằng <b lang="en">${esc(up(W[0]))}</b>.`)) { lock = k; S.slice(0, k).forEach(t => t.el.classList.add('good')); return; }
    over = true; go.disabled = true; await wait(420); if (!ctx.alive) return; const left = [...T]; S = G.map(w => { const i = left.findIndex(t => key(t.w) === w); return left.splice(i, 1)[0]; }); lock = G.length; draw(); await say(); await wait(300); if (!ctx.alive) return; aloud(S.map(t => t.el), it.t, lenOf(it.x, it.t)); sayX(it.x, it.t).catch(() => { }); end2(await q.tell(`<span lang="en">${esc(it.t)}</span>`, it.why || it.vi));
  }
  const off = keys(q, e => { if (e.key === 'Enter' && !go.disabled && !e.target.closest?.('button')) check(); if (e.key === 'Backspace' && S.length > lock && !over) { S.pop(); draw(); } }); return out;
}

// ---- đánh vần: chữ cái rơi vào ô, mức lớn gõ bàn phím được
async function spell(q) {
  const { it, ctx, box, o } = q, w = it.w.toLowerCase(), N = w.length, ab = 'aeiourstlnmdbg', more = shuffle([...ab].filter(c => !w.includes(c))).slice(0, ctx.teen ? 3 : 2), own = it.m && !o.show; let mix; do mix = shuffle([...w, ...more]); while (mix.slice(0, N).join('') === w);
  q.add(`${own ? '<div class="view3d dq-3d"></div>' : ''}<div class="dq-sp"><h2 class="dq-t sm">${esc(it.vi)}</h2><div class="dq-ear row"><button class="btn sky" data-s>${ic('sound')}Nghe từ</button><button class="btn paper round sm" data-l aria-label="Nghe chậm">${ic('slow')}</button></div><div class="dq-cells" style="--n:${N}" lang="en">${[...w].map(() => '<span class="dq-c"></span>').join('')}</div><div class="dq-abc" lang="en" style="--n:${mix.length}">${mix.map(c => `<span class="dz-hm"><button class="tile ch">${c}</button></span>`).join('')}</div>${matchMedia('(hover:hover) and (pointer:fine)').matches ? `<p class="dq-kb">Gõ bàn phím cũng được</p>` : ''}</div>`);
  const wide = /^(village|rice|bamboo|mountain|tent)$/.test(it.m); if (own && coTranh(dict.ep)) song($('.dq-3d', box), tranhTu(it.m, dict.ep)).catch(() => { }); else if (own && stage3d($('.dq-3d', box))) T3.show(it.m, { bg: '#43aee0', bg2: '#bfe8f7', ry: .2, spin: wide || /^(drum|house|rod|gong|cloud|horse)$/.test(it.m), cam: camOf($('.dq-3d', box), { h: 1.7, w: wide ? 2.5 : 2.0, y: .58, up: .5 }) }); else if (own) $('.dq-3d', box).remove(); else o.show?.(it.m);
  const C = $$('.dq-c', box), T = $$('.ch', box).map((el, i) => ({ el, c: mix[i], home: el.parentNode })), S = Array(N).fill(null), lock = Array(N).fill(false); let over = false; const say = r => sayWord(w, { rate: r }).catch(() => { }); say(1); $('[data-s]', box).onclick = () => say(1); $('[data-l]', box).onclick = () => say(.7);
  let end2; const out = new Promise(r => end2 = r); const draw = from => flip(T.map(t => t.el), () => { T.forEach(t => { const i = S.indexOf(t), to = i < 0 ? t.home : C[i]; if (t.el.parentNode !== to) to.append(t.el); t.el.classList.toggle('good', i >= 0 && lock[i]); if (i < 0) t.el.classList.remove('bad'); }); C.forEach((c, i) => c.classList.toggle('next', i === S.indexOf(null))); }, from);
  const set = (t, i = S.indexOf(null)) => { if (i < 0 || lock[i]) return; const old = S.indexOf(t), was = S[i]; if (old >= 0) S[old] = was && was !== t ? was : null; S[i] = t; sfx('tap'); draw(); if (!S.includes(null)) { over = true; setTimeout(check, 330); } };
  const free = t => { const i = S.indexOf(t); if (i >= 0 && !lock[i]) { S[i] = null; sfx('tap'); draw(); } }; T.forEach(t => grab(t.el, { can: () => !over && !lock[S.indexOf(t)], tap: () => S.includes(t) ? free(t) : set(t), drop(x, y, r) { const i = C.findIndex(c => { const b = c.getBoundingClientRect(); return x > b.left - 4 && x < b.right + 4 && y > b.top - 30 && y < b.bottom + 30; }); if (i >= 0 && !lock[i]) { const m = new Map([[t.el, r]]), old = S.indexOf(t); if (old >= 0) S[old] = null; S[i] = t; sfx('tap'); draw(m); if (!S.includes(null)) { over = true; setTimeout(check, 330); } } else { const old = S.indexOf(t); if (old >= 0) S[old] = null; draw(new Map([[t.el, r]])); } } })); draw();
  const off = keys(q, e => { if (over) return; if (e.key === 'Backspace') { for (let i = N - 1; i >= 0; i--) if (S[i] && !lock[i]) { S[i] = null; sfx('tap'); draw(); break; } } else if (/^[a-z]$/i.test(e.key)) { const t = T.find(t => t.c === e.key.toLowerCase() && !S.includes(t)); if (t) set(t); else { $('.dq-abc', box).classList.remove('shake'); void box.offsetWidth; $('.dq-abc', box).classList.add('shake'); } } });
  async function good(ok) { off(); C.forEach((c, i) => c.firstChild?.animate([{ transform: 'none' }, { transform: 'translateY(-14px) scale(1.1)' }, { transform: 'none' }], { duration: 420, delay: i * 55, easing: 'ease-out' })); T.forEach(t => S.includes(t) ? t.el.classList.add('good') : t.home.classList.add('gone')); $$('.dq-c', box).forEach(c => c.classList.remove('next')); say(1); if (ok) { burstAt($('.dq-cells', box), 18, STAR, 140); const A = T3.obj?.userData.actor; A?.action(A.mouthAt ? 'rear' : 'cheer'); } end2(await (ok ? q.right(`<span lang="en">${esc(it.w)}</span>: ${esc(it.vi)}`) : q.tell(`<span lang="en">${esc(it.w)}</span>: ${esc(it.vi)}`))); }
  async function check() {
    if (!ctx.alive) return; const bad = S.map((t, i) => t.c !== w[i]); if (!bad.includes(true)) return good(true);
    S.forEach((t, i) => bad[i] ? t.el.classList.add('bad') : lock[i] = true); const n = bad.filter(x => !x).length; if (q.miss(n ? `Chữ xanh đã đúng chỗ. Nghe lại rồi điền ${N - n} chữ còn lại nhé.` : `Từ này bắt đầu bằng chữ <b lang="en">${w[0]}</b>.`)) { say(.7); await wait(700); if (!ctx.alive) return; S.forEach((t, i) => { if (bad[i]) S[i] = null; }); draw(); over = false; return; }
    await wait(500); S.forEach((t, i) => { if (bad[i]) S[i] = null; }); draw(); for (let i = 0; i < N; i++) if (!S[i]) { await wait(190); if (!ctx.alive) return; S[i] = T.find(t => t.c === w[i] && !S.includes(t)); lock[i] = true; draw(); } await wait(250); if (ctx.alive) good(false);
  }
  return out;
}
