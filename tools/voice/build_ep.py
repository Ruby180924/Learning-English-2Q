"""Đọc content/<tập>.json ⇒ audio/<tập>/{a,b}.mp3 (bản trộn nhạc), {a,b}-v.mp3 (chỉ giọng), {a,b}.json (mốc thời gian từng câu, từng từ, độ mở miệng). Giọng: Kokoro-82M (Apache 2.0)."""
import sys, os, json, re, subprocess, numpy as np
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '../..'); sys.path.insert(0, HERE); import synth as Y
from scipy.signal import resample_poly
from fractions import Fraction
KD = os.environ.get('KOKORO', '/tmp/kokoro'); SR = Y.SR
# giọng: (mẫu giọng, tốc độ, nâng cao độ nửa cung)
VOICE = dict(nar=('af_heart', .90, 0), quan=('af_sky', .98, 3.4), queenie=('af_bella', 1.0, 4.2), quy=('am_puck', .98, 4.0), giongkid=('af_jessica', .95, 5.6), giong=('am_fenrir', .95, .6), mother=('af_sarah', .92, .4), envoy=('am_michael', 1.05, .5), smith=('bm_george', .95, -1.0), farmer=('am_eric', .98, .5), foe=('am_onyx', 1.05, 2.0), hush=('am_onyx', .8, -3))
SAY = [(r'\bGiong\b', 'Zong'), (r'\bQuy\b', 'Kwee'), (r'\bQuan\b', 'Kwahn'), (r'\bPhu Dong\b', 'Foo Dohng'), (r'\bHung Kings\b', 'Hoong Kings'), (r'\bSoc\b', 'Shoke'), (r'\bUp, up, up!', 'Up. Up. Up!')]
def say(s):
    for a, b in SAY: s = re.sub(a, b, s)
    return s
_k = None
def kok():
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro; _k = Kokoro(f'{KD}/kokoro.onnx', f'{KD}/voices.bin')
    return _k
def voice(who, text, slow=1.0):
    v, sp, st = VOICE.get(who, VOICE['nar']); r = 2 ** (st / 12); a, sr = kok().create(say(text), voice=v, speed=max(.5, sp * slow / r), lang='en-gb' if v[0] == 'b' else 'en-us')
    fr = Fraction(SR / (sr * r)).limit_denominator(400); a = resample_poly(a, fr.numerator, fr.denominator); return a / (np.abs(a).max() + 1e-6) * .82
_w = None
def words(a, text):
    """mốc từng từ: nhận dạng lại bằng Whisper rồi ghép với câu gốc; thiếu thì chia theo độ dài chữ"""
    global _w
    if _w is None:
        from faster_whisper import WhisperModel; _w = WhisperModel('base.en', device='cpu', compute_type='int8', cpu_threads=4)
    W = text.split(); x = resample_poly(a, 1, 2).astype(np.float32); segs, _ = _w.transcribe(x, language='en', word_timestamps=True, beam_size=1, initial_prompt=text, condition_on_previous_text=False)
    H = [(re.sub(r'\W', '', w.word.lower()), w.start, w.end) for s in segs for w in s.words]; n = lambda s: re.sub(r'\W', '', s.lower()); d = len(a) / SR
    import difflib; m = difflib.SequenceMatcher(None, [n(w) for w in W], [h[0] for h in H], autojunk=False); t = [None] * len(W)
    for i, j, k in m.get_matching_blocks():
        for q in range(k): t[i + q] = [H[j + q][1], H[j + q][2]]
    e = np.abs(a); on = np.where(e > .03)[0]; t0, t1 = (on[0] / SR, on[-1] / SR) if len(on) else (0, d); i = 0
    while i < len(W):
        if t[i] is None:
            j = i
            while j < len(W) and t[j] is None: j += 1
            a0 = t[i - 1][1] if i else t0; b0 = t[j][0] if j < len(W) else t1; b0 = max(b0, a0 + .12 * (j - i)); L = [len(w) + 1 for w in W[i:j]]; c = np.cumsum([0] + L) / sum(L)
            for q in range(i, j): t[q] = [a0 + (b0 - a0) * c[q - i], a0 + (b0 - a0) * c[q - i + 1]]
            i = j
        else: i += 1
    ok = sum(1 for w in m.get_matching_blocks() for _ in range(w.size)); return [[round(float(x), 2) for x in z] for z in t], ok / len(W), ' '.join(h[0] for h in H)
