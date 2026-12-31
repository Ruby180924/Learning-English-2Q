// Đọc lưới đã nặn (models/*.json, phần lưới là chuỗi base64)
import * as THREE from '../vendor/three.module.min.js';
import { NAN } from './them.js';
const memo = {};
export const TIME = { value: 0 };
// gió chung: x, z = chỗ vật vừa phóng qua; y = nó rẽ cỏ mạnh tới đâu; w = giông (0 đến 1)
export const WIND = { value: new THREE.Vector4() };
export const BASE = new URL('../../models/', import.meta.url).href;
export function loadPack(name) {
  return memo[name] ||= fetch(BASE + name + '.json').then(r => r.json()).then(j => {
    const s = atob(j.b64), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); delete j.b64;
    j.geo = {}; for (const k in j.parts) j.geo[k] = geom(j.parts[k], u.buffer); if (name === 'props') { j.geo['grass.a'] = blades([[0, .012, .13], [.018, -.01, .10], [-.02, 0, .11], [.004, -.022, .09]].map(([x, z, h]) => [[x, 0, z], [x * 1.5, h * .6, z * 1.5], [x * 2.9, h, z * 2.9], .0165])); j.geo['riceplant.a'] = blades([0, 1, 2, 3, 4, 5, 6].map(i => { const a = i * .8976, c = Math.cos(a), n = Math.sin(a); return [[.012 * c, 0, .012 * n], [.05 * c, .17, .05 * n], [.115 * c, .18 + .05 * (i % 2), .115 * n], .0135]; })); } return j;
  }).catch(e => { delete memo[name]; throw e; }); // rớt mạng một lần thì lần sau tải lại
}
// Cỏ, lúa: mỗi lá 15 tam giác, dựng thẳng bằng công thức cho nhẹ máy (một cảnh có hàng trăm khóm)
function blades(L) {
  const P = [], N = [], A = [], I = [];
  for (const [a, b, c, w] of L) {
    const o = P.length / 3;
    for (let k = 0; k <= 3; k++) { const t = k / 3, q = i => a[i] * (1 - t) ** 2 + 2 * b[i] * t * (1 - t) + c[i] * t * t, r = w * (1 - t ** 1.6 * .97); for (let j = 0; j < (k < 3 ? 3 : 1); j++) { const g = j * 2.0944 + a[0] * 90, x = Math.cos(g), z = Math.sin(g); P.push(q(0) + (k < 3 ? x * r : 0), q(1), q(2) + (k < 3 ? z * r : 0)); const n = Math.hypot(x, .55, z); N.push(k < 3 ? x / n : 0, k < 3 ? .55 / n : 1, k < 3 ? z / n : 0); A.push(.45 + .55 * t ** .7); } }
    for (let k = 0; k < 3; k++) for (let j = 0; j < 3; j++) { const p = o + k * 3 + j, q = o + k * 3 + (j + 1) % 3; if (k < 2) I.push(p, p + 3, q, q, p + 3, q + 3); else I.push(p, o + 9, q); }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('ao', new THREE.Float32BufferAttribute(A, 1)); g.setIndex(I); return g;
}
function geom(d, b) {
  const g = new THREE.BufferGeometry(), src = new Uint16Array(b, d.p, d.n * 3), pos = new Float32Array(d.n * 3);
  for (let i = 0; i < src.length; i++) pos[i] = d.lo[i % 3] + src[i] * d.sc[i % 3];
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(new Int8Array(b, d.q, d.n * 3), 3, true)); g.setAttribute('ao', new THREE.BufferAttribute(new Uint8Array(b, d.a, d.n), 1, true));
  if (d.uv != null) g.setAttribute('uv', new THREE.BufferAttribute(new Uint16Array(b, d.uv, d.n * 2), 2, true));
  if (d.si != null) { g.setAttribute('skinIndex', new THREE.BufferAttribute(new Uint8Array(b, d.si, d.n * 4), 4)); g.setAttribute('skinWeight', new THREE.BufferAttribute(new Uint8Array(b, d.sw, d.n * 4), 4, true)); }
  g.setIndex(new THREE.BufferAttribute(new Uint16Array(b, d.i, d.t * 3), 1)); return g;
}
// Chất liệu đất nặn: bóng kẽ ngả màu ấm, viền sáng mềm quanh khối
const KIND = { clay: [.62, 0, .5], skin: [.55, 0, .75], cloth: [.86, 0, .55], hair: [.42, 0, .7], gloss: [.22, 0, .5], iron: [.34, .82, .4], bronze: [.36, .8, .5], gold: [.28, .85, .5], leaf: [.7, 0, .6], glow: [.5, 0, .2] };
export function clay(color, kind = 'clay', o = {}) {
  const [r, m, rim] = KIND[kind] || KIND.clay;
  const mat = new THREE.MeshStandardMaterial({ color, roughness: o.rough ?? r, metalness: o.metal ?? m, envMapIntensity: m ? 1.25 : .5, ...(o.vc ? { vertexColors: true } : {}), ...(o.map ? { map: o.map } : {}), ...(o.side ? { side: o.side } : {}) });
  if (kind === 'glow') { mat.emissive = new THREE.Color(color); mat.emissiveIntensity = o.glow ?? .5; }
  mat.userData.u = { uRim: { value: o.rim ?? rim }, uCheek: { value: o.cheek ?? 0 }, uR: { value: o.r ?? 1 }, uWob: { value: kind === 'leaf' ? (o.wob ?? 1) : 0 }, uWave: { value: o.wave ?? 0 }, uT: TIME, uWind: WIND };
  mat.onBeforeCompile = s => {
    Object.assign(s.uniforms, mat.userData.u);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute float ao; varying float vAo; varying vec3 vObj; varying float vWv; uniform float uWob, uT, uWave; uniform vec4 uWind;').replace('#include <begin_vertex>', `#include <begin_vertex>
      vAo = ao; vObj = position; vWv = 0.;
      if (uWob > 0.) { vec3 w0 = vec3(0.);
        #ifdef USE_INSTANCING
          w0 = instanceMatrix[3].xyz;
        #endif
        float h = max(position.y, 0.), gl = 1. + uWind.w * 2.2, gs = sin(uT * 1.15 - w0.x * .8 + w0.z * .45); gs *= gs * gs; transformed.x += (sin(uT * 1.7 + w0.x * 1.3 + position.z * 2.) * .022 * gl + sin(uT * (3.1 + uWind.w * 5.) + position.x * 6. + w0.z) * .006 * gl + max(gs, 0.) * .016 + uWind.w * .05) * h * uWob; transformed.z += sin(uT * 1.3 + w0.z * 1.7 + position.x * 2.) * .014 * h * uWob;
        if (uWave > 0.) { float wv = sin(uT * 1.5 - w0.x * 1.25 + w0.z * .7 + sin(w0.z * 1.9) * .5); vWv = wv * .5 + .5; transformed.x += (wv * .5 + .3) * h * uWave; }
        if (uWind.y > 0.) { vec2 d = w0.xz + transformed.xz - uWind.xz; transformed.xz += normalize(d + .001) * uWind.y * exp(-dot(d, d) * 1.6) * min(h, .3) * 1.5; } }`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vAo, vWv; varying vec3 vObj; uniform float uRim, uCheek, uR;')
      .replace('#include <color_fragment>', `#include <color_fragment>
        if (uCheek > 0.) { vec3 c = vec3(abs(vObj.x) - .150 * uR, vObj.y + .088 * uR, (vObj.z - .19 * uR) * .5); float b = exp(-dot(c, c) / (.0021 * uR * uR)); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(1., .36, .33), b * uCheek); }`)
      .replace('#include <opaque_fragment>', `
        vec3 tint = mix(diffuse * diffuse, vec3(dot(diffuse, vec3(.33))), .15); outgoingLight *= mix(tint * .75 + .18, vec3(1.), smoothstep(.15, 1., vAo));
        float fr = pow(1. - clamp(dot(normalize(vNormal), normalize(vViewPosition)), 0., 1.), 2.6); outgoingLight += fr * uRim * (diffuseColor.rgb * .55 + .12) * (.55 + .45 * normalize(vNormal).y); outgoingLight *= 1. + vWv * vWv * .30;
        #include <opaque_fragment>`);
  };
  mat.customProgramCacheKey = () => 'clay'; return mat;
}
export function part(pack, key, color, kind) { const d = pack.parts[key], m = new THREE.Mesh(pack.geo[key], clay(color || d.c, kind || d.m)); m.castShadow = m.receiveShadow = true; return m; }

