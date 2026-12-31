// Lớp sự sống quanh nhân vật: chim, bướm, gà vịt, khói, lá rơi, sương, cờ, tia nắng.
// Mọi chuyển động là hàm của đồng hồ (TIME) và chỗ đặt có hạt giống cố định ⇒ tua, dừng, vẽ lại đều ra đúng một hình.
import * as THREE from '../vendor/three.module.min.js';
import { clay, TIME, WIND } from './pack.js';
export const CALM = matchMedia('(prefers-reduced-motion:reduce)').matches;
export const seed = s => () => (s = (s * 16807) % 2147483647) / 2147483647;
const S = Math.sin, C = Math.cos, PI = Math.PI, TAU = PI * 2, lin = h => { const c = new THREE.Color(h); return [c.r, c.g, c.b]; }, inst = (a, n) => new THREE.InstancedBufferAttribute(new Float32Array(a), n);

/* ---------- Nặn khối ---------- */
// mảnh: [khối, màu, chỗ đặt, cỡ, xoay, khớp [loại, x, y, z]]; loại 1 cánh, 2 đầu, 3 đuôi, 4 chân, 5 vải bay ngang, 6 treo đung đưa, 7 lên xuống, 8 lửa, 9 vải rủ
export const ball = (a = 10, b = 7) => new THREE.SphereGeometry(1, a, b), tube = (r0, r1, l, n = 7) => new THREE.CylinderGeometry(r0, r1, l, n, 1), box = (x, y, z) => new THREE.BoxGeometry(x, y, z);
// phiến mỏng dài l theo trục z: w(t) nửa bề rộng, y(t) độ cong, f gập ở sống, b mép ngoài lượn cong
export function plate(n, l, w, y = () => 0, f = 0, b = 0) {
  const P = [], I = [], g = new THREE.BufferGeometry(); for (let i = 0; i <= n; i++) for (const j of [-1, 0, 1]) { const t = i / n; P.push(j * w(t), y(t) + f * (1 - Math.abs(j)) * Math.min(1, t * 5), (t - .5) * l - b * t * j * j); if (i < n && j < 1) { const p = i * 3 + j + 1; I.push(p, p + 3, p + 1, p + 1, p + 3, p + 4); } }
  g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); return g;
}
// dải zích zắc phẳng nối liền qua các điểm Q, bề rộng W
export function ribbon(Q, W) {
  const P = [], I = [], g = new THREE.BufferGeometry(); Q.forEach(([x, y], i) => { const a = Q[Math.max(0, i - 1)], b = Q[Math.min(Q.length - 1, i + 1)], u = Math.hypot(b[0] - a[0], b[1] - a[1]), k = W[i] / 2 / u; P.push(x - (b[1] - a[1]) * k, y + (b[0] - a[0]) * k, 0, x + (b[1] - a[1]) * k, y - (b[0] - a[0]) * k, 0); if (i) { const p = i * 2 - 2; I.push(p, p + 1, p + 2, p + 1, p + 3, p + 2); } });
  g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); return g;
}
const tri = (...p) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p.flat(), 3)); g.setIndex([0, 1, 2]); g.computeVertexNormals(); return g; };
const PH = Array.from({ length: 48 }, (_, i) => (i * .618) % 1);
export function mold(L) {
  let n = 0, m = 0; const G = L.map(([g, , p, s, r]) => { g = g.clone(); if (s) g.scale(...(s.length ? s : [s, s, s])); if (r) { g.rotateX(r[0]); g.rotateY(r[1]); g.rotateZ(r[2]); } if (p) g.translate(...p); n += g.attributes.position.count; m += g.index.count; return g; });
  const P = new Float32Array(n * 3), N = new Float32Array(n * 3), K = new Float32Array(n * 3), A = new Float32Array(n), R = new Float32Array(n * 4), I = new Uint16Array(m), k = new THREE.Color(); let o = 0, q = 0;
  G.forEach((g, i) => { const p = g.attributes.position, c = L[i][1], j = L[i][5]; P.set(p.array, o * 3); N.set(g.attributes.normal.array, o * 3); if (c.isColor || typeof c === 'string') k.set(c); for (let v = 0; v < p.count; v++) { if (typeof c === 'function') k.set(c(p.getX(v), p.getY(v), p.getZ(v))); K[(o + v) * 3] = k.r; K[(o + v) * 3 + 1] = k.g; K[(o + v) * 3 + 2] = k.b; A[o + v] = L[i][6] ?? 1; if (j) R.set(j, (o + v) * 4); } for (let v = 0; v < g.index.count; v++) I[q++] = g.index.array[v] + o; o += p.count; g.dispose(); });
  const g = new THREE.BufferGeometry(); for (const [k, a, s] of [['position', P, 3], ['normal', N, 3], ['color', K, 3], ['ao', A, 1], ['rig', R, 4]]) g.setAttribute(k, new THREE.BufferAttribute(a, s)); g.setAttribute('ph', inst(PH, 1)); g.setIndex(new THREE.BufferAttribute(I, 1)); return g;
}
const memo = {}, once = (k, f) => memo[k] ||= f();
const RJ = 'vec3 rj(vec3 p, vec3 o, vec3 x, float a){ p -= o; float c = cos(a), s = sin(a); return p * c + cross(x, p) * s + x * dot(x, p) * (1. - c) + o; }';
// đất nặn có khớp cử động: vỗ cánh, mổ thóc, vẫy đuôi, bước chân, cờ bay
function critter(o = {}) {
  const key = JSON.stringify(o); return once('c' + key, () => {
    const m = clay('#ffffff', o.kind || 'cloth', { vc: 1, rim: o.rim ?? .35, rough: .85, ...(o.side ? { side: THREE.DoubleSide } : {}) }), old = m.onBeforeCompile; if (o.lit) { m.emissive.set(o.lit[0]); m.emissiveIntensity = o.lit[1]; } if (o.fog === 0) m.fog = false;
    const U = { uF: { value: new THREE.Vector4(...(o.wing || [9, .6, .1, 1.2])) }, uN: { value: new THREE.Vector4(...(o.nod || [1, .5, 3, .3])) }, uL: { value: new THREE.Vector4(...(o.leg || [8, .5, 0, 0])) }, uG: WIND };
    m.onBeforeCompile = s => { old(s); Object.assign(s.uniforms, U); if (o.raw) s.fragmentShader = s.fragmentShader.replace('#include <opaque_fragment>', 'outgoingLight = vColor;\n#include <opaque_fragment>'); s.vertexShader = s.vertexShader.replace('attribute float ao;', `attribute float ao, ph; attribute vec4 rig; uniform vec4 uF, uN, uL, uG; ${RJ}`).replace('vObj = position;', `vObj = position;
      if (rig.x > .5) { vec3 o = rig.yzw; float T = uT, q = ph * 6.2832, d = length(transformed - o), gale = 1. + uG.w * 1.4;
        if (rig.x < 1.5) { float f = sin(T * uF.x + q - d * uF.w), g = uL.z > 0. ? mix(.12, 1., smoothstep(-.35, .35, sin(T * uL.z + q * 3.))) : 1.; transformed = rj(transformed, o, vec3(0., 0., 1.), (uF.z + uF.y * f * g) * (.7 + .5 * d) * sign(o.x)); }
        else if (rig.x < 2.5) transformed = rj(transformed, o, vec3(1., 0., 0.), uL.w + uN.y * smoothstep(.1, .9, sin(T * uN.x + q) + .3 * sin(T * uN.x * 7. + q)));
        else if (rig.x < 3.5) transformed = rj(transformed, o, vec3(0., 1., 0.), uN.w * sin(T * uN.z + q));
        else if (rig.x < 4.5) transformed = rj(transformed, o, vec3(1., 0., 0.), uL.y * sin(T * uL.x + q + (o.x > 0. ? 0. : 3.1416)));
        else if (rig.x < 5.5) { float e = abs(transformed.x - o.x); transformed.z += (sin(e * uF.w - T * uF.x + q + transformed.y * 1.5) * uF.y + uF.z) * e * gale; transformed.y += (sin(e * uF.w * .7 - T * uF.x * .8 + q) * .12 - e * .10) * e; }
        else if (rig.x < 6.5) { transformed = rj(transformed, o, vec3(0., 0., 1.), uN.y * gale * sin(T * uN.x + q + o.x * 2.)); transformed = rj(transformed, o, vec3(1., 0., 0.), uN.w * gale * sin(T * uN.z + q * 2. + o.x * 3.)); }
        else if (rig.x < 7.5) transformed.y += uL.y * sin(T * uL.x + (o.x > 0. ? 0. : 3.1416));
        else if (rig.x < 8.5) { float h = max(transformed.y - o.y, 0.); transformed.y += h * (.22 * sin(T * 9. + q) + .10 * sin(T * 17. + q * 3.)); transformed.x += h * h * (.9 * sin(T * 7. + q) + .5 * sin(T * 13. - h * 9.)) * .6; }
        else { float e = o.y - transformed.y; transformed.z += sin(e * uF.w - T * uF.x + q + transformed.x * 2.) * uF.y * e; }
      }`); }; m.customProgramCacheKey = () => 'critter' + (o.raw || ''); return m;
  });
}
// đất nặn trôi theo gió: lá, cánh hoa rơi và xoay
function flow(o = {}) {
  return once('f' + JSON.stringify(o), () => {
    const m = clay('#ffffff', 'cloth', { rim: o.rim ?? .4, rough: .9, vc: 1, ...(o.side ? { side: THREE.DoubleSide } : {}) }), old = m.onBeforeCompile; if (o.lit) { m.emissive.set(o.lit[0]); m.emissiveIntensity = o.lit[1]; }
    m.onBeforeCompile = s => { old(s); s.uniforms.uG = WIND; s.vertexShader = s.vertexShader.replace('attribute float ao;', `attribute float ao; attribute vec4 fa, fb, fc; uniform vec4 uG; ${RJ}`).replace('#include <beginnormal_vertex>', `#include <beginnormal_vertex>
      float fAge = fract(uT / fb.w + fa.w), fL = fAge * fb.w, fAng = fa.w * 40. + fL * fc.z; vec3 fAx = normalize(vec3(sin(fa.w * 50.), .6, cos(fa.w * 70.))); objectNormal = rj(objectNormal, vec3(0.), fAx, fAng);`).replace('vObj = position;', `vObj = position;
      transformed = rj(transformed, vec3(0.), fAx, fAng) * mix(fc.x, fc.y, sqrt(fAge)) * smoothstep(0., .10, fAge) * smoothstep(1., .92, fAge);
      transformed += fa.xyz + fb.xyz * fL + vec3(sin(fL * 1.1 + fa.w * 40.) + uG.w * fL * .5, sin(fL * 1.9 + fa.w * 20.) * .22, cos(fL * .9 + fa.w * 30.)) * fc.w;`); }; m.customProgramCacheKey = () => 'flow'; return m;
  });
}

