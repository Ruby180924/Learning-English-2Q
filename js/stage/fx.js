// Hạt: lửa, khói, bụi, lấp lánh, cánh hoa; cổng thời gian
import * as THREE from '../vendor/three.module.min.js';
import { drumFace } from './drum.js';
const MAX = 700;
export class Particles extends THREE.Points {
  constructor(add) {
    const g = new THREE.BufferGeometry(), P = new Float32Array(MAX * 3), A = new Float32Array(MAX * 4), B = new Float32Array(MAX * 2); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('col', new THREE.BufferAttribute(A, 4)); g.setAttribute('inf', new THREE.BufferAttribute(B, 2));
    super(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: add ? THREE.AdditiveBlending : THREE.NormalBlending, uniforms: { uS: { value: 600 } },
      vertexShader: 'attribute vec4 col; attribute vec2 inf; varying vec4 vC; varying float vK; uniform float uS; void main(){ vC=col; vK=inf.y; vec4 m=modelViewMatrix*vec4(position,1.); gl_PointSize=inf.x*uS/-m.z; gl_Position=projectionMatrix*m; }',
      fragmentShader: 'varying vec4 vC; varying float vK; void main(){ vec2 p=gl_PointCoord*2.-1.; float r=length(p); float a; if(vK<.5) a=smoothstep(1.,.15,r); else if(vK<1.5){ float s=max(1.-abs(p.x*p.y)*14.-r,0.); a=smoothstep(0.,.35,s)+smoothstep(.35,0.,r); } else { a=1.-smoothstep(.86,1.,length(p*vec2(1.,1.7))); } if(a<.01) discard; gl_FragColor=vec4(vC.rgb,vC.a*a); }' }));
    this.L = []; this.frustumCulled = false; this.renderOrder = 5;
  }
  emit(o) { if (this.L.length < MAX) this.L.push({ age: 0, life: 1, v: [0, 0, 0], g: 0, s: .1, s2: 0, k: 0, a: 1, drag: 0, wob: 0, ...o }); }
  update(dt) {
    const g = this.geometry, P = g.attributes.position.array, A = g.attributes.col.array, B = g.attributes.inf.array; let n = 0; const keep = [];
    for (const q of this.L) { q.age += dt; if (q.age >= q.life) continue; keep.push(q); const u = q.age / q.life; q.v[1] += q.g * dt; for (let i = 0; i < 3; i++) { q.v[i] *= 1 - q.drag * dt; q.p[i] += q.v[i] * dt; } const x = q.wob ? Math.sin(q.age * 3 + q.p[1] * 4) * q.wob : 0; P[n * 3] = q.p[0] + x; P[n * 3 + 1] = q.p[1]; P[n * 3 + 2] = q.p[2]; const c = q.c, d = q.c2 || c; for (let i = 0; i < 3; i++) A[n * 4 + i] = c[i] + (d[i] - c[i]) * u; A[n * 4 + 3] = q.a * Math.min(1, u * 8) * (1 - u) ** .8; B[n * 2] = q.s + (q.s2 - q.s) * u; B[n * 2 + 1] = q.k; n++; }
    this.L = keep; g.setDrawRange(0, n); for (const k of ['position', 'col', 'inf']) g.attributes[k].needsUpdate = true;
  }
}
const R = (a = 1) => (Math.random() - .5) * 2 * a, hex = h => { const c = new THREE.Color(h); return [c.r, c.g, c.b]; };
const F1 = [1, .85, .35], F2 = [1, .22, .05], SM = [.35, .32, .34], DU = hex('#d9b98a');
export const FX = {
  fire: (f, p, d = [0, 1, 0], pow = 1) => { for (let i = 0; i < 4; i++) (i % 2 ? f.add : f.nor).emit({ p: [p[0] + R(.04) * pow, p[1] + R(.03), p[2] + R(.04) * pow], v: [d[0] * pow * 1.6 + R(.25) * pow, d[1] * pow * 1.4 + R(.18) * pow, d[2] * pow * 1.6 + R(.25) * pow], c: i % 2 ? [.55, .3, .05] : [1, .66, .1], c2: i % 2 ? [.4, .06, 0] : [.93, .16, .03], s: .12 * pow, s2: .36 * pow, life: .55 + Math.random() * .3, a: .95, drag: 1.2, g: .9 }); if (Math.random() < .5) f.nor.emit({ p: [...p], v: [d[0] * pow + R(.2), .5, d[2] * pow + R(.2)], c: SM, s: .12, s2: .5 * pow, life: 1.1, a: .28, g: .4 }); },
  dust: (f, p, n = 6, s = 1) => { for (let i = 0; i < n; i++) f.nor.emit({ p: [p[0] + R(.15) * s, p[1] + .03, p[2] + R(.15) * s], v: [R(.5) * s, .25 + Math.random() * .3, R(.5) * s], c: DU, s: .10 * s, s2: .36 * s, life: .7 + Math.random() * .4, a: .5, drag: 2 }); },
  // bụi bay theo gót chân, vó ngựa; chiến trường thì lẫn đất đỏ
  trail: (f, p, ry, s = 1, war) => { const c = war ? [.80, .52, .33] : DU; for (let i = 0; i < (s > .8 ? 3 : 1); i++) f.nor.emit({ p: [p[0] + R(.16) * s, p[1], p[2] + R(.16) * s], v: [-Math.sin(ry) * .5 * s + R(.25), .28 + Math.random() * .35 * s, -Math.cos(ry) * .5 * s + R(.25)], c, s: .12 * s, s2: .62 * s, life: 1.0 + Math.random() * .6, a: .5, drag: 1.6 }); if (s > .8 && Math.random() < .5) f.nor.emit({ p: [...p], v: [-Math.sin(ry) * .9 + R(.4), 1.0 + Math.random() * .7, -Math.cos(ry) * .6 + R(.4)], c: war ? [.42, .24, .16] : [.45, .55, .25], s: .035, s2: .03, k: 2, life: .8, a: 1, g: -3.4 }); },
  spark: (f, p, n = 14, col = '#ffe07a', sp = 1.2) => { const c = hex(col); for (let i = 0; i < n; i++) f.add.emit({ p: [p[0] + R(.08), p[1] + R(.08), p[2] + R(.08)], v: [R(sp), R(sp) + .4, R(sp)], c, c2: [1, .7, .3], s: .10, s2: .02, k: 1, life: .6 + Math.random() * .7, drag: 1.4, g: -.6 }); },
  glitter: (f, b, col = '#fff2b0') => f.add.emit({ p: [b[0] + R(b[3]), b[1] + R(b[4] ?? .6), b[2] + R(b[5] ?? b[3])], v: [0, .12, 0], c: hex(col), s: .07, s2: .02, k: 1, life: 1.4, a: .9 }),
  petal: (f, b, col = '#ffd23f') => f.nor.emit({ p: [b[0] + R(b[3]), b[1], b[2] + R(b[5] ?? b[3])], v: [.2 + R(.15), -.35, R(.1)], c: hex(col), s: .05, s2: .05, k: 2, life: 5, a: 1, wob: .06 }),
  // nước bắn tung: giọt to rơi nhanh, bọt trắng tan chậm. w: bề rộng chỗ bắn
  splash: (f, p, n = 26, w = .5) => { for (let i = 0; i < n; i++) { const big = i % 3 > 0, c = big ? [.50, .82, .90] : [.95, 1, 1]; f.nor.emit({ p: [p[0] + R(w), p[1] + R(.08), p[2] + R(w * .6)], v: [R(1.5), 1.5 + Math.random() * 2.3, R(1.1) + .3], c, s: big ? .055 + Math.random() * .05 : .12, s2: big ? .03 : .34, k: big ? 2 : 0, life: big ? .9 + Math.random() * .4 : .8, a: big ? 1 : .55, g: big ? -6.4 : -2.4, drag: big ? .25 : 1.4 }); } },
  ember: (f, b) => f.add.emit({ p: [b[0] + R(b[3]), b[1], b[2] + R(b[5] ?? b[3])], v: [R(.15), .5 + Math.random() * .4, R(.15)], c: F1, c2: F2, s: .045, s2: .015, life: 2.2, a: 1, wob: .05 }),
  smoke: (f, p) => f.nor.emit({ p: [p[0] + R(.03), p[1], p[2]], v: [.1, .35, 0], c: [.93, .92, .95], s: .10, s2: .5, life: 2.6, a: .35, wob: .03 }),
};
export function portal() {
  const t = new THREE.CanvasTexture(drumFace(1024, { bg: '#ff9d2e', bg2: '#fff0b8', ink: '#a2460a', hi: '#fffbe0' })); t.colorSpace = THREE.SRGBColorSpace;
  const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { t: { value: t }, u: { value: 0 }, k: { value: 0 } }, vertexShader: 'varying vec2 v; void main(){ v=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
    fragmentShader: 'varying vec2 v; uniform sampler2D t; uniform float u,k; void main(){ vec2 p=v*2.-1.; float r=length(p), a=atan(p.y,p.x); float R=k*.78; float tw=u*.8+(1.-r)*2.2; vec2 q=vec2(cos(a+tw),sin(a+tw))*r/max(R,.001); vec3 c=vec3(1.); float al=0.; if(r<R){ vec4 d=texture2D(t,q*.49+.5); float w=smoothstep(.95,.1,r/R); c=mix(d.rgb,vec3(1.,.98,.85),w*(.55+.25*sin(u*3.))); al=1.; } float ring=exp(-pow((r-R)*18.,2.)); float ray=pow(.5+.5*sin(a*14.+u*2.),3.)*exp(-(r-R)*7.)*step(R,r); c=mix(c,vec3(1.,.86,.35),clamp(ring+ray,0.,1.)); al=max(al,clamp(ring+ray*.8,0.,1.))*smoothstep(0.,.05,k); al*=smoothstep(1.,.86,r); gl_FragColor=vec4(c,al); }' });
  const o = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 3.4), m); o.set = (u, k) => { m.uniforms.u.value = u; m.uniforms.k.value = k; o.visible = k > .001; }; o.set(0, 0); o.renderOrder = 3; return o;
}
