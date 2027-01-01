// Nhân vật chibi: da liền khối, xương, nét mặt, cử động bằng công thức (không cần tệp hoạt ảnh)
import * as THREE from '../vendor/three.module.min.js';
import { loadPack, clay } from './pack.js';
import { eyeTex, mouthTex, setEyes, setMouth } from './face.js';
import { ACTIONS } from './actions.js';
import { GRIP, giu } from './cam.js';
const PARENT = { spine: 'hips', head: 'spine', arm1L: 'spine', arm1R: 'spine', arm2L: 'arm1L', arm2R: 'arm1R', leg1L: 'hips', leg1R: 'hips', leg2L: 'leg1L', leg2R: 'leg1R' };
const V = new THREE.Vector3();
export class Chibi extends THREE.Group {
  static async load(name, opt = {}) { const c = new Chibi(); await c._init(name, opt); return c; }
  async _init(name, opt) {
    const p = this.pack = await loadPack(name); this.name = opt.id || name; this.kind = opt.eyes || p.eyes || 'boy';
    const B = p.bones, bone = this.bone = {}, list = []; this.rest = {};
    for (const k in B) { const b = bone[k] = new THREE.Bone(); b.name = k; list.push(b); }
    for (const k in B) { const a = B[k][0], q = PARENT[k] ? B[PARENT[k]][0] : [0, 0, 0]; bone[k].position.set(a[0] - q[0], a[1] - q[1], a[2] - q[2]); this.rest[k] = bone[k].position.clone(); if (PARENT[k]) bone[PARENT[k]].add(bone[k]); }
    this.rig = new THREE.Group(); this.add(this.rig); this.rig.add(bone.hips); this.rig.updateMatrixWorld(true);
    const inv = list.map(b => new THREE.Matrix4().copy(b.matrixWorld).invert()); this.skel = new THREE.Skeleton(list, inv); this.mats = {}; this.partMesh = {};
    for (const k in p.parts) {
      const d = p.parts[k], col = opt.colors?.[k] || d.c; let m;
      if (k === 'eyes' || k === 'mouth') {
        const t = k === 'eyes' ? eyeTex(this.kind) : mouthTex(); this[k + 'T'] = t;
        const mt = new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: k === 'eyes' ? .85 : .7, polygonOffset: true, polygonOffsetFactor: -2, envMapIntensity: k === 'eyes' ? .2 : .5, depthWrite: false }); if (this.kind === 'fire') { mt.emissiveMap = t; mt.emissive.set('#fff'); mt.emissiveIntensity = .7; }
        m = new THREE.Mesh(p.geo[k], mt); m.renderOrder = 2;
      } else {
        const mat = this.mats[k] = clay(col, opt.mats?.[k] || d.m, k === 'head' ? { cheek: opt.cheek ?? p.cheek ?? .5, r: (p.face?.r || .262) / .262, side: THREE.DoubleSide } : {}); if (k === 'head') mat.shadowSide = THREE.BackSide; // da mặt vẽ hai phía cho kín những khe nhỏ bằng đầu kim
        m = d.si != null ? new THREE.SkinnedMesh(p.geo[k], mat) : new THREE.Mesh(p.geo[k], mat); if (m.isSkinnedMesh) { m.bind(this.skel, new THREE.Matrix4()); m.frustumCulled = false; } m.castShadow = true; m.receiveShadow = true;
      }
      m.name = k; this.partMesh[k] = m; if (opt.hide?.includes(k)) m.visible = false;
      if (d.si != null) this.rig.add(m); else { const o = B[d.bone][0], at = d.at || o; m.position.set(at[0] - o[0], at[1] - o[1], at[2] - o[2]); bone[d.bone].add(m); }
    }
    this.handPt = p.hand || [.22, .26, .02]; this.slots = {};
    for (const s of ['L', 'R']) { const g = this.slots['hand' + s] = new THREE.Group(), o = B['arm2' + s][0]; g.position.set(this.handPt[0] * (s === 'L' ? 1 : -1) - o[0], this.handPt[1] - o[1], this.handPt[2] - o[2]); bone['arm2' + s].add(g); }
    const hd = this.slots.head = new THREE.Group(); const at = p.parts.head?.at || B.head[1]; hd.position.set(at[0] - B.head[0][0], at[1] - B.head[0][1], at[2] - B.head[0][2]); bone.head.add(hd);
    this.t = opt.seed ?? Math.random() * 9; this.act = 'idle'; this.prev = null; this.mix = 1; this.speed = 1; this.mood = opt.mood || 'open'; this.mouthRest = opt.mouth || 'smile'; this.blinkAt = 1 + Math.random() * 3; this.talk = 0; this.look = new THREE.Vector2(); this._look = new THREE.Vector2(); this.cur = {}; for (const k in bone) this.cur[k] = [0, 0, 0]; this.off = { y: 0, rx: 0, ry: 0, rz: 0, sy: 1 };
    if (opt.scale) this.scale.setScalar(opt.scale); this.update(0);
  }
  action(name, o = {}) { if (!ACTIONS[name]) name = 'idle'; if (name === this.act && !o.restart) return this; this.prev = ACTIONS[this.act] ? this.act : null; this.prevT = this.at || 0; this.act = name; this.at = 0; this.mix = o.snap ? 1 : 0; this.fade = o.fade ?? .28; this.speed = o.speed ?? 1; return this; }
  face(eyes, mouth) { if (eyes) this.mood = eyes; if (mouth) this.mouthRest = mouth; return this; }
  hold(slot, obj) { const s = this.slots[slot]; s.clear(); if (obj) s.add(obj); return this; }
  // cầm món đồ tên n cho đúng kiểu (sổ GRIP ở cam.js); trả về false nếu món này chỉ gắn vào bàn tay như thường
  cam(n, obj) { if (this.giuDo) { this.giuDo.o.removeFromParent(); this.giuDo = null; } const c = n && GRIP[n]; if (!c) return false; const o = new THREE.Group(); obj.position.set(0, 0, 0); obj.rotation.set(0, 0, 0); obj.scale.setScalar(c.k); if (c.kieu === 'doi') { o.add(obj, obj.clone()); } else o.add(obj); o.userData.pick = n; this.add(o); this.giuDo = { c, n, o }; return true; }
  worldHead(out = V) { return this.slots.head.getWorldPosition(out); }
  update(dt) {
    this.t += dt; this.at = (this.at || 0) + dt * this.speed; this.prevT = (this.prevT || 0) + dt; if (this.mix < 1) this.mix = Math.min(1, this.mix + dt / this.fade);
    const A = ACTIONS[this.act](this.at, this.t, this), P = this.mix < 1 && this.prev ? ACTIONS[this.prev](this.prevT, this.t, this) : null, k = this.mix * this.mix * (3 - 2 * this.mix), Z = [0, 0, 0];
    for (const b in this.bone) { const a = A[b] || Z, p = P ? P[b] || Z : a, c = this.cur[b]; for (let i = 0; i < 3; i++) c[i] = p[i] + (a[i] - p[i]) * k; this.bone[b].rotation.set(c[0], c[1], c[2]); }
    const co = (A.co || 0) + ((P ? P.co || 0 : A.co || 0) - (A.co || 0)) * (1 - k); if (co || this._co) for (const b of ['head', 'arm1L', 'arm1R', 'leg1L', 'leg1R']) this.bone[b]?.scale.setScalar(Math.max(.02, 1 - co)); this._co = co; // co: rụt đầu, tay, chân vào mai
    this._look.lerp(this.look, Math.min(1, dt * 6)); this.bone.head.rotation.y += this._look.x; this.bone.head.rotation.x += this._look.y;
    const g = n => { const a = A[n] || 0, p = P ? P[n] || 0 : a; return p + (a - p) * k; }; const sq = g('sq'); this.rig.position.set(g('x'), g('y'), g('z')); this.rig.rotation.set(g('rx'), g('ry'), g('rz')); this.rig.scale.set(1 - sq * .5, 1 + sq, 1 - sq * .5);
    if (this.giuDo || this.ngoai) giu(this, dt);
    if (!this.eyesT) return;
    let e = this.force ? this.mood : A.eyes || this.mood, m = this.force ? this.mouthRest : A.mouth || this.mouthRest; this.blinkAt -= dt; if (this.blinkAt < 0) { if (['open', 'sad', 'wow', 'angry', 'side', 'grump'].includes(e)) e = this.blinkAt > -.05 || this.blinkAt < -.11 ? 'half' : 'shut'; if (this.blinkAt < -.16) this.blinkAt = 1.8 + Math.random() * 3.6; }
    if (this.talk > .06) m = this.talk > .62 ? 'a' : this.talk > .36 ? (this.t * 7 % 2 < 1 ? 'o' : 'e') : this.talk > .16 ? 'e' : 'tiny'; else if (this.speaking) m = 'shut';
    if (e !== this._e) setEyes(this.eyesT, this._e = e); if (m !== this._m && this.mouthT) setMouth(this.mouthT, this._m = m);
  }
}
