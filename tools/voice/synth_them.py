"""Tiếng tự tạo thêm cho tập 2 đến 5 bản mới: python3 tools/voice/synth_them.py ⇒ tieng/{tuva,guom,guom2,chay,bong,miet,demen}.mp3
tuva: tù và sừng trâu · guom, guom2: gươm ngân, tiếng đáp thấp hơn · chay: chày giã vào cối xôi · bong: bong bóng vỡ dưới nước · miet: đáy bát, dây lưới miết trên gỗ · demen: dế đêm (nền, 24 giây)"""
import os, subprocess, numpy as np
from scipy.signal import butter, sosfilt
SR = 44100; rng = np.random.default_rng(11); T = lambda s: np.arange(int(s * SR)) / SR; H = os.path.dirname(os.path.abspath(__file__))
bp = lambda x, a, b, o=2: sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x); lp = lambda x, a, o=2: sosfilt(butter(o, a, 'low', fs=SR, output='sos'), x)
def vang(x, s, g):  # vang nhẹ cho đỡ khô
    n = int(s * SR); r = lp(rng.normal(size=n) * np.exp(-np.arange(n) / SR * 5 / s), 4200); r /= np.sqrt((r ** 2).sum()); y = np.fft.irfft(np.fft.rfft(x, len(x) + n) * np.fft.rfft(r, len(x) + n)); x = np.pad(x, (0, n)); return x + y[:len(x)] * g
def tuva():  # hơi lấy đà từ thấp lên, giữ dài, rơi xuống cuối; chồng âm dày ở quãng trung như sừng thật
    t = T(3.4); fr = 148 * (1 - .16 * np.exp(-t * 7) - .10 * np.clip((t - 2.9) / .5, 0, 1) ** 2) * (1 + .004 * np.sin(2 * np.pi * 4.6 * t) * np.clip(t - .8, 0, 1)); ph = 2 * np.pi * np.cumsum(fr) / SR; a = np.clip(t / .16, 0, 1) ** 1.5 * np.clip((3.4 - t) / .55, 0, 1)
    sang = .55 + .45 * np.clip(t / .7, 0, 1); x = sum(np.sin(k * ph + k) * np.exp(-((k * 148 - 560) / 520) ** 2) * (1 if k < 5 else sang ** (k - 3)) for k in range(1, 14)) + .5 * np.sin(ph)
    return vang(x * a + bp(rng.normal(size=len(t)), 300, 1400) * a * .10, 2.2, .5)
def guom(f0, s=4.5):  # kim loại mỏng ngân: các bậc không tròn nhau, mỗi bậc hai sợi lệch nhẹ nên ngân gợn
    t = T(s); x = np.zeros(len(t))
    for r, g, d in ((1, 1, .9), (2.76, .55, 1.3), (5.40, .30, 2.0), (8.93, .14, 3.2), (.5, .25, .8)): x += g * (np.sin(2 * np.pi * f0 * r * t) + .8 * np.sin(2 * np.pi * f0 * r * 1.0022 * t + 1)) * np.exp(-t * d)
    return vang(x * np.clip(t / .006, 0, 1) * np.clip((s - t) / .4, 0, 1), 2.0, .4)
def chay(): t = T(.5); return vang(np.sin(2 * np.pi * (78 * t + 46 * (1 - np.exp(-t * 30)) / 30)) * np.exp(-t * 13) + lp(rng.normal(size=len(t)), 900) * np.exp(-t * 45) * .9 + np.sin(2 * np.pi * 310 * t) * np.exp(-t * 60) * .4, .4, .15)
def bong():
    x = np.zeros(int(2.6 * SR)); u = .05
    while u < 2.2: d = rng.uniform(.045, .11); t = T(d); f0 = rng.uniform(260, 620); y = np.sin(2 * np.pi * (f0 * t + f0 * rng.uniform(3, 7) * t ** 2)) * np.sin(np.pi * t / d) ** .7 * rng.uniform(.4, 1); i = int(u * SR); x[i:i + len(y)] += y[:len(x) - i]; u += rng.uniform(.05, .26)
    return vang(lp(x, 2400), .5, .25)
def miet(): t = T(1.2); g = .6 + .4 * lp(rng.normal(size=len(t)), 14) / .02; x = bp(rng.normal(size=len(t)), 700, 3200) * np.clip(g, .1, 1.6) + .5 * bp(rng.normal(size=len(t)), 180, 420); return vang(x * np.clip(t / .12, 0, 1) * np.clip((1.2 - t) / .25, 0, 1), .4, .15)
def demen():  # ba con dế, mỗi con một nhịp, xa gần khác nhau
    n = int(24 * SR); x = np.zeros((2, n))
    for f0, nhip, rung, l, r in ((4350, .62, 31, .8, .35), (4820, .83, 27, .3, .7), (3980, 1.27, 35, .35, .3)):
        u = rng.uniform(0, nhip)
        while u < 23.4:
            d = rng.uniform(.24, .36); t = T(d); y = np.sin(2 * np.pi * f0 * t) * (.5 - .5 * np.cos(2 * np.pi * rung * t)) ** 1.5 * np.sin(np.pi * t / d) ** .5 * rng.uniform(.7, 1); i = int(u * SR); x[0, i:i + len(y)] += y * l; x[1, i:i + len(y)] += y * r; u += nhip * rng.uniform(.92, 1.1) + (rng.uniform(1, 2.5) if rng.random() < .07 else 0)
    return x
if __name__ == '__main__':
    for ten, x in dict(tuva=tuva(), guom=guom(1240), guom2=guom(930), chay=chay(), bong=bong(), miet=miet(), demen=demen()).items():
        x = np.atleast_2d(x); x = x / np.abs(x).max() * .7; x = np.repeat(x, 2, 0) if len(x) == 1 else x; r = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'libmp3lame', '-b:a', '112k', f'{H}/tieng/{ten}.mp3'], input=x.T.astype(np.float32).tobytes(), capture_output=True); print(ten, round(x.shape[1] / SR, 2), 'giây', r.stderr.decode()[-200:])
