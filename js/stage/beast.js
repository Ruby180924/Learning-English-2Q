// Ngựa sắt, trâu: bốn chân, xương riêng
import * as THREE from '../vendor/three.module.min.js';
import { loadPack, clay } from './pack.js';
import { eyeTex, setEyes } from './face.js';
const PARENT = { rump: 'body', chest: 'body', neck: 'chest', head: 'neck', tail: 'rump', F1L: 'chest', F1R: 'chest', B1L: 'rump', B1R: 'rump', F2L: 'F1L', F2R: 'F1R', B2L: 'B1L', B2R: 'B1R' }, S = Math.sin, C = Math.cos;
export class Beast extends THREE.Group {
  static async load(name, opt = {}) { const b = new Beast(); await b._init(name, opt); return b; }
  async _init(name, opt) {
    const p = this.pack = await loadPack(name), B = p.bones, bone = this.bone = {}, list = []; this.name = opt.id || name;
    for (const k in B) { bone[k] = new THREE.Bone(); list.push(bone[k]); }
    for (const k in B) { const a = B[k][0], q = PARENT[k] ? B[PARENT[k]][0] : [0, 0, 0]; bone[k].position.set(a[0] - q[0], a[1] - q[1], a[2] - q[2]); if (PARENT[k]) bone[PARENT[k]].add(bone[k]); }
    this.rig = new THREE.Group(); this.add(this.rig); this.rig.add(bone.body); this.rig.updateMatrixWorld(true); this.skel = new THREE.Skeleton(list, list.map(b => new THREE.Matrix4().copy(b.matrixWorld).invert())); this.mats = {};
    for (const k in p.parts) {
      const d = p.parts[k]; let m; if (k === 'eyes') { const t = this.eyesT = eyeTex(p.eyes); setEyes(t, 'open'); const mt = new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: .3, polygonOffset: true, polygonOffsetFactor: -2, depthWrite: false }); if (p.eyes === 'fire') { mt.emissiveMap = t; mt.emissive.set('#fff'); mt.emissiveIntensity = .55; } m = new THREE.Mesh(p.geo[k], mt); m.renderOrder = 2; }
      else { const mat = this.mats[k] = clay(opt.colors?.[k] || d.c, d.m); m = d.si != null ? new THREE.SkinnedMesh(p.geo[k], mat) : new THREE.Mesh(p.geo[k], mat); if (m.isSkinnedMesh) { m.bind(this.skel, new THREE.Matrix4()); m.frustumCulled = false; } m.castShadow = m.receiveShadow = true; }
      if (d.si != null) this.rig.add(m); else { const o = B[d.bone][0]; m.position.set(-o[0], -o[1], -o[2]); bone[d.bone].add(m); }
    }
    this.seat = new THREE.Group(); this.seat.position.set(p.seat[0] - B.body[0][0], p.seat[1] - B.body[0][1], p.seat[2] - B.body[0][2]); bone.body.add(this.seat); this.mouthAt = new THREE.Group(); const hd = B.head[0]; this.mouthAt.position.set(0, .0 - (name === 'horse' ? .055 : .10), .30); bone.head.add(this.mouthAt);
    this.t = opt.seed ?? Math.random() * 9; this.act = 'idle'; this.w = {}; if (opt.scale) this.scale.setScalar(opt.scale); this.update(0);
  }
  action(n, o = {}) { this.act = n; if (o.restart || n !== this._pa) this.at = 0; this._pa = n; return this; }
  face(e) { if (e && this.eyesT) this.mood = e; return this; }
  update(dt) {
    this.t += dt; this.at = (this.at || 0) + dt; const t = this.t, b = this.bone, W = this.w, go = n => { W[n] = (W[n] || 0) + ((this.act === n ? 1 : 0) - (W[n] || 0)) * Math.min(1, dt * 6 || 1); return W[n]; };
    const i = go('idle') + go('graze'), g = go('gallop'), w = go('walk'), r = go('rear'), gz = W.graze || 0, p = t * 13.5, q = t * 6; const leg = (n, ph, wp) => { b[n + '1' + 'L'.slice(0, 0)]; }; const L = (k, ph, wp, back) => { const a = S(p + ph), v = S(q + wp); b[k[0] + '1' + k[1]].rotation.x = g * a * .85 + w * v * .42 + (back ? r * .25 : -r * (1.15 + S(t * 7 + ph) * .3)); b[k[0] + '2' + k[1]].rotation.x = g * Math.max(0, S(p + ph - 1.2)) * 1.25 + w * Math.max(0, S(q + wp - 1.1)) * .6 + (back ? 0 : r * 1.3); };
    L('FL', 0, 0); L('FR', .7, Math.PI); L('BL', 2.9, Math.PI * .5, 1); L('BR', 3.6, Math.PI * 1.5, 1);
    b.body.rotation.x = g * S(p + 1.4) * .1 - r * .55; b.body.position.y = this.pack.bones.body[0][1] + g * (Math.abs(S(p * .5 + .4)) * .09) + S(t * 1.8) * .004 * i + r * .16; b.neck.rotation.x = g * (S(p + .5) * .14 + .1) + i * S(t * 1.3) * .05 + gz * .85 + r * .2; b.head.rotation.x = g * S(p + .2) * .1 + i * S(t * 1.3 + 1) * .06 + gz * .35 + r * .2; b.head.rotation.y = i * S(t * .6) * .12; b.tail.rotation.set(g * .5 + S(t * 3) * .1, 0, S(t * 2.2) * .28); b.chest.rotation.x = g * S(p) * .06; b.rump.rotation.x = -g * S(p + .8) * .1;
    if (this.eyesT) { const bl = (t % 4.3) < .12; const e = bl ? 'shut' : this.mood || 'open'; if (e !== this._e) setEyes(this.eyesT, this._e = e); }
  }
}
