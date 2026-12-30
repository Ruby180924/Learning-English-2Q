// Phụ huynh: Tuần này · Nghe cùng con · Tối nay · Giới hạn. Đọc trong 2 phút, không cần biết tiếng Anh.
import { $, $$, ic, esc, logo, me, save, store, toast, sfx, url, norm, viOf, speak, audioOn, wait, epOf, lvOf, doneOf, levels } from '../ui.js';
import * as V from '../speech.js';
import { app } from '../app.js';
import { works } from '../mywork.js';
import { xong, chonTap } from '../khoa-man.js';

const TABS = [['week', 'Tuần này', 'cal'], ['listen', 'Cùng nghe', 'ear'], ['tonight', 'Tối nay', 'bulb'], ['limits', 'Giới hạn', 'clock']];
const SKILL = {
  listen: { n: 'Nghe', ok: 'Con nghe hiểu câu ngắn mà không cần nhìn chữ.', tip: 'Bật lại phim lúc ăn tối để con nghe mà không nhìn màn hình.' },
  speak: { n: 'Nói', ok: 'Con mạnh dạn nói theo nhân vật, phát âm rõ.', tip: 'Mỗi tối, dành 1 phút cùng con nói theo 8 câu trong phim.', go: ['listen', 'Mở Cùng nghe'] },
  read: { n: 'Đọc', ok: 'Con tự đọc được các trang truyện của tập này.', tip: 'Nhờ con đọc to một trang truyện cho cả nhà nghe.' },
  write: { n: 'Viết', ok: 'Con viết được câu đủ ý về chính mình.', tip: 'Nhờ con viết 2 câu tiếng Anh rồi dán lên tủ lạnh.' },
  grammar: { n: 'Ngữ pháp', ok: 'Con đặt câu đúng và thường dùng đúng động từ.', tip: 'Nhờ con đọc to ba câu trong phần Ngữ pháp.', go: ['tonight', 'Xem câu hỏi'] },
  words: { n: 'Từ mới', ok: 'Con nhớ nhanh các từ mới trong truyện.', tip: 'Chạm vào từng từ bên dưới rồi đố con nói nghĩa tiếng Việt.' },
};
// ---- phần viết riêng cho từng phim nằm ở ô "parent" của content/<mã>.lesson.json: can, track, tonight, tips, who, tip, draw, find.
// Phim chưa có ô này thì ghép từ lời thoại, phần Nói và từ mới của chính phim đó
const SUN = '#ffc02e', CORAL = '#ff9d87', BLUE = '#b9e4f5', BG3 = [SUN, CORAL, BLUE], WHEN = ['Bữa cơm gia đình', 'Lúc cả nhà ngồi chơi', 'Trước giờ đi ngủ'], WHO = { nar: 'Người kể', quan: 'Quân', queenie: 'Queenie', quy: 'Rùa Quy', hush: 'Hush', mother: 'Người mẹ', farmer: 'Bác nông dân', envoy: 'Sứ giả', king: 'Nhà vua', smith: 'Thợ rèn', foe: 'Lính giặc' };
async function about(lv) {
  const { beatsOf } = await import('../app.js'), L = app.lesson, J = L[lv], Z = L.parent || {}, Q = Z[lv] || {}, B = beatsOf(lv), cast = app.ep.scenes.flatMap(s => s.beats.map(b => s.cast?.[b.w]?.m || b.w)), said = B.map((_, i) => i).filter(i => B[i].who !== 'nar'), S = said.length > 3 ? said : B.map((_, i) => i), n = Math.min(8, S.length), sp = J.speak || {}, l = sp.lines?.[0], w = J.words[0], X = x => x ? [x] : undefined;
  const track = (Q.track || []).filter(x => B[x[0]]), turns = sp.call?.turns || [], ask = turns.length ? turns.slice(0, 3).map(t => ({ en: t.q, vi: t.vi, s: X(t.x), m: sp.call.who, o: (t.hint || []).map(h => [h, '']), pr: [t.ok, t.okv, X(t.xok)] })) : (sp.lines || []).slice(0, 3).map(l => ({ en: l.t, vi: l.vi, s: X(l.x), m: l.who || sp.role, o: [[l.t, l.vi, X(l.x)]], pr: ['Great job!', 'Làm tốt lắm!', X(L.praise?.p1)] }));
  return { B, can: Q.can || (l ? { en: l.t, vi: l.vi, s: X(l.x) } : { en: w.s, vi: w.sv, s: X(w.x) }), track: track.length ? track : Array.from({ length: n }, (_, k) => { const i = S[Math.round(k * (S.length - 1) / Math.max(1, n - 1))]; return [i, cast[i] === 'nar' ? 'quy' : cast[i], 'idle', BG3[k % 3]]; }), tonight: (Q.tonight?.length ? Q.tonight : ask).map((q, i) => ({ when: WHEN[i % 3], bg: BG3[i % 3], ...q })), tips: Q.tips || {}, who: { ...WHO, ...L.names, ...Z.who }, tip: Z.tip || {}, draw: Z.draw, find: Z.find };
}
// phòng khi chưa có content/class.json
const SAMPLE = { nick: 'Mây', hero: 'quan', lv: 'a', days: [12, 0, 15, 18, 10, 0, 20, 14, 16, 0, 22, 15, 9, 18], skills: { listen: 88, speak: 58, read: 74, write: 66, grammar: 79, words: 83 }, stars: 17, missed: ['horse', 'rice', 'village'], writing: 'I can swim. I can’t fly.', note: 'Con đã mạnh dạn hơn khi nói theo Gióng. Tuần tới, con thử đọc rõ âm s ở cuối từ nhé.' };
const DEF = { max: 0, goal: 15, days: 5, quiet: { on: false, from: '20:30', to: '06:00' } };
export const limits = () => { const l = store.get('limits', {}); return { ...DEF, ...l, quiet: { ...DEF.quiet, ...l.quiet } }; };

