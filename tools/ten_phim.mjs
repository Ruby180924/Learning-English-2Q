// In ra mọi tên cử động, đồ vật, đồ cầm tay, bối cảnh mà mã cảnh đã khai (nạp thẳng js/stage, không cần trình duyệt). tools/new_ep.py gọi: node tools/ten_phim.mjs
import { register } from 'node:module'; import { readdirSync } from 'node:fs';
const R = new URL('../js/stage/', import.meta.url), gia = () => new Proxy(function () { }, { get: (_, k) => k === Symbol.toPrimitive ? () => 0 : gia(), apply: () => gia() });
globalThis.document ??= { createElement: () => ({ getContext: gia, style: {} }), createElementNS: () => ({ style: {} }), getElementById: () => null, addEventListener() { } }; globalThis.window ??= globalThis; globalThis.matchMedia ??= () => ({ matches: false, addEventListener() { } }); globalThis.addEventListener ??= () => { }; globalThis.location ??= { search: '', hash: '', href: 'http://localhost/', pathname: '/' };
register('data:text/javascript,' + encodeURIComponent(`export async function load(u, c, n) { return u.startsWith('file:') && u.endsWith('.js') ? n(u, { ...c, format: 'module' }) : n(u, c) }`));
const { ACTIONS } = await import(new URL('actions.js', R)), { VAT, CAM, CANH } = await import(new URL('them.js', R));
for (const f of readdirSync(R).filter(f => /^ep\d+\w*\.js$/.test(f))) await import(new URL(f, R));
console.log(JSON.stringify({ act: Object.keys(ACTIONS), vat: Object.keys(VAT).filter(k => VAT[k]), cam: Object.keys(CAM), canh: Object.keys(CANH) })); process.exit(0);
