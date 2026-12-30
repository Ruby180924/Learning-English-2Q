// Bài cô giao cho em: đọc từ khu giáo viên, ghi lại phần đã làm. Bản mẫu nằm trên cùng một máy, bản thật thay hai hàm này bằng máy chủ.
import { me, store, url, today } from './ui.js';
let pupil; export const doneOf = lv => me.done['ep01' + lv] || {};
async function who() { const K = await fetch(url('content/class.json')).then(r => r.json()).catch(() => null), L = K?.pupils || []; return pupil = L.find(p => p.lv === me.lv) || L[0] || { id: 'me' }; }
const isDone = x => x.ep === 'ep01' ? x.steps.every(k => doneOf(x.lv || me.lv)[k]) : !!store.get('seen', {})[x.ep];
export async function myWork() {
  const p = await who(), A = (store.get('assign', null) || []).filter(x => !x.sample && (!x.to?.length || x.to.includes(p.id)));
  const c = store.get('tcomments', {})[p.id]; return { list: A.filter(x => !isDone(x) && x.due >= today()).sort((a, b) => a.due < b.due ? -1 : 1), note: c && !store.get('readnote', {})[c.at] ? c : null };
}
export const readNote = c => store.set('readnote', { [c.at]: 1 });
// học xong một phần: bài nào đủ phần thì báo về danh sách của cô
export async function report() { const A = store.get('assign', null); if (!A) return; const p = pupil || await who(); let ch = 0; A.forEach(x => { if (!x.sample && (!x.to?.length || x.to.includes(p.id)) && isDone(x) && !(x.done ||= []).includes(p.id)) { x.done.push(p.id); ch = 1; } }); if (ch) store.set('assign', A); }
const WD = ['Chủ nhật', 'thứ Hai', 'thứ Ba', 'thứ Tư', 'thứ Năm', 'thứ Sáu', 'thứ Bảy'];
export const due = d => { const n = Math.round((new Date(d + 'T00:00') - new Date(today() + 'T00:00')) / 864e5); return n <= 0 ? 'hôm nay' : n === 1 ? 'ngày mai' : n < 7 ? WD[new Date(d + 'T00:00').getDay()] : d.slice(8) + '/' + d.slice(5, 7); };
