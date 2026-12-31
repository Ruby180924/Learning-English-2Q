// Vẽ thêm lên hình vừa vẽ xong: rút màu cả cảnh (trừ vài nhân vật), hình cảnh cũ tan vào cảnh mới. Chỉ chạy lúc phim gọi, bình thường không tốn gì
import * as THREE from '../vendor/three.module.min.js';
const VS = 'varying vec2 v; void main(){ v = uv; gl_Position = vec4(position.xy, 0., 1.); }';
const quad = (frag, U) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ transparent: true, depthTest: false, depthWrite: false, toneMapped: false, uniforms: U, vertexShader: VS, fragmentShader: frag })), s = new THREE.Scene(); m.frustumCulled = false; s.add(m); return { s, U }; };
const TRANG = new THREE.Color('#fffaf4'), DAT = new THREE.Color('#d9c6b8');
export class Mau {
  constructor(S) { this.S = S; this.x = this.tan = null; this.chup = this.co = 0; this.O = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); this.V = new THREE.Vector3(); this.kho = {}; }
  // chép hình đang có trên khung vẽ
  chep(ten) {
    const r = this.S.r, z = r.getDrawingBufferSize(new THREE.Vector2()); let t = this.kho[ten]; if (!t || t.image.width !== z.x || t.image.height !== z.y) { t?.dispose(); t = this.kho[ten] = new THREE.FramebufferTexture(z.x, z.y); t.minFilter = t.magFilter = THREE.LinearFilter; t.generateMipmaps = false; }
    r.copyFramebufferToTexture(t); return t;
  }
  phu(q) { const r = this.S.r, a = r.autoClear; r.autoClear = false; r.render(q.s, this.O); r.autoClear = a; }
  ve(cam) {
    const S = this.S, r = S.r;
    if (this.x) {
      const q = this.qx ||= quad(`varying vec2 v; uniform sampler2D t; uniform vec2 c; uniform float a, R, K; void main(){ vec3 k = texture2D(t, v).rgb; float d = length((v - c) * vec2(a, 1.)), g = smoothstep(R, R - .22, d) * smoothstep(K - .16, K, d), l = dot(k, vec3(.30, .59, .11)); vec3 m = mix(k, vec3(l * .92 + .05) * vec3(.94, .98, 1.06), g); float e = K > .001 && K < 3. ? exp(-pow((d - K) * 11., 2.)) * .75 : 0.; gl_FragColor = vec4(m + vec3(1., .86, .42) * e, 1.); }`, { t: { value: null }, c: { value: new THREE.Vector2() }, a: { value: 1 }, R: { value: 0 }, K: { value: 0 } });
      const p = this.V.copy(this.x.p).project(cam), U = q.U, x = cam.aspect, xa = 1.2 + Math.max(1, x) * 1.1, ez = u => { u = Math.min(1, Math.max(0, u)); return u * u * (3 - 2 * u); };
      U.t.value = this.chep('x'); U.c.value.set(p.x * .5 + .5, p.y * .5 + .5); U.a.value = x; U.R.value = ez(this.x.r) * xa; U.K.value = this.x.k ? ez(this.x.k) * xa : 0; this.phu(q);
      // vẽ lại các bạn còn màu: hình học trùng khít lượt vẽ trước nên khỏi xóa chiều sâu
      if (this.x.giu.length) { const L = [S.hemi, S.sun], G = this.x.giu, a = r.autoClear, m = r.shadowMap.autoUpdate; for (const o of [...G, ...L]) o.traverse(k => k.layers.enable(5)); const g = cam.layers.mask, k0 = [S.hemi.color.clone(), S.hemi.groundColor.clone(), S.sun.color.clone(), S.hemi.intensity], w = ez(this.x.r) * (1 - ez(this.x.k || 0)); S.hemi.color.lerp(TRANG, w * .9); S.hemi.groundColor.lerp(DAT, w * .85); S.sun.color.lerp(TRANG, w * .75); S.hemi.intensity *= 1 + w * .22; cam.layers.set(5); /* nền đã xám thì đèn trên người cũng thôi ám cam, da giữ đúng màu thường */ r.autoClear = false; r.shadowMap.autoUpdate = false; r.render(S.scene, cam); r.autoClear = a; r.shadowMap.autoUpdate = m; cam.layers.mask = g; S.hemi.color.copy(k0[0]); S.hemi.groundColor.copy(k0[1]); S.sun.color.copy(k0[2]); S.hemi.intensity = k0[3]; for (const o of G) o.traverse(k => k.layers.disable(5)); }
    }
    if (this.tan && this.kho.c) {
      const q = this.qc ||= quad('varying vec2 v; uniform sampler2D t; uniform vec2 c; uniform float a, u, w; void main(){ float e = u * u * (3. - 2. * u); vec3 k = texture2D(t, (v - .5) * (1. - e * .05) + .5).rgb; float d = length((v - c) * vec2(a, 1.)), R = e * (1.1 + a), b = w > .5 ? smoothstep(R - .03, R, d) : 1. - e, g = w > .5 ? exp(-pow((d - R) * 26., 2.)) * (1. - e) : 0.; gl_FragColor = vec4(mix(k, vec3(1., .80, .36), g), max(b, g)); }', { t: { value: null }, c: { value: new THREE.Vector2(.5, .5) }, a: { value: 1 }, u: { value: 0 }, w: { value: 0 } });
      const U = q.U; U.t.value = this.kho.c; U.u.value = this.tan.u; U.a.value = cam.aspect; U.w.value = this.tan.vong ? 1 : 0; if (this.tan.vong) U.c.value.set(...this.tan.vong); this.phu(q);
    }
    if (this.chup) { this.chep('c'); this.co = this.chup; }
  }
}
