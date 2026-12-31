// Sân khấu: khung vẽ, ánh sáng, bầu trời, máy quay, chạm vào vật
import * as THREE from '../vendor/three.module.min.js';
import { TIME, WIND } from './pack.js';
import { Chibi } from './chibi.js';
import { Beast, isBeastName } from './beast.js';
import { Particles } from './fx.js';
import { SETS } from './sets.js';
import { Mau } from './mau.js';
import { VAT, CANH } from './tap.js'; Object.assign(SETS, CANH); // đồ vật, bối cảnh riêng của từng tập
const SKYV = 'varying vec3 p; void main(){ p=normalize(position); vec4 q=projectionMatrix*mat4(mat3(modelViewMatrix))*vec4(position,1.); gl_Position=q.xyww; }';
const SKYF = `varying vec3 p; uniform vec3 a,b,c,s,sc; uniform float st,env; void main(){ float h=p.y; vec3 k=mix(b,a,smoothstep(.02,.55,h)); k=mix(c,k,smoothstep(-.06,.16,h)); float d=max(dot(p,normalize(s)),0.); k+=sc*(pow(d,220.)*1.6+pow(d,14.)*.28); if(st>0.){ vec2 g=floor(vec2(atan(p.x,p.z)*60.,h*60.)); float r=fract(sin(dot(g,vec2(12.98,78.2)))*43758.5); k+=step(.985,r)*st*smoothstep(.05,.4,h)*(.5+.5*r); } if(env>0.){ k=mix(c*.55,k,smoothstep(-.3,.05,h)); k+=sc*smoothstep(.93,.985,d)*3.; k+=vec3(.7,.8,1.)*smoothstep(.86,.95,dot(p,normalize(vec3(-.8,.35,.35))))*.9; } gl_FragColor=vec4(k,1.);
 #include <colorspace_fragment>
}`;
export const V3 = (...a) => new THREE.Vector3(...a);
const col = h => { const c = new THREE.Color(h); return c; };
export class Stage {
  constructor(canvas, o = {}) {
    this.canvas = canvas; const r = this.r = new THREE.WebGLRenderer({ canvas, antialias: !o.lite, alpha: !!o.alpha, powerPreference: 'high-performance', preserveDrawingBuffer: !!o.keep }); this.lite = !!o.lite; this.maxDpr = o.dpr || (o.lite ? 1.25 : 2);
    r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; r.toneMapping = THREE.NeutralToneMapping; r.toneMappingExposure = 1; this.scene = new THREE.Scene(); this.cam = new THREE.PerspectiveCamera(30, 1, .05, 90); this.look = V3(0, .6, 0); this.camTo = null; this.shake = 0;
    this.hemi = new THREE.HemisphereLight('#fff', '#fff', 1); this.sun = new THREE.DirectionalLight('#fff', 2); this.sun.castShadow = true; const m = this.lite ? 1024 : 2048; this.sun.shadow.mapSize.set(m, m); Object.assign(this.sun.shadow.camera, { left: -4.2, right: 4.2, top: 4.6, bottom: -2.6, near: .5, far: 22 }); this.sun.shadow.normalBias = .022; this.sun.shadow.bias = -.0004; this.sun.shadow.radius = 5; this.scene.add(this.hemi, this.sun, this.sun.target);
    const u = this.skyU = { a: { value: col('#6cc6f0') }, b: { value: col('#c9eef7') }, c: { value: col('#e8f7ef') }, s: { value: V3(1, 1, 1) }, sc: { value: col('#fff') }, st: { value: 0 }, env: { value: 0 } };
    this.sky = new THREE.Mesh(new THREE.SphereGeometry(50, 32, 20), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, depthTest: true, fog: false, uniforms: u, vertexShader: SKYV, fragmentShader: SKYF })); this.sky.frustumCulled = false; this.sky.renderOrder = -10; this.scene.add(this.sky);
    this.pmrem = new THREE.PMREMGenerator(r); this.fx = { add: new Particles(true), nor: new Particles(false) }; this.scene.add(this.fx.nor, this.fx.add); this.actors = {}; this.t = 0; this.setGroup = new THREE.Group(); this.scene.add(this.setGroup); this.sets = {}; this.ray = new THREE.Raycaster(); this.onframe = null; this.mau = new Mau(this); this.dung = 0; this.resize();
  }
  resize() { const w = this.canvas.clientWidth || 300, h = this.canvas.clientHeight || 200; if (w === this._w && h === this._h) return; this._w = w; this._h = h; this.dpr = Math.min(devicePixelRatio || 1, this.maxDpr); this.r.setPixelRatio(this.dpr); this.r.setSize(w, h, false); this.cam.aspect = w / h; this.fit(); const s = h * this.dpr / (2 * Math.tan(this.cam.fov * Math.PI / 360)); this.fx.add.material.uniforms.uS.value = this.fx.nor.material.uniforms.uS.value = s; }
  // màn dọc (điện thoại): lùi góc nhìn để vẫn thấy đủ nhân vật
  fit() { const a = this.cam.aspect, base = this.baseFov || 30; this.cam.fov = a >= 1.45 ? base : Math.min(62, 2 * Math.atan(Math.tan(base * Math.PI / 360) * Math.min(1.45 / a, 2.1)) * 180 / Math.PI); this.cam.updateProjectionMatrix(); }
  async load(name) { return this.sets[name] ||= Promise.resolve(SETS[name](this)).catch(e => { delete this.sets[name]; throw e; }); }
  async use(name) {
    const S = await this.load(name); if (this.moody) { this.moody = 0; WIND.value.set(0, 0, 0, 0); if (this.rain) this.rain.visible = false; this.set?.life?.storm(0); if (this.set === S) this.lightFor(S.sky); } if (this.set === S) return S; this.setGroup.clear(); this.setGroup.add(S.g); this.set = S; this.setName = name; this.lightFor(S.sky); this.thin(); return S;
  }
  lightFor(k) {
    const u = this.skyU; u.a.value.set(k.a); u.b.value.set(k.b); u.c.value.set(k.c); u.s.value.set(...k.sun); u.sc.value.set(k.sunCol || '#ffe6b8').multiplyScalar(k.glow ?? .6); u.st.value = k.stars || 0; this.sun.position.set(...k.sun).normalize().multiplyScalar(9); this.sunDir = this.sun.position.clone(); this.sun.color.set(k.sunCol || '#fff1d6'); this.sun.intensity = k.int ?? 2.4; this.hemi.color.set(k.hemi?.[0] || k.b); this.hemi.groundColor.set(k.hemi?.[1] || '#d8b58a'); this.hemi.intensity = k.hi ?? .95; this.scene.fog = k.fog ? new THREE.Fog(k.c, k.fog[0], k.fog[1]) : null; this.r.toneMappingExposure = k.exp ?? 1;
    const key = JSON.stringify(k); this.envs ||= {}; if (!this.envs[key]) { const s = new THREE.Scene(), m = this.sky.clone(); m.material = this.sky.material; u.env.value = 1; s.add(m); this.envs[key] = this.pmrem.fromScene(s, .035).texture; u.env.value = 0; } this.scene.environment = this.envs[key];
  }
  async actor(id, o = {}) { const n = o.m || id; const A = await (VAT[n] ? VAT[n](this, id, o) : (isBeastName(n) ? Beast : Chibi).load(n, { id, ...o })); this.actors[id] = A; A.userData.id = id; return A; }
  add(a) { this.scene.add(a); return a; }
  shot(c, snap) { // [x,y,z, nhìn x,y,z, fov]
    this.baseFov = c[6] || 30; this.fit(); if (snap) { this.cam.position.set(c[0], c[1], c[2]); this.look.set(c[3], c[4], c[5]); } }
  frame(dt) {
    dt = Math.min(dt, .1); const im = this.dung; this.dung = 0; this.mau.tan = this.mau.x = null; this.mau.chup = 0; if (!im) { this.t += dt; TIME.value = this.t; } this.resize(); if (!im) this.set?.update?.(dt, this.t); this.onframe?.(dt); if (!this.dung) for (const f of [this.fx.add, this.fx.nor]) f.update(dt); // dung: phim đang đứng hình, cả thế giới ngừng thở
    const s = this.shake > .001 ? this.shake : 0; this.shake *= Math.pow(.02, dt); const c = this.cam, P = c.position; if (s) { P.x += Math.sin(this.t * 61) * s * .05; P.y += Math.sin(this.t * 73) * s * .05; } c.lookAt(this.look);
    this.sun.target.position.set(this.look.x, 0, this.look.z); this.sun.position.copy(this.sunDir || V3(1, 2, 1)).add(this.sun.target.position); this.sky.position.copy(P); if (this.low && !this.r.shadowMap.autoUpdate) this.r.shadowMap.needsUpdate = (this._sf = (this._sf || 0) + 1) % 3 === 0; this.r.render(this.scene, c); this.mau.ve(c); if (s) { P.x -= Math.sin(this.t * 61) * s * .05; P.y -= Math.sin(this.t * 73) * s * .05; }
  }
  pick(x, y, list) { const b = this.canvas.getBoundingClientRect(); this.ray.setFromCamera(new THREE.Vector2((x - b.left) / b.width * 2 - 1, 1 - (y - b.top) / b.height * 2), this.cam); const h = this.ray.intersectObjects(list, true); return h[0]; }
  // chỉ chạy khi đang nhìn thấy
  run() { if (this.on) return; this.on = 1; let l = performance.now(), slow = 0, n = 0; const f = n1 => { if (!this.on) return; this.raf = requestAnimationFrame(f); if (n1 - l < (window.__fps ? 1000 / window.__fps : this.lite ? 30 : 0)) return; const dt = (n1 - l) / 1000; l = n1; if (document.hidden) return; this.frame(dt); n++; if (n > 30 && dt > .042 && !window.__fps) { if (++slow > 32) { slow = 0; this.easier(); } } else slow = Math.max(0, slow - .3); }; this.raf = requestAnimationFrame(f); }
  // máy chậm: giảm dần độ nét ⇒ tính bóng thưa hơn ⇒ bớt cỏ, lúa ⇒ bỏ bóng đổ
  easier() {
    if (this.maxDpr > 1) { this.maxDpr = Math.max(1, this.maxDpr - .35); this._w = 0; return; } const q = this.low = (this.low || 0) + 1, sm = this.r.shadowMap;
    this.set?.life?.ease(q); if (q === 1) sm.autoUpdate = false; else if (q === 2) { this.thin(); this.sun.shadow.mapSize.set(512, 512); this.sun.shadow.map?.dispose(); this.sun.shadow.map = null; } else if (q === 3) { this.maxDpr = .8; this._w = 0; } else if (q === 4) { this.sun.castShadow = false; }
  }
  thin() { this.set?.life?.ease(this.low || 0); if (this.low >= 2) this.setGroup.traverse(o => { if (o.isInstancedMesh && !o._thin && o.count > 60) { o._thin = 1; o.count = Math.ceil(o.count * .5); } }); }
  stop() { this.on = 0; cancelAnimationFrame(this.raf); }
}