/* ---------- Hạt chạy trên card hình ---------- */
const MV = `attribute vec3 v, c2; attribute vec4 f, q, col; varying vec4 vC; varying float vK; uniform float uT, uS, uK; void main(){
  float u = fract(uT / f.x + f.y), L = u * f.x; vec3 p = position + v * L; p += vec3(sin(L * q.y + f.y * 40.), sin(L * q.y * .7 + f.y * 60.) * .5, cos(L * q.y * .8 + f.y * 50.)) * q.x;
  float a = smoothstep(0., .16, u) * smoothstep(1., .55, u); if (q.w > 0.) a *= .35 + .65 * pow(.5 + .5 * sin(uT * q.w + f.y * 90.), 2.); vC = vec4(mix(col.rgb, c2, u), col.a * a * uK); vK = q.z;
  vec4 m = modelViewMatrix * vec4(p, 1.); gl_PointSize = min(mix(f.z, f.w, u) * uS / -m.z, 420.); gl_Position = projectionMatrix * m; if (vC.a < .004) gl_Position = vec4(2., 2., 2., 1.); }`;
const MF = `varying vec4 vC; varying float vK; void main(){ vec2 p = gl_PointCoord * 2. - 1.; float r = length(p), a; if (vK < .5) a = smoothstep(1., .1, r); else if (vK < 1.5) { float s = max(1. - abs(p.x * p.y) * 14. - r, 0.); a = smoothstep(0., .35, s) + smoothstep(.35, 0., r); } else if (vK < 2.5) a = smoothstep(.09, .03, abs(p.x + p.y * .06)) * smoothstep(1., .3, abs(p.y)); else a = 1. - smoothstep(.55, 1., r);
  if (a < .01) discard; gl_FragColor = vec4(vC.rgb, vC.a * a);
 #include <colorspace_fragment>
}`;
// L: [chỗ, vận tốc, đời, pha, cỡ đầu, cỡ cuối, lắc, nhịp lắc, kiểu (0 mềm, 1 sao, 2 vệt mưa, 3 tròn), nhấp nháy, màu, đậm, màu cuối]
export function motes(st, L, o = {}) {
  const g = new THREE.BufferGeometry(), F = (k, n, f) => g.setAttribute(k, new THREE.Float32BufferAttribute(L.flatMap(f), n)); F('position', 3, a => a[0]); F('v', 3, a => a[1]); F('f', 4, a => a.slice(2, 6)); F('q', 4, a => a.slice(6, 10)); F('col', 4, a => [...lin(a[10]), a[11]]); F('c2', 3, a => lin(a[12] || a[10]));
  const m = new THREE.Points(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: o.add ? THREE.AdditiveBlending : THREE.NormalBlending, uniforms: { uT: TIME, uS: st.fx.add.material.uniforms.uS, uK: { value: o.k ?? 1 } }, vertexShader: MV, fragmentShader: MF })); m.frustumCulled = false; m.renderOrder = o.ro ?? 4; m.raycast = () => { }; m.k = m.material.uniforms.uK; return m;
}

