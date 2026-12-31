"""Nhạc nền và hiệu ứng âm thanh tự tổng hợp bằng numpy: miễn phí, không vướng bản quyền."""
import numpy as np
from scipy.signal import lfilter, fftconvolve, butter, sosfilt
SR = 32000; rng = np.random.default_rng(3)
env = lambda n, a=.005, d=6: np.minimum(np.arange(n) / (a * SR), 1) * np.exp(-np.arange(n) / SR * d)
T = lambda s: np.arange(int(s * SR)) / SR
f = lambda m: 440 * 2 ** ((m - 69) / 12)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, min(hi, SR * .49)], 'band', fs=SR, output='sos'), x)
def lp(x, hi, o=2): return sosfilt(butter(o, hi, 'low', fs=SR, output='sos'), x)
def pluck(m, s=1.6, br=.5, bend=0):              # dây gảy (đàn tranh)
    fr = f(m); N = int(SR / fr); n = int(s * SR); x = np.zeros(n); b = rng.uniform(-1, 1, N); b = lfilter([1 - br * .5, br * .5], 1, b); x[:N] = b; g = .996 ** (220 / fr if fr > 220 else 1)
    y = lfilter([1], np.concatenate([[1], np.zeros(N - 1), [-g * .5, -g * .5]]), x); t = T(s)[:n]
    if bend: ph = np.cumsum(1 + bend * .012 * np.sin(2 * np.pi * 5.5 * t) * np.clip(t * 3, 0, 1)); y = np.interp(ph, np.arange(n), y)
    return y * np.minimum(1, (n - np.arange(n)) / (.05 * SR)) * .8
def flute(m, s, v=1):                            # sáo trúc
    t = T(s); vib = 1 + .006 * np.sin(2 * np.pi * 5.2 * t) * np.clip((t - .25) * 3, 0, 1); ph = 2 * np.pi * np.cumsum(f(m) * vib) / SR; a = np.clip(t / .07, 0, 1) * np.clip((s - t) / .14, 0, 1)
    return (np.sin(ph) + .32 * np.sin(2 * ph) + .10 * np.sin(3 * ph) + bp(rng.normal(size=len(t)), f(m) * .9, f(m) * 2.2) * .10) * a * .34 * v
def pad(ms, s): t = T(s); a = np.clip(t / 1.2, 0, 1) * np.clip((s - t) / 1.2, 0, 1); return sum(np.sin(2 * np.pi * f(m) * t + i) + .4 * np.sin(2 * np.pi * f(m) * 1.004 * t) + .15 * np.sin(4 * np.pi * f(m) * t) for i, m in enumerate(ms)) * a * .07
def drumhit(lo=70, s=.5, v=1, click=.25): t = T(s); return (np.sin(2 * np.pi * (lo * t + lo * .5 * (1 - np.exp(-t * 28)) / 14)) * np.exp(-t * 8) + rng.normal(size=len(t)) * np.exp(-t * 90) * click) * v
def wood(v=1): t = T(.12); return (np.sin(2 * np.pi * 980 * t) + .6 * np.sin(2 * np.pi * 1530 * t)) * np.exp(-t * 55) * .35 * v
def marimba(m, v=1): t = T(.7); return (np.sin(2 * np.pi * f(m) * t) * np.exp(-t * 7) + .3 * np.sin(2 * np.pi * f(m) * 3.93 * t) * np.exp(-t * 22)) * .45 * v
def verb(x, s=1.5, wet=.22): n = int(s * SR); ir = rng.normal(size=n) * np.exp(-np.arange(n) / SR * (5 / s)); ir = lp(ir, 5200); ir /= np.sqrt((ir ** 2).sum()); return x + fftconvolve(x, ir)[:len(x)] * wet
class Mix:
    def __init__(s, sec): s.x = np.zeros(int(sec * SR) + SR)
    def add(s, y, at, g=1.):
        i = int(at * SR)
        if i < 0 or i >= len(s.x): return
        n = min(len(y), len(s.x) - i); s.x[i:i + n] += y[:n] * g
