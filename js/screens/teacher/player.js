// Khung xem thử trong phòng soạn: chiếu bản kê bằng chính bộ máy phim của app, đọc lời bằng giọng của máy
import { T3 } from '../../three3d.js';
import { quickEpisode } from '../../stage/quick.js';
import { speak, stopSound } from '../../ui.js';
const PITCH = { quy: 1.5, giongkid: 1.65, queenie: 1.3, quan: 1.2, mother: 1.12, king: .72, smith: .7, giong: .82, foe: .55, hush: .4, farmer: .85, envoy: .95, horse: .6, buffalo: .5, sontinh: .74, thuytinh: .92, minuong: 1.18, elephant: .5, rooster: 1.5, horse9: .7, nar: 1 };
export class Player {
  constructor(o) { this.o = o; this.t = 0; this.i = 0; this.on = false; this.map = []; this.tok = 0; this.step = false; }
  async mount(box) { this.box = box; if (!T3.init()) { this.flat = true; let l = performance.now(); const f = n => { if (this.dead) return; this.raf = requestAnimationFrame(f); const dt = (n - l) / 1000; l = n; this.frame(Math.min(.1, dt)); }; this.raf = requestAnimationFrame(f); return; } T3.clear(); T3.mount(box); T3.mode = 'film'; T3.S.onframe = dt => this.frame(dt); T3.S.run(); }
  // cảnh chưa có câu nào vẫn hiện bối cảnh và nhân vật
  async load(spec, at) {
    const my = this.ld = {}; const q = { title: spec.title, scenes: spec.scenes.map(s => ({ ...s, lines: s.lines.length ? s.lines : [{ who: null, en: '', vi: '', act: 'idle', cam: 'wide' }] })) }, map = []; q.scenes.forEach((s, si) => s.lines.forEach((l, li) => map.push({ si, li: spec.scenes[si].lines.length ? li : -1, l })));
    const { ep, tl } = quickEpisode(q), B = tl.s.flatMap(s => s.b); if (!this.flat) await T3.film.load(ep, tl, 'a'); if (my !== this.ld || this.dead) return; this.map = map; this.B = B; this.d = tl.d; const i = Math.min(map.length - 1, Math.max(0, at ?? this.i)); if (this.on) { this.i = i; this.begin(); } else this.go(i); this.o.onload?.();
  }
  find(si, li) { const i = this.map.findIndex(m => m.si === si && (m.li === li || m.li < 0)); return i < 0 ? this.map.findIndex(m => m.si === si) : i; }
  go(i, say) { if (!this.B?.length) return; this.i = Math.max(0, Math.min(this.B.length - 1, i)); const b = this.B[this.i]; if (this.on) return this.begin(); this.t = b.q - .06; if (T3.film && !this.flat) T3.film._snap = 1; this.o.online?.(this.i, this.on); if (say) this.preview(); }
  begin() { const b = this.B[this.i]; this.t = b.t; this.said = false; this.spoke = this.fast = false; this.tok++; this.held = 0; if (T3.film && !this.flat) T3.film._snap = 1; this.o.online?.(this.i, true); }
  play() { if (!this.B?.length) return; if (this.i >= this.B.length - 1 && this.ended) this.i = 0; this.ended = false; this.on = true; this.begin(); this.o.onstate?.(true); }
  pause() { if (!this.on) return; this.on = false; this.tok++; stopSound(); this.t = this.B[this.i].q - .06; this.o.onstate?.(false); }
  toggle() { this.on ? this.pause() : this.play(); }
  frame(dt) {
    if (!this.B?.length) return; let t = this.t; const b = this.B[this.i]; if (!b) return; dt = Math.min(dt, .1); let hold = false;
    if (this.on) {
      t += dt * (this.fast && t > b.q + .5 ? 2.2 : 1);
      if (!this.said && t >= b.q) { this.said = true; const m = this.map[this.i].l, tok = ++this.tok, en = String(m.en || '').trim(); const at = performance.now(); if (en) speak(en, { rate: .85, pitch: PITCH[m.who] || 1 }).then(ok => { if (tok !== this.tok) return; this.spoke = true; this.fast = ok !== false && performance.now() - at > 400; }); /* máy không có giọng thì giữ nhịp đọc bằng mắt */ else this.spoke = true; }
      if (t > b.q + b.d && !this.spoke) { t = b.q + b.d - .001; hold = true; this.held += dt; if (this.held > 12) this.spoke = true; }
      if (t >= b.e - .001) { if (this.i < this.B.length - 1) { if (this.step) { this.pause(); this.i++; this.go(this.i); return; } this.i++; this.begin(); t = this.t; } else { this.on = false; this.ended = true; this.t = b.e - .02; this.o.onstate?.(false); this.o.onend?.(); return; } }
    }
    this.k = this.on ? (t - b.t) / (b.e - b.t) : 0; let ok = true;
    if (!this.flat) { const f = T3.film; if (hold && f.beats?.[this.i]) { const v = 48 + Math.round(3.5 + 3.5 * Math.sin(this.held * 21) * Math.sin(this.held * 7.3)); f.beats[this.i].m = String.fromCharCode(v).repeat(f.beats[this.i].m.length); } ok = f.tick(t, dt, true); }
    if (ok || !this.on) this.t = t; else if (b.t === this.t) this.t = b.t; this.o.ontime?.(this.k, this.on ? t - b.q : -1, b);
  }
  kill() { this.dead = true; this.tok++; stopSound(); cancelAnimationFrame(this.raf); if (T3.S) { T3.S.onframe = null; T3.film.playing = false; } const c = document.getElementById('stage3d'); document.getElementById('app').prepend(c); c.style.display = 'none'; T3.S?.stop(); }
}
