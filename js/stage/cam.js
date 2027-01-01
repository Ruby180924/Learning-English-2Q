// Cầm đồ cho thật: món đồ nằm đúng tầm tay trước bụng và luôn đứng thẳng, hai bàn tay tự tìm tới mép món đồ (giải khớp vai, khuỷu theo chỗ đặt tay)
import * as THREE from '../vendor/three.module.min.js';
const V = () => new THREE.Vector3(), { sin: S, cos: C, PI, max, min, hypot } = Math;
// kieu 2: hai tay bưng · doi: mỗi tay một món · treo: xách quai, món đồ buông thẳng xuống · ngang: nằm ngang trên hai lòng bàn tay
// r: bán kính món đồ ở chỗ đặt tay · h: chỗ đặt tay cao bao nhiêu so với đáy · k: cỡ · day: đáy món đồ nằm dưới gốc bao nhiêu · nghieng: ngả về phía mặt khi ăn
export const GRIP = {
  batdat: { kieu: 2, r: .092, h: .052, k: 1.16 }, bowl: { kieu: 2, r: .078, h: .046, k: 1.22 }, noicom: { kieu: 2, r: .150, h: .115, k: .66 }, nong: { kieu: 2, r: .225, h: .045, k: .96 },
  bong: { kieu: 2, r: .130, h: .105, k: .92 }, cake: { kieu: 2, r: .122, h: .060, k: 1.05 }, soil: { kieu: 2, r: .225, h: .11, k: .80 }, thung: { kieu: 2, r: .225, h: .11, k: .82 },
  tangda: { kieu: 2, r: .165, h: -.035, k: .90, day: .125 }, khomvang: { kieu: 2, r: .105, h: .10, k: .86, day: -.04 }, vonuoc: { kieu: 2, r: .150, h: .115, k: .72 }, khuonnho: { kieu: 2, r: .125, h: .0, k: .95, day: .045 },
  miengbanh: { kieu: 2, r: .062, h: -.012, k: 1.15, day: .055 }, miengan: { kieu: 2, r: .078, h: -.118, k: 1.05, day: .160, z: .02, lat: 1 }, miengdua: { kieu: 2, r: .078, h: -.118, k: 1.12, day: .160, z: .02, lat: 1 },
  haibat: { kieu: 'doi', r: .078, k: 1.18 }, gong: { kieu: 'treo', k: 1.0, quai: .212 }, la: { kieu: 'ngang', k: 1, tam: .18, w: .085 },
};
const DUA = /^(give|cuinhan|donlay|ngoidua|nangtay|quynang)$/, AN = /^(eat|ngoian|ngoicandua)$/, MOT = /^(wave|point|up|think|reach|shh|chi|vay|ngoigo|ngoithia|rideVay)/, ROT = /^(rotnuoc)$/, APLA = /^apla$/;
const p = V(), t = V(), e = V(), d = V(), pl = V(), a1 = V(), a2 = V(), m = new THREE.Matrix4(), mi = new THREE.Matrix4(), q1 = new THREE.Quaternion(), q2 = new THREE.Quaternion(), qi = new THREE.Quaternion(), g = V(), hd = V();
// đưa bàn tay tới điểm T (toạ độ trong khớp thân); s = 1 tay trái, -1 tay phải; w: theo bao nhiêu phần
function voi(a, s, T, w) {
  const n = s > 0 ? 'L' : 'R', B = a.bone, b1 = B['arm1' + n], b2 = B['arm2' + n], R1 = a.rest['arm1' + n], U = a.rest['arm2' + n], H = a.slots['hand' + n].position, l1 = U.length(), l2 = H.length();
  d.copy(T).sub(R1); let D = d.length(); d.divideScalar(D || 1); D = min((l1 + l2) * .992, max(Math.abs(l1 - l2) + .02, D)); const x = (l1 * l1 - l2 * l2 + D * D) / (2 * D), y = Math.sqrt(max(0, l1 * l1 - x * x));
  pl.set(s * .85, -.62, -.18); pl.addScaledVector(d, -pl.dot(d)).normalize(); e.copy(d).multiplyScalar(x).addScaledVector(pl, y); // khuỷu chìa ra ngoài và xuống dưới
  q1.setFromUnitVectors(a1.copy(U).divideScalar(l1), a2.copy(e).normalize()); a2.copy(d).multiplyScalar(D).sub(e).applyQuaternion(qi.copy(q1).invert()).normalize(); q2.setFromUnitVectors(a1.copy(H).divideScalar(l2), a2);
  if (w < 1) { b1.quaternion.slerp(q1, w); b2.quaternion.slerp(q2, w); } else { b1.quaternion.copy(q1); b2.quaternion.copy(q2); }
}
const tam = a => a.rest.arm2L.length() + a.slots.handL.position.length(); // sải tay
// chỗ đặt tay trên vành món đồ: càng to thì tay càng phải đặt gần về phía thân mình
function vanh(a, s, r, cao, tam0, out) { const R1 = a.rest['arm1' + (s > 0 ? 'L' : 'R')], L = tam(a) * .97, tt = r + .018; for (let f = 0; f <= 1.35; f += .09) { out.set(s * tt * C(f), cao, tam0 - tt * S(f)); if (hypot(out.x - R1.x, out.y - R1.y, out.z - R1.z) <= L) break; } return out; }
// gọi sau khi đã đặt xong các khớp của khung hình này
export function giu(a, dt) {
  const G = a.giuDo, N = a.ngoai; if (!G && !N) return; a.rig.updateMatrix(); a.bone.hips.updateMatrix(); a.bone.spine.updateMatrix(); m.copy(a.rig.matrix).multiply(a.bone.hips.matrix).multiply(a.bone.spine.matrix); mi.copy(m).invert(); // m: khớp thân trong toạ độ nhân vật
  if (!G) return ngoai(a, N, dt);
  const c = G.c, act = a.act, L = tam(a), Y = a.rest.arm1L.y, k = c.k, r = (c.r || 0) * k, H = a.bone.head; G.w = dt > .05 || !G.co ? 1 : min(1, (G.w || 0) + dt * 7); G.co = 1;
  const doi = (y, z, n, x = 0) => { const v = G.v ||= [y, z, n, x], f = dt > .05 || !G.bat ? 1 : min(1, dt * 9); v[0] += (y - v[0]) * f; v[1] += (z - v[1]) * f; v[2] += (n - v[2]) * f; v[3] += (x - v[3]) * f; G.bat = 1; return v; }; // đổi thế cầm thì trượt êm
  const nhun = S(a.t * 2) * .004;
  if (c.kieu === 'treo') { const s = a.slots.handL; for (const b of ['arm1L', 'arm2L']) a.bone[b].updateMatrix(); p.copy(s.position).applyMatrix4(a.bone.arm2L.matrix).applyMatrix4(a.bone.arm1L.matrix).applyMatrix4(m); G.o.position.set(p.x, p.y - c.quai * k, p.z + .01); G.o.rotation.set(S(a.t * 7) * .10, 0, S(a.t * 5.3) * .12); return; }
  if (c.kieu === 'doi') { const an = AN.test(act), v = doi(Y - L * (an ? .02 : .30), L * (an ? .80 : .66), 0); for (const s of [1, -1]) { t.set(s * (a.rest.arm1L.x + .075), v[0] + nhun * s, v[1]); voi(a, s, t, G.w); g.copy(t).applyMatrix4(m); const o = G.o.children[s > 0 ? 0 : 1]; o.position.set(g.x, g.y + .018, g.z + .012); } return; }
  if (c.kieu === 'ngang') {
    if (APLA.test(act)) { H.updateMatrix(); g.copy(a.slots.head.position).add(d.set(-.150, -.262, .262)).applyMatrix4(H.matrix); G.o.position.copy(p.copy(g).applyMatrix4(m)); G.o.rotation.set(.10, -.55, .42); for (const s of [1, -1]) { t.copy(g); t.x += s > 0 ? .045 : -.012; t.y += s > 0 ? .045 : .01; t.z += s > 0 ? .020 : -.012; voi(a, s, t, G.w); } return; }
    const dua = DUA.test(act), v = doi(Y - L * (dua ? .22 : .42), L * (dua ? .80 : .62), 0); g.set(0, v[0] + nhun, v[1]); G.o.position.copy(p.copy(g).applyMatrix4(m)); G.o.rotation.set(-PI / 2 + .12, 0, PI / 2, 'ZXY'); G.o.rotation.set(0, 0, 0); G.o.quaternion.setFromEuler(E0.set(-1.25, 0, 1.45)); d.set(0, c.tam * k, 0).applyQuaternion(G.o.quaternion); G.o.position.sub(d); G.o.position.y += .030; for (const s of [1, -1]) { t.set(s * c.w, g.y, g.z); voi(a, s, t, G.w); } return;
  }
  // hai tay bưng
  const an = AN.test(act), dua = DUA.test(act), rot = ROT.test(act), mot = MOT.test(act) && r < .15; let y, z, n = 0, x = 0; const dy = (c.day || 0) * k, tren = (c.h || 0) * k;
  if (an) { H.updateMatrix(); hd.copy(a.slots.head.position).applyMatrix4(H.matrix); const mi0 = hd.y - .105, be = S(a.at * 7) * .012; if (c.lat) { y = mi0 + .005 + be; z = hd.z + .285 + r * .25; n = -.50; } else { y = mi0 - .050 - (c.cao || .10) * k + be; z = hd.z + .235 + r * .75; n = -.42; } }
  else if (rot) { y = Y - L * .18 - tren; z = L * .55 + r * .6; n = .95; }
  else { y = Y - L * (dua ? .10 : .46) - tren + nhun; z = (dua ? L * .88 : a.rest.arm1L.x * .72 + .012) + r * (dua ? .45 : 1); if (c.lat) y += .05; if (mot) { x = -a.rest.arm1L.x * .9; } }
  const v = doi(y, z, n, x); g.set(v[3], v[0], v[1]); G.o.position.copy(p.copy(g).applyMatrix4(m)); G.o.rotation.set(v[2], 0, 0);
  for (const s of mot ? [-1] : [1, -1]) { // chỗ đặt tay tính theo món đồ đang ngả
    vanh(a, s, r, g.y + tren, g.z, t); t.x += v[3]; if (mot) t.set(v[3] - r * .55, g.y - dy - .012, g.z - r * .2); else if (v[2]) { const yy = t.y - g.y, zz = t.z - g.z; t.y = g.y + yy * C(v[2]) - zz * S(v[2]); t.z = g.z + yy * S(v[2]) + zz * C(v[2]); } voi(a, s, t, G.w); }
}
const E0 = new THREE.Euler();
// món đồ do bối cảnh tự đặt (N.p: tâm chỗ đặt tay trong thế giới, N.r: nửa bề ngang, N.mot: chỉ một tay): kéo bàn tay tới sát hai bên
function ngoai(a, N, dt) { if (N.n-- <= 0) { a.ngoai = a.goc = null; return; } a.goc = goc(a, a.goc || [V(), V()]); N.w = dt > .05 ? 1 : min(1, (N.w ?? 0) + dt * 8); g.copy(N.p); a.worldToLocal(g); g.applyMatrix4(mi); const r = N.r / a.scale.x; for (const s of N.mot ? [N.mot] : [1, -1]) voi(a, s, N.mot ? t.copy(g) : N.duoi ? t.set(g.x + s * r, g.y, g.z) : vanh(a, s, r, g.y, g.z, t).setX(t.x + g.x), N.w); }
// hai bàn tay khi chưa kéo về phía món đồ (toạ độ nhân vật): món đồ bám theo chỗ này thì không trôi dần ra xa
const goc = (a, o) => { for (let i = 0; i < 2; i++) { const n = i ? 'R' : 'L', b1 = a.bone['arm1' + n], b2 = a.bone['arm2' + n]; b1.updateMatrix(); b2.updateMatrix(); o[i].copy(a.slots['hand' + n].position).applyMatrix4(b2.matrix).applyMatrix4(b1.matrix).applyMatrix4(m); } return o; };
const A1 = V(), A2 = V();
// đặt vật v giữa hai bàn tay của a: nhích ra trước len, lên cao; r: nửa bề ngang chỗ đặt tay (có r thì hai tay tự áp vào món đồ), tay: chỗ đặt tay cao hơn gốc vật bao nhiêu
export function giuaTay(a, v, len = .10, cao = 0, r = 0, tay = 0) {
  a.updateMatrixWorld(true); if (a.goc) { a.localToWorld(A1.copy(a.goc[0])); a.localToWorld(A2.copy(a.goc[1])); } else { a.slots.handL.getWorldPosition(A1); a.slots.handR.getWorldPosition(A2); }
  const y = a.rotation.y; v.position.set((A1.x + A2.x) / 2 + S(y) * len, (A1.y + A2.y) / 2 + cao, (A1.z + A2.z) / 2 + C(y) * len); v.rotation.y = y; if (r) { const N = a.ngoai ||= { p: V() }; N.p.copy(v.position); N.p.y += tay; N.r = r; N.n = 2; }
}
