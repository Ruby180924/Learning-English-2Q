// Phần nhìn thấy của khoá tập: ổ khoá ở Hành trình, tấm báo việc còn thiếu, lúc mở tập mới, bài Thử thách, nút mở hộ của phụ huynh.
// Luật nằm ở js/khoa.js (hàm thuần). Ở đây chỉ lấy hồ sơ của em rồi hỏi luật.
import { $, $$, h, ic, esc, me, save, sheet, sfx, toast, cover, wait, readyEps, levels, lvOf, epOf, epNow, doneOf, topicOf, loadDict, dict, tiengTap, norm } from './ui.js';
import { T3 } from './three3d.js';
import { giaoCua } from './mywork.js';
import { STEPS, go, pack } from './app.js'; // app.js cũng gọi tệp này: chỉ dùng các tên trên bên trong hàm
import * as K from './khoa.js';
export const { xong } = K;
const eps = () => readyEps().map(e => e.id), lvs = () => levels().map(l => l.id), calm = () => matchMedia('(prefers-reduced-motion:reduce)').matches;
// ô "khoa" trong hồ sơ. Chưa có (dữ liệu cũ) thì tập nào đã có tiến độ được coi là đã mở
const kho = () => { const k = me.khoa && typeof me.khoa === 'object' ? me.khoa : me.khoa = { da: K.doiCu(me.done, lvs()) }; for (const x of ['da', 'mo', 'vuot', 'thi']) if (!k[x] || typeof k[x] !== 'object') k[x] = {}; return k; };
const laEm = () => !['teacher', 'parent'].includes(me.role); // khoá chỉ áp dụng cho học sinh, cô và phụ huynh xem được mọi tập
export const dat = id => K.tapDat(me, id, lvs());
export const mo = id => !laEm() || (kho(), K.tapMo(me, eps(), lvs(), id));
export const dsMo = () => readyEps().filter(e => mo(e.id)); // các tập em được chọn: Đấu trường
export const tt = E => !E.ready ? 'sap' : !mo(E.id) ? 'khoa' : dat(E.id) ? 'dat' : 'hoc';
export const sau = id => readyEps()[eps().indexOf(id) + 1]; // tập kế tiếp trong danh mục
// gọi mỗi lần chuyển màn: tập đang chọn phải là tập đã mở
export function giu() { if (!laEm()) return; kho(); if (epOf(me.ep) && !mo(me.ep)) { me.ep = K.tapHoc(me, eps(), lvs()); me.topic = topicOf(me.ep)?.id; save(); } }
export const hocLai = () => { me.khoa = { mo: kho().mo }; }; // "Học từ đầu": khoá lại từ tập 1, giữ tập phụ huynh đã mở
export const phanMo = (ep, lv, k, giao) => !laEm() || (kho(), K.phanMo(me, eps(), lvs(), ep, lv, k, giao));

const ten = (E, so) => `tập ${E.no}${so && so.topic !== E.topic ? ' ' + (topicOf(E.id)?.vi || '') : ''}`, buoc = k => STEPS.find(s => s.id === k);
const viec = (t, H, E) => t.con.length && t.thi ? `Còn ${t.con.length} phần và bài Thử thách của ${ten(H, E)}` : t.con.length ? `Còn ${t.con.length} phần của ${ten(H, E)}` : `Còn bài Thử thách của ${ten(H, E)}`;
const nutDi = (k, cua = '') => k === 'quiz' ? `${ic('star')}Làm Thử thách${cua}` : k === 'watch' ? `${ic('play')}Xem phim${cua}` : `${ic(buoc(k).icon)}Học tiếp ${buoc(k).name}`;
const hang = P => `<ol class="kh-hang" aria-hidden="true">${STEPS.map(s => `<li class="${xong(P, s.id) ? 'co' : ''}" style="--b:${s.bg}">${ic(xong(P, s.id) ? 'check' : s.icon)}</li>`).join('')}</ol>`;

