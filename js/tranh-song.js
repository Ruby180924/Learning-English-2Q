// Tranh biết cử động trong các phần học: một hình gốc, một hình nhắm mắt và há miệng, vài hình tư thế. Cạc đồ hoạ trộn các hình theo thời gian thật:
// chớp mắt, nhép miệng theo độ to của giọng đọc, đầu và tóc áo đung đưa, đổi tư thế. Máy không có WebGL thì hiện hình tĩnh.
// Bảng tranh ở js/tranh-bai.js, cách vẽ ở docs/SACH-LAT.md.
import { url } from './ui.js';
import { level } from './speech.js';
import { HINH } from './tranh-bai.js';
import { MO } from './tranh-mo.js'; // tranh mờ hiện ngay trong lúc tranh rõ đang tải
const TINH = () => matchMedia('(prefers-reduced-motion:reduce)').matches, NM = 4, NG = 6, NK = 3;
const duong = t => url(t.includes('/') ? t : `img/sach/bai/${t}.webp`);
const VS = 'attribute vec2 p;varying vec2 s;void main(){s=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}';
const FS = `precision highp float;varying vec2 s;uniform sampler2D A,V,P,Q;uniform vec4 fit,mat[${NM}],kh[${NK}],dau[${NK}],gio[${NG}],gp[${NG}],than;uniform float t,lid[${NM}],open[${NK}],nod[${NK}],k,coV,xoay,mo;uniform vec2 day,vien;
float g(vec2 u,vec4 e){vec2 d=(u-e.xy)/e.zw;return exp(-dot(d,d));}float m(vec2 u,vec4 e){vec2 d=(u-e.xy)/e.zw;return clamp((1.25-dot(d,d))/.6,0.,1.);}
void main(){vec2 u=s*fit.zw+fit.xy;if(u.x<0.||u.y<0.||u.x>1.||u.y>1.){gl_FragColor=vec4(0.);return;}vec2 d=vec2(0.);
for(int i=0;i<${NG};i++){if(gp[i].z>0.){float f=6.2832*gp[i].z*t-gp[i].w*(u.x*6.+u.y*3.);d+=g(u,gio[i])*gp[i].xy*vec2(sin(f),cos(f*.93))*.00087;}}
for(int i=0;i<${NK};i++){float q=g(u,dau[i]),h=float(i)*1.9;d+=q*vec2(.0026*sin(1.7*t+h)+.0035*nod[i],.0026*sin(2.3*t+1.+h)+.0117*nod[i]);}
float b=g(u,than);d+=b*day;vec2 c=u-than.xy;d+=b*xoay*vec2(-c.y,c.x);vec2 w=clamp(u-d,.001,.999);
vec3 a=texture2D(A,w).rgb;if(coV>.5){vec3 v=texture2D(V,w).rgb;for(int i=0;i<${NK};i++)a=mix(a,v,m(w,kh[i])*open[i]);for(int i=0;i<${NM};i++){float y=mat[i].y-mat[i].w+2.1*mat[i].w*lid[i];a=mix(a,v,m(w,mat[i])*(lid[i]>.98?1.:clamp((y-w.y)*150.,0.,1.)));}}
a=mix(a,mix(texture2D(P,w).rgb,texture2D(Q,w).rgb,mo),k);vec2 f=vec2(1.)-vien+vien*smoothstep(0.,.1,u)*smoothstep(0.,.1,1.-u);f.y=u.y<.5?1.-vien.y+vien.y*smoothstep(0.,.03,u.y):f.y;gl_FragColor=vec4(a,1.)*f.x*f.y;}`;
const KHO = new Map(), anh = t => { const u = duong(t); if (!KHO.has(u)) { KHO.set(u, new Promise((r, j) => { const i = new Image(); i.onload = () => r(i); i.onerror = () => { KHO.delete(u); j(new Error('thiếu hình ' + t)); }; i.src = u; })); if (KHO.size > 40) KHO.delete(KHO.keys().next().value); } return KHO.get(u); };
export const nap = (...t) => t.forEach(x => [HINH[x]?.goc || x, HINH[x]?.v].forEach(y => y && anh(y).catch(() => { })));
const mem = x => x * x * (3 - 2 * x), kep = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
// cử động của thân theo việc đang làm: [ngang, dọc, xoay] theo giây
const DONG = {
  tho: t => [0, .004 * Math.sin(t * 1.9), 0], mung: t => [0, -.022 * Math.abs(Math.sin(t * 6)), .03 * Math.sin(t * 6)], nghi: t => [0, .003 * Math.sin(t * 2), .05 * Math.sin(t * 1.5)], chao: t => [0, 0, .035 * Math.sin(t * 5)],
  lac: t => [.014 * Math.sin(t * 10) * Math.exp(-t * .9), .004 * Math.sin(t * 2), 0], di: t => [.012 * Math.sin(t * 3), -.012 * Math.abs(Math.sin(t * 6)), .025 * Math.sin(t * 6)], chay: t => [.014 * Math.sin(t * 5), -.022 * Math.abs(Math.sin(t * 10)), .03 * Math.sin(t * 10)],
  nhay: t => [0, -.05 * Math.abs(Math.sin(t * 3.6)), 0], bay: t => [.018 * Math.sin(t * 1.5), .024 * Math.sin(t * 2.3), .045 * Math.sin(t * 1.5)], ngu: t => [0, .009 * Math.sin(t * 1.5), 0], an: t => [0, .008 * Math.sin(t * 9), .01 * Math.sin(t * 4.5)], mua: t => [.02 * Math.sin(t * 3.2), -.02 * Math.abs(Math.sin(t * 6.4)), .08 * Math.sin(t * 3.2)], rung: t => [.02 * Math.sin(t * 30) * Math.exp(-t * 4), 0, 0]
};
/** Dựng một bức tranh sống trong ô `host`. ten: tên trong HINH. o: { vua: thu vừa khung, nền mờ phía sau; cat: [x, y] chỗ phải thấy khi bị cắt; noi: i => độ há miệng thứ i; im: không nhép }
 *  Trả về { el, the(tư thế | null, giây), dong(kiểu cử động, giây), doi(tên), noi, tat() } */
