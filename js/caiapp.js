// Cài app lên máy: Android và máy tính bấm một lần là cài; iPhone, iPad do Apple không cho nút tự cài nên chỉ từng bước bằng hình
import { $, h, ic, sheet, sfx, toast, url, store } from './ui.js';
const UA = navigator.userAgent, WEB = 'https://ruby180924.github.io/Learning-English-2Q/';
export const ios = /iPhone|iPad|iPod/.test(UA) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1), android = /Android/.test(UA), phone = ios || android;
const inApp = /FBAN|FBAV|FB_IAB|Messenger|Zalo|Instagram|Line\/|TikTok|musical_ly|Bytedance|; wv\)/.test(UA); // trang mở trong Zalo, Facebook…: không cài được, phải mở bằng trình duyệt
const home = location.pathname.startsWith('/Learning-English-2Q/'); // chỉ cài được khi đang ở đúng địa chỉ của app
const LIVE = true; // trang github.io đã bật: bản mẫu trong Claude hiện nút dẫn sang trang cài
const usable = home || LIVE || /^(localhost|127\.)/.test(location.hostname);
export const installed = () => matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
let ask = null; const upd = () => dispatchEvent(new CustomEvent('caiapp'));
addEventListener('beforeinstallprompt', e => { e.preventDefault(); ask = e; upd(); });
addEventListener('appinstalled', () => { ask = null; store.set('cai', 1); toast('Đã cài xong. Mở 2Q English từ màn hình chính.', 4200); upd(); });
export const btn = (cls = 'btn sm paper', t = 'Cài app') => installed() || !usable ? '' : `<button class="${cls} cai" data-cai aria-label="Cài app lên máy">${ic('getapp')}<span>${t}</span></button>`;
// Android đã cho phép cài: chạm nút là hiện ngay khung cài của máy, không qua bước nào nữa
const cai = async () => { const a = ask; ask = null; a.prompt(); const { outcome } = await a.userChoice; if (outcome !== 'accepted') toast('Chưa cài. Để cài, chạm Cài app.'); };
export const bind = (root = document) => root.querySelectorAll('[data-cai]').forEach(b => b.onclick = () => { sfx('tap'); ask ? cai() : open(); });
// dải mời cài dưới thanh trên cùng ở Hành trình, chỉ trên điện thoại chưa cài; đóng thì 3 ngày sau mới hiện lại
export function moi(e) {
  if (!phone || installed() || !usable || Date.now() - store.get('caiDong', 0) < 3 * 864e5) return;
  const b = h(`<div class="cai-bar"><img src="${url('img/icon-192.png')}" alt="" width="44" height="44"><span><b>Cài app lên máy</b><small>Mở nhanh từ màn hình chính</small></span><button class="btn sm" data-cai>Cài app</button><button class="x" data-dong aria-label="Đóng">${ic('x')}</button></div>`), off = () => { b.remove(); e.classList.remove('co-cai'); };
  $('.hud', e)?.after(b); e.classList.add('co-cai'); bind(b); $('[data-dong]', b).onclick = () => { store.set('caiDong', Date.now()); off(); }; addEventListener('appinstalled', off, { once: true });
}