// ---------- Hành trình
export const dau = (E, k) => { const t = tt(E); return `<b>${t === 'dat' ? ic('check') : t === 'khoa' ? ic('lock') : t === 'sap' ? ic('clock') : k + 1}</b><span>${esc(E.en)}</span>`; }, dauTen = E => ({ dat: 'đã đạt', khoa: 'đang khoá', sap: 'sắp có', hoc: 'đang học' })[tt(E)];
export const oKhoa = `<i class="kh-o" aria-hidden="true">${ic('lock')}</i>`;
export const the = (E, note, tag) => `${note}<div class="r kh-bia"><img src="${cover(E)}" alt="" onerror="this.remove()">${oKhoa}</div><div class="tx">${tag}<h2>${esc(E.en)}</h2><p class="muted">${esc(E.vi)}</p></div><button class="btn big paper" data-khoa>${ic('lock')}Cách mở tập này</button>`;
export const trongGiao = (W, ep) => W.filter(x => x.ep === ep && (!x.lv || lvOf(ep, x.lv) === lvOf(ep))).flatMap(x => x.steps); // phần cô giao còn phải làm, đúng mức của em
// chạm một tập đang khoá: còn thiếu gì, đi tới đúng việc đó
export async function khoaTo(E) {
  const o = location.hash, t = K.thieu(me, eps(), lvs(), E.id, lvOf), H = epOf(t.hoc), P = doneOf(H.id), k = t.con[0] || 'quiz', G = (await giaoCua(E.id, lvOf(E.id))).filter(k => !doneOf(E.id)[k]), n = soCau(H); if (location.hash !== o) return; // em đã sang màn khác
  const s = sheet(`<div class="kh-to"><div class="kh-bia"><img src="${cover(E)}" alt="" onerror="this.remove()">${oKhoa}</div><div><h2>${esc(E.en)}</h2><p class="muted">${esc(E.vi)}</p></div></div><p class="kh-viec">${viec(t, H, E)}</p>${hang(P)}<p class="muted kh-p">${t.gan ? t.thi ? `Đạt Thử thách, ${ten(E, H)} sẽ mở.` : 'Học xong là tập này mở.' : `Em học lần lượt nhé. Giờ em học ${ten(H, E)}.`}</p><button class="btn big wide" data-di>${nutDi(k, ' ' + ten(H, E))}</button>${G.length ? `<button class="btn paper wide" data-giao>${ic('pen')}Làm bài cô giao</button>` : ''}${t.gan && t.con.length && t.thi ? `<button class="kh-vuot" data-vuot><b>Làm Thử thách luôn</b><small>Đúng ngay lần đầu ${K.can(n, K.VUOT)}/${n} câu để mở ${ten(E, H)}</small></button>` : ''}`), di = x => { sfx('tap'); s.close(true); go(x); };
  $('[data-di]', s.el).onclick = () => di(`lesson-${k}?ep=${H.id}`); $('[data-giao]', s.el)?.addEventListener('click', () => di(`lesson-${G[0]}?ep=${E.id}`)); $('[data-vuot]', s.el)?.addEventListener('click', () => di(`lesson-quiz?ep=${H.id}&thi=1`));
}
// chạm một phần học chưa tới: xem phim trước, hoặc còn mấy phần nữa mới tới Thử thách
export function phanTo(ep, k) {
  const P = doneOf(ep), C = K.conLai(P), x = k === 'quiz' && P.watch ? C[0] : 'watch', ten = C.map(c => buoc(c).name), s = sheet(`<h2 class="kh-h">${x === 'watch' ? 'Phần học đang khoá' : 'Các phần còn lại'}</h2>${hang(P)}<p class="muted kh-p">${x === 'watch' ? 'Xem xong phim, các phần học sẽ mở.' : `Còn ${C.length} phần: ${ten.join(', ')}.`}</p><button class="btn big wide" data-di>${nutDi(x)}</button>`);
  $('[data-di]', s.el).onclick = () => { sfx('tap'); s.close(true); go(`lesson-${x}?ep=${ep}`); };
}
// ---- vào thẳng một phần còn khoá (bấm lại địa chỉ cũ): đưa về Hành trình rồi nói lý do
let hen = null; export async function duocVao(ep, lv, k, thi) { const giao = laEm() ? await giaoCua(ep, lv) : []; return phanMo(ep, lv, k, giao) || (thi && k === 'quiz' && mo(ep)) ? giao : null; }
export function chan(ep, k) { hen = [ep, k]; history.replaceState(null, '', '#home'); go('home'); }

