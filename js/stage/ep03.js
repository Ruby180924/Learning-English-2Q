// Tập 3, Bánh chưng, bánh giầy: đồ vật nặn riêng và bờ sông trên con đê. Mọi hình dựng bằng công thức, không lấy từ nguồn ngoài.
import * as THREE from '../vendor/three.module.min.js';
import { props, prop, scatter, clay } from './pack.js';
import { FX } from './fx.js';
import { Chibi } from './chibi.js';
import { ground, water, hills, clouds } from './sets.js';
import { Life, GEO, CALM, along, flock, ridges, mold, ball, tube, box } from './life.js';
import { VAT, CAM, CANH, NAN, Vat } from './them.js';
const S = Math.sin, C = Math.cos, PI = Math.PI, sst = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
const noise = (x, z) => S(x * 1.3 + z * .7) * .5 + S(x * .6 - z * 1.7 + 2) * .3 + S(x * 2.9 + z * 2.3 + 1) * .2;
const ring = (r, k, n = 32) => new THREE.TorusGeometry(r, k, 7, n);
// khối vuông bo góc
const vuong = (w, h, d, r = .03, n = 8) => { const q = new THREE.BoxGeometry(2, 2, 2, n, n, n), p = q.attributes.position, N = q.attributes.normal, b = [w / 2, h / 2, d / 2], f = u => Math.sign(u) * (1 - (1 - Math.abs(u)) ** 1.9); for (let i = 0; i < p.count; i++) { const v = [p.getX(i), p.getY(i), p.getZ(i)].map((u, k) => f(u) * b[k]), c = v.map((u, k) => Math.max(r - b[k], Math.min(b[k] - r, u))), e = v.map((u, k) => u - c[k]), l = Math.hypot(...e) || 1; p.setXYZ(i, ...c.map((u, k) => u + e[k] / l * r)); N.setXYZ(i, ...e.map(u => u / l)); } return q; };
const la = (l, w) => [ball(18, 10), null, [w, .010, l]];                     // lá dong: bầu dục mỏng

