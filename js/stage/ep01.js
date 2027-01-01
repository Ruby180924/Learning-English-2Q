// Tập 1, Thánh Gióng, bản kể theo trình độ: chữ nổi trong phim, chiếc lá tre vàng, khóm tre, nong cơm, bộ giáp để lại trên núi. Mọi hình dựng bằng công thức
import * as THREE from '../vendor/three.module.min.js';
import { props, prop, clay, loadPack, withAO } from './pack.js';
import { FX } from './fx.js';
import { mold, ball, tube, box } from './life.js';
import { VAT, CAM, NAN, Vat } from './them.js';
import { giuaTay } from './cam.js';
const S = Math.sin, C = Math.cos, PI = Math.PI, ez = k => { k = Math.min(1, Math.max(0, k)); return k * k * (3 - 2 * k); };
const la1 = (l, w, dx = 0) => { const g = new THREE.PlaneGeometry(1, 1, 4, 12), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const v = p.getY(i) + .5, q = p.getX(i) * 2, W = w * Math.sin(Math.min(1, v * 1.25 + .06) * PI * .78) ** .8 * (1 - v ** 3); p.setXYZ(i, q * W + dx * v * v, v * l, -Math.abs(q) * W * .35 + S(v * 2.4) * l * .10); } g.computeVertexNormals(); return g; };

