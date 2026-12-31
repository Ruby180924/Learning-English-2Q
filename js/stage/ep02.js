// Tập 2, Sơn Tinh, Thủy Tinh, bản kể theo trình độ: sân cung có bậc đá nhìn xuống làng, gà vàng ngủ và nằm trong tay, thúng bánh, con đê có khoảng trống, chữ nổi. Mọi hình dựng bằng công thức
import * as THREE from '../vendor/three.module.min.js';
import { props, prop, scatter, clay, loadPack, withAO } from './pack.js';
import { FX } from './fx.js';
import { Chibi } from './chibi.js';
import { Beast } from './beast.js';
import { ACTIONS } from './actions.js';
import { setEyes } from './face.js';
import { ground, water, hills, clouds } from './sets.js';
import { mold, ball, tube, box } from './life.js';
import { VAT, CAM, CANH, NAN, Vat } from './them.js';
import { chuNoi } from './ep01.js';
const S = Math.sin, C = Math.cos, PI = Math.PI, cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), ez = k => { k = cl(k); return k * k * (3 - 2 * k); }, sst = (a, b, x) => ez((x - a) / (b - a)), lp = (a, b, k) => a + (b - a) * k;
const noise = (x, z) => S(x * 1.3 + z * .7) * .5 + S(x * .6 - z * 1.7 + 2) * .3 + S(x * 2.9 + z * 2.3 + 1) * .2;
const rnd = s => () => (s = (s * 16807) % 2147483647) / 2147483647, V0 = new THREE.Vector3(), V1 = new THREE.Vector3();
const da = (L, o = {}) => { const m = new THREE.Mesh(withAO(mold(L)), clay('#ffffff', 'clay', { vc: 1, rough: .9, ...o })); m.castShadow = m.receiveShadow = true; return m; };
const pack2 = async () => { const [a, b] = await Promise.all([props(), loadPack('props2')]); return { parts: { ...a.parts, ...b.parts }, geo: { ...a.geo, ...b.geo } }; };

/* ---------- Cử động riêng ---------- */
const hip = o => o?.pack?.bones?.hips?.[0][1] || .26, tay = (l1, l2, r1, r2) => ({ arm1L: l1, arm2L: l2, arm1R: [r1[0], -r1[1], -r1[2]], arm2R: [r2[0], -r2[1], -r2[2]] });
const tho = t => ({ spine: [S(t * 2) * .02, 0, S(t * .9) * .02], head: [S(t * 2 + .6) * .025, S(t * .7) * .06, S(t * .9 + 1) * .03], sq: S(t * 2) * .012 });
// gõ hai cái lên bậc đá bên tay trái (chạm lúc .45 và .90 giây): ba lần trong phim dùng chung động tác này
ACTIONS.goda = (a, t) => { const k = ez(a * 4), h = Math.max(0, S(cl((a - .20) / .25) * PI)) + Math.max(0, S(cl((a - .65) / .25) * PI)); return { ...tho(t), spine: [.10 * k, .12 * k, -.16 * k], head: [.04, .10 * k, .10 * k], ...tay([-.62 * k - h * .55, 0, .62 * k + h * .22], [-.22 * k, 0, 0], [0, 0, .04], [-.2, 0, .06]) }; };
// ngồi trên bậc đá, chân buông xuống
ACTIONS.ngoibac = (a, t, o) => { const L = hip(o); return { ...tho(t), y: .07 - L, leg1L: [-1.42, .16, .04], leg1R: [-1.42, -.16, -.04], leg2L: [1.30 + S(t * 1.6) * .06, 0, 0], leg2R: [1.30 + S(t * 1.6 + 2) * .06, 0, 0], ...tay([-.50, -.05, .06], [-.55, 0, 0], [-.50, -.05, .06], [-.55, 0, 0]) }; };
// ngồi trên bậc đá, hai tay nâng đất lên
ACTIONS.ngoinang = (a, t, o) => { const L = hip(o), k = ez(a * 1.1); return { ...tho(t), y: .07 - L, leg1L: [-1.42, .16, .04], leg1R: [-1.42, -.16, -.04], leg2L: [1.30, 0, 0], leg2R: [1.30, 0, 0], ...tay([-.95 - .35 * k, -.1, .18], [-.30, 0, 0], [-.95 - .35 * k, -.1, .18], [-.30, 0, 0]), head: [.06, 0, 0] }; };
// rùa bị ngồi lên: nằm sấp, mai ngửa lên trời, bốn chân chạy tại chỗ
ACTIONS.bingoi = (a, t) => { const p = t * 17; return { rx: 1.40, y: .165 + Math.abs(S(p)) * .008, z: -.18, sq: -.05, head: [-1.02, S(t * 5) * .16, 0], ...tay([-1.15 + S(p) * .55, 0, .85], [-.35, 0, 0], [-1.15 - S(p) * .55, 0, .85], [-.35, 0, 0]), leg1L: [-1.0 - S(p) * .75, 0, .42], leg1R: [-1.0 + S(p) * .75, 0, -.42], leg2L: [.3, 0, 0], leg2R: [.3, 0, 0], eyes: 'angry', mouth: 'a' }; };
// nằm bẹp dí
ACTIONS.namdep = (a, t) => ({ rx: 1.45, y: .085 + S(t * 3) * .004, z: -.18, sq: -.16 * Math.max(.6, 1 - a * .15), head: [-.95, S(t * 1.1) * .08, 0], ...tay([-1.5, 0, 1.45], [0, 0, .1], [-1.5, 0, 1.45], [0, 0, .1]), leg1L: [0, 0, .75], leg1R: [0, 0, -.75], eyes: 'half', mouth: 'wavy' });
// chìa hai tay nâng lễ vật, người chùng xuống
ACTIONS.nangle = (a, t) => ({ ...tho(t), spine: [.10, 0, 0], head: [.08, 0, 0], ...tay([-.72, -.22, .02], [-.62, 0, -.10], [-.72, -.22, .02], [-.62, 0, -.10]) });
// ngồi tựa, ôm vật vào lòng
ACTIONS.omlong = (a, t) => ({ ...tho(t), spine: [.05, 0, S(t * 1.3) * .02], head: [.12, S(t * .8) * .05, .05], ...tay([-.92, -.42, -.10], [-.95, 0, -.35], [-.92, -.42, -.10], [-.95, 0, -.35]) });
// hạ hai tay xuống thật chậm sau khi nghe gọi
ACTIONS.hahai = (a, t) => { const k = 1 - ez(a * .42); return { ...tho(t), head: [.16 * (1 - k), 0, 0], spine: [.05 * (1 - k), 0, 0], ...tay([-.70 * k, 0, 1.30 * k + .02], [-.25 * k, 0, .3 * k], [-.70 * k, 0, 1.30 * k + .02], [-.25 * k, 0, .3 * k]) }; };
// đặt tay lên tay người ngồi bên trái / đưa tay ra cho người bên phải đặt vào
ACTIONS.dattay = (a, t) => { const k = ez(a * 1.4); return { ...tho(t), spine: [.05 * k, .16 * k, 0], head: [.03, .14 * k, .06 * k], ...tay([-.95 * k, .25 * k, .28 * k], [-.35 * k, 0, 0], [0, 0, .04], [-.2, 0, .06]) }; };
ACTIONS.ngoichia = (a, t, o) => { const L = hip(o), k = ez(a * 1.4); return { ...tho(t), y: .07 - L, leg1L: [-1.42, .16, .04], leg1R: [-1.42, -.16, -.04], leg2L: [1.30, 0, 0], leg2R: [1.30, 0, 0], ...tay([-.50, -.05, .06], [-.55, 0, 0], [-.55 - .45 * k, .1, .30 * k + .06], [-.40, 0, 0]) }; };
// hét to qua mặt nước: hai tay giơ trước, ngả người
ACTIONS.goito = (a, t) => { const k = ez(a * 3); return { ...tho(t), spine: [-.10 * k, 0, 0], head: [-.14 * k, 0, 0], ...tay([-1.25 * k, -.05, .62 * k], [-.35, 0, 0], [-1.25 * k, -.05, .62 * k], [-.35, 0, 0]), leg1L: [-.1, 0, .10], leg1R: [.1, 0, -.10] }; };
// một tay giơ cao, bàn tay xòe về phía trước
ACTIONS.giotay = (a, t) => { const k = ez(a * 2.4); return { ...tho(t), spine: [-.04 * k, 0, 0], head: [-.08 * k, 0, 0], ...tay([-1.75 * k, 0, .75 * k], [-.10, 0, .10], [0, 0, .06], [-.3, 0, .1]) }; };

