// Sổ ghi đồ riêng của từng tập phim. Tệp js/stage/epNN.js ghi thêm vào đây, máy chiếu tự nhận, không phải sửa mã chung.
import * as THREE from '../vendor/three.module.min.js';
export const VAT = {};   // vai hoặc vật riêng của tập, ghi trong cast như nhân vật: tên ⇒ hàm(sân khấu, mã trong cảnh, lựa chọn) trả về một Vat hoặc một Chibi
export const CAM = {};   // đồ cầm tay: cùng kiểu với HOLD trong film.js
export const CANH = {};  // bối cảnh: cùng kiểu với SETS trong sets.js
export const NAN = [];   // hàm(gói đồ vật): nặn thêm mảnh ⇒ prop(), đồ cầm tay, thẻ từ đều dùng được
// Vật không có xương, không có mặt. tick(t, dt, vật): cử động theo thời gian. thang: luôn quay mặt ra ngoài, kể cả khi đang bay đi
export class Vat extends THREE.Group {
  constructor(o, tick, thang) { super(); this.body = o; this.add(o); this.tick = tick; this.thang = thang; this.t = 0; this.act = 'idle'; this.slots = { handL: new THREE.Group(), handR: new THREE.Group() }; this.look = new THREE.Vector2(); }
  action(n) { this.act = n; return this; } face() { return this; }
  update(dt) { this.t += dt; if (this.thang) this.rotation.y = 0; this.tick?.(this.t, dt, this); }
}