/* ---------- Nặn thêm vào gói đồ vật. Mỗi mảnh: màu, chất liệu, các khối [khối, chỗ đặt, cỡ, xoay] ---------- */
const DO = {
  // bánh chưng: vuông, gói lá dong, buộc lạt
  banhchung: { la: ['#4f9340', 'cloth', [[vuong(.34, .15, .34, .04), [0, .076, 0]]]], gap: ['#3a7a33', 'cloth', [[vuong(.15, .014, .33, .006, 4), [-.082, .152, 0]], [vuong(.15, .014, .33, .006, 4), [.082, .150, 0]]]], lat: ['#efdca0', 'cloth', [...[-.062, .062].flatMap(a => [[vuong(.354, .170, .020, .008, 4), [0, .077, a]], [vuong(.020, .170, .354, .008, 4), [a, .077, 0]]]), [ring(.030, .009, 16), [.03, .172, .012], null, [1.2, 0, .5]], [ring(.030, .009, 16), [-.03, .172, -.008], null, [1.3, .3, -.4]], [ball(8, 6), [0, .170, 0], .016]]] },
  // bánh giầy: tròn, trắng, mềm, lót lá chuối
  banhgiay: { la: ['#6fb252', 'cloth', [[tube(.205, .19, .014, 32), [0, .008, 0]]]], a: ['#fffaf0', 'clay', [[ball(28, 16), [0, .066, 0], [.172, .066, .172]]]] },
  // bánh chưng đã cắt, bày trên lá: thấy đậu vàng, thịt hồng
  banhcat: { la: ['#5aa24a', 'cloth', [[vuong(.52, .012, .52, .006, 4), [0, .008, 0], null, [0, .35, 0]], [vuong(.46, .012, .46, .006, 4), [0, .014, 0], null, [0, -.3, 0]]]], vo: ['#a9bf55', 'clay', [[vuong(.15, .13, .15, .018), [-.078, .084, -.078]], [vuong(.15, .13, .15, .018), [.078, .084, -.078]], [vuong(.15, .13, .15, .018), [-.078, .084, .078]]]], dau: ['#ffd95e', 'clay', [[box(.120, .062, .006), [.078, .084, -.001]], [box(.006, .062, .120), [-.001, .084, .078]], [box(.110, .062, .006), [-.078, .084, .155]]]], thit: ['#e58f84', 'clay', [[ball(8, 6), [.07, .084, .001], [.034, .018, .006]], [ball(8, 6), [.001, .084, .07], [.006, .018, .034]], [ball(8, 6), [-.08, .084, .157], [.032, .018, .006]]]] },
  // miếng bánh cầm tay
  miengbanh: { vo: ['#a9bf55', 'clay', [[vuong(.13, .11, .085, .018), [0, 0, 0]]]], dau: ['#ffd95e', 'clay', [[box(.112, .052, .089), [0, 0, 0]]]], thit: ['#e58f84', 'clay', [[ball(8, 6), [.005, 0, .044], [.034, .017, .007]], [ball(8, 6), [.005, 0, -.044], [.034, .017, .007]]]] },
  // mâm bồng sơn son thếp vàng
  mambong: { a: ['#c8372a', 'gloss', [[tube(.17, .23, .05, 36), [0, .025, 0]], [tube(.075, .13, .15, 28), [0, .12, 0]], [tube(.38, .24, .07, 44), [0, .225, 0]]]], v: ['#efb63e', 'gold', [[ring(.375, .016, 48), [0, .258, 0], null, [PI / 2, 0, 0]], [ring(.225, .012, 40), [0, .044, 0], null, [PI / 2, 0, 0]], [ring(.082, .012, 28), [0, .165, 0], null, [PI / 2, 0, 0]]]] },
  // cối giã xôi, chày gỗ
  coi: { a: ['#a8744a', 'clay', [[tube(.21, .15, .26, 28), [0, .13, 0]], [tube(.17, .20, .05, 28), [0, .025, 0]]]], v: ['#c08d5c', 'clay', [[ring(.200, .026, 36), [0, .262, 0], null, [PI / 2, 0, 0]]]], xoi: ['#fffaf0', 'clay', [[ball(18, 10), [0, .245, 0], [.175, .065, .175]]]] },
  chay: { a: ['#c79a62', 'clay', [[tube(.024, .024, .56, 10), [0, .16, 0]], [tube(.046, .052, .20, 14), [0, .42, 0]], [tube(.040, .036, .09, 12), [0, -.12, 0]]]] },
  // lá dong: một tàu lá to, một xếp lá
  ladong: { a: ['#4fa544', 'cloth', [[ball(26, 10), [0, .62, 0], [.30, .62, .012]]]], g: ['#a9d873', 'cloth', [[tube(.007, .015, 1.36, 6), [0, .55, .008]], ...[-1, 1].flatMap(s => [.28, .46, .64, .82].map(y => [tube(.003, .005, .25, 4), [s * .10, y + .06, .010], null, [0, 0, -s * 1.05]]))]] },
  laxep: { a: ['#4fa544', 'cloth', [[...la(.34, .16)], [...la(.33, .15)], [...la(.34, .16)]].map(([g, , s], i) => [g, [(i - 1) * .05, .016 + i * .016, (i - 1) * .03], s, [0, .5 - i * .42, 0]])], g: ['#a9d873', 'cloth', [[tube(.004, .007, .74, 5), [.05, .062, .03], null, [PI / 2, -.34, 0]]]] },
  // bếp củi, nồi bánh
  noi: { da: ['#a59a90', 'clay', [0, 2.09, 4.19].map(a => [ball(12, 8), [C(a + .5) * .24, .09, S(a + .5) * .24], [.10, .11, .10]])], cui: ['#8a5a34', 'clay', [-.5, .3, 1.2].map((a, i) => [tube(.030, .034, .56, 8), [S(a) * .16, .06 + i * .02, C(a) * .16], null, [PI / 2, a, 0, 'YXZ']])], a: ['#5b5250', 'iron', [[tube(.30, .26, .30, 36), [0, .36, 0]], [ball(28, 10), [0, .22, 0], [.26, .07, .26]]]], v: ['#8b7f78', 'iron', [[ring(.300, .022, 40), [0, .51, 0], null, [PI / 2, 0, 0]], [ring(.055, .015, 16), [.33, .42, 0], null, [0, 0, 0]], [ring(.055, .015, 16), [-.33, .42, 0], null, [0, 0, 0]]]], vung: ['#b98a52', 'clay', [[ball(28, 10), [0, .515, 0], [.29, .085, .29]], [ball(12, 8), [0, .61, 0], .036]]] },
  // rương vàng của hoàng tử cả
  ruong: { a: ['#9a5f34', 'clay', [[vuong(.54, .26, .34, .03, 4), [0, .13, 0]], [vuong(.54, .09, .32, .04, 4), [0, .385, -.225], null, [-1.25, 0, 0]]]], v: ['#ffc52e', 'gloss', [[vuong(.05, .27, .352, .01, 4), [-.17, .13, 0]], [vuong(.05, .27, .352, .01, 4), [.17, .13, 0]], [vuong(.09, .10, .03, .01, 4), [0, .19, .17]], [ball(20, 10), [0, .24, 0], [.23, .10, .13]], ...Array.from({ length: 17 }, (_, i) => { const a = i * 2.4, r = .05 + (i % 5) * .035; return [tube(.045, .045, .014, 14), [C(a) * r * 1.35, .335 - r * .42, S(a) * r * .75], null, [S(i * 3) * .55, 0, C(i * 5) * .55]]; })]] },
  // quả lạ trôi sông: chỉ là một quả bóng xanh to, chưa lộ gì hơn (tập 4 mới kể tiếp)
  quala: { a: ['#4db14f', 'gloss', [[ball(36, 24), [0, .05, 0], [.30, .27, .28]]]] },
};
NAN.push(pk => { for (const n in DO) for (const k in DO[n]) { const [c, m, L] = DO[n][k]; pk.parts[n + '.' + k] = { c, m }; pk.geo[n + '.' + k] = mold(L.map(([g, p, s, r]) => [g, '#fff', p, s, r])); } });

