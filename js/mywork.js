// Bài cô giao cho em: đọc từ khu giáo viên, ghi lại phần đã làm. Bản mẫu nằm trên cùng một máy, bản thật thay hai hàm này bằng máy chủ.
import { me, store, url, today, epOf, lvOf, doneOf } from './ui.js';
import { xong } from './khoa.js';
// bài đã giao đọc từ máy: bỏ dòng hỏng, bù ô thiếu. Chưa giao bài nào thì trả null
export const works = () => { const A = store.get('assign', null); return Array.isArray(A) ? A.filter(x => x?.id && x.ep && Array.isArray(x.steps) && x.steps.length).map(x => ({ ...x, to: Array.isArray(x.to) ? x.to : [], done: Array.isArray(x.done) ? x.done : [], lv: x.lv || '', msg: x.msg || '', due: /^\d{4}-\d\d-\d\d$/.test(x.due) ? x.due : today() })) : null; };
const there = x => epOf(x.ep) || /^ex[12]$/.test(x.ep) || store.get('studio', null)?.films?.some(f => f.id === x.ep); // phim đã xóa thì em không phải làm nữa
let pupil, lop;
async function who() { lop ||= await fetch(url('content/class.json')).then(r => r.json()).catch(() => null); const L = lop?.pupils || []; return pupil = L.find(p => p.lv === me.lv) || L[0] || { id: 'me' }; }
// báo cho cô thì Thử thách làm hết bài là xong; với em thì phải đạt mới thôi hiện (dat)
const isDone = (x, dat) => epOf(x.ep) ? x.steps.every(k => { const P = doneOf(x.ep, lvOf(x.ep, x.lv || me.lv)); return dat ? xong(P, k) : P[k]; }) : !!store.get('seen', {})[x.ep];
export async function myWork() {
  const p = await who(), A = (works() || []).filter(x => !x.sample && there(x) && (!x.to.length || x.to.includes(p.id)));
  const c = store.get('tcomments', {})[p.id]; return { all: A, list: A.filter(x => !isDone(x, 1) && x.due >= today()).sort((a, b) => a.due < b.due ? -1 : 1), note: c && !store.get('readnote', {})[c.at] ? c : null };
}
// các phần của một tập mà cô đã giao cho em này, kể cả bài đã xong hoặc quá hạn: luôn mở được dù tập còn khoá
export async function giaoCua(ep, lv) { const W = (works() || []).filter(x => !x.sample && x.ep === ep && (!x.lv || lvOf(ep, x.lv) === lv)); if (!W.length) return []; const p = await who(); return W.filter(x => !x.to.length || x.to.includes(p.id)).flatMap(x => x.steps); }
export const readNote = c => store.set('readnote', { [c.at]: 1 });
// học xong một phần: bài nào đủ phần thì báo về danh sách của cô
export async function report() { const A = works(); if (!A) return; const p = pupil || await who(); let ch = 0; A.forEach(x => { if (!x.sample && (!x.to.length || x.to.includes(p.id)) && isDone(x) && !x.done.includes(p.id)) { x.done.push(p.id); ch = 1; } }); if (ch) store.set('assign', A); }
const WD = ['Chủ nhật', 'thứ Hai', 'thứ Ba', 'thứ Tư', 'thứ Năm', 'thứ Sáu', 'thứ Bảy'];
export const due = d => { const n = Math.round((new Date(d + 'T00:00') - new Date(today() + 'T00:00')) / 864e5); return n <= 0 ? 'hôm nay' : n === 1 ? 'ngày mai' : n < 7 ? WD[new Date(d + 'T00:00').getDay()] : d.slice(8) + '/' + d.slice(5, 7); };
