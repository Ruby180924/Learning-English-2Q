// Trình chiếu một tập phim: mọi trạng thái là hàm của thời gian ⇒ tua tới, tua lui tuỳ ý
import * as THREE from '../vendor/three.module.min.js';
import { props, prop, WIND } from './pack.js';
import { FX, portal } from './fx.js';
import { CALM, motes } from './life.js';
import { CAM } from './tap.js';
const ez = k => { k = Math.min(1, Math.max(0, k)); return k * k * (3 - 2 * k); }, lp = (a, b, k) => a + (b - a) * k, PI = Math.PI;
const wrap = a => { while (a > PI) a -= 2 * PI; while (a < -PI) a += 2 * PI; return a; };
export const HOLD = { rod: ['R', [PI / 2, 0, 0], [0, 0, .02], 1], stick: ['R', [PI / 2, 0, 0], [0, 0, .05], 1.1], spear: ['R', [PI / 2, 0, 0], [0, 0, .02], .95], hammer: ['R', [PI / 2, 0, 0], [0, 0, .04], 1.15], bowl: ['R', [PI / 2, 0, 0], [-.07, -.02, .05], 1.35], gong: ['L', [0, 0, -2.0], [.02, -.14, .02], 1.1] };
Object.assign(HOLD, CAM); // đồ cầm tay riêng của từng tập
const isBeast = a => !!a.mouthAt;
export class Film {
  constructor(stage) { this.S = stage; this.pool = {}; this.t = 0; this.scene = -1; this.on = {}; this.portal = portal(); this.items = {}; }
  // mưa: vệt rơi tính trên card hình, chỉ hiện khi kịch bản gọi
  rainy(k) { const S = this.S; if (!this.rain) { if (!k) return; const R = i => Math.abs(Math.sin(i * 12.9898) * 43758.5453) % 1; this.rain = motes(S, Array.from({ length: S.lite ? 90 : 220 }, (_, i) => [[(R(i) - .5) * 8 + 1, 4.4, 1.9 - R(i + .3) * 5.6], [-.75, -7.6 - R(i + .7) * 1.6, 0], .62, R(i + .5), .34, .34, 0, 1, 2, 0, '#dcecff', .75]), { ro: 6 }); } S.rain = this.rain; if (k && this.rain.parent !== S.scene) S.scene.add(this.rain); this.rain.visible = k > .01; this.rain.k.value = k; }
  // ep: kịch bản, tl: mốc thời gian của mức đang học
  async load(ep, tl, lv) {
    this.ep = ep; this.tl = tl; this.lv = lv; this.pk = await props(); this.scene = -1; this.dur = tl.d;
    this.tracks = ep.scenes.map((s, i) => this.compile(s, tl.s[i])); this.beats = []; ep.scenes.forEach((s, i) => s.beats.forEach((b, j) => this.beats.push({ ...b, ...tl.s[i].b[j], scene: i, idx: this.beats.length, who: b.w, en: b[lv][0], vi: b[lv][1] }))); return this;
  }
  compile(s, z) {
    const T = {}, X = []; for (const id in s.cast) { const c = s.cast[id]; if (c.lv && c.lv !== this.lv) continue; T[id] = { m: c.m || id, c, act: [{ t: -9, v: c.act || 'idle' }], mv: [], turn: [{ t: -9, v: c.r || 0 }], vis: [{ t: -9, v: !c.hide }], hold: [{ t: -9, v: c.hold || null }], face: [{ t: -9, v: null }], look: [{ t: -9, v: null }], sc: [{ t: -9, v: c.scale || 1, d: .001, a: c.scale || 1 }], ride: [{ t: -9, v: c.ride || null }], y: [{ t: -9, v: c.y || 0, d: .001 }], pop: [], off: [] }; }
    s.beats.forEach((b, j) => { const q = z.b[j], D = q.e - q.t; for (const c of b.do || []) { const t = q.t + (c.at || 0) * D; if (!c.o) { X.push({ ...c, t, d: c.dur || .001 }); continue; } if (c.o === 'drum') { X.push({ drum: c.spin, t, d: D }); continue; } const k = T[c.o]; if (!k) continue; const last = k.sc.at(-1).v; if (c.act) k.act.push({ t, v: c.act, sp: c.speed || 1 }); if (c.to) { k.mv.push({ t, d: c.dur || 1.5, to: c.to }); } if (c.then) k.act.push({ t: t + (c.dur || 1.5), v: c.then, sp: 1 }); if (c.turn != null) k.turn.push({ t: c.to ? t + (c.dur || 1.5) * .82 : t, v: c.turn }); if (c.show != null) { k.vis.push({ t, v: !!c.show }); if (c.pop) k.pop.push(t); } if (c.hold !== undefined) k.hold.push({ t, v: c.hold }); if (c.face) k.face.push({ t, v: c.face }); else if (c.act && k.face.at(-1).t < t) k.face.push({ t, v: null }); if (c.look !== undefined) k.look.push({ t, v: c.look }); if (c.off) k.off.push({ t, v: c.off }); if (c.scale) k.sc.push({ t, v: c.scale, a: c.scale, d: .001 }); if (c.grow) k.sc.push({ t, a: c.grow[0], v: c.grow[1], d: c.dur || 1.5 }); if (c.ride !== undefined) k.ride.push({ t, v: c.ride }); if (c.y != null) k.y.push({ t, v: c.y, d: c.dur || 2 }); } });
    for (const id in T) for (const k of ['act', 'turn', 'vis', 'hold', 'face', 'look', 'sc', 'ride', 'y']) T[id][k].sort((a, b) => a.t - b.t); X.sort((a, b) => a.t - b.t); return { T, X, t: z.t, e: z.e, set: s.set, sky: s.sky };
  }
  async prep(i) { const s = this.tracks[i]; if (!s || s.ready) return s?.ready; return s.ready = (async () => { await this.S.load(s.set); await Promise.all(Object.entries(s.T).map(async ([id, k]) => { this.pool[id] ||= this.S.actor(id, { m: k.m, seed: id.length * 1.3 }); this.pool[id] = await this.pool[id]; })); })(); }
  async enter(i) { if (i === this.scene) return; const K = this.tracks; await this.prep(i); if (this.tracks !== K) return; this.prep(i + 1); for (const id in this.pool) { const a = this.pool[id]; if (a.isObject3D) a.removeFromParent(); } const s = this.tracks[i]; await this.S.use(s.set); if (this.tracks !== K) return; if (this.S.set.win) this.S.set.win.visible = true; this.scene = i; this.cur = {}; for (const id in s.T) { const a = this.pool[id]; a.visible = false; this.S.scene.add(a); a.act = '__'; if (a._off) { a._off = null; for (const p in a.partMesh) a.partMesh[p].visible = true; } } this.S.scene.add(this.portal); this.portal.set(0, 0); this.S.fx.add.L.length = this.S.fx.nor.L.length = 0; this.dim(0); }
  at(a, t) { let r = a[0]; for (const c of a) { if (c.t <= t) r = c; else break; } return r; }
  beatAt(t) { let r = this.beats[0]; for (const b of this.beats) { if (b.t <= t + .001) r = b; else break; } return r; }
  item(n) { const g = prop(this.pk, n); return g; }
  setHold(a, n) { if (a._h === n) return; for (const s of ['L', 'R']) a.slots['hand' + s].clear(); a._h = n; if (n) { const [s, r, p, k] = HOLD[n], o = this.item(n); o.rotation.set(...r); o.position.set(...p); o.scale.setScalar(k); o.userData.pick = n; a.slots['hand' + s].add(o); } }
  // đặt sân khấu đúng thời điểm t (cảnh phải đã nạp). Cử động 'strike' chạm đe đúng lúc nghe tiếng búa (ld)
  pose(t, dt, live) {
    const s = this.tracks[this.scene], b = this.beatAt(t), S = this.S; this.beat = b; const spk = t >= b.q - .05 && t <= b.q + b.d + .05 ? b.who : null; const env = spk ? (b.m.charCodeAt(Math.max(0, Math.min(b.m.length - 1, (t - b.q) * 20 | 0))) - 48) / 10 : 0;
    const spA = spk && this.pool[spk]?.isObject3D ? this.pool[spk] : null, W = WIND.value; W.y = 0;
    for (const id in s.T) {
      const k = s.T[id], a = this.pool[id], c = k.c; const vis = this.at(k.vis, t).v; a.visible = vis; if (!vis) continue;
      let x = c.p[0], z = c.p[1], mvA = null; for (const m of k.mv) { if (t < m.t) break; const u = Math.min(1, (t - m.t) / m.d), e = u < 1 ? (u < .15 ? u * u / .3 : u > .85 ? 1 - (1 - u) * (1 - u) / .3 : u) : 1; const x0 = x, z0 = z; if (u < 1) mvA = Math.atan2(m.to[0] - x0, m.to[1] - z0); x = lp(x0, m.to[0], e); z = lp(z0, m.to[1], e); }
      const tr = this.at(k.turn, t), pi = k.turn.indexOf(tr), tp = pi ? k.turn[pi - 1].v : tr.v; let ry = tp + wrap(tr.v - tp) * ez((t - tr.t) / .35); if (mvA != null) ry = mvA; a._ry ??= ry; a._ry = live ? a._ry + wrap(ry - a._ry) * Math.min(1, dt * 9) : ry;
      const sc = this.at(k.sc, t); let sv = lp(sc.a, sc.v, ez((t - sc.t) / sc.d)); for (const p of k.pop) if (t >= p && t < p + .45) { const u = (t - p) / .45; sv *= 1 + Math.sin(u * PI * 2.2) * .22 * (1 - u) - .55 * Math.max(0, 1 - u * 5); } a.scale.setScalar(Math.max(.01, sv));
      let yy = 0; for (const q of k.y) { if (t < q.t) break; yy = lp(yy, q.v, ez((t - q.t) / q.d)); }
      // chạy tung bụi, phi ngựa thì gió rẽ cỏ hai bên
      if (mvA != null && yy < .1) { const bs = isBeast(a), rn = bs || this.at(k.act, t).v === 'run'; if (bs) { W.set(x, 1, z, W.w); S.moody = 1; } if (rn && live && !CALM && (t * (bs ? 15 : 7) | 0) !== ((t - dt) * (bs ? 15 : 7) | 0)) FX.trail(S.fx, [x - Math.sin(mvA) * (bs ? .45 : .1) * sv, (S.set.H?.(x, z) || 0) + .04, z - Math.cos(mvA) * (bs ? .45 : .1) * sv], mvA, bs ? 1 : .45, S.setName === 'field'); }
      const rd = this.at(k.ride, t).v; if (rd) { const h = this.pool[rd]; if (a.parent !== h.seat) { h.seat.add(a); a._r = rd; } a.position.set(0, -a.pack.bones.hips[0][1] * 1.02 * (sv / h.scale.x) + .045, 0); a.scale.setScalar(sv / h.scale.x); a.rotation.set(0, 0, 0); } else { if (a._r) { S.scene.add(a); a._r = null; } a.position.set(x, (S.set.H?.(x, z) || 0) + yy + (id === 'hush' ? Math.sin(t * 2) * .07 : 0), z); a.rotation.y = a._ry; }
      let ac = this.at(k.act, t); let name = ac.v; if (spA === a && name === 'idle' && !isBeast(a)) name = 'talk'; if (mvA != null && !isBeast(a) && !['run', 'walk', 'march'].includes(name)) name = 'walk'; if (a.act !== name || a._ct !== ac.t) { a.action(name, { snap: !live, restart: 1, speed: ac.sp || 1 }); a._ct = ac.t; const ld = name === 'strike' ? .365 : 0; a.at = ld + (live ? 0 : Math.max(0, t - Math.max(ac.t, s.t)) * (ac.sp || 1)); }
      const fc = this.at(k.face, t).v; if (!isBeast(a)) { a.force = !!fc; a.mood = fc?.[0] || 'open'; a.mouthRest = fc?.[1] || 'smile'; a.speaking = spA === a; a.talk = spA === a ? env : 0; this.setHold(a, this.at(k.hold, t).v); const lk = this.at(k.look, t).v; if (lk != null) a.look.x = lk; else if (spA && spA !== a && !rd) { const dx = spA.position.x - a.position.x, dz = spA.position.z - a.position.z; a.look.x = Math.max(-.62, Math.min(.62, wrap(Math.atan2(dx, dz) - a._ry))) * .8; } else a.look.x = 0; }
      for (const q of k.off) if ((t >= q.t) !== (a._off === q.v)) { a._off = t >= q.t ? q.v : null; for (const p of q.v) if (a.partMesh?.[p]) a.partMesh[p].visible = !a._off; }
      a.update(live ? dt : .0001);
    }
    S.set.cue?.(t, s.X, this); // đồ vật riêng của bối cảnh, lời dặn { vat }
    // máy quay
    const [c0, c1] = b.cam || [[0, 1.1, 5, 0, .65, 0, 32], [0, 1.1, 4.7, 0, .65, 0, 32]], u = ez((t - b.t) / (b.e - b.t)) * .75 + .25 * Math.min(1, (t - b.t) / (b.e - b.t)); const cm = c0.map((v, i) => lp(v, (c1 || c0)[i], u));
    // màn dọc: lia về phía người đang nói (và vật cần thấy, ô nhin) để không bị cắt mất
    if (S.cam.aspect < 1) { const L = [b.who && this.pool[b.who], b.nhin && this.pool[b.nhin]].filter(a => a?.isObject3D && a.visible && a.parent === S.scene && Math.abs(a.position.x - cm[3]) < .42 * Math.hypot(cm[0] - cm[3], cm[1] - cm[4], cm[2] - cm[5])), to = L.length ? Math.max(-1.3, Math.min(1.3, L.reduce((q, a) => q + a.position.x, 0) / L.length - cm[3])) * .8 : 0; this._px = live && this._px != null ? this._px + (to - this._px) * Math.min(1, dt * 3) : to; cm[0] += this._px; cm[3] += this._px; }
    S.shot(cm, 1);
    // hiệu ứng
    let dk = 0, pt = 0, fl = 0, rn = 0; if (S.set.hit) S.set.hit = 0; for (const x of s.X) { if (t < x.t) break; const u2 = (t - x.t) / x.d, inn = u2 <= 1, first = live && t - dt < x.t; const P = x.on ? this.pool[x.on] : null;
      if (x.fx === 'spark' && first) FX.spark(S.fx, x.p, x.n || 18); if (x.fx === 'dust' && first) FX.dust(S.fx, x.p, x.n || 10); if (x.shake && first) S.shake = x.shake; if (x.portal && inn) { this.portal.position.set(...x.portal); this.portal.set(t, ez(u2 * 1.6)); pt = 1; } if (x.drum && inn && S.set.drum) S.set.drum.top.rotation.z = u2 * x.drum * 4;
      if (live && inn && x.fx === 'fire' && P) { const w = P.mouthAt.getWorldPosition(V), d = new THREE.Vector3(0, -.05, 1).applyQuaternion(P.getWorldQuaternion(Q)); FX.fire(S.fx, [w.x, w.y, w.z], [d.x, d.y, d.z], 1.05); if (P.act === 'gallop' && Math.random() < .5) FX.dust(S.fx, [P.position.x, P.position.y, P.position.z], 1, 1.1); } if (live && inn && x.fx === 'glow' && P) FX.glitter(S.fx, [P.position.x, P.position.y + .7, P.position.z, .7, .6, .6]); if (inn && x.fx === 'anvil') { const q = (t - x.t) * 1.87; if (S.set.hit != null) S.set.hit = Math.exp(-(q % 1) * 7); if (live && (q | 0) !== ((q - dt * 1.87) | 0)) { FX.spark(S.fx, x.p, 16, '#ffb84a', 1.15); FX.spark(S.fx, x.p, 6, '#fff3c0', .5); } }
      if (x.dark) { dk = ez((t - x.t) / .8); if (!CALM) { const u = (t - x.t - .55) % 2.9; fl = u < 0 ? 0 : Math.max(Math.exp(-u * 5), u > .34 ? .7 * Math.exp(-(u - .34) * 5) : 0); if (fl < .03) fl = 0; } } if (x.rain) rn = ez((t - x.t) / .6); }
    if (!pt) this.portal.set(0, 0); this.rainy(rn); this.dim(dk, fl); this.fade = Math.max(0, 1 - (t - s.t) / .45, 1 - (s.e - t) / .4 * (this.scene < this.tracks.length - 1 ? 1 : 9)); if (this.fade > 1) this.fade = 1;
  }
  // k: trời sầm lại tới đâu; f: ánh chớp xa đang sáng tới đâu
  dim(k, f = 0) { if (k === this._dk && f === this._fl) return; this._dk = k; this._fl = f; const S = this.S, y = S.set?.sky, u = S.skyU; if (!y) return; S.sun.intensity = (y.int ?? 2.4) * (1 - .62 * k); S.hemi.intensity = (y.hi ?? .95) * (1 - .35 * k) + f * .55; const mix = (c, a, b, q) => c.set(a).lerp(CC.set(b), k * q).lerp(CC.set('#cfdcff'), f * .35); mix(u.a.value, y.a, '#33415f', .85); mix(u.b.value, y.b, '#5d6c8c', .85); mix(u.c.value, y.c, '#8f9bb0', .8); if (S.scene.fog) S.scene.fog.color.set(y.c).lerp(CC.set('#66738c'), k * .85); WIND.value.w = CALM ? k * .3 : k; S.set.life?.storm(k, f); if (k || f) S.moody = 1; }
  // gọi mỗi khung hình; trả false khi còn đang nạp cảnh
  tick(t, dt, live = true) { this.t = t; let i = 0; this.tl.s.forEach((s, j) => { if (s.t <= t + .001) i = j; }); if (i !== this.scene) { if (!this.busy) { this.busy = 1; this.enter(i).then(() => { this.busy = 0; this._snap = 1; }).catch(e => { this.busy = 0; console.error(e); }); } return false; } if (this._snap) { live = false; this._snap = 0; } this.pose(t, dt, live); return true; }
  async still(t) { let i = 0; this.tl.s.forEach((s, j) => { if (s.t <= t + .001) i = j; }); await this.enter(i); const n = 34, d = 1 / 30; this.pose(t - n * d, d, false); for (let k = 1; k <= n; k++) { this.S.set.update?.(d, t); this.pose(Math.max(this.tracks[i].t, t - (n - k) * d), d, true); for (const f of [this.S.fx.add, this.S.fx.nor]) f.update(d); } this.S.frame(1 / 60); }
}
const V = new THREE.Vector3(), Q = new THREE.Quaternion(), CC = new THREE.Color();
import { noi } from './ep05.js'; noi(Film, HOLD); // tập 5: đồ vật, đồ cầm tay, đổi áo, đạo cụ theo câu