def mp3(x, path, br): os.makedirs(os.path.dirname(path), exist_ok=True); p = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'libmp3lame', '-b:a', br, path], input=x.astype(np.float32).tobytes(), capture_output=True); assert not p.returncode, p.stderr
def build(ep, lv):
    E = json.load(open(f'{ROOT}/content/{ep}.json')); slow = 1.0 if lv == 'a' else 1.08; t = .0; V = []; TL = []; sc = []; low = []
    for s in E['scenes']:
        a0 = t; beats = []
        for b in s['beats']:
            tx = b[lv][0]; a = voice(b['w'], tx, slow); w, acc, heard = words(a, tx)
            if acc < .7: low.append((round(acc, 2), tx, heard))
            pre = b.get('pre', .25); post = b.get('post', .35 if lv == 'a' else .28); q = t + pre; d = len(a) / SR; hop = SR // 20; en = np.array([np.sqrt((a[i:i + hop] ** 2).mean()) for i in range(0, len(a), hop)]); en = np.clip(en / (np.percentile(en, 92) + 1e-6), 0, 1)
            beats.append(dict(t=round(t, 3), q=round(q, 3), d=round(d, 3), e=round(q + d + post, 3), w=w, m=''.join(chr(48 + int(x * 9.99)) for x in en))); V.append((q, a)); t = q + d + post
        sc.append(dict(t=round(a0, 3), e=round(t, 3), b=beats))
    n = int((t + .6) * SR); v = np.zeros(n)
    for q, a in V: i = int(q * SR); v[i:i + len(a)] += a[:n - i]
    mu = np.zeros(n)
    for s, z in zip(E['scenes'], sc):
        i, L = int(z['t'] * SR), z['e'] - z['t'] + .5; x = Y.music(s['music'], L); fi = int(.6 * SR); x[:fi] *= np.linspace(0, 1, fi); x[-fi:] *= np.linspace(1, 0, fi); k = min(len(x), n - i); mu[i:i + k] += x[:k]
        for b, c in zip(s['beats'], z['b']):
            if b.get('sfx'): y = Y.sfx(b['sfx']); i2 = int((c['t'] + .05) * SR); k = min(len(y), n - i2); mu[i2:i2 + k] += y[:k] * 1.5
    e = np.convolve(np.abs(v), np.ones(4800) / 4800, 'same'); duck = 1 - .62 * np.clip(np.convolve(np.clip(e * 14, 0, 1), np.ones(9600) / 9600, 'same'), 0, 1); mix = v * .95 + mu / (np.abs(mu).max() + 1e-6) * .44 * duck; mix = np.tanh(mix * 1.05) * .94
    mp3(mix, f'{ROOT}/audio/{ep}/{lv}.mp3', '80k'); mp3(v, f'{ROOT}/audio/{ep}/{lv}-v.mp3', '56k'); json.dump(dict(d=round(t + .5, 2), s=sc), open(f'{ROOT}/audio/{ep}/{lv}.json', 'w'), separators=(',', ':')); print(ep, lv, round(t, 1), 'giây; câu nghe lại lệch nhiều:', low)
def effects():
    for k in ('ok', 'no', 'tap', 'star', 'win', 'coin', 'gong', 'sparkle'): x = Y.sfx(k); mp3(np.tanh(x) * .85, f'{ROOT}/audio/fx/{k}.mp3', '56k')
def lesson(ep):
    """từ đơn + câu trong bài ⇒ words.mp3, extra.mp3 + dict.json (mốc cắt)"""
    J = json.load(open(f'{ROOT}/content/{ep}.lesson.json')); ws = json.load(open(f'{ROOT}/content/{ep}.words.json')); fix = dict(a='uh', i='I', giong='Giong', quy='Quy', quan='Quan')
    def sprite(items, path, br, gap=.18):
        out, pos, x = {}, 0, []
        for k, a in items:
            e = np.where(np.abs(a) > .012)[0]; a = a[max(0, e[0] - 700):e[-1] + 1600] if len(e) else a; n = min(400, len(a) // 4); a = a.copy(); a[:n] *= np.linspace(0, 1, n); a[-n:] *= np.linspace(1, 0, n); out[k] = [round(pos / SR, 3), round(len(a) / SR + .05, 3)]; x += [a, np.zeros(int(gap * SR))]; pos += len(a) + int(gap * SR)
        mp3(np.concatenate(x), path, br); return out
    w = sprite(((k, voice('nar', fix.get(k, k) + '.', .92)) for k in ws), f'{ROOT}/audio/{ep}/words.mp3', '56k'); x = sprite(((k, voice(v, t, .96)) for k, (t, v) in J['lines'].items()), f'{ROOT}/audio/{ep}/extra.mp3', '56k', .25)
    json.dump(dict(w=w, x=x, vi=J['vi']), open(f'{ROOT}/audio/{ep}/dict.json', 'w'), ensure_ascii=False, separators=(',', ':')); print('từ', len(w), 'câu', len(x))
if __name__ == '__main__':
    if sys.argv[1] == 'fx': effects()
    elif sys.argv[2] == 'lesson': lesson(sys.argv[1])
    else: build(sys.argv[1], sys.argv[2])
