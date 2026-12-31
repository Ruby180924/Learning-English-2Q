"""Dựng tiếng cho một tập: lời (thu.py) + nhạc (nhac/) + tiếng thật quanh cảnh (tieng/) ⇒ audio/<tập>/{a,b}.mp3 (đủ), {a,b}-v.mp3 (chỉ lời), {a,b}.json (mốc câu, từ, miệng)
  python tron.py <tập> phim a|b     |     python tron.py <tập> bai   (extra.mp3 + words.mp3 + dict.json)
  RA = thư mục xuất (mặc định audio/<tập>) · CANH=1,2 chỉ ghép các cảnh này để nghe thử
  LOI = thư mục lời thu sẵn, mỗi câu hai tệp <số câu có lời>.wav và .json {t: lời, w: [[đầu, cuối] từng từ]}: dùng khi giọng không thu bằng thu.py. Nhịp không lời (không có ô a, b) thì dài theo ô giay
  CHIMOC = 1 chỉ ghi tệp mốc thời gian, không trộn tiếng. Không có LOI thì ước thời gian từng từ: đủ để dàn cảnh khi chưa thu giọng"""
import sys, os, json, re, hashlib, subprocess, numpy as np
from scipy.ndimage import uniform_filter1d, minimum_filter1d
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import canh as CN, thu as TH
ROOT = TH.ROOT; SR = 44100; rng = np.random.default_rng(7)
def rd(p, ch=1, af=None):
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, *(['-af', af] if af else []), '-f', 'f32le', '-ac', str(ch), '-ar', str(SR), '-'], capture_output=True); assert r.stdout, (p, r.stderr[-200:]); x = np.frombuffer(r.stdout, np.float32).astype(np.float64).copy(); return x if ch == 1 else x.reshape(-1, ch).T
def level(x, db):
    v = np.abs(x); r = np.sqrt((x[v > v.max() * .06] ** 2).mean()); return x * 10 ** (db / 20) / (r + 1e-9)
def trim(x, k=.012):
    e = np.where(np.abs(x) > k * max(.3, np.abs(x).max()))[0]; return x[max(0, e[0] - 700):e[-1] + 3000]
def fade(x, a, b): n, m = max(1, int(a * SR)), max(1, int(b * SR)); x = x.copy(); x[..., :n] *= np.linspace(0, 1, n) ** .8; x[..., -m:] *= np.linspace(1, 0, m) ** .8; return x
hp = lambda x, f: sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x); lp = lambda x, f: sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def room(kind):  # tiếng vang của nơi nói: bảo tàng rộng, lò rèn, sân cung điện, ngoài trời gần như không vang; vong: tiếng dội về nhiều lần
    s, wet, doi = dict(bao_tang=(1.3, .11, ()), lo_ren=(.5, .07, ()), nui=(1.7, .07, ()), san=(.8, .06, ()), troi=(.35, .02, ()), vong_san=(1.1, .08, ((.27, .2), (.55, .1), (.84, .05))), vong=(2.6, .16, ((.34, .42), (.68, .27), (1.03, .16), (1.4, .09)))).get(kind, (.25, .035, ())); n = int(s * SR); I = [lp(rng.normal(size=n) * np.exp(-np.arange(n) / SR * 6.5 / s), 5200) for _ in (0, 1)]; I = [i / np.sqrt((i ** 2).sum()) * wet for i in I]
    for k, i in enumerate(I):
        for t, g in doi: m = int((t + .011 * k) * SR); q = np.hanning(26) / 13; i[m:m + 26] += q * g  # mỗi lần dội xa hơn thì đục hơn
    return I
def speech(w, d, text, lv, them=0):  # lời của một câu, để nguyên như lúc diễn: không nén, không kéo nhịp. Chỉ đưa về mức chung rồi cho to nhỏ theo lời chỉ đạo (TH.to), nên câu thì thầm vẫn nhỏ, câu hét vẫn to
    x = hp(trim(rd(TH.path(w, d, text, lv))), 70); n = len(re.findall(r"[A-Za-z']+", text)); return level(x, -19 + them + TH.to(w, d, lv)), round(n / (len(x) / SR) * 60), TH.to(w, d, lv) + them