/* ---------- Chữ nổi ---------- */
VAT.chuWe = chuNoi('We'); VAT.chuBuild = chuNoi('build'); VAT.chuWall = chuNoi('a wall!'); VAT.chuAre = chuNoi('are', 1); VAT.chuIng = chuNoi('ing', 1); VAT.chuStop = chuNoi('STOP', 1);

/* ---------- Đồ nặn thêm vào gói đồ vật ---------- */
const DO = {
  tangda: { a: ['#a8b0b2', 'clay', [[ball(12, 8), [0, 0, 0], [.17, .125, .145]], [ball(9, 6), [.07, -.02, .03], [.115, .09, .10]]]] },
};
NAN.push(pk => {
  for (const n in DO) for (const k in DO[n]) { const [c, m, L] = DO[n][k]; pk.parts[n + '.' + k] = { c, m }; pk.geo[n + '.' + k] = mold(L.map(([g, p, s, r]) => [g, '#fff', p, s, r])); }
  // thúng bánh: cái thúng có sẵn, thay cơm bằng mấy chiếc bánh chưng
  pk.parts['thung.a'] = pk.parts['basket.a']; pk.geo['thung.a'] = pk.geo['basket.a']; const lay = [[-.085, .11, .05, .3], [.095, .12, -.03, -.4], [.0, .20, .0, .9]]; for (const k in pk.parts) if (k.startsWith('cake.')) lay.forEach(([x, y, z, r], i) => { const g = pk.geo[k].clone(); g.scale(.78, .78, .78); g.rotateY(r); g.translate(x, y, z); pk.parts[`thung.${k.slice(5)}${i}`] = pk.parts[k]; pk.geo[`thung.${k.slice(5)}${i}`] = g; });
});
CAM.thung = ['R', [PI / 2, 0, 0], [-.10, -.02, -.04], .92];
CAM.tangda = ['R', [PI / 2, 0, 0], [-.12, .02, -.04], .95];
const vat = (f, tick, thang) => async st => { const pk = await pack2(), g = new THREE.Group(), P = (k, p = [0, 0, 0], s = 1, r = 0, o = {}) => { const q = prop(pk, k, { s, p, r, ...o }); g.add(q); return q; }; const u = await f(P, g, st, pk) || {}; return new Vat(g, tick && ((t, dt, v) => { v.at = (v.at || 0) + dt; tick(t, dt, v, u, st); }), thang); };
VAT.thung = vat(P => { P('thung'); });
VAT.da = vat(P => { P('tangda', [0, .11, 0], 1.15); });
// thúng bánh nổi trên mai Quy: act 'tren_<ai>' bám theo người đó
VAT.thungnoi = vat(P => { P('thung', [0, 0, 0], .92); }, (t, dt, v, u, st) => { const a = st.actors.quy; if (v.act === 'tren' && a) v.position.set(a.position.x - .30, a.position.y + .32 + S(t * 1.5) * .02, a.position.z + .10); });

/* ---------- Bậc đá hai tầng: nơi Mị Nương gõ hai tiếng. Mặt trên cao .42, tầng thấp phía trước cao .20 ---------- */
const mocda = (x, z) => ['#b3a88f', '#a39880', '#bdb29a'][Math.abs(Math.round(x * 3.1 + z * 5.3)) % 3];
const phien = (w, h, d) => { const g = new THREE.BoxGeometry(2, 2, 2, 12, 5, 8), p = g.attributes.position, N = g.attributes.normal, b = [w / 2, h / 2, d / 2], r = .035; for (let i = 0; i < p.count; i++) { const v = [p.getX(i) * b[0], p.getY(i) * b[1], p.getZ(i) * b[2]], c = v.map((u, k) => cl(u, r - b[k], b[k] - r)), e = v.map((u, k) => u - c[k]), l = Math.hypot(...e) || 1, w = noise(v[0] * 5, v[2] * 5 + v[1] * 3) * .008; p.setXYZ(i, ...c.map((u, k) => u + e[k] / l * (r + w))); N.setXYZ(i, ...e.map(u => u / l)); } return g; };
const bacda = () => [[phien(.74, .22, .46), mocda(0, 1), [-.375, .31, -.12]], [phien(.74, .22, .46), mocda(1, 1), [.375, .31, -.12]], [phien(.52, .20, .80), mocda(2, 1), [-.52, .10, .06]], [phien(.52, .20, .80), mocda(0, 2), [0, .10, .06]], [phien(.52, .20, .80), mocda(1, 3), [.52, .10, .06]], [ball(9, 6), '#7fae4e', [-.70, .02, .36], [.16, .05, .10]], [ball(9, 6), '#6fa045', [.66, .02, .40], [.13, .045, .08]]];
VAT.bacda = vat((P, g) => { g.add(da(bacda())); });

