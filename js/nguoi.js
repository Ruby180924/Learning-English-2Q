// Nhân vật tranh: hình cắt rời của Quan, Queenie, Quy ở nhiều dáng, đổi được màu áo, tóc, giày theo tủ đồ. Hình do tools/sach/nguoi.py cắt ra từ tranh đã vẽ.
// Mỗi dáng có một hình (img/sach/nguoi/<ai>-<dáng>.webp) và một mặt nạ (…-m.webp): đỏ là áo, lục là tóc, lam là giày.
import { url } from './ui.js';
// [rộng, cao của tệp, cao so với dáng đứng, chân cách mặt đất bao nhiêu lần dáng đứng]
const CO = { 'quan-dung': [205, 620, 1, 0], 'quan-mung': [342, 620, 1.008, 0], 'quan-nghi': [260, 620, 1.008, 0], 'quan-chao': [263, 620, 1.008, 0], 'quan-jump': [483, 585, .794, .206], 'quan-buon': [227, 620, 1.007, 0], 'quee-dung': [200, 620, 1, 0], 'quee-mung': [350, 620, 1, 0], 'quee-nghi': [253, 620, 1, 0], 'quee-chao': [272, 620, 1, 0], 'quee-jump': [453, 586, .778, .222], 'quee-buon': [218, 620, 1, 0], 'quy-dung': [352, 620, 1, 0], 'quy-mung': [487, 620, .952, 0], 'quy-nghi': [327, 620, .959, 0], 'quy-chao': [431, 620, .962, 0], 'quy-jump': [541, 588, .829, .181], 'quy-buon': [362, 620, .928, 0], 'quy-sleep': [446, 231, .543, 0] };
const AI = h => h === 'queenie' ? 'quee' : h === 'quy' || h === 'gb' ? h : h === 'giongkid' ? 'gb' : 'quan', CAO = { quan: 1, quee: 1, quy: .82 };
const GOC = { quan: { shirt: '#ffbf2f', hair: '#3a2a2c', shoes: '#fdfdfd' }, quee: { shirt: '#2aa7c9', hair: '#5a3324', shoes: '#ff5a6e' }, quy: {}, gb: {} }, HEX = /^#[0-9a-f]{6}$/i; // màu sẵn có trong tranh thì khỏi tô
const DAU = { 'quan-dung': [0, 205], 'quee-dung': [0, 200], 'quan-mung': [76, 212], 'quee-mung': [92, 210], 'gb-dung': [0, 300], 'quy-dung': [46, 250], 'quy-mung': [120, 250] }; // ô đầu trong hình: trái, rộng
const mau = (ai, look) => Object.fromEntries(['shirt', 'hair', 'shoes'].map(k => [k, look?.[k]]).filter(([k, v]) => GOC[ai][k] && HEX.test(v || '') && v.toLowerCase() !== GOC[ai][k]));
const KHO = new Map(), nho = (k, f, n = 60) => { if (!KHO.has(k)) { KHO.set(k, f().catch(e => { KHO.delete(k); throw e; })); if (KHO.size > n) KHO.delete(KHO.keys().next().value); } return KHO.get(k); };
const anh = t => nho(t, () => new Promise((r, j) => { const i = new Image(); i.onload = () => r(i); i.onerror = () => j(Error('thiếu hình ' + t)); i.src = url(`img/sach/nguoi/${t}.webp`); }));
const giay = (w, h) => Object.assign(document.createElement('canvas'), { width: w, height: h });
// mũ: chỗ đội trên đầu từng dáng [giữa trán x, mép mũ y, bề ngang đầu, độ nghiêng]; từng mũ [rộng so với đầu, mép trán nằm ở bao nhiêu phần chiều cao mũ, lệch ngang]
const DAT = { 'quan-dung': [102, 84, 168, 0], 'quan-mung': [160, 76, 166, -3], 'quan-nghi': [106, 84, 172, -10], 'quan-chao': [158, 82, 172, 2], 'quan-jump': [222, 82, 180, -5], 'quan-buon': [116, 114, 184, 0], 'quee-dung': [90, 84, 152, -5], 'quee-mung': [170, 82, 158, -2], 'quee-nghi': [132, 84, 166, -10], 'quee-chao': [131, 86, 168, -5], 'quee-jump': [242, 84, 164, 6], 'quee-buon': [104, 120, 176, -4] };
const MU = { band: [1.06, .62, .02], non: [1.5, .93, 0], wrap: [1.1, .9, 0], crown: [1, .98, 0], helmet: [1.14, .62, 0] }, PAD = 110; // chừa thêm PAD điểm ảnh ở trên và hai bên cho mũ
const coMu = (ai, d, l) => MU[l?.hat] && DAT[`${ai}-${d}`];
/** Hình một dáng đã tô màu trang phục, có mũ thì khung rộng thêm PAD ở trên và hai bên. Trả về canvas dùng chung, đừng vẽ đè lên. */
export const hinh = (hero, dang, look) => {
  const ai = AI(hero), g = coMu(ai, dang, look); if (!g) return than(hero, dang, look);
  return nho(`mu ${ai}-${dang} ${look.hat} ${JSON.stringify(mau(ai, look))}`, async () => {
    const [a, m] = await Promise.all([than(hero, dang, look), anh('mu-' + look.hat)]), c = giay(a.width + 2 * PAD, a.height + PAD), x = c.getContext('2d'), [k, y, lech] = MU[look.hat], w = g[2] * k, h = w * m.naturalHeight / m.naturalWidth;
    x.drawImage(a, PAD, PAD); x.translate(PAD + g[0], PAD + g[1]); x.rotate(g[3] * Math.PI / 180); if (look.hat === 'band') x.scale(-1, 1); x.drawImage(m, -w / 2 + lech * w, -h * y, w, h); return c; // đuôi khăn lật ra phía sau tai, không che mắt
  });
};
const than = (hero, dang, look) => {
  const ai = AI(hero), t = `${ai}-${dang}`, M = mau(ai, look), ds = Object.entries(M);
  return nho(t + JSON.stringify(M), async () => {
    const [a, m] = await Promise.all([anh(t), ds.length ? anh(t + '-m') : null]), W = a.naturalWidth, H = a.naturalHeight, c = giay(W, H), x = c.getContext('2d', { willReadFrequently: !!m }); x.drawImage(a, 0, 0); if (!m) return c;
    const n = giay(W, H), y = n.getContext('2d', { willReadFrequently: true }); y.drawImage(m, 0, 0, W, H); const A = x.getImageData(0, 0, W, H), p = A.data, q = y.getImageData(0, 0, W, H).data;
    for (const [k, v] of ds) {
      const o = { shirt: 0, hair: 1, shoes: 2 }[k], T = [1, 3, 5].map(i => parseInt(v.slice(i, i + 2), 16)), hg = new Uint32Array(256); let N = 0; const L = i => p[i] * .3 + p[i + 1] * .59 + p[i + 2] * .11;
      for (let i = 0; i < p.length; i += 4) if (q[i + o] > 150 && p[i + 3] > 200) { hg[L(i) | 0]++; N++; } let g = 0, s = 0; for (; g < 255 && s < N * .6; g++) s += hg[g]; g ||= 128; // độ sáng thường gặp của mảng áo làm mốc
      for (let i = 0; i < p.length; i += 4) { const z = q[i + o] / 255; if (z < .03) continue; let r = L(i) / g; if (k === 'hair') r = r * .75 + .12; for (let j = 0; j < 3; j++) { const u = r < 1 ? T[j] * r : T[j] + (255 - T[j]) * Math.min(1, (r - 1) * .55); p[i + j] = p[i + j] * (1 - z) + u * z; } }
    } x.putImageData(A, 0, 0); return c;
  });
};
/** Đầu nhân vật cho thẻ tên, bảng điểm: chuỗi HTML, tự vẽ khi được đưa vào trang */
export const dau = (look, hero, vui) => `<nv-dau class="hd" data-h="${AI(hero)}" data-l="${Object.entries(mau(AI(hero), look)).map(([k, v]) => k + v).join()}"${MU[look?.hat] ? ` data-mu="${look.hat}"` : ''}${vui ? ' data-v' : ''} aria-hidden="true"></nv-dau>`;
customElements.get('nv-dau') || customElements.define('nv-dau', class extends HTMLElement {
  async connectedCallback() {
    if (this.firstChild) return; const ai = this.dataset.h, d = 'v' in this.dataset && ai !== 'gb' ? 'mung' : 'dung', look = Object.fromEntries((this.dataset.l || '').split(',').filter(Boolean).map(s => s.split(/(?=#)/))), c = giay(200, 228), mu = this.dataset.mu; if (mu) look.hat = mu; this.append(c);
    const s = await hinh(ai === 'quee' ? 'queenie' : ai, d, look).catch(() => null), [x, w] = DAU[`${ai}-${d}`]; if (!s) return; const M = coMu(ai, d, look), r = M ? w * 1.34 : w; c.getContext('2d').drawImage(s, M ? x + PAD - (r - w) / 2 : x, M ? PAD - w * .36 : 0, r, r * 1.14, 0, 0, 200, 228);
  }
});
// việc nhân vật 3D trước đây làm được, nay ứng với dáng nào và cử động nào
const VIEC = { idle: ['dung', 'tho'], wave: ['chao', 'vay'], cheer: ['mung', 'mung'], clap: ['mung', 'mung'], jump: ['jump', 'nhay'], think: ['nghi', 'tho'], sad: ['buon', 'tho'], talk: ['chao', 'vay'], sleep: ['sleep', 'ngu'] };
/** Một nhân vật đứng được trong cảnh. el là thẻ .nv, chân ở giữa cạnh dưới; đặt chiều cao bằng --h. action(việc, giây) rồi tự đứng lại. */
export function nguoi({ hero = 'quan', look = {} } = {}, viec = 'idle') {
  const ai = AI(hero), el = document.createElement('div'); el.className = 'nv nv-' + ai; el.style.setProperty('--k', CAO[ai]); el.innerHTML = '<i class="nv-b"></i><div class="nv-t"></div>'; const than = el.lastChild; let het, my = 0, dang = '';
  const N = {
    el, look, viec: '', async action(v, s) {
      clearTimeout(het); const [d, cu] = VIEC[v] || VIEC.idle, lan = ++my, co = CO[`${ai}-${d}`] ? d : 'dung'; N.viec = v; if (s || v === 'jump') het = setTimeout(() => N.action('idle'), (s || 1.5) * 1000);
      const c = await hinh(hero, co, N.look).catch(() => null); if (!c || lan !== my) return N; const [, h, cao, nang] = CO[`${ai}-${co}`];
      if (dang !== co || !than.lastChild) { dang = co; const k = giay(c.width, c.height); k.getContext('2d').drawImage(c, 0, 0); k.style.cssText = `height:${cao * c.height / h * 100}%;bottom:${nang * 100}%`; const cu2 = [...than.children]; than.append(k); cu2.forEach(x => { x.classList.add('di'); setTimeout(() => x.remove(), 170); }); }
      than.className = 'nv-t'; void than.offsetWidth; than.className = 'nv-t nv-' + cu; return N;
    },
    async mac(l) { N.look = l; dang = ''; return N.action(N.viec === 'jump' ? 'idle' : N.viec); }, tat() { clearTimeout(het); my++; el.remove(); }
  }; N.san = N.action(viec); return N;
}
