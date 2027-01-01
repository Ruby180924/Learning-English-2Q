"""Tiếng bài học (từ đơn, câu luyện) bằng giọng mã nguồn mở Kokoro, không tốn credit: python3 tools/voice/bai.py ep02 ep03 [RA=thư mục]
Ra audio/<tập>/words.mp3, extra.mp3, dict.json. Câu nào đọc rồi thì nhớ trong TAKES/bai, chạy lại chỉ đọc câu mới.
Giọng bài học đọc chậm, rõ, không diễn. Người học nghe giọng diễn (ElevenLabs) ở phim và ở câu nói trùng lời phim."""
import sys, os, json, re, hashlib, numpy as np
from concurrent.futures import ProcessPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import tron as T
ROOT = T.ROOT; NHO = os.path.join(os.environ.get('TAKES', '/tmp/takes'), 'bai'); KD = os.environ.get('KOKORO', '/tmp/kokoro')
# vai: (mẫu giọng, tốc độ, nâng cao độ nửa cung). Chỉ nâng nhẹ cho giọng còn tự nhiên
GIONG = dict(nar=('af_heart', .88, 0), quan=('am_puck', .92, 1.6), queenie=('af_bella', .92, 1.0), quy=('am_liam', .92, 2.4), sontinh=('am_michael', .90, 0), thuytinh=('am_fenrir', .90, 0), minuong=('af_sarah', .90, 0), king=('bm_george', .88, -.8), lang=('am_michael', .90, .6), antiem=('am_eric', .90, 0), leloi=('am_fenrir', .88, -.5), kimquy=('bm_lewis', .84, -1.0), mother=('af_sarah', .90, 0))
SAY = [(r'\bLang Lieu', 'Lahng Lew'), (r'\bMi Nuong', 'Mee Noong'), (r'\bSon Tinh', 'Sun Ting'), (r'\bThuy Tinh', 'Twee Ting'), (r'\bTinh\b', 'Ting'), (r'\bAn Tiem', 'Ahn Tee-em'), (r'\bLe Loi', 'Lay Loy'), (r'\bLe Than', 'Lay Tun'), (r'\bHoan Kiem', 'Hwahn Kee-em'), (r'\bThuan Thien', 'Twun Tee-en'), (r'\bQuy\b', 'Kwee'), (r'\bQuan\b', 'Kwahn'), (r'\bGiong\b', 'Zawng'), (r'\bMai\b', 'My'), (r'\bLam\b', 'Lahm')]
TU = dict(a='uh', i='I', giong='Zawng', quy='Kwee', quan='Kwahn', son='sun', tinh='Ting', thuy='Twee', mi='Mee', nuong='Noong', lang='Lahng', lieu='Lew', le='Lay', loi='Loy', tiem='Tee-em', hoan='Hwahn', kiem='Kee-em', thuan='Twun', thien='Tee-en', lam='Lahm', hanoi='Hanoi', aah='Ah!', ahem='Ahem!', hmm='Hmm', mmm='Mmm', shh='Shh!', ooh='Ooh!', ha='Ha!', hee='Hee!', uh='uh') | {"giong's": "Zawng's", "quy's": "Kwee's", "hush's": "Hush's"}
_k = None
def doc(v):
    """một việc: (vai, lời đưa máy đọc, hệ số tốc độ) ⇒ tệp .npy 44100 Hz đã tỉa, đều mức"""
    global _k
    who, t, cham = v; p = f"{NHO}/{hashlib.md5(json.dumps([GIONG.get(who, GIONG['nar']), t, cham]).encode()).hexdigest()[:16]}.npy"
    if os.path.exists(p): return p
    if _k is None:
        import onnxruntime as rt; from kokoro_onnx import Kokoro; o = rt.SessionOptions(); o.intra_op_num_threads = 1; _k = Kokoro.from_session(rt.InferenceSession(f'{KD}/kokoro.onnx', o, providers=['CPUExecutionProvider']), f'{KD}/voices.bin')
    from fractions import Fraction; g, sp, st = GIONG.get(who, GIONG['nar']); r = 2 ** (st / 12); lg = 'en-gb' if g[0] == 'b' else 'en-us'
    noi = lambda t: (lambda q: T.resample_poly(q[0].astype(np.float64), *(lambda f: (f.numerator, f.denominator))(Fraction(T.SR / (q[1] * r)).limit_denominator(600))))(_k.create(t, voice=g, speed=max(.5, sp * cham / r), lang=lg))
    if re.match(r'Shh!', t): h = shh(_k); a = np.concatenate([h, np.zeros(int(.16 * T.SR)), T.level(T.trim(noi(t[4:].strip())), -19)]) if t[4:].strip() else h
    else: a = T.level(T.trim(T.hp(noi(t), 70)), -19)
    a = T.fade(a, .008, .03); np.save(p + '.tam.npy', a.astype(np.float32)); os.replace(p + '.tam.npy', p); return p
