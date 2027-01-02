// Giao diện cuốn sách: bìa, tranh của từng phần học. Bộ tranh mới (kiểu phim hoạt hình) nằm ở img/sach/<tập>-<cảnh>.webp, cách vẽ ở docs/SACH-LAT.md.
// Tập chưa có tranh mới thì lấy ảnh cũ của tập đó. Vẽ xong tập nào thì thêm một dòng vào TRANH.
import { url, still, cover } from './ui.js';
const TRANH = { ep01: { phim: 1, watch: '21', words: '12', listen: '11', sound: '18', speak: '20', read: '10', grammar: '13', write: '14', quiz: '36' },
  ep02: { phim: 1, watch: '42', words: '20', listen: '30', sound: '26', speak: '18', read: '21', grammar: '22', write: '16', quiz: '40' } };
const CU = { watch: 2, words: 4, listen: 7, sound: 10, speak: 13, read: 16, grammar: 19, write: 22, quiz: 25 };
const calm = () => matchMedia('(prefers-reduced-motion:reduce)').matches;
export const tranh = (ep, k) => TRANH[ep]?.[k] ? url(`img/sach/${ep}-${TRANH[ep][k]}.webp`) : still(CU[k] ?? 0, ep);
/** Ảnh bìa của một tập. to: 'bia' bìa đứng ở màn chọn vai, 'ngang' trang lớn ở Hành trình, có phim thì cử động */
export const bia = (E, to) => {
  const t = TRANH[E.id], k = t && (to || 'bia'), a = t ? url(`img/sach/${E.id}-${k}.webp`) : cover(E);
  if (to && t?.phim && !calm()) return `<video src="${url(`img/sach/${E.id}-${k}.mp4`)}" poster="${a}" muted loop autoplay playsinline aria-hidden="true"></video>`;
  return a ? `<img src="${a}" alt="">` : '';
};
/** Lật một tờ giấy qua gáy sách khi đổi tập. lui: lật ngược về tập trước */
export function lat(sach, lui) {
  if (!sach || calm()) return;
  const t = document.createElement('i');
  t.className = 's-to' + (lui ? ' lui' : ''); t.setAttribute('aria-hidden', 'true');
  sach.querySelector('.s-to')?.replaceWith(''); sach.append(t); t.onanimationend = () => t.replaceWith('');
}