def nghi(text, lv): s = text.rstrip('"\' '); return (.34 if lv == 'a' else .26) + (.32 if s.endswith(('...', '…')) else .12 if s.endswith('?') else -.06 if s.endswith('!') else .04)  # chỗ nghỉ sau câu dài ngắn theo cách kết câu, không đều chằn chặn
_w = None
def words(a, text):
    c = f"{TH.T}/{hashlib.md5(text.encode() + np.round(a[::97], 4).tobytes()).hexdigest()[:14]}.json"  # đã nghe lại một lần thì nhớ, trộn lại không phải nghe nữa
    if os.path.exists(c): return json.load(open(c))
    r = _words(a, text); json.dump(r, open(c, 'w')); return r
def _words(a, text):
    global _w
    if _w is None:
        from faster_whisper import WhisperModel; _w = WhisperModel('base.en', device='cpu', compute_type='int8', cpu_threads=4)
    import difflib; W = text.split(); d = len(a) / SR; n = lambda s: re.sub(r'\W', '', s.lower()); x = resample_poly(a, 160, 441).astype(np.float32); hay = None
    for moi in (text, None):  # có lời làm mồi thì bắt tên riêng đúng hơn, nhưng đôi khi máy nuốt mất câu đầu: lệch thì nghe lại không mồi
        segs, _ = _w.transcribe(x, language='en', word_timestamps=True, beam_size=1, initial_prompt=moi, condition_on_previous_text=False); HH = [(n(w.word), w.start, w.end) for s in segs for w in s.words]; t = [None] * len(W); ok = 0
        for i, j, k in difflib.SequenceMatcher(None, [n(w) for w in W], [h[0] for h in HH], autojunk=False).get_matching_blocks():
            for q in range(k): t[i + q] = [HH[j + q][1], HH[j + q][2]]; ok += 1
        if hay is None or ok > hay[0]: hay = ok, t, HH
        if ok >= .85 * len(W): break
    ok, t, HH = hay
    on = np.where(np.abs(a) > .03)[0]; t0, t1 = on[0] / SR, on[-1] / SR; i = 0
    while i < len(W):
        if t[i] is None:
            j = i
            while j < len(W) and t[j] is None: j += 1
            a0 = t[i - 1][1] if i else t0; b0 = max(t[j][0] if j < len(W) else t1, a0 + .12 * (j - i)); L = [len(w) + 1 for w in W[i:j]]; c = np.cumsum([0] + L) / sum(L)
            for q in range(i, j): t[q] = [a0 + (b0 - a0) * c[q - i], a0 + (b0 - a0) * c[q - i + 1]]
            i = j
        else: i += 1
    return [[round(float(x), 2) for x in z] for z in t], ok / len(W), ' '.join(h[0] for h in HH)
def mp3(x, path, br):
    x = np.atleast_2d(x); r = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', str(x.shape[0]), '-i', '-', '-c:a', 'libmp3lame', '-b:a', br, path], input=x.T.astype(np.float32).tobytes(), capture_output=True); assert not r.returncode, r.stderr
def lufs(x):
    x = np.atleast_2d(x); e = subprocess.run(['ffmpeg', '-hide_banner', '-f', 'f32le', '-ar', str(SR), '-ac', str(x.shape[0]), '-i', '-', '-af', 'ebur128', '-f', 'null', '-'], input=x.T.astype(np.float32).tobytes(), capture_output=True, text=False).stderr.decode(); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1])
def master(x, to):
    x = x * 10 ** ((to - lufs(x)) / 20); g = np.minimum(1, .8 / (np.abs(x).max(0) + 1e-6)); return x * uniform_filter1d(minimum_filter1d(g, 2401), 2401)  # hạ êm từ trước chỗ to 27 phần nghìn giây: không đỉnh nào quá -1,9 dBFS, còn chỗ cho mp3 nảy lên