/* ---------- Màn mềm: sương, cột nắng, quầng sáng, quạt nắng, vệt gió, bóng dưới chân, ô nắng ---------- */
const VV = 'attribute vec4 vc; attribute vec2 vk; varying vec2 v; varying vec4 c; varying vec2 k; void main(){ v = uv; c = vc; k = vk; gl_Position = projectionMatrix * modelViewMatrix * instanceMatrix * vec4(position, 1.); }';
const VF = `varying vec2 v; varying vec4 c; varying vec2 k; uniform float uT, uK; float sm(float a, float b, float x){ return smoothstep(a, b, x); }
void main(){ vec2 p = v * 2. - 1.; float a, K = k.x, h = k.y;
  if (K < .5) { float w = v.x * 11. + uT * .10 + h * 7.; a = sm(0., .3, v.x) * sm(1., .7, v.x) * sm(0., .42, v.y) * sm(1., .2 + .16 * sin(w) + .10 * sin(w * 2.3 + 1.), v.y) * (.75 + .25 * sin(w * .7 - uT * .07)); }
  else if (K < 1.5) a = sm(0., .42, v.x) * sm(1., .58, v.x) * pow(v.y, 1.15) * sm(1., .93, v.y) * (.82 + .18 * sin(uT * .6 + h * 9. + v.x * 7.));
  else if (K < 2.5) a = pow(max(0., 1. - length(p)), 1.7) * (.84 + .11 * sin(uT * 2.1 + h * 20.) + .05 * sin(uT * 6.7 + h * 50.));
  else if (K < 3.5) { float r = length(p), g = atan(p.y, p.x); a = pow(max(0., 1. - r), 1.5) * (.25 + .75 * pow(.5 + .5 * sin(g * 9. + uT * .10) * sin(g * 14. - uT * .07 + 1.), 1.6)); }
  else if (K < 4.5) { float e = fract(uT * .13 + h), y = .5 + .30 * sin(v.x * 5. + h * 9.) * sm(0., .6, v.x); a = sm(.055 * sin(v.x * 3.1416) + .004, .0, abs(v.y - y)) * sm(e * 1.6 - .75, e * 1.6 - .1, v.x) * step(v.x, e * 1.6) * sm(1.6, 1.0, e * 1.6); }
  else if (K < 5.5) a = sm(1., .10, length(p));
  else { vec2 d = abs(p) - vec2(.62, .72); float b = length(max(d, 0.)) + min(max(d.x, d.y), 0.); a = sm(.24, .02, b) * (1. - .75 * sm(.09, .04, abs(p.x))) * (1. - .75 * sm(.07, .03, abs(p.y + .08))); }
  a *= c.a * uK; if (a < .003) discard; gl_FragColor = vec4(c.rgb, a);
 #include <colorspace_fragment>
}`;
const QD = new THREE.Object3D(), V = new THREE.Vector3(), V2 = new THREE.Vector3(), V3 = new THREE.Vector3(), M1 = new THREE.Matrix4();
export const VEIL = { mist: 0, shaft: 1, glow: 2, rays: 3, wind: 4, shade: 5, pane: 6 };
// L: [kiểu, chỗ, [rộng, cao], [xoay], màu, đậm, pha]
export function veils(L, o = {}) {
  const g = new THREE.PlaneGeometry(1, 1); g.setAttribute('vc', inst(L.flatMap(a => [...lin(a[4]), a[5]]), 4)); g.setAttribute('vk', inst(L.flatMap((a, i) => [VEIL[a[0]], a[6] ?? (i * .37) % 1]), 2));
  const m = new THREE.InstancedMesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: o.add ? THREE.AdditiveBlending : THREE.NormalBlending, polygonOffset: !!o.flat, polygonOffsetFactor: -2, polygonOffsetUnits: -6, uniforms: { uT: TIME, uK: { value: o.k ?? 1 } }, vertexShader: VV, fragmentShader: VF }), L.length);
  L.forEach((a, i) => { QD.position.set(...a[1]); QD.scale.set(a[2][0], a[2][1], 1); QD.rotation.set(...(a[3] || [0, 0, 0])); QD.updateMatrix(); m.setMatrixAt(i, QD.matrix); }); m.frustumCulled = false; m.renderOrder = o.ro ?? 1; m.k = m.material.uniforms.uK; return m;
}
// đường chân trời: vài lớp đồi nhạt dần, gom một lưới. L: [z, cao, gợn, pha, màu đỉnh, màu chân]
export function ridges(L, w = 34) {
  const n = 72, P = [], K = [], I = []; L.forEach(([z, h, a, q, c, c2], l) => { const A = lin(c), B = lin(c2), b = l * (n + 1) * 3, W = w * (1 + l * .22); for (let i = 0; i <= n; i++) { const x = (i / n - .5) * 2 * W, y = h + a * (S(x * .21 + q) * .6 + S(x * .47 + q * 2.3) * .3 + S(x * .93 + q * 1.7) * .14), zz = z + x * x * .010; P.push(x, y, zz, x, y * .45, zz + .01, x, -2.5, zz + .02); K.push(...A, ...A.map((v, j) => (v + B[j]) / 2), ...B); if (i < n) for (const j of [0, 1]) { const p = b + i * 3 + j; I.push(p, p + 1, p + 3, p + 1, p + 4, p + 3); } } });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(K, 3)); g.setIndex(I); const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, fog: false, side: THREE.DoubleSide, toneMapped: false })); m.renderOrder = -5; m.raycast = () => { }; return m;
}

