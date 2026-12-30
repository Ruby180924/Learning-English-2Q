// Tai và miệng của app: cắt tiếng thu sẵn, đọc chậm giữ nguyên giọng, nghe em nói, chấm rộng tay, thu tiếng để tự nghe (chỉ nằm trong bộ nhớ)
import { audioOn, url, dict, dictOf, artOf, stopSound, speak, norm, wait, h, ic, sfx } from './ui.js';

/* ---------- 1. Tiếng thu sẵn: lấy đúng đoạn cần dùng, có cả đường bao âm lượng ---------- */
const files = {}, clips = new Map(); addEventListener('ep', () => { clips.clear(); for (const k in files) delete files[k]; }); // sang tập khác: bỏ tiếng của tập cũ
function frame(u, i) { // đầu khung MP3
  if (u[i] !== 255 || (u[i + 1] & 224) !== 224) return null; const v = u[i + 1] >> 3 & 3, l = u[i + 1] >> 1 & 3, br = u[i + 2] >> 4, s = u[i + 2] >> 2 & 3; if (l !== 1 || !br || br === 15 || s === 3 || v === 1) return null;
  const R = [44100, 48000, 32000][s] / (v === 3 ? 1 : v === 2 ? 2 : 4), B = (v === 3 ? [0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320] : [0, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160])[br], n = v === 3 ? 1152 : 576; return { R, n, len: Math.floor(n / 8 * B * 1000 / R) + (u[i + 2] >> 1 & 1) };
}
const file = p => files[p] ||= fetch(url(p)).then(r => { if (!r.ok) throw Error(p); return r.arrayBuffer(); }).then(b => {
  const u = new Uint8Array(b); let i = 0; if (u[0] === 73 && u[1] === 68 && u[2] === 51) i = 10 + (u[6] << 21 | u[7] << 14 | u[8] << 7 | u[9]); while (i < u.length - 4 && !frame(u, i)) i++;
  const f0 = frame(u, i), at = []; if (!f0) throw Error('mp3'); let skip = 0; const t = String.fromCharCode(...u.subarray(i, i + Math.min(f0.len, 200))), x = Math.max(t.indexOf('Info'), t.indexOf('Xing')); if (x > 0) { const q = i + x + 120 + 21; skip = (u[q] << 4 | u[q + 1] >> 4) + 529; i += f0.len; }
  for (let f; i < u.length - 4 && (f = frame(u, i)); i += f.len) at.push(i); at.push(Math.min(i, u.length)); return { u, at, skip, R: f0.R, n: f0.n };
}).catch(e => { delete files[p]; throw e; });
async function cut(p, off, dur) {
  const f = await file(p), ac = audioOn(), s0 = Math.max(0, off) * f.R + f.skip, i0 = Math.max(0, Math.floor(s0 / f.n) - 3), i1 = Math.min(f.at.length - 1, Math.ceil((s0 + dur * f.R) / f.n) + 2), b = await ac.decodeAudioData(f.u.slice(f.at[i0], f.at[i1]).buffer);
  const a = Math.min(b.length - 1, Math.round((s0 - i0 * f.n) / f.R * b.sampleRate)), n = Math.max(1, Math.min(b.length - a, Math.round(dur * b.sampleRate))), o = ac.createBuffer(1, n, b.sampleRate), d = b.getChannelData(0).slice(a, a + n), e = Math.min(n >> 1, 200); for (let k = 0; k < e; k++) { d[k] *= k / e; d[n - 1 - k] *= k / e; } o.copyToChannel(d, 0); return o;
}
// âm lượng (và độ xì) từng 10 mili giây
export function analyse(buf) {
  const d = buf.getChannelData(0), w = Math.round(buf.sampleRate / 100), n = Math.floor(d.length / w), env = new Float32Array(n), his = new Float32Array(n); let mx = 1e-4;
  for (let i = 0; i < n; i++) { let s = 0, q = 0; for (let j = i * w + 1; j < (i + 1) * w; j++) { s += d[j] * d[j]; const k = d[j] - d[j - 1]; q += k * k; } env[i] = Math.sqrt(s / w); his[i] = s > 1e-7 ? q / s : 0; mx = Math.max(mx, env[i]); } for (let i = 0; i < n; i++) env[i] = Math.min(1, env[i] / mx); return { buf, env, his, dur: buf.duration, peak: mx };
}
const place = s => { if (s.beat) return [`audio/${dict.ep}/${s.lv}-v.mp3`, Math.max(0, s.beat.q - .04), s.beat.d + .14]; const k = s.w && norm(s.w).replace(/^'|'$/g, ''), D = k ? dictOf('w', k) : dict, a = s.x != null ? D.x[s.x] : k ? D.w[k] : null; return a ? [`audio/${D.ep}/${s.x != null ? 'extra' : 'words'}.mp3`, a[0], a[1]] : null; };
export const has = s => !!place(s);
export async function clipOf(s) { const p = place(s); if (!p) return null; const k = p.join('|'); if (!clips.has(k)) { if (clips.size > 60) clips.delete(clips.keys().next().value); clips.set(k, cut(...p).then(analyse).catch(e => { clips.delete(k); console.warn('Không cắt được tiếng', e); return null; })); } return clips.get(k); }
// kéo dài mà không đổi giọng: ghép các mẩu 40 ms ở chỗ khớp sóng nhất
export function stretch(buf, rate) {
  if (Math.abs(rate - 1) < .02) return buf; const ac = audioOn(), x = buf.getChannelData(0), sr = buf.sampleRate, G = Math.round(sr * .04) & ~1, H = G >> 1, F = Math.round(sr * .009), N = Math.floor(x.length / rate), y = new Float32Array(N + G), win = new Float32Array(G); for (let i = 0; i < G; i++) win[i] = .5 - .5 * Math.cos(2 * Math.PI * i / G); let prev = 0;
  for (let o = 0; o < N; o += H) { let c = Math.round(o * rate), best = c, bs = -1e9; if (o) { const want = prev + H; for (let k = -F; k <= F; k += 3) { const a = c + k; if (a < 0 || a + G >= x.length || want + H >= x.length) continue; let s = 0; for (let j = 0; j < H; j += 4) s += x[a + j] * x[want + j]; if (s > bs) { bs = s; best = a; } } } prev = best; for (let j = 0; j < G; j++) y[o + j] += (x[best + j] || 0) * (o || j >= H ? win[j] : 1); }
  const b = ac.createBuffer(1, N, sr); b.copyToChannel(y.subarray(0, N), 0); return b;
}

