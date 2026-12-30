// Khu giáo viên: khung, thanh mục, chuyển phần. Mỗi phần nằm trong js/screens/teacher/<phần>.js
import { $, $$, ic, logo, me, save, sfx } from '../ui.js';
const PART = [['class', 'Lớp học', 'users'], ['studio', 'Soạn phim', 'film'], ['assign', 'Giao bài', 'send'], ['quiz', 'Câu đố', 'qr'], ['report', 'Báo cáo', 'chart']];
const LOAD = { class: () => import('./teacher/class.js'), studio: () => import('./teacher/studio.js'), assign: () => import('./teacher/assign.js'), quiz: () => import('./teacher/quiz.js'), report: () => import('./teacher/report.js') };
export async function open(c) {
  if (me.role !== 'teacher') { me.role = 'teacher'; save(); } const id = LOAD[c.sub] ? c.sub : 'class', q = new URLSearchParams(location.hash.split('?')[1] || '');
  const e = await c.setView(`<nav aria-label="Khu giáo viên"><span class="tn-logo">${logo(52)}</span>${PART.map(([k, n, i]) => `<button data-p="${k}" class="${k === id ? 'on' : ''}" ${k === id ? 'aria-current="page"' : ''}>${ic(i)}<span>${n}</span></button>`).join('')}<i></i><button class="tn-sw" data-role>${ic('swap')}<span>Đổi vai</span></button></nav><main class="tea-main tea-${id}" tabindex="-1"></main>`, 'desk tea');
  $$('nav [data-p]', e).forEach(b => b.onclick = () => { sfx('tap'); c.go('teacher' + (b.dataset.p === 'class' ? '' : '-' + b.dataset.p)); }); const sw = () => { me.role = null; save(); c.go('start'); }; $('[data-role]', e).onclick = sw;
  let live = true; c.onleave(() => { live = false; $('.toast [data-u]')?.closest('.toast').remove(); }); /* nút Hoàn tác chỉ dùng được khi còn ở màn này */ const m = await LOAD[id](); if (!live) return;
  await m.open({ ...c, root: e, main: $('main', e), q, swap: sw, get alive() { return live; } });
}
