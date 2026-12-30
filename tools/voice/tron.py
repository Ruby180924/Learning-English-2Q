"""Dựng tiếng cho một tập: lời (thu.py) + nhạc (nhac/) + tiếng thật quanh cảnh (tieng/) ⇒ audio/<tập>/{a,b}.mp3 (đủ), {a,b}-v.mp3 (chỉ lời), {a,b}.json (mốc câu, từ, miệng)
  python tron.py <tập> phim a|b     |     python tron.py <tập> bai   (extra.mp3 + words.mp3 + dict.json)"""
import sys, os, json, re, hashlib, subprocess, numpy as np
from scipy.ndimage import uniform_filter1d
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import canh as CN
if os.environ.get('GIONG') == 'fish': import fish as TH
else: import thu as TH
ROOT = TH.ROOT; SR = 44100; rng = np.random.default_rng(7)
def rd(p, ch=1, af=None):
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, *(['-af', af] if af else []), '-f', 'f32le', '-ac', str(ch), '-ar', str(SR), '-'], capture_output=True); assert r.stdout, (p, r.stderr[-200:]); x = np.frombuffer(r.stdout, np.float32).astype(np.float64).copy(); return x if ch == 1 else x.reshape(-1, ch).T
def level(x, db):
    v = np.abs(x); r = np.sqrt((x[v > v.max() * .06] ** 2).mean()); return x * 10 ** (db / 20) / (r + 1e-9)
def trim(x, k=.012):
    e = np.where(np.abs(x) > k * max(.3, np.abs(x).max()))[0]; return x[max(0, e[0] - 700):e[-1] + 3000]
def fade(x, a, b): n, m = max(1, int(a * SR)), max(1, int(b * SR)); x = x.copy(); x[..., :n] *= np.linspace(0, 1, n) ** .8; x[..., -m:] *= np.linspace(1, 0, m) ** .8; return x
hp = lambda x, f: sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x); lp = lambda x, f: sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def room(kind):  # tiếng vang của nơi nói: bảo tàng rộng, lò rèn, ngoài trời gần như không vang
    s, wet = dict(bao_tang=(1.3, .11), lo_ren=(.5, .07), nui=(1.7, .07)).get(kind, (.25, .035)); n = int(s * SR); I = [lp(rng.normal(size=n) * np.exp(-np.arange(n) / SR * 6.5 / s), 5200) for _ in (0, 1)]; return [i / np.sqrt((i ** 2).sum()) * wet for i in I]
WPM = dict(a=(112, 132), b=(132, 158))  # nhịp đọc cho phép: chậm quá thì đẩy nhanh, không đổi cao độ
def speech(w, tone, text, lv):
    p = TH.path(w, tone, text); x = trim(rd(p)); n = len(re.findall(r"[A-Za-z']+", text)); v = n / (len(x) / SR) * 60; lo, hi = WPM[lv]; k = 1.0
    if n > 4 and v < lo: k = min(1.22, lo / v)
    elif n > 4 and v > hi * 1.12: k = max(.93, hi * 1.12 / v)  # kéo chậm quá 7% nghe mất tự nhiên: câu nào nhanh quá thì thu lại bằng giọng gốc chậm (CHAM)
    k *= TH.CAST.get(w, {}).get('nhip', 1)
    if abs(k - 1) > .03: x = trim(rd(p, af=f'rubberband=tempo={k:.3f}:pitchq=quality:formant=preserved'))
    y = hp(x, 75); e = uniform_filter1d(np.abs(y), 900); g = np.minimum(1, (np.percentile(e, 80) * 1.1 / (e + 1e-6)) ** .35); return level(y * np.minimum(g, 1.25), -19), round(v), round(k, 2)
_w = None
def words(a, text):
    c = f"{TH.T}/{hashlib.md5(text.encode() + np.round(a[::97], 4).tobytes()).hexdigest()[:14]}.json"  # đã nghe lại một lần thì nhớ, trộn lại không phải nghe nữa
    if os.path.exists(c): return json.load(open(c))
    r = _words(a, text); json.dump(r, open(c, 'w')); return r
def _words(a, text):
    global _w
    if _w is None:
        from faster_whisper import WhisperModel; _w = WhisperModel('base.en', device='cpu', compute_type='int8', cpu_threads=4)
    import difflib; W = text.split(); segs, _ = _w.transcribe(resample_poly(a, 160, 441).astype(np.float32), language='en', word_timestamps=True, beam_size=1, initial_prompt=text, condition_on_previous_text=False); n = lambda s: re.sub(r'\W', '', s.lower()); HH = [(n(w.word), w.start, w.end) for s in segs for w in s.words]; d = len(a) / SR
    m = difflib.SequenceMatcher(None, [n(w) for w in W], [h[0] for h in HH], autojunk=False); t = [None] * len(W); ok = 0
    for i, j, k in m.get_matching_blocks():
        for q in range(k): t[i + q] = [HH[j + q][1], HH[j + q][2]]; ok += 1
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
    x = x * 10 ** ((to - lufs(x)) / 20); pk = uniform_filter1d(np.abs(x).max(0), 60); g = np.minimum(1, .84 / (pk + 1e-6)); g = np.minimum(g, uniform_filter1d(g, 2400)); return np.clip(x * g, -.93, .93)
def clip(f, cut, db, a=.02, b=None, af=None):
    x = rd(CN.tep(f), 2, af); s, e = cut; x = x[:, int(s * SR):int(e * SR)]; d = x.shape[1] / SR; return fade(np.stack([level(x[0], db), level(x[1], db)]) if np.abs(x[1] - x[0]).max() > 1e-4 else np.stack([level(x[0], db)] * 2), min(a, d * .3), min(b if b is not None else min(.6, d * .3), d * .5))
