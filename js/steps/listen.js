// Nghe: chọn đúng cảnh, xếp cảnh theo truyện, đúng hay sai, chọn đúng câu.
// Sai lần đầu thì gợi ý rồi chọn lại, sai lần hai mới hiện đáp án; câu nào chưa đúng ngay thì quay lại ở cuối
import { $, $$, h, ic, esc, url, dict, shuffle, sfx, wait } from '../ui.js';
import { T3 } from '../three3d.js';
import { soundBar, say, hush, level, clipOf, round, praise, hint } from '../speech.js';
const still = i => url(`img/${dict.ep}/${String(i).padStart(2, '0')}.webp`);
const FOCUS = { 2: 30, 14: 46, 16: 34, 21: 10, 23: 10, 24: 10, 26: 46, 28: 6 }; // chỗ cần thấy trong ảnh khi điện thoại cắt ảnh thành dải ngang (phần trăm từ trên xuống)
export async function run(ctx) {
  const { el, lv, beats: B } = ctx, Q = ctx.L.listen.map(it => ({ it })), N = Q.length; let miss = 0; ctx.onleave(hush); Q.forEach(({ it }) => clipOf(it.k === 'pic' ? { beat: B[it.b], lv } : { x: it.x }));
  for (let i = 0; i < Q.length; i++) {
    const { it, again } = Q[i], r = round(ctx); ctx.clear(); put3d(); el.className = 'l-body ls ls-' + it.k; const ok = await KIND[it.k](ctx, it, again, r); r.end(); if (!ctx.alive) return; if (!ok) { if (!again) miss++; if (!again) Q.push({ it, again: 1 }); } ctx.bar((i + 1) / Q.length); el.classList.add('k-bye'); await wait(170); if (!ctx.alive) return;
  }
  put3d(); ctx.done(miss === 0 ? 3 : miss <= N * .4 ? 2 : 1, 20);
}
// trả khung vẽ 3D về chỗ cũ trước khi thay nội dung, không thì nó bị xoá theo và app không chuyển màn được
const put3d = () => { if (T3.S) { T3.clear(); T3.park(); T3.S.stop(); } };
const head = (t, s, again) => `<header class="ls-h">${again ? `<span class="tag">${ic('replay')}Nghe lại câu này</span>` : ''}<h2 class="q-title">${t}</h2>${s ? `<p>${s}</p>` : ''}</header>`;
// chọn một trong ba ô: sai lần đầu thì ô đó mờ đi, Quy gợi ý, câu được đọc lại chậm hơn
const pick = (ctx, r, S, right, replay, onno) => new Promise(res => {
  let no = 0; const go = k => { const b = S[k]; if (!r.on || !b || b.disabled || res.x) return; if (k !== right && !no++) { b.disabled = true; b.classList.add('no', 'shake'); onno?.(b); hush(); sfx('no', .45); hint(ctx, 'Gần đúng rồi. Nghe lại nhé'); r.after(450, replay); return; } res.x = 1; hush(); res({ k, ok: k === right, first: k === right && !no }); };
  S.forEach((b, k) => b.onclick = () => go(k)); r.keys(k => go(+k - 1));
});