// ba hình nhỏ vẽ lại đúng chỗ cần chạm trên iPhone
const SHARE = '<path d="M12 15V3.600M8.200 7 12 3.200 15.800 7M8 10.500H6.500a1.500 1.500 0 0 0-1.500 1.500v7a1.500 1.500 0 0 0 1.500 1.500h11a1.500 1.500 0 0 0 1.500-1.500v-7a1.500 1.500 0 0 0-1.500-1.500H16" fill="none" stroke="currentColor" stroke-width="1.900" stroke-linecap="round" stroke-linejoin="round"/>';
const ADD = '<rect x="4" y="4" width="16" height="16" rx="4.500" fill="none" stroke="currentColor" stroke-width="1.900"/><path d="M12 8.300v7.400M8.300 12h7.400" stroke="currentColor" stroke-width="1.900" stroke-linecap="round"/>';
const g = (p, x, y, s, c) => `<svg x="${x}" y="${y}" width="${s}" height="${s}" viewBox="0 0 24 24" color="${c}">${p}</svg>`, ring = (x, y, r) => `<circle class="cham" cx="${x}" cy="${y}" r="${r}"/>`;
const pic = body => `<svg class="cai-pic" viewBox="0 0 200 118" aria-hidden="true"><rect width="200" height="118" rx="16" fill="#e7eef5"/>${body}</svg>`;
const bar = `<rect x="12" y="66" width="176" height="38" rx="19" fill="#fff"/><rect x="50" y="76" width="82" height="18" rx="9" fill="#e7eef5"/><text x="91" y="89" text-anchor="middle" font-size="10" font-weight="700" fill="#5b6b86">2Q English</text>`;
const P1 = pic(`<rect x="12" y="14" width="176" height="40" rx="12" fill="#12998a"/><circle cx="100" cy="34" r="11" fill="#ffc02e"/>${bar}${g('<path d="M14.500 6 8.500 12l6 6" fill="none" stroke="currentColor" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"/>', 22, 75, 20, '#9aa8bd')}${ring(158, 85, 17)}${g(SHARE, 146, 72, 24, '#0a7cff')}`);
const P2 = pic(`<rect x="14" y="12" width="172" height="94" rx="14" fill="#fff"/><g fill="#d9e2ec"><rect x="28" y="24" width="78" height="9" rx="4.500"/><rect x="28" y="84" width="92" height="9" rx="4.500"/></g><path d="M26 43h148M26 74h148" stroke="#eef2f6" stroke-width="2"/><rect class="chamr" x="20" y="45" width="160" height="28" rx="9"/><text x="30" y="63" font-size="12.500" font-weight="800" fill="#1f2f4d">Thêm vào MH chính</text>${g(ADD, 152, 48, 21, '#1f2f4d')}`);
const P3 = pic(`<g fill="#c9d6e3"><rect x="24" y="18" width="32" height="32" rx="9"/><rect x="64" y="18" width="32" height="32" rx="9"/><rect x="104" y="18" width="32" height="32" rx="9"/><rect x="144" y="18" width="32" height="32" rx="9"/><rect x="24" y="62" width="32" height="32" rx="9"/></g><clipPath id="cp"><rect x="68" y="61" width="30" height="30" rx="8"/></clipPath><image href="${url('img/icon-192.png')}" x="68" y="61" width="30" height="30" clip-path="url(#cp)"/><text x="83" y="110" text-anchor="middle" font-size="10" font-weight="800" fill="#1f2f4d">2Q English</text>${ring(83, 76, 21)}`);
const BA = pic(`<rect x="12" y="16" width="176" height="34" rx="17" fill="#fff"/><rect x="26" y="26" width="104" height="14" rx="7" fill="#e7eef5"/><g fill="#1f2f4d"><circle cx="168" cy="26" r="2.600"/><circle cx="168" cy="33" r="2.600"/><circle cx="168" cy="40" r="2.600"/></g>${ring(168, 33, 15)}<rect x="12" y="60" width="176" height="44" rx="12" fill="#12998a"/>`);
const muc = t => pic(`<rect x="60" y="10" width="128" height="98" rx="12" fill="#fff"/><g fill="#d9e2ec"><rect x="74" y="24" width="70" height="8" rx="4"/><rect x="74" y="84" width="84" height="8" rx="4"/></g><rect class="chamr" x="64" y="42" width="120" height="30" rx="8"/><text x="73" y="61" font-size="11.500" font-weight="800" fill="#1f2f4d">${t}</text>`);
const step = (n, p, t, s) => `<li><span class="n">${n}</span>${p}<b>${t}</b>${s ? `<small>${s}</small>` : ''}</li>`;
const head = (t, s) => `<div class="cai-h"><img src="${url('img/icon-192.png')}" alt="" width="68" height="68"><div><h2>${t}</h2><p class="muted">${s}</p></div></div>`;
const copy = async t => { try { await navigator.clipboard.writeText(t); toast('Đã chép địa chỉ. Dán vào trình duyệt.'); } catch { toast(t, 9000); } };