/* ---------- Đồ cầm tay: [tay, xoay, chỗ đặt, cỡ] ---------- */
CAM.miengbanh = ['R', [0, .3, 0], [-.02, .03, .05], 1.1];
CAM.chay = ['R', [PI / 2, 0, 0], [0, 0, .04], 1.0];
CAM.ladong = ['L', [0, 0, -1.9], [0, 0, .02], 1.15];

/* ---------- Vai mượn nhân vật có sẵn, đổi màu áo ---------- */
const vai = (goc, colors, hide) => (st, id, o = {}) => Chibi.load(goc, { id, ...o, colors, hide });
VAT.lang = vai('farmer', { shirt: '#b9744a', sash: '#f2c24a', trousers: '#6a4a38' });
VAT.prince1 = vai('envoy', { shirt: '#2f6fc4' });
VAT.prince2 = vai('envoy', { shirt: '#cf4a3c', sash: '#ffdf8a', wrap: '#ffdf8a' });
VAT.prince3 = vai('envoy', { shirt: '#2f9470', sash: '#ffdf8a' });
VAT.prince4 = vai('envoy', { shirt: '#8a5fb8', sash: '#ffd23f' });
VAT.elder = vai('king', { shirt: '#fff8e8', skirt: '#f1e4c8', sash: '#efc053', hair: '#f4f1ea', beard: '#f7f4ee', shoes: '#d8b98c' }, ['wrap', 'feather', 'feather2', 'gem']);