// ---- ba hàm cho khung bài học (js/app.js): tick đếm phút học, rest cho biết khi nào cần nghỉ, nap vẽ màn nghỉ
const iso = (d = new Date()) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`, mins = s => { const [a, b] = s.split(':'); return a * 60 + +b; }, hm = m => { m = (m + 1440) % 1440; return `${String(m / 60 | 0).padStart(2, '0')}:${String(m % 60).padStart(2, '0')}`; };
export function tick(min = 1) { const M = store.get('minutes', {}), k = iso(); M[k] = +((M[k] || 0) + min).toFixed(2); return store.set('minutes', M)[k]; }
export function rest(now = new Date()) {
  if (['parent', 'teacher'].includes(me.role)) return null;
  const L = limits(), used = store.get('minutes', {})[iso(now)] || 0, t = now.getHours() * 60 + now.getMinutes(), a = mins(L.quiet.from), b = mins(L.quiet.to);
  if (L.quiet.on && (a < b ? t >= a && t < b : t >= a || t < b)) return { why: 'quiet', title: 'Quy đi ngủ rồi', text: `Em nghỉ nhé. Từ ${L.quiet.to} em học tiếp nhé.` };
  if (L.max && used >= L.max) return { why: 'max', title: 'Hôm nay đủ rồi', text: `Em đã học ${Math.round(used)} phút. Mai em học tiếp nhé.` }; return null;
}
export async function nap(setView, T3, stop) {
  const q = stop.why === 'quiet', bg = q ? '#2c2453' : SUN, e = await setView(`<div class="nap ${q ? 'night' : ''}" style="--b:${bg}"><div class="p3d"></div>${q ? ZZ : ''}<div class="ntx"><h1>${stop.title}</h1><p>${stop.text}</p><a class="btn big paper" href="#home">Hành trình</a></div></div>`, 'nap-scr');
  if (!T3.init()) return; T3.mount($('.p3d', e)); T3.S.run(); const A = (await T3.show('quy', { spin: false, bg, act: q ? 'sit' : 'wave', cam: innerWidth > innerHeight ? [-.95, .85, 3.9, -.95, .62, 0, 27] : [0, 1.0, 4.1, 0, .62, 0, 21] }))?.userData.actor;
  if (!q || !A) return; if (e.isConnected) { A.face('shut', 'tiny'); A.look.set(.1, .26); addEventListener('hashchange', () => { A.face('open', 'smile'); A.look.set(0, 0); }, { once: true }); }
}
const ZZ = '<div class="zz" aria-hidden="true"><b>z</b><b>z</b><b>z</b></div>';

const dumb = () => { const v = window.speechSynthesis?.getVoices(); return !v || v.length > 0 && !v.some(x => /^en/i.test(x.lang)); };
// ---- âm thanh: cả đoạn thu sẵn hoặc một phần của nó; không có thì dùng giọng của máy
const say = (en, s, o = {}) => { audioOn(); const t = en.replace(/’/g, "'"); if (!s) { V.hush(); if (dumb()) { toast('Máy này chưa có giọng đọc tiếng Anh'); return Promise.resolve(false); } return speak(t, { rate: .85 * (o.rate || 1) }); } return V.say({ x: app.lesson?.home?.[s[0]] || s[0], t }, { ...o, from: s[1] || 0, to: s[2] }); }, word = (w, o) => { audioOn(); return V.say({ w: norm(w), t: w }, o); };

// ---- số liệu của con: mẫu của lớp + kết quả thật trên máy này
async function kid(c) {
  const K = await fetch(url('content/class.json')).then(r => r.ok ? r.json() : null).catch(() => null), lv = c.app.lv, P = { ...SAMPLE, ...(K?.pupils?.find(p => p.lv === me.lv) || K?.pupils?.[0] || {}) }, D = doneOf(c.app.id, lv), A = await about(lv), n = Object.keys(D).length, wiped = !!store.get('wiped'), M = store.get('minutes', {});
  const sk = {}; for (const k in SKILL) { let v = +(P.skills?.[k] ?? 60); if (v <= 1) v *= 100; else if (v <= 5) v *= 20; const st = D[k]; sk[k] = st ? [0, 45, 72, 96][st] : wiped ? null : Math.round(v); }
  const days = Array.from({ length: 14 }, (_, i) => { const d = new Date(); d.setDate(d.getDate() - 13 + i); return { d, m: Math.round(M[iso(d)] ?? (wiped ? 0 : +(P.days?.[i] ?? 0))) }; });
  const w = store.get('writing'), pick = x => !x ? '' : typeof x === 'string' ? x : Array.isArray(x) ? pick(x.at(-1)) : x.text || x.t || pick(x[lv]) || pick(Object.values(x).at(-1)); const W = Object.entries(me.words).filter(x => !x[1].demo), mine = W.sort((a, b) => (b[1].at || 0) - (a[1].at || 0)).map(x => x[0]).filter(viOf);
  const missed = [...new Set([].concat(W.filter(x => x[1].miss > 0).sort((a, b) => b[1].miss - a[1].miss).map(x => x[0]), store.get('missed', []) || [], wiped ? [] : P.missed || []).map(x => norm(x?.w || x)).filter(x => x && viOf(x)))].slice(0, 4), own = me.name && me.name !== 'Bạn nhỏ';
  const all = works() || (K?.assign || []).map(x => ({ ...x, due: iso(new Date(Date.now() + x.due * 864e5)) })), mineA = wiped ? [] : all.filter(x => !x.to?.length || x.to.includes(P.id)), left = mineA.filter(x => !x.done?.includes(P.id) && !(epOf(x.ep) && x.steps.every(k => doneOf(x.ep, lvOf(x.ep, x.lv || me.lv))[k]))).sort((a, b) => a.due < b.due ? -1 : 1), note = store.get('tnotes', []).find(x => x.pid === P.id)?.text;
  return { A, left, given: mineA.length, own, look: P, nick: own ? me.name : wiped ? 'Con' : P.nick, cls: wiped ? '' : K?.class?.name || '', lv, D, n, wiped, empty: wiped && !n && !mine.length, days, sk, stars: n ? Object.values(D).reduce((a, b) => a + b, 0) : wiped ? 0 : +P.stars || 0, real: n > 0, words: mine.length ? mine : wiped ? [] : c.app.lesson[lv].words.map(x => x.w), missed: missed.length ? missed : wiped ? [] : c.app.lesson[lv].words.slice(0, 2).map(x => x.w), writing: String(pick(w?.[c.app.id + lv] || (w?.[lv]?.ep === c.app.id && w[lv]) || w) || (wiped ? '' : P.writing) || '').trim(), note: wiped ? '' : note || P.note || '' };
}

// ---- khung 3D trong một ô; cam: [máy tính, điện thoại]
function stage(c, host) {
  const { T3 } = c; let cur = '', A = null, cam = [0, 0, 0, 0, 0, 0, 30], C, see = true; const fit = () => { if (!C) return; const a = host.clientWidth / Math.max(1, host.clientHeight), tall = host.closest('.hero') ? innerWidth <= 860 : a < 1.15, s = tall ? C[1] : C[0]; for (let i = 0; i < 7; i++) cam[i] = s[i] ?? 30;
    if (tall && a > .7 && host.closest('.hero')) cam[6] = Math.atan(Math.tan(cam[6] * Math.PI / 360) * 2.1 / Math.min(2.1, Math.max(1, 1.45 / a))) * 360 / Math.PI; }; // máy tính bảng dọc: giữ nhân vật cao bằng trên điện thoại
  const ro = new ResizeObserver(fit); ro.observe(host); const io = new IntersectionObserver(x => { see = x[0].isIntersecting; if (T3.S && host.isConnected) see ? T3.S.run() : T3.S.stop(); }, { rootMargin: '40px' }); io.observe(host);
  c.onleave(() => { V.hush(); ro.disconnect(); io.disconnect(); const s = document.getElementById('stage3d'); if (s) { document.getElementById('app').prepend(s); s.style.display = 'none'; s.classList.remove('soft'); } T3.S?.stop(); });
  return {
    get actor() { return A; }, async show(name, o = {}) {
      if (!T3.init()) { host.style.background = o.bg; host.innerHTML = `<img alt="" src="${url('img/lv-a.webp')}">`; return; } if (o.cam) C = o.cam; fit(); const key = name + (o.bg || '');
      if (key === cur && A?.action) { A.action(o.act || 'idle', { restart: true }); return A; } cur = key; if (!host.contains(document.getElementById('stage3d'))) T3.mount(host); if (see) T3.S.run(); const g = await T3.show(name, { spin: false, bg: o.bg, act: o.act || undefined, cam, ry: o.ry, s: o.s }); if (g) A = g.userData.actor; return A;
    },
  };
}
const head = (tags, title) => `<div class="p-top"><div class="p-tags">${tags}</div><button class="btn paper round sm p-swap" data-swap aria-label="Đổi vai">${ic('swap')}</button></div>${title ? `<h1>${title}</h1>` : ''}`;
const DID = { watch: 'Con đã xem phim của tập này.', sound: 'Con đã luyện các âm khó của tập này.', quiz: 'Con đã hoàn thành phần Thử thách của tập này.' };
const STEP = { watch: 'Xem phim', words: 'Từ mới', listen: 'Nghe', sound: 'Phát âm', speak: 'Nói', read: 'Đọc', grammar: 'Ngữ pháp', write: 'Viết', quiz: 'Thử thách' }, dm = s => { const d = new Date(s + 'T12:00'); return `${d.getDay() ? 'thứ ' + ['Hai', 'Ba', 'Tư', 'Năm', 'Sáu', 'Bảy'][d.getDay() - 1] : 'Chủ nhật'}, ${d.getDate()}/${d.getMonth() + 1}`; };
const wday = d => d.getDay() ? 'T' + (d.getDay() + 1) : 'CN';

export async function open(c) {
  const sub = TABS.some(t => t[0] === c.sub) ? c.sub : 'week', at = location.hash, K = await kid(c); if (location.hash !== at) return;
  const e = await c.setView(`<div class="desk parent p-${sub}"><nav aria-label="Các mục cho phụ huynh"><div class="p-brand">${logo(46)}<b>2Q English<small>Phụ huynh</small></b></div>${TABS.map(([k, n, i]) => `<button data-t="${k}" class="${k === sub ? 'on' : ''}" ${k === sub ? 'aria-current="page"' : ''}>${ic(i)}<span>${n}</span></button>`).join('')}<div class="p-side"><p><b>${esc(K.nick)}</b><small>${esc(K.cls || 'Học trên máy này')}</small></p><button data-swap>${ic('swap')}<span>Đổi vai</span></button></div></nav><main class="p-main"></main></div>`, 'parent-scr');
  $$('[data-t]', e).forEach(b => b.onclick = () => { if (b.dataset.t !== sub) { sfx('tap'); c.go('parent-' + b.dataset.t); } });
  e.addEventListener('click', v => { const x = v.target.closest('[data-swap],[data-go]'); if (!x) return; if (x.dataset.go) { sfx('tap'); c.go('parent-' + x.dataset.go); } else { me.role = null; save(); c.go('start'); } });
  await ({ week, listen, tonight, limits: limit })[sub](c, $('main', e), K);
}

// ================= Tuần này
const trend = (K, [k, v]) => { const H = K.wiped ? [] : [...(K.look.hist?.[k] || []).slice(-4, -1), v]; return H.length < 3 ? '' : `<figure class="trend" role="img" aria-label="Điểm bốn tuần gần đây: ${H.join(', ')} trên 100">${H.map((x, i) => `<i style="--h:${x}%"${i === H.length - 1 ? ' class="on"' : ''}>${i === H.length - 1 ? `<b>${x}</b>` : ''}</i>`).join('')}<figcaption>4 tuần qua</figcaption></figure>`; };
const toKid = (c, m) => $$('[data-stu]', m).forEach(b => b.onclick = () => { me.role = 'student'; save(); c.go(b.dataset.stu); });
async function week(c, m, K) {
  const L = limits(), W = K.days.slice(7), P = K.days.slice(0, 7), sum = a => a.reduce((s, x) => s + x.m, 0), tot = sum(W), df = tot - sum(P), top = Math.max(L.goal * 1.5, ...W.map(x => x.m)) * 1.08, met = W.filter(x => x.m >= L.goal).length;
  const S = Object.entries(K.sk).filter(x => x[1] != null).sort((a, b) => b[1] - a[1]), hi = S[0], lo = S.at(-1), can = K.A.can, spoke = K.D.speak || !K.real, nx = Object.keys(STEP).find(k => !xong(K.D, k)), last = Object.keys(K.D).at(-1);
  // hai ô: phần con làm tốt, phần nên làm tiếp. Mới học ít phần thì nói đúng phần đã học và phần kế tiếp
  const A = hi ? { k: S.length > 1 ? 'Điểm mạnh' : 'Đã học', h: SKILL[hi[0]].n, p: hi[1] < 65 ? 'Con đã làm quen. Con có thể ôn lại để nhớ lâu hơn.' : SKILL[hi[0]].ok, t: trend(K, hi) } : { k: 'Đã học', h: STEP[last], p: DID[last] || '', t: '' };
  const B0 = lo && SKILL[lo[0]], B = S.length > 1 || !nx ? { k: lo?.[1] >= 90 ? 'Phần ôn thêm' : 'Phần nên ôn', h: B0.n, p: K.A.tips[lo[0]] || B0.tip, t: trend(K, lo), b: B0.go ? `<button class="btn paper sm" data-go="${B0.go[0]}">${B0.go[1]}</button>` : '' } : { k: 'Phần tiếp theo', h: STEP[nx], p: `Con đã xong ${Object.keys(STEP).filter(k => xong(K.D, k)).length} trên 9 phần của tập này.`, t: '', b: `<button class="btn paper sm" data-stu="lesson-${nx}">${ic('play')}Mở bài</button>` };
  if (K.empty) { m.innerHTML = `<section class="pb hero only" style="--b:#ffc02e"><div class="p3d"></div><div class="htx">${head('<span class="tag">Chưa có kết quả</span>', 'Con chưa học bài nào')}<p class="p-lead">Kết quả học của con trên máy này sẽ hiện ở đây.</p><button class="btn red big ask1" data-stu="home">${ic('play')}Mở bài</button></div></section>`; toKid(c, m); return stage(c, $('.p3d', m)).show('hero', { bg: '#ffc02e', act: 'wave', cam: CAMH }); }
  m.innerHTML = `
  <section class="pb hero" style="--b:${SUN}"><div class="p3d"></div><button class="poke" aria-label="Chạm để ${esc(K.nick)} vẫy tay"></button><div class="htx">${head(`<span class="tag">${esc(K.nick)}${K.cls ? ' · ' + esc(K.cls) : ''}</span>${K.wiped ? '' : '<span class="tag">Dữ liệu mẫu</span>'}`, spoke ? 'Tuần này con\xa0nói\xa0được' : 'Câu của tuần này')}<div class="p-say"><button class="btn red round" data-say aria-label="Nghe câu này">${ic('sound')}</button><p><b lang="en">${esc(can.en)}</b><span>${esc(can.vi)}</span></p></div><button class="btn plum ask1" data-go="tonight">${ic('bulb')}Hỏi con tối nay</button></div></section>
  <div class="p-row r1"><section class="pb chart" style="--b:#fbf0d6"><header><h2><b>${tot}</b> phút học</h2><p>7 ngày qua${!sum(P) ? '' : df > 0 ? `, hơn tuần trước ${df} phút` : df < 0 ? `, ít hơn tuần trước ${-df} phút` : ', bằng tuần trước'}</p></header>
    <div class="bars" role="img" aria-label="Phút học từng ngày: ${W.map(x => `${wday(x.d)} ${x.m} phút`).join(', ')}. Mục tiêu mỗi ngày ${L.goal} phút.">${W.map((x, i) => `<div class="${x.m >= L.goal ? 'met' : ''} ${i === 6 ? 'now' : ''}"><i style="--h:${(x.m / top * 100).toFixed(1)}%;--i:${i}" class="${x.m / top < .16 ? 'low' : ''}"><b>${x.m || ''}</b></i><span>${i === 6 ? 'Nay' : wday(x.d)}</span></div>`).join('')}<em style="--h:${(L.goal / top * 100).toFixed(1)}%"><span>Mục tiêu<br>${L.goal} phút</span></em></div></section>
   <section class="pb stars" style="--b:#0b6f65"><div class="bigstar">${ic('star')}<b>${K.stars}</b></div><p>${K.real || K.stars <= 27 ? 'sao trên 27 sao của tập này' : 'sao con đã nhận'}</p><p class="metd">${Array.from({ length: L.days }, (_, i) => `<span class="${i < met ? 'on' : ''}">${ic(i < met ? 'check' : 'drum')}</span>`).join('')}</p><p>${met >= L.days ? 'Đạt mục tiêu tuần này' : `${met} trên ${L.days} ngày đủ ${L.goal} phút`}</p></section></div>
  <div class="p-row r2">${hi || last ? `<section class="pb skill" style="--b:#8fd06f"><div><p class="k">${A.k}</p><h2>${A.h}</h2><p>${A.p}</p></div>${A.t}</section>` : ''}<section class="pb skill" style="--b:#8fd3f2"><div><p class="k">${B.k}</p><h2>${B.h}</h2><p>${B.p}</p>${B.b}</div>${B.t}</section></div>
  ${K.words.length ? `<section class="pb words" style="--b:#e4dcf5"><h2>Từ con đã học</h2><div class="wl">${K.words.slice(0, 12).map(w => `<button class="wt" data-w="${esc(w)}"><b lang="en">${esc(w)}</b><span>${esc(viOf(w))}</span>${ic('sound')}</button>`).join('')}</div>${K.words.length > 12 ? `<p class="muted">và ${K.words.length - 12} từ nữa</p>` : ''}</section>` : ''}
  <div class="p-row r2">${K.note ? `<section class="pb note" style="--b:#ffd3de"><h2>Lời giáo viên</h2><blockquote>${esc(K.note)}</blockquote>${K.given ? `<p class="due">${K.left.length ? `${ic('cal')}<span>Bài được giao${epOf(K.left[0].ep) && K.left[0].ep !== c.app.id ? ` (${esc(epOf(K.left[0].ep).en)})` : ''}: ${K.left[0].steps.map(k => STEP[k] || k).join(', ')}. Hạn ${dm(K.left[0].due)}.</span>` : `${ic('check', 'color:var(--jade-d)')}<span>Con đã làm xong bài được giao.</span>`}</p>` : ''}</section>` : ''}${K.writing ? `<section class="pb wrote" style="--b:#fffdf6"><h2>Con viết</h2><p lang="en">${esc(K.writing)}</p></section>` : ''}</div>`;
  toKid(c, m); const s = stage(c, $('.p3d', m)); $('[data-say]', m).onclick = async () => { const a = s.actor; a?.action('talk'); const ok = await say(can.en, can.s, { ontime: () => a && (a.talk = V.level()) }); if (a) { a.talk = 0; a.action(ok ? 'cheer' : 'idle'); if (ok) { await wait(1600); a.act === 'cheer' && a.action('idle'); } } };
  $$('[data-w]', m).forEach(b => b.onclick = () => { word(b.dataset.w); b.classList.remove('hit'); void b.offsetWidth; b.classList.add('hit'); }); let k = 0; $('.poke', m).onclick = () => { sfx('sparkle'); s.actor?.action(['jump', 'cheer', 'clap', 'wave'][k++ % 4], { restart: true }); clearTimeout(s.t); s.t = setTimeout(() => s.actor?.action('idle'), 2200); };
  const a = await s.show(K.own || K.real ? 'hero' : K.look.hero || 'hero', { bg: SUN, act: 'wave', cam: CAMH, s: 1.1 }); setTimeout(() => a?.act === 'wave' && a.action('idle'), 4200);
}
const CAMH = [[-.95, .85, 3.8, -.95, .56, 0, 22.4], [0, 1.15, 3.9, 0, .87, 0, 18]];

// ================= Nghe cùng con
async function listen(c, m, K) {
  const lv = K.lv, { track: T, B, who: WH, tip: TIP } = K.A, N = T.length; let i = 0, on = false, tok = 0, slow = false, raf = 0;
  const sent = w => { for (const l of [lv, ...Object.keys(c.app.tl)]) { const x = c.app.lesson[l].words.find(x => x.w === w); if (x) return x; } };
  m.innerHTML = `
  <section class="pb player" style="--b:#2c2453"><div class="p3d"></div><div class="ptx">${head(`<span class="tag" data-who></span><span class="tag">1 phút</span>`)}<div class="segs">${T.map((_, j) => `<button data-j="${j}" aria-label="Câu ${j + 1}"><i></i></button>`).join('')}</div><div class="pcap"><p class="sub" lang="en"></p><p class="pvi"></p></div><p class="echo" aria-live="polite"><span></span></p><div class="pctl"><button class="btn paper round" data-prev aria-label="Câu trước">${ic('back')}</button><button class="btn big" data-play></button><button class="btn paper round" data-next aria-label="Câu sau">${ic('next')}</button><button class="btn plum sm" data-slow aria-pressed="false">${ic('slow')}Chậm</button></div></div></section>
  ${K.missed.length ? `<h2 class="p-h">Từ con cần ôn</h2><div class="hard n${K.missed.length}">${K.missed.map((w, j) => { const x = sent(w); return `<article class="pb" style="--b:${['#ffd36b', '#ffb9ab', '#a9dff5', '#bfe5a4'][j % 4]}"><button class="hw" data-w="${esc(w)}"><b lang="en">${esc(w)}${ic('sound')}</b><span>${esc(viOf(w))}</span></button><button class="btn paper sm" data-s="${esc(w)}">${ic('slow')}Chậm</button><p>${TIP[w] || 'Nghe chậm hai lần rồi nói theo.'}</p>${x ? `<button class="hx" data-x="${x.x}" data-t="${esc(x.s)}">${ic('sound')}<span><b lang="en">${esc(x.s)}</b><small>${esc(x.sv || '')}</small></span></button>` : ''}</article>`; }).join('')}</div>` : ''}
  <div class="p-row r3"><section class="pb how" style="--b:#fbf0d6"><h2>Phần Nói của con</h2><ol><li>${ic('ear')}<p><b>Nghe câu mẫu</b>Con có thể nghe nhiều lần.</p></li><li>${ic('mic')}<p><b>Nói theo</b>Con bấm micro rồi nói.</p></li><li>${ic('star')}<p><b>Ba mức nhận xét</b><span class="lv3"><i class="g">Rất rõ</i><i class="y">Gần được</i><i class="b">Nghe lại</i></span>Sau hai lần thử, con học tiếp.</p></li></ol></section>
  <section class="pb priv" style="--b:#0b6f65">${nomic}<h2>Không lưu tiếng nói</h2><p>Trình duyệt chuyển lời con thành chữ. Ứng dụng chỉ lưu mức con đạt. Trên Chrome, Google thực hiện bước này.</p><p>Đôi khi con có thể nghe lại giọng mình. Bản ghi tạm bị xóa khi con chuyển câu.</p></section></div>`;
  const s = stage(c, $('.p3d', m)), cap = $('.sub', m), vi = $('.pvi', m), eb = $('.echo', m), pb = $('[data-play]', m), seg = $$('.segs i', m); c.onleave(() => { tok++; on = false; cancelAnimationFrame(raf); });
  const ui = () => { pb.innerHTML = on ? ic('pause') + 'Dừng' : ic(i >= N ? 'replay' : 'play') + (i >= N ? 'Nghe lại' : i ? 'Tiếp tục' : 'Cùng nghe'); seg.forEach((x, j) => x.style.width = j < i ? '100%' : '0'); $('[data-prev]', m).disabled = i <= 0; $('[data-next]', m).disabled = i >= N - 1; };
  const paint = j => { const [n] = T[Math.min(j, N - 1)], b = B[n]; $('[data-who]', m).textContent = WH[b.who] || 'Người kể'; cap.innerHTML = b.en.split(' ').map((w, q) => `<button class="past" data-q="${q}">${esc(w)}</button>`).join(''); vi.textContent = b.vi; eb.className = 'echo'; return b; };
  const pose = j => { const [, md, act, bg] = T[Math.min(j, N - 1)]; return s.show(md, { bg, act, cam: CAMP[md] || CAMP.giong }); };
  const until = (ms, my, f) => new Promise(r => { const t0 = performance.now(), g = n => { if (my !== tok) return r(false); const k = (n - t0) / ms; f(Math.min(1, k)); if (k >= 1) return r(true); raf = requestAnimationFrame(g); }; raf = requestAnimationFrame(g); });
  async function play() {
    if (i >= N) i = 0; on = true; const my = ++tok; ui(); audioOn();
    while (my === tok && i < N) {
      const b = paint(i), ws = $$('button', cap), sg = seg[i], r = slow ? .75 : 1; ui(); await Promise.all([pose(i), V.clipOf({ beat: b, lv })]); if (my !== tok) return; const A = s.actor; ws.forEach(x => x.className = 'next');
      await V.say({ beat: b, lv }, { rate: r, onword: q => my === tok && ws.forEach((x, j) => x.className = q < 0 || j < q ? 'past' : j === q ? 'now' : 'next'), ontime: t => { if (my !== tok || t < 0) return; sg.style.width = Math.min(1, t / b.d) * 45 + '%'; if (A && 'talk' in A && b.who !== 'nar') A.talk = V.level(); } }); if (A) A.talk = 0; if (my !== tok) return; ws.forEach(x => x.className = 'past');
      eb.className = 'echo on'; $('span', eb).textContent = 'Đến lượt con và ba mẹ nói'; await until((b.d * 1.2 / r + 1.2) * 1000, my, k => { eb.style.setProperty('--k', 1 - k); sg.style.width = 45 + k * 55 + '%'; }); if (my !== tok) return; eb.className = 'echo'; i++; ui();
    }
    if (my !== tok) return; on = false; ui(); sfx('star'); cap.innerHTML = '<button class="past">Great job!</button>'; vi.innerHTML = `Đã nghe xong 1 phút. Ba mẹ hãy khen con.<button class="btn paper sm" data-go="tonight">${ic('bulb')}Hỏi con tối nay</button>`; say('Great job!', ['p1']); s.actor?.action?.('cheer');
  }
  const pause = () => { tok++; on = false; V.hush(); if (s.actor) s.actor.talk = 0; eb.className = 'echo'; ui(); }, jump = j => { const was = on; pause(); i = Math.max(0, Math.min(N - 1, j)); paint(i); ui(); was ? play() : pose(i); };
  pb.onclick = () => on ? pause() : play(); $('[data-prev]', m).onclick = () => jump(i - 1); $('[data-next]', m).onclick = () => jump(i + 1); $$('[data-j]', m).forEach(b => b.onclick = () => jump(+b.dataset.j)); $('[data-slow]', m).onclick = v => { slow = !slow; v.currentTarget.setAttribute('aria-pressed', slow); v.currentTarget.classList.toggle('on', slow); };
  cap.onclick = v => { const x = v.target.closest('[data-q]'); if (!x) return; if (on) pause(); const w = x.textContent; word(w.replace(/[.,!?]/g, '')); $$('button', cap).forEach(y => y.classList.toggle('pick', y === x)); vi.innerHTML = `<b lang="en">${esc(w.replace(/[.,!?]/g, ''))}</b> ${esc(viOf(w) || 'chưa có nghĩa')}`; };
  $$('[data-w]', m).forEach(b => b.onclick = () => { if (on) pause(); word(b.dataset.w); }); $$('[data-s]', m).forEach(b => b.onclick = () => { if (on) pause(); word(b.dataset.s, { rate: .6 }); }); $$('[data-x]', m).forEach(b => b.onclick = () => { if (on) pause(); say(b.dataset.t, [b.dataset.x]); }); paint(0); ui(); await pose(0);
}
const CAMP = { giongkid: [[-.16, .7, 3.4, -.16, .47, 0, 22], [0, .7, 3.4, 0, .40, 0, 14]], giong: [[0, .85, 3.4, 0, .64, 0, 29], [0, .85, 3.4, 0, .66, 0, 21.5]], smallbig: [[-.1, .85, 3.4, -.1, .66, 0, 31], [-.1, .85, 3.4, -.1, .66, 0, 24]], horse: [[-.12, .98, 3.7, -.12, .66, 0, 30], [0, .95, 3.7, 0, .60, 0, 23]] };
const nomic = `<svg class="nomic" viewBox="0 0 64 64" aria-hidden="true"><rect x="23" y="8" width="18" height="31" rx="9" fill="#ffc02e"/><path d="M14 31a18 18 0 0 0 36 0M32 49v8" fill="none" stroke="#ffc02e" stroke-width="5" stroke-linecap="round"/><path d="M10 10 54 54" stroke="#0b6f65" stroke-width="13"/><path d="M10 10 54 54" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>`;

// ================= Tối nay
async function tonight(c, m, K) {
  const Q = K.A.tonight, { draw: DR, find: FI } = K.A, ST = DR?.steps || []; let q = Math.max(0, Math.min(store.get('askq', 0), Q.length - 1));
  m.innerHTML = `
  <section class="pb hero ask"><div class="p3d"></div><div class="htx">${head(`<span class="nums" role="group" aria-label="Câu hỏi">${Q.map((_, j) => `<button data-q="${j}">Câu ${j + 1}</button>`).join('')}</span>`)}<p class="tag" data-when></p><h1 lang="en"></h1><p class="p-lead"></p><div class="p-btns"><button class="btn red big" data-hear>${ic('sound')}Nghe câu hỏi</button><button class="btn paper round" data-slow aria-label="Nghe chậm">${ic('slow')}</button></div></div></section>
  <div class="p-row r1 ans"><section class="pb" style="--b:#e4dcf5"><h2>Câu trả lời mẫu</h2><div class="al"></div></section><section class="pb praise" style="--b:#b52f23"><h2>Khen con</h2><button class="pr"></button><p>Khi con trả lời xong, ba mẹ khen và đập tay với con.</p><h3>Gợi ý khi con bí</h3><p>Ba mẹ bấm Nghe lại rồi cùng con nói một lượt. Không cần sửa từng từ.</p></section></div>
  ${ST.length || FI ? `<section class="pb draw" style="--b:#fbf0d6">${ST.length ? `<header><h2>${esc(DR.title)}</h2><p>Chuẩn bị giấy và bút màu. Ở mỗi bước, vẽ thêm phần màu đỏ rồi cả nhà nói một câu.</p></header><ol>${ST.map((x, j) => `<li><svg viewBox="8 6 258 184" role="img" aria-label="Bước ${j + 1}: ${esc(x.n)}">${ST.slice(0, j).map(y => `<g class="old">${y.d}</g>`).join('')}<g class="new">${x.d}</g></svg><p><b>${j + 1}. ${esc(x.n)}</b></p><button data-h="${j}"><i>${ic('sound')}</i><span><b lang="en">${esc(x.en)}</b><small>${esc(x.vi)}</small></span></button></li>`).join('')}</ol>` : ''}${FI ? `<div class="more"><p><b>${esc(FI.title)}</b>${esc(FI.note)}</p><button class="hx" data-b>${ic('sound')}<span><b lang="en">${esc(FI.w)}</b><small>${esc(FI.vi)}</small></span></button></div>` : ''}</section>` : ''}`;
  const s = stage(c, $('.p3d', m)), H = $('.ask', m); const show = async () => {
    const x = Q[q]; store.set('askq', q); H.style.setProperty('--b', x.bg); $('h1', H).textContent = x.en; $('.p-lead', H).textContent = x.vi; $('[data-when]', H).textContent = x.when; $$('[data-q]', H).forEach((b, j) => { b.classList.toggle('on', j === q); b.setAttribute('aria-pressed', j === q); });
    $('.al', m).innerHTML = x.o.map(([en, vi], j) => `<button data-o="${j}">${ic('sound')}<span><b lang="en">${esc(en)}</b>${vi ? `<small>${esc(vi)}</small>` : ''}</span></button>`).join(''); $$('[data-o]', m).forEach(b => b.onclick = () => { const [en, , a] = x.o[b.dataset.o]; say(en, a); }); $('.pr', m).innerHTML = `${ic('sound')}<span><b lang="en">${esc(x.pr[0])}</b><small>${esc(x.pr[1])}</small></span>`; $('.pr', m).onclick = () => { sfx('sparkle', .3); say(x.pr[0], x.pr[2]); s.actor?.action?.('jump'); }; await s.show(x.m, { bg: x.bg, act: x.act, cam: CAMA[x.m] || CAMA.giong, ry: x.m === 'horse' ? -.45 : 0 });
  };
  $('[data-hear]', m).onclick = () => say(Q[q].en, Q[q].s); $('[data-slow]', m).onclick = () => say(Q[q].en, Q[q].s, { rate: .65 }); $$('[data-q]', m).forEach(b => b.onclick = () => { if (+b.dataset.q === q) return; q = +b.dataset.q; V.hush(); sfx('tap'); show(); }); $$('[data-h]', m).forEach(b => b.onclick = () => { const x = ST[b.dataset.h]; say(x.en, x.s); }); if (FI) $('[data-b]', m).onclick = () => word(FI.w); await show();
}
const CAMA = { rice: [[-.66, .95, 3.6, -.66, .42, 0, 23], [.2, 1.1, 3.9, .2, .86, 0, 19.5]], giong: [[-1.04, .9, 3.7, -1.04, .66, 0, 27.5], [0, 1.5, 3.9, 0, 1.36, 0, 22]], horse: [[-.98, 1.0, 4.0, -.98, .56, 0, 23], [0, 1.45, 3.9, 0, 1.27, 0, 21.5]], village: [[-1.4, 1.1, 4.0, -1.4, .55, 0, 31], [0, 1.6, 3.9, 0, 1.35, 0, 23]] };

// ================= Giới hạn
async function limit(c, m, K) {
  let L = limits(); const s0 = 'aria-checked', sw = (k, on, label) => `<button class="sw" role="switch" data-sw="${k}" ${s0}="${!!on}" aria-label="${label}"><i></i></button>`;
  m.innerHTML = `
  <section class="pb hero quiet"><div class="p3d"></div>${ZZ}<div class="htx">${head('<h1>Giờ nghỉ</h1>')}<div class="qh"><p class="p-lead" data-qt></p>${sw('quiet', L.quiet.on, 'Bật giờ nghỉ')}</div><div class="times"><div><span>Từ</span>${step('from')}</div><div><span>Đến</span>${step('to')}</div></div></div></section>
  <div class="p-row r2"><section class="pb" style="--b:#ffd36b"><h2>Giới hạn học mỗi ngày</h2><div class="picks" data-g="max">${[15, 20, 30, 45, 0].map(v => `<button data-v="${v}">${v ? `<b>${v}</b> phút` : 'Không giới hạn'}</button>`).join('')}</div></section>
  <section class="pb" style="--b:#8fd06f"><h2>Mục tiêu tuần</h2><div class="week7" data-g="days">${[1, 2, 3, 4, 5, 6, 7].map(v => `<button data-v="${v}" aria-label="${v} ngày">${ic('drum')}</button>`).join('')}</div><div class="goalr"><p data-gt></p><p>Mỗi ngày</p><div class="picks s" data-g="goal">${[10, 15, 20].map(v => `<button data-v="${v}">${v} phút</button>`).join('')}</div></div></section></div>
  <section class="pb tap" style="--b:#e4dcf5"></section>
  <section class="pb snd" style="--b:#8fd3f2">${ic('sound')}<p><b>Âm thanh khi bấm</b>Khi tắt, con vẫn nghe được giọng đọc.</p>${sw('snd', !me.mute, 'Âm thanh khi bấm')}</section>
  <div class="p-row r2 data"><section class="pb" style="--b:#d3efe9"><h2>Dữ liệu lưu trên máy</h2><ul>${['Biệt danh', 'Sao, điểm, từ đã học', 'Câu con viết', 'Số phút học mỗi ngày'].map(x => `<li>${ic('check')}${x}</li>`).join('')}</ul><p class="muted">Trên máy khác, con học lại từ đầu.</p></section><section class="pb" style="--b:#ffe1dc"><h2>Không lưu</h2><ul>${['Tên thật, ngày sinh', 'Giọng nói của con', 'Ảnh, video', 'Số điện thoại, địa chỉ'].map(x => `<li>${ic('x')}${x}</li>`).join('')}</ul></section></div>
  <section class="pb free" style="--b:#0b6f65"><i>${ic('rice')}</i><div><h2>Không thu tiền, không quảng cáo</h2><p>Con nhận hạt gạo khi học bài và không thể mua bằng tiền.</p></div></section>
  <section class="pb wipe" style="--b:#fbf0d6"></section>`;
  chonTap($('.pb.tap', m)); const s = stage(c, $('.p3d', m)), H = $('.quiet', m); let tt; const put = () => { store.set('limits', L); clearTimeout(tt); tt = setTimeout(() => toast('Đã lưu', 1200), 350); paint(); };
  c.onleave(() => { clearTimeout(tt); s.actor?.face?.('open', 'smile'); s.actor?.look?.set(0, 0); }); async function paint(first) {
    const q = L.quiet, n = (mins(q.to) - mins(q.from) + 1440) % 1440, bg = q.on ? '#2c2453' : '#8fd3f2'; H.style.setProperty('--b', bg); H.classList.toggle('night', q.on); $('[data-sw=quiet]', m).setAttribute(s0, q.on); $('[data-qt]', m).textContent = q.on ? `App không mở bài học trong ${n < 60 ? '30\xa0phút' : `${n / 60 | 0}\xa0tiếng${n % 60 ? '\xa0rưỡi' : ''}`} này.` : 'Bật để app không mở bài học vào giờ ngủ.'; $('[data-tv=from]', m).textContent = q.from; $('[data-tv=to]', m).textContent = q.to; $('.times', m).inert = !q.on;
    $$('[data-g]', m).forEach(g => $$('[data-v]', g).forEach(b => { const v = +b.dataset.v, on = g.dataset.g === 'days' ? v <= L.days : v === L[g.dataset.g]; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); })); $('[data-gt]', m).innerHTML = `<b>${L.days} ngày</b> mỗi tuần`; const A = await s.show('quy', { bg, act: q.on ? 'sit' : 'wave', cam: CAMQ }); if (A) { A.face(q.on ? 'shut' : 'open', q.on ? 'tiny' : 'smile'); A.look.set(q.on ? .1 : 0, q.on ? .26 : 0); } if (first && !q.on) setTimeout(() => !L.quiet.on && s.actor?.action('idle'), 3500);
  }
  $$('[data-g] [data-v]', m).forEach(b => b.onclick = () => { sfx('tap'); L[b.closest('[data-g]').dataset.g] = +b.dataset.v; put(); }); $$('[data-st]', m).forEach(b => b.onclick = () => { const [k, d] = b.dataset.st.split(','), o = k === 'from' ? 'to' : 'from'; let v = mins(L.quiet[k]) + 30 * d; if (hm(v) === L.quiet[o]) v += 30 * d; L.quiet[k] = hm(v); sfx('tap'); put(); });
  $('[data-sw=quiet]', m).onclick = () => { L.quiet.on = !L.quiet.on; sfx(L.quiet.on ? 'gong' : 'tap', .35); put(); }; $('[data-sw=snd]', m).onclick = v => { me.mute = !me.mute; save(); v.currentTarget.setAttribute(s0, !me.mute); sfx('ok'); };
  const W = $('.wipe', m), ask0 = () => { W.classList.remove('sure'); W.innerHTML = `<p><b>Xóa dữ liệu của con</b>Biệt danh, sao, từ đã học và câu con viết trên máy này.${K.wiped ? '' : ' Dữ liệu mẫu cũng bị xóa.'}</p><button class="btn paper" data-del>${ic('trash')}Xóa dữ liệu</button>`; $('[data-del]', W).onclick = ask1; }, ask1 = () => { W.classList.add('sure'); W.innerHTML = `<p role="alert"><b>Xóa dữ liệu của ${esc(K.nick)}?</b>Không thể khôi phục sau khi xóa.</p><div><button class="btn paper" data-no>Giữ lại</button><button class="btn red" data-yes>${ic('trash')}Xóa hẳn</button></div>`; $('[data-no]', W).onclick = ask0; $('[data-no]', W).focus({ preventScroll: true }); $('[data-yes]', W).onclick = () => { wipe(); K.nick = 'con'; K.wiped = true; $('.p-side b') && ($('.p-side b').textContent = 'Con'); W.classList.remove('sure'); W.innerHTML = `<p role="status"><b>Đã xóa dữ liệu</b>Máy này không còn dữ liệu học của con.</p><button class="btn jade" data-ok>Về Tuần này</button>`; $('[data-ok]', W).onclick = () => c.go('parent-week'); sfx('ok'); }; }; ask0(); await paint(1);
}
const step = k => `<div class="tm"><button data-st="${k},-1" aria-label="Sớm hơn 30 phút">${ic('back')}</button><b data-tv="${k}"></b><button data-st="${k},1" aria-label="Muộn hơn 30 phút">${ic('next')}</button></div>`;
const CAMQ = [[-1.0, .8, 3.6, -1.0, .52, 0, 25], [0, 1.1, 3.7, 0, .84, 0, 16.5]];
// xóa mọi khóa eng2q: trên máy, chỉ giữ giới hạn học của phụ huynh và phần việc của giáo viên (phim đã soạn, bài giao, lớp)
const KEEP = /^eng2q:(limits|studio|assign|quiz|t(pupils|notes|lv|sort|did))$/;
export function wipe() {
  try { Object.keys(localStorage).filter(k => k.startsWith('eng2q:') && !KEEP.test(k)).forEach(k => localStorage.removeItem(k)); } catch { } const mute = me.mute; for (const k in me) delete me[k];
  Object.assign(me, { role: 'parent', lv: levels()[0].id, name: 'Bạn nhỏ', hero: 'quan', rice: 0, xp: 0, streak: 0, week: [0, 0, 0, 0, 0, 0, 0], done: {}, words: {}, look: {}, mute }); save(); store.set('wiped', iso());
}