// ---------- tập mới mở
const moi = () => { const k = kho(), E = readyEps().find(e => mo(e.id) && !k.da[e.id]); if (E && (eps()[0] === E.id || lvs().some(l => Object.keys(me.done[E.id + l] || {}).length))) { k.da[E.id] = 1; save(); return moi(); } return E; }; // tập đầu và tập em đã học dở thì không cần báo
/** Gọi trước khi vẽ bản đồ: có tập vừa mở thì chọn sẵn tập đó và trả về; veXong(E) gọi sau khi bản đồ hiện. */
export function tapMoi() { if (!laEm()) return null; const E = moi(); if (E) { me.ep = E.id; me.topic = E.topic; save(); } return E || null; }
export async function veXong(e, E, i, con) {
  if (hen) { const [ep, k] = hen; hen = null; mo(ep) ? phanTo(ep, k) : khoaTo(epOf(ep)); return; } if (!E) return;
  const n = $$('.mlab', e)[i], b = n && $('b', n); if (b && !calm()) { const so = b.innerHTML; b.innerHTML = ic('lock'); await wait(550); if (!con()) return; b.innerHTML = so; b.classList.add('kh-bat'); sfx('sparkle'); if (T3.mode === 'map') T3.mapState?.go(i); mayTan(i); await wait(1250); } if (!con() || $('.sheet')) return; // em đang mở tấm khác thì để lần sau
  const k = kho(); k.da[E.id] = 1; save(); const hoTro = k.mo[E.id] && !dat(eps()[eps().indexOf(E.id) - 1]); sfx('win');
  const s = sheet(`<div class="kh-mung"><div class="kh-bia to"><img src="${cover(E)}" alt="" onerror="this.remove()"><i class="kh-o mo" aria-hidden="true">${ic('lock')}${ic('unlock')}</i></div><h2>${hoTro ? `Ba mẹ đã mở tập ${E.no}` : `Tập ${E.no} đã mở`}</h2><p class="kh-ten"><b lang="en">${esc(E.en)}</b>${[E.vi, E.place].filter(Boolean).map(x => `<span>${esc(x)}</span>`).join('')}</p><p class="kh-tease">${esc(E.tease)}</p></div><button class="btn big wide" data-di>${ic('play')}Xem phim ngay</button><button class="btn paper wide" data-x>Để sau</button>`); s.el.classList.add('kh-sh'); $('[data-di]', s.el).onclick = () => { s.close(true); go(`lesson-watch?ep=${E.id}`); };
  if (!calm()) { const r = $('.kh-o', s.el).getBoundingClientRect(), { burst } = await import('./steps/kit.js'); await wait(620); if (s.el.isConnected) burst(r.left + r.width / 2, r.top + r.height / 2, 24, undefined, 170); }
}

// ---------- bản đồ 3D: mây của Hush che các đảo chưa mở, mở tập thì mây tan
let may = null; export async function phuMay(T) {
  const S = T3.S, W = S?.set?.nodes; if (!T3.ok || T3.mode !== 'map' || !W) return; const key = T.id + S.set.now + T.eps.map(tt).join(); if (may?.key === key && may.g.parent === S.set.g) return; may?.g.removeFromParent(); may = null; const { clouds } = await import('./stage/sets.js'), { props } = await import('./stage/pack.js'), pk = await props(); if (T3.mode !== 'map' || S.set.nodes !== W) return;
  const L = [], dao = []; T.eps.forEach((E, i) => { const t = tt(E), p = W[i]?.p; if (!p || i === S.set.now || t === 'dat' || t === 'hoc' && kho().da[E.id]) return; for (const [c, x, y, z, s] of [[0, -.52, .34, .42, .62], [1, .50, .30, .36, .60], [0, .02, .62, -.45, .66]]) { L.push([c, p[0] + x, p[1] + y, p[2] + z, s, .001]); dao.push(i); } });
  if (!L.length) return; const g = clouds(pk, L); g.items.forEach((c, i) => { c.dao = dao[i]; c.x0 = c.position.x; }); S.set.g.add(g); may = { g, key };
}
const mayTan = i => { const A = may?.g.items.filter(c => c.dao === i) || []; if (!A.length) return; may.key = ''; const t0 = performance.now(), f = n => { const k = Math.min(1, (n - t0) / 1100); A.forEach((c, j) => { c.position.x = c.x0 + (j - .8) * k * 1.7; c.position.y += .006; c.scale.setScalar(Math.max(.001, .62 * (1 - k * k))); }); if (k < 1 && may) requestAnimationFrame(f); else A.forEach(c => c.removeFromParent()); }; requestAnimationFrame(f); };