/* ---------- Vật đứng trong cảnh ---------- */
const vat = (f, tick, thang) => async st => { const pk = await props(), g = new THREE.Group(), P = (k, p = [0, 0, 0], s = 1, r = 0, o = {}) => { const q = prop(pk, k, { s, p, r, ...o }); g.add(q); return q; }; const u = f(P, g, st) || {}; return new Vat(g, tick && ((t, dt, v) => tick(t, dt, v, u, st)), thang); };
VAT.banhchung = vat(P => { P('banhchung', [0, 0, 0], 1, .45); });
VAT.banhgiay = vat(P => { P('banhgiay'); });
// hai chiếc bánh bay lơ lửng trong giấc mơ, nghiêng ra ngoài cho em thấy hình tròn, hình vuông
const bay = (n, k) => vat(P => ({ q: P(n, [0, -.07, 0], k) }), (t, dt, v, u) => { u.q.rotation.set(.85, S(t * .8) * .5, 0, 'XYZ'); v.body.position.y = S(t * 1.9) * .03; }, 1);
VAT.tronbay = bay('banhgiay', 1.15);
VAT.vuongbay = bay('banhchung', 1.05);
VAT.haibanh = vat(P => { P('mambong'); P('banhgiay', [-.165, .262, .03], .92); P('banhchung', [.165, .262, .02], .84, .28); });   // hai chiếc bánh trên mâm
VAT.banhcat = vat(P => { P('banhcat'); });
VAT.coi = vat(P => { P('coi'); });
VAT.laxep = vat(P => { P('laxep'); });
VAT.ruong = vat(P => { P('ruong'); });
VAT.gaothung = vat(P => { P('basket'); });
VAT.dauthit = vat(P => { P('bowl', [-.13, 0, .02], 1.9, 0, { colors: { a: '#fff1dc', rice: '#ffd24a' } }); P('bowl', [.15, 0, 0], 1.9, 0, { colors: { a: '#fff1dc', rice: '#e58f84' } }); });
// nồi bánh đang sôi: lửa liếm quanh đáy, hơi nước bay lên
VAT.noi = vat((P, g) => { P('noi'); const L = []; for (let i = 0; i < 9; i++) { const a = i * .698, big = i % 3 === 0, m = new THREE.Mesh(mold([[new THREE.ConeGeometry(1, 1, 10, 3), '#fff', [0, .5, 0]]]), new THREE.MeshBasicMaterial({ color: i % 2 ? '#ff7a12' : '#ffb21e', toneMapped: false })); m.position.set(C(a) * .19, .03, S(a) * .19); m.userData.k = [big ? .062 : .050, big ? .27 : .20, a * 3]; g.add(m); L.push(m); } return { L }; }, (t, dt, v, u, st) => { for (const m of u.L) { const [w, h, q] = m.userData.k, k = 1 + S(t * 9 + q) * .22 + S(t * 15 + q * 2) * .12; m.scale.set(w, h * k, w); m.rotation.z = S(t * 7 + q) * .10; } if (dt > .005 && !CALM && v.visible && ((t * 9) | 0) !== (((t - dt) * 9) | 0)) { const p = v.position, s = v.scale.x; FX.smoke(st.fx, [p.x + S(t * 5) * .1, p.y + .62 * s, p.z]); } });
// cá to giãy đành đạch
VAT.ca = vat((P, g) => { const vc = (L, k = 'gloss') => { const m = new THREE.Mesh(mold(L), clay('#ffffff', k, { vc: 1 })); m.castShadow = m.receiveShadow = true; return m; }; const mau = (x, y) => y < -.05 ? '#f3f7f4' : y < .02 ? '#9fd3dc' : '#3f92b8', than = vc([[ball(30, 18), mau, [0, 0, 0], [.46, .19, .135]], [ball(14, 8), '#f29a3d', [-.02, .20, 0], [.17, .075, .020], [0, 0, -.12]], ...[1, -1].flatMap(s => [[ball(10, 6), '#f29a3d', [.12, -.07, s * .125], [.085, .045, .014], [.5 * s, 0, -.5]], [ball(12, 9), '#ffffff', [.315, .055, s * .092], [.050, .052, .026]], [ball(10, 8), '#1d1a22', [.328, .055, s * .112], [.026, .030, .013]]]), [ball(10, 7), '#f0776a', [.452, -.018, 0], [.024, .030, .036]]]), duoi = new THREE.Group(); duoi.position.x = -.42; duoi.add(vc([[ball(12, 7), '#f29a3d', [-.13, .085, 0], [.15, .055, .018], [0, 0, -.62]], [ball(12, 7), '#f29a3d', [-.13, -.085, 0], [.15, .055, .018], [0, 0, .62]], [ball(10, 7), '#3f92b8', [-.01, 0, 0], [.075, .07, .06]]])); g.add(than, duoi); return { than, duoi }; }, (t, dt, v, u) => { const k = CALM ? .2 : 1; u.duoi.rotation.y = S(t * 11) * .55 * k; v.body.rotation.z = S(t * 5.5) * .07 * k; v.body.position.y = Math.abs(S(t * 5.5)) * .02 * k; });
// bong bóng mơ: đám mây nhỏ và hai chấm tròn bay lên
VAT.maymo = vat((P, g) => { const m = new THREE.Mesh(mold([[ball(22, 14), '#fff', [0, .62, 0], [.34, .235, .16]], [ball(18, 12), '#fff', [-.27, .57, .01], [.20, .165, .14]], [ball(18, 12), '#fff', [.28, .57, .01], [.21, .17, .14]], [ball(18, 12), '#fff', [.10, .74, 0], [.20, .16, .13]], [ball(14, 10), '#fff', [-.20, .27, .02], .070], [ball(12, 8), '#fff', [-.31, .10, .03], .042]]), clay('#fff6dc', 'glow', { glow: .42, rim: .3 })); g.add(m); const q = P('banhgiay', [-.10, .56, .165], .52), r = P('banhchung', [.13, .53, .165], .50, .4); q.rotation.x = r.rotation.x = .35; return {}; }, (t, dt, v) => { v.body.position.y = S(t * 1.8) * .025; v.body.rotation.z = S(t * 1.1) * .03; }, 1);
VAT.quala = vat((P, g) => { const q = P('quala'), f = new THREE.Mesh(new THREE.RingGeometry(.27, .40, 40), new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: .5, depthWrite: false })); f.rotation.x = -PI / 2; f.position.y = .012; g.add(f); return { q, f }; }, (t, dt, v, u) => { u.q.position.y = S(t * 1.9) * .035; u.q.rotation.set(S(t * 1.3) * .14, t * .25, S(t * 1.7) * .16); const k = (t * .55) % 1; u.f.scale.setScalar(1 + k * .55); u.f.material.opacity = .55 * (1 - k); });
// bảo khí: chiếc bánh chưng nhỏ buộc lạt vàng, lơ lửng và toả sáng
VAT.baokhi = vat((P, g, st) => { const q = P('banhchung', [0, -.08, 0], 1, 0, { colors: { la: '#45a04a', gap: '#2f8a3e', lat: '#ffd23f' } }); q.children.forEach(m => { m.material.emissive.set(m.name.endsWith('lat') ? '#ffb300' : '#7fd04a'); m.material.emissiveIntensity = m.name.endsWith('lat') ? .55 : .16; }); const h = new THREE.Sprite(new THREE.SpriteMaterial({ map: quang(), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: .5 })); h.scale.setScalar(.95); h.position.z = -.16; g.add(h); return { q, h }; }, (t, dt, v, u, st) => { u.q.rotation.set(.42, t * .9, 0); v.body.position.y = S(t * 2.2) * .025; u.h.material.opacity = .46 + S(t * 3.1) * .10; if (dt > .005 && v.visible && ((t * 7) | 0) !== (((t - dt) * 7) | 0)) { const p = v.position; FX.glitter(st.fx, [p.x, p.y + .02, p.z + .1, .22, .16, .1]); } }, 1);
let _q; const quang = () => { if (_q) return _q; const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), g = x.createRadialGradient(64, 64, 4, 64, 64, 64); g.addColorStop(0, 'rgba(255,236,150,1)'); g.addColorStop(.35, 'rgba(255,210,80,.55)'); g.addColorStop(1, 'rgba(255,190,40,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); _q = new THREE.CanvasTexture(c); _q.colorSpace = THREE.SRGBColorSpace; return _q; };
// chữ bị Hush nuốt: tấm thẻ vàng ghi đúng điểm ngữ pháp của tập, mỗi mức một chữ
const chu = (t, w) => vat((P, g) => { const m = new THREE.Mesh(mold([[vuong(w, .25, .07, .034), '#fff', [0, 0, 0]]]), clay('#ffd23f', 'glow', { glow: .28, rim: .5 })); m.castShadow = true; const c = document.createElement('canvas'); c.width = 1024 * w / .8 | 0; c.height = 320; const x = c.getContext('2d'); x.fillStyle = '#8a2a16'; x.font = '800 210px "Baloo 2", "Nunito", "Trebuchet MS", sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(t, c.width / 2, 172); const T = new THREE.CanvasTexture(c); T.colorSpace = THREE.SRGBColorSpace; T.anisotropy = 4; for (const s of [1, -1]) { const f = new THREE.Mesh(new THREE.PlaneGeometry(w, .25), new THREE.MeshBasicMaterial({ map: T, transparent: true, depthWrite: false })); f.position.z = s * .0365; if (s < 0) f.rotation.y = PI; g.add(f); } g.add(m); }, (t, dt, v) => { v.body.position.y = S(t * 3) * .03; v.body.rotation.set(0, S(t * 2.1) * .16, S(t * 2.6) * .06); }, 1);
VAT.chuhave = chu('have', .62);
VAT.chugoing = chu('going to', .86);

/* ---------- Hình 3D cho thẻ từ, cao khoảng 1 đơn vị ---------- */
const khoi = (L, kind = 'clay') => { const m = new THREE.Mesh(mold(L), clay('#ffffff', kind, { vc: 1 })); m.castShadow = m.receiveShadow = true; return m; };
// hình phẳng thì đung đưa, luôn quay mặt về phía em dù bục đang xoay
const phang = (t, v) => { v.rotation.y = S(t * .9) * .4 - (v.parent?.rotation.y || 0); };
VAT.thebanh = vat(P => { P('mambong', [0, 0, 0], 1.75); P('banhgiay', [-.29, .46, .05], 1.6); P('banhchung', [.29, .46, .03], 1.45, .28); });
VAT.thela = vat(P => { P('ladong', [.1, .05, 0], .98).rotation.z = -.16; }, (t, dt, v) => phang(t, v));
VAT.thethit = vat(P => { P('bowl', [0, .1, 0], 6.4, 0, { colors: { a: '#fff1dc', rice: '#e58f84' } }); });
VAT.thedau = vat(P => { P('bowl', [0, .1, 0], 6.4, 0, { colors: { a: '#fff1dc', rice: '#ffd24a' } }); });
VAT.thetron = vat(P => ({ q: P('banhgiay', [0, .55, 0], 2.5) }), (t, dt, v, u) => { phang(t, v); u.q.rotation.set(1.15, 0, 0); });
VAT.thevuong = vat(P => ({ q: P('banhchung', [0, .45, 0], 2.5) }), (t, dt, v, u) => { phang(t, v); u.q.rotation.set(1.0, 0, 0); });
VAT.thequa = vat((P, g) => { g.add(khoi([[vuong(.80, .60, .66, .05), '#e5483c', [0, .30, 0]], [vuong(.88, .16, .74, .04), '#f0604e', [0, .64, 0]], [vuong(.13, .74, .755, .02, 4), '#ffd23f', [0, .365, 0]], [vuong(.895, .74, .13, .02, 4), '#ffd23f', [0, .365, 0]], ...[1, -1].map(s => [ring(.13, .038, 24), '#ffd23f', [s * .13, .83, 0], [1.15, .8, 1], [.2, 0, s * .5]]), [ball(14, 10), '#ffc21a', [0, .77, 0], .062]])); });
// kế hoạch: tấm bảng tre, vẽ hai chiếc bánh và ba việc phải làm
VAT.thekehoach = vat((P, g) => { const m = khoi([[vuong(1.06, .92, .05, .02, 4), '#fff3d6', [0, .66, 0]], [box(1.16, .06, .09), '#b9834c', [0, 1.13, 0]], [box(1.16, .06, .09), '#b9834c', [0, .19, 0]], [tube(.16, .16, .03, 32), '#ffffff', [-.27, .90, .03], null, [PI / 2, 0, 0]], [ring(.16, .014, 32), '#c9823a', [-.27, .90, .045]], [box(.29, .29, .03), '#4f9340', [.25, .90, .03]], [box(.03, .29, .036), '#efdca0', [.25, .90, .03]], [box(.29, .03, .036), '#efdca0', [.25, .90, .03]], ...[.62, .48, .34].flatMap((y, i) => [[ball(12, 8), '#e5483c', [-.38, y, .035], [.042, .042, .02]], [box([.60, .48, .54][i], .038, .02), '#8a5a34', [-.26 + [.60, .48, .54][i] / 2, y, .03]]])]); m.rotation.x = -.08; g.add(m); }, (t, dt, v) => phang(t, v));
// gói bánh: nhân đã xếp, hai tàu lá gập vào rồi mở ra
VAT.thegoi = vat((P, g) => { g.add(khoi([[vuong(1.05, .03, .62, .012, 4), '#5aa24a', [0, .02, 0]], [vuong(.52, .16, .52, .05), '#fffaf0', [0, .115, 0]], [vuong(.40, .08, .40, .035), '#ffd95e', [0, .225, 0]], [ball(12, 8), '#e58f84', [-.07, .275, .04], [.09, .035, .055]], [ball(12, 8), '#e58f84', [.08, .275, -.05], [.08, .035, .05]]])); const L = [1, -1].map(s => { const j = new THREE.Group(); j.position.set(s * .30, .03, 0); const m = khoi([[ball(24, 10), '#4fa544', [s * .30, 0, 0], [.34, .012, .30]], [box(.56, .012, .012), '#a9d873', [s * .30, .012, 0]]]); j.add(m); g.add(j); return j; }); return { L }; }, (t, dt, v, u) => { const k = sst(-.35, .75, S(t * 1.5)); u.L.forEach((j, i) => { const s = i ? -1 : 1; j.rotation.z = s * (.25 + k * 2.05); j.position.y = .03 + k * .12; }); });
VAT.thequy = vat((P, g, st) => { g.add(khoi([[vuong(.86, .20, .70, .09), '#c8372a', [0, .12, 0]], ...[[1, 1], [1, -1], [-1, 1], [-1, -1]].map(([a, b]) => [ball(12, 9), '#ffd23f', [a * .40, .12, b * .32], .055])])); P('bowl', [0, .30, 0], 3.6); const h = new THREE.Sprite(new THREE.SpriteMaterial({ map: quang(), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: .6 })); h.scale.setScalar(1.7); h.position.set(0, .55, -.45); g.add(h); }, (t, dt, v, u, st) => { if (dt > .005 && ((t * 5) | 0) !== (((t - dt) * 5) | 0)) FX.glitter(st.fx, [0, .7, .15, .45, .28, .2]); });
VAT.theruong = vat(P => { P('ruong', [0, 0, .05], 1.85); });
VAT.themu = async st => { const A = await Chibi.load('king'), g = new THREE.Group(); for (const k in A.partMesh) A.partMesh[k].visible = /^(wrap|feather2?|gem)$/.test(k); A.scale.setScalar(1.75); A.position.y = -1.18; g.add(A); return new Vat(g, (t, dt) => { A.position.y = -1.18 + S(t * 1.6) * .02; }); };
VAT.thegia = async st => { const pk = await props(), A = await VAT.lang(st, 'thegia'), g = new THREE.Group(), [, r, p, k] = CAM.chay, c = prop(pk, 'chay', { s: k }); c.rotation.set(...r); c.position.set(...p); A.slots.handR.add(c); A.position.set(-.10, 0, -.22); A.rotation.y = .30; A.action('strike', { snap: 1 }); g.add(A, prop(pk, 'coi', { p: [.10, 0, .38], s: 1.05 })); return new Vat(g, (t, dt) => A.update(dt)); };
VAT.thenuot = async st => { const A = await Chibi.load('hush'), g = new THREE.Group(), c = await VAT.chugoing(st); A.scale.setScalar(1.35); A.position.set(0, 0, -.1); g.add(A, c); return new Vat(g, (t, dt) => { A.update(dt); c.update(dt); const k = (t * .42) % 1, z = 1 - sst(.55, .85, k); c.position.set(.85 - sst(.1, .8, k) * .85, .30 + S(k * PI) * .16, .55 - k * .25); c.scale.setScalar(Math.max(.001, z * .8)); A.face(k > .3 && k < .8 ? 'happy' : 'open', k > .3 && k < .8 ? 'a' : 'smile'); }); };

/* ---------- Bờ sông trên con đê: mặt đê cỏ, dốc xuống bến, sông rộng, làng xa bên kia bờ ---------- */
CANH.bosong = async st => {
  const pk = await props(), g = new THREE.Group(); let r0 = 19; const R = () => (r0 = (r0 * 16807) % 2147483647) / 2147483647, lite = st.lite;
  const path = x => .95 + S(x * .55) * .16, shore = x => S(x * .5 + 1) * .22 + S(x * 1.3) * .08;
  const H = (x, z) => { const q = z - shore(x); return noise(x * .55, z * .55) * .035 - sst(-.75, -3.0, q) * 1.05 + sst(-10.2, -12.4, z) * 1.35 - sst(.42, .22, Math.abs(z - path(x))) * .014; };
  const G1 = new THREE.Color('#6fb545'), G2 = new THREE.Color('#4c9a3c'), G3 = new THREE.Color('#a4d052'), P = new THREE.Color('#e2bf86'), SA = new THREE.Color('#ead0a0'), M = new THREE.Color('#a98f62');
  g.add(ground(34, 21, H, (x, z, k) => { const n = noise(x * 1.1, z * 1.1), m = noise(x * 4, z * 4), q = z - shore(x); k.copy(G1).lerp(G2, sst(0, .9, n)).lerp(G3, sst(.1, .9, -n) * .7); k.offsetHSL(0, 0, m * .012); k.lerp(P, sst(.44, .28, Math.abs(z - path(x)) + m * .05)); if (z > -9) { k.lerp(SA, sst(-1.55, -1.95, q + m * .06)); k.lerp(M, sst(-2.15, -2.6, q)); } return 1; }, { z: -5.4, nx: lite ? 110 : 150, nz: lite ? 80 : 110 }));
  const rip = Array.from({ length: 4 }, () => new THREE.Vector3(0, 99, 0)); g.add(water(46, 12, { p: [0, -.70, -7.2], a: '#2a9fb4', b: '#bdeee2', k: .95, rip }));
  g.add(scatter(pk, 'bamboo0', [[-4.6, -.5], [-5.7, .5], [5.3, -.4], [-7.4, -1.0]].map(([x, z]) => [x, H(x, z), z, R() * 6, 1 + R() * .3, R() * 2 - 1]), { wob: .9 }), scatter(pk, 'bamboo1', [[-5.2, -1.1], [4.6, -1.0], [6.4, .3], [-6.6, .2], [7.6, -.9]].map(([x, z]) => [x, H(x, z), z, R() * 6, 1 + R() * .3, R() * 2 - 1]), { wob: .9 }));
  g.add(scatter(pk, 'palm', [[-8.5, -12.2, 1.2], [-3.4, -12.6, 1.1], [2.2, -12.3, 1.25], [7.4, -12.5, 1.15], [3.7, -.95, 1.0]].map(([x, z, s]) => [x, H(x, z), z, R() * 6, s, R()]), { wob: .8 }), scatter(pk, 'bush', [[-3.7, -.75, 1], [4.0, -.55, .9], [-4.3, 1.2, 1.1], [4.9, 1.1, 1.1], [6.6, 1.3, 1.2], [-6.2, 1.5, 1.2]].map(([x, z, s]) => [x, H(x, z), z, R() * 6, s, R() * 2 - 1]), { wob: .5 }), scatter(pk, 'rock', [[-1.9, -1.75, .8], [-1.4, -2.0, .5], [2.6, -1.85, .7], [3.1, -2.1, .9], [-3.6, -2.05, .7]].map(([x, z, s]) => [x, H(x, z), z, R() * 6, s, R()])));
  for (const [x, z, r, s] of [[-6.2, -12.3, .3, 1.0], [-1.0, -12.6, -.1, 1.05], [5.0, -12.4, -.3, 1.0]]) g.add(prop(pk, 'house', { p: [x, H(x, z), z], r, s, cast: false }));
  const T = [], F = [], W = []; for (let i = 0; i < (lite ? 340 : 760); i++) { const x = (R() - .5) * 13, z = 3.1 - R() * 4.7; if (Math.abs(z - path(x)) < .42) continue; (i % 6 ? T : F).push([x, H(x, z) - .01, z, R() * 6, (i % 6 ? .5 : .7) + R() * .55, R() * 2 - 1]); }
  for (let i = 0; i < (lite ? 26 : 60); i++) { const x = (R() - .5) * 14, z = shore(x) - 2.15 - R() * .35; if (Math.abs(x) < 1.2) continue; W.push([x, H(x, z) - .03, z, R() * 6, 1.1 + R() * .9, R() * 2 - 1]); }
  g.add(scatter(pk, 'grass', T, { cast: false, wob: 2.5 }), scatter(pk, 'flower', F.filter((_, i) => i % 2), { cast: false }), scatter(pk, 'flower', F.filter((_, i) => i % 2 === 0), { cast: false, colors: { a: '#ffd24a' } }), scatter(pk, 'riceplant', W, { cast: false, wob: 2, colors: { a: '#5cab4a' } }));
  g.add(prop(pk, 'lotus', { p: [-2.5, -.69, -3.2], s: 1.2 }), prop(pk, 'lotus', { p: [-3.3, -.69, -3.7], s: 1.0, r: 2 }), prop(pk, 'lotus', { p: [3.9, -.69, -3.6], s: 1.1, r: 1 }));
  g.add(hills([[-10, -18, 5, 5.6, '#7cc3a2', '#a9dcc0'], [-2.8, -20, 5.6, 7.4, '#86c9b8', '#b9e4d4'], [5.4, -18.5, 4.8, 6, '#74bd9b', '#a7dabe'], [12, -19, 5.6, 6.8, '#8accbd', '#bfe6da']]));
  const cl = clouds(pk, [[0, -6, 6.0, -17, 2.5, .06], [1, 2.5, 7.4, -19, 2.4, .05], [0, 9, 6.4, -18, 2.1, .06], [1, 6.2, 4.9, -15, 1.3, .08]]); g.add(cl);
  const L = new Life(st, g, H); L.cl = cl; L.add(ridges([[-36, 5.0, 1.7, 1, '#d6eaf0', '#fdf0dc'], [-30, 3.6, 1.4, 4, '#b8dfd8', '#f0f0dc']]), 3); L.set(GEO.copse(), [[-11.5, -12.6, 1.2], [-9.6, -13, 1.0], [-4.6, -13.2, 1.1], [.8, -13, 1.0], [3.4, -13.4, 1.2], [8.8, -13, 1.1], [11.4, -12.6, 1.2]].map(([x, z, s], i) => [x, H(x, z) - .1, z, i, s]), { tint: ['#c4ecc8', '#dcf5d2'], bac: 3 });
  // thuyền nan ngoài sông, vịt bơi gần bến
  const nan = mold([[ball(22, 12), (x, y) => y > -.01 ? '#7a4f2c' : '#c08a4e', [0, 0, 0], [.62, .15, .19]], [box(1.02, .10, .30), '#7a4f2c', [0, .075, 0]], [ring(1, .045, 40), '#e0b06a', [0, .055, 0], [.60, .19, 1], [PI / 2, 0, 0]], [new THREE.CylinderGeometry(.21, .21, .46, 14, 1, false, 0, PI), '#d9b25e', [-.04, .10, 0], [1, 1, .95], [0, 0, PI / 2]]]);
  if (!CALM) L.herd(nan, 2, { bac: 3, cast: 1 }, (i, t, q) => { q.position.set(i ? 4.6 - (t * .05) % 9 : -4.4 + (t * .07) % 9, -.62 + S(t * 1.1 + i) * .015, i ? -9.4 : -8.0); q.rotation.set(S(t * 1.2 + i) * .03, i ? PI : 0, S(t * .9 + i) * .02); q.scale.setScalar(i ? 1.0 : 1.25); }); else L.set(nan, [[-3, -.62, -8, 0, 1.25]]);
  const swim = (t, r) => { r[0] = 2.9 + C(t * .17) * 1.1; r[1] = -4.3 + S(t * .17) * .55; }; L.herd(GEO.duck(), lite ? 2 : 4, { mat: { nod: [.9, .5, 5, .3] }, tint: ['#ffffff', '#ffe27a', '#ffe27a', '#ffe27a'], bac: 3 }, (i, t, q) => { along(q, swim, t - i * 1.7 - (i ? .6 : 0)); q.position.y = -.725 + S(t * 2.2 + i) * .006; q.scale.setScalar(i ? .75 : 1.3); rip[i]?.set(q.position.x, q.position.z, i ? .16 : .30); });
  const A = [[-1.9, .42, .3], [2.3, .55, .2], [2.0, .3, 1.8], [-2.1, .24, 1.9]]; if (!CALM) L.herd(GEO.butterfly(), L.n(A.length), { mat: { wing: [14, .72, .38, 0], rim: .2, lit: ['#ffffff', .10] }, tint: ['#ffd23f', '#ff9dbb', '#ff9a62', '#fff0a8'], fair: 1 }, (i, t, q) => { const a = A[i]; q.position.set(a[0] + S(t * .8 + i * 2) * .30, H(a[0], a[2]) + a[1] + S(t * 1.7 + i * 1.3) * .10, a[2] + S(t * 1.1 + i * 3) * .20); q.rotation.set(-.80, PI + S(t * .9 + i * 2) * .8, 0); });
  flock(L, [{ n: 5, x: 12, y: 4.0, z: -11, v: .7, at: 9 }, { n: 2, x: 14, y: 6.6, z: -15, v: .5, at: 18, dir: -1 }]); L.shade([[-4.9, -.6, 1.6, 1.0], [5.1, -.6, 1.5, 1.0], [-3.7, -.75, .9, .6], [4.0, -.55, .8, .6]], '#173a1e', .36); L.leaves(16, [0, 3.2, -1.2, 4.6, 3.2, 1.6], ['#a9cf4a', '#d8cf55', '#7fbf4a'], R);
  L.veil([['mist', [0, .55, -11.4], [32, 1.8], null, '#fff6e4', .55], ['mist', [0, 1.6, -15], [42, 3.0], null, '#fff2dc', .6]], { light: 1 }, 2);
  let n = 0; return { g, H, life: L, sky: { a: '#4fb0ea', b: '#c4ebf4', c: '#fff0d6', sun: [-.75, 1.0, .85], sunCol: '#ffe6bc', int: 2.95, hemi: ['#d8edff', '#dcb282'], hi: .95, glow: .55, fog: [11, 38] }, update(dt, t) { cl.tick(dt); L.tick(t); if ((n += dt) > .35) { n = 0; FX.glitter(st.fx, [0, -.60, -5.4, 4.6, .02, 1.9], '#ffffff'); } } };
};