// Đồ vật lấy từ gói props: gom mọi mảnh cùng tên
export const props = () => loadPack('props').then(j => { if (!j.them) { j.them = 1; for (const f of NAN) f(j); } return j; }); // NAN: đồ vật nặn riêng của từng tập
export function prop(pk, name, o = {}) { const g = new THREE.Group(); g.name = name; for (const k in pk.parts) if (k.startsWith(name + '.')) { const d = pk.parts[k], m = new THREE.Mesh(pk.geo[k], clay(o.colors?.[k.split('.')[1]] || d.c, d.m, o)); m.castShadow = o.cast !== false; m.receiveShadow = true; m.name = k; g.add(m); } if (o.s) g.scale.setScalar(o.s); if (o.p) g.position.set(...o.p); if (o.r) g.rotation.y = o.r; return g; }
const _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _e = new THREE.Euler(), _s = new THREE.Vector3(), _p = new THREE.Vector3(), _c = new THREE.Color();
// list: [x, y, z, xoay, cỡ, đậm nhạt]
export function scatter(pk, name, list, o = {}) {
  const g = new THREE.Group(); for (const k in pk.parts) if (k.startsWith(name + '.')) {
    const d = pk.parts[k], m = new THREE.InstancedMesh(pk.geo[k], clay('#ffffff', d.m, o), list.length), base = new THREE.Color(o.colors?.[k.split('.')[1]] || d.c);
    list.forEach((a, i) => { _m.compose(_p.set(a[0], a[1], a[2]), _q.setFromEuler(_e.set(a[6] || 0, a[3] || 0, a[7] || 0)), _s.setScalar(a[4] || 1)); m.setMatrixAt(i, _m); const v = a[5] ?? 0; m.setColorAt(i, _c.copy(base).offsetHSL(v * .02, 0, v * .06)); });
    m.castShadow = o.cast !== false; m.receiveShadow = true; m.frustumCulled = false; g.add(m);
  } return g;
}
export function withAO(g, fn) { const p = g.attributes.position, a = new Float32Array(p.count); for (let i = 0; i < p.count; i++) a[i] = fn ? fn(p.getX(i), p.getY(i), p.getZ(i)) : 1; g.setAttribute('ao', new THREE.BufferAttribute(a, 1)); return g; }