def clip(f, cut, db, a=.02, b=None, af=None):
    x = rd(CN.tep(f), 2, af); s, e = cut; x = x[:, int(s * SR):int(e * SR)]; d = x.shape[1] / SR; return fade(np.stack([level(x[0], db), level(x[1], db)]) if np.abs(x[1] - x[0]).max() > 1e-4 else np.stack([level(x[0], db)] * 2), min(a, d * .3), min(b if b is not None else min(.6, d * .3), d * .5))
def bed(f, cut, db, n, off=0):  # tiếng nền kéo dài: lặp lại, nối mềm
    x = clip(f, cut, db, 1.0, 1.0); L = x.shape[1]; h = L - SR; y = np.zeros((2, n + L)); k = -int(off * h)
    while k < n: s = max(0, -k); y[:, k + s:k + L] += x[:, s:]; k += h
    return y[:, :n]
def moc(m, c, lv):  # mốc của một việc trong câu, tính ra giây của cả phim: cùng cách ghi và cùng thứ tự ưu tiên như js/stage/film.js
    if 's' in m: return c['t'] + m['s']
    if 'chu' in m: return c['q'] + c['w'][min(m['chu']['ab'.index(lv)], len(c['w']) - 1)][0] + m.get('tu', 0)
    if 'tu' in m: return c['q'] + m['tu']
    if 'het' in m: return c['q'] + c['d'] + m['het']
    return c['t'] + m.get('at', 0) * (c['e'] - c['t'])
def duong(P, n, dau=0.):  # đường to nhỏ theo thời gian: P = [(giây, dB, số giây để đổi)], trước điểm đầu là dau dB. Trả về hệ số nhân cho từng mẫu
    h = 256; k = n // h + 2; t = np.arange(k) * h / SR; y = np.full(k, float(dau))
    for a, v, d in sorted(P, key=lambda z: z[0]): i = np.searchsorted(t, a); y[i:] = v + (y[min(i, k - 1)] - v) * np.clip(1 - (t[i:] - a) / max(d, .01), 0, 1)
    g = 10 ** (y / 20); g[y <= -59] = 0; return np.interp(np.arange(n), np.arange(k) * h, g)
def tu_kich_ban(E, sc, lv, ten):  # mưa, mực nước: đọc thẳng từ ô do của kịch bản, sang cảnh mới thì về 0
    P = []
    for s, z in zip(E['scenes'], sc):
        P.append((max(0, z['t'] - .05), 0., .3))
        for b, c in zip(s['beats'], z['b']): P += [(max(z['t'], moc(o, c, lv)), float(o['rain'] if ten == 'rain' else o['level']), o.get('dur') or .5) for o in b.get('do', []) if (ten == 'rain' and 'rain' in o) or (ten == 'water' and o.get('o') == 'water' and 'level' in o)]
    return P
def san(i, text):  # lời thu sẵn trong thư mục LOI; ghép nhiều giọng thì ghi vào json ô gop: [số tệp...]
    p = f"{os.environ['LOI']}/{i}"; J = json.load(open(p + '.json')); return level(hp(rd(p + '.wav'), 70), -19 + J.get('to', 0)), J['w']
def uoc(tx, giay, pre):  # chưa thu giọng: ước câu dài bao lâu, từng từ ở đâu, đủ để dàn cảnh. Có giọng thật thì chạy lại là khớp
    W = tx.split(); L = np.array([len(re.sub(r'\W', '', w)) + 2.2 + (3.5 if w[-1] in '.!?…' and i < len(W) - 1 else 0) for i, w in enumerate(W)]); d = min(sum(L) * .062 + .2, max(.5, giay - pre - .25)); c = np.cumsum([0, *L]) / L.sum() * d; n = int(d * SR)
    return np.sin(np.arange(n) / SR * 2 * np.pi * 180) * (.25 + .2 * np.abs(np.sin(np.arange(n) / SR * 2 * np.pi * 2.1))), [[round(float(a), 2), round(float(a + (b - a) * .86), 2)] for a, b in zip(c, c[1:])]