/* ---------- Sân cung có bậc đá nhìn xuống làng: lấy sân cung cũ, hạ đất phía trước thành thung lũng có sông ---------- */
// dang: 0 đến 1 nước sông lên tới gốc tre · dainho: 0 đến 1 dải đất nhỏ nhô lên dọc bờ
const BO = 3.55, DAY = -2.5, ha = (x, z) => { const e = z - BO - .10 * S(x * 1.7) - .05 * S(x * 4.1); return DAY * sst(0, .32, e); }, song = x => 8.3 + S(x * .32 + .5) * .7, doc = (x, z) => { const y = Math.abs(z - song(x)); return -.62 * sst(1.75, 1.0, y) + noise(x * .5, z * .5) * .10 * sst(1.6, 2.6, y); };
CANH.sancung = async st => {
  const { palace } = await import('./sets2.js'), p = await palace(st), pk = await pack2(), R = rnd(77), g = p.g, dat = g.children[0], q = dat.geometry.attributes.position, k = dat.geometry.attributes.color, c1 = new THREE.Color();
  for (let i = 0; i < q.count; i++) { const x = q.getX(i), z = q.getZ(i), h = ha(x, z); if (z < BO - .3) continue; const e = h / DAY; q.setY(i, q.getY(i) * (1 - e) + h - (e > .99 ? .6 : 0)); } dat.geometry.computeVertexNormals();
  const M = new THREE.Matrix4(), P0 = new THREE.Vector3(); g.traverse(m => { if (!m.isInstancedMesh || !m.count) return; let doi = 0; for (let i = 0; i < m.count; i++) { m.getMatrixAt(i, M); P0.setFromMatrixPosition(M); if (P0.z > BO - .15) { M.makeScale(0, 0, 0); m.setMatrixAt(i, M); doi = 1; } } if (doi) m.instanceMatrix.needsUpdate = true; });
  // vách đất dưới mép sân
  { const n = 90, P = [], K = [], I = [], L = [[-.10, .015, '#7cc052'], [.03, -.03, '#6fb04a'], [.06, -.16, '#5c9a3f'], [.02, -.18, '#a9683f'], [.07, -.70, '#a9683f'], [.03, -.72, '#dca25c'], [.09, -1.30, '#cf9450'], [.05, -1.32, '#bf5f3f'], [.16, -2.7, '#b0654a']]; L.forEach(([o, y, c], j) => { c1.set(c); for (let i = 0; i <= n; i++) { const x = -14 + 28 * i / n; P.push(x, y + (j > 3 ? S(x * 3 + j) * .02 : 0), BO + .10 * S(x * 1.7) + .05 * S(x * 4.1) + o); K.push(c1.r, c1.g, c1.b); if (j && i < n) { const a = (j - 1) * (n + 1) + i, b = a + n + 1; I.push(a, b, a + 1, a + 1, b, b + 1); } } }); const v = new THREE.BufferGeometry(); v.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); v.setAttribute('color', new THREE.Float32BufferAttribute(K, 3)); v.setIndex(I); withAO(v); v.computeVertexNormals(); const m = new THREE.Mesh(v, clay('#ffffff', 'cloth', { vc: 1, rough: .95, side: THREE.DoubleSide })); m.receiveShadow = true; g.add(m); }
  // thung lũng: đồng, làng, sông
  const G1 = new THREE.Color('#79bd50'), G2 = new THREE.Color('#5aa548'), G3 = new THREE.Color('#a9d65a'), E = new THREE.Color('#cfa670'), Hl = (x, z) => DAY + doc(x, z);
  const T = new THREE.Group(); g.add(T); T.add(ground(44, 26, Hl, (x, z, k) => { const n = noise(x * .8, z * .8); k.copy(G1).lerp(G2, sst(0, .9, n)).lerp(G3, sst(.1, .9, -n) * .7).lerp(E, sst(1.95, 1.5, Math.abs(z - song(x)) + noise(x * 3, z * 3) * .06)); return 1; }, { z: 16.6, nx: 150, nz: 100 }));
  const nuoc = water(44, 8, { a: '#1f9fb8', b: '#a8ebe2', k: .95 }); nuoc.position.set(0, DAY - .5, 8.4); T.add(nuoc);
  const nha = [[-4.6, 5.6, .5], [-2.4, 5.2, -.2], [.1, 5.35, .15], [2.7, 5.2, -.3], [5.1, 5.7, .4], [7.4, 5.4, 0], [-7.0, 5.4, .2], [-3.6, 12.6, .3], [1.6, 13.2, -.2], [5.4, 12.4, .4]]; for (const [x, z, r] of nha) T.add(prop(pk, 'nho', { p: [x, Hl(x, z), z], s: .62, r: r + PI }));
  const cay = [], bui = [], tre0 = [], tre1 = []; for (let i = 0; i < 26; i++) { const x = -13 + R() * 26, z = i % 3 ? 11.4 + R() * 9 : 4.5 + R() * .8; if (nha.some(h => Math.hypot(h[0] - x, h[1] - z) < 1.0)) continue; (i % 2 ? cay : bui).push([x, Hl(x, z), z, R() * 6, .62 + R() * .3, R() * 2 - 1]); } for (let i = 0; i < 24; i++) { const x = -11 + i * .95 + R() * .3, z = song(x) - 1.62 - R() * .12; (i % 2 ? tre0 : tre1).push([x, Hl(x, z), z, R() * 6, .40 + R() * .10, R() * 2 - 1]); }
  T.add(scatter(pk, 'cay', cay, { wob: 1 }), scatter(pk, 'bush', bui, { wob: 1 }), scatter(pk, 'bamboo0', tre0, { wob: 1.5 }), scatter(pk, 'bamboo1', tre1, { wob: 1.5 })); T.add(hills([[-13, 27, 6, 6.2, '#7cc3a2', '#a9dcc0'], [-3, 30, 8, 8.2, '#74bda0', '#b4e0cc'], [8, 28, 7, 6.6, '#8accbd', '#bfe6da'], [17, 27, 6, 7.2, '#7cc3a2', '#a9dcc0']])); T.children.at(-1).position.y = DAY;
  const ct = clouds(pk, [[0, -6, 5.6, 24, 2.3, .05], [1, 5, 6.6, 26, 2.4, .04]]); T.add(ct);
  // dải đất nhỏ Sơn Tinh nâng dọc bờ sông: từng ụ nhô lên lần lượt từ trái sang phải
  const U = [], ug = mold([[ball(14, 9), (x, y) => y > .10 ? '#8fce58' : y > .04 ? '#a9683f' : '#c98a52', [0, 0, 0], [.34, .30, .24]]]); for (let i = 0; i < 30; i++) { const x = -6.4 + i * .42, z = song(x) - 1.30; const m = new THREE.Mesh(ug, clay('#ffffff', 'cloth', { vc: 1, rough: .95 })); m.castShadow = m.receiveShadow = true; m.position.set(x, 0, z); m.y0 = Hl(x, z); m.i = i / 30; m.rotation.y = i * 1.7; T.add(m); U.push(m); }
  T.traverse(m => { if (m.isMesh) m.frustumCulled = m.isInstancedMesh ? false : m.frustumCulled; });
  const cu = p.pose, H0 = p.H; p.pose = (val, t) => { cu(val, t); const d = val('dang'), n = val('dainho'); nuoc.position.y = DAY + lp(-.42, -.02, d); for (const m of U) { const k = cl(n * 1.9 - m.i * .9), e = k <= 0 ? 0 : 1 - Math.exp(-5 * k) * C(k * 7) * (1 - k); m.visible = k > .01; m.position.y = m.y0 - .34 + .42 * e; } }; p.H = (x, z) => H0(x, z) * (z > BO - .4 ? 0 : 1) + ha(x, z); const up = p.update; p.update = (dt, t) => { up(dt, t); ct.tick(dt); }; p.pops = ['hill']; return p;
};
// quả đồi con và con sóng thi nhau giữa sân: đồi mọc theo tuổi của act 'moc', sóng uốn qua đỉnh theo act 'uon'
VAT.doicon = vat((P, g) => { const m = da([[ball(34, 20), (x, y) => y > .62 ? '#8fd15a' : y > .34 ? '#6fb84a' : y > .20 ? '#a9683f' : '#dca25c', [0, 0, 0], [.92, .98, .78]], [ball(18, 12), (x, y) => y > .32 ? '#7cc452' : '#b87648', [-.62, 0, .25], [.52, .52, .48]], [ball(18, 12), (x, y) => y > .32 ? '#86cb56' : '#c08050', [.60, 0, .18], [.50, .58, .46]]], { rough: .95 }); g.add(m); const c = P('cay', [.05, .93, -.05], .34), b = P('bush', [-.45, .45, .35], .5), b2 = P('bush', [.55, .50, .32], .42); return { m, c, b, b2, g }; }, (t, dt, v, u) => { const k = v.act === 'moc' ? cl(v.at / 1.15) : v.act === 'lan' ? 1 - ez(v.at / 1.1) : v.act === 'cao' ? 1 : 0, e = v.act === 'lan' ? k : k <= 0 ? 0 : 1 - Math.exp(-5 * k) * C(k * 7.5) * (1 - k); u.g.position.y = -1.08 + 1.08 * e + (v.act === 'cao' ? .16 * ez(v.at / .7) + S(t * 9) * .008 : 0); u.g.visible = e > .01; });
VAT.songcon = async st => { const pk = await pack2(), g = new THREE.Group(), n = 34, w = 12, G = new THREE.PlaneGeometry(1, 1, w, n), p = G.attributes.position, K = new Float32Array(p.count * 3), a = new THREE.Color('#1b93b2'), b = new THREE.Color('#b9f2ec'), c = new THREE.Color(); for (let i = 0; i < p.count; i++) { const e = Math.abs(p.getX(i)) * 2; c.copy(a).lerp(b, e ** 3 * .9 + .12 * S(p.getY(i) * 40)); K.set([c.r, c.g, c.b], i * 3); } G.setAttribute('color', new THREE.BufferAttribute(K, 3)); withAO(G);
  const m = new THREE.Mesh(G, clay('#ffffff', 'gloss', { vc: 1, side: THREE.DoubleSide, rough: .18, rim: .8 })); m.material.transparent = true; m.material.opacity = .86; m.castShadow = true; m.frustumCulled = false; g.add(m); const bot = Array.from({ length: 16 }, (_, i) => { const q = new THREE.Mesh(new THREE.SphereGeometry(.075 + (i * 7 % 5) * .014, 10, 8), clay('#f6fcfb', 'cloth')); g.add(q); return q; });
  // đường đi: từ tay thần Nước vồng qua đỉnh đồi rồi đổ xuống bên kia
  const D = u => [lp(1.55, -1.65, u), .12 + 1.62 * S(PI * Math.min(1, u * 1.02)) ** .8, lp(.15, .55, u)];
  return new Vat(g, (t, dt, v) => { v.at = (v.at || 0) + dt; const on = v.act === 'uon' || v.act === 'mai', d = on ? cl(v.at / 1.5) : 0, c = v.act === 'mai' ? 0 : ez((v.at - 1.9) / 1.0); g.visible = on && c < 1; if (!g.visible) return; for (let j = 0; j <= n; j++) { const u = lp(c, v.act === 'mai' ? 1 : d, 1 - j / n), [x, y, z] = D(u), ww = .30 + .10 * S(u * 9 - t * 5); for (let i = 0; i <= w; i++) { const e = i / w * 2 - 1; p.setXYZ(j * (w + 1) + i, x, y + .16 * (1 - e * e) + S(u * 14 - t * 8 + e) * .03, z + e * ww); } } p.needsUpdate = true; G.computeVertexNormals(); bot.forEach((q, i) => { const [x, y, z] = D(v.act === 'mai' ? .98 : d); q.position.set(x + S(i * 2.4) * .13, y + .10 + C(i * 1.7) * .12, z + S(i * 4.1) * .30); }); }); };