def bed(f, cut, db, n, off=0):  # tiếng nền kéo dài: lặp lại, nối mềm
    x = clip(f, cut, db, 1.0, 1.0); L = x.shape[1]; h = L - SR; y = np.zeros((2, n + L)); k = -int(off * h)
    while k < n: s = max(0, -k); y[:, k + s:k + L] += x[:, s:]; k += h
    return y[:, :n]
def film(ep, lv):
    E = json.load(open(f'{ROOT}/content/{ep}.json')); t = 0.; V = []; sc = []; log = []
    for s in E['scenes']:
        a0 = t; B = []
        for b in s['beats']:
            tx = b[lv][0]; a, v, k = speech(b['w'], b.get('tone'), tx, lv); w, acc, heard = words(a, tx); log.append((b['w'], v, k, round(acc, 2), '' if acc > .75 else heard)); pre = b.get('pre', .22); post = b.get('post', .34 if lv == 'a' else .26); q = t + pre; d = len(a) / SR; hop = SR // 20
            en = np.array([np.sqrt((a[i:i + hop] ** 2).mean()) for i in range(0, len(a), hop)]); en = np.clip(en / (np.percentile(en, 92) + 1e-6), 0, 1); B.append(dict(t=round(t, 3), q=round(q, 3), d=round(d, 3), e=round(q + d + post, 3), w=w, m=''.join(chr(48 + int(x * 9.99)) for x in en))); V.append((q, a, b['w'], s)); t = q + d + post
        sc.append(dict(t=round(a0, 3), e=round(t, 3), b=B))
    n = int((t + 1.0) * SR); dry = np.zeros(n); vo = np.zeros((2, n)); amb = np.zeros((2, n)); fx = np.zeros((2, n)); mu = np.zeros((2, n))
    for q, a, w, s in V:
        i = int(q * SR); m = min(len(a), n - i); dry[i:i + m] += a[:m]; p = CN.CHO.get(w, 0); R = room(CN.CANH.get(s['set'], {}).get('vang')); wet = [fftconvolve(a, r) for r in R]; z = min(len(wet[0]), n - i)
        for c, g in ((0, 1 - max(0, p)), (1, 1 + min(0, p))): vo[c, i:i + m] += a[:m] * g; vo[c, i:i + z] += wet[c][:z]
    for j, (s, z) in enumerate(zip(E['scenes'], sc)):
        C = CN.CANH.get(s['set'], {}); i0 = max(0, int((z['t'] - .5) * SR)) if j else 0; i1 = min(n, int((z['e'] + .5) * SR)); L = i1 - i0
        for f, cut, db in C.get('nen', []): amb[:, i0:i1] += fade(bed(f, cut, db, L, (j * .37) % 1), .9, .9)
        for f, cut, db, at in C.get('diem', []):
            for u in at:
                y = clip(f, cut, db); i = i0 + int((u if u >= 1 else u * (L / SR)) * SR); m = min(y.shape[1], n - i)
                if m > 0: amb[:, i:i + m] += y[:, :m]
        x = CN.nhac(s['music'], rd, L); mu[:, i0:i1] += fade(np.stack([level(x[0], -24), level(x[1], -24)]), .8 if j else .25, 1.0)
        for b, c in zip(s['beats'], z['b']):
            for f, cut, db, at, *o in CN.HIEU_UNG.get(b.get('sfx'), []):
                y = clip(f, cut, db, *(o or [])); i = max(0, int((c['t'] + at) * SR)); m = min(y.shape[1], n - i); fx[:, i:i + m] += y[:, :m]
    e = uniform_filter1d(np.clip(uniform_filter1d(np.abs(dry), 5000) * 18, 0, 1), 13000); amb *= 10 ** (CN.NEN / 20); fx *= 10 ** (CN.TIENG / 20); x = vo + mu * (1 - .60 * e) + amb * (1 - .25 * e) + fx * (1 - .35 * e); x = master(x, -16); x[:, -int(.8 * SR):] *= np.linspace(1, 0, int(.8 * SR))
    ra = os.environ.get('RA', f'{ROOT}/audio/{ep}'); mp3(x, f'{ra}/{lv}.mp3', '96k'); mp3(master(dry[None], -17), f'{ra}/{lv}-v.mp3', '64k'); json.dump(dict(d=round(t + .5, 2), s=sc), open(f'{ra}/{lv}.json', 'w'), separators=(',', ':'))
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
            a, v, r = speech(w, None, t, 'a'); _, acc, heard = words(a, t); (acc < .7) and low.append((k, t, heard)); yield k, a
    x = sprite(L(), f'{ROOT}/audio/{ep}/extra.mp3', '64k', .25); D = json.load(open(f'{ROOT}/audio/{ep}/dict.json')); W = D['w']
    if set(ws) - set(W): import build_ep as BE; fix = dict(a='uh', i='I', giong='Giong', quy='Quy', quan='Quan'); W = sprite(((k, level(trim(resample_poly(BE.voice('nar', fix.get(k, k) + '.', .92), 441, 320)), -19)) for k in ws), f'{ROOT}/audio/{ep}/words.mp3', '56k', .18)  # từ đơn: giọng cô giáo đọc rõ từng từ (Kokoro)
    json.dump(dict(w=W, x=x, vi=J['vi']), open(f'{ROOT}/audio/{ep}/dict.json', 'w'), ensure_ascii=False, separators=(',', ':')); print('từ', len(W), 'câu', len(x), 'nghe lại lệch:', low)
if __name__ == '__main__': lesson(sys.argv[1]) if sys.argv[2] == 'bai' else film(sys.argv[1], sys.argv[3])
