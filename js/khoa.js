// Luật mở khoá tập phim và cách soạn bài Thử thách. Toàn hàm thuần: không đọc máy, không đụng màn hình, nên thử được bằng node.
// Phần nhìn thấy (ổ khoá, tấm báo, lúc mở tập mới) nằm ở js/khoa-man.js.
//
// m    = hồ sơ của em: { done: { ep01a: { watch: 3, quiz: 2 } }, khoa: { da, mo, vuot } }
//        da: { ep01: 1 } tập đã từng mở thì mở mãi, kể cả khi sau này chèn thêm tập ở giữa · mo: tập được mở hộ trên máy cũ (nay không còn nút mở hộ) · vuot: tập em đạt bằng cách làm thẳng Thử thách
// eps  = mã các tập đã làm xong, đúng thứ tự danh mục, đi liền qua các chủ đề · lvs = mã các mức tuổi
export const PHAN = ['watch', 'words', 'listen', 'sound', 'speak', 'read', 'grammar', 'write']; // 8 phần học, xong đủ thì tới Thử thách
export const DAT = .75, VUOT = .9, SO = 8, ON = 2; // mức đạt; mức làm thẳng khi chưa học đủ; số câu của tập; số câu ôn tập trước
export const can = (n, k = DAT) => Math.ceil(n * k - 1e-9); // cần đúng ngay bao nhiêu câu

// ---------- tập và phần học
const phieu = (m, id, l) => m.done?.[id + l] || {};
export const xong = (P, k) => k === 'quiz' ? P?.quiz >= 2 : !!P?.[k]; // Thử thách từ 2 sao mới tính là đạt
export const conLai = P => PHAN.filter(k => !P?.[k]);
export const tapDat = (m, id, lvs) => !!m.khoa?.vuot?.[id] || lvs.some(l => { const P = phieu(m, id, l); return !conLai(P).length && xong(P, 'quiz'); }); // đạt ở mức nào cũng tính cho cả hai mức
export function tapMo(m, eps, lvs, id) {
  const i = eps.indexOf(id), K = m.khoa || {}; if (i < 0) return false;
  return i === 0 || !!K.da?.[id] || !!K.mo?.[id] || tapDat(m, eps[i - 1], lvs) || tapDat(m, id, lvs);
}
// hồ sơ có từ trước khi có khoá: tập nào đã có tiến độ thì coi là đã mở
export function doiCu(done = {}, lvs = []) { const da = {}; for (const k in done) { const l = lvs.find(l => k.endsWith(l)); if (l && k.length > l.length && Object.values(done[k] || {}).some(Boolean)) da[k.slice(0, -l.length)] = 1; } return da; }
// một phần trong tập: đã làm rồi hoặc cô giao thì luôn mở (giao Thử thách thì phim của tập đó cũng xem lại được); xem phim trước, đủ 8 phần mới tới Thử thách
export function phanMo(m, eps, lvs, id, lv, k, giao = []) {
  const P = phieu(m, id, lv); if (P[k] || giao.includes(k) || k === 'watch' && giao.includes('quiz')) return true; if (!tapMo(m, eps, lvs, id)) return false;
  return k === 'watch' || (k === 'quiz' ? !conLai(P).length : !!P.watch);
}
export const tapHoc = (m, eps, lvs) => { const O = eps.filter(id => tapMo(m, eps, lvs, id)); return O.find(id => !tapDat(m, id, lvs)) || O.at(-1); }; // tập em nên học lúc này
// tập đang khoá còn thiếu gì. hoc: tập cần học bây giờ, gan: hoc đứng ngay trước tập này, con: phần chưa xong, thi: còn phải đạt Thử thách
export function thieu(m, eps, lvs, id, lvOf) { const i = eps.indexOf(id); let j = i - 1; while (j > 0 && !tapMo(m, eps, lvs, eps[j])) j--; const hoc = eps[Math.max(0, j)], P = phieu(m, hoc, lvOf(hoc)); return { hoc, gan: j === i - 1, con: conLai(P), thi: !xong(P, 'quiz') }; }