/* ---------- Con vật, cây cỏ, đồ vật nặn thêm ---------- */
const eye = (x, y, z, r, h) => [ball(6, 5), '#1d1a22', [x, y, z], r, null, h];
const wing = (s, c, tip, w, k, z = 0, y = .03, q = 10) => [ball(q, 4), tip ? x => Math.abs(x) > tip[0] ? tip[1] : c : c, [s * (.07 + w), y, z], [w, .022, k], [0, s * .16, 0], [1, s * .07, y, z]];
export const GEO = {
  // cò trắng: cổ vươn, chân duỗi sau
  stork: () => once('stork', () => mold([[ball(10, 7), '#ffffff', [0, 0, 0], [.12, .11, .27]], [ball(7, 5), '#ffffff', [0, .03, .30], [.045, .05, .15], [-.15, 0, 0]], [ball(8, 6), '#ffffff', [0, .06, .46], [.062, .06, .075]], [new THREE.ConeGeometry(.03, .24, 6), '#ff9d2e', [0, .055, .62], null, [PI / 2, 0, 0]], [ball(7, 4), '#ffffff', [0, .0, -.30], [.08, .03, .14]], [tube(.012, .012, .34, 4), '#e8603c', [-.03, -.03, -.46], null, [PI / 2, 0, 0]], [tube(.012, .012, .34, 4), '#e8603c', [.03, -.03, -.46], null, [PI / 2, 0, 0]], wing(1, '#ffffff', [.60, '#5a6272'], .36, .19), wing(-1, '#ffffff', [.60, '#5a6272'], .36, .19)])),
  eagle: () => once('eagle', () => mold([[ball(14, 9), '#7a4a2c', [0, 0, 0], [.17, .155, .29]], [ball(12, 9), '#fff3dc', [0, .085, .29], [.125, .12, .135]], [new THREE.ConeGeometry(.045, .13, 8), '#ffb02e', [0, .06, .45], null, [PI / 2 + .35, 0, 0]], eye(.075, .115, .38, .022), eye(-.075, .115, .38, .022), [ball(10, 5), '#fff3dc', [0, 0, -.35], [.15, .025, .15]], wing(1, '#9a633c', [.52, '#5a3826'], .36, .27, 0, .03, 16), wing(-1, '#9a633c', [.52, '#5a3826'], .36, .27, 0, .03, 16)])),
  butterfly: () => once('bfly', () => mold([[ball(6, 5), '#4a3226', [0, .004, 0], [.013, .013, .055]], ...[1, -1].flatMap(s => [[ball(12, 3), x => Math.abs(x) > .075 ? '#ffffff' : '#ffe08a', [s * .056, .004, .026], [.050, .005, .044], [0, s * -.5, 0], [1, s * .004, 0, 0]], [ball(10, 3), '#ffe9b8', [s * .044, .004, -.03], [.036, .005, .034], [0, s * .5, 0], [1, s * .004, 0, 0]]])])),
  dragonfly: () => once('dfly', () => mold([[ball(8, 5), '#e5533a', [0, 0, .030], [.026, .025, .034]], [ball(8, 5), '#ff8a3a', [0, .004, .074], [.027, .023, .022]], ...[1, -1].map(s => [ball(6, 5), '#2f7f6a', [s * .017, .012, .082], .015]), [ball(6, 6), '#e5533a', [0, .002, -.066], [.014, .014, .078]], [ball(5, 4), '#ffb03a', [0, .002, -.128], [.012, .012, .026]], ...[1, -1].flatMap(s => [.046, .008].map(z => [ball(10, 3), '#e6faff', [s * .092, .012, z], [.080, .003, .021], [0, s * (z > .02 ? -.22 : .22), 0], [1, s * .008, .012, z]]))])),
  duck: () => once('duck', () => { const h = [2, 0, .09, .10], c = (x, y, z) => y < .045 ? '#e6dfd2' : '#ffffff'; return mold([[ball(13, 8), c, [0, .055, 0], [.115, .078, .170]], [ball(8, 5), '#ffffff', [0, .115, -.165], [.045, .030, .060], [.75, 0, 0], [3, 0, .09, -.11]], [ball(9, 5), '#ddd3c2', [.095, .072, -.025], [.028, .045, .100], [-.12, 0, 0]], [ball(9, 5), '#ddd3c2', [-.095, .072, -.025], [.028, .045, .100], [-.12, 0, 0]], [ball(8, 6), '#ffffff', [0, .130, .115], [.043, .070, .046], [.30, 0, 0], h], [ball(10, 7), '#ffffff', [0, .195, .145], [.058, .054, .062], null, h], [ball(8, 5), '#ff9d2e', [0, .182, .216], [.034, .013, .044], null, h], eye(.043, .208, .184, .012, h), eye(-.043, .208, .184, .012, h)]); }),
  hen: () => once('hen', () => { const h = [2, 0, .20, .05], r = '#c9572c', d = '#8f3420'; return mold([[ball(15, 10), r, [0, .17, 0], [.105, .098, .135]], [ball(9, 6), d, [0, .235, -.13], [.030, .085, .052], [-.6, 0, 0], [3, 0, .2, -.09]], [ball(8, 5), '#5a2a22', [0, .275, -.155], [.020, .075, .037], [-.85, 0, 0], [3, 0, .2, -.09]], [ball(12, 5), d, [.088, .178, -.015], [.024, .048, .080], [-.15, 0, 0]], [ball(12, 5), d, [-.088, .178, -.015], [.024, .048, .080], [-.15, 0, 0]], [ball(10, 7), '#e0883c', [0, .27, .095], [.055, .085, .055], [.35, 0, 0], h], [ball(12, 8), '#e0883c', [0, .335, .125], [.054, .052, .054], null, h], ...[[.384, .150, .017], [.398, .122, .021], [.388, .092, .018]].map(([y, z, q]) => [ball(6, 5), '#e5262f', [0, y, z], [.011, q, q], null, h]), [ball(6, 5), '#e5262f', [0, .298, .172], [.011, .021, .012], null, h], [new THREE.ConeGeometry(.018, .046, 7), '#ffc02e', [0, .335, .190], null, [PI / 2, 0, 0], h], eye(.040, .345, .150, .010, h), eye(-.040, .345, .150, .010, h), [tube(.011, .011, .10, 6), '#ffb02e', [.04, .05, .01], null, null, [4, .04, .10, .01]], [tube(.011, .011, .10, 6), '#ffb02e', [-.04, .05, .01], null, null, [4, -.04, .10, .01]]]); }),
  chick: () => once('chick', () => { const h = [2, 0, .06, .03], y = '#ffd84a'; return mold([[ball(11, 7), y, [0, .062, 0], [.050, .047, .056]], [ball(11, 7), y, [0, .120, .034], .042, null, h], [new THREE.ConeGeometry(.011, .026, 6), '#ff8a2e', [0, .117, .082], null, [PI / 2, 0, 0], h], eye(.028, .128, .062, .008, h), eye(-.028, .128, .062, .008, h), [tube(.006, .006, .04, 4), '#ff9d2e', [.018, .014, 0], null, null, [4, .018, .04, 0]], [tube(.006, .006, .04, 4), '#ff9d2e', [-.018, .014, 0], null, null, [4, -.018, .04, 0]]]); }),
  // chó vàng ngồi trông nhà
  dog: () => once('dog', () => { const y = '#e0a052', w = '#fff1d8', h = [6, 0, .40, .02]; return mold([[ball(11, 8), y, [0, .19, -.03], [.115, .175, .125], [-.22, 0, 0]], [ball(8, 6), w, [0, .20, .055], [.07, .115, .06]], [ball(9, 6), y, [.095, .085, -.02], [.06, .075, .10]], [ball(9, 6), y, [-.095, .085, -.02], [.06, .075, .10]], [tube(.030, .034, .19, 7), y, [.050, .095, .095]], [tube(.030, .034, .19, 7), y, [-.050, .095, .095]], [ball(7, 5), w, [.050, .018, .110], [.036, .022, .046]], [ball(7, 5), w, [-.050, .018, .110], [.036, .022, .046]], [ball(12, 9), y, [0, .435, .03], [.135, .120, .120], null, h], [ball(9, 6), w, [0, .400, .125], [.066, .052, .062], null, h], [ball(6, 5), '#2a1d1a', [0, .428, .186], [.024, .018, .016], null, h], [ball(7, 5), '#b87434', [.118, .440, .0], [.030, .082, .052], [0, 0, .35], h], [ball(7, 5), '#b87434', [-.118, .440, .0], [.030, .082, .052], [0, 0, -.35], h], eye(.052, .458, .135, .017, h), eye(-.052, .458, .135, .017, h), [ball(8, 5), y, [0, .185, -.185], [.030, .095, .038], [-.5, 0, 0], [3, 0, .1, -.12]], [ball(6, 5), w, [0, .272, -.225], .034, null, [3, 0, .1, -.12]]]); }),
  // người cấy lúa đội nón, cúi xuống theo nhịp
  planter: () => once('planter', () => { const b = [2, 0, .30, 0]; return mold([[tube(.045, .038, .30, 7), '#3b3a4a', [.055, .15, 0]], [tube(.045, .038, .30, 7), '#3b3a4a', [-.055, .15, 0]], [ball(9, 7), '#8f5a36', [0, .42, 0], [.105, .155, .085], null, b], [tube(.026, .022, .24, 6), '#8f5a36', [.10, .40, .08], null, [-.7, 0, .15], b], [tube(.026, .022, .24, 6), '#8f5a36', [-.10, .40, .08], null, [-.7, 0, -.15], b], [ball(8, 6), '#f0bd92', [0, .60, .02], [.075, .08, .075], null, b], [new THREE.ConeGeometry(.21, .13, 16, 1), '#f2d792', [0, .69, .02], null, null, b]]); }),
  // diều hình thoi bốn mảnh, đuôi dài thắt nơ bay theo gió
  kite: () => once('kite', () => { const T = [0, .46, 0], B = [0, -.52, 0], l = [-.36, .10, 0], r = [.36, .10, 0], c = [0, .10, .08], R = '#e5453a', Y = '#ffcf3a', e = [5, 0, -.52, 0], G = [[tri(T, l, c), R], [tri(T, c, r), Y], [tri(B, c, l), Y], [tri(B, r, c), R], [ball(9, 6), '#fff3d9', [0, .10, .07], [.055, .055, .02]]]; for (const [a, b] of [[T, l], [T, r], [B, l], [B, r]]) G.push([tube(.012, .012, Math.hypot(a[0] - b[0], a[1] - b[1]), 5), '#b5742c', [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0], null, [0, 0, Math.atan2(b[1] - a[1], b[0] - a[0]) + PI / 2]]); G.push([new THREE.PlaneGeometry(1.5, .026, 16, 1), '#b5742c', [.75, -.52, 0], null, null, e]); for (const [x, k] of [[.36, R], [.68, Y], [1.0, R], [1.32, Y]]) G.push([tri([x, -.52, .004], [x - .11, -.45, .004], [x - .11, -.59, .004]), k, null, null, null, e], [tri([x, -.52, .004], [x + .11, -.59, .004], [x + .11, -.45, .004]), k, null, null, null, e]); return mold(G); }),
  // cờ hội ngũ sắc: năm ô vuông lồng nhau, viền tua
  flag5: () => once('flag5', () => { const n = 10, G = [], K = ['#f4c430', '#e5383b', '#2f9e57', '#fdf6e4', '#2f7fd0'], s = .74 / n, e = [5, .03, 1.72, 0], x1 = .03 + n * s, y0 = 1.72 - n * s / 2; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const r = Math.min(i, j, n - 1 - i, n - 1 - j); G.push([new THREE.PlaneGeometry(s, s), K[Math.min(4, r)], [.03 + (i + .5) * s, 1.72 + (j + .5 - n / 2) * s, 0], null, null, e]); } for (let i = 0; i < n; i++) { const y = y0 + i * s, x = .03 + i * s; G.push([tri([x1, y, 0], [x1 + s * .95, y + s / 2, 0], [x1, y + s, 0]), '#e5383b', null, null, null, e], [tri([x, y0, 0], [x + s / 2, y0 - s * .95, 0], [x + s, y0, 0]), '#e5383b', null, null, null, e]); } return mold([[tube(.020, .028, 2.50, 8), '#d9b04a', [0, 1.25, 0]], [ball(9, 7), '#e5383b', [0, 2.53, 0], .048], ...G]); }),
  // cờ giặc rách mép, cán cong
  torn: () => once('torn', () => { const n = 9, G = []; for (let i = 0; i < n; i++) for (let j = 0; j < 7; j++) { if (i > 5 + (j * 5 + 2) % 4) continue; const s = .068; G.push([new THREE.PlaneGeometry(s, s), j === 0 || j === 6 ? '#e0a23a' : '#7a2e4e', [.02 + (i + .5) * s, 1.32 + (j - 3) * s, 0], null, null, [5, .02, 1.32, 0]]); } for (const z of [.014, -.014]) G.push([new THREE.RingGeometry(.085, .135, 20, 1), '#ffcf6a', [.235, 1.32, z], null, null, [5, .02, 1.32, 0]]); return mold([[tube(.018, .024, 1.62, 6), '#5b3a2a', [0, .80, 0]], [new THREE.ConeGeometry(.035, .13, 6), '#9aa3b4', [0, 1.67, 0]], ...G]); }),
  flame: () => once('flame', () => mold([[ball(12, 9), (x, y) => y > .24 ? '#ff4a12' : y > .10 ? '#ff6a18' : '#ff8a22', [0, .15, 0], [.10, .20, .10], null, [8, 0, .02, 0]], [new THREE.ConeGeometry(.075, .24, 10, 3), '#f63a10', [0, .36, 0], null, null, [8, 0, .02, 0]], [ball(10, 8), '#ff9a1e', [0, .115, .035], [.074, .15, .078], null, [8, 0, .02, 0]], [ball(9, 7), '#ffd84a', [0, .085, .075], [.048, .095, .052], null, [8, 0, .02, 0]]])),
  // khóm cây xa: ba tán tròn
  copse: () => once('copse', () => { const c = (x, y) => y > .95 ? '#8fcf6a' : y > .5 ? '#6db85a' : '#4d9a50'; return mold([[ball(13, 6), c, [0, .72, 0], [.62, .62, .5]], [ball(10, 5), c, [.62, .48, .08], [.48, .46, .42]], [ball(10, 5), c, [-.58, .52, .05], [.5, .5, .42]]]); }),
  // chuối: tàu lá dài cong, sống lá sáng
  banana: () => once('banana', () => { const P = [], K = [], A = [], I = [], a1 = lin('#4fae43'), a2 = lin('#86d158'), a3 = lin('#c5e87a'); for (let l = 0; l < 7; l++) { const an = l * 2.399, up = 1.25 - l * .10, len = .92 + (l % 3) * .12, o = P.length / 3, n = 9; for (let i = 0; i <= n; i++) { const t = i / n, r = len * (t * .95), y = .52 + up * (t * 1.15 - t * t * (.72 + l * .10)), w = .155 * S(PI * Math.min(1, t * .94 + .06) ** .75) + .012, sx = -S(an), sz = C(an), x = C(an) * r, z = S(an) * r, f = .045 * S(PI * t); P.push(x + sx * w, y + f, z + sz * w, x, y, z, x - sx * w, y + f, z - sz * w); const m = t < .15 ? a3 : (i % 2 ? a1 : a2); K.push(...m, ...a3, ...m); A.push(.55 + .45 * t, .5 + .5 * t, .55 + .45 * t); if (i < n) { const p = o + i * 3; I.push(p, p + 1, p + 3, p + 1, p + 4, p + 3, p + 1, p + 2, p + 4, p + 2, p + 5, p + 4); } } }
    const st = tube(.062, .10, .62, 9); st.translate(0, .29, 0); const o = P.length / 3; P.push(...st.attributes.position.array); for (let i = 0; i < st.attributes.position.count; i++) { K.push(...lin('#b9cf7a')); A.push(.55 + .4 * Math.max(0, st.attributes.position.getY(i))); } for (const i of st.index.array) I.push(i + o); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(K, 3)); g.setAttribute('ao', new THREE.Float32BufferAttribute(A, 1)); g.setIndex(I); g.computeVertexNormals(); return g; }),
  leaf: () => once('leaf', () => mold([[plate(6, .19, t => .003 + .026 * S(PI * t ** .8), t => .10 * (t - .5) ** 2, .006), x => Math.abs(x) < .002 ? '#fffbe6' : '#ffffff']])),
  petal: () => once('petal', () => mold([[plate(5, .080, t => .008 + .032 * S(PI * Math.min(1, t * .80 + .06)) ** .7, t => .11 * (t - .5) ** 2 * 1.4, -.008, -.006), (x, y, z) => z < -.02 ? '#ffe9ee' : '#ffffff']])),
  // mây ở biển mây: đỉnh sáng, chân ngả tím
  billow: (q = 1) => once('billow' + q, () => { const c = (x, y) => y > .35 ? '#fffaf4' : y > 0 ? '#ffe6da' : '#e3bfd2', k = q > 1 ? [24, 13, 16, 9] : [12, 7, 8, 5]; return mold([[ball(k[0], k[1]), c, [0, 0, 0], [1, .72, .9]], [ball(k[2], k[3]), c, [.8, -.12, .2], [.62, .5, .6]], [ball(k[2], k[3]), c, [-.76, -.08, .25], [.66, .54, .62]]]); }),
  bolt: () => once('bolt', () => mold([[ribbon([[0, 0], [.34, -.95], [.02, -.86], [.52, -1.95], [.20, -1.86], [.62, -3.1]], [.20, .17, .15, .12, .10, .01]), '#ffffff'], [ribbon([[.30, -1.46], [-.10, -2.02], [.02, -2.02], [-.34, -2.62]], [.08, .06, .05, .01]), '#ffffff']])),
  spear: () => once('spear', () => mold([[tube(.014, .014, .95, 5), '#6b4630', [0, .40, 0]], [new THREE.ConeGeometry(.032, .15, 6), '#aab4c4', [0, .94, 0]], [ball(6, 4), '#c23a4b', [0, .84, 0], [.036, .045, .036]]])),
  shield: () => once('shield', () => mold([[ball(14, 6), '#6d3350', [0, 0, 0], [.24, .24, .055]], [new THREE.TorusGeometry(.235, .024, 6, 20), '#c98a34', [0, 0, 0]], [ball(8, 5), '#e0a23a', [0, 0, .05], [.07, .07, .04]]])),
  fence: () => once('fence', () => { const G = [], y = '#d8b45c', b = '#b98d3e'; for (let i = 0; i < 8; i++) G.push([tube(.022, .024, .46 + (i % 3) * .05, 6), i % 2 ? y : '#c9a24a', [i * .15 - .525, .22, 0]]); for (const h of [.16, .34]) G.push([tube(.016, .016, 1.24, 5), b, [0, h, .022], null, [0, 0, PI / 2]]); return mold(G); }),
};