export async function song(host, ten, o = {}) {
  const e = document.createElement('div'); e.className = 'tb' + (o.vua ? ' vua' : ''); let H = HINH[ten], tat = 0, raf; if (!H) throw new Error('chưa có tranh ' + ten); const goc = H.goc || ten;
  e.innerHTML = `<img class="tb-n" src="${duong(goc)}" alt=""${MO[goc] ? ` style="background:url(data:image/webp;base64,${MO[goc]}) 50% 50%/cover"` : ''}>`; const cu = [...host.querySelectorAll(':scope>.tb')]; host.prepend(e); cu.forEach(x => { e.before(x); x.classList.add('di'); setTimeout(() => x.remove(), 380); }); const nen = e.firstChild, cat = () => o.cat || H.cat || [.5, .45]; nen.style.objectPosition = cat().map(x => x * 100 + '%').join(' ');
  const c = document.createElement('canvas'), gl = TINH() ? null : c.getContext('webgl', { alpha: true, antialias: false, premultipliedAlpha: true }); let cur = null, sau = null, D = null, t0 = performance.now(), het = 0, chuKy = 0;
  if (!gl) return { el: e, the(p, ms) { clearTimeout(het); nen.src = duong(p ? H.the?.[p] || p : goc); if (p && ms) het = setTimeout(() => nen.src = duong(goc), ms * 1000); return this; }, dong() { return this; }, async doi(t) { H = HINH[t]; nen.src = duong(H.goc || t); return this; }, noi: null, nhip() { }, tat() { clearTimeout(het); e.remove(); } };
  const sh = (k, s) => { const x = gl.createShader(k); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(x)); return x; }, pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr); gl.useProgram(pr);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); const lo = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(lo); gl.vertexAttribPointer(lo, 2, gl.FLOAT, false, 0, 0);
  const U = {}, u = n => U[n] ??= gl.getUniformLocation(pr, n), T = new Map(), tex = async t => { if (!T.has(t)) T.set(t, anh(t).then(i => { if (tat) return null; const x = gl.createTexture(); gl.activeTexture(gl.TEXTURE7); gl.bindTexture(gl.TEXTURE_2D, x); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, i); for (const [a, b] of [[gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR]]) gl.texParameteri(gl.TEXTURE_2D, a, b); x.w = i.naturalWidth; x.h = i.naturalHeight; return x; })); return T.get(t); };
  ['A', 'V', 'P', 'Q'].forEach((n, i) => gl.uniform1i(u(n), i)); let tA, tV = null, tP = null, tQ = null, k = 0, kTo = 0, mo = 0, moTo = 0, mp = [0, 0, 0], nd = [0, 0, 0], last = t0, lid = [], Lx = 0, dg = 'tho', dt0 = t0, dHet = 0;
  const dat = async h => { const g = h.goc || (h === H ? goc : ''), a = await tex(g), v = h.v ? await tex(h.v) : null; return [a, v]; };
  const vecs = (n, L, N, rong = [9, 9, 1, 1]) => gl.uniform4fv(u(n), new Float32Array([...(L || []), ...Array(N)].slice(0, N).flatMap(x => x ? x.slice(0, 4) : rong)));
  const bo = () => { vecs('mat', H.mat, NM); vecs('kh', H.mieng, NK); vecs('dau', H.dau, NK); vecs('gio', H.gio, NG); vecs('gp', H.gio?.map(x => x.slice(4)), NG, [0, 0, 0, 0]); gl.uniform4fv(u('than'), new Float32Array(H.than || [.5, .55, .2, .42])); gl.uniform1f(u('coV'), tV ? 1 : 0); };
  try { [tA, tV] = await dat(H); } catch (x) { console.warn(x); } if (tat || !tA) return { el: e, the() { return this; }, dong() { return this; }, async doi() { return this; }, nhip() { }, tat() { e.remove(); } }; bo(); e.append(c);
  const A = {
    el: e, noi: o.noi || null, get ten() { return ten; },
    // đổi sang tư thế p rồi tự về sau s giây. Tư thế lạ thì bỏ qua
    the(p, s, kieu) { clearTimeout(het); const f = p && (H.the?.[p] || (p.includes('/') ? p : null)), my = ++chuKy; cur = f ? p : null; if (kieu || DONG[p]) A.dong(kieu || p, s); else if (!p) A.dong(null); if (!f) { kTo = 0; return A; } tex(f).then(x => { if (!x || my !== chuKy) return; if (k > .02) { tQ = x; tP ||= x; mo = 0; moTo = 1; } else { tP = tQ = x; mo = moTo = 0; } kTo = 1; if (s) het = setTimeout(() => A.the(null), s * 1000); }).catch(() => { }); return A; },
    dong(d, s) { dg = DONG[d] ? d : 'tho'; dt0 = performance.now(); dHet = s ? dt0 + s * 1000 : 0; return A; },
    // thay hẳn bức tranh gốc (cùng bối cảnh) bằng chuyển mờ
    async doi(t) { const N = HINH[t], g = N.goc || t; if (t === ten) return A; const x = await tex(g); if (!x || tat) return A; A.the(g.includes('/') ? g : duong0(g)); await new Promise(r => setTimeout(r, 420)); if (tat) return A; ten = t; H = N; [tA, tV] = await dat({ ...N, goc: g }); bo(); k = kTo = 0; chuKy++; nen.src = duong(g); return A; },
    nhip() { k = Math.min(k, .6); }, rung() { A.dong('rung', .8); },
    tat() { tat = 1; cancelAnimationFrame(raf); clearTimeout(het); gl.getExtension('WEBGL_lose_context')?.loseContext(); e.remove(); }
  }; const duong0 = g => `img/sach/bai/${g}.webp`;
  const ve = n => {
    if (tat) return; if (!e.isConnected) { if (A.da) return A.tat(); raf = requestAnimationFrame(ve); return; } A.da = 1; raf = requestAnimationFrame(ve); const W = e.clientWidth, h = e.clientHeight; if (!W || !h) return;
    const dt = Math.min(.1, (n - last) / 1000), t = (n - t0) / 1000, z = Math.min(2, devicePixelRatio || 1) * Math.min(1, 1400 / Math.max(W, h)); last = n; if (c.width !== Math.round(W * z) || c.height !== Math.round(h * z)) { c.width = Math.round(W * z); c.height = Math.round(h * z); } gl.viewport(0, 0, c.width, c.height);
    const tr = (x, to, s) => x + (to - x) * Math.min(1, dt * s);
    const ra = W / h, ri = tA.w / tA.h, pt = (H.pt || 1.015) + .012 * Math.sin(t * .42), [cx, cy] = cat(); let fw, fh; if (o.vua) { fw = ra > ri ? ra / ri : Math.max(ra / ri, o.rong || 1); fh = fw * ri / ra; } else { fw = Math.min(1, ra / ri); fh = Math.min(1, ri / ra); const G = o.gan || H.gan || 1; fw /= G; fh /= G; } fw /= pt; fh /= pt; const le = (f, c) => f >= 1 ? (1 - f) / 2 : kep(c - f / 2, 0, 1 - f); let ly = le(fh, cy); if (A.len) { A._l = tr(A._l ?? 0, Math.max(0, A.len(fh)), 6); ly = A._l; } gl.uniform4f(u('fit'), le(fw, cx), ly, fw, fh); gl.uniform2f(u('vien'), fw > 1.02 ? 1 : 0, fh > 1.02 || ly > .01 && A.len ? 1 : 0);
    k = Math.abs(kTo - k) < .01 ? kTo : tr(k, kTo, H.lap && !cur ? 34 : 13); mo = tr(mo, moTo, 13); if (moTo && mo > .985) { tP = tQ; mo = moTo = 0; }
    for (let i = 0; i < NK; i++) { const m = o.im || !H.mieng?.[i] ? 0 : kep((A.noi ? A.noi(i, t) : (i === (H.noi || 0) ? level() : 0)) * 1.25); mp[i] = tr(mp[i], m, 22); nd[i] = tr(nd[i], m, 4); } const q = mp.map(x => { const y = mem(kep((x - .1) / .6)); return H.ho ? 1 - y : y; }); // ho: hình gốc vẽ miệng đang mở
    if (t > Lx) { Lx = t + 2.2 + Math.random() * 3; lid = (H.mat || []).map((_, i) => t + i * .37 % 1.1); } const L = Array.from({ length: NM }, (_, i) => lid[i] == null ? 0 : kep((1 - Math.abs(t - lid[i] - .12) / .12) * 1.5));
    if (H.lap && !cur) { const [a, b] = H.lap, y = t % (a + b); const x = T.get(H.the.lap); if (!x) tex(H.the.lap).then(x => { tP = tQ = x; }).catch(() => { }); kTo = y > a ? 1 : 0; if (H.lap[2]) k = (1 - Math.cos(t / H.lap[2] * 6.283)) / 2; } else if (H.lap && !cur) kTo = 0;
    if (dHet && n > dHet) { dg = 'tho'; dHet = 0; } const [dx, dy, xo] = DONG[dg]((n - dt0) / 1000);
    [[tA, 0], [tV || tA, 1], [tP || tA, 2], [tQ || tP || tA, 3]].forEach(([x, i]) => { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, x); });
    gl.uniform1f(u('t'), t); gl.uniform1fv(u('lid'), L); gl.uniform1fv(u('open'), q); gl.uniform1fv(u('nod'), nd); gl.uniform1f(u('k'), tP ? mem(k) : 0); gl.uniform1f(u('mo'), mem(mo)); gl.uniform2f(u('day'), dx, dy); gl.uniform1f(u('xoay'), xo); gl.drawArrays(gl.TRIANGLES, 0, 3);
  }; raf = requestAnimationFrame(ve); Object.values(H.the || {}).forEach(x => anh(x).catch(() => { })); return A;
}
/** Vai diễn thay cho nhân vật 3D ở các phần học: nhận đúng tên việc mà nhân vật 3D đang dùng (cheer, think, wave, talk...) */
const VIEC = { cheer: ['mung', 'mung'], jump: ['mung', 'mung'], clap: ['mung', 'mung'], think: ['nghi', 'nghi'], sit: ['nghi', 'nghi'], wave: ['chao', 'chao'], point: ['chi', 'tho'], scared: ['nghi', 'lac'] };
export const vai = A => ({ act: 'idle', action(a) { this.act = a; const v = VIEC[a]; if (v) A.the(v[0], 0, v[1]); else A.the(null); return this; }, face() { return this; }, get tranh() { return A; } });