/* ---------- Nặn thêm vào gói đồ vật ---------- */
const DO = {
  thia: { a: ['#c98f4a', 'clay', [[tube(.012, .016, .26, 8), [0, .10, 0]], [ball(14, 10), [0, -.05, .004], [.050, .062, .022]]]] },
  bong: { a: ['#8cc63f', 'gloss', [[ball(28, 20), [0, .13, 0], .13]]], v: ['#5f9e2f', 'clay', [[tube(.010, .014, .05, 6), [0, .27, 0]], [ball(8, 6), [.035, .275, 0], [.045, .008, .022]]]] },                      // quả bưởi trẻ con lăn chơi
  gaynua: { a: ['#9aa7bb', 'iron', [[tube(.034, .036, .44, 14), [0, -.09, 0]], [new THREE.ConeGeometry(.034, .09, 5), [.008, .16, 0], null, [0, 0, .25]]]], grip: ['#e5383b', 'cloth', [[tube(.040, .040, .16, 12), [0, 0, 0]]]] },     // nửa cây gậy còn trong tay
  ngongay: { a: ['#9aa7bb', 'iron', [[tube(.036, .034, .40, 14), [0, 0, 0]], [new THREE.ConeGeometry(.034, .09, 5), [.006, -.23, 0], null, [PI, 0, .2]], [ball(12, 8), [0, .20, 0], .042]]] },                                        // nửa văng ra
  batdat: { a: ['#2f7fc1', 'gloss', [[tube(.10, .055, .085, 28), [0, .045, 0]], [tube(.05, .058, .02, 24), [0, .008, 0]]]], v: ['#fff6e0', 'gloss', [[tube(.088, .05, .012, 28), [0, .083, 0]]]] },
  baudat: { a: ['#7a4d30', 'clay', [[ball(22, 14), [0, .095, 0], [.145, .10, .145]], [ball(10, 8), [.08, .05, .07], [.07, .05, .07]], [ball(10, 8), [-.08, .05, .05], [.07, .05, .07]]]], day: ['#e8cf94', 'cloth', [[new THREE.TorusGeometry(.143, .011, 6, 30), [0, .10, 0], null, [PI / 2, 0, 0]], [new THREE.TorusGeometry(.120, .010, 6, 30), [0, .055, 0], null, [PI / 2, 0, 0]]]] },
};
const than = (n, h, r, R) => Array.from({ length: n }, (_, i) => { const a = i * 2.4 + 1, q = R * Math.sqrt((i + .4) / n), H = h * (.74 + .26 * S(i * 3.1 + 1) ** 2); return { x: C(a) * q, z: S(a) * q, h: H, r, a, n: C(a) * .10, m: S(a) * .10 }; });
const cum = (n, h, r, R, o) => { const T = than(n, h, r, R), a = [], b = [], c = []; for (const t of T) { a.push([tube(t.r * .72, t.r, t.h, 10), [t.x + t.n * t.h * .5, t.h / 2 + o, t.z + t.m * t.h * .5], null, [t.m, 0, -t.n]]); for (let k = 1; k < 5; k++) { const y = t.h * k / 5; c.push([new THREE.TorusGeometry(t.r * 1.0, t.r * .20, 5, 12), [t.x + t.n * y, y + o, t.z + t.m * y], null, [PI / 2, 0, 0]]); } for (let k = 0; k < 7; k++) { const y = t.h * (.48 + k * .085), w = t.a + k * 2.2; b.push([la1(h * .23, h * .032), [t.x + t.n * y, y + o, t.z + t.m * y], null, [-.55 - k * .05, w, 0]]); } } return { a, b, c }; };
const tre = (ten, n, h, r, R, o, K) => { const { a, b, c } = cum(n, h, r, R, o); DO[ten] = { than: [K[0], 'gloss', a], dot: [K[1], 'gloss', c], la: [K[2], 'cloth', b] }; };
tre('khomvang', 5, .62, .020, .055, .15, ['#f2c230', '#c98d12', '#9ccb4a']);                    // khóm tre vàng mẹ tặng
tre('buitre', 9, 1.15, .030, .13, 0, ['#74b43e', '#4c8a2b', '#4f9e3a']);                          // bụi tre bên đường
tre('chumtre', 6, 1.05, .030, .055, -.18, ['#74b43e', '#4c8a2b', '#4f9e3a']);                    // chùm tre nhổ bật cả rễ, cầm tay
DO.chumtre.re = ['#7a4d30', 'clay', [[ball(16, 10), [0, -.20, 0], [.10, .085, .10]], ...[0, 1, 2, 3, 4, 5].map(i => [tube(.004, .012, .17, 5), [C(i) * .06, -.30, S(i) * .06], null, [S(i) * .5, 0, -C(i) * .5]])]];
DO.khomvang.dat = ['#7a4d30', 'clay', [[ball(18, 12), [0, .115, 0], [.10, .075, .10]], [ball(8, 6), [.06, .08, .04], [.045, .04, .045]], [ball(8, 6), [-.06, .085, .03], [.045, .04, .045]]]];
NAN.push(pk => { for (const n in DO) for (const k in DO[n]) { const [c, m, L] = DO[n][k]; pk.parts[n + '.' + k] = { c, m }; pk.geo[n + '.' + k] = mold(L.map(([g, p, s, r]) => [g, '#fff', p, s, r])); } for (const k of ['a', 'rice']) { pk.parts['nong.' + k] = pk.parts['tray.' + k]; pk.geo['nong.' + k] = pk.geo['tray.' + k]; }
  for (const k in pk.parts) { const [n, q] = k.split('.'); if (n === 'pot') { pk.parts['noicom.' + q] = pk.parts[k]; pk.geo['noicom.' + q] = pk.geo[k]; } if (n === 'bowl') for (const i of [0, 1]) { const g = pk.geo[k].clone(); g.translate(i ? .30 : -.02, 0, 0); pk.parts[`haibat.${q}${i}`] = pk.parts[k]; pk.geo[`haibat.${q}${i}`] = g; } } });

/* ---------- Đồ cầm tay ---------- */
CAM.thia = ['R', [-PI * .45, 0, 0], [0, -.030, .175], 1.15]; // nắm cuối cán, lòng thìa chìa ra ngoài
CAM.gaynua = ['R', [PI / 2, 0, 0], [0, 0, .02], 1];
CAM.chumtre = ['R', [PI / 2, 0, 0], [0, 0, .12], 1.25];
CAM.nong = ['R', [PI / 2, 0, 0], [-.13, -.06, .06], 1.25];
CAM.khomvang = ['R', [.35, 0, 0], [-.13, -.10, .06], .92];
CAM.batdat = ['R', [PI / 2, 0, 0], [-.10, -.04, .05], 1.35];
CAM.bong = ['R', [PI / 2, 0, 0], [-.13, -.02, -.10], 1];
CAM.noicom = ['R', [PI * .82, 0, 0], [-.10, .02, .10], .55];
CAM.haibat = ['R', [PI / 2, 0, 0], [-.02, -.02, .05], 1.2];