// ---------- bài Thử thách
const daHoc = P => P && (P.quiz || ['words', 'listen', 'grammar'].some(k => P[k])); // tập trước mới xem phim thì chưa có gì để ôn
const truocDa = (ep, lv) => eps().slice(0, Math.max(0, eps().indexOf(ep))).reverse().map(id => { const l = [lvOf(id, lv), ...epOf(id).levels].find(l => daHoc(me.done[id + l])); return l && { id, lv: l, nho: kho().thi[id + l] || {} }; }).filter(Boolean); // các tập trước em đã học, gần nhất đứng đầu
const soCau = E => K.SO + (truocDa(E.id, lvOf(E.id)).length ? K.ON : 0);
const het = (p, ms) => Promise.race([p, wait(ms).then(() => null)]);
/** Soạn đề cho bài đang mở. de: câu của tập này (có ngay); lay(): thêm câu ôn tập trước, chờ tiếng của tập đó tối đa vài giây, không có thì thay bằng câu của tập đang học. */
export function soanThi(ctx) {
  const { epId: ep, lv } = ctx, T = kho().thi, nho = T[ep + lv] || {}, { de, du } = K.soanDe({ L: ctx.L, nho, lam: nho.n || (doneOf(ep, lv).quiz ? 1 : 0) });
  const cap = K.tapOn(truocDa(ep, lv)); ctx.onleave(() => cap.forEach(t => tiengTap.bo(t.id)));
  const lay1 = async (t, tranh) => { // câu đầu bảng mà có đủ tiếng
    const p = await pack(t.id).catch(() => null); if (!p?.lesson[t.lv]) return null; const co = {}, D = p.dict;
    for (const x of K.cauOn({ id: t.id, L: p.lesson[t.lv], P: me.done[t.id + t.lv], nho: t.nho }).slice(0, 6)) {
      if (tranh.has(x.ma)) continue; const w = norm(x.k === 'spell' ? x.w : x.k === 'mc' && !x.o[x.a].includes(' ') ? x.o[x.a] : ''), f = x.x ? D.x[x.x.split('/')[1]] ? 'extra' : '-' : w && D.w[w] && !dict.w[w] ? 'words' : ''; if (f === '-') continue;
      if (!f || (co[f] ??= await tiengTap.mo(t.id, f))) return { ...x, lv: t.lv };
    } return null;
  };
  const viecOn = (async () => { const o = [], ma = new Set(de.map(x => x.ma)); for (const t of cap) { const x = await lay1(t, ma); if (x) { o.push(x); ma.add(x.ma); } } return o; })().catch(() => []);
  return { de, cho: cap.length > 0, async lay(ms = 6000) { const on = cap.length ? await het(viecOn, ms) || [] : []; return K.tron(de, [...on, ...du.slice(0, cap.length - on.length)]); } };
}
// câu mở đầu khi em làm thẳng Thử thách mà chưa học đủ phần
export const loiVuot = (ctx, n) => { const E = sau(ctx.epId); return E && !mo(E.id) && mo(ctx.epId) && K.conLai(doneOf(ctx.epId, ctx.lv)).length ? `Đúng ngay lần đầu ${K.can(n, K.VUOT)}/${n} câu để mở ${ten(E, epOf(ctx.epId))}.` : ''; };
export const nhanOn = it => it.cu ? `Câu từ ${ten(epOf(it.cu), epOf(epNow()))}` : '';
/** Chấm và nhớ câu sai. Trả về kết quả của K.chamDe. */
export function chamThi(ctx, de, sai) {
  const { epId: ep, lv } = ctx, T = kho().thi, kq = K.chamDe(de, sai, { du: !K.conLai(doneOf(ep, lv)).length, mo: K.tapMo(me, eps(), lvs(), ep) }), ma = A => A.map(x => x.ma), cua = de.filter(x => !x.cu);
  T[ep + lv] = K.ghiNho(T[ep + lv], ma(cua), ma(cua.filter(x => sai.has(x)))); for (const id of new Set(de.filter(x => x.cu).map(x => x.cu + x.lv))) { const A = de.filter(x => x.cu + x.lv === id); T[id] = K.ghiOn(T[id], ma(A), ma(A.filter(x => sai.has(x)))); }
  if (kq.kq === 'vuot') kho().vuot[ep] = 1; save(); return kq;
}
// chưa đạt, hoặc đạt mà còn phần phải học: khen, cho thấy còn thiếu mấy câu, chỉ chỗ xem lại, làm lại bao nhiêu lần cũng được
export function hetThi(ctx, kq, P, giao) {
  const { epId: ep, lv, foot } = ctx, E = epOf(ep), gan = kq.kq === 'gan', con = K.conLai(doneOf(ep, lv)), N = sau(ep), sao = Array.from({ length: kq.tong }, (_, i) => `<li class="${i < kq.dung ? 'co' : i < kq.can ? 'can' : ''}">${ic('star')}</li>`).join('');
  const X = gan ? [] : kq.xem.filter(x => phanMo(x.cu || ep, lv, x.phan, giao)).slice(0, 3);
  P.innerHTML = `<div class="bo-in end kh-het"><h2>${gan ? 'Em đã đạt Thử thách' : kq.dung * 2 >= kq.tong ? 'Gần đạt rồi' : 'Em đã làm hết bài'}</h2><ol class="kh-sao" role="img" aria-label="Đúng ngay lần đầu ${kq.dung} trên ${kq.tong} câu">${sao}</ol><p>${gan ? `Học nốt ${con.length} phần${N ? ` là mở ${ten(N, E)}` : ''}.` : kq.dung ? `<span>Đúng ngay lần đầu <b>${kq.dung}/${kq.tong}</b></span> <span>Cần đạt <b>${kq.can}/${kq.tong}</b></span>` : `Đúng ${kq.can} câu ngay lần đầu là đạt. Em làm lại nhé.`}</p>${X.length ? `<div class="kh-xem"><b>Em ôn lại rồi làm lại nhé.</b>${X.map((x, i) => { const s = buoc(x.phan); return `<button class="btn sm paper" data-i="${i}">${ic(s.icon)}${s.name}${x.cu ? ' ' + ten(epOf(x.cu), E) : ''}</button>`; }).join('')}</div>` : ''}</div>`;
  const q = `lesson-quiz?ep=${ep}${lv === lvOf(ep) ? '' : '&lv=' + lv}${con.length ? '&thi=1' : ''}`; $$('[data-i]', P).forEach(b => b.onclick = () => { const x = X[b.dataset.i]; go(`lesson-${x.phan}?ep=${x.cu || ep}${x.cu ? '&on=1' : ''}`); });
  foot.className = 'l-foot kh-f'; foot.innerHTML = `<button class="btn paper" ${gan ? `data-lai>${ic('replay')}Làm lại` : `data-h>${ic('map')}Hành trình`}</button><button class="btn big" ${gan ? `data-tiep>${nutDi(con[0])}` : `data-lai>${ic('replay')}Làm lại`}</button>`;
  $('[data-lai]', foot).onclick = () => { sfx('tap'); go(q); }; $('[data-h]', foot)?.addEventListener('click', () => go('home')); $('[data-tiep]', foot)?.addEventListener('click', () => go(`lesson-${con[0]}?ep=${ep}`));
}

