// Mỗi cử động là một hàm theo thời gian ⇒ góc xoay các khớp. L = tay trái của nhân vật (bên phải màn hình).
const S = Math.sin, C = Math.cos, PI = Math.PI, clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), ease = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const breath = t => ({ spine: [S(t * 2) * .02, 0, S(t * .9) * .02], head: [S(t * 2 + .6) * .025, S(t * .7) * .07, S(t * .9 + 1) * .04], y: Math.abs(S(t * 2)) * .0, sq: S(t * 2) * .012 });
// cao hông của nhân vật; ngồi, quỳ, khuỵu gối tính theo chân dài ngắn (nhân vật chân ngắn từ tập 1 giữ mức cũ)
const hip = o => o?.pack?.bones?.hips?.[0][1] || .2, sitY = o => hip(o) > .35 ? .065 - hip(o) : -.135;
const mixA = (a, b, k) => a.map((v, i) => v + (b[i] - v) * k);
const arms = (l1, l2, r1, r2) => ({ arm1L: l1, arm2L: l2, arm1R: [r1[0], -r1[1], -r1[2]], arm2R: [r2[0], -r2[1], -r2[2]] });
export const ACTIONS = {
  idle: (a, t) => ({ ...breath(t), ...arms([0, 0, S(t * 2) * .05 - .06], [0, 0, .06], [0, 0, S(t * 2 + .4) * .05 - .06], [0, 0, .06]) }),
  talk: (a, t) => ({ ...breath(t), head: [S(t * 5.1) * .06, S(t * 2.3) * .13, S(t * 3.1) * .07], ...arms([-.55 + S(t * 4.2) * .22, 0, .32 + S(t * 3.3) * .16], [-.75 + S(t * 5) * .25, 0, .2], [-.35 + S(t * 3.7 + 1) * .22, 0, .16], [-.55 + S(t * 4.4 + 2) * .3, 0, .1]) }),
  wave: (a, t) => ({ ...breath(t), head: [0, S(t * 2) * .06, .12], ...arms([-.35, 0, 1.72], [-.1, 0, .30 + S(t * 11) * .42], [0, 0, -.02], [0, 0, .08]), eyes: 'happy', mouth: 'grin', sq: S(t * 5.5) * .02 }),
  walk: (a, t) => { const p = a * 8.4; return { leg1L: [S(p) * .62, 0, 0], leg2L: [Math.max(0, -S(p - .9)) * .8, 0, 0], leg1R: [-S(p) * .62, 0, 0], leg2R: [Math.max(0, S(p - .9)) * .8, 0, 0], ...arms([-S(p) * .62, 0, -.1], [-.3, 0, 0], [S(p) * .62, 0, -.1], [-.3, 0, 0]), spine: [.03, S(p) * .09, 0], head: [-.02, -S(p) * .05, S(p) * .035], hips: [0, 0, S(p) * .035], y: Math.abs(C(p)) * .022 }; },
  run: (a, t) => { const p = a * 13; return { leg1L: [S(p) * 1.05, 0, 0], leg2L: [Math.max(0, -S(p - .9)) * 1.4, 0, 0], leg1R: [-S(p) * 1.05, 0, 0], leg2R: [Math.max(0, S(p - .9)) * 1.4, 0, 0], ...arms([-S(p) * 1.05, 0, .1], [-1.1, 0, 0], [S(p) * 1.05, 0, .1], [-1.1, 0, 0]), spine: [.22, S(p) * .12, 0], head: [-.12, 0, S(p) * .04], y: Math.abs(C(p)) * .05 }; },
  jump: (a, t) => { const p = (a * 1.5) % 1, h = Math.max(0, S((p - .15) / .7 * PI)), g = p > .15 && p < .85 ? h : 0; return { y: g * .22, sq: p < .15 ? -.14 * S(p / .15 * PI) : p > .85 ? -.12 * S((p - .85) / .15 * PI) : .06 * g, ...arms([0, 0, 1.0 + g * .8], [0, 0, .2], [0, 0, 1.0 + g * .8], [0, 0, .2]), leg1L: [-.3 * g, 0, .22 * g], leg1R: [-.3 * g, 0, -.22 * g], leg2L: [.7 * g, 0, 0], leg2R: [.7 * g, 0, 0], eyes: 'happy', mouth: 'laugh' }; },
  cheer: (a, t) => ({ ...breath(t), y: Math.abs(S(t * 6)) * .04, sq: S(t * 12) * .03, ...arms([-.45, 0, 1.72 + S(t * 9) * .2], [-.1, 0, .35], [-.45, 0, 1.72 + S(t * 9 + 1) * .2], [-.1, 0, .35]), head: [-.1, S(t * 3) * .1, S(t * 6) * .06], eyes: 'happy', mouth: 'grin' }),
  point: (a, t) => ({ ...breath(t), ...arms([-1.35, .35, .35], [-.15, 0, 0], [0, 0, .1], [-.3, 0, .1]), spine: [.05, -.2, 0], head: [-.03, .18, 0] }),
  up: (a, t) => ({ ...breath(t), ...arms([-.4, 0, 1.9], [-.1, 0, .25], [0, 0, .05], [-.4, 0, .1]), head: [-.32, .12, 0] }),
  think: (a, t) => ({ ...breath(t), ...arms([-1.15, -.5, .1], [-1.75, 0, 0], [-.55, -.5, -.05], [-1.25, 0, 0]), head: [-.08, .22 + S(t * 1.3) * .06, .14], eyes: 'side', mouth: 'shut' }),
  shock: (a, t) => { const k = ease(a * 4); return { spine: [-.12 * k, 0, 0], head: [-.12 * k, 0, S(t * 26) * .02], ...arms([-1.05 * k, -.35, .55 * k], [-1.5 * k, 0, 0], [-1.05 * k, -.35, .55 * k], [-1.5 * k, 0, 0]), y: .05 * S(Math.min(a * 5, PI)), eyes: 'wow', mouth: 'o' }; },
  scared: (a, t) => ({ spine: [.1, 0, S(t * 30) * .012], head: [.1, S(t * 24) * .04, 0], ...arms([-1.2, -.5, .2], [-1.75, 0, 0], [-1.2, -.5, .2], [-1.75, 0, 0]), leg1L: [0, 0, -.05], leg1R: [0, 0, .05], sq: -.05, eyes: 'sad', mouth: 'wavy' }),
  sit: (a, t, o) => ({ ...breath(t), y: sitY(o), hips: [0, 0, 0], leg1L: [-1.5, .28, 0], leg1R: [-1.5, -.28, 0], leg2L: [.12, 0, 0], leg2R: [.12, 0, 0], ...arms([-.35, 0, .0], [-.6, 0, 0], [-.35, 0, .0], [-.6, 0, 0]) }),
  sleep: (a, t) => ({ rx: -1.45, y: .11, spine: [S(t * 1.6) * .03, 0, 0], head: [0, .25, .1], ...arms([0, 0, .3], [0, 0, 0], [-.9, 0, -.1], [-1.2, 0, 0]), eyes: 'shut', mouth: 'tiny' }),
  eat: (a, t) => { const p = a * 7; return { ...breath(t), head: [.08 + S(p) * .1, 0, S(p / 2) * .05], ...arms([-1.15, -.45, .1], [-1.35, 0, 0], [-1.05 + S(p) * .35, -.45, .1], [-1.6 - S(p) * .3, 0, 0]), eyes: 'happy', mouth: S(p) > 0 ? 'a' : 'cat', sq: S(p) * .02 }; },
  give: (a, t) => ({ ...breath(t), ...arms([-1.15, -.22, .05], [-.45, 0, 0], [-1.15, -.22, .05], [-.45, 0, 0]), spine: [.12, 0, 0], head: [-.04, 0, S(t * 2) * .05] }),
  bow: (a, t) => { const k = S(clamp(a / 2.2) * PI); return { spine: [.75 * k, 0, 0], head: [.35 * k, 0, 0], ...arms([-.6 * k, 0, -.05], [-.9 * k, 0, 0], [-.6 * k, 0, -.05], [-.9 * k, 0, 0]) }; },
  ride: (a, t) => { const p = t * 9; return { y: S(p) * .02, spine: [.18 + S(p) * .05, 0, 0], head: [-.1, 0, 0], leg1L: [-1.0, 0, .75], leg1R: [-1.0, 0, -.75], leg2L: [1.0, 0, 0], leg2R: [1.0, 0, 0], ...arms([-.95, 0, .1], [-.55, 0, 0], [-1.0 + S(t * 5) * .5, 0, 1.0], [-.35, 0, .2]), eyes: 'angry', mouth: 'grin' }; },
  rideCalm: (a, t) => ({ ...breath(t), spine: [.05, 0, 0], leg1L: [-1.0, 0, .75], leg1R: [-1.0, 0, -.75], leg2L: [1.0, 0, 0], leg2R: [1.0, 0, 0], ...arms([-.8, 0, .05], [-.6, 0, 0], [-1.45, 0, .55], [-.35, 0, .1 + S(t * 3) * .08]) }),
  strike: (a, t) => { const p = (a * 1.7) % 1, k = p < .45 ? ease(p / .45) : 1 - ease((p - .45) / .2); return { spine: [-.15 + .4 * (1 - k), -.35 + .6 * (1 - k), 0], ...arms([-.6, 0, .3], [-.8, 0, 0], [-1.3 - 1.4 * k + .5, 0, .3], [-.5, 0, 0]), leg1L: [-.4, 0, .1], leg1R: [.35, 0, -.1], y: .02, eyes: 'angry', mouth: 'grin' }; },
  march: (a, t) => { const p = a * 7; return { leg1L: [-Math.max(0, S(p)) * .9, 0, 0], leg2L: [Math.max(0, S(p)) * .9, 0, 0], leg1R: [-Math.max(0, -S(p)) * .9, 0, 0], leg2R: [Math.max(0, -S(p)) * .9, 0, 0], ...arms([-.3 + S(p) * .3, 0, 0], [-.8, 0, 0], [-1.1, 0, .1], [-.7, 0, 0]), head: [0, 0, S(p) * .06], y: Math.abs(S(p)) * .025, eyes: 'grump' }; },
  fall: (a, t) => { const k = ease(a * 2.2); return { rx: -1.35 * k, y: .1 * k + S(Math.min(a * 2.2, 1) * PI) * .25, ...arms([0, 0, 1.6 * k], [0, 0, .4], [0, 0, 1.6 * k], [0, 0, .4]), leg1L: [-.6 * k, 0, .3 * k], leg1R: [-.2 * k, 0, -.3 * k], eyes: 'shut', mouth: 'wavy' }; },
  fly: (a, t) => ({ rx: -.05, y: S(t * 2) * .04, ...arms([0, 0, 1.5 + S(t * 2) * .1], [0, 0, .3], [0, 0, 1.5 + S(t * 2) * .1], [0, 0, .3]), leg1L: [.25, 0, .05], leg1R: [.45, 0, -.05], leg2R: [.5, 0, 0], head: [-.1, 0, 0], eyes: 'soft', mouth: 'smile' }),
  baby: (a, t) => ({ ...breath(t), y: -.125, leg1L: [-1.45, .45, 0], leg1R: [-1.45, -.45, 0], leg2L: [.5, 0, 0], leg2R: [.5, 0, 0], ...arms([-.7 + S(t * 3) * .15, 0, .1], [-.7, 0, 0], [-.7 + S(t * 3 + 2) * .15, 0, .1], [-.7, 0, 0]), head: [0, S(t * .8) * .16, S(t * 1.1) * .08] }),
  clap: (a, t) => { const k = Math.abs(S(t * 9)); return { ...breath(t), ...arms([-1.25, -.55 - .3 * (1 - k), .15], [-.75, 0, -.3 * (1 - k)], [-1.25, -.55 - .3 * (1 - k), .15], [-.75, 0, -.3 * (1 - k)]), eyes: 'happy', mouth: 'grin', y: Math.abs(S(t * 4.5)) * .015 }; },
  // ---- tập 2
  // nâng đồi: khuỵu gối lấy đà, dồn sức đẩy hai tay lên, giữ rung rung rồi hạ xuống đẩy tiếp (1,9 giây một nhịp)
  lift: (a, t, o) => {
    const p = a % 1.9, c = ease(p / .34) - ease((p - .44) / .30), u = ease((p - .44) / .34) - ease((p - 1.52) / .38), w = u * S(t * 38) * .02, L = hip(o), l1 = [-.62 * c - .52 * u, -.25 * c, -.06 + .06 * c + 1.28 * u + w], l2 = [-.95 * c - .10 * u, 0, .06 + .62 * u]; // tay ngắn, đầu to: hai bàn tay đẩy lên ở hai bên đầu cho dễ thấy
    return { spine: [.34 * c - .12 * u, w * .6, 0], head: [.10 * c - .26 * u, .05 * S(t * 1.1), w], ...arms(l1, l2, l1, l2), leg1L: [-.72 * c, 0, .20 * c + .07 * u], leg1R: [-.72 * c, 0, -.20 * c - .07 * u], leg2L: [1.22 * c, 0, 0], leg2R: [1.22 * c, 0, 0], y: -L * .19 * c - L * .012 * u, sq: -.05 * c + .035 * u, eyes: c > .5 ? 'shut' : 'open', mouth: u > .3 ? 'grin' : 'shut' };
  },
  // gọi sóng: vung tay từ dưới lên rồi uốn lượn hai cánh tay như người chỉ huy dàn nhạc
  summon: (a, t) => {
    const k = ease(a * 2.2), g = ease((a - .3) * 1.8), q = t * 3.4, wv = x => S(q - x); const L1 = mixA([-.7, -.7, .1], [-.70 + wv(.4) * .18, 0, .98 + wv(0) * .34], g), R1 = mixA([-.7, -.7, .1], [-.70 + wv(2.4) * .18, 0, .98 + wv(2) * .34], g);
    return { ...breath(t), spine: [-.10 * k, S(q * .5) * .16 * k, S(q * .5 + .6) * .07 * k], head: [-.20 * k, S(q * .5) * .10, S(q * .5) * .08], ...arms(L1.map(v => v * k), [-.25 + wv(1.2) * .25, 0, .30 + wv(1.0) * .45], R1.map(v => v * k), [-.25 + wv(3.2) * .25, 0, .30 + wv(3.0) * .45]), leg1L: [0, 0, .12 * k], leg1R: [0, 0, -.12 * k], y: Math.max(0, S(q * .5)) * .02, sq: S(q) * .016, eyes: 'half', mouth: 'grin' };
  },
  // ngồi ngủ gật: gục dần rồi giật mình nhấc đầu; bụng phập phồng theo nhịp ngáy
  doze: (a, t, o) => {
    const p = (a / 4.2) % 1, n = p < .78 ? ease(p / .78) : 1 - ease((p - .78) / .07), z = S(a * 2.6); // hít vào thì sq tăng
    return { spine: [.10 + .12 * n, 0, S(a * .8) * .05], head: [.10 + .44 * n, .10, .08 + S(a * .8) * .07], y: sitY(o), leg1L: [-1.5, .28, 0], leg1R: [-1.5, -.28, 0], leg2L: [.12, 0, 0], leg2R: [.12, 0, 0], ...arms([-.62, -.42, -.04], [-1.0, 0, 0], [-.62, -.42, -.04], [-1.0, 0, 0]), sq: .022 + z * .034, eyes: 'shut', mouth: z > .15 ? 'o' : 'tiny' };
  },
  // nằm ngửa nổi trên nước, mai ở dưới như lòng thuyền; tâm thuyền trùng chỗ đứng
  float: (a, t, o) => {
    const k = ease(a * 2), L = hip(o); return { rx: -(Math.PI / 2 + S(t * 1.5) * .035) * k, ry: S(t * 1.15) * .07 * k, z: (L + .14) * k, y: (.20 + S(t * 1.5 + .8) * .022) * k + S(Math.min(1, a * 2) * PI) * .20, head: [.92 * k, S(t * .8) * .12, 0], spine: [.10 * k + S(t * 1.8) * .02, 0, 0], ...arms([S(t * 2.4) * .30, 0, 1.05 * k], [-.2, 0, .2], [S(t * 2.4) * .30, 0, 1.05 * k], [-.2, 0, .2]), leg1L: [-.42 + S(t * 4.6) * .14, 0, .16], leg1R: [-.42 - S(t * 4.6) * .14, 0, -.16], leg2L: [.5, 0, 0], leg2R: [.5, 0, 0], eyes: 'half', mouth: 'wavy' };
  },
  // ngồi phịch thở dốc: vai nhấp nhô nhanh, lưỡi thè, chậm dần lại
  pant: (a, t, o) => {
    const f = 9 - 3.5 * ease(a / 6), z = S(a * f), d = S(Math.min(a * 3, 1) * PI) * .06; return { y: sitY(o) + d * .5, leg1L: [-1.42, .46, 0], leg1R: [-1.42, -.46, 0], leg2L: [.10, 0, 0], leg2R: [.10, 0, 0], spine: [.20 + z * .05, 0, 0], head: [.12 + S(a * f + .7) * .08, 0, S(t * 1.1) * .06], ...arms([-.34, 0, .16 + z * .05], [-.34, 0, 0], [-.34, 0, .16 + z * .05], [-.34, 0, 0]), sq: z * .026 - d, eyes: 'half', mouth: z > 0 ? 'a' : 'tongue' };
  },
  // bê đồ trước bụng bằng hai tay (giỏ đất, mâm xôi), người hơi ngả ra sau
  carry: (a, t) => ({ ...breath(t), spine: [-.06, 0, S(t * 1.4) * .03], head: [.02, S(t * .9) * .08, 0], ...arms([-.62, -.30, -.42], [-.72, 0, -.55], [-.62, -.30, -.42], [-.72, 0, -.55]), leg1L: [0, 0, .05], leg1R: [0, 0, -.05] }),
  // đội một vật trên đầu, hai tay đỡ hai bên, hơi run
  holdup: (a, t) => { const w = S(t * 22) * .014; return { ...breath(t), ...arms([-.42, 0, 1.12 + w], [-.05, 0, .88], [-.42, 0, 1.12 - w], [-.05, 0, .88]), spine: [-.03, 0, w], head: [-.06, S(t * 1.2) * .10, w], leg1L: [0, 0, .08], leg1R: [0, 0, -.08], sq: -.02 }; },
  // quỳ một gối
  kneel: (a, t, o) => { const k = ease(a * 2.4), L = hip(o); return { ...breath(t), y: -(L * .50 - .045) * k, leg1L: [-1.46 * k, .12 * k, .04], leg2L: [1.42 * k, 0, 0], leg1R: [.10 * k, 0, -.04], leg2R: [1.44 * k, 0, 0], spine: [.08 * k, 0, 0], ...arms([-.72 * k, -.22 * k, .02], [-.55 * k, 0, 0], [-.10, 0, .02], [-.25, 0, 0]) }; },
  // dậm chân ăn vạ: hai tay nắm chặt duỗi xuống, đầu lắc
  stomp: (a, t) => { const p = a * 10, l = Math.max(0, S(p)), r = Math.max(0, -S(p)), hit = Math.exp(-((p / PI) % 1) * 5); return { leg1L: [-.95 * l, 0, .04], leg2L: [1.15 * l, 0, 0], leg1R: [-.95 * r, 0, -.04], leg2R: [1.15 * r, 0, 0], ...arms([-.10 + .5 * r, 0, .42 + hit * .16], [-.42, 0, -.12], [-.10 + .5 * l, 0, .42 + hit * .16], [-.42, 0, -.12]), spine: [.12, 0, S(p) * .06], head: [.06 + hit * .08, S(p) * .12, -S(p) * .05], y: Math.abs(S(p)) * .022, sq: -.045 * hit, eyes: 'angry', mouth: 'a' }; },
  // ợ một cái: phình ra, giật bắn rồi xẹp, nấc nhẹ
  burp: (a, t) => { const g = ease(a / .35) - ease((a - .35) / .10), b = Math.max(0, a - .38), h = a > 1.1 ? Math.exp(-((a - 1.1) % 1.3) * 9) : 0; return { sq: -.10 * g + .24 * Math.exp(-b * 4) * C(b * 20) * (a > .38) + h * .06, head: [-.20 * g + .10 * Math.exp(-b * 3), 0, S(t * 30) * .02 * Math.exp(-b * 3)], y: h * .03, eyes: a > .3 && a < 1.0 ? 'shut' : a < 1.1 ? 'wow' : 'happy', mouth: a > .35 && a < 1.05 ? 'laugh' : a < .36 ? 'shut' : 'cat' }; },
  // chống nạnh, nhịp chân nhè nhẹ: tự tin hoặc sốt ruột
  hips: (a, t) => ({ ...breath(t), ...arms([.30, 0, .78], [-.62, 0, -1.55], [.30, 0, .78], [-.62, 0, -1.55]), spine: [-.05, S(t * .9) * .05, 0], head: [-.03, S(t * .8) * .06, .05], leg1L: [0, 0, .07], leg1R: [0, 0, -.07] }),
  // cười rung vai, một tay ôm bụng
  laugh: (a, t) => { const z = S(a * 15); return { spine: [.10 + z * .035, 0, S(a * 2.2) * .05], head: [-.20 + z * .05, S(a * 1.7) * .08, S(a * 2.2) * .07], ...arms([-.62, -.62, .05 + z * .03], [-1.35, 0, 0], [-.20, 0, .30 + z * .05], [-.55, 0, .1]), sq: z * .022, y: Math.abs(z) * .012, eyes: 'happy', mouth: 'laugh' }; },
  // nhún vai, xòe hai tay: chịu, không biết
  shrug: (a, t) => { const k = ease(a * 4) * (1 - .55 * ease((a - 1.3) * 1.6)); return { ...breath(t), spine: [-.04 * k, 0, 0], head: [.04, 0, .20 * k], ...arms([-.55 * k, 0, .55 * k], [-1.05 * k, 0, .75 * k], [-.55 * k, 0, .55 * k], [-1.05 * k, 0, .75 * k]), sq: .03 * k }; },
  // gật đầu nghe
  nod: (a, t) => { const p = a * 4.6, k = Math.max(0, S(p)) * (a % 2.7 < 1.37 ? 1 : 0); return { ...breath(t), head: [.05 + k * .22, 0, S(t * .9) * .04], spine: [.03 + k * .04, 0, 0], ...arms([-.10, 0, .02], [-.30, 0, 0], [-.10, 0, .02], [-.30, 0, 0]) }; },
  // tập 5: kéo lưới, ra hiệu im lặng, ôm, giơ gươm, với tay lên cao
  pull: (a, t) => { const p = t * 3.6, k = S(p) * .5 + .5; return { spine: [.20 - .42 * k, S(p) * .06, 0], head: [-.10 + .16 * k, 0, S(p) * .05], ...arms([-1.25 + .22 * k, -.12, .04], [-.25 - .95 * k, 0, 0], [-1.05 - .22 * k, -.12, .04], [-1.20 + .95 * k, 0, 0]), leg1L: [-.42, 0, .10], leg1R: [.34, 0, -.10], y: -.02 - .02 * k, sq: S(p) * .015 }; },
  shh: (a, t) => ({ ...breath(t), spine: [.10, 0, 0], head: [.05, S(t * 1.6) * .12, -.06], ...arms([-1.0, 0, .34], [-.9, 0, .1 + S(t * 3) * .08], [-1.0, 0, .34], [-.9, 0, .1 + S(t * 3 + .4) * .08]), eyes: 'side', mouth: 'o' }),
  hug: (a, t) => { const k = ease(a * 2.5); return { ...breath(t), spine: [.20 * k, 0, 0], head: [-.10 * k, 0, .22 * k], ...arms([-1.35 * k, .28, .30], [-.45 * k, -.55 * k, 0], [-1.35 * k, .28, .30], [-.45 * k, -.55 * k, 0]), eyes: 'happy', mouth: 'smile', y: S(t * 2.4) * .01 }; },
  raise: (a, t) => { const k = ease(a * 3.5); return { ...breath(t), spine: [-.06 * k, -.10 * k, 0], head: [-.10 * k, 0, S(t * 2) * .03], ...arms([-2.05 * k, 0, .34], [-.12, 0, 0], [-.35, 0, .42], [-1.35, .2, 0]), leg1L: [0, 0, .12], leg1R: [0, 0, -.12], y: S(Math.min(a * 4, PI)) * .04, eyes: 'open', mouth: 'grin' }; },
  reach: (a, t) => ({ ...breath(t), spine: [-.05, 0, S(t * 5) * .07], head: [-.30, .10, S(t * 5 + 1) * .06], ...arms([-2.75, 0, .16 + S(t * 6) * .10], [-.10, 0, 0], [-.2, 0, .85 + S(t * 5) * .3], [-.3, 0, .2]), leg1L: [0, 0, .08 + S(t * 5) * .06], leg1R: [0, 0, -.08 + S(t * 5) * .06], eyes: 'wow', mouth: 'grin' }),
};
