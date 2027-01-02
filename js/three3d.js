// Cửa vào bộ máy 3D (js/may3d.js cùng thư viện three, khoảng 1,3 MB mã). Chỉ tải khi có màn thật sự cần: gọi `await can3d()` trước khi dùng.
// Chưa tải thì T3 là một vỏ rỗng: các lệnh cất, dừng, dọn đều chạy được và không làm gì, init() trả về false.
const VO = { ok: true, mode: '', S: null, film: null, onmap: null, drag: 0, init: () => false, show: async () => null, hero: async () => null, build: async () => null, project: () => null, mount() { }, clear() { }, park() { }, hide() { }, unbind() { } };
let may = VO, viec;
export let THREE, FX, props, prop, HOLD, drum;
export const T3 = new Proxy({}, { get: (_, k) => Reflect.get(may, k), set: (_, k, v) => Reflect.set(may, k, v), has: (_, k) => k in may });
export const can3d = () => viec ||= (async () => {
  const [m, t, f, p, fi, d] = await Promise.all([import('./may3d.js'), import('./vendor/three.module.min.js'), import('./stage/fx.js'), import('./stage/pack.js'), import('./stage/film.js'), import('./stage/drum.js')]);
  THREE = t; FX = f.FX; ({ props, prop } = p); HOLD = fi.HOLD; drum = d.drum; may = m.T3; return T3;
})().catch(e => { viec = null; console.warn('Chưa tải được bộ máy 3D', e); return T3; });