def film(ep, lv):
    E = json.load(open(f'{ROOT}/content/{ep}.json')); t = 0.; V = []; sc = []; log = []; R = CN.RIENG.get(ep, {}); i = 0
    for j, s in enumerate(E['scenes']):
        s['j'] = j
        for b in s['beats']: b['i'] = i; i += 1
    if os.environ.get('CANH'): E['scenes'] = [E['scenes'][int(i)] for i in os.environ['CANH'].split(',')]  # nghe thử vài cảnh; nhớ đặt RA sang chỗ khác
    for s in E['scenes']:
        a0 = t; B = []
        for b in s['beats']:
            tx = (b.get(lv) or [''])[0]
            if not tx: B.append(dict(t=round(t, 3), q=round(t, 3), d=0, e=round(t + b['giay'], 3), w=[], m='')); t += b['giay']; continue
            if os.environ.get('CHIMOC') and not os.environ.get('LOI'): a, w = uoc(tx, b['giay'], b.get('pre', .22)); acc, heard, v, k = 1, '', 0, 0
            elif os.environ.get('LOI'): a, w = san(b['cau'], tx); acc, heard, v, k = 1, '', 0, 0; a = a * 10 ** (R.get('giong', {}).get(b['i'], 0) / 20)
            else:
                H = [speech(x, b.get('dien'), tx, lv, R.get('giong', {}).get(b['i'], 0)) for x in (b['w'], *b.get('cung', []))]; a, v, k = H[0]; w, acc, heard = words(a, tx)
                if len(H) > 1: a = np.sum([np.pad(z[0], (0, max(len(y[0]) for y in H) - len(z[0]))) for z in H], 0) * .72  # nhiều bạn cùng hô
            log.append((b['i'], b['w'], v, k, round(acc, 2), '' if acc > .75 else heard)); pre = b.get('pre', .22); q = t + pre; d = len(a) / SR; hop = SR // 20; post = max(b.get('post', nghi(tx, lv)), b.get('giay', 0) - pre - d)
            en = np.array([np.sqrt((a[i:i + hop] ** 2).mean()) for i in range(0, len(a), hop)]); en = np.clip(en / (np.percentile(en, 92) + 1e-6), 0, 1); B.append(dict(t=round(t, 3), q=round(q, 3), d=round(d, 3), e=round(q + d + post, 3), w=w, m=''.join(chr(48 + int(x * 9.99)) for x in en))); V.append((q, a, b, s)); t = q + d + post
        sc.append(dict(t=round(a0, 3), e=round(t, 3), b=B))
    if os.environ.get('CHIMOC'): ra = os.environ.get('RA', f'{ROOT}/audio/{ep}'); os.makedirs(ra, exist_ok=True); json.dump(dict(d=round(t + .5, 2), s=sc), open(f'{ra}/{lv}.json', 'w'), separators=(',', ':')); return print(ep, lv, round(t, 1), 'giây, chỉ ghi mốc')  # dàn cảnh cần mốc trước, trộn sau
    n = int((t + 1.0) * SR); dry = np.zeros(n); vo = np.zeros((2, n)); amb = np.zeros((2, n)); fx = np.zeros((2, n)); mu = np.zeros((2, n)); C = {b['i']: c for s, z in zip(E['scenes'], sc) for b, c in zip(s['beats'], z['b'])}
    for q, a, b, s in V:
        i = int(q * SR); m = min(len(a), n - i); dry[i:i + m] += a[:m]; p = CN.CHO.get(b['w'], 0); K = room(R.get('vang', {}).get(b['i']) or CN.canh(ep, s['j'], s).get('vang')); wet = [fftconvolve(a, r) for r in K]; z = min(len(wet[0]), n - i)
        for c, g in ((0, 1 - max(0, p)), (1, 1 + min(0, p))): vo[c, i:i + m] += a[:m] * g; vo[c, i:i + z] += wet[c][:z]
    def dat(L, y, i): i = max(0, int(i * SR)); m = min(y.shape[1], n - i); m > 0 and np.add(L[:, i:i + m], y[:, :m], out=L[:, i:i + m])
    mua, nuoc = (duong([(a, 20 * np.log10(max(v, .001)) if v > .02 else -60, d) for a, v, d in tu_kich_ban(E, sc, lv, k)], n, -60) for k in ('rain', 'water'))
    for s, z in zip(E['scenes'], sc):
        k = CN.canh(ep, s['j'], s); i0 = max(0, int((z['t'] - .5) * SR)) if z is not sc[0] else 0; i1 = min(n, int((z['e'] + .5) * SR)); L = i1 - i0; off = s['j'] * .37 % 1
        for f, cut, db in k.get('nen', []): amb[:, i0:i1] += fade(bed(f, cut, db, L, off), .9, .9)
        for lop, g, them in ((CN.MUA, mua, k.get('mua', 0)), (CN.NUOC, nuoc, k.get('nuoc', 0))):
            if g[i0:i1].max() > 0:
                for f, cut, db in lop: amb[:, i0:i1] += fade(bed(f, cut, db + them, L, off), .05, .5) * g[i0:i1]
        for f, cut, db, at in k.get('diem', []):
            for u in at: dat(amb, clip(f, cut, db), i0 / SR + (u if u >= 1 else u * (L / SR)))
        for b, c in zip(s['beats'], z['b']):
            for f, cut, db, at, *o in CN.hieu(ep, b['i'], b): dat(fx, clip(f, cut, db, *(o or [])), moc(b.get('sfxt') or {}, c, lv) + at)
        if not R.get('nhac'): x = CN.nhac(s['music'], rd, L); mu[:, i0:i1] += fade(np.stack([level(x[0], -24), level(x[1], -24)]), .8 if s['j'] else .25, 1.0)
    for i, m, f, cut, db, o in R.get('them', []): i in C and dat(fx, clip(f, cut, db, *o), moc(m, C[i], lv))
    amb *= duong([(moc(m, C[i], lv), db, d) for i, m, db, d in R.get('nen', []) if i in C], n)
    N = sorted((max(0, moc(m, C[i], lv)), ten, db, d) for i, m, ten, db, d in [(i, m, f or ('' if f == '' else '-'), db, d) for i, m, f, db, d in R.get('nhac', [])] if i in C); G = []  # gom thành từng đoạn: một bản nhạc cùng đường to nhỏ của nó
    for a, ten, db, d in N:
        if ten == '': G and G[-1][1] != '-' and G[-1][2].append((a, db, d))
        else:
            if G and G[-1][1] != '-': G[-1][2].append((a, -60, d)); G[-1][3] = a + d
            G.append([a, ten, [(a, db, d)], t + 1])
    for a, ten, P, b in G:
        if ten != '-': i0 = int(a * SR); i1 = min(n, int((b + .1) * SR)); x = CN.nhac(ten, rd, i1 - i0); mu[:, i0:i1] += np.stack([level(y, -24) for y in x]) * duong([(p - a, v, d) for p, v, d in P], i1 - i0, -60)
    e = uniform_filter1d(np.clip(uniform_filter1d(np.abs(dry), 5000) * 18, 0, 1), 13000); amb *= 10 ** (CN.NEN / 20); fx *= 10 ** (CN.TIENG / 20)
    giua = lambda x: sosfilt(butter(2, (900, 4500), 'band', fs=SR, output='sos'), x)  # khoảng tần số của phụ âm: khi có lời thì nền và nhạc nhường riêng khoảng này, mưa bão vẫn to mà vẫn nghe rõ chữ
    mu = (mu - giua(mu) * .45 * e) * (1 - .52 * e); amb = (amb - giua(amb) * .6 * e) * (1 - .28 * e); fx *= 1 - .35 * e
    loi = sosfilt(butter(2, (300, 4000), 'band', fs=SR, output='sos'), vo.mean(0)); sau = sosfilt(butter(2, (300, 4000), 'band', fs=SR, output='sos'), (mu + amb + fx).mean(0)); P = []  # kéo tay như người trộn phim: câu nào lời chưa nổi đủ trên nền thì hạ nền riêng câu đó
    for s, z in zip(E['scenes'], sc):
        for b, c in zip(s['beats'], z['b']):
            if not c['d']: continue
            u, v = int(c['q'] * SR), int((c['q'] + c['d']) * SR); r = np.sqrt(uniform_filter1d(loi[u:v] ** 2, 882)); on = r > r.max() * .15; thieu = CN.canh(ep, s['j'], s).get('noi', 13) - 10 * np.log10((loi[u:v][on] ** 2).mean() / ((sau[u:v][on] ** 2).mean() + 1e-12))
            if thieu > .3: P += [(c['q'] - .3, -min(14, thieu), .28), (c['q'] + c['d'], 0, .4)]
    g = duong(P, n); mu *= g; amb *= g; fx *= np.sqrt(g)
    x = master(vo + mu + amb + fx, -16); x[:, -int(.8 * SR):] *= np.linspace(1, 0, int(.8 * SR))
    ra = os.environ.get('RA', f'{ROOT}/audio/{ep}'); os.makedirs(ra, exist_ok=True); mp3(x, f'{ra}/{lv}.mp3', '96k'); mp3(master(dry[None], -17), f'{ra}/{lv}-v.mp3', '64k'); json.dump(dict(d=round(t + .5, 2), s=sc), open(f'{ra}/{lv}.json', 'w'), separators=(',', ':'))
    if os.environ.get('LOP'): np.savez_compressed(os.environ['LOP'], **{k: v.mean(0)[::4].astype(np.float32) for k, v in dict(vo=vo, mu=mu, amb=amb, fx=fx, x=x).items()})  # để đo lời nổi trên nền bao nhiêu
    print(ep, lv, round(t, 1), 'giây'); [print('  ', *l) for l in log]
    for nm, y in (('lời', vo), ('nhạc', mu), ('nền', amb), ('hiệu ứng', fx)): print('  ', nm, round(lufs(y), 1), 'LUFS')
