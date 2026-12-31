"""CHẤM các bản thu của cùng một câu rồi chọn bản hay nhất. thu.py gọi tệp này trong một tiến trình riêng, để không bao giờ có hai mô hình giọng cùng nằm trong bộ nhớ.
Qua cửa trước đã: đúng chữ (nghe lại bằng faster-whisper) · đúng người (CAM++ so với giọng gốc của vai) · cao độ nằm trong khoảng của vai · nhịp hợp tuổi · không vỡ tiếng, không lặng giữa câu quá lâu.
Rồi trong các bản qua cửa, lấy bản có giọng lên xuống giống người kể chuyện thật, máy đoán là tự nhiên, và KHÔNG lặp lại điệu của các câu trước cùng vai.
Biến môi trường: CAMPP = tệp campplus.onnx (3D-Speaker, Apache 2.0) · SPEECHMOS = thư mục SpeechMOS (MIT, không có thì bỏ qua) · TAI = cỡ whisper (mặc định base.en)"""
import os, re, json, difflib, numpy as np, soundfile as sf
from math import gcd
from scipy.signal import resample_poly
import do as D
NHIP = dict(a=(80, 118, 152), b=(100, 145, 178))  # từ mỗi phút kể cả chỗ nghỉ: chậm nhất, vừa đẹp, nhanh nhất
THUA = set('oh ooh ah aha wow whoa hey ha haha phew um uh huh hmm mm ahem yum shh shhh psst boo yay ow ouch brr ugh aw well ok okay clang boom splash'.split())  # tiếng cảm thán: máy nghe hay bỏ sót, thiếu cũng không sao
TEN = set('zawng zong giong kwee quy kwahn quan queenie hush foo dong dawng dohng phu hoong hung sawk soc sun son ting tinh twee thuy mee mi noong nuong tahn tan vyen vien vee en lang lieu lahng lyew liu lou lew tiem tyem teem ahn mai than tahn loi loy le thuan thien twahn hoan kiem hwahn kyem lam lahm'.split())
r16 = lambda x, sr: resample_poly(x, 16000 // gcd(sr, 16000), sr // gcd(sr, 16000)).astype(np.float32)
SO = dict(zip('zero one two three four five six seven eight nine ten'.split(), '0 1 2 3 4 5 6 7 8 9 10'.split())); chu = lambda s: [SO.get(w, w) for w in re.sub(r"[^a-z0-9' ]", ' ', re.sub(r'\b100\b', 'a hundred', re.sub(r'\bokay\b', 'ok', s.lower().replace('â', 'a'))).replace('’', "'").replace('-', ' ')).replace("'", '').split()]
_s = _w = None
def dau(x, sr):  # dấu giọng: 192 số, hai bản cùng người thì gần nhau
    global _s
    import torch, onnxruntime as ort, torchaudio.compliance.kaldi as K
    if _s is None: o = ort.SessionOptions(); o.intra_op_num_threads = 2; _s = ort.InferenceSession(os.environ['CAMPP'], o)
    f = K.fbank(torch.from_numpy(r16(x, sr))[None] * 32768, num_mel_bins=80, dither=0, sample_frequency=16000); f = f - f.mean(0); e = _s.run(None, {_s.get_inputs()[0].name: f[None].numpy()})[0][0]; return e / np.linalg.norm(e)
def nghe(x, sr):
    global _w
    if _w is None: from faster_whisper import WhisperModel; _w = WhisperModel(os.environ.get('TAI', 'base.en'), device='cpu', compute_type='int8', cpu_threads=3)
    s, _ = _w.transcribe(r16(x, sr), language='en', beam_size=3, condition_on_previous_text=False, temperature=0.); return ' '.join(z.text for z in s).strip()
def dung(cau, nge):  # tỉ lệ chữ nghe đúng (bỏ qua tên riêng, tiếng cảm thán) và số chữ thừa
    a, b = chu(cau), chu(nge); m = difflib.SequenceMatcher(None, a, b, autojunk=False); ok = [False] * len(a); co = [False] * len(b)
    for i, j, k in m.get_matching_blocks():
        for q in range(k): ok[i + q] = co[j + q] = True
    can = [i for i, w in enumerate(a) if w not in TEN and w not in THUA]; mem = sum(w in TEN for w in a) * 2 + sum(w in THUA for w in a); thua = sum(1 for j, w in enumerate(b) if not co[j] and w not in THUA)
    return (sum(ok[i] for i in can) / len(can) if can else 1.), max(0, thua - mem - sum(not ok[i] for i in can))
def bien(x, sr, k=.02): e = np.where(np.abs(x) > k * np.abs(x).max())[0]; return e[0] / sr, e[-1] / sr
def cham(p, cau, lv, goc, cao):
    x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1); o = dict(tep=os.path.basename(p))
    if len(x) < .25 * sr or np.abs(x).max() < .02: return dict(o, loi=['rỗng'], diem=-9)
    a, b = bien(x, sr); y = x[int(a * sr):int(b * sr)]; h = nghe(x, sr); q, thua = dung(cau, h); n = len(re.findall(r"[A-Za-z'â]+", cau)); C = D.cum(y, sr, .12); R = [r for r in (D.do_cum(y[int(u * sr):int(v * sr)], sr) for u, v in D.cum(y, sr) if v - u > .35) if r]; T = D.do_cum(y, sr)
    o.update(nghe=h, chu=round(q, 2), thua=thua, giong=round(float(dau(y, sr) @ goc), 2), wpm=round(n / (b - a) * 60), lang=round(max([C[i + 1][0] - C[i][1] for i in range(len(C) - 1)] or [0]), 2), vo=int((np.abs(x) > .985).sum())); m = lambda k: float(np.nanmedian([r[k] for r in R])) if R else 0.
    s2 = np.concatenate([[r['g']] for r in R]) if R else np.zeros(1); o.update(f0=round(m('f0')), st=round(T['st'] if T else 0, 2), tam=round(T['tam'] if T else 0, 1), luot=round(m('luot'), 1), tuong=round(float(s2.std()), 2), dB=round(m('dB'), 1), mos=round(D.mos(y, sr), 2), dang=[round(float(v), 2) for v in T['dang']] if T else None); L = []
    lo, giua, hi = NHIP[lv]; ngan = n < 5; hi = max(hi, 205) if n < 10 else hi  # câu ngắn, câu reo diễn tự nhiên thì nhanh hơn câu kể
    if q < (.99 if n < 6 else .84): L.append('sai chữ')
    if thua > 1: L.append('thừa chữ')
    if o['giong'] < .42: L.append('khác người')
    if not cao[0] * .8 <= o['f0'] <= cao[1] * 1.25: L.append('lệch cao độ')
    if not ngan and not lo <= o['wpm'] <= hi: L.append('lệch nhịp')
    if ngan and (b - a) > 1.6 + .75 * n: L.append('quá dài')
    if o['lang'] > (1.5 if lv == 'a' else 1.2): L.append('lặng lâu')
    if o['vo'] > 30: L.append('vỡ tiếng')
    mu = 0 if np.isnan(o['mos']) else o['mos']; v = o['wpm']; xa = 0 if ngan else max(0, abs(v - giua) - 14) / 40
    o['loi'] = L; o['diem'] = round(2.5 * q - .4 * thua + 2.2 * min(o['giong'], .8) + .4 * mu + .22 * min(o['st'], 5.5) - .25 * max(0, o['st'] - 7.5) + .02 * min(o['luot'], 45) + .12 * min(o['tuong'], 4) - .5 * xa - .6 * max(0, o['lang'] - .8) - 1.5 * len(L), 2); return o
def chon(B, truoc):  # B: các bản của một câu; truoc: điệu của hai câu ngay trước cùng vai. Trả về bản được chọn
    def d(o): return o['diem'] - (.9 * max(0., max(float(np.dot(o['dang'], t)) / 40 for t in truoc) - .25) if truoc and o.get('dang') else 0)
    return max(B, key=d)