// ---------- kho câu của một tập
const chuan = s => String(s ?? '').toLowerCase().replace(/[’`]/g, "'").replace(/_{2,}/g, '_').replace(/[^\p{L}\p{N}_' ]/gu, ' ').replace(/\s+/g, ' ').trim(), tran = s => chuan(s).replace(/^(a|an|the) /, '');
// mã một câu, để nhớ và không hỏi trùng: cùng một câu tiếng Anh thì cùng mã, dù hỏi kiểu nào
export const maCau = it => it.k === 'pic' ? 'pic ' + it.b : it.k === 'spell' ? 'spell ' + chuan(it.w) : it.k === 'mc' ? (/_{2,}/.test(it.q) ? chuan(it.q).replace('_', chuan(it.o?.[it.a])) : chuan(it.q) + ' / ' + chuan(it.o?.[it.a])) : chuan(it.t);
const CHAY = /^(mc|hear|build|spell|pic|tf)$/, HU = /^(am|is|are|was|were|isn't|aren't|wasn't|weren't|do|does|did|don't|doesn't|didn't|can|can't|have|has|had|will|must|should|in|on|under|at)$/; // loại câu runSet chạy được; từ chức năng
// câu này rèn phần nào: words, listen, grammar, read. Ghi sẵn ô "skill" trong bài học thì theo đó, không ghi thì đoán
export function phanCua(it, goc, words = []) {
  if (it.skill) return it.skill; if (goc === 'grammar' || goc === 'read') return goc; if (/^(hear|pic|tf)$/.test(it.k)) return 'listen'; if (it.k === 'spell') return 'words'; if (it.k === 'build') return 'grammar';
  const O = it.o.map(tran), A = O[it.a]; if (words.includes(A)) return 'words'; if (O.some(x => HU.test(x)) || O.some((x, i) => O.some((y, j) => j > i && (x.slice(0, 3) === y.slice(0, 3) || x.startsWith(y) || y.startsWith(x))))) return 'grammar'; return A.split(' ').length > 2 ? 'read' : 'words'; // các đáp án là nhiều dạng của một từ, một câu ⇒ ngữ pháp
}
export function khoCau(L) {
  const W = (L.words || []).map(w => tran(w.w)), da = new Set(), out = [], G = [['quiz', L.quiz], ['quiz2', L.quiz2], ['grammar', L.grammar?.items], ['listen', L.listen], ['read', L.read?.qs]];
  for (const [goc, A] of G) for (const it of Array.isArray(A) ? A : []) { if (!CHAY.test(it?.k)) continue; const ma = maCau(it); if (!ma || da.has(ma)) continue; da.add(ma); out.push({ ...it, ma, goc, phan: phanCua(it, goc, W) }); }
  return out;
}

// ---------- soạn đề
export const xao = (a, r = Math.random) => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = r() * (i + 1) | 0;[a[i], a[j]] = [a[j], a[i]]; } return a; };
const xen = a => { const con = [...a], o = []; while (con.length) { const i = Math.max(0, con.findIndex(x => x.k !== o.at(-1)?.k)); o.push(...con.splice(i, 1)); } return o; }; // tránh hai câu cùng kiểu đứng liền nhau
const CHIA = { grammar: 3, listen: 2, words: 2, read: 1 }; // một đề làm lại có đủ mặt các phần, nặng về ngữ pháp
/** Đề của một tập. nho = { n, hoi, sai } nhớ từ các lần trước (hoi: mã câu đã hỏi, sai: mã câu còn sai, đều mới nhất đứng đầu).
 *  Lần đầu dùng đúng nhóm quiz. Làm lại: câu vừa sai trước (tối đa 5 trong 8), còn lại ưu tiên câu dự trữ và câu lâu chưa hỏi. Trả { de, du }, du là câu để thay khi cần. */
export function soanDe({ L, nho = {}, lam = nho.n || 0, n = SO, r = Math.random }) {
  const K = khoCau(L), goc = K.filter(x => x.goc === 'quiz').slice(0, n), hoi = nho.hoi?.length ? nho.hoi : goc.map(x => x.ma), sai = new Set(nho.sai), vua = new Set(hoi.slice(0, n)); // vua: đề ngay lần trước
  const lau = x => { const i = hoi.indexOf(x.ma); return i < 0 ? x.goc === 'quiz2' ? 1e4 : 1e3 : i; }, tuoi = a => xao(a, r).sort((a, b) => lau(b) - lau(a));
  const de = lam ? [...sai].map(ma => K.find(x => x.ma === ma)).filter(Boolean).slice(0, can(n, 5 / 8)) : [...goc], co = x => de.includes(x), them = a => { for (const x of a) if (de.length < n && !co(x)) de.push(x); };
  if (lam) for (const p in CHIA) { const thieu = CHIA[p] - de.filter(x => x.phan === p).length; if (thieu > 0) them(tuoi(K.filter(x => x.phan === p && !co(x) && !vua.has(x.ma))).slice(0, thieu)); }
  them(tuoi(K.filter(x => !co(x)))); return { de: lam ? xen(xao(de, r)) : de, du: tuoi(K.filter(x => !co(x))) };
}
/** Câu ôn lấy từ một tập trước, xếp sẵn theo thứ tự nên dùng: câu em từng sai, rồi ngữ pháp, rồi câu lâu chưa hỏi. Chỉ lấy phần em đã học.
 *  Bỏ câu tranh và câu đọc hiểu vì cần phim hoặc bài đọc của tập đó. Mã tiếng ghi kèm tập: 'ep01/x16'. */
export function cauOn({ id, L, P, nho = {}, r = Math.random }) {
  const sai = new Set(nho.sai), diem = x => (sai.has(x.ma) ? 4 : 0) + (x.phan === 'grammar' ? 2 : 0) - (nho.on?.includes(x.ma) ? 5 : 0) + r();
  return khoCau(L).filter(x => x.k !== 'pic' && x.phan !== 'read' && (P?.quiz || P?.[x.phan])).map(x => [diem(x), { ...x, cu: id, ...(x.x ? { x: `${id}/${x.x}` } : {}) }]).sort((a, b) => b[0] - a[0]).map(x => x[1]);
}
// hai tập để ôn: tập liền trước và một tập xa hơn (ưu tiên tập còn câu sai). truoc: gần nhất đứng đầu, [{ id, nho }]
export const tapOn = (truoc, r = Math.random) => { if (truoc.length < 2) return truoc[0] ? [truoc[0], truoc[0]] : []; const xa = truoc.slice(1), s = xa.filter(t => t.nho?.sai?.length), A = s.length ? s : xa; return [truoc[0], A[r() * A.length | 0]]; };
export const tron = (de, on) => { const o = [...de]; on.forEach((x, i) => o.splice(Math.min(o.length, 3 + i * 4), 0, x)); return o; }; // câu ôn xen vào giữa bài

// ---------- chấm
/** de: các câu đã hỏi, sai: Set các câu không đúng ngay lần đầu, du: em đã xong 8 phần, mo: tập đang mở.
 *  kq: 'dat' đạt · 'vuot' chưa học đủ mà đúng từ 90% · 'gan' đạt bài nhưng còn phần phải học · 'chua' chưa đạt */
export function chamDe(de, sai, { du = true, mo = true } = {}) {
  const tong = de.length, dung = tong - sai.size, k = tong ? dung / tong : 0, thang = mo && !du, kq = dung < can(tong) ? 'chua' : !thang ? 'dat' : dung >= can(tong, VUOT) ? 'vuot' : 'gan';
  const X = {}; for (const x of sai) { const id = x.phan + (x.cu || ''); (X[id] ||= { phan: x.phan, cu: x.cu || '', n: 0 }).n++; }
  return { tong, dung, kq, can: can(tong), canVuot: can(tong, VUOT), sao: k >= .875 ? 3 : k >= DAT ? 2 : 1, xem: Object.values(X).sort((a, b) => b.n - a.n || !!a.cu - !!b.cu) }; // xem: phần nên xem lại, sai nhiều đứng trước
}
// nhớ ngay sau mỗi câu, để em thoát giữa chừng thì lần sau vẫn là đề khác: câu đúng ngay thì thôi, câu sai thì giữ để hỏi lại. them: 1 khi bắt đầu một lần làm mới
export const ghiNho = (nho = {}, hoi, sai, them = 1) => ({ ...nho, n: (nho.n || 0) + them, hoi: [...hoi, ...(nho.hoi || []).filter(x => !hoi.includes(x))].slice(0, 40), sai: [...sai, ...(nho.sai || []).filter(x => !hoi.includes(x))].slice(0, 24) });
export const ghiOn = (nho = {}, hoi, sai) => ({ ...nho, on: [...hoi, ...(nho.on || []).filter(x => !hoi.includes(x))].slice(0, ON), sai: [...sai, ...(nho.sai || []).filter(x => !hoi.includes(x))].slice(0, 24) }); // tập trước: chỉ nhớ câu đã ôn, không tính là một lần làm