export async function open() {
  if (!home && !/^(localhost|127\.)/.test(location.hostname)) { // đang xem bản mẫu trong Claude: chuyển sang địa chỉ cài được
    const { svg } = await import('./qr.js'); return sheet(`${head('Cài 2Q English', 'Trang cài app có địa chỉ riêng.')}<div class="cai-qr">${phone ? '' : svg(WEB + '?cai=1', { size: 200, label: 'Mã QR mở app' })}<p>${phone ? 'Mở địa chỉ này rồi chạm Cài app.' : 'Quét mã bằng điện thoại hoặc mở trang trên máy này.'}</p></div><a class="btn big wide" href="${WEB}?cai=1" target="_blank" rel="noopener">${ic('getapp')}Mở trang cài app</a>`);
  }
  if (ask) { // Android, Chrome, Edge: cài thẳng
    const s = sheet(`${head('Cài 2Q English', 'Mở nhanh từ màn hình chính, xem lại bài khi mất mạng.')}<button class="btn big wide" data-ok>${ic('getapp')}Cài app</button>`);
    $('[data-ok]', s.el).onclick = () => { s.close(); cai(); }; return;
  }
  if (inApp) { // mở trong Zalo, Facebook, Messenger…: đi bằng nút ba chấm là chắc nhất, mở thẳng Chrome có máy được máy không
    const u = WEB + '?cai=1', s = sheet(`${head(`Mở bằng ${ios ? 'Safari' : 'Chrome'} để cài`, 'Trang đang mở trong một app khác nên chưa cài được.')}<ol class="cai-st two">${step(1, BA, 'Chạm nút ba chấm', 'Ở góc trên bên phải.')}${step(2, muc('Mở bằng trình duyệt'), 'Chọn mở bằng trình duyệt', `Trang mở lại trong ${ios ? 'Safari' : 'Chrome'}.`)}</ol>${android ? `<p class="muted" style="margin:0 0 10px;text-align:center">Hoặc chạm nút dưới đây để thử mở thẳng Chrome.</p><a class="btn wide" href="intent://${u.slice(8)}#Intent;scheme=https;package=com.android.chrome;S.browser_fallback_url=${encodeURIComponent(u)};end">Mở bằng Chrome</a>` : ''}<button class="btn paper wide" data-cp style="margin-top:10px">${ic('copy')}Chép địa chỉ</button>`);
    $('[data-cp]', s.el).onclick = () => copy(u); return;
  }
  if (ios) return sheet(`${head('Cách cài trên iPhone, iPad', 'Ba bước cài app.')}<ol class="cai-st">${step(1, P1, 'Chạm nút Chia sẻ', 'Nếu chưa thấy, chạm nút ba chấm cạnh thanh địa chỉ trước.')}${step(2, P2, 'Chọn Thêm vào MH chính', 'Kéo danh sách lên nếu chưa thấy.')}${step(3, P3, 'Chạm Thêm', 'Biểu tượng app nằm trên màn hình chính.')}</ol><button class="btn jade wide" data-x>Đã hiểu</button>`);
  if (android) return sheet(`${head('Cách cài trên điện thoại', 'Thực hiện trong Chrome.')}<ol class="cai-st two">${step(1, BA, 'Chạm nút ba chấm', 'Ở góc trên bên phải.')}${step(2, muc('Cài đặt ứng dụng'), 'Chọn Cài đặt ứng dụng', 'Một số máy ghi Thêm vào màn hình chính.')}</ol><button class="btn jade wide" data-x>Đã hiểu</button>`);
  const { svg } = await import('./qr.js'), mac = /Macintosh/.test(UA) && /Safari/.test(UA) && !/Chrome|Chromium|Edg/.test(UA);
  sheet(`${head('Cài 2Q English', mac ? 'Trên máy Mac, chọn Tệp rồi chọn Thêm vào Dock.' : 'Trên máy tính, mở trang bằng Chrome hoặc Edge rồi chọn Cài app.')}<div class="cai-qr">${svg(WEB + '?cai=1', { size: 200, label: 'Mã QR mở app trên điện thoại' })}<p>Để cài trên điện thoại, mở máy ảnh và quét mã này.</p></div>`);
}
// link có ?cai=1 (từ mã QR hoặc bản mẫu): mở luôn khung cài
if (/[?&]cai=1/.test(location.search) && !installed()) { const f = () => { removeEventListener('caiapp', f); if (!$('.sheet')) open(); }; addEventListener('caiapp', f); setTimeout(f, ios || inApp ? 1200 : 4200); }