// vách cung có hình lễ vật nổi: voi chín ngà, gà chín cựa, ngựa chín hồng mao, đúc như đồng
VAT.vachle = async st => { const g = new THREE.Group(), v = '#8a4f2f', m = da([[phien(3.5, 1.34, .12), '#a9623a', [0, .86, 0]], [box(3.62, .09, .18), v, [0, 1.55, .02]], [box(3.62, .09, .18), v, [0, .17, .02]], [tube(.07, .08, 1.62, 12), v, [-1.78, .81, .02]], [tube(.07, .08, 1.62, 12), v, [1.78, .81, .02]], ...[-1.12, 0, 1.12].map(x => [new THREE.TorusGeometry(.50, .030, 8, 48), '#e8a93c', [x, .86, .07]]), ...[-1.12, 0, 1.12].map(x => [new THREE.CircleGeometry(.48, 40), '#c47a45', [x, .86, .065]])]); g.add(m); for (const [n, x, s, y] of [['elephant', -1.12, .40, .56], ['rooster', 0, .80, .50], ['horse9', 1.12, .42, .56]]) { const b = await Beast.load(n, { seed: 0 }); b.update(0); const h = new THREE.Group(); h.add(b); b.rotation.y = n === 'rooster' ? 1.2 : 1.05; h.scale.set(s, s, s * .30); h.position.set(x + (n === 'rooster' ? 0 : -.04), y, .10); b.traverse(q => { if (!q.isMesh || q === b.eyesT) return; if (q.material.map) { q.visible = false; return; } q.material = clay({ tusks: '#fff0c8', spurs: '#fff0c8', mane: '#ffd98a', mane2: '#ffd98a' }[Object.keys(b.pack.parts).find(k => b.pack.geo[k] === q.geometry)] || '#eab04a', 'gold'); }); g.add(h); } return new Vat(g); };

