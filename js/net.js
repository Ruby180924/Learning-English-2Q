// Phòng đấu: nối các máy với nhau. Trong Claude dùng phòng trực tiếp, ngoài ra dùng kênh giữa hai thẻ trên cùng một máy.
// Tin có thể rơi mất ⇒ luôn gửi trạng thái đầy đủ; hold() gửi ngay, nhắc lại hai lần liền rồi tự gửi lại mỗi 2 giây.
const EVERY = 2000, GONE = 7500;
const rid = () => Math.random().toString(36).slice(2, 10);
// mỗi thẻ một mã riêng: hai thẻ trên một máy là hai người chơi
export const myId = (() => { try { return sessionStorage.eng2qId ||= rid(); } catch { return rid(); } })();
const slow = (p, ms) => Promise.race([p, new Promise(r => setTimeout(() => r(null), ms))]);

async function claudeRoom(name) { // null khi không có hoặc không được phép
  try { if (!window.claude?.use) return null; const r = await slow(Promise.resolve(window.claude.use('room')), 9000); if (!r?.join) return null; return await slow(Promise.resolve(r.join(name)), 6000); } catch (e) { console.warn('Không dùng được phòng Claude', e); return null; }
}
export async function room(code) {
  const name = 'eng2q-' + String(code).toUpperCase(), subs = {}, held = {}, peers = {}, offs = []; let onP = () => { }, mine = {}, dead = false;
  // phong bì: _ mã người gửi, d nội dung; nhận được ở dạng nào cũng gỡ ra được
  const open = m => m?._ ? m : m?.data?._ ? m.data : m?.payload?._ ? m.payload : null;
  const take = (topic, m) => { const e = open(m); if (dead || !e || e._ === myId) return; (subs[topic] || []).forEach(f => { try { f(e.d, e._); } catch (x) { console.error(x); } }); };
  const api = { id: myId, code, kind: 'none', send() { }, on(t, f) { (subs[t] ||= []).push(f); return () => { subs[t] = subs[t].filter(x => x !== f); }; }, hold(t, d) { held[t] = d; api.send(t, d); for (const ms of [260, 800]) setTimeout(() => !dead && held[t] === d && api.send(t, d), ms); }, drop(t) { delete held[t]; }, presence() { }, onPeers(f) { onP = f; f(Object.values(peers)); }, leave() { if (dead) return; dead = true; offs.forEach(f => { try { f(); } catch { } }); } };
  const tick = setInterval(() => { for (const t in held) api.send(t, held[t]); }, EVERY); offs.push(() => clearInterval(tick));

  const g = await claudeRoom(name);
  if (g) {
    api.kind = 'claude'; const wired = new Set(), wire = t => { if (wired.has(t)) return; wired.add(t); const off = g.on(t, (...a) => take(t, a.find(open) ?? a[0])); if (typeof off === 'function') offs.push(off); }, on0 = api.on;
    api.on = (t, f) => { wire(t); return on0(t, f); }; api.send = (t, d) => { try { Promise.resolve(g.emit(t, { _: myId, d })).catch(() => { }); } catch (e) { console.warn(e); } };
    api.presence = p => { mine = { ...mine, ...p }; try { g.presence?.(mine); } catch { } }; api.onPeers = f => { onP = f; try { g.onPeers?.(l => f([].concat(l || []))); } catch { } }; offs.push(() => g.leave?.()); return api;
  }
  if ('BroadcastChannel' in window) {
    let ch; try { ch = new BroadcastChannel(name); } catch { return api; }
    api.kind = 'local'; const tell = () => onP(Object.values(peers)), beat = () => post('@p', mine), post = (t, d) => { if (!dead) try { ch.postMessage({ t, _: myId, d }); } catch { } };
    ch.onmessage = ({ data: m }) => { if (!m?._ || m._ === myId) return; if (m.t === '@p') { const nw = !peers[m._]; peers[m._] = { id: m._, ...m.d, seen: Date.now() }; if (nw) beat(); tell(); } else if (m.t === '@x') { delete peers[m._]; tell(); } else take(m.t, m); };
    api.send = post; api.presence = p => { mine = { ...mine, ...p }; beat(); }; const iv = setInterval(() => { beat(); const n = Date.now(); let ch = 0; for (const k in peers) if (n - peers[k].seen > GONE) { delete peers[k]; ch = 1; } if (ch) tell(); }, EVERY); beat();
    offs.push(() => { clearInterval(iv); try { ch.postMessage({ t: '@x', _: myId }); ch.close(); } catch { } });
  }
  return api;
}