/* ---------- Vật đứng trong cảnh ---------- */
const vat = (f, tick, thang) => async st => { const pk = await props(), g = new THREE.Group(), P = (k, p = [0, 0, 0], s = 1, r = 0, o = {}) => { const q = prop(pk, k, { s, p, r, ...o }); g.add(q); return q; }; const u = f(P, g, st, pk) || {}; return new Vat(g, tick && ((t, dt, v) => tick(t, dt, v, u, st)), thang); };
// lăn theo quãng đường đã đi
VAT.bong = vat((P, g) => { const q = P('bong', [0, -.13, 0]), i = new THREE.Group(); i.position.y = .13; g.add(i); i.add(q); return { i }; }, (t, dt, v, u) => { const x = v.position.x, z = v.position.z; u.i.rotation.set(z / .13, 0, -x / .13); });
VAT.bat = vat(P => { P('batdat', [0, 0, 0], 1.25); });
VAT.nong = vat(P => { P('nong', [0, 0, 0], 1.7); });
VAT.gaysat = vat((P, g) => { const q = P('rod', [0, .34, 0], 1.05); q.rotation.z = -.35; });
VAT.ngongay = vat(P => { P('ngongay', [0, 0, 0], 1.15); }, (t, dt, v, u) => { const y = v.position.y; v.body.rotation.set(0, 0, 1.45 + Math.max(0, y - .05) * 5); });
VAT.buitre = vat(P => { P('buitre', [0, 0, 0], 1, 0, { side: THREE.DoubleSide }); }, (t, dt, v) => { v.body.rotation.z = S(t * 1.6) * .025 + (v.act === 'rung' ? S(t * 38) * .05 : 0); });
VAT.khomvang = vat(P => { const q = P('khomvang', [0, -.06, 0], 1.5, 0, { side: THREE.DoubleSide }); q.children.forEach(m => { if (m.name.endsWith('.dat')) m.visible = false; }); }, (t, dt, v, u, st) => { v.body.rotation.z = S(t * 1.5) * .03; if (dt > .005 && Math.random() < dt * 3) FX.glitter(st.fx, [v.position.x, v.position.y + .5, v.position.z, .28, .35, .2]); });
// hàng tre ngả vàng dần khi lửa ngựa lướt qua
VAT.hangtre = vat((P, g) => { const G = [[-1.9, 0, 1.35, 0], [-.95, -.22, 1.55, 1.3], [0, .05, 1.42, 2.7], [.95, -.18, 1.6, 4.1], [1.9, .02, 1.38, 5.2]].map(([x, z, s, r], i) => { const q = P('buitre', [x, 0, z], s, r, { side: THREE.DoubleSide }); q.i = i; return q; }); return { G, k: 0, c: { than: ['#74b43e', '#f2c230'], dot: ['#4c8a2b', '#c98d12'], la: ['#4f9e3a', '#b9cf4e'] }, A: new THREE.Color(), B: new THREE.Color() }; }, (t, dt, v, u) => {
  u.k = v.act === 'vang' ? Math.min(1, u.k + dt * .42) : v.act === 'xanh' || v.act === 'idle' ? 0 : u.k; if (u.k === u.o) return; u.o = u.k; for (const q of u.G) { const k = ez(u.k * 2.2 - q.i * .26); q.children.forEach(m => { const c = u.c[m.name.split('.')[1]]; m.material.color.copy(u.A.set(c[0])).lerp(u.B.set(c[1]), k); m.material.emissive.set('#ff9a1e'); m.material.emissiveIntensity = S(k * PI) * .55; }); } });