/* ---------- Gà vàng: 'ngu' ngủ gục, 'om_<ai>' nằm trong tay, 'voi' đậu ngủ trên lưng voi đầu đàn ---------- */
class Ga extends Beast {
  action(n, o = {}) { this.kieu = n; const [a, b] = n.split('_'); this.theo = a.startsWith('om') ? b : a === 'voi' ? 'elephant' : null; this.ngu = a === 'ngu' || a === 'omngu' || a === 'voi' || o.ngu; return super.action(a === 'omgay' ? 'crow' : ['ngu', 'om', 'omngu', 'voi'].includes(a) ? 'idle' : n, o); }
  update(dt) {
    super.update(dt); if (this.ngu && this.eyesT) { const b = this.bone, z = S(this.t * 1.9); b.neck.rotation.set(.62 + z * .04, 0, 0); b.head.rotation.set(.38, .25, .1); b.body.scale.set(1 + z * .02, 1 + z * .025, 1); setEyes(this.eyesT, this._e = 'shut'); }
    const st = this.st, h = this.theo && st?.actors[this.theo]; if (!h?.visible && this.theo) return; if (!h) return; const r = h.rotation.y;
    if (this.theo === 'elephant') { h.updateMatrixWorld(true); h.seat.getWorldPosition(V0); this.position.set(V0.x, V0.y - .02, V0.z); this.rotation.y = r; } else { const k = h.scale.x, d = .225 * k, hp = h.pack.bones.hips[0][1]; this.position.set(h.position.x + S(r) * d, h.position.y + (hp - .045) * k + (h.rig?.position.y || 0), h.position.z + C(r) * d); this.rotation.y = r + .5; }
  }
}
VAT.gavang = async (st, id, o) => { const g = new Ga(); await g._init('rooster', { id, ...o }); g.st = st; return g; };
// lễ vật trên lưng voi, ngựa: mâm xôi, bánh chưng xếp chồng, tấm vải đỏ lót dưới
const kien = ai => vat((P, g) => { g.add(da([[ball(18, 10), '#d8432f', [0, 0, 0], [.27, .06, .24]]])); if (ai === 'elephant') { P('tray', [0, .05, -.14], .62); P('cake', [-.13, .05, -.02], .9, .3); P('cake', [.13, .05, -.02], .9, -.2); } else { P('tray', [0, .05, 0], .72); P('cake', [0, .20, 0], .85, .5); } }, (t, dt, v, u, st) => { const h = st.actors[ai]; if (!h) return; h.updateMatrixWorld(true); h.seat.getWorldPosition(V0); v.position.copy(V0); v.rotation.y = h.rotation.y; });
VAT.kienvoi = kien('elephant'); VAT.kienngua = kien('horse9');

/* ---------- Nước từ mái đổ xuống, mây giông dưới chân thần Nước ---------- */
VAT.mangnuoc = async st => { const g = new THREE.Group(), n = 20, L = [], m = clay('#8fdcea', 'gloss', { rough: .2, rim: .8 }), b = clay('#f4fcfc', 'cloth'); for (let i = 0; i < 46; i++) { const q = new THREE.Mesh(new THREE.SphereGeometry(1, 10, 8), i % 4 ? m : b); q.castShadow = i % 4 > 0; g.add(q); L.push(q); } return new Vat(g, (t, dt, v) => { v.at = (v.at || 0) + dt; const x = v.act === 'do' ? v.at : -1; L.forEach((q, i) => { const s = (i * .618 % 1) * .85, u = x - s; q.visible = u > 0 && u < .62; if (!q.visible) return; const r = .05 + (i * 7 % 5) * .016; q.position.set(S(i * 2.4) * .30, 1.75 - 1.1 * u - 3.4 * u * u, C(i * 1.9) * .10 + u * .35); q.scale.set(r, r * (1.3 + u * 3.2), r); }); }); };
VAT.maygiong = vat((P, g) => { for (const [x, y, z, s, r] of [[0, 0, 0, 1.5, 0], [-1.05, -.10, .1, 1.1, 1], [1.05, -.06, .05, 1.15, 2.2], [.35, -.22, .35, 1.0, 3]]) { const q = P('cloud1', [x, y - .35, z], s, r, { colors: { a: '#8b98b6' } }); q.children.forEach(m => { m.material.emissive.set('#5a6a92'); m.material.emissiveIntensity = .35; m.castShadow = false; }); } }, (t, dt, v) => { v.body.position.set(S(t * .5) * .05, S(t * .9) * .04, 0); });

