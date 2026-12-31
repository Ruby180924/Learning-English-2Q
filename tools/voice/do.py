"""ĐO một giọng đọc có lên xuống như người kể chuyện hay đều đều như máy. Không nghe thay người được, chỉ cho con số để so các bản thu với nhau và với người thật.
  python do.py tệp.wav [tệp khác …]      in một dòng cho mỗi tệp (tự cắt thành cụm hơi ở chỗ lặng từ 0,25 giây)
Các số (tính trong từng cụm hơi rồi lấy trung vị):
  f0     cao độ giữa của giọng, Hz                       st     độ tản cao độ, nửa cung: càng lớn càng lên xuống
  tam    khoảng cao độ từ chỗ trầm tới chỗ bổng, nửa cung    tuong  các cụm khác nhau bao nhiêu về cao độ, nửa cung: câu này so với câu kia
  luot   giọng lướt lên xuống nhanh chậm, nửa cung mỗi giây   khuon  các cụm lặp lại cùng một điệu tới mức nào: 0 mỗi câu một điệu, 1 câu nào cũng như câu nào
  dB     độ tản to nhỏ trong cụm                          dBc    các cụm to nhỏ khác nhau bao nhiêu
  nhip   tốc độ (âm tiết mỗi giây)                       nhipc  tốc độ giữa các cụm thay đổi bao nhiêu phần trăm
  lang   phần trăm thời gian lặng giữa câu                 cuoi   âm cuối cụm ngân dài gấp mấy lần âm giữa cụm
  mos    điểm tự nhiên do máy đoán (UTMOS 2022, 1 đến 5; huấn luyện bằng giọng đọc nên có thể chê giọng diễn mạnh)
Cần: numpy, praat-parselmouth, soundfile, torch, torchaudio; thư mục SpeechMOS (biến SPEECHMOS, giấy phép MIT) cho điểm mos, không có thì bỏ qua."""
import os, sys, numpy as np, soundfile as sf, parselmouth as pm
st = lambda f: 12 * np.log2(np.asarray(f) / 100)
def cao(x, sr):  # cao độ: đoán hai lượt để không nhảy quãng tám
    s = pm.Sound(x, sr); f = s.to_pitch_ac(.01, 70., voicing_threshold=.5, pitch_ceiling=750.).selected_array['frequency']; f = f[f > 0]
    if len(f) < 8: return np.zeros(0), np.zeros(0)
    a, b = np.percentile(f, [25, 75]); p = s.to_pitch_ac(.01, max(60., .6 * a), voicing_threshold=.5, pitch_ceiling=min(900., 2.6 * b)); return p.xs(), p.selected_array['frequency']
def cum(x, sr, lang=.25, nguong=30):  # cụm hơi: đoạn có tiếng nằm giữa hai chỗ lặng
    h = int(.01 * sr); n = len(x) // h; e = 10 * np.log10((x[:n * h].reshape(n, h) ** 2).mean(1) + 1e-10); on = e > np.percentile(e, 95) - nguong; out = []; i = 0; k = int(lang * 100)
    while i < n:
        if not on[i]: i += 1; continue
        j = i; q = i
        while j < n and j - q < k: q = j if on[j] else q; j += 1
        out.append((i * .01, (q + 1) * .01)); i = q + 1
        while i < n and not on[i]: i += 1
    return out
def am_tiet(x, sr):  # chỗ to nhất của từng âm tiết (de Jong, Wempe): đỉnh âm lượng cao hơn chỗ trũng trước nó 2 dB
    I = pm.Sound(x, sr).to_intensity(70., .01); v = I.values[0]; t = I.xs(); m = np.percentile(v, 97) - 25; P = [i for i in range(1, len(v) - 1) if v[i] >= v[i - 1] and v[i] > v[i + 1] and v[i] > m]; G = []
    for i in P:
        if not G or v[G[-1]:i + 1].min() < min(v[i], v[G[-1]]) - 2: G.append(i)
        elif v[i] > v[G[-1]]: G[-1] = i
    return t[G]
def do_cum(x, sr):
    t, f = cao(x, sr); v = f > 0; d = len(x) / sr
    if v.sum() < 12: return None
    y = st(f[v]); q = np.interp(np.linspace(t[v][0], t[v][-1], 40), t[v], y); q = np.convolve(np.pad(q, 2, 'edge'), np.ones(5) / 5, 'valid'); w = np.abs(np.diff(y)); w = w[(np.diff(t[v]) < .011) & (w < 2)]; h = int(.01 * sr); e = np.array([10 * np.log10((x[int(a * sr):int(a * sr) + h] ** 2).mean() + 1e-9) for a in t[v]]); s = am_tiet(x, sr); g = np.diff(s); a, b = np.percentile(y, [5, 95])
    return dict(d=d, dang=(q - q.mean()) / (q.std() + 1e-6), luot=float(w.sum() / max(.2, v.sum() * .01)), f0=float(np.median(f[v])), st=float(y.std()), tam=float(b - a), g=float(np.median(y)), dB=float(e.std()), L=float(np.percentile(e, 80)), nhip=len(s) / d, cuoi=float((d - s[-1]) / np.median(g)) if len(g) > 2 else np.nan)
_m = None
def mos(x, sr):
    global _m
    D = os.environ.get('SPEECHMOS')
    if not D: return float('nan')
    import torch
    if _m is None: _m = torch.hub.load(D, 'utmos22_strong', source='local', trust_repo=True)
    with torch.no_grad(): return float(_m(torch.from_numpy(np.asarray(x, np.float32))[None], sr))
def do(x, sr, diem=True):
    x = x if x.ndim == 1 else x.mean(1); C = cum(x, sr); R = [do_cum(x[int(a * sr):int(b * sr)], sr) for a, b in C if b - a > .5]; R = [r for r in R if r]
    if not R: return None
    m = lambda k: float(np.nanmedian([r[k] for r in R])); g = np.array([r['g'] for r in R]); L = np.array([r['L'] for r in R]); v = np.array([r['nhip'] for r in R]); T = C[-1][1] - C[0][0]
    D = np.array([r['dang'] for r in R]); K = D @ D.T / 40; k = len(R)
    o = dict(cum=k, f0=m('f0'), st=m('st'), tam=m('tam'), luot=m('luot'), khuon=float((K.sum() - k) / (k * k - k)) if k > 2 else float('nan'), tuong=float(g.std()), dB=m('dB'), dBc=float(L.std()), nhip=m('nhip'), nhipc=float(v.std() / v.mean() * 100), lang=100 * (1 - sum(b - a for a, b in C) / T), cuoi=m('cuoi'))
    if diem: Z = [(a, b) for a, b in C if b - a > 1][:6]; o['mos'] = float(np.mean([mos(x[int(a * sr):int(b * sr)], sr) for a, b in Z])) if Z else float('nan')
    return o
COT = [('cum', 0), ('f0', 0), ('st', 2), ('tam', 1), ('luot', 1), ('khuon', 2), ('tuong', 2), ('dB', 1), ('dBc', 1), ('nhip', 2), ('nhipc', 0), ('lang', 0), ('cuoi', 2), ('mos', 2)]
def dong(ten, o): return f'{ten[:34]:34}' + ''.join(f'{o.get(k, float("nan")):8.{n}f}' for k, n in COT)
if __name__ == '__main__':
    print(f'{"":34}' + ''.join(f'{k:>8}' for k, _ in COT))
    for p in sys.argv[1:]: x, sr = sf.read(p); print(dong(os.path.basename(p), do(x, sr)), flush=True)
