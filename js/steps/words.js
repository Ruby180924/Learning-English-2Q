// Từ mới: xem vật 3D quay, nghe, nói theo; sau đó nghe rồi chọn đúng vật
import { $, $$, h, ic, esc, sayWord, sayX, shuffle, sfx, me, save, wait } from '../ui.js';
import { T3 } from '../three3d.js';
import { song, nap } from '../tranh-song.js';
import { coTranh, tranhTu } from '../tranh-bai.js';
const BG = [['#ffc02e', '#ffe08a'], ['#5fb944', '#c4ea9f'], ['#43aee0', '#bfe8f7'], ['#ff8fae', '#ffd3de'], ['#e94b3c', '#ffb7a6'], ['#12998a', '#a5e4d8'], ['#5b4a86', '#c9b9ee'], ['#d98e4a', '#ffdcb5']];
export async function run(ctx) {
  const W = ctx.L.words, N = W.length * 2, { el } = ctx; let n = 0, miss = 0; el.innerHTML = `<div class="wstage view3d"></div><div class="wtx"></div>`; const v = $('.wstage', el), tx = $('.wtx', el); const tv = coTranh(ctx.epId); el.classList.toggle('wtranh', tv); if (!tv && T3.init()) T3.mount(v);
  const show = (m, i) => tv ? song(v, tranhTu(m, ctx.epId)).catch(x => console.warn(x)) : T3.ok ? T3.show(m, { bg: BG[i % 8][0], bg2: BG[i % 8][1], ry: .2 }) : null;
  for (let i = 0; i < W.length; i++) { // học từng từ
    const w = W[i], hien = show(w.m, i); if (tv) { hien.then(() => nap(...W.slice(i + 1, i + 4).map(x => tranhTu(x.m, ctx.epId)))); } else await hien; if (!ctx.alive) return; tx.innerHTML = `<h2 class="wbig" lang="en">${esc(w.w)}</h2><p class="wvi">${esc(w.vi)}</p><div class="wbtn"><button class="btn sky round" data-s aria-label="Nghe từ">${ic('sound')}</button><button class="btn paper round" data-l aria-label="Nghe chậm">${ic('slow')}</button></div><button class="wsen" lang="en"><span>${esc(w.s)}</span><small lang="vi">${esc(w.sv)}</small></button>`; sayWord(w.w); $('[data-s]', tx).onclick = () => sayWord(w.w); $('[data-l]', tx).onclick = () => sayWord(w.w, { rate: .7 }); $('.wsen', tx).onclick = () => sayX(w.x, w.s); me.words[w.w] ||= { box: 1, at: Date.now(), ep: ctx.epId }; save();
    await new Promise(r => ctx.cta(i < W.length - 1 ? 'Từ tiếp theo' : 'Vào trò chơi', () => { sfx('tap'); r(); })); if (!ctx.alive) return; ctx.bar(++n / N);
  }
  const Q = shuffle(W); el.classList.add('wgame'); // nghe, chọn vật
  for (let i = 0; i < Q.length; i++) {
    const w = Q[i], o = shuffle([w, ...shuffle(W.filter(x => x !== w)).slice(0, 3)]); show('quy', W.indexOf(w)); tx.innerHTML = `<p class="q-title">Nghe rồi chọn đúng từ</p><div class="wbtn"><button class="btn sky big" data-s>${ic('sound')}Nghe lại</button></div><div class="opts two">${o.map((x, j) => `<button class="opt" data-j="${j}"><span><b lang="en">${esc(x.vi)}</b></span></button>`).join('')}</div>`; ctx.clear(); sayWord(w.w); $('[data-s]', tx).onclick = () => sayWord(w.w); let first = true;
    await new Promise(r => $$('.opt', tx).forEach(b => b.onclick = async () => { const ok = o[b.dataset.j] === w; b.classList.add(ok ? 'ok' : 'no', ok ? '_' : 'shake'); if (ok) { $$('.opt', tx).forEach(x => x.disabled = true); show(w.m, W.indexOf(w)); await ctx.verdict(true, `${esc(w.w)}: ${esc(w.vi)}`, esc(w.s)); r(); } else { if (first) { miss++; first = false; Q.length < W.length + 3 && Q.push(w); } sfx('no'); sayWord(w.w); setTimeout(() => b.classList.remove('shake'), 400); } })); if (!ctx.alive) return; ctx.bar(++n / (W.length + Q.length));
  }
  ctx.done(miss === 0 ? 3 : miss < 3 ? 2 : 1, 20);
}