/* ---------- Nhà sàn thấp giữa sân ngập: người mẹ đứng trên thềm ---------- */
// mặt thềm cao .80 so với gốc
VAT.thapnha = vat((P, g) => { const n = P('stilt', [-.10, .25, -.95], .92, 0); g.add(da([[phien(1.75, .09, 1.0), '#c08a55', [0, .755, .02]], ...[-.76, 0, .76].flatMap(x => [[tube(.05, .06, 1.6, 9), '#8a5a34', [x, .0, .40]], [tube(.05, .06, 1.6, 9), '#8a5a34', [x, .0, -.38]]]), ...[-.6, -.3, 0, .3, .6].map(x => [box(.012, .012, 1.0), '#8a5a34', [x, .803, .02]])])); });
/* ---------- Dòng nước len qua khe đất vào làng (đặt trên mặt đồi): dài ra theo tuổi của act 'chay' ---------- */
const lanh = (D, W, n = 40) => { const w = 8, G = new THREE.PlaneGeometry(1, 1, w, n), p = G.attributes.position, m = water(1, 1, { a: '#2797b3', b: '#c2f2ea', k: .95 }); m.geometry.dispose(); m.geometry = G; m.rotation.x = 0; m.frustumCulled = false; m.material.side = THREE.DoubleSide; const set = (k, t) => { for (let j = 0; j <= n; j++) { const u = (1 - j / n) * k, [x, y, z] = D(u), [x2, , z2] = D(u + .01), a = Math.atan2(x2 - x, z2 - z), ww = W(u) * Math.min(1, (k - u) * 9 + .12) * (1 + S(u * 24 - t * 4) * .06); for (let i = 0; i <= w; i++) { const e = i / w * 2 - 1; p.setXYZ(j * (w + 1) + i, x + C(a) * e * ww, y + .016 * (1 - e * e) + S(u * 40 - t * 9 + e * 2) * .006, z - S(a) * e * ww); } } p.needsUpdate = true; }; return { m, set }; };
const NHO = u => [lp(.35, -2.25, u) + S(u * 5) * .10, 0, lp(-.62, .02, u) + S(u * 6.5) * .22];
VAT.suoi = async st => { const g = new THREE.Group(), r = lanh(NHO, u => .30 - .10 * u), b = Array.from({ length: 12 }, () => { const q = new THREE.Mesh(new THREE.SphereGeometry(.05, 8, 6), clay('#f6fcfb', 'cloth')); g.add(q); return q; }); g.add(r.m); return new Vat(g, (t, dt, v) => { v.at = (v.at || 0) + dt; v.position.y = (st.set?.H?.(-1.9, -.2) || 0) + .02; const k = v.act === 'chay' ? ez(v.at / 4.2) * .72 + .06 : v.act === 'tran' ? lp(.72, 1, ez(v.at / 3)) : 0; g.visible = k > 0; if (!k) return; r.set(k, t); const T = [...Array(12)].map((_, i) => { const [x, y, z] = NHO(Math.max(0, k - (i % 4) * .03)); return [x + S(i * 2.4 + t * 3) * .05, .03 + Math.abs(S(t * 6 + i)) * .03, z + S(i * 1.9) * .20]; }); b.forEach((q, i) => q.position.set(...T[i])); if (dt > .005 && Math.random() < dt * 5) { const [x, , z] = NHO(k); FX.splash(st.fx, [v.position.x + x, v.position.y + .05, v.position.z + z], 3, .08); } }); };
// tảng đá đầu đê: mặt phẳng, cao .42 như bậc đá ở sân cung
VAT.dadaude = vat((P, g) => { g.add(da([[phien(.92, .42, .60), '#b0a68e', [0, .21, 0]], [phien(.52, .24, .46), '#a0967e', [-.58, .11, .10]], [phien(.44, .20, .40), '#b9ae97', [.60, .10, .14]], [ball(9, 6), '#7fae4e', [-.38, .02, .34], [.20, .05, .10]], [ball(9, 6), '#6fa045', [.46, .02, .36], [.14, .045, .09]]])); });