// chiếc lá tre vàng: bay lượn khi 'bay', nằm yên khi 'yen'
const laVang = () => { const g = new THREE.Group(), m = new THREE.Mesh(withAO(la1(.36, .050)), clay('#ffcf33', 'gloss', { side: THREE.DoubleSide, rim: .9 })); m.material.emissive.set('#ffae00'); m.material.emissiveIntensity = .28; m.castShadow = true; const s = new THREE.Mesh(withAO(tube(.004, .007, .37, 5)), clay('#d99a12')); s.position.set(0, .16, .020); s.rotation.x = .10; g.add(m, s); m.position.y = s.position.y - .16; return g; };
VAT.la = vat((P, g) => { const q = laVang(); g.add(q); return { q }; }, (t, dt, v, u, st) => { const b = v.act === 'bay'; u.q.rotation.set(b ? S(t * 2.1) * .8 : -1.15, b ? t * 1.7 : 0, b ? .9 + S(t * 1.5) * .7 : .25); if (dt > .005 && Math.random() < dt * 9) FX.glitter(st.fx, [v.position.x, v.position.y + .08, v.position.z, .10, .10, .10], '#ffe27a'); });
const cu = {}; // đồ cầm tay dựng riêng, không nằm trong gói đồ vật
cu.la = laVang; CAM.la = ['R', [-.35, 0, .25], [-.09, -.02, .05], 1]; export const doTay = n => cu[n]?.();
// bộ giáp Gióng để lại trên phiến đá
VAT.giap = async st => {
  const pk = await props(), p = await loadPack('giong'), g = new THREE.Group(), r = prop(pk, 'rock', { p: [0, 0, 0], s: 1.9 }); r.scale.set(2.5, 2.1, 2.1); g.add(r); const dinh = new THREE.Box3().setFromObject(r).max.y - .03, B = new THREE.Box3();
  const a = new THREE.Group(); for (const k of ['armor', 'pads', 'skirt', 'belt']) { const m = new THREE.Mesh(p.geo[k], clay(p.parts[k].c, p.parts[k].m, { side: THREE.DoubleSide })); m.castShadow = m.receiveShadow = true; a.add(m); } B.setFromObject(a); a.position.set(0, dinh - B.min.y * .98, -.02); a.rotation.set(-.07, .15, 0); g.add(a); // giáp ngồi hẳn lên mặt đá
  const b = new THREE.Mesh(p.geo.bracers, clay(p.parts.bracers.c, p.parts.bracers.m, { side: THREE.DoubleSide })); b.castShadow = b.receiveShadow = true; B.setFromObject(b); b.position.set(0, dinh - .05 - B.min.y, .07); g.add(b); return new Vat(g); // hai bao tay đặt xuống hai bên
};
// giá treo bộ giáp trong lò rèn
VAT.giapmoi = async st => { const p = await loadPack('giong'), g = new THREE.Group(), w = '#85523a'; g.add(new THREE.Mesh(mold([[tube(.03, .035, .80, 10), w, [0, .40, 0]], [tube(.025, .025, .46, 8), w, [0, .80, 0], null, [0, 0, PI / 2]], [tube(.20, .22, .05, 20), w, [0, .025, 0]]]), clay('#ffffff', 'clay', { vc: 1 }))); const a = new THREE.Group(); for (const k of ['armor', 'pads', 'skirt', 'belt']) { const m = new THREE.Mesh(p.geo[k], clay(p.parts[k].c, p.parts[k].m, { side: THREE.DoubleSide })); m.castShadow = m.receiveShadow = true; a.add(m); } a.position.y = .13; a.scale.setScalar(1.15); g.add(a); return new Vat(g); };

/* ---------- Tiếng trống nhìn thấy được: ba vòng sóng lan ra ---------- */
VAT.vongam = vat((P, g) => { const L = [0, 1, 2].map(i => { const m = new THREE.Mesh(new THREE.TorusGeometry(1, .035, 8, 64), new THREE.MeshBasicMaterial({ color: ['#ffd23f', '#ffb21e', '#ff8a3a'][i], transparent: true, toneMapped: false, depthWrite: false })); g.add(m); return m; }); return { L }; }, (t, dt, v, u) => { u.L.forEach((m, i) => { const k = ((t * .9 + i / 3) % 1); m.scale.setScalar(.16 + k * .46); m.material.opacity = (1 - k) * Math.min(1, k * 6) * .95; }); }, 1);