PENTA = [0, 2, 4, 7, 9]; deg = lambda d, root=62: root + 12 * (d // 5) + PENTA[d % 5]
def music(kind, sec):
    M = Mix(sec); r = np.random.default_rng(sum(map(ord, kind))); c = dict(wonder=(66, 60), village=(84, 62), forge=(104, 57), happy=(112, 62), battle=(132, 57), peak=(60, 64))[kind]; bpm, root = c; b = 60 / bpm; n = int(sec / b) + 1
    mot = {'wonder': [0, 2, 4, 7, 5, 4, 2, 3], 'village': [4, 5, 7, 5, 4, 2, 0, 2, 4, 2, 0, -1, 0, 2, 4, 4], 'forge': [0, 0, 2, 0, 3, 2, 0, -1], 'happy': [5, 7, 9, 7, 5, 4, 5, 7, 4, 2, 4, 5, 2, 0, 2, 4], 'battle': [0, 2, 3, 2, 5, 3, 2, 0], 'peak': [4, 7, 9, 7, 5, 4, 2, 4]}[kind]
    ch = [[0, 7, 12], [-3, 4, 9], [-5, 2, 7], [0, 7, 14]]
    for i in range(n):
        t = i * b; bar = i // 4; q = i % 4; C = [root - 12 + z for z in ch[bar % 4]]; d = mot[i % len(mot)] + (2 if (i // len(mot)) % 4 == 2 else 0)
        if kind == 'wonder':
            if q == 0: M.add(pad(C, 4 * b + 1.4), t, .9)
            if r.random() < .8: M.add(marimba(deg(d, root + 12), .7), t, .7); M.add(marimba(deg(d + 2, root + 12), .4), t + b * .5, .5 if r.random() < .6 else 0)
        elif kind in ('village', 'happy'):
            if q == 0: M.add(pad(C, 4 * b + 1.2), t, .7)
            M.add(pluck(deg(d, root), 1.8, bend=q == 3), t, .42)
            if r.random() < .5: M.add(pluck(deg(d + 2, root), 1.4), t + b * .5, .26)
            M.add(pluck(C[0] if q == 0 else C[1] if q == 2 else C[2], 1.6, .8), t, .36 if q % 2 == 0 else .16)
            if (bar // 4) % 2 == 1 and i % 2 == 0: M.add(flute(deg(mot[(i + 3) % len(mot)], root + 12), b * 1.95), t, .42)
            if kind == 'happy': M.add(wood(.8), t + b * .5, .5); M.add(drumhit(88, .3, .5, .1), t, .55 if q % 2 == 0 else 0)
        elif kind == 'forge':
            M.add(drumhit(62, .4, 1), t, .5 if q in (0, 2) else .16); M.add(wood(), t + b * .5, .35)
            if q == 0: M.add(pad(C, 4 * b + 1), t, .8)
            M.add(pluck(deg(d, root), 1.0, .7), t, .36); M.add(pluck(deg(d, root - 12), 1.0, .9), t, .36)
        elif kind == 'battle':
            for k, g in ((0, 1 if q == 0 else .6), (.5, .45), (.75, .35 if q == 3 else 0)): M.add(drumhit(58 if k == 0 else 82, .4, 1, .35), t + b * k, .55 * g)
            if q == 0: M.add(pad([z - 0 for z in C], 4 * b + .8), t, 1.1)
            M.add(pluck(deg(d, root), .8, .3), t, .42); M.add(pluck(deg(d, root + 12), .6, .2), t + b * .5, .24)
            if i % 8 == 0: M.add(flute(deg(mot[(i // 8) % 8] + 3, root + 12), b * 3.6), t, .42)
        elif kind == 'peak':
            if q == 0: M.add(pad(C, 4 * b + 1.6), t, 1.1); M.add(pluck(C[0], 2.4, .8), t, .3)
            if i % 2 == 0: M.add(flute(deg(d, root + 7), b * 1.95 if i % 4 else b * 2.3), t, .62)
            M.add(pluck(deg([0, 2, 4, 5][q], root), 2.0), t + b * .5, .15)
    return verb(M.x, 1.9, .3)[:int(sec * SR)] * .5
def sfx(k):
    if k == 'gong': t = T(3); return sum(np.sin(2 * np.pi * h * 146 * t + i) * np.exp(-t * d) * g for i, (h, d, g) in enumerate(((1, .9, 1), (1.51, 1.3, .6), (2.02, 1.6, .5), (2.74, 2.2, .4), (3.4, 3, .3), (4.1, 4, .25)))) * np.minimum(t * 200, 1) * .30
    if k == 'whoosh': t = T(1.3); n = rng.normal(size=len(t)); return (bp(n, 180, 900) * np.exp(-((t - .5) / .25) ** 2) + bp(n, 600, 2800) * np.exp(-((t - .65) / .2) ** 2) * .5) * .8
    if k == 'portal': t = T(2.6); ph = 2 * np.pi * np.cumsum(220 * 2 ** (t * .9)) / SR; return (np.sin(ph) + .5 * np.sin(ph * 1.5) + .3 * np.sin(ph * 2.01)) * np.clip(t, 0, 1) * np.clip((2.6 - t) * 2, 0, 1) * .12 + sum(np.pad(marimba(74 + PENTA[i % 5] + 12 * (i // 5), .6), (int(i * .13 * SR), 0))[:len(t)] if 1 else 0 for i in range(0)) + bp(rng.normal(size=len(t)), 700, 4000) * np.exp(-((t - 1.7) / .5) ** 2) * .18
    if k == 'sparkle': M = Mix(1.4); [M.add(marimba(81 + PENTA[i % 5] + 12 * (i // 5), .8), i * .06, .8) for i in range(9)]; return M.x
    if k == 'clang': M = Mix(5.2); [M.add(sum(np.sin(2 * np.pi * h * t) * np.exp(-t * d) for h, d in ((1240, 9), (2110, 12), (3370, 16), (5120, 24))) * .16, a, 1) for a in (0, .55, 2.6, 3.15) for t in [T(.6)]]; return M.x
    if k == 'neigh': t = T(1.2); fr = 620 + 260 * np.sin(np.pi * t / 1.2) + 60 * np.sin(2 * np.pi * 13 * t); ph = 2 * np.pi * np.cumsum(fr) / SR; return lp(np.sign(np.sin(ph)) * .3 + np.sin(ph) * .5, 3000) * np.clip(t * 12, 0, 1) * np.clip((1.2 - t) * 3, 0, 1) * (.7 + .3 * np.sin(2 * np.pi * 13 * t)) * .3
    if k == 'munch': M = Mix(3); [M.add(bp(rng.normal(size=int(.09 * SR)), 500, 2600) * env(int(.09 * SR), .004, 40) * .9, a) for a in np.arange(0, 2.4, .3)]; return M.x
    if k == 'grow': t = T(1.8); ph = 2 * np.pi * np.cumsum(180 * 2 ** (np.floor(t * 9) / 6)) / SR; y = np.sin(ph) * .25 * np.clip((1.8 - t) * 4, 0, 1); M = Mix(3); M.add(y, 0); M.add(sfx('sparkle'), 1.4); return M.x
    if k == 'gallop': M = Mix(4.4); [M.add(drumhit(95 + 20 * j, .16, .8, .5), a + j * .1, .6) for a in np.arange(0, 3.4, .46) for j in range(3)]; t = T(2.6); M.add(bp(rng.normal(size=len(t)), 120, 1100) * np.clip(t * 3, 0, 1) * np.exp(-t * .8) * .8, 1.6); return M.x
    if k == 'crack': t = T(.5); return (bp(rng.normal(size=len(t)), 900, 6000) * np.exp(-t * 22) + sum(np.sin(2 * np.pi * h * t) * np.exp(-t * 14) for h in (880, 1730, 2900)) * .3) * .8
    if k == 'cheer': t = T(2.6); return bp(rng.normal(size=len(t)), 500, 2400) * (.6 + .4 * np.sin(2 * np.pi * 6 * t + 2 * np.sin(t * 9))) * np.clip(t * 3, 0, 1) * np.clip((2.6 - t), 0, 1) * .28
    if k == 'fly': t = T(3.4); return bp(rng.normal(size=len(t)), 250, 1800) * np.exp(-((t - 1.4) / .9) ** 2) * .55
    if k == 'thunder': t = T(4); n = rng.normal(size=len(t)); return (lp(n, 160) * 5 * np.exp(-t * 1.1) * (1 + .6 * np.sin(2 * np.pi * 7 * t)) + bp(n, 300, 3000) * np.exp(-t * 14) * .8) * .8 + bp(rng.normal(size=len(t)), 1500, 7000) * np.clip(t - .4, 0, 1) * .05
    if k == 'ok': M = Mix(.7); M.add(marimba(76), 0); M.add(marimba(83), .09); return M.x
    if k == 'no': M = Mix(.6); M.add(marimba(62, .9), 0); M.add(marimba(58, .9), .12); return M.x
    if k == 'tap': return marimba(79, .6)[:int(.18 * SR)] * np.linspace(1, 0, int(.18 * SR))
    if k == 'star': M = Mix(1.2); [M.add(marimba(m), i * .08) for i, m in enumerate((72, 76, 79, 84))]; return M.x
    if k == 'win': M = Mix(2.6); [M.add(pluck(m, 1.6, .3), a, .7) or M.add(marimba(m + 12, .6), a) for m, a in ((67, 0), (71, .13), (74, .26), (79, .39), (74, .62), (79, .75), (83, .88), (86, 1.02))]; return verb(M.x, 1.2, .25)
    if k == 'moc': t = T(.16); return sum(np.sin(2 * np.pi * h * t + i) * np.exp(-t * d) * g for i, (h, d, g) in enumerate(((410, 42, 1), (655, 60, .55), (1130, 95, .3)))) * .7 + bp(rng.normal(size=len(t)), 700, 3000) * np.exp(-t * 260) * .5   # gõ lên mai rùa, đục và ngắn
    if k == 'keng': t = T(1.5); return sum(np.sin(2 * np.pi * h * t + i) * np.exp(-t * d) * g for i, (h, d, g) in enumerate(((1720, 3.6, 1), (1728, 3.9, .5), (4390, 7, .42), (7900, 13, .18)))) * .35 + bp(rng.normal(size=len(t)), 2500, 8000) * np.exp(-t * 300) * .3   # thìa gõ vào bát
    if k == 'giap':  # áo giáp sắt: nhiều mảnh nhỏ chạm nhau
        M = Mix(1.3); r = np.random.default_rng(4)
        for a in np.sort(np.concatenate([r.uniform(0, .3, 9), r.uniform(.3, .95, 7)])): u = T(.5); h = r.uniform(1500, 4200); M.add(sum(np.sin(2 * np.pi * h * m * u) * np.exp(-u * (16 + 6 * j)) for j, m in enumerate((1, 1.63, 2.41))) * .12 * r.uniform(.4, 1), a)
        return M.x
    if k == 'tre':  # bụi tre lay trong gió: nhiều lá nhỏ cọ nhau, có đợt mạnh đợt nhẹ
        n = int(12 * SR); t = np.arange(n) / SR; r = np.random.default_rng(9); g = np.zeros(n)
        dot = .35 + .65 * np.clip(np.sin(2 * np.pi * t / 5.1 - 1) * .6 + np.sin(2 * np.pi * t / 2.3) * .4, 0, 1)
        for a in r.uniform(0, 11.9, 1500): i = int(a * SR); m = min(int(r.uniform(.012, .06) * SR), n - i); g[i:i + m] += np.hanning(m) * r.uniform(.2, 1)
        x = r.normal(size=n); return (bp(x, 2600, 9000) * g * .3 + bp(x, 900, 3600) * .06) * dot
    if k == 'xeo': t = T(2.2); return bp(rng.normal(size=len(t)), 2400, 11000) * np.minimum(t / .05, 1) * np.exp(-t * 1.9) * .4   # hơi nước phụt ra
    if k == 'tho': t = T(.75); u = t / .75; return bp(rng.normal(size=len(t)), 500, 3600) * np.sin(np.pi * u ** 1.7) ** 1.5 * .5   # hít vào khe khẽ
    if k == 'giot': t = T(.22); ph = 2 * np.pi * np.cumsum(700 + 1500 * np.clip(t / .06, 0, 1) ** 2) / SR; return np.sin(ph) * np.exp(-t * 26) * .6   # một giọt nước
    if k == 'coin': M = Mix(.6); M.add(marimba(88, .8), 0); M.add(marimba(95, .8), .07); return M.x
