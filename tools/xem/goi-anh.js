// Chỉ dùng cho bản xem thử trên claude.ai (mỗi bản tối đa 512 tệp): ảnh nằm trong các gói nhỏ goi/*.bin, ảnh nào được gọi thì tải gói chứa nó.
// __BANG: { đường dẫn: [gói, chỗ bắt đầu, độ dài] }, do goi.py ghi vào. Bản thật trên GitHub Pages không có tệp này.
const G = {}, B = {}, K = { webp: 'image/webp', png: 'image/png' }, goc = new URL('./', document.baseURI).href;
const ten = u => { u = String(u || ''); if (u.startsWith('blob:') || u.startsWith('data:')) return ''; try { const h = new URL(u, document.baseURI).href.split(/[?#]/)[0]; return h.startsWith(goc) && __BANG[h.slice(goc.length)] ? h.slice(goc.length) : ''; } catch { return ''; } };
const lay = p => { const [g, a, n] = __BANG[p]; return (G[g] ||= fetch(`goi/${g}.bin`).then(r => { if (!r.ok) throw r; return r.arrayBuffer(); }).catch(e => { delete G[g]; throw e; })).then(b => B[p] ||= URL.createObjectURL(new Blob([new Uint8Array(b, a, n)], { type: K[p.split('.').pop()] }))); };
self.__g = u => B[ten(u)] || u;      // đã tải rồi thì trả ảnh trong máy, dùng cho nền CSS
const cho = new WeakMap(), D = Object.getOwnPropertyDescriptor(HTMLImageElement.prototype, 'src');
function gan(e, k, p) { const dat = x => k === 'src' ? D.set.call(e, x) : e.setAttribute(k, x); if (B[p]) return dat(B[p]); cho.set(e, p); lay(p).then(x => cho.get(e) === p && (cho.delete(e), dat(x)), () => cho.get(e) === p && e.dispatchEvent(new Event('error'))); }
Object.defineProperty(HTMLImageElement.prototype, 'src', { ...D, set(u) { const p = ten(u); cho.delete(this); p ? gan(this, 'src', p) : D.set.call(this, u); } });
const xem = e => { const k = e.tagName === 'IMG' ? 'src' : e.tagName === 'VIDEO' ? 'poster' : ''; if (!k) return; const p = ten(e.getAttribute(k)); if (!p) return; if (!B[p]) e.removeAttribute(k); gan(e, k, p); };
const mat = new MutationObserver(L => { for (const m of L) if (m.type === 'attributes') xem(m.target); else for (const n of m.addedNodes) if (n.nodeType === 1) { xem(n); n.querySelectorAll?.('img,video').forEach(xem); } }), O = { childList: true, subtree: true, attributes: true, attributeFilter: ['src', 'poster'] };
mat.observe(document, O); const bong = Element.prototype.attachShadow; Element.prototype.attachShadow = function (o) { const r = bong.call(this, o); mat.observe(r, O); return r; };
// phim câm của sách: hai cảnh liền nhau chung một gói, lấy xong cả hai thì bỏ gói khỏi bộ nhớ. truyen.js gọi thay cho fetch.
const F = {}; self.__p = u => { const p = ten(u); if (!p) return null; const [g, a, n] = __BANG[p]; return (F[g] ||= fetch(`goi/${g}.bin`, { priority: 'low' }).then(r => { if (!r.ok) throw r; setTimeout(() => delete F[g], 20000); return r.arrayBuffer(); }).catch(e => { delete F[g]; throw e; })).then(b => new Response(new Blob([new Uint8Array(b, a, n)], { type: 'video/mp4' }))); };