/* ---------- 2. Phát tiếng: biết đang ở chữ nào, to nhỏ ra sao ---------- */
let now = null, gen = 0;
export function hush() { gen++; stopSound(); const n = now; now = null; if (n) { try { n.s.stop(); } catch { } n.end(false); } }
const clock = ac => ac.state === 'running' ? ac.currentTime : performance.now() / 1000;
export const level = () => { if (!now) return 0; const t = now.map(clock(now.ac) - now.t0); return t < 0 ? 0 : now.c.env[Math.floor(t * 100)] || 0; };
export const playing = () => !!now;
const part = (c, a, z) => { const sr = c.buf.sampleRate, i = Math.floor(a * sr), n = Math.max(1, Math.floor((z - a) * sr)), b = audioOn().createBuffer(1, n, sr); b.copyToChannel(c.buf.getChannelData(0).slice(i, i + n), 0); return b; };
// c = kết quả analyse(). o.tail = { at, rate }: từ mốc at trở đi kéo dài ra (âm cuối)
export function play(c, o = {}) {
  hush(); const ac = audioOn(); if (ac.state !== 'running') ac.resume?.().catch?.(() => { }); const from = o.from || 0, to = Math.min(o.to ?? c.dur, c.dur), rate = o.rate || 1, T = o.tail && o.tail.at < to ? o.tail : null, cutAt = T ? Math.max(from, T.at) : to; let b = stretch(from > 0 || cutAt < c.dur ? part(c, from, cutAt) : c.buf, rate); const d1 = b.duration, map = t => t < d1 || !T ? t * rate + from : (t - d1) * T.rate + cutAt;
  if (T) { const q = stretch(part(c, cutAt, to), T.rate), x = b.getChannelData(0), y = q.getChannelData(0), f = Math.min(160, x.length, y.length), z = new Float32Array(x.length + y.length - f); z.set(x); for (let i = 0; i < y.length; i++) { const j = x.length - f + i; z[j] = i < f ? x[j] * (1 - i / f) + y[i] * i / f : y[i]; } b = ac.createBuffer(1, z.length, b.sampleRate); b.copyToChannel(z, 0); }
  const s = ac.createBufferSource(), g = ac.createGain(); g.gain.value = o.vol ?? 1; s.buffer = b; s.connect(g).connect(ac.destination); const live = ac.state === 'running'; s.start();
  return new Promise(r => { const me = now = { s, ac, c, map, t0: clock(ac) + .01, end(k = true) { if (me.x) return; me.x = 1; clearTimeout(me.tm); try { s.stop(); } catch { } if (now === me) now = null; o.ontime?.(-1); r(k); } }; s.onended = () => me.end(); me.tm = setTimeout(() => me.end(), (b.duration + (live ? .5 : .1)) * 1000); if (o.ontime) { const f = () => { if (me.x) return; o.ontime(Math.max(0, map(clock(ac) - me.t0))); requestAnimationFrame(f); }; f(); } });
}
// âm cuối nằm ở đâu trong tiếng thu: { a, z } giây
export function tailOf(c, kind) {
  const { env, his } = c; let z = env.length; while (z > 0 && env[z - 1] < .05 && !(his[z - 1] > .3 && env[z - 1] > .015)) z--; const run = m => { let e = z, miss = 0, i = z - 1, hit = 0; for (; i > 0; i--) { if (his[i] > m) { hit = 1; miss = 0; e = i; } else if (hit && ++miss > 3) break; else if (!hit && z - i > 45) break; } return hit ? e : z - 16; };
  let a = kind === 's' ? run(.3) : kind === 't' ? run(.2) - 5 : kind === 'id' ? run(.3) - 3 : z - 17; if (kind === 'id' && z - a < 20) a = z - 36; a = Math.max(5, Math.min(a, z - 6)); return { a: a / 100, z: Math.min(c.dur, z / 100 + .05) };
}
const syl = w => Math.max(1, (w.toLowerCase().replace(/[^a-z]/g, '').replace(/e$/, '').match(/[aeiouy]+/g) || []).length) + .45 + w.length * .05;
export function wordTimes(text, env) { // không có mốc sẵn thì chia theo âm tiết, khớp chỗ nghỉ với dấu câu
  const W = text.split(/\s+/).filter(Boolean); let a = 0, z = env.length; while (a < z && env[a] < .09) a++; while (z > a && env[z - 1] < .09) z--; const P = [[]]; W.forEach((w, i) => { P.at(-1).push(i); if (/[.,!?;:]["']?$/.test(w) && i < W.length - 1) P.push([]); });
  const gap = []; for (let i = a, s = -1; i <= z; i++) { if (i < z && env[i] < .08) { if (s < 0) s = i; } else if (s >= 0) { if (i - s >= 6) gap.push([s, i]); s = -1; } } const G = gap.sort((p, q) => q[1] - q[0] - p[1] + p[0]).slice(0, P.length - 1).sort((p, q) => p[0] - q[0]), seg = G.length === P.length - 1 ? P.map((_, i) => [i ? G[i - 1][1] : a, i < G.length ? G[i][0] : z]) : null, out = [];
  (seg ? P : [W.map((_, i) => i)]).forEach((I, k) => { const [s, e] = seg ? seg[k] : [a, z], L = I.map(i => syl(W[i])), T = L.reduce((p, q) => p + q, 0); let c = 0; I.forEach((i, j) => { out[i] = [(s + (e - s) * c / T) / 100, (s + (e - s) * (c + L[j]) / T) / 100]; c += L[j]; }); }); return out;
}
// chỗ lặng nhất quanh mốc t, để cắt giữa hai chữ mà không dính đuôi chữ trước
const calm = (env, t) => { let b = Math.round(t * 100), i = Math.max(0, b - 13); for (const z = Math.min(env.length - 1, b + 13), m = [9]; i <= z; i++) if (env[i] <= m[0]) { m[0] = env[i]; b = i; } return b / 100; };
// nói một câu: { beat, lv } | { x: mã } | { w: từ }, kèm t = chữ. onword(i): chữ đang đọc, -1 khi xong. o.skip = n: bỏ n chữ đầu
export async function say(s, o = {}) {
  hush(); const my = gen, text = s.t || s.beat?.en || s.w || ''; const c = await clipOf(s); if (my !== gen) return false; const sk = o.skip || 0; if (!c) { const W = text.split(/\s+/).filter(Boolean).slice(sk); let i = 0; const iv = o.onword && setInterval(() => { if (my === gen && i < W.length) o.onword(i++); }, 340 / (o.rate || 1)); await speak(W.join(' '), { rate: .85 * (o.rate || 1) }); clearInterval(iv); if (my === gen) o.onword?.(-1); return my === gen; }
  const T = (o.onword || sk) && (s.beat ? s.beat.w.map(w => [w[0] + .04, w[1] + .04]) : wordTimes(text, c.env)); let cur = -2; const r = await play(c, { ...o, ...(sk ? { from: calm(c.env, T[sk][0]) } : {}), ontime: t => { o.ontime?.(t); if (!T || !o.onword) return; let i = -1; if (t >= 0) T.forEach((w, j) => { if (t >= w[0] - .03) i = j; }); if (i !== cur) { cur = i; o.onword(i < 0 ? -1 : i - sk); } } }); return r;
}

/* ---------- 3. Chấm nói: rộng tay với trẻ em Việt Nam ---------- */
const NUM = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split(' '), TEN = { 30: 'thirty', 40: 'forty', 50: 'fifty', 60: 'sixty', 70: 'seventy', 80: 'eighty', 90: 'ninety', 100: 'hundred', 1000: 'thousand' };
const SAME = ['two too to', 'four for', 'eight ate', 'one won', 'i eye aye', 'see sea', 'no know', 'there their', 'right write', 'here hear', 'hi high', 'by buy bye', 'our hour', 'be bee', 'meet meat', 'son sun', 'blue blew', 'red read', 'new knew', 'road rode rod', 'week weak', 'would wood', 'flew flu', 'armour armor', 'iron ion aaron irene', 'giong young yong john jong gion zong zhong dong song yung jung', 'quan kwan quang won one juan', 'queenie queeny queen', 'quy we key quee wee kwee', 'hush hash', 'soc sock shock', 'phu foo fu', 'bamboo bambu', 'horse hoarse', 'breathe breath', 'okay ok', 'mother mom mum', 'please pleas'].map(s => new Set(s.split(' ')));
const SHORT = { "i'm": 'i am', "can't": "can't", cannot: "can't", "it's": 'it is', "he's": 'he is', "she's": 'she is', "that's": 'that is', "don't": "don't", "let's": "let's", "i'll": 'i will', "what's": 'what is', "you're": 'you are', "we're": 'we are', "they're": 'they are', gonna: 'going to', wanna: 'want to' };
const LITE = new Set('a an the of is am are to and i it in on at so but some my our me was were'.split(' '));
export const wordsOf = t => norm(String(t).replace(/(\d+)/g, (_, n) => +n <= 20 ? NUM[n] : TEN[n] || n).replace(/can not/gi, "can't")).split(' ').filter(Boolean);
const lev = (a, b) => { const m = [...Array(b.length + 1).keys()]; for (let i = 1; i <= a.length; i++) { let p = m[0]; m[0] = i; for (let j = 1; j <= b.length; j++) { const t = m[j]; m[j] = Math.min(m[j] + 1, m[j - 1] + 1, p + (a[i - 1] === b[j - 1] ? 0 : 1)); p = t; } } return m[b.length]; }, like = (a, b) => 1 - lev(a, b) / Math.max(a.length, b.length, 1);
// khung âm: gộp các âm trẻ Việt hay lẫn (th/t/d, sh/s, ch/tr, r/z/gi, v/w/b)
const bone = w => w.replace(/'/g, '').replace(/^kn/, 'n').replace(/^wr/, 'r').replace(/^wh/, 'w').replace(/igh/g, 'i').replace(/ph|gh$/g, 'f').replace(/gh/g, '').replace(/tch|ch|tr/g, 'C').replace(/sh|ti(?=on)/g, 's').replace(/th/g, 't').replace(/ck|q|c(?![eiyC])/g, 'k').replace(/c/g, 's').replace(/x/g, 'ks').replace(/dge?|j|g(?=[eiy])/g, 'd').replace(/z/g, 's').replace(/[vb]/g, 'f').replace(/([aeiou])[rwy]?e?$/g, '$1').replace(/e$/, '').replace(/ee|ea|ie|ey|y/g, 'i').replace(/oo|ou|ow|u/g, 'u').replace(/ai|ay|a/g, 'a').replace(/oa|o/g, 'o').replace(/(.)\1+/g, '$1').replace(/d/g, 't'), open = k => k.replace(/[^aeiou]+$/, '');
export function alike(a, b) { // 0..1
  if (a === b || SAME.some(s => s.has(a) && s.has(b))) return 1; const p = bone(a), q = bone(b); if (p === q) return .93; const o = open(p), k = open(q); if (o && o.length > 1 && o === k) return .66; if (a.length > 3 && (a.startsWith(b) || b.startsWith(a)) && b.length > 2) return .64; if ((p.startsWith(q) || q.startsWith(p)) && Math.min(p.length, q.length) > 1) return .62; return Math.max(like(a, b), like(p, q) * .95) * .95;
}
export function grade(target, heard) {
  const T = String(target).split(/\s+/).filter(w => /[a-z0-9]/i.test(w)), parts = T.map(w => { const k = wordsOf(w)[0] || ''; return (SHORT[k] || k).split(' '); }), H = [].concat(heard || []).map(x => wordsOf(x).flatMap(w => (SHORT[w] || w).split(' '))); let best = null;
  for (const h of H.length ? H : [[]]) {
    const A = parts.flatMap((p, i) => p.map(w => [w, i])), n = A.length, m = h.length, D = Array.from({ length: n + 1 }, () => new Float32Array(m + 1)), S = A.map(([w]) => h.map(x => alike(w, x))); for (let i = 1; i <= n; i++) for (let j = 1; j <= m; j++) D[i][j] = Math.max(D[i - 1][j], D[i][j - 1], D[i - 1][j - 1] + (S[i - 1][j - 1] >= .45 ? S[i - 1][j - 1] : 0));
    const got = new Array(n).fill(0); for (let i = n, j = m; i > 0 && j > 0;) { const s = S[i - 1][j - 1]; if (s >= .45 && Math.abs(D[i][j] - D[i - 1][j - 1] - s) < 1e-4) { got[i - 1] = s; i--; j--; } else if (D[i][j] === D[i - 1][j]) i--; else j--; }
    const words = T.map((w, i) => { const q = A.map((a, k) => a[1] === i ? got[k] : null).filter(v => v != null), v = q.reduce((a, b) => a + b, 0) / (q.length || 1), lite = parts[i].every(p => LITE.has(p)); return { w, v, lite, state: v >= .86 ? 'good' : v >= .5 || lite && m ? 'near' : 'miss' }; }), W = words.map(w => w.lite ? .35 : 1), score = m ? words.reduce((a, w, i) => a + W[i] * (w.state === 'good' ? 1 : w.state === 'near' ? .62 : 0), 0) / (W.reduce((a, b) => a + b, 0) || 1) : 0; if (!best || score > best.score) best = { score, words, text: h.join(' ') };
  }
  const core = best.words.filter(w => !w.lite); best.state = best.score >= .84 && !core.some(w => w.state === 'miss') && core.filter(w => w.state === 'near').length <= core.length / 5 ? 'good' : best.score >= .48 ? 'near' : 'again'; best.ok = best.state !== 'again'; return best;
}

/* ---------- 4. Nghe em nói ---------- */
const SR = window.SpeechRecognition || window.webkitSpeechRecognition, allowed = () => { try { const p = document.permissionsPolicy || document.featurePolicy; return p?.allowsFeature ? p.allowsFeature('microphone') : true; } catch { return true; } };
export const ear = { sr: !!SR, mic: !!(navigator.mediaDevices?.getUserMedia && window.MediaRecorder), get mode() { return !allowed() ? 'self' : this.sr ? 'sr' : this.mic ? 'mic' : 'self'; } };
const both = () => ear.mic && !matchMedia('(pointer:coarse)').matches; // điện thoại chỉ cho một chỗ dùng micro
let mlv = 0, stopNow = null; export const micLevel = () => mlv; export const stopListening = () => stopNow?.();
export async function record(o = {}) { // thu một câu, tự dừng khi em nói xong; trả { clip, dur } hoặc { err }
  let st, ac, an, src, raf; const off = () => { cancelAnimationFrame(raf); mlv = 0; try { src?.disconnect(); } catch { } st?.getTracks().forEach(t => t.stop()); };
  try { st = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, autoGainControl: true, noiseSuppression: false } }); } catch (e) { if (e.name !== 'NotReadableError') ear.mic = false; return { err: 'blocked' }; }
  if (o.signal?.off || o.gate && !o.gate()) { off(); return { err: 'stop' }; } ac = audioOn(); an = ac.createAnalyser(); an.fftSize = 1024; src = ac.createMediaStreamSource(st); src.connect(an); const buf = new Float32Array(an.fftSize), R = new MediaRecorder(st), D = []; R.ondataavailable = e => e.data.size && D.push(e.data); const done = new Promise(r => R.onstop = r); R.start(200); o.onstart?.(); const t0 = performance.now(); let heard = 0, last = t0;
  const end = () => { if (R.state !== 'inactive') R.stop(); }; if (!o.quietly) stopNow = end; o.signal && (o.signal.end = end);
  const f = () => { an.getFloatTimeDomainData(buf); let s = 0; for (const v of buf) s += v * v; const l = Math.min(1, Math.sqrt(s / buf.length) * 9); mlv += (l - mlv) * (l > mlv ? .6 : .18); const t = performance.now(); if (l > .16) { heard = heard || t; last = t; } if (!o.signal && (t - t0 > (o.max || 7) * 1000 || heard && t - last > 1200)) return end(); raf = requestAnimationFrame(f); }; f();
  await done; off(); try { const c = analyse(await ac.decodeAudioData(await new Blob(D, { type: R.mimeType }).arrayBuffer())); let a = 0, z = c.env.length; while (a < z && c.env[a] < .06) a++; while (z > a && c.env[z - 1] < .05) z--; return { clip: c, from: Math.max(0, a / 100 - .1), to: Math.min(c.dur, z / 100 + .15), silent: !heard }; } catch { return { err: 'decode' }; }
}
// nghe và chấm. Kết quả: { ok, text, words, score, state, why, take }; why: '' | 'silent' | 'blocked'
const permit = () => navigator.permissions?.query ? navigator.permissions.query({ name: 'microphone' }).then(p => p.state, () => 'prompt') : Promise.resolve('prompt');
export async function listen(target, o = {}) {
  if (!SR || !ear.sr || !allowed()) return { ok: false, why: 'blocked', text: '', words: [], score: 0, state: 'again' }; const pm = await permit(); if (pm === 'denied') { ear.sr = ear.mic = false; return { ok: false, why: 'blocked', text: '', words: [], score: 0, state: 'again' }; }
  return new Promise(res => {
    let R, over = false, got = [], part = '', began = false, sig = {}, take = null, tm, tb; const max = o.max || 9000;
    const end = async why => { if (over) return; over = true; clearTimeout(tm); clearTimeout(tb); mlv = 0; stopNow = null; try { R.abort(); } catch { } sig.off = 1; sig.end?.(); const t = take && await Promise.race([take, wait(900)]); if (why === 'blocked' || why === 'stop') { if (why === 'blocked') ear.sr = false; return res({ ok: false, why, text: '', words: [], score: 0, state: 'again' }); } const all = got.length ? got : part ? [part] : [], g = grade(target, all); res({ ...g, text: all[0] || '', ok: g.ok, why: all.length ? '' : 'silent', take: t?.clip ? t : null }); };
    try { R = new SR(); } catch { return end('blocked'); } R.lang = 'en-US'; R.interimResults = true; R.maxAlternatives = 5; R.continuous = false;
    tb = setTimeout(() => !began && end('blocked'), pm === 'granted' ? 3500 : 12000); // có máy bấm nghe mà không báo gì cả
    R.onstart = R.onaudiostart = () => { if (began) return; began = true; o.onstart?.(); tm = setTimeout(() => { try { R.stop(); } catch { } setTimeout(() => end(), 1600); }, max); if (both()) take = record({ quietly: 1, signal: sig }); }; R.onspeechstart = () => { if (!take) mlv = .55; o.onvoice?.(true); }; R.onspeechend = () => { if (!take) mlv = 0; o.onvoice?.(false); };
    R.onresult = e => { let fin = [], s = ''; for (let i = 0; i < e.results.length; i++) { const r = e.results[i]; s += (s ? ' ' : '') + r[0].transcript; if (r.isFinal) for (let k = 0; k < r.length; k++) fin[k] = ((fin[k] ?? fin[0] ?? '') + ' ' + r[k].transcript).trim(); } part = s; if (!take) mlv = .35 + Math.random() * .4; o.onpartial?.(s, grade(target, s)); if (fin.length) { got = fin; const g = grade(target, got); if (g.state === 'good' || !R.continuous) end(); } };
    R.onerror = e => end(/not-allowed|service|network|capture|language/.test(e.error) ? 'blocked' : 'silent'); R.onend = () => end(); stopNow = () => { if (!began) return end('stop'); try { R.stop(); } catch { } setTimeout(() => end(), 1500); }; try { R.start(); } catch { end('blocked'); }
  });
}
// thời gian xì hơi ở cuối câu em vừa thu, tính bằng giây (âm s)
export function hissAt(t) { const { his, env } = t.clip; let z = Math.round(t.to * 100) - 1, n = 0, miss = 0; for (let i = z; i > t.from * 100 && miss < 14; i--) { if (his[i] > .28 && env[i] > .025) { n++; miss = Math.min(miss, 6); } else miss++; } return n / 100; }

/* ---------- 5. Nút nói: mặt trống đồng, tia trống dài theo tiếng em ---------- */
export const drumMic = (o = {}) => { // o.press()
  const e = h(`<div class="k-mic" data-st="idle"><svg class="k-mic-r" viewBox="0 0 200 200" aria-hidden="true">${Array.from({ length: 14 }, (_, i) => `<g transform="rotate(${(i * 360 / 14).toFixed(2)} 100 100)"><path d="M100 4 110.500 36h-21z" style="--i:${i}"/></g>`).join('')}</svg><button class="k-mic-b" type="button" aria-label="${o.label || 'Nói'}">${ic('mic')}</button></div>`), b = e.querySelector('.k-mic-b'); let raf, on = true, k = 0, seen = false; b.onclick = () => o.press?.();
  const f = () => { if (!on || seen && !e.isConnected) return; seen ||= e.isConnected; raf = requestAnimationFrame(f); const st = e.dataset.st; if (st !== 'rec') { if (k) e.style.setProperty('--k', k = 0); return; } k += (mlv - k) * .35; e.style.setProperty('--k', k.toFixed(3)); }; f(); return { el: e, b, set st(v) { e.dataset.st = v; b.innerHTML = ic(v === 'rec' ? 'check' : 'mic'); b.setAttribute('aria-label', v === 'rec' ? 'Em nói xong rồi' : o.label || 'Nói'); b.disabled = v === 'busy'; }, get st() { return e.dataset.st; }, off() { on = false; cancelAnimationFrame(raf); } };
};
const FACE = { good: ['#5fb944', '<path d="M27 40q6-9 12 0M61 40q6-9 12 0" stroke-width="5.500"/><path d="M31 56q19 24 38 0z" fill="#fff" stroke="none"/>'], near: ['#ffc02e', '<circle cx="34" cy="41" r="5" fill="currentColor" stroke="none"/><circle cx="66" cy="41" r="5" fill="currentColor" stroke="none"/><path d="M36 60q14 11 28 0" stroke-width="5.500"/>'], again: ['#43aee0', '<circle cx="34" cy="43" r="5" fill="currentColor" stroke="none"/><circle cx="66" cy="43" r="5" fill="currentColor" stroke="none"/><ellipse cx="50" cy="63" rx="6" ry="7" fill="currentColor" stroke="none"/><path d="M80 30a24 24 0 0 1 0 38" stroke-width="5"/>'] };
export const face = (k, s = 64) => `<svg class="k-fc" width="${s}" height="${s}" viewBox="0 0 100 100" aria-hidden="true" style="color:${k === 'near' ? '#5b3b00' : '#12324a'}"><circle cx="50" cy="53" r="42" fill="#0002"/><circle cx="50" cy="49" r="42" fill="${FACE[k][0]}"/><ellipse cx="38" cy="22" rx="16" ry="7" fill="#fff" opacity=".45" transform="rotate(-18 38 22)"/><g fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">${FACE[k][1]}</g></svg>`;
export const STATE = { good: ['Rất rõ', 'leaf'], near: ['Gần được', ''], again: ['Nghe lại', 'sky'] };
// Một lượt nói đầy đủ. host: chỗ đặt nút; o: { target, sample(rate), secs, onstate(st), onpartial(gr), alive(), bare: đã có sẵn nút nghe mẫu ở ngoài } ⇒ { state, words, text, by, take }
export function turn(host, o) {
  return new Promise(done => {
    const box = h(`<div class="k-turn"></div>`), m = drumMic({ press }), tip = h('<div class="k-mic-t" aria-live="polite"></div>'); host.replaceChildren(box); box.append(m.el, tip); let busy = false, dead = false, turnNo = 0, quiet = 0; const gone = () => dead || o.alive && !o.alive() || !box.isConnected; const put = (st, t) => { m.st = st; tip.innerHTML = t; o.onstate?.(st); }, fin = r => { if (gone()) return; dead = true; m.off(); done(r); }, ask = my => { put('busy', ''); setTimeout(() => { if (gone() || my !== turnNo || m.st !== 'busy') return; tip.innerHTML = 'Cho phép dùng micro nhé<button type="button" class="k-skip">Không dùng micro</button>'; tip.querySelector('.k-skip').onclick = () => { turnNo++; ear.sr = ear.mic = false; stopListening(); busy = false; m.st = 'idle'; press(); }; }, 600); }; box._off = () => { dead = true; m.off(); stopListening(); }; put('idle', o.first || 'Chạm để nói');
    async function press() {
      if (m.st === 'rec') { m.st = 'busy'; stopListening(); return; } if (busy) return; busy = true; hush(); sfx('tap', .4); const my = ++turnNo, live = () => !gone() && my === turnNo;
      if (ear.mode === 'sr') { ask(my); const r = await listen(o.target, { max: (o.secs || 3) * 1000 + 5000, onstart: () => live() && put('rec', 'Đang nghe em nói'), onpartial: (s, g) => live() && o.onpartial?.(g, s) }); if (!live()) return; if (r.why !== 'blocked' && r.why !== 'stop') return fin({ ...r, by: 'sr' }); busy = false; m.st = 'idle'; if (r.why === 'stop') return put('idle', 'Chạm để nói'); return press(); }
      if (ear.mode === 'mic') { ask(my); const r = await record({ max: (o.secs || 3) + 4, gate: live, onstart: () => live() && put('rec', 'Đang thu. Nói xong thì chạm') }); if (!live()) return; if (r.err === 'blocked') { busy = false; m.st = 'idle'; ear.mic = false; return press(); } if (r.silent || r.err) { busy = false; if (++quiet > 1) return self(null); put('idle', 'Chưa nghe thấy tiếng em. Nói to hơn chút nhé'); return; } return self(r); }
      put('rec', 'Nói to lên nào'); const n = (o.secs || 2.5) * 1.5 + .8, t0 = performance.now(); let tm; await new Promise(r => { stopNow = r; const f = () => { const t = (performance.now() - t0) / 1000; mlv = .25 + .25 * Math.abs(Math.sin(t * 5.2)); if (gone() || t > n) return r(); tm = requestAnimationFrame(f); }; f(); }); cancelAnimationFrame(tm); mlv = 0; stopNow = null; if (!gone()) self(null);
    }
    async function self(t) { // tự nghe, tự chấm
      m.off(); o.onstate?.('self'); box.innerHTML = `<div class="k-cmp" ${!t && o.bare ? 'hidden' : ''}>${t ? `<button class="btn sm paper" data-a>${ic('sound')}Giọng mẫu</button><button class="btn sm" data-b>${ic('mic')}Giọng em</button>` : `<button class="btn sm paper" data-a>${ic('sound')}Nghe mẫu</button>`}</div><p class="k-mic-t">${t ? 'Giọng em giống mẫu chưa?' : 'Em nói giống mẫu chưa?'}</p><div class="k-rate3">${Object.keys(STATE).map(k => `<button data-k="${k}">${face(k, 62)}<b>${STATE[k][0]}</b></button>`).join('')}</div>`;
      const a = () => o.sample?.(1), b = () => t && play(t.clip, { from: t.from, to: t.to }); box.querySelector('[data-a]').onclick = a; if (t) box.querySelector('[data-b]').onclick = b; box.querySelectorAll('[data-k]').forEach(q => q.onclick = () => { hush(); fin({ state: q.dataset.k, ok: q.dataset.k !== 'again', words: [], text: '', score: { good: 1, near: .65, again: .3 }[q.dataset.k], by: 'self', take: t }); }); if (t) { await b(); if (!gone()) await a(); } else a();
    }
  });
}

/* ---------- Một câu hỏi: hẹn giờ, phím tắt, tiếng đều dừng khi sang câu khác hoặc rời màn ---------- */
export function round(ctx) {
  const T = new Set(), off = []; let on = true; const r = {
    get on() { return on && ctx.alive; }, after(ms, f) { const t = setTimeout(() => { T.delete(t); if (r.on) f(); }, ms); T.add(t); }, keys(f) { const k = e => { if (e.target.closest?.('input,textarea,.sheet') || e.metaKey || e.ctrlKey || e.altKey) return; f(e.key, e); }; addEventListener('keydown', k); off.push(() => removeEventListener('keydown', k)); }, onend: f => off.push(f),
    end() { if (!on) return; on = false; T.forEach(clearTimeout); off.forEach(f => f()); hush(); }
  }; ctx.onleave(r.end); return r;
}
// lời khen của Quy, cắt đúng câu trong tệp tiếng nên dừng được ngay
export const praise = ctx => { const id = ctx.lesson.praise?.['p' + (1 + Math.random() * 4 | 0)]; return say({ x: id, t: 'Great job!' }); };
// gợi ý của Quy ở chân trang
export const hint = (ctx, t) => { ctx.foot.className = 'l-foot'; ctx.foot.innerHTML = `<div class="k-hint" role="status"><span aria-hidden="true" style="background-image:url('${artOf('quy')}')"></span><p>${t}</p></div>`; };

/* ---------- 6. Thanh nghe: nút phát to, sóng thật của câu, nút đọc chậm ---------- */
export function soundBar(src, o = {}) { // o.n số cột, o.onword, o.after; trả { el, go(rate), src }
  const n = o.n || 34, e = h(`<div class="k-sbar"><button class="btn round k-pl" type="button" aria-label="Nghe lại">${ic('sound')}</button><div class="k-wv" aria-hidden="true">${'<i></i>'.repeat(n)}</div><button class="btn round sm paper k-sl" type="button" aria-label="Nghe chậm">${ic('slow')}</button></div>`), I = [...e.querySelectorAll('.k-wv i')]; let a = 0, z = 1, cur = src;
  const shape = async s => { cur = s; const c = await clipOf(s); if (cur !== s) return; if (!c) { I.forEach((b, i) => b.style.setProperty('--v', (.3 + .5 * Math.abs(Math.sin(i * 1.7))).toFixed(2))); a = 0; z = 2; return; } a = 0; z = c.env.length; while (a < z && c.env[a] < .07) a++; while (z > a && c.env[z - 1] < .07) z--; a /= 100; z = Math.max(a + .1, z / 100); I.forEach((b, i) => { const p = Math.floor((a + (z - a) * i / n) * 100), q = Math.max(p + 1, Math.floor((a + (z - a) * (i + 1) / n) * 100)); let m = 0; for (let k = p; k < q; k++) m = Math.max(m, c.env[k] || 0); b.style.setProperty('--v', Math.max(.1, Math.pow(m, .8)).toFixed(2)); }); };
  const go = async (rate = 1) => { e.dataset.on = rate < 1 ? 'slow' : 'on'; const my = go.k = {}; o.onstart?.(); await say(cur, { rate, onword: o.onword, ontime: t => { const k = t < 0 ? -1 : (t - a) / (z - a) * n; I.forEach((b, i) => b.className = t >= 0 && i <= k ? 'on' : ''); } }); if (my === go.k) { delete e.dataset.on; o.after?.(); } };
  e.querySelector('.k-pl').onclick = () => go(1); e.querySelector('.k-sl').onclick = () => go(.68); shape(src); return { el: e, go, shape };
}
