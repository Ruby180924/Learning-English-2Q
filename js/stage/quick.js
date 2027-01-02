// Từ bản kê đơn giản của giáo viên (cảnh, nhân vật, lời thoại) ⇒ tập phim chạy được với Film
// spec: { title:[en,vi], scenes:[{ set, cast:['quan',…], lines:[{ who, en, vi, act, cam }] }] }
export const isBeastName = n => ['horse', 'buffalo', 'horse9', 'elephant', 'rooster'].includes(n); // giống BEASTS ở beast.js, chép lại để khỏi kéo theo cả bộ 3D
export const SETLIST = [['museum', 'Bảo tàng'], ['village', 'Làng quê'], ['feast', 'Sân làng ngày hội'], ['forge', 'Lò rèn'], ['field', 'Chiến trường'], ['peak', 'Đỉnh núi'], ['dawn', 'Làng tre vàng']];
export const CASTLIST = [['quan', 'Quân'], ['queenie', 'Queenie'], ['quy', 'Rùa Quy'], ['giongkid', 'Gióng nhỏ'], ['giong', 'Gióng lớn'], ['mother', 'Người mẹ'], ['farmer', 'Bác nông dân'], ['envoy', 'Sứ giả'], ['king', 'Nhà vua'], ['smith', 'Thợ rèn'], ['foe', 'Lính giặc'], ['hush', 'Hush'], ['horse', 'Ngựa sắt'], ['buffalo', 'Con trâu'], ['sontinh', 'Sơn Tinh'], ['thuytinh', 'Thủy Tinh'], ['minuong', 'Mị Nương'], ['elephant', 'Voi chín ngà'], ['rooster', 'Gà chín cựa'], ['horse9', 'Ngựa chín hồng mao']];
export const ACTLIST = [['talk', 'Nói chuyện'], ['idle', 'Đứng yên'], ['wave', 'Vẫy tay'], ['cheer', 'Reo mừng'], ['jump', 'Nhảy'], ['point', 'Chỉ tay'], ['think', 'Suy nghĩ'], ['shock', 'Ngạc nhiên'], ['scared', 'Sợ hãi'], ['bow', 'Cúi chào'], ['clap', 'Vỗ tay'], ['give', 'Đưa đồ'], ['eat', 'Ăn'], ['march', 'Dậm chân'], ['strike', 'Vung tay'], ['sit', 'Ngồi'], ['sleep', 'Ngủ'], ['lift', 'Nâng lên'], ['summon', 'Gọi mưa gió'], ['doze', 'Ngủ gật'], ['stomp', 'Ăn vạ']];
export const CAMLIST = [['mid', 'Vừa'], ['close', 'Cận mặt'], ['wide', 'Toàn cảnh'], ['low', 'Từ dưới lên']];
const TALL = { giong: 1.12, king: 1.12, smith: 1.02, mother: .98, farmer: 1, envoy: 1, foe: .92, quan: .9, queenie: .92, quy: .72, giongkid: .78, hush: .8, horse: 1.1, buffalo: 1.05, sontinh: 1.16, thuytinh: 1.2, minuong: .98, elephant: 1.3, rooster: .5, horse9: 1.2 };
export const lineTime = (t, rate = 1) => (.75 + String(t || '').trim().split(/\s+/).length * .40) / rate;
export function quickEpisode(spec) {
  const scenes = [], s = []; let t = 0;
  for (const sc of spec.scenes) {
    const C = [...new Set([...(sc.cast || []), ...sc.lines.map(l => l.who).filter(w => w && w !== 'nar')])].slice(0, 5), n = C.length, cast = {}, gap = n > 3 ? .92 : 1.12, z0 = sc.set === 'peak' ? .45 : .62;
    C.forEach((id, i) => { const k = i - (n - 1) / 2, x = k * gap, big = isBeastName(id) && id !== 'rooster'; cast[id] = { p: [x, z0 - Math.abs(k) * .10 - (big ? .75 : 0)], r: -x * .34, ...(id === 'hush' ? { y: .75 } : {}) }; });
    const beats = [], b = [], a0 = t; sc.lines.forEach((l, i) => {
      const en = String(l.en || '').trim() || '…', d = lineTime(en), pre = i ? .25 : .7, W = en.split(/\s+/), L = W.map(w => w.length + 1.5), sum = L.reduce((p, q) => p + q, 0); let c = 0; const w = L.map(v => { const r = [+(c / sum * d).toFixed(2), +((c + v) / sum * d).toFixed(2)]; c += v; return r; });
      const who = cast[l.who] ? l.who : null, P = who ? cast[who].p : [0, .6], hgt = TALL[who] || .9, m = l.cam || (who ? 'mid' : 'wide'), cam = m === 'close' ? [[P[0] * .8 + .25, hgt * .82, 2.35, P[0], hgt * .72, .5, 30], [P[0] * .8 + .1, hgt * .8, 2.1, P[0], hgt * .72, .5, 30]] : m === 'mid' ? [[P[0] * .55 + .3, 1.0, 3.9, P[0] * .75, .66, .4, 31], [P[0] * .55 + .1, .98, 3.55, P[0] * .75, .66, .4, 31]] : m === 'low' ? [[P[0] * .6, .32, 3.5, P[0] * .8, .82, .4, 34], [P[0] * .6, .3, 3.2, P[0] * .8, .84, .4, 34]] : [[.5, 1.55, 5.9, 0, .72, 0, 33], [0, 1.3, 5.1, 0, .72, 0, 33]];
      const act = [...(who ? [{ o: who, act: isBeastName(who) ? 'idle' : l.act || 'talk', turn: l.act === 'talk' || !l.act ? cast[who].r : 0 }] : []), ...C.filter(x => x !== who).map(x => ({ o: x, act: 'idle' }))];
      beats.push({ w: l.who || 'nar', a: [en, l.vi || ''], b: [en, l.vi || ''], cam, do: act }); b.push({ t: +t.toFixed(3), q: +(t + pre).toFixed(3), d, e: +(t + pre + d + .35).toFixed(3), w, m: Array.from({ length: Math.ceil(d * 20) }, (_, k) => String.fromCharCode(48 + Math.round(4 + 4 * Math.sin(k * 1.7) * Math.sin(k * .6)))).join('') }); t += pre + d + .35;
    });
    scenes.push({ set: sc.set, music: 'village', cast, beats }); s.push({ t: +a0.toFixed(3), e: +t.toFixed(3), b });
  }
  return { ep: { id: 'quick', title: spec.title, scenes }, tl: { d: +(t + .4).toFixed(2), s } };
}