// ---------- Phụ huynh, mục Giới hạn: xem con đang ở tập nào, mở hộ một tập (hỏi lại một câu)
export function chonTap(box) {
  const A = eps(); if (A.length < 2) return box.remove(); const hoi = id => { box.hoi = id; ve(); };
  function ve() {
    kho(); box.innerHTML = `<h2>Các tập phim</h2><p>Tập sau sẽ mở khi con học xong tập trước và đạt Thử thách.</p><ul class="kh-ds">${readyEps().map(E => {
      const m = K.tapMo(me, A, lvs(), E.id), d = dat(E.id), tay = kho().mo[E.id] && !dat(A[A.indexOf(E.id) - 1]), hocRoi = lvs().some(l => Object.keys(me.done[E.id + l] || {}).length), t = d ? 'dat' : m ? 'hoc' : 'khoa', T = K.thieu(me, A, lvs(), E.id, lvOf);
      return `<li class="${t}"><i>${d ? ic('check') : m ? E.no : ic('lock')}</i><p><b lang="en">${esc(E.en)}</b><small>${esc(E.vi)}</small><small>${d ? 'Đã đạt' : tay ? 'Ba mẹ đã mở' : m ? 'Đang học' : 'Đang khoá'}</small></p>${box.hoi === E.id ? '' : !m ? `<button class="btn sm paper" data-mo="${esc(E.id)}">Mở cho con</button>` : tay && !hocRoi ? `<button class="btn sm paper" data-lai="${esc(E.id)}">Khoá lại</button>` : ''}${box.hoi === E.id ? `<div class="kh-hoi" role="alert"><p><b>Mở tập này cho con?</b>Con chưa học xong ${ten(epOf(T.hoc), E)}. Học lần lượt giúp con nhớ bài hơn.</p><button class="btn sm paper" data-khong>Để sau</button><button class="btn sm jade" data-co>Mở tập này</button></div>` : ''}</li>`;
    }).join('')}</ul>`;
    $$('[data-mo]', box).forEach(b => b.onclick = () => { sfx('tap'); hoi(b.dataset.mo); $('[data-khong]', box)?.focus({ preventScroll: true }); }); $('[data-khong]', box)?.addEventListener('click', () => hoi(null)); $('[data-co]', box)?.addEventListener('click', () => { kho().mo[box.hoi] = 1; save(); sfx('ok'); toast('Đã mở tập. Con có thể xem ở Hành trình.'); hoi(null); });
    $$('[data-lai]', box).forEach(b => b.onclick = () => { delete kho().mo[b.dataset.lai]; delete kho().da[b.dataset.lai]; save(); sfx('tap'); ve(); });
  } ve();
}
