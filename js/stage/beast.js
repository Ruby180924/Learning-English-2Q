// Con vật: ngựa sắt, trâu, ngựa chín hồng mao, voi (bốn chân) và gà trống (hai chân, cánh). Xương riêng, cử động bằng công thức
import * as THREE from '../vendor/three.module.min.js';
import { loadPack, clay } from './pack.js';
import { eyeTex, setEyes } from './face.js';
export const BEASTS = ['horse', 'buffalo', 'horse9', 'elephant', 'rooster'], isBeastName = n => BEASTS.includes(n);
const PARENT = { trunk1: 'head', trunk2: 'trunk1', earL: 'head', earR: 'head', rump: 'body', chest: 'body', neck: 'chest', head: 'neck', tail: 'rump', F1L: 'chest', F1R: 'chest', B1L: 'rump', B1R: 'rump', F2L: 'F1L', F2R: 'F1R', B2L: 'B1L', B2R: 'B1R' }, BIRD = { neck: 'body', head: 'neck', jaw: 'head', tail: 'body', wingL: 'body', wingR: 'body', legL: 'body', legR: 'body' }, S = Math.sin, C = Math.cos, ez = k => { k = Math.min(1, Math.max(0, k)); return k * k * (3 - 2 * k); };
export class Beast extends THREE.Group {
  static async load(name, opt = {}) { const b = new Beast(); await b._init(name, opt); return b; }
  async _init(name, opt) {
    const p = this.pack = await loadPack(name), B = p.bones, bone = this.bone = {}, list = []; this.name = opt.id || name; this.bird = p.kind === 'bird'; const PA = this.bird ? BIRD : PARENT;
    for (const k in B) { bone[k] = new THREE.Bone(); list.push(bone[k]); }
    for (const k in B) { const a = B[k][0], q = PA[k] ? B[PA[k]][0] : [0, 0, 0]; bone[k].position.set(a[0] - q[0], a[1] - q[1], a[2] - q[2]); if (PA[k]) bone[PA[k]].add(bone[k]); }
    this.rig = new THREE.Group(); this.add(this.rig); this.rig.add(bone.body); this.rig.updateMatrixWorld(true); this.skel = new THREE.Skeleton(list, list.map(b => new THREE.Matrix4().copy(b.matrixWorld).invert())); this.mats = {};
    for (const k in p.parts) {
      const d = p.parts[k]; let m; if (k === 'eyes') { const t = this.eyesT = eyeTex(p.eyes); setEyes(t, 'open'); const mt = new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: .85, envMapIntensity: .2, polygonOffset: true, polygonOffsetFactor: -2, depthWrite: false }); if (p.eyes === 'fire') { mt.emissiveMap = t; mt.emissive.set('#fff'); mt.emissiveIntensity = .55; } m = new THREE.Mesh(p.geo[k], mt); m.renderOrder = 2; }
      else { const mat = this.mats[k] = clay(opt.colors?.[k] || d.c, d.m); m = d.si != null ? new THREE.SkinnedMesh(p.geo[k], mat) : new THREE.Mesh(p.geo[k], mat); if (m.isSkinnedMesh) { m.bind(this.skel, new THREE.Matrix4()); m.frustumCulled = false; } m.castShadow = m.receiveShadow = true; }
      if (d.si != null) this.rig.add(m); else { const o = B[d.bone][0]; m.position.set(-o[0], -o[1], -o[2]); bone[d.bone].add(m); }
    }
    this.seat = new THREE.Group(); this.seat.position.set(p.seat[0] - B.body[0][0], p.seat[1] - B.body[0][1], p.seat[2] - B.body[0][2]); bone.body.add(this.seat); this.mouthAt = new THREE.Group(); const hd = B.head[0]; if (p.mouth) this.mouthAt.position.set(p.mouth[0] - hd[0], p.mouth[1] - hd[1], p.mouth[2] - hd[2]); else this.mouthAt.position.set(0, .0 - (name === 'horse' ? .055 : .10), .30); bone.head.add(this.mouthAt);
    if (p.scale) this.rig.scale.setScalar(p.scale); this.t = opt.seed ?? Math.random() * 9; this.act = 'idle'; this.mood = p.mood; this.nk0 = bone.neck.position.y; this.w = {}; if (opt.scale) this.scale.setScalar(opt.scale); this.update(0);
  }
  action(n, o = {}) { this.act = n; if (o.restart || n !== this._pa) this.at = 0; this._pa = n; return this; }
  face(e) { if (e && this.eyesT) this.mood = e; return this; }
  update(dt) {
    this.t += dt; this.at = (this.at || 0) + dt; const t = this.t, b = this.bone, W = this.w, go = n => { W[n] = (W[n] || 0) + ((this.act === n ? 1 : 0) - (W[n] || 0)) * Math.min(1, dt * 6 || 1); return W[n]; };
    if (this.bird) return this.fowl(go, dt);
    const tp = go('trumpet') + go('crow'), i = go('idle') + go('graze') + tp, g = go('gallop'), w = go('walk'), r = go('rear') * (b.trunk1 ? .5 : 1), gz = W.graze || 0, p = t * 13.5, q = t * 6; const leg = (n, ph, wp) => { b[n + '1' + 'L'.slice(0, 0)]; }; const L = (k, ph, wp, back) => { const a = S(p + ph), v = S(q + wp); b[k[0] + '1' + k[1]].rotation.x = g * a * .85 + w * v * .42 + (back ? r * .25 : -r * (1.15 + S(t * 7 + ph) * .3)); b[k[0] + '2' + k[1]].rotation.x = g * Math.max(0, S(p + ph - 1.2)) * 1.25 + w * Math.max(0, S(q + wp - 1.1)) * .6 + (back ? 0 : r * 1.3); };
    L('FL', 0, 0); L('FR', .7, Math.PI); L('BL', 2.9, Math.PI * .5, 1); L('BR', 3.6, Math.PI * 1.5, 1);
    b.body.rotation.x = g * S(p + 1.4) * .1 - r * .55; b.body.position.y = this.pack.bones.body[0][1] + g * (Math.abs(S(p * .5 + .4)) * .09) + S(t * 1.8) * .004 * i + r * .16; b.neck.rotation.x = g * (S(p + .5) * .14 + .1) + i * S(t * 1.3) * .05 + gz * .85 + r * .2; b.head.rotation.x = g * S(p + .2) * .1 + i * S(t * 1.3 + 1) * .06 + gz * .35 + r * .2; b.head.rotation.y = i * S(t * .6) * .12; b.tail.rotation.set(g * .5 + S(t * 3) * .1, 0, S(t * 2.2) * .28); b.chest.rotation.x = g * S(p) * .06; b.rump.rotation.x = -g * S(p + .8) * .1;
    // hatxi: ngẩng mũi lấy đà rồi hắt xì một cái
    const hx = go('hatxi'); if (hx > .01) { const h = this.at, u = ez(h / .75) - ez((h - .85) / .10), d = ez((h - .85) / .10) - ez((h - 1.15) / .5); b.neck.rotation.x += -u * .38 + d * .62; b.head.rotation.x += -u * .40 + d * .30; b.body.position.y -= d * .02; }
    // voi: vòi đung đưa, tai phe phẩy; trumpet = ngẩng đầu, vươn vòi, xòe tai
    if (b.trunk1) { const v = tp * (.75 + S(t * 9) * .08); b.head.rotation.x = b.head.rotation.x * (1 - tp) - v * .34 + S(t * 1.3) * .025; b.body.rotation.x -= v * .06; b.trunk1.rotation.set(S(t * 1.5) * .10 * (1 - tp) - v * .62, S(t * 1.05) * .20 * (1 - tp), S(t * 1.05 + .5) * .08); b.trunk2.rotation.set(S(t * 1.5 - .9) * .16 * (1 - tp) - v * .55, S(t * 1.05 - .7) * .16 * (1 - tp), 0); const f = Math.max(0, S(t * 2.3)) * .30 + w * S(q) * .10 + v * .35 * (1 + S(t * 11) * .35); b.earL.rotation.y = -f; b.earR.rotation.y = f; }
    this.blink();
  }
  blink() { const t = this.t; if (this.eyesT) { const bl = (t % 4.3) < .12; const e = bl ? 'shut' : this.mood || 'open'; if (e !== this._e) setEyes(this.eyesT, this._e = e); }
  }
  // gà trống: đầu quay giật từng nhịp, đi thì gật cổ, crow = lấy hơi, vươn cổ há mỏ gáy, vỗ cánh (3,2 giây một lần)
  fowl(go, dt) {
    const t = this.t, b = this.bone, W0 = this.w, B0 = this.pack.bones.body[0]; const i = go('idle'), pk = go('graze'), w = go('walk') + go('gallop'), fl = go('rear') + (W0.gallop || 0), cr = go('crow'), fast = this.act === 'gallop' ? 1.9 : 1, q = t * 9 * fast;
    const n = Math.floor(t / 1.15), h = x => S(x * 2.399) * .55 + S(x * 5.1) * .2, k = ez((t / 1.15 - n) * 6), turn = h(n - 1) + (h(n) - h(n - 1)) * k, tilt = (S(n * 3.7 - 3.7) + (S(n * 3.7) - S(n * 3.7 - 3.7)) * k) * .16;
    const c = this.at % 3.2, inh = cr * (ez(c / .5) - ez((c - .55) / .15)), up = cr * (ez((c - .55) / .22) - ez((c - 2.35) / .35)), sh = up * S(t * 42) * .03, pq = pk * Math.max(0, S(t * 5)), bob = w * S(q * 2);
    b.body.position.y = B0[1] + w * Math.abs(S(q)) * .014 + S(t * 2.2) * .003 - inh * .022 + up * .012; b.body.rotation.set(inh * .16 - up * .36 + pq * .55 + w * .04, 0, w * S(q) * .07); const g = 1 + S(t * 2.2) * .012 + inh * .10; b.body.scale.set(g, 1, g);
    b.neck.position.y = this.nk0 + up * .035 - inh * .02; b.neck.rotation.set(inh * .30 - up * .12 + pq * .75 + bob * .22 + S(t * 2.2) * .02, 0, 0); b.head.rotation.set(-inh * .15 - up * .14 + sh + pq * .2 - bob * .22, (i * turn + w * turn * .3) * (1 - cr), i * tilt * (1 - cr)); b.jaw.rotation.x = up * .95 + pk * Math.max(0, S(t * 10)) * .3;
    b.tail.rotation.set(-up * .28 + inh * .2 + S(t * 2.2) * .04 + w * S(q * 2 + 1) * .05, S(t * 1.1) * .06 + w * S(q) * .10, 0); const f = up * (.55 + S(t * 26) * .45) + fl * (.8 + S(t * 24) * .6) + Math.max(0, S(t * .9) - .93) * 5 * i * (.5 + S(t * 30) * .5) + inh * .12; b.wingL.rotation.set(0, 0, f); b.wingR.rotation.set(0, 0, -f);
    // thân ngả thì chân vẫn đứng thẳng trên đất
    b.legL.rotation.x = w * S(q) * .62 - b.body.rotation.x; b.legR.rotation.x = -w * S(q) * .62 - b.body.rotation.x; if (cr > .01 || inh) b.head.rotation.y *= 1 - cr;
    if (up > .4) { if (this._e !== 'shut') setEyes(this.eyesT, this._e = 'shut'); } else this.blink();
  }
}