/* ---------- Bờ đê: tường đất dọc mép sông, chừa khoảng trống ở giữa. act 'dap': đá lấp dần khoảng trống ---------- */
VAT.tuongde = async st => {
  const pk = await pack2(), g = new THREE.Group(), R = rnd(31), A = [], B = [], D = [], Z = -.62; for (let i = 0; i < 62; i++) { const x = -7.2 + i * .235; if (Math.abs(x) < .60) continue; const e = sst(.60, 1.1, Math.abs(x)); A.push([x, .02, Z + S(i * 2.1) * .05, R() * 6, 1.45 + R() * .25, R() * 2 - 1]); A.push([x + .1, .17 * e, Z - .05 + S(i) * .04, R() * 6, (1.15 + R() * .2) * (.7 + .3 * e), R() * 2 - 1]); if (i % 3 === 0) D.push([x, .04, Z + .23, R() * 6, .50 + R() * .16, R() * 2 - 1]); if (i % 5 === 0) B.push([x, .10, Z - .10, R() * 6, .55, 0]); }
  const cu = mold([[ball(11, 8), (x, y) => y > .06 ? '#b5764a' : '#94593a', [0, 0, 0], [.17, .125, .15]]]), O = new THREE.Object3D(), I = new THREE.InstancedMesh(cu, clay('#ffffff', 'cloth', { vc: 1, rough: .95 }), A.length); A.forEach((a, i) => { O.position.set(a[0], a[1], a[2]); O.rotation.y = a[3]; O.scale.setScalar(a[4]); O.updateMatrix(); I.setMatrixAt(i, O.matrix); }); I.castShadow = I.receiveShadow = true; I.frustumCulled = false; g.add(I, scatter(pk, 'rock', D)); { const c = scatter(pk, 'bamboo0', B.map(b => [b[0], b[1], b[2], b[3], .42]), { wob: 1 }); g.add(c); }
  // các hòn đá lấp khoảng trống: rơi vào chỗ lần lượt, hòn cuối do Sơn Tinh đặt
  const H = [[-.40, .06, 1.25], [.40, .06, 1.2], [0, .06, 1.35], [-.24, .24, 1.1], [.26, .24, 1.1], [.02, .37, 1.45]].map(([x, y, s], i) => { const q = prop(pk, 'tangda', { p: [x, y, Z + (i % 2) * .05], s: s * 1.25, r: i * 1.3 }); g.add(q); q.y0 = y; return q; });
  const N = lanh(u => [S(u * 4) * .12, .06 - .02 * u - .62 * sst(.62, 1, u), lp(-1.0, 2.7, u)], u => .42 + .30 * u); g.add(N.m);
  // cỏ xanh, hoa mọc lại dọc đê ở cuối phim
  const moc = [.0, .45, .9, 1.35, 1.8, 0]; return new Vat(g, (t, dt, v) => { v.at = (v.at || 0) + dt; const a = v.act, n = a === 'mot' ? 1 : a === 'dap' ? 1 + v.at / .75 : a === 'gan' ? 5 : a === 'kin' ? 6 : 0; H.forEach((q, i) => { const k = cl(n - i); q.visible = k > .02; q.position.y = q.y0 + (1 - ez(k)) * (a === 'dap' ? .45 : 0); }); const chan = n / 6, tr = a === 'tran' ? ez(v.at / 1.6) : a === 'ho' || a === 'idle' ? 1 : a === 'kin' ? 0 : 1 - chan; N.m.visible = tr > .03; if (N.m.visible) N.set(Math.max(.10, tr), t); });
};
// mực nước sông ở bờ đê: 'cao' nước ngang mép đê, 'rut' rút dần, idle là mực thường. Sóng lớn nhấp nhô ngoài đê theo thần Nước
VAT.mucnuoc = async st => { const pk = await pack2(), g = new THREE.Group(), W = -.96; return new Vat(g, (t, dt, v) => { v.at = (v.at || 0) + dt; const s = st.set?.sea; if (!s || st.setName !== 'dike') return; const a = v.act; s.level(a === 'cao' ? -.10 : a === 'rut' ? lp(-.10, W, ez(v.at / 4.6)) : W); }); };
// con sóng thần Nước cưỡi khi ở bờ đê (các bối cảnh khác đã có sẵn): thấp dần khi thần hạ xuống
VAT.songcuoi = async st => { const pk = await pack2(), g = new THREE.Group(), c = pk.geo['song.a'].clone(), p = c.attributes.position, K = new Float32Array(p.count * 3), A = ['#0f5674', '#1f8aa6', '#74d3d3'].map(x => new THREE.Color(x)), k = new THREE.Color(); for (let i = 0; i < p.count; i++) { const y = p.getY(i); k.copy(A[0]).lerp(A[1], sst(-.6, .55, y)).lerp(A[2], sst(.75, 1.5, y) * .75); K.set([k.r, k.g, k.b], i * 3); } c.setAttribute('color', new THREE.BufferAttribute(K, 3)); const m = new THREE.Mesh(c, clay('#ffffff', 'gloss', { vc: 1, rough: .32, rim: .7 })); m.castShadow = m.receiveShadow = true; g.add(m); const r = rnd(5), L = []; for (let i = 0; i < 34; i++) { const z = -1.2 + 2.4 * i / 33, q = 1 - .55 * Math.abs(z / 1.25) ** 2.6; for (const [u, v, s] of [[-1.42, .62, .10], [-1.36, .90, .12], [-1.16, 1.10, .10]]) L.push([ball(8, 6), '#f6fcfb', [(u + (r() - .5) * .1) * (.62 + .38 * q) + .35 * (1 - q), (v + 1.7) * (.45 + .55 * q) - 1.7, z], s * (.7 + r() * .6) * q]); } g.add(da(L)); return new Vat(g, (t, dt, v) => { const a = st.actors.thuytinh; if (!a?.visible) { g.visible = false; return; } const s = 1.05, ry = .46, mat = st.set?.sea?.y ?? -.9, up = a.position.y - mat, q = sst(.05, .5, up); g.visible = q > .01; v.scale.setScalar(1); g.scale.set(s, s * (1 + S(t * 1.7) * .02), s); const lx = .52 * s, lz = .58 * s; v.position.set(a.position.x - C(ry) * lx - S(ry) * lz, a.position.y - .77 * s + .03 - (1 - q) * .5, a.position.z + S(ry) * lx - C(ry) * lz); v.rotation.y = ry; }); };