const KIND = {
  // nghe một câu trong phim, chọn cảnh có câu đó
  async pic(ctx, it, again, r) {
    const { el, lv, beats: B } = ctx, b = B[it.b], bar = soundBar({ beat: b, lv }), O = shuffle(it.o); el.innerHTML = `${head('Nghe rồi chọn cảnh', '', again)}<div class="ls-bar"></div><div class="ls-pics">${O.map((x, j) => `<button class="k-shot" data-j="${j}" style="--i:${j};--y:${FOCUS[x] ?? 24}%" aria-label="Cảnh ${j + 1}"><img src="${still(x)}" alt="" draggable="false"><b class="k-mk"></b></button>`).join('')}</div>`; $('.ls-bar', el).append(bar.el); const S = $$('.k-shot', el), X = b => $('.k-mk', b).innerHTML = ic('x'); r.after(380, () => bar.go());
    const a = await pick(ctx, r, S, O.indexOf(it.b), () => bar.go(.75), X); S.forEach((s, k) => { s.disabled = true; const w = O[k] === it.b; s.classList.add(w ? 'ok' : k === a.k ? 'no' : 'k-dim'); if (w) $('.k-mk', s).innerHTML = ic('check'); else if (k === a.k) X(s); }); a.ok ? r.after(250, () => praise(ctx)) : r.after(500, () => bar.go());
    await ctx.verdict(a.ok, `<span lang="en">${esc(b.en)}</span>`, esc(b.vi)); return a.first;
  },
  // xếp cảnh: chạm để nghe, kéo (hoặc bấm mũi tên) để đổi chỗ
  async order(ctx, it, again, r) {
    const { el, lv, beats: B } = ctx, R = it.b; let A = shuffle(R); while (A.every((x, i) => x === R[i])) A = shuffle(R);
    el.innerHTML = `${head('Xếp cảnh theo truyện', 'Chạm để nghe. Kéo để đổi chỗ.', again)}<div class="ls-line" data-n="${A.length}"></div><p class="ls-say en" lang="en" aria-live="polite"></p>`; const G = $('.ls-line', el), txt = $('.ls-say', el), C = {}; let sel = null, drag = null, lock = false;
    for (const b of A) { const c = C[b] = h(`<div class="k-shot k-ord" tabindex="0" role="button" aria-label="Cảnh"><img src="${still(b)}" alt="" draggable="false"><b class="no"></b><button class="k-mv l" tabindex="-1" aria-label="Đưa lên trước">${ic('back')}</button><button class="k-mv r" tabindex="-1" aria-label="Đưa ra sau">${ic('next')}</button><b class="k-mk"></b></div>`); c._b = b; G.append(c); }
    const num = () => A.forEach((b, i) => { $('.no', C[b]).textContent = i + 1; C[b].setAttribute('aria-label', `Cảnh số ${i + 1}. ${B[b].vi}`); }), flip = f => { const P = A.map(b => [C[b], C[b].getBoundingClientRect()]); f(); A.forEach(b => G.append(C[b])); num(); for (const [c, p] of P) { if (drag?.c === c) continue; const q = c.getBoundingClientRect(), dx = p.left - q.left, dy = p.top - q.top; if (dx || dy) c.animate([{ transform: `translate(${dx}px,${dy}px)` }, { transform: 'none' }], { duration: 260, easing: 'cubic-bezier(.2,1.2,.4,1)' }); } };
    const move = (b, to) => { to = Math.max(0, Math.min(A.length - 1, to)); const i = A.indexOf(b); if (i === to) return; flip(() => { A.splice(i, 1); A.splice(to, 0, b); }); for (const k in C) C[k].classList.remove('ok', 'no'); sfx('tap', .35); };
    const tap = b => { for (const k in C) C[k].classList.toggle('sel', +k === b); sel = b; const W = B[b].en.split(' '); txt.innerHTML = W.map(w => `<span>${esc(w)}</span>`).join(' '); const s = $$('span', txt); return say({ beat: B[b], lv }, { onword: i => s.forEach((x, j) => x.className = i < 0 ? '' : j === i ? 'now' : '') }); }; num();
    const tell = async () => { for (const b of R) { if (!r.on || !await tap(b) || !r.on) return; await wait(260); } if (r.on) C[R.at(-1)].classList.remove('sel'); }; // kể lại cả chuỗi cảnh đúng thứ tự
    G.onpointerdown = e => { const c = e.target.closest('.k-ord'); if (!c || e.button) return; if (lock) { tap(c._b); return; } const m = e.target.closest('.k-mv'); if (m) { move(c._b, A.indexOf(c._b) + (m.classList.contains('l') ? -1 : 1)); return; } drag = { c, x: e.clientX, y: e.clientY, on: false, id: e.pointerId }; };
    G.onpointermove = e => { if (!drag || e.pointerId !== drag.id) return; const c = drag.c, dx = e.clientX - drag.x, dy = e.clientY - drag.y; if (!drag.on) { if (Math.hypot(dx, dy) < 9) return; drag.on = true; G.setPointerCapture(e.pointerId); c.classList.add('k-drag'); const r = c.getBoundingClientRect(); drag.ox = drag.x - r.left; drag.oy = drag.y - r.top; drag.w = r.width; drag.h = r.height; hush(); } const cx = e.clientX - drag.ox + drag.w / 2, cy = e.clientY - drag.oy + drag.h / 2; c.style.transform = ''; let best = A.indexOf(c._b), bd = 1e9; A.forEach((b, i) => { const q = C[b], x = q.offsetLeft + q.offsetWidth / 2, y = q.offsetTop + q.offsetHeight / 2, g = G.getBoundingClientRect(), d = Math.hypot(g.left + x - cx, g.top + y - cy); if (d < bd) { bd = d; best = i; } }); if (best !== A.indexOf(c._b)) move(c._b, best); const g = G.getBoundingClientRect(); c.style.transform = `translate(${e.clientX - drag.ox - g.left - c.offsetLeft}px,${e.clientY - drag.oy - g.top - c.offsetTop}px) rotate(-2deg) scale(1.05)`; };
    G.onpointerup = G.onpointercancel = e => { if (!drag) return; const { c, on } = drag; drag = null; if (!on) { if (e.type === 'pointerup') tap(c._b); return; } const t = c.style.transform; c.style.transform = ''; c.classList.remove('k-drag'); c.animate([{ transform: t }, { transform: 'none' }], { duration: 220, easing: 'cubic-bezier(.2,1.3,.4,1)' }); };
    G.onkeydown = e => { const c = e.target.closest('.k-ord'); if (!c) return; if (lock && !/^(Enter| )$/.test(e.key)) return; if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); tap(c._b); } else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') { e.preventDefault(); move(c._b, A.indexOf(c._b) - 1); c.focus(); } else if (e.key === 'ArrowRight' || e.key === 'ArrowDown') { e.preventDefault(); move(c._b, A.indexOf(c._b) + 1); c.focus(); } };
    r.after(500, () => !sel && !drag && tap(A[0]));
    for (let k = 0; ; k++) {
      await new Promise(f => ctx.cta('Kiểm tra', f)); if (!ctx.alive) return; const good = A.map((b, i) => b === R[i]), all = good.every(Boolean); hush(); A.forEach((b, i) => { const c = C[b]; c.classList.remove('sel'); c.classList.add(good[i] ? 'ok' : 'no'); $('.k-mk', c).innerHTML = good[i] ? ic('check') : ''; if (all) c.animate([{ transform: 'none' }, { transform: 'translateY(-16px)' }, { transform: 'none' }], { duration: 420, delay: i * 90, easing: 'ease-out' }); });
      if (all) { lock = true; G.classList.add('k-lock'); txt.textContent = ''; r.after(300, async () => { if (await praise(ctx) && r.on) { await wait(250); tell(); } }); await ctx.verdict(true, 'Đúng thứ tự rồi!', 'Em nhớ truyện giỏi lắm!'); return k === 0; } if (k === 0) { sfx('no', .4); const n = good.filter(Boolean).length; txt.innerHTML = `<em lang="vi">${n ? `Đúng ${n} cảnh. Đổi chỗ các cảnh viền đỏ nhé.` : 'Gần đúng rồi. Nghe lại từng cảnh rồi đổi chỗ nhé.'}</em>`; continue; }
      lock = true; G.classList.add('k-lock'); txt.textContent = ''; await wait(350); if (!ctx.alive) return; flip(() => { A = [...R]; }); A.forEach(b => { C[b].classList.remove('no'); C[b].classList.add('ok'); $('.k-mk', C[b]).innerHTML = ''; }); r.after(650, tell); await ctx.verdict(false, 'Truyện diễn ra thế này', again ? 'Nghe lại từng cảnh nhé.' : 'Nghe lại từng cảnh. Cuối bài mình xếp lại nhé.'); return false;
    }
  },
  // Quy nói một câu, em chọn đúng hay sai
  async tf(ctx, it, again, r) {
    const { el } = ctx; el.innerHTML = `${head('Quy nói đúng hay sai?', '', again)}<div class="ls-two"><div class="ls-quy"></div><div class="ls-side"><div class="ls-bar"></div><p class="ls-q en" lang="en"></p><div class="k-ynb"><button class="k-yn k-y" data-v="1">${ic('check')}<b>Đúng</b></button><button class="k-yn k-n" data-v="0">${ic('x')}<b>Sai</b></button></div></div></div>`; const q = await quy(ctx, $('.ls-quy', el), r); if (!ctx.alive) return; const bar = soundBar({ x: it.x, t: it.t }, { onstart: () => q.act('talk'), after: () => q.act('think') }); $('.ls-bar', el).append(bar.el); r.after(350, () => bar.go());
    const v = await new Promise(f => { $$('.k-yn', el).forEach(b => b.onclick = () => f(b.dataset.v === '1')); r.keys(k => { if (k === '1' || k === '2') f(k === '1'); }); }), ok = v === it.a; hush(); $$('.k-yn', el).forEach(b => { b.disabled = true; const w = b.dataset.v === '1'; b.classList.add(w === it.a ? 'ok' : w === v ? 'no' : 'k-dim'); }); $('.ls-q', el).innerHTML = `${esc(it.t)}<small lang="vi">${esc(it.vi || '')}</small>`; q.act(ok ? 'cheer' : 'shock'); if (ok) { q.spark(); r.after(250, () => praise(ctx)); } else r.after(500, () => bar.go());
    await ctx.verdict(ok, ok ? 'Em nghe tốt lắm!' : it.a ? 'Lần này Quy nói đúng' : 'Lần này Quy nói sai', it.why && it.why !== it.t ? `<span lang="en">${esc(it.why)}</span>` : ''); return ok;
  },
  // nghe một câu, chọn đúng chữ của câu đó
  async hear(ctx, it, again, r) {
    const { el } = ctx, O = shuffle(it.o.map((t, i) => ({ t, i }))); el.innerHTML = `${head('Em vừa nghe câu nào?', '', again)}<div class="ls-two"><div class="ls-quy"></div><div class="ls-side"><div class="ls-bar"></div><div class="opts">${O.map((o, j) => `<button class="opt en" lang="en" data-j="${j}" style="--i:${j}"><span>${esc(o.t)}</span></button>`).join('')}</div></div></div>`; const q = await quy(ctx, $('.ls-quy', el), r); if (!ctx.alive) return; const bar = soundBar({ x: it.x, t: it.t }, { onstart: () => q.act('talk'), after: () => q.act('idle') }); $('.ls-bar', el).append(bar.el); r.after(350, () => bar.go()); const P = $$('.opt', el), T = it.o[it.a].split(' ');
    const a = await pick(ctx, r, P, O.findIndex(o => o.i === it.a), () => bar.go(.75)); P.forEach((b, k) => { b.disabled = true; const w = O[k].i === it.a; b.classList.add(w ? 'ok' : b.classList.contains('no') || k === a.k ? 'no' : 'k-dim'); if (!w) $('span', b).innerHTML = O[k].t.split(' ').map((w, i) => w === T[i] ? esc(w) : `<u>${esc(w)}</u>`).join(' '); }); q.act(a.ok ? 'cheer' : 'think'); if (a.ok) { q.spark(); r.after(250, () => praise(ctx)); } else r.after(500, () => bar.go());
    await ctx.verdict(a.ok, `<span lang="en">${esc(it.t)}</span>`, it.why ? esc(it.why) : a.ok ? 'Em nghe tốt lắm!' : 'Từ gạch ngang là chỗ khác với câu Quy nói.'); return a.first;
  },
};
// Quy trong ô cửa mặt trống: tia trống dài ngắn theo tiếng nói thật
async function quy(ctx, host, r) {
  host.innerHTML = `<div class="k-dwin"><svg viewBox="0 0 200 200" aria-hidden="true">${Array.from({ length: 14 }, (_, i) => `<g transform="rotate(${(i * 360 / 14).toFixed(2)} 100 100)"><path d="M100 1 115 38h-30z"/></g>`).join('')}</svg><div class="view3d"></div></div>`; const w = $('.k-dwin', host); let A = null, k = 0, raf; const f = () => { if (!w.isConnected) return; raf = requestAnimationFrame(f); k += (level() - k) * .4; w.style.setProperty('--k', k.toFixed(3)); if (A) { A.talk = k > .05 ? Math.min(1, k * 1.15) : 0; } }; f(); ctx.onleave(() => cancelAnimationFrame(raf)); if (!T3.init()) { $('.view3d', host).innerHTML = `<img src="${still(32)}" alt="">`; return { act() { }, spark() { } }; }
  T3.clear(); T3.mount($('.view3d', host)); const g = await T3.show('quy', { act: 'wave', spin: false, bg: '#c9eefb', bg2: '#eefaff', cam: [0, .60, 1.86, 0, .50, 0, 27] }); A = g?.userData.actor; const rim = T3.S.set?.g?.children[1]; if (rim && r.on) { rim.visible = false; r.onend(() => rim.visible = true); } const { FX } = await import('../stage/fx.js'); return { act: a => A?.action(a), spark: () => { FX.spark(T3.S.fx, [0, .9, .5], 26, '#ffe07a', 1.5); } };
}
