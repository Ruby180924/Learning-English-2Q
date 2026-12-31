// Vẽ mắt, miệng một lần vào bảng hình (atlas), đổi nét mặt bằng cách dời khung: rất nhẹ cho điện thoại.
import * as THREE from '../vendor/three.module.min.js';
const CW = 400, CH = 244, EC = 4, ER = 4, MW = 256, MH = 160, MC = 4, MR = 3;
export const EYES = ['open', 'half', 'shut', 'happy', 'sad', 'angry', 'wow', 'wink', 'side', 'star', 'soft', 'grump', 'glow'];
export const MOUTHS = ['smile', 'shut', 'a', 'e', 'o', 'grin', 'sad', 'wavy', 'tiny', 'laugh', 'tongue', 'cat'];
const mk = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };

function eye(g, x, y, s, st, o) {           // một mắt; s = 1 mắt trái màn hình soi gương
  const W = 47, H = 65, ink = o.ink; g.save(); g.translate(x, y); g.scale(s, 1); g.lineCap = g.lineJoin = 'round';
  const brow = (dy, tilt, len = o.bl || 24) => { g.save(); g.translate(2, -88 + dy); g.rotate(tilt - (tilt > .3 ? 0 : o.bt || 0)); g.strokeStyle = o.brow; g.lineWidth = o.bw || 9.5; g.beginPath(); g.moveTo(-len, 4); g.quadraticCurveTo(0, -7, len, 4); g.stroke(); g.restore(); };
  const arc = (up, w = 44, d = 28, lw = 12) => { g.strokeStyle = ink; g.lineWidth = lw; g.beginPath(); g.moveTo(-w, up ? 10 : -4); g.quadraticCurveTo(0, up ? 10 - d * 2 : -4 + d * 1.5, w, up ? 10 : -4); g.stroke(); };
  const ball = (kx = 1, ky = 1, px = 0) => {
    g.save(); g.beginPath(); g.ellipse(0, 0, W * kx, H * ky, 0, 0, 7); g.clip();
    let q = g.createLinearGradient(0, -H, 0, H); q.addColorStop(0, o.c0); q.addColorStop(.5, o.c1); q.addColorStop(1, o.c2); g.fillStyle = q; g.fillRect(-60, -80, 120, 160);
    q = g.createRadialGradient(px, 26 * ky, 2, px, 22 * ky, 40); q.addColorStop(0, o.glow); q.addColorStop(1, 'rgba(255,190,110,0)'); g.fillStyle = q; g.fillRect(-60, -80, 120, 160);
    g.fillStyle = o.c0; g.beginPath(); g.ellipse(px, 2, W * .5 * kx, H * .52 * ky, 0, 0, 7); g.fill();
    g.fillStyle = '#fff'; g.beginPath(); g.ellipse(-14 * s + px, -24 * ky, 16, 20 * ky, 0, 0, 7); g.fill(); g.beginPath(); g.arc(17 * s + px, 25 * ky, 8, 0, 7); g.fill();
    g.restore();
    g.strokeStyle = ink; g.lineWidth = 9; g.beginPath(); g.ellipse(0, 0, W * kx + 1, H * ky + 1, 0, Math.PI * 1.08, Math.PI * 1.95); g.stroke();
    if (o.wing) { g.lineWidth = 7; g.beginPath(); g.moveTo(W * kx - 3, -26 * ky); g.quadraticCurveTo(W * kx + 9, -27 * ky, W * kx + 20, -38 * ky); g.stroke(); }
    if (o.lash) { g.lineWidth = 6.5; g.beginPath(); g.moveTo(W * kx - 1, -20 * ky); g.lineTo(W * kx + 13, -30 * ky); g.moveTo(W * kx - 6, -33 * ky); g.lineTo(W * kx + 5, -45 * ky); g.stroke(); }
  };
  const lid = (d, tilt) => { g.save(); g.globalCompositeOperation = 'destination-out'; g.rotate(tilt); g.fillRect(-70, -90, 140, 90 - H + d); g.restore(); g.save(); g.rotate(tilt); g.strokeStyle = ink; g.lineWidth = 10; g.beginPath(); g.moveTo(-W, d - H); g.lineTo(W + 2, d - H); g.stroke(); g.restore(); };
  switch (st) {
    case 'open': ball(); brow(0, -.04); break;
    case 'half': ball(1, .55); brow(8, 0); break;
    case 'shut': arc(false); brow(6, 0); break;
    case 'happy': arc(true); brow(-6, -.05); break;
    case 'soft': arc(false, 34, 18); brow(4, .1); break;
    case 'sad': ball(.96, .94); brow(2, .34); break;
    case 'angry': ball(1, .95); lid(22, -.22); brow(20, -.36, 26); break; // đuôi mắt hếch lên, đầu mày chúc xuống
    case 'wow': ball(1.08, 1.12); brow(-14, 0); break;
    case 'wink': if (s > 0) { ball(); brow(0, 0); } else { arc(true); brow(-4, 0); } break;
    case 'side': ball(1, 1, 9 * s); brow(0, 0); break;
    case 'grump': ball(.95, .9); lid(38, -.08); brow(30, -.2, 27); break;
    case 'glow': ball(); break;
    case 'star': { g.fillStyle = '#ffb400'; g.strokeStyle = '#a65a00'; g.lineWidth = 7; g.beginPath(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 22 : 47, a = -Math.PI / 2 + i * Math.PI / 5; g.lineTo(Math.cos(a) * r, Math.sin(a) * r); } g.closePath(); g.stroke(); g.fill(); g.fillStyle = '#fff6c9'; g.beginPath(); g.arc(-8 * s, -12, 7, 0, 7); g.fill(); brow(-10, 0); }
  }
  g.restore();
}
function mouth(g, st) {
  const ink = '#6b2a22', red = '#a83235', tg = '#ff8d86'; g.lineCap = g.lineJoin = 'round'; g.strokeStyle = ink; g.lineWidth = 8.5;
  const open = (w, h, y = 0, teeth) => {
    g.save(); g.beginPath(); g.moveTo(-w, y - h * .42); g.quadraticCurveTo(0, y - h * .62, w, y - h * .42); g.bezierCurveTo(w * 1.02, y + h * .75, w * .5, y + h, 0, y + h); g.bezierCurveTo(-w * .5, y + h, -w * 1.02, y + h * .75, -w, y - h * .42); g.closePath();
    g.fillStyle = red; g.fill(); g.clip(); g.fillStyle = tg; g.beginPath(); g.ellipse(0, y + h * .95, w * .68, h * .55, 0, 0, 7); g.fill(); if (teeth) { g.fillStyle = '#fff'; g.beginPath(); g.roundRect(-w * .82, y - h * .75, w * 1.64, h * .48, 8); g.fill(); } g.restore();
    g.lineWidth = 6; g.stroke();
  };
  const line = (...p) => { g.beginPath(); g.moveTo(p[0], p[1]); p.length > 6 ? g.bezierCurveTo(...p.slice(2)) : g.quadraticCurveTo(...p.slice(2)); g.stroke(); };
  switch (st) {
    case 'smile': line(-26, -6, 0, 20, 26, -6); break; case 'shut': line(-15, 0, 0, 5, 15, 0); break;
    case 'a': open(29, 36, -4, 1); break; case 'e': open(33, 20, -2, 1); break;
    case 'o': g.fillStyle = red; g.beginPath(); g.ellipse(0, 0, 15, 20, 0, 0, 7); g.fill(); g.lineWidth = 6; g.stroke(); break;
    case 'grin': open(42, 34, -8, 1); break; case 'laugh': open(47, 52, -10, 1); break;
    case 'sad': line(-22, 12, 0, -14, 22, 12); break; case 'wavy': line(-26, 4, -10, -16, 8, 18, 26, -2); break; case 'tiny': open(13, 12, 0); break;
    case 'tongue': line(-24, -6, 0, 16, 24, -6); g.fillStyle = tg; g.beginPath(); g.roundRect(0, 4, 20, 24, 10); g.fill(); g.lineWidth = 5; g.stroke(); break;
    case 'cat': line(-24, -4, -12, 14, 0, -3); line(0, -3, 12, 14, 24, -4); break;
  }
}
const cache = {};
export function eyeAtlas(kind = 'boy') {
  if (cache[kind]) return cache[kind];
  const o = { ink: '#2a1613', brow: '#4a2c25', c0: '#23110e', c1: '#4c2718', c2: '#a35f2c', glow: 'rgba(255,196,120,.85)', lash: kind === 'girl' };
  if (kind === 'gold') Object.assign(o, { ink: '#3b2407', brow: '#7a5410', c0: '#1d2a2a', c1: '#1f5550', c2: '#3fb59b', glow: 'rgba(170,255,220,.8)' });
  if (kind === 'foe') Object.assign(o, { c0: '#2b0f1c', c1: '#6a1f3a', c2: '#d04a5a', glow: 'rgba(255,150,140,.8)' });
  if (kind === 'fire') Object.assign(o, { ink: '#3a1508', brow: '#0000', c0: '#ff5a1f', c1: '#ff9d2e', c2: '#ffe27a', glow: 'rgba(255,250,210,.95)' });
  // tập 2: Sơn Tinh mắt xanh rừng, mày rậm; Thủy Tinh mắt xanh nước, mày xếch, đuôi mắt dài; Mị Nương mắt nâu hồng, mi cong
  if (kind === 'son') Object.assign(o, { brow: '#33251f', bw: 17, bl: 28, c0: '#16211a', c1: '#2f5a35', c2: '#8fbf4d', glow: 'rgba(240,235,140,.85)' });
  if (kind === 'thuy') Object.assign(o, { ink: '#0f1f3d', brow: '#1b3f86', bw: 10.5, bt: .20, wing: 1, c0: '#0a1c38', c1: '#155a9c', c2: '#45cbe8', glow: 'rgba(190,250,255,.9)' });
  if (kind === 'nuong') Object.assign(o, { ink: '#2a1320', brow: '#3a222b', bw: 8, lash: 1, c0: '#2a0f16', c1: '#6b2a33', c2: '#c9743f', glow: 'rgba(255,205,150,.9)' });
  if (kind === 'ga') Object.assign(o, { brow: '#7a1f14', bw: 16, bl: 30, bt: .22, c0: '#2a1208', c1: '#8a3a10', c2: '#ffb52e', glow: 'rgba(255,225,130,.95)' }); // gà chín cựa
  if (kind === 'old') Object.assign(o, { brow: '#e9e4da' });
  const c = mk(CW * EC, CH * ER), g = c.getContext('2d');
  EYES.forEach((s, i) => { const x = (i % EC) * CW, y = (i / EC | 0) * CH; g.save(); g.beginPath(); g.rect(x, y, CW, CH); g.clip(); eye(g, x + CW * .5 - 107, y + 150, -1, s, o); eye(g, x + CW * .5 + 107, y + 150, 1, s, o); g.restore(); });
  return cache[kind] = c;
}
export function mouthAtlas() {
  if (cache.mouth) return cache.mouth; const c = mk(MW * MC, MH * MR), g = c.getContext('2d');
  MOUTHS.forEach((s, i) => { g.save(); g.translate((i % MC) * MW + MW / 2, (i / MC | 0) * MH + MH / 2); mouth(g, s); g.restore(); }); return cache.mouth = c;
}
function tex(canvas, cols, rows) { const t = new THREE.CanvasTexture(canvas); t.colorSpace = THREE.SRGBColorSpace; t.repeat.set(1 / cols, 1 / rows); t.anisotropy = 4; t.flipY = true; return t; }
export const eyeTex = k => tex(eyeAtlas(k), EC, ER);
export const mouthTex = () => tex(mouthAtlas(), MC, MR);
export function setCell(t, list, name, cols, rows) { let i = list.indexOf(name); if (i < 0) i = 0; t.offset.set((i % cols) / cols, 1 - ((i / cols | 0) + 1) / rows); }
export const setEyes = (t, n) => setCell(t, EYES, n, EC, ER), setMouth = (t, n) => setCell(t, MOUTHS, n, MC, MR);