def shh(k, dai=.62):
    """máy đọc "Shh" thành ba chữ cái S H H. Lấy âm gió ở cuối từ "hush" rồi nối chồng nhiều mẩu ngắn cho dài ra"""
    a, sr = k.create('Hush.', voice='af_heart', speed=.8, lang='en-us'); a = T.resample_poly(a.astype(np.float64), T.SR, sr); n = int(.02 * T.SR); q = np.fft.rfftfreq(n, 1 / T.SR); gio = []
    for i in range(0, len(a) - n, n // 2): Y = np.abs(np.fft.rfft(a[i:i + n])) ** 2; gio.append(np.sqrt((a[i:i + n] ** 2).mean()) > .01 and Y[q > 2000].sum() / Y.sum() > .6)
    I = np.where(gio)[0] * (n // 2); m = a[I[0]:I[-1] + n]; R = np.random.default_rng(3); w = int(.05 * T.SR); y = np.zeros(int(dai * T.SR) + w); H = np.hanning(w)
    for i in range(0, len(y) - w, w // 4): z = R.integers(0, max(1, len(m) - w)); g = m[z:z + w]; y[i:i + w] += g / np.sqrt((g ** 2).mean() + 1e-9) * H
    return T.fade(T.level(T.hp(y, 900), -25), .09, .22)
def cau(t):
    for a, b in SAY: t = re.sub(a, b, t)
    return t
def viec(ep):
    J = json.load(open(f'{ROOT}/content/{ep}.lesson.json')); ws = json.load(open(f'{ROOT}/content/{ep}.words.json')); w = {k: TU.get(k, k) for k in ws}; return J, {k: ('nar', x if x[-1] in '!' else x + '.', 1.03) for k, x in w.items()}, {k: (w, cau(t), 1.0) for k, (t, w) in J['lines'].items()}
def ghep(items, path, br, gap):
    out, pos, X = {}, 0, []
    for k, p in items: a = np.load(p).astype(np.float64); out[k] = [round(pos / T.SR, 3), round(len(a) / T.SR + .05, 3)]; z = np.zeros(int(gap * T.SR)); X += [a, z]; pos += len(a) + len(z)
    T.mp3(np.concatenate(X), path, br); return out
if __name__ == '__main__':
    os.makedirs(NHO, exist_ok=True); eps = sys.argv[1:]; V = {e: viec(e) for e in eps}; L = list(dict.fromkeys(v for e in eps for D in V[e][1:] for v in D.values())); print('cần đọc', len(L), 'câu và từ', flush=True)
    with ProcessPoolExecutor(int(os.environ.get('LUONG', 4))) as P: F = {}; [(F.__setitem__(v, p), i % 200 == 0 and print(i, flush=True)) for i, (v, p) in enumerate(zip(L, P.map(doc, L, chunksize=6)))]
    for e in eps:
        J, W, X = V[e]; d = os.environ.get('RA') or f'{ROOT}/audio/{e}'; os.makedirs(d, exist_ok=True); w = ghep(((k, F[v]) for k, v in W.items()), f'{d}/words.mp3', '64k', .18); x = ghep(((k, F[v]) for k, v in X.items()), f'{d}/extra.mp3', '64k', .25)
        json.dump(dict(w=w, x=x, vi=J['vi']), open(f'{d}/dict.json', 'w'), ensure_ascii=False, separators=(',', ':')); print(e, 'từ', len(w), 'câu', len(x), 'dài', round(sum(v[1] for v in w.values())), round(sum(v[1] for v in x.values())), 'giây')