def lesson(ep):
    J = json.load(open(f'{ROOT}/content/{ep}.lesson.json')); ws = json.load(open(f'{ROOT}/content/{ep}.words.json')); low = []
    def sprite(items, path, br, gap):
        out, pos, X = {}, 0, []
        for k, a in items: a = fade(a, .008, .03); out[k] = [round(pos / SR, 3), round(len(a) / SR + .05, 3)]; z = np.zeros(int(gap * SR)); X += [a, z]; pos += len(a) + len(z)
        mp3(np.concatenate(X), path, br); return out
    def L():
        for k, (t, w) in J['lines'].items():
            a, v, r = speech(w, TH.bai(J, k, w), t, 'a'); _, acc, heard = words(a, t); (acc < .7) and low.append((k, t, heard)); yield k, a
    os.makedirs(f'{ROOT}/audio/{ep}', exist_ok=True); x = sprite(L(), f'{ROOT}/audio/{ep}/extra.mp3', '64k', .25); p = f'{ROOT}/audio/{ep}/dict.json'; W = json.load(open(p))['w'] if os.path.exists(p) else {}
    if set(ws) - set(W): import build_ep as BE; fix = dict(a='uh', i='I', giong='Zawng', quy='Kwee', quan='Kwahn', hung='Hoong', phu='Foo', dong='Dohng', soc='Sawk', son='Sun', tinh='Ting', thuy='Twee', mi='Mee', nuong='Noong', tan='Tahn', vien='Vee-en') | {"giong's": "Zawng's"}; W = sprite(((k, level(trim(resample_poly(BE.voice('nar', fix.get(k, k) + '.', .92), 441, 320)), -19)) for k in ws), f'{ROOT}/audio/{ep}/words.mp3', '56k', .18)  # từ đơn: giọng cô giáo đọc rõ từng từ (Kokoro)
    json.dump(dict(w=W, x=x, vi=J['vi']), open(f'{ROOT}/audio/{ep}/dict.json', 'w'), ensure_ascii=False, separators=(',', ':')); print('từ', len(W), 'câu', len(x), 'nghe lại lệch:', low)
if __name__ == '__main__': lesson(sys.argv[1]) if sys.argv[2] == 'bai' else film(sys.argv[1], sys.argv[3])