/* ---------- Hush nuốt cả chiếc bánh chưng: bụng vuông chằn chặn ---------- */
VAT.hushvuong = async (st, id, o) => { const c = await Chibi.load('hush', { id, ...o }), m = c.partMesh.head, g = m.geometry = m.geometry.clone(), p = g.attributes.position; g.computeBoundingBox(); const b = g.boundingBox, cx = (b.min.x + b.max.x) / 2, cz = (b.min.z + b.max.z) / 2, w = (b.max.x - b.min.x) / 2, h = b.max.y - b.min.y, y0 = b.min.y + h * .30, r = w * .86; for (let i = 0; i < p.count; i++) { const x = p.getX(i) - cx, y = p.getY(i) - y0, z = p.getZ(i) - cz, k = sst(.24 * h, .06 * h, y); if (k <= 0) continue; const e = 5, n = (Math.abs(x / r) ** e + Math.abs(y / (h * .32)) ** e + Math.abs(z / r) ** e) ** (1 / e) || 1, q = 1 / n; p.setXYZ(i, cx + lp(x, x * q, k), y0 + lp(y, Math.max(-h * .32, y * q), k), cz + lp(z, z * q, k)); } p.needsUpdate = true; g.computeVertexNormals(); return c; };
// vòng tiếng gáy vàng nằm trong bụng Hush: act 'bung' bám theo Hush
const vong = (dx, dy) => vat((P, g) => { const m = new THREE.Mesh(new THREE.TorusGeometry(.085, .019, 10, 40), new THREE.MeshBasicMaterial({ color: '#ffd23f', toneMapped: false })); g.add(m); return { m }; }, (t, dt, v, u, st) => { u.m.scale.setScalar((v.act === 'bung' ? .72 : 1) * (1 + S(t * 7 + dx * 9) * .07)); const h = st.actors.hush; if (v.act === 'bung' && h) { const k = h.scale.x; v.position.set(h.position.x + dx * k, h.position.y + dy * k, h.position.z + .34 * k); } if (dt > .005 && v.act !== 'bung' && Math.random() < dt * 14) FX.glitter(st.fx, [v.position.x, v.position.y, v.position.z, .10, .10, .06], '#ffe27a'); }, 1);
VAT.vong1 = vong(-.08, .10); VAT.vong2 = vong(.09, .06);
// mưa bay ngược lên trời khi thời gian quay lại
VAT.muanguoc = async st => { const g = new THREE.Group(), m = new THREE.MeshBasicMaterial({ color: '#eaf6ff', transparent: true, opacity: .75, toneMapped: false, fog: false }), geo = new THREE.CylinderGeometry(.006, .010, .26, 5), n = 130, I = new THREE.InstancedMesh(geo, m, n), O = new THREE.Object3D(); I.frustumCulled = false; g.add(I); return new Vat(g, (t, dt, v) => { v.at = (v.at || 0) + dt; for (let i = 0; i < n; i++) { const u = (i * .618 + v.at * (.9 + i % 5 * .12)) % 1; O.position.set((i * .381 % 1 - .5) * 7, u * 4.6 - .2, -.1 - (i * .733 % 1) * 4); O.scale.setScalar(Math.min(1, v.at * 3)); O.updateMatrix(); I.setMatrixAt(i, O.matrix); } I.instanceMatrix.needsUpdate = true; }); };

/* ---------- Cổng cung ---------- */
// voi biết quỳ: hai chân trước khuỵu, thân chúc xuống. act 'quy'
class Voi extends Beast {
  action(n, o) { this.quyto = n === 'quy' ? 1 : 0; return super.action(n === 'quy' ? 'idle' : n, o); }
  update(dt) { super.update(dt); const k = this.qk = lp(this.qk || 0, this.quyto || 0, Math.min(1, dt * 5)); if (k < .01 || !this.bone) { if (this.rig) this.rig.position.y = 0; return; } const b = this.bone; for (const s of ['L', 'R']) { b['F1' + s].rotation.x = lp(b['F1' + s].rotation.x, -1.15, k); b['F2' + s].rotation.x = lp(b['F2' + s].rotation.x, 1.75, k); b['B1' + s].rotation.x = lp(b['B1' + s].rotation.x, -.75, k); b['B2' + s].rotation.x = lp(b['B2' + s].rotation.x, 1.05, k); } this.rig.position.y = -.17 * k; }
}
VAT.voi = async (st, id, o) => { const g = new Voi(); await g._init('elephant', { id, ...o }); return g; };
VAT.kienvoi2 = kien('voi2');
VAT.bacthap = vat((P, g) => { g.add(da([[phien(1.02, .17, .74), '#b3a88f', [0, .085, 0]], [phien(1.36, .09, 1.0), '#a39880', [0, .045, .06]]])); });
// mâm lễ vật thần Nước nâng trên hai tay: đi theo người
VAT.mamle = vat((P, g) => { P('tray', [0, 0, 0], .66); P('cake', [-.09, .07, .04], .62, .3); P('cake', [.10, .07, .02], .62, -.3); }, (t, dt, v, u, st) => { const a = st.actors.thuytinh; if (!a) return; const h = V0, k = V1; a.updateMatrixWorld(true); a.slots.handL.getWorldPosition(h); a.slots.handR.getWorldPosition(k); v.position.set((h.x + k.x) / 2 + S(a.rotation.y) * .09, Math.min(h.y, k.y) + .015, (h.z + k.z) / 2 + C(a.rotation.y) * .09); v.rotation.y = a.rotation.y; });
// nắng chiều: hạ mặt trời cho bóng mái cung dài ra, giữ màu da
VAT.nangchieu = async st => { const g = new THREE.Group(); let B = null; return new Vat(g, (t, dt, v) => { v.at = (v.at || 0) + dt; if (!st.sunDir) return; if (v.act === 'chieu') { B ||= st.sunDir.clone(); st.sunDir.copy(B).lerp(V0.set(-6.4, 3.0, -1.2), ez(v.at / 2.4)).setLength(9); } else if (B) { st.sunDir.copy(B); B = null; } }); };

/* ---------- Trận nước dâng: cảnh cũ, thêm nhà sàn thấp giữa sân ngập có thềm đứng được ---------- */
export const NHA = [2.55, .95, -.24];
CANH.ngap = async st => { const { flood } = await import('./sets2.js'), f = await flood(st), H = f.H; f.H = (x, z) => Math.abs(x - NHA[0]) < .86 && Math.abs(z - NHA[1]) < .50 ? NHA[2] + .80 : H(x, z); f.dat = H; return f; };
{ const cu = VAT.thapnha; VAT.thapnha = async (...a) => { const v = await cu(...a), up = v.update.bind(v); v.update = dt => { up(dt); v.position.y = NHA[2]; }; return v; }; }
// rùa làm thuyền: nằm sấp bơi thong thả, đầu ngẩng; người ngồi trên thuyền ôm thúng
ACTIONS.thuyen = (a, t) => { const p = t * 4.2; return { rx: 1.38 + S(t * 1.7) * .02, rz: S(t * 1.3) * .03, y: .15, z: -.18, head: [-1.05, S(t * 1.1) * .10, 0], ...tay([-1.35 + S(p) * .45, 0, .85], [-.25, 0, 0], [-1.35 + S(p) * .45, 0, .85], [-.25, 0, 0]), leg1L: [-S(p) * .4, 0, .42], leg1R: [S(p) * .4, 0, -.42], leg2L: [.3, 0, 0], leg2R: [.3, 0, 0] }; };
ACTIONS.ngoiom = (a, t, o) => ({ ...ACTIONS.sit(a, t, o), ...tay([-.92, -.30, -.06], [-.70, 0, -.25], [-.92, -.30, -.06], [-.70, 0, -.25]) });
