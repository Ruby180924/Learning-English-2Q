// Dữ liệu lớp: đọc content/class.json, ghép thêm bạn mới và bài giao lưu trên máy, tính sẵn điều giáo viên cần biết
import { store, url, h, $, toast, sfx, esc, ic, sheet, epOf, epNow } from '../../ui.js';
import { STEPS } from '../../app.js';
import { works } from '../../mywork.js';
import { KID } from './pics-class.js';
import { EXAMPLES } from './specs.js';
export const SK = [['listen', 'Nghe', 'ear', 'phần Nghe'], ['speak', 'Nói', 'mic', 'phần Nói'], ['read', 'Đọc', 'book', 'phần Đọc'], ['write', 'Viết', 'pen', 'phần Viết'], ['grammar', 'Ngữ pháp', 'blocks', 'Ngữ pháp'], ['words', 'Từ mới', 'cards', 'Từ mới']];
export const skName = k => SK.find(s => s[0] === k)?.[1] || k;
export const BAND = [['b0', 'Chưa học'], ['b1', 'Cần hỗ trợ'], ['b2', 'Cần luyện'], ['b3', 'Khá'], ['b4', 'Vững']];
export const band = v => v == null ? 0 : v < 50 ? 1 : v < 65 ? 2 : v < 80 ? 3 : 4;
let RAW = null;
const day = 864e5, iso = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
export const plus = n => { const d = new Date(); d.setDate(d.getDate() + n); return iso(d); };
export const dayDiff = s => { const [y, m, d] = s.split('-').map(Number), n = new Date(); return Math.round((new Date(y, m - 1, d) - new Date(n.getFullYear(), n.getMonth(), n.getDate())) / day); };
const WD = ['Chủ nhật', 'Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu', 'Thứ Bảy'];
export const dueText = s => { const k = dayDiff(s), [y, m, d] = s.split('-').map(Number); return k === 0 ? 'Hôm nay' : k === 1 ? 'Ngày mai' : `${WD[new Date(y, m - 1, d).getDay()]}, ${d}/${m}`; };
export const dueLow = s => dueText(s).replace(/^./, x => x.toLowerCase());
export const wdOf = n => { const d = new Date(); d.setDate(d.getDate() + n); return ['CN', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7'][d.getDay()]; };
export async function klass() {
  RAW ||= await fetch(url('content/class.json')).then(r => r.json()); const mine = store.get('tpupils', []), lvs = store.get('tlv', {});
  const pupils = [...RAW.pupils, ...mine].map((p, i) => ({ ...p, no: i + 1, lv: lvs[p.id] || p.lv, week: p.days.slice(-7).reduce((a, b) => a + b, 0), off: offDays(p.days), avg: mean(Object.values(p.skills)) }));
  const G = RAW.class.goal; return { ...RAW, class: { ...RAW.class, goal: { ...G, target: store.get('tgoal', G.target) } }, pupils, by: Object.fromEntries(pupils.map(p => [p.id, p])) };
}
const offDays = d => { let n = 0; for (let i = d.length - 1; i >= 0 && !d[i]; i--) n++; return n === d.length ? 0 : n; };
export const mean = a => { const b = a.filter(v => v != null); return b.length ? Math.round(b.reduce((x, y) => x + y, 0) / b.length) : null; };
export const need = p => p.avg == null ? 999 : p.avg - (p.off >= 4 ? 14 : 0);
export const kid = p => KID[p.id] || KID[p.hero] || KID.quan;
export const ava = (p, cls = '') => `<span class="ava ${cls}" style="--c:${p.look?.shirt || '#43aee0'}"><img src="${kid(p)}" alt="" draggable="false"></span>`;
export function addPupil(nick, hero, lv) { const a = store.get('tpupils', []), C = { quan: '#43aee0', queenie: '#ff8fae', quy: '#5fb944', giongkid: '#e94b3c' }; const p = { id: 'n' + Date.now().toString(36), nick, hero, look: { shirt: C[hero] }, lv, days: Array(14).fill(0), skills: Object.fromEntries(SK.map(s => [s[0], null])), hist: {}, stars: 0, last: 'Chưa học', missed: [], writing: '', note: '' }; a.push(p); store.set('tpupils', a); return p; }
export const dropPupil = id => { const a = store.get('tpupils', []), i = a.findIndex(p => p.id === id), [p] = i < 0 ? [] : a.splice(i, 1); store.set('tpupils', a); return () => { if (!p) return; const b = store.get('tpupils', []); b.splice(i, 0, p); store.set('tpupils', b); }; };
export const isMine = p => p.id[0] === 'n';
export function setPupil(p, x) { if (x.lv && x.lv !== p.lv) { const o = store.get('tlv', {}); o[p.id] = x.lv; store.set('tlv', o); } if (x.nick && isMine(p)) { const a = store.get('tpupils', []), q = a.find(z => z.id === p.id); if (q) { q.nick = x.nick; store.set('tpupils', a); } } }
// ---- bài giao
export function assigns(D) { let a = works(); if (!a) { a = D.assign.map(x => ({ ...x, due: plus(x.due), at: plus(x.at), sample: 1 })); } return a; }
export const saveAssigns = a => store.set('assign', a);
// phim đang dạy: phim giao gần nhất còn trong danh mục, chưa giao thì phim đang mở
export const epLast = D => assigns(D).filter(a => !a.sample).map(a => a.ep).find(epOf) || epNow();
export const epTitle = id => { if (epOf(id)) return epOf(id).en; const f = store.get('studio', null)?.films?.find(f => f.id === id) || EXAMPLES[/^ex\d$/.test(id) ? id.slice(2) - 1 : -1]; return f ? f.title[0] || 'Phim chưa đặt tên' : 'Phim đã xóa'; };
export const stepOf = id => STEPS.find(s => s.id === id);
const STEP_OF = { listen: 'listen', speak: 'speak', read: 'read', write: 'write', grammar: 'grammar', words: 'words' };
export const stepFor = k => STEP_OF[k];
export const MIN = { watch: 4, words: 3, listen: 4, sound: 3, speak: 4, read: 4, grammar: 4, write: 4, quiz: 3 };
// giao ngay bằng một chạm, có nút hoàn tác trên thông báo
export function giveNow(D, x) { const a = assigns(D), it = { id: 'g' + Date.now().toString(36), ep: epLast(D), steps: ['words'], lv: '', due: plus(2), to: [], msg: '', at: plus(0), done: [], ...x }; saveAssigns([it, ...a]); return it; }
export const undoGive = (D, id) => saveAssigns(assigns(D).filter(x => x.id !== id));
export function toastUndo(text, undo) { sfx('ok'); toast(`<span class="tu">${text}<button data-u>Hoàn tác</button></span>`, 5200); const b = $('.toast [data-u]'); if (b) b.onclick = () => { undo(); $('.toast')?.remove(); }; }
export const names = (P, n = 3) => { const a = P.slice(0, n).map(p => p.nick); return P.length > n ? `${a.join(', ')} và ${P.length - n} bạn nữa` : a.length > 1 ? a.slice(0, -1).join(', ') + ' và ' + a.at(-1) : a[0] || ''; };
// ---- việc nên làm hôm nay
export function advice(D) {
  const P = D.pupils.filter(p => p.avg != null), out = [], N = P.length; if (!N) return out;
  const col = SK.map(s => ({ k: s[0], n: s[1], long: s[3], low: P.filter(p => p.skills[s[0]] != null && p.skills[s[0]] < 65).sort((a, b) => a.skills[s[0]] - b.skills[s[0]]), avg: mean(P.map(p => p.skills[s[0]])) })).sort((a, b) => b.low.length - a.low.length || a.avg - b.avg), w = col[0];
  if (w.low.length >= 3) out.push({ id: 'skill-' + w.k, who: w.low, t: `${w.low.length} bạn cần luyện ${w.n}`, d: `Trung bình lớp ${w.avg}, thấp nhất ${w.low[0].nick} ${w.low[0].skills[w.k]}.`, act: `Giao bài ${w.n}`, icon: SK.find(s => s[0] === w.k)[2], give: { steps: w.k === 'speak' ? ['sound', 'speak'] : [stepFor(w.k)], to: w.low.map(p => p.id), msg: `Luyện thêm ${w.long}, khoảng ${w.k === 'speak' ? 7 : 4} phút.` } });
  const off = P.filter(p => p.off >= 4).sort((a, b) => b.off - a.off)[0]; if (off) out.push({ id: 'off-' + off.id, who: [off], t: `${off.nick} chưa học ${off.off} ngày`, d: `Lần gần nhất, em học ${off.days.filter(Boolean).at(-1)} phút.`, act: 'Soạn lời nhắn', icon: 'send', note: off.id, kind: 'off' });
  const low = P.filter(p => p !== off).sort((a, b) => a.avg - b.avg)[0], ks = SK.filter(s => low.skills[s[0]] != null).sort((a, b) => low.skills[a[0]] - low.skills[b[0]]).slice(0, 2); if (low.avg < 60) out.push({ id: 'low-' + low.id, who: [low], t: `${low.nick} cần hỗ trợ`, d: `${ks[0][1]} ${low.skills[ks[0][0]]}, ${ks[1][1]} ${low.skills[ks[1][0]]}. Nên giao bài ngắn.`, act: 'Giao 2 phần ngắn', icon: 'flag', give: { steps: ks.map(k => stepFor(k[0])), to: [low.id], msg: 'Em làm một phần mỗi ngày nhé.' } });
  let best = null; for (const p of P) for (const s of SK) { const v = p.hist?.[s[0]]; if (v?.[0] == null) continue; const g = v[3] - v[0]; if (!best || g > best.g) best = { p, s, g }; } if (best?.g > 12) out.push({ id: 'up-' + best.p.id, who: [best.p], t: `${best.p.nick} tiến bộ ở phần ${best.s[1]}`, d: `Tăng ${best.g} điểm sau ba tuần.`, act: 'Soạn lời khen', icon: 'heart', note: best.p.id, kind: 'up', sk: best.s[1] });
  return out;
}
export const missed = D => { const m = {}; D.pupils.forEach(p => p.missed.forEach(w => (m[w] ||= []).push(p))); return Object.entries(m).map(([w, who]) => ({ w, who })).sort((a, b) => b.who.length - a.who.length); };
// ---- lời nhắn phụ huynh
export function draftNote(p, kind, sk) {
  const good = SK.filter(s => p.skills[s[0]] != null).sort((a, b) => p.skills[b[0]] - p.skills[a[0]]), a = good[0], z = good.at(-1);
  if (kind === 'off') return `Chào gia đình ${p.nick}, đã ${p.off} ngày con chưa mở bài tiếng Anh. Tối nay, gia đình có thể cùng con học 5 phút hoặc xem lại một đoạn phim.`;
  if (kind === 'up') return `Chào gia đình ${p.nick}, ba tuần qua con tiến bộ rõ ở phần ${sk || a[1]}. Gia đình khen con nhé.`;
  if (!a) return `Chào gia đình ${p.nick}, con vừa vào lớp. Gia đình cùng con xem tập phim đầu tiên nhé.`;
  return `Chào gia đình ${p.nick}, tuần này con học ${p.week} phút. Con làm tốt phần ${a[1]}.${z !== a ? ` Con nên luyện thêm phần ${z[1]}.` : ''}${p.missed[0] ? ` Từ cần ôn: ${p.missed.join(', ')}.` : ''} Con có thể nghe lại 5 phút mỗi tối.`;
}
export const notes = () => store.get('tnotes', []);
export const sendNote = (pid, text) => { store.set('tnotes', [{ pid, text, at: Date.now() }, ...notes()].slice(0, 60)); };
// ---- tờ nổi của khu giáo viên: có nút đóng, đưa con trỏ vào tờ rồi trả về nút đã bấm
export function dlg(html, cls = '') { const from = document.activeElement, s = sheet(`<button class="sh-x" data-x aria-label="Đóng">${ic('x')}</button>${html}`, { onclose: () => { if (from?.isConnected) from.focus({ preventScroll: true }); } }); s.el.classList.add('tsh', ...(cls ? [cls] : [])); s.el.tabIndex = -1; const t = s.el.querySelector('h2')?.textContent; if (t) s.el.setAttribute('aria-label', t); s.el.focus({ preventScroll: true }); return s; }
// ---- sao chép chữ: thử bộ nhớ tạm, không được thì đưa ô chữ đã bôi sẵn
export async function copyText(t) { try { await navigator.clipboard.writeText(t); return true; } catch { } const a = h('<textarea style="position:fixed;left:-999px;top:0"></textarea>'); a.value = t; document.body.append(a); a.select(); let ok = false; try { ok = document.execCommand('copy'); } catch { } a.remove(); return ok; }
export const head = (t, sub, right = '') => `<header class="t-head"><div class="t-h"><h1>${t}</h1>${sub ? `<p>${sub}</p>` : ''}</div>${right ? `<div class="t-act">${right}</div>` : ''}</header>`;
export const SAMPLE = '<span class="tag">Dữ liệu mẫu</span>';
export { esc, ic };