/* ---------- Bộ quản lý của từng bối cảnh ---------- */
const O = new THREE.Object3D(), P0 = [0, 0], P1 = [0, 0]; O.rotation.order = 'YXZ';
export class Life {
  constructor(st, g, H = () => 0) { this.S = st; this.H = H; this.g = new THREE.Group(); this.g.name = 'life'; g.add(this.g); this.runs = []; this.list = []; this.q = st.lite ? 1 : 0; this.dk = 0; this.n = k => Math.max(1, Math.round(st.lite ? k * .5 : k)); }
  // bac: máy chậm tới bậc nào thì bỏ (1 lớp phủ trong suốt, 2 vật nhỏ, 3 còn lại, 9 giữ); fair: chỉ hiện khi trời đẹp; fair = -1: chỉ hiện khi trời giông
  add(o, bac = 9, fair = 0) { o.raycast = () => { }; o.bac = bac; o.fair = fair; o.visible = this.q < bac; this.list.push(o); this.g.add(o); return o; }
  show() { for (const o of this.list) o.visible = this.q < o.bac && !(o.fair > 0 && this.dk > .35) && !(o.fair < 0 && this.dk < .25) && !o.hid; }
  ease(q) { q += this.S.lite ? 1 : 0; if (q !== this.q) { this.q = q; this.show(); } }
  // đàn: place(i, t, o) đặt con thứ i ở thời điểm t
  herd(geo, n, o, place) {
    if (CALM && !o.fix && o.mat?.leg) o = { ...o, mat: { ...o.mat, leg: [0, 0, ...o.mat.leg.slice(2)] } }; // đứng yên thì chân cũng đứng yên
    const m = new THREE.InstancedMesh(geo, critter(o.mat), n), hs = [...(o.tint || [])], put = t => { for (let i = 0; i < n; i++) { O.position.set(0, 0, 0); O.rotation.set(0, 0, 0); O.scale.setScalar(1); place(i, t, O); O.updateMatrix(); m.setMatrixAt(i, O.matrix); } m.instanceMatrix.needsUpdate = true; }; if (hs.length) for (let i = 0; i < n; i++) m.setColorAt(i, new THREE.Color(hs[i % hs.length]));
    m.castShadow = !!o.cast && !this.S.lite; m.receiveShadow = !!o.recv; m.frustumCulled = !!o.fix; if (o.dim) (this.dims ||= new Map()).set(m.material, m.material.emissiveIntensity); put(3); if (!o.fix && !CALM) this.runs.push({ m, f: put }); return this.add(m, o.bac ?? 2, o.fair);
  }
  // vật đứng yên, vẫn cử động khớp. L: [x, y, z, xoay, cỡ, nghiêng]
  set(geo, L, o = {}) { return this.herd(geo, L.length, { ...o, fix: 1, bac: o.bac ?? 9 }, (i, t, q) => { const a = L[i]; q.position.set(a[0], a[1], a[2]); q.rotation.set(a[6] || 0, a[3] || 0, a[5] || 0); q.scale.setScalar(a[4] || 1); }); }
  // lá, cánh hoa trôi. L: [x, y, z, pha, vx, vy, vz, đời, cỡ đầu, cỡ cuối, xoay, lắc, màu]
  drift(geo, L, o = {}, bac = 2, fair = 0) { const g = geo.clone(); g.setAttribute('fa', inst(L.flatMap(a => a.slice(0, 4)), 4)); g.setAttribute('fb', inst(L.flatMap(a => a.slice(4, 8)), 4)); g.setAttribute('fc', inst(L.flatMap(a => a.slice(8, 12)), 4)); const m = new THREE.InstancedMesh(g, flow(o), L.length); M1.identity(); L.forEach((a, i) => { m.setMatrixAt(i, M1); m.setColorAt(i, new THREE.Color(a[12] || '#fff')); }); m.frustumCulled = false; return this.add(m, bac, fair); }
  // khói bếp: vệt khói mềm, mảnh
  wisp(P, o = {}) { const n = this.n(o.n || 24), f = this.S.lite ? 1.6 : 1, T = o.life || 8; return this.motes(P.flatMap(([x, y, z], i) => Array.from({ length: n }, (_, k) => { const h = (k * .618 + i * .37) % 1, d = (o.dx ?? .13); return [[x, y, z], [d * (.8 + h * .4), (o.h || 2.2) / T, 0], T, (k / n + i * .31) % 1, (o.s0 ?? .17) * f, (o.s1 ?? .56) * f * (.72 + h * .56), o.wob ?? .07, .9, o.k ?? 0, 0, o.c || '#ffffff', o.a ?? .32, o.c2]; })), { ro: 2 }, 3, o.fair ?? 1); }
  leaves(n, b, cs, R, geo = GEO.leaf(), o = {}) { return CALM ? null : this.drift(geo, Array.from({ length: this.n(n) }, () => { const v = -.30 - R() * .22; return [b[0] + (R() - .5) * 2 * b[3], b[1], b[2] + (R() - .5) * 2 * b[5], R(), .16 + R() * .16, v, (R() - .5) * .1, (b[4] || b[1]) / -v, .65 + R() * .6, .65 + R() * .6, 1.2 + R() * 2.4, .16 + R() * .16, cs[R() * cs.length | 0]]; }), { side: 1, rim: .2 }, 2, o.fair); }
  motes(L, o = {}, bac = 2, fair = 0) { return this.add(motes(this.S, L, o), bac, fair); }
  veil(L, o = {}, bac = 1, fair = 0) { const m = this.add(veils(L, o), bac, fair); m.light = o.light; return m; }
  // bóng mềm sát chân: vật đứng yên đặt sẵn, nhân vật trong cảnh tính theo chỗ đang đứng. L: [x, z, rộng, sâu, xoay]
  shade(L, c = '#1d3a22', a = .42) {
    const N = 9, H = this.H, st = this.S, m = veils([...Array.from({ length: N }, () => ['shade', [0, -9, 0], [.01, .01], null, c, a * .85]), ...L.map(() => ['shade', [0, 0, 0], [1, 1], null, c, a])], { flat: 1, ro: 0 });
    const lay = (i, x, z, w, d, r, y) => { const e = .12, sx = (H(x + e, z) - H(x - e, z)) / (2 * e), sz = (H(x, z + e) - H(x, z - e)) / (2 * e); M1.makeBasis(V.set(w * C(r), w * (sx * C(r) - sz * S(r)), -w * S(r)), V2.set(d * S(r), d * (sx * S(r) + sz * C(r)), d * C(r)), V3.set(-sx, 1, -sz)); M1.setPosition(x, y + .012, z); m.setMatrixAt(i, M1); };
    L.forEach((q, i) => lay(N + i, q[0], q[1], q[2], q[3], q[4] || 0, H(q[0], q[1]))); this.runs.push({ m, f: () => { let i = 0; for (const id in st.actors) { const k = st.actors[id]; if (i >= N) break; if (k.parent !== st.scene || !k.visible) continue; const p = k.position, y = H(p.x, p.z), up = p.y - y, s = k.scale.x * Math.max(0, 1 - up * 1.1); if (s < .08) continue; k.mouthAt ? lay(i++, p.x, p.z, .78 * s, 1.5 * s, k.rotation.y, y) : lay(i++, p.x, p.z, .74 * s, .62 * s, k.rotation.y, y); } for (; i < N; i++) { M1.makeScale(0, 0, 0); m.setMatrixAt(i, M1); } m.instanceMatrix.needsUpdate = true; } }); return this.add(m, 9);
  }
  tick(t) { for (let i = 0; i < this.runs.length; i++) if (this.runs[i].m.visible) this.runs[i].f(t); }
  // trời giông: chim bướm đi trốn, sương nhạt, mây sầm lại; f: ánh chớp
  storm(k, f = 0) { this.fl = f; for (const b of this.bolts || []) { const h = f < (b === this.bolts[0] ? .45 : .20) || k < .5; if (b.hid !== +h) { b.hid = +h; this.show(); } } if (k === this.dk) return; this.dk = k; this.show(); for (const o of this.list) if (o.light) o.k.value = 1 - .78 * k; else if (o.dusk) o.material.color.setScalar(1 - .55 * k); else if (o.fair < 0 && o.k) o.k.value = Math.min(1, Math.max(0, (k - .25) / .6)); this.dims?.forEach((e, m) => { m.color.setScalar(1 - .5 * k); m.emissiveIntensity = e * (1 - .8 * k); }); for (const c of this.cl?.items || []) for (const m of c.children) m.material.color.setScalar(1 - .58 * k), m.material.emissiveIntensity = .28 * (1 - k * .75); }
}
// đi theo đường cong: f(t, ra) cho [x, z]; tự quay mặt theo hướng đi
export const along = (o, f, t, e = .08) => { f(t, P0); f(t + e, P1); o.position.x = P0[0]; o.position.z = P0[1]; o.rotation.y = Math.atan2(P1[0] - P0[0], P1[1] - P0[1]); };
// đàn cò bay ngang trời theo hình chữ V. o: { n, x: nửa đường bay, y, z, v, at, dir, s }
export const flock = (L, F) => { if (L.S.lite) F = [{ ...F[0], n: 3 }]; const n = F.reduce((a, f) => a + f.n, 0), of = []; F.forEach(f => { for (let k = 0; k < f.n; k++) of.push({ f, k }); }); return CALM ? null : L.herd(GEO.stork(), n, { mat: { wing: [5.2, .62, .16, 1.5], leg: [0, 0, .55, 0], rim: .5, lit: ['#ffffff', .22] }, bac: 3, fair: 1 }, (i, t, o) => { const f = of[i].f, k = of[i].k, d = f.dir || 1, w = f.x * 2 + 7, r = (k + 1 >> 1), s = k % 2 ? 1 : -1, u = (((t * f.v + f.at) % w) + w) % w - f.x - 2, sl = f.sl ?? .22; o.position.set(d * (u - r * 1.9 - (s > 0 ? .5 : 0)), f.y + S(t * .5 + k) * .10 + r * (s > 0 ? .62 : -.10) + S(u * .25) * .3, f.z + sl * (u - r) + s * r * 1.1); o.rotation.y = Math.atan2(d, sl); o.rotation.z = -d * .42 + S(t * .7 + k * 2) * .10; o.scale.setScalar(f.s || 1); }); };
