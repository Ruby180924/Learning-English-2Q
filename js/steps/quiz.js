// Thử thách: Hush giữ các chữ của câu chuyện. Mỗi câu đúng gọi được một chữ về, Hush nhỏ lại và sáng dần
import { $, $$, h, esc, sfx, artOf, wait } from '../ui.js';
import { T3 } from '../three3d.js';
import { song } from '../tranh-song.js';
import { coTranh, tranhTu } from '../tranh-bai.js';
import { FX } from '../stage/fx.js';
import * as KM from '../khoa-man.js';
import { runSet, stage3d, world, camOf, park, burst, burstAt, fly, warm, calm, pick } from './kit.js';
const lp = (a, b, k) => a + (b - a) * k, DARK = [.23, .20, .33], LIGHT = [.96, .97, 1];
export async function run(ctx) {
  const de = KM.soanThi(ctx), { el } = ctx, sai = new Set(); let Q = de.de; /* lần đầu là nhóm quiz, làm lại thì đổi câu; câu của tập trước thêm vào sau */ warm(); ctx.onleave(() => { T3.mode = ''; });
  // chữ là đáp án của câu nào thì xếp sau câu đó, để giá chữ không lộ đáp án
  const late = w => Math.max(-1, ...Q.map((q, i) => (q.w || q.o?.[q.a] || '') + '' === w || new RegExp(`\\b${w}\\b`, 'i').test(q.k === 'mc' ? q.o[q.a] : '') ? i : -1)), W = ctx.L.words.slice(0, Q.length).map((w, i) => ({ w, i, k: late(w.w) })).sort((a, b) => a.k - b.k || a.i - b.i).map(x => x.w);
  el.innerHTML = `<div class="bo"><div class="bo-l"><div class="view3d bo-v"></div><ol class="bo-ws" lang="en">${W.map(w => `<li><b>${esc(w.w)}</b></li>`).join('')}</ol></div><div class="bo-p"></div></div>`;
  const box = $('.bo', el), V = $('.bo-v', el), P = $('.bo-p', el), L = $$('.bo-ws li', el), got = new Set(); const B = await boss(ctx, V); if (!ctx.alive) return; if (!B.on) { box.classList.add('flat'); V.style.backgroundImage = `url("${artOf('hush')}")`; }
  P.innerHTML = `<div class="bo-in"><h2>Hush đang giữ ${W.length} chữ</h2><p>Trả lời đúng để gọi từng chữ về với câu chuyện.</p></div>`; if (de.cho) ctx.cta('<i class="kh-cho" role="status" aria-label="Đang tải câu hỏi"></i>Gọi chữ về', null, { off: 1, c: 'red' }); Q = await de.lay(); if (!ctx.alive) return; const vuot = KM.loiVuot(ctx, Q.length); if (vuot) $('.bo-in', P).append(h(`<p class="kh-vp">${esc(vuot)}</p>`)); await new Promise(r => ctx.cta('Gọi chữ về', () => { sfx('gong', .4); r(); }, { c: 'red' })); if (!ctx.alive) return;
  // một chữ bay từ người Hush về giá chữ
  const free = async it => {
    if (got.has(it)) return; const i = Q.filter(x => got.has(x) && !x.cu).length; got.add(it); B.hit(got.size / Q.length); if (it.cu || !L[i]) return; // câu ôn tập trước: Hush nhỏ lại, giá chữ giữ nguyên
    const p = B.at(), r = V.getBoundingClientRect(), c = h(`<span class="bo-fly" lang="en">${esc(W[i].w)}</span>`); c.style.left = r.left + p.x + 'px'; c.style.top = r.top + p.y + 'px'; document.body.append(c); sfx('sparkle'); burst(r.left + p.x, r.top + p.y, 14, ['#ffc02e', '#fff', '#c9b9ee'], 80);
    await wait(320); const f = fly(c, L[i], { ms: 560, arc: 70, mid: 1.4, k: .6 }); c.style.visibility = 'hidden'; await f; c.remove(); L[i].classList.add('on'); burstAt(L[i], 9, ['#ffc02e', '#fff'], 46);
  };
  const first = await runSet(ctx, Q, { host: P, next(it) { box.dataset.k = it.k; P.dataset.on = KM.nhanOn(it); B.prop(null); }, show: m => B.prop(m), on: { ok: it => { de.nhoCau(it, true); free(it); }, no: it => { sai.add(it); de.nhoCau(it, false); B.miss(); } } }); if (!ctx.alive) return;
  const kq = KM.chamThi(ctx, Q, sai); P.dataset.on = ''; if (kq.kq === 'chua' || kq.kq === 'gan') { box.dataset.k = 'end'; B.prop(null); return ctx.done(kq.sao, 30, () => { sfx('star'); KM.hetThi(ctx, kq, P, ctx.giao); }); }
  ctx.ghi(kq.sao, 30); // đạt rồi thì ghi ngay, em thoát ở màn chữ về cũng không mất
  // chữ nào còn sót thì Quy gọi nốt, câu chuyện luôn trọn vẹn
  box.dataset.k = 'end'; B.prop(null); const left = Q.length - got.size; ctx.clear();
  P.innerHTML = `<div class="bo-in end"><h2>Các chữ đã về!</h2><p>${left ? 'Quy giúp bạn gọi nốt các chữ còn lại.' : 'Hush không còn đói chữ nữa.'}</p><p class="bo-sc"><b>${first}</b>/${Q.length}<small>câu đúng ngay lần đầu</small></p></div>`; B.win(); sfx('win'); for (const x of L) { x.classList.add('on', 'hop'); await wait(calm() ? 0 : 110); } burstAt(V, 26, undefined, 220);
  await new Promise(r => ctx.cta('Nhận sao', r, { c: '' })); if (!ctx.alive) return; park(); ctx.done(kq.sao, 30);
}
async function boss(ctx, V) {
  if (coTranh(ctx.epId)) { // tranh: Hush to và tối, mỗi chữ về thì nhỏ lại và sáng dần
    const T = await song(V, 'hu', { cat: [.55, .4] }), o = h('<div class="bo-tv"></div>'); V.append(o); let k = 0, now = 'hu'; const sang = async t => { if (now === t) return; now = t; await T.doi(t); };
    return { on: true, at: () => ({ x: V.clientWidth * .55, y: V.clientHeight * .32 }), hit(v) { k = v; if (now === 'hu') T.the('giat', .9, 'rung'); else T.rung(); if (k >= .5) setTimeout(() => ctx.alive && sang('hu2'), 950); }, miss() { T.dong('mung', .8); }, win() { sang('hu3'); }, prop(m) { o.replaceChildren(); o.classList.toggle('on', !!m); if (m) song(o, tranhTu(m)).catch(() => { }); } };
  }
  const no = { on: false, at: () => ({ x: V.clientWidth / 2, y: V.clientHeight / 2 }), hit() { }, miss() { }, win() { }, prop() { } }; if (!stage3d(V)) return no; await world('peak', ctx); if (!ctx.alive) return no;
  const cam = camOf(V, { h: 2.5, w: 3.05, y: .98, up: .05 }), g = await T3.show('hush', { spin: false, cam }); if (!g || !ctx.alive) return no; const H = g.userData.actor, base = g.userData.tick, S = T3.S; H.position.set(.42, .1, -.45);
  const me = await T3.hero('hero'), quy = await S.actor('bo_quy', { m: 'quy', seed: 2 }); if (!ctx.alive) return no; me.position.set(-.9, .02, .5); me.rotation.y = .8; me.scale.setScalar(.95); quy.position.set(-.42, .02, .95); quy.rotation.y = .55; quy.scale.setScalar(.72); g.add(me, quy); me.action('point', { snap: 1 }); quy.action('scared', { snap: 1 });
  let k = 0, kk = 0, bump = 0, fog = 0, end = false, thing = null, tm = 0; const later = (ms, f) => { clearTimeout(tm); tm = setTimeout(f, ms); };
  const rest = () => { if (end) return; me.action('point'); quy.action(k > .5 ? 'idle' : 'scared'); H.face(k > .6 ? 'sad' : 'grump', k > .6 ? 'wavy' : 'grin'); }; rest(); ctx.onleave(() => clearTimeout(tm));
  g.userData.tick = (dt, t) => {
    base(dt, t); me.update(dt); quy.update(dt); thing?.userData.tick?.(dt, t); kk += (k - kk) * Math.min(1, dt * 2.6); bump *= Math.pow(.03, dt);
    const s = lp(3.0, .85, kk) * (1 + Math.sin(t * 1.7) * .03 + bump * Math.sin(t * 24) * .25); H.scale.set(s * (1 - bump * .1), s * (1 + bump * .12), s); H.position.y = lp(.16, end ? .75 : .5, kk) + Math.sin(t * 1.9) * .06; H.position.x = .42 + Math.sin(t * .8) * .07; H.rotation.y = -.22 + Math.sin(t * .6) * .1;
    H.mats.head.color.setRGB(lp(DARK[0], LIGHT[0], kk), lp(DARK[1], LIGHT[1], kk), lp(DARK[2], LIGHT[2], kk)); T3.film._dk = -1; T3.film.dim((1 - kk) * .92); // trời tối khi Hush to, sáng dần khi chữ về
    if ((fog += dt) > .1 && kk < .85) { fog = 0; const a = Math.random() * 6.28, r = .32 * s; S.fx.nor.emit({ p: [H.position.x + Math.cos(a) * r, H.position.y + .3 * s + Math.sin(a) * r * .5, H.position.z + .1], v: [Math.cos(a) * .25, .22, .1], c: [.36, .33, .5], s: .14 * s, s2: .42 * s, life: 1.7, a: .34 * (1 - kk), wob: .03 }); }
  };
  return {
    on: true, at() { return T3.project([H.position.x, H.position.y + .32 * H.scale.y, H.position.z]); },
    hit(v) { k = Math.max(k, v); bump = .8; S.shake = .25; H.face('wow', 'o'); me.action(pick(['cheer', 'jump']), { restart: 1 }); quy.action('cheer'); FX.spark(S.fx, [H.position.x, H.position.y + .4, 0], 26, '#ffe07a', 2); later(1900, rest); },
    miss() { bump = 1; H.face('happy', 'laugh'); me.action('think', { restart: 1 }); quy.action('shock', { restart: 1 }); later(2100, rest); },
    win() { end = true; clearTimeout(tm); k = 1; H.face('happy', 'smile'); me.action('cheer'); quy.action('cheer'); FX.spark(S.fx, [0, 1, 0], 40, '#ffe07a', 2.4); },
    async prop(m) { const o = thing; thing = null; o?.removeFromParent(); if (!m) return; const q = await T3.build(m); if (!ctx.alive) return; thing = q; q.position.set(.86, .02, .8); q.scale.setScalar(.5); g.add(q); FX.spark(S.fx, [.86, .4, .9], 14); },
  };
}