/* ---------- Chữ nổi: nhiều lớp mỏng xếp chồng cho có bề dày, luôn quay về phía người xem ---------- */
const FONT = '"Baloo 2", "Nunito", system-ui, sans-serif';
async function chu(w, mat = '#ffffff', vien = '#c8321f', lung = '#8a1f12') {
  try { await document.fonts.load('800 200px "Baloo 2"', w); } catch { }
  const c = document.createElement('canvas'), x = c.getContext('2d'); x.font = `800 220px ${FONT}`; const W = Math.ceil(x.measureText(w).width) + 90, H = 330; c.width = W; c.height = H;
  const ve = (a, b) => { const k = document.createElement('canvas'); k.width = W; k.height = H; const g = k.getContext('2d'); g.font = `800 220px ${FONT}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.lineWidth = 46; g.strokeStyle = b; g.strokeText(w, W / 2, H / 2 + 14); g.fillStyle = a; g.fillText(w, W / 2, H / 2 + 14); const t = new THREE.CanvasTexture(k); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; };
  const g = new THREE.Group(), h = .40, geo = new THREE.PlaneGeometry(h * W / H, h), T = ve(mat, vien), D = ve(lung, lung); for (let i = 0; i < 9; i++) { const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: i === 8 ? T : D, transparent: true, alphaTest: .4, toneMapped: false, fog: false })); m.position.z = (i - 8) * .008; m.renderOrder = 6; g.add(m); } g.rong = h * W / H; return g;
}
const quay = (v, st) => { const c = st.cam.position; v.body.rotation.y = Math.atan2(c.x - v.position.x, c.z - v.position.z) + S(v.t * 1.4) * .10; };
const chuVat = (w, m, a, b) => async st => { const q = await chu(w, m, a, b), g = new THREE.Group(); g.add(q); return new Vat(g, (t, dt, v) => { quay(v, st); const l = v.act === 'nhay' ? 1 + Math.abs(S(t * 7)) * .12 : 1; q.scale.setScalar(l); q.position.y = v.act === 'yen' ? 0 : S(t * 2.2) * .02; q.rotation.z = v.act === 'yen' ? 0 : S(t * 1.7) * .03; if (dt > .005 && v.act === 'nhay' && Math.random() < dt * 14) FX.glitter(st.fx, [v.position.x, v.position.y, v.position.z, .3, .2, .1], '#ffe27a'); }, 1); };
// dùng cho mọi tập: import { chuNoi } from './ep01.js'; VAT.chuAre = chuNoi('are', 1). dinh = 1: chữ bị Hush nuốt, màu vàng viền xanh; không ghi: các chữ còn lại, màu trắng viền đỏ
export const chuNoi = (w, dinh) => dinh ? chuVat(w, '#ffd23f', '#0f7a5f', '#0a5442') : chuVat(w, '#fffaf0', '#c8321f', '#8a1f12');
VAT.chuI = chuNoi('I'); VAT.chuUse = chuNoi('use'); VAT.chuCan = chuNoi('can', 1);
// chỗ trống của chữ bị nuốt: khung nét đứt nhấp nháy
VAT.lo = async st => { const k = document.createElement('canvas'); k.width = 380; k.height = 260; const g = k.getContext('2d'); g.lineWidth = 20; g.setLineDash([42, 28]); g.lineCap = 'round'; g.strokeStyle = '#ffffff'; g.beginPath(); g.roundRect(22, 22, 336, 216, 60); g.stroke(); const t = new THREE.CanvasTexture(k); t.colorSpace = THREE.SRGBColorSpace; const m = new THREE.Mesh(new THREE.PlaneGeometry(.46, .315), new THREE.MeshBasicMaterial({ map: t, transparent: true, toneMapped: false, fog: false, depthWrite: false })); m.renderOrder = 6; const G = new THREE.Group(); G.add(m); return new Vat(G, (t, dt, v) => { quay(v, st); m.material.opacity = .55 + .45 * S(t * 5); m.scale.setScalar(1 + S(t * 5) * .03); }, 1); };

/* ---------- Ngựa hắt hơi: tóc Quân dựng ngược thành chùm nhọn, da mặt giữ nguyên ---------- */
export function toc(a, k, u) {
  if (!a?.mats?.hair) return; if (k && !a._toc) {
    const h = a.partMesh.hair; h.geometry.computeBoundingBox(); const b = h.geometry.boundingBox, w = (b.max.x - b.min.x) / 2, g = a._toc = new THREE.Group(), L = [];
    for (let i = 0; i < 13; i++) { const r = i ? .28 + .60 * Math.sqrt(i / 13) : 0, q = i * 2.4, x = C(q) * r, z = S(q) * r * .8 - .10, l = w * (.86 - r * .26) * (.88 + .12 * S(i * 5.1)), R = w * .27, bup = new THREE.LatheGeometry(Array.from({ length: 11 }, (_, k) => { const v = k / 10; return new THREE.Vector2(Math.max(1e-4, R * (1 - v) ** .62 * (1 - .18 * v)), v * l); }), 14), p = bup.attributes.position; for (let k = 0; k < p.count; k++) { const v = p.getY(k) / l; p.setZ(k, p.getZ(k) - v * v * l * .22); } bup.computeVertexNormals(); L.push([bup, '#fff', [x * w * .78, -r * r * w * .36 - w * .06, z * w * .78], null, [z * .80 - .06, 0, -x * .80]]); }
    const m = new THREE.Mesh(mold(L), a.mats.hair); m.castShadow = true; g.add(m); g.position.set(h.position.x + (b.max.x + b.min.x) / 2, h.position.y + b.max.y - w * .34, h.position.z + (b.max.z + b.min.z) / 2); h.parent.add(g);
  }
  if (a._toc) { a._toc.visible = !!k; const e = Math.min(1, u / .5); a._toc.scale.setScalar(Math.max(.05, 1 - Math.exp(-6 * e) * C(e * 13))); }
}

// khóm tre vàng đã đào lên, còn nguyên bầu đất; cả ba bạn cùng nâng
VAT.khomnang = vat(P => { P('khomvang', [0, -.04, 0], .95, 0, { side: THREE.DoubleSide }); }, (t, dt, v, u, st) => { const ai = v.act === 'om_mother' ? st.actors.mother : v.act === 'om_quy' ? st.actors.quy : null; if (ai) { u.cu ||= v.position.clone(); if (u.ai !== ai) { u.k = u.ai && dt < .05 ? 0 : 1; u.ai = ai; u.tu = u.cu.clone(); } giuaTay(ai, v, .105, -.085, .095, .050); const y = ai.rotation.y, lx = -Math.cos(y) * .085, lz = Math.sin(y) * .085; v.position.x += lx; v.position.z += lz; ai.ngoai.p.x += lx; ai.ngoai.p.z += lz; // cầm chếch một bên cho thân tre không che mặt
   if (u.k < 1) { u.k = Math.min(1, u.k + dt / .55); const e = u.k * u.k * (3 - 2 * u.k); v.position.lerpVectors(u.tu, v.position, e); } u.cu.copy(v.position); } else u.ai = null; v.body.rotation.z = S(t * 1.7) * .03 + (ai ? .30 : 0); if (dt > .005 && Math.random() < dt * 5) FX.glitter(st.fx, [v.position.x, v.position.y + .4, v.position.z, .22, .30, .15]); });
// nong cơm đưa ngang trước ống kính, nghiêng mặt cơm về phía người xem
VAT.nongche = vat((P, g) => { const q = P('nong', [0, 0, 0], 2.6); q.rotation.x = 1.15; });
// ụ đất ven đường cho ba bạn nấp
VAT.udat = vat((P, g) => { const m = new THREE.Mesh(withAO(mold([[ball(26, 16), '#9a6a3c', [0, -.05, 0], [.95, .34, .34]], [ball(18, 12), '#8a5c33', [-.62, -.04, .08], [.42, .24, .28]], [ball(18, 12), '#a57444', [.60, -.05, .05], [.46, .27, .28]], [ball(8, 6), '#7f8a3c', [-.30, .26, .05], [.16, .05, .10]], [ball(8, 6), '#8f9a45', [.34, .24, .08], [.18, .05, .10]]])), clay('#ffffff', 'clay', { vc: 1 })); m.castShadow = m.receiveShadow = true; g.add(m); });
