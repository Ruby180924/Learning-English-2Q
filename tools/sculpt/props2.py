"""Đồ vật tập 2 (Sơn Tinh, Thủy Tinh). Món nhỏ cầm được, dùng cả trong bài học thì vào gói props; nhà cửa, cổng, con sóng vào gói props2 (chỉ tập nào cần mới tải).
Chạy: python3 tools/sculpt/props2.py            nặn hết
      python3 tools/sculpt/props2.py song tray   chỉ nặn món có tên bắt đầu như vậy, ghép vào gói đang có"""
import sys, os, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from sdf import *; import pack; from pack import *
ONLY = sys.argv[1:]
def cull(L, k=.02, m=.09):
    """nối mềm nhiều khối nhỏ, mỗi khối chỉ tính ở quanh nó. L: [(hàm, thấp nhất, cao nhất)]"""
    B = [(f, A(*lo) - m, A(*hi) + m) for f, lo, hi in L]
    def g(p):
        d = np.full(p.shape[:-1], m)
        for f, lo, hi in B:
            q = ((p >= lo) & (p <= hi)).all(-1)
            if q.any(): a, b = d[q], np.minimum(f(p[q]), m); h = np.maximum(k - np.abs(a - b), 0) / k; d[q] = np.minimum(a, b) - h * h * k * .25
        return d
    return g
def strand(pts, rs):
    P = np.array(pts, float); r = max(rs); return lock(pts, rs), P.min(0) - r, P.max(0) + r
def stick(a, b, ra, rb=None): r = max(ra, rb or ra); return cap(a, b, ra, rb), np.minimum(a, b) - r, np.maximum(a, b) + r
def cube(c, b, r, rot=None): e = np.linalg.norm(b) if rot else np.array(b); return box(c, b, r, rot), A(*c) - e, A(*c) + e

def nha(P, name, o):
    """nhà sàn thời Đông Sơn: mái cong hình thuyền, hai đầu nóc vút lên. w: nửa thân nhà, d: nửa bề sâu, f: cao sàn, h: cao vách, r: cao mái, up: đầu nóc vút thêm, n: số sợi mái"""
    w, d, f, h, r, up, n, v = (o[k] for k in ('w', 'd', 'f', 'h', 'r', 'up', 'n', 'v')); rng = np.random.default_rng(o.get('seed', 3)); L = w * 1.16; q = w / .62
    ey, ry = f + h - .05 * q, f + h + r; ridge = lambda x: ry + up * (abs(x) / L) ** 2.5; eave = lambda x: ey + up * .30 * (abs(x) / L) ** 2.2; dz = d * 1.42
    if o.get('roof', 1):
        st = []; t = L / n * 1.18
        for s in (1, -1):
            for i, x in enumerate(np.linspace(-L * .97, L * .97, n)):
                y0, y1 = ridge(x), eave(x); st.append(strand([(x * 1.04, y0 - t * .5, 0), (x, (y0 * .42 + y1 * .58) - t * .3, dz * .56 * s), (x * .955, y1 + rng.random() * t * .3, dz * s)], [t * .86, t * .95, t * 1.08]))
            for x in np.linspace(-L * .93, L * .93, n):
                y0, y1 = ridge(x), eave(x); st.append(strand([(x * 1.03, y0 * .80 + y1 * .20 + t * .30, dz * .16 * s), (x, y0 * .42 + y1 * .58 + t * .22, dz * .55 * s)], [t * .80, t * 1.0]))
        roof = cull(st, t * .5, t * 2.2); P(f'{name}.roof', roof, (-L * 1.12, ey - .2 * q, -dz - .16 * q), (L * 1.12, ry + up + .16 * q, dz + .16 * q), v * 1.15, o['tr'][0], o['c'][0], 'cloth', ao_dist=.12 * q)
        X = np.linspace(-L, L, 2 * n + 1); rb = [stick((a, ridge(a) + t * .28, 0), (b, ridge(b) + t * .28, 0), t * .98) for a, b in zip(X[:-1], X[1:])]
        for s in (1, -1): x, y = L * s, ridge(L); rb.append(strand([(x * .98, y + t * .2, 0), (x * 1.09, y + up * .22, 0), (x * 1.13, y + up * .56, 0)], [t * .95, t * .72, t * .30]))
        P(f'{name}.ridge', cull(rb, t * .5, t * 2), (-L * 1.24, ry - .1 * q, -t * 2), (L * 1.24, ry + up * 1.75 + .1, t * 2), v * .9, o['tr'][1], o['c'][1], 'cloth')
    # vách: hai mảng hai bên cửa, ô cửa sổ
    dw = o.get('door', .15) * q; wall = D(box((0, f + h / 2, 0), (w, h / 2 + .04 * q, d), .03 * q), box((0, f + h * .42, d), (dw, h * .42, .14 * q), .02), .01)
    P(f'{name}.wall', U(D(wall, mirror(box((w * .60, f + h * .56, d), (w * .15, h * .15, .14 * q), .015 * q)), .008)), (-w * 1.1, f - .1 * q, -d * 1.15), (w * 1.1, f + h + .12 * q, d * 1.15), v, o['tr'][2], o['c'][2], 'clay', ao_dist=.10 * q)
    # cột, đố vách, lan can, thang
    G = []; cr = o.get('cr', .036) * q; nc = o.get('nc', 2); xs = np.linspace(-w * 1.05, w * 1.05, nc)
    for x in xs:
        for z in (d * 1.08, -d * 1.08): G.append(stick((x, 0, z), (x, f + h, z), cr * 1.08, cr))
    for y in (f + h * .04, f + h * .97): G.append(stick((-w * 1.05, y, d * 1.06), (w * 1.05, y, d * 1.06), cr * .62))
    for s in (1, -1): G.append(stick((dw * 1.12 * s, f, d * 1.05), (dw * 1.12 * s, f + h * .88, d * 1.05), cr * .60))
    G.append(stick((-dw * 1.12, f + h * .86, d * 1.05), (dw * 1.12, f + h * .86, d * 1.05), cr * .60))
    P(f'{name}.frame', cull(G, cr * .3, cr * 2), (-w * 1.05 - cr * 2, -.02, -d * 1.08 - cr * 2), (w * 1.05 + cr * 2, f + h + cr * 2, d * 1.08 + cr * 2), v * .8, o['tr'][3], o['c'][3], 'clay', ao_with=wall, ao_dist=.10 * q)
    fd = d * 1.30; F = [cube((0, f - .035 * q, 0), (w * 1.17, .040 * q, fd), .022 * q)]; ns, sw, run = o['st'], dw * o.get('sw', 1.25), o.get('run', .55) * q
    for i in range(ns): u = (i + .5) / ns; F.append(cube((0, f * (1 - u) - .03 * q, fd + run * u), (sw, .034 * q, run / ns * .66), .016 * q))
    for s in (1, -1): F.append(stick((sw * .9 * s, f - .05 * q, fd - .02), (sw * .9 * s, .02 * q, fd + run), .024 * q))
    P(f'{name}.base', cull(F, .012 * q, .08 * q), (-w * 1.22, -.04, -fd - .05), (w * 1.22, f + .06 * q, fd + run + .1 * q), v, o['tr'][4], o['c'][4], 'clay', ao_with=wall, ao_dist=.10 * q)

def main():
    S, H = Them('props'), None; N2 = os.path.join(pack.OUT, 'props2.json')
    if not os.path.exists(N2): json.dump(dict(parts={}, b64=''), open(N2, 'w'))
    H = Them('props2'); ok = lambda k: not ONLY or any(k.startswith(o) for o in ONLY)
    def into(P): return lambda k, f, lo, hi, v, t, c, m='clay', **k2: ok(k) and (print(' ', k, flush=True), P.add(k, mesh(f, lo, hi, v, t, **k2), c, m))
    s, h = into(S), into(H)
    # ---------- món nhỏ (gói props)
    # bánh chưng: vuông vắn, gói lá dong, buộc bốn sợi lạt
    e = .118; cake = U(box((0, .062, 0), (e, .060, e), .026), *[box((0, .124, i * .052), (e * .93, .004, .020), .003) for i in (-1.5, -.5, .5, 1.5)], k=.014)
    s('cake.a', cake, (-.15, -.02, -.15), (.15, .15, .15), .0062, 1000, '#4f9a45', 'clay', ao_dist=.03)
    lat = lambda ax, o: (lambda p: ln(np.stack([np.maximum(np.abs(p[..., ax] - o) - .0062, 0), np.maximum(np.abs(box((0, .062, 0), (e + .003, .063, e + .003), .028)(p)) - .0032, 0)], -1)) - .0022)
    s('cake.str', U(*[lat(a, o) for a in (0, 2) for o in (-.042, .042)], sphere((-.042, .130, -.042), .011), sphere((.042, .130, .042), .011), k=.002), (-.15, -.02, -.15), (.15, .155, .15), .0050, 1500, '#f6e3a8', 'cloth', ao_floor=.7)
    # bánh giầy: tròn, trắng, đặt trên lá
    s('day.a', ell((0, .058, 0), (.118, .054, .118)), (-.14, -.02, -.14), (.14, .13, .14), .007, 560, '#fffaf0', 'clay', ao_dist=.03); s('day.leaf', U(ell((0, .008, 0), (.165, .012, .150)), k=.01), (-.2, -.02, -.2), (.2, .04, .2), .007, 520, '#55a84a', 'leaf', ao_floor=.7)
    # mâm xôi: mâm gỗ chân thấp, xôi vun tròn
    s('tray.a', U(D(cone((0, .045, 0), .20, .225, .040, .014), cone((0, .058, 0), .185, .21, .05, .01), .008), cone((0, 0, 0), .115, .085, .055, .012), k=.012), (-.26, -.02, -.26), (.26, .12, .26), .0085, 900, '#b9683a', 'clay', ao_dist=.04)
    s('tray.rice', U(ell((0, .068, 0), (.178, .150, .178)), *[ell((.150 * np.cos(i * 2.4) * (i / 34) ** .5, .068 + .148 * np.sqrt(max(0, 1 - (i / 34) * .72)), .150 * np.sin(i * 2.4) * (i / 34) ** .5), (.022, .013, .013), (0, i * 50, 0)) for i in range(34)], k=.010), (-.21, .05, -.21), (.21, .24, .21), .0085, 1100, '#fff8e6', 'cloth')
    # chữ STOP đất nặn, mỗi chữ cao 0,66, chân ở y = 0
    R = .086; arc = lambda cx, cy, rx, ry, a0, a1, n=9: [(cx + rx * np.cos(a), cy + ry * np.sin(a), 0) for a in np.radians(np.linspace(a0, a1, n))]
    chain = lambda L: U(*[cap(a, b, R) for a, b in zip(L[:-1], L[1:])], k=.012); flat = lambda f: (lambda p: ln(np.stack([np.maximum(f(p * A(1, 1, .72)) + .020, 0), 0 * p[..., 0]], -1)) - .020)
    s('stop.s', flat(chain(arc(0, .455, .135, .118, 35, 270) + arc(0, .215, .145, .125, 90, -145)[1:])), (-.28, -.05, -.18), (.28, .72, .18), .0125, 1000, '#ff5a4a', 'clay'); s('stop.t', flat(U(cap((-.17, .57, 0), (.17, .57, 0), R), cap((0, .57, 0), (0, .09, 0), R), k=.02)), (-.30, -.05, -.18), (.30, .72, .18), .0125, 800, '#ffbf2f', 'clay')
    s('stop.o', flat(chain(arc(0, .335, .160, .245, 0, 360, 17))), (-.30, -.05, -.18), (.30, .72, .18), .0125, 1000, '#22a79c', 'clay'); s('stop.p', flat(U(cap((-.12, .57, 0), (-.12, .09, 0), R), chain([(-.12, .57, 0)] + arc(.02, .435, .125, .135, 90, -90) + [(-.12, .30, 0)]), k=.02)), (-.28, -.05, -.18), (.30, .72, .18), .0125, 1000, '#ff8a3c', 'clay')
    # ---------- nhà cửa, con sóng (gói props2)
    nha(h, 'stilt', dict(w=.62, d=.36, f=.34, h=.44, r=.40, up=.36, n=13, v=.0195, st=4, run=.50, tr=(6200, 1700, 1700, 2000, 1500), c=('#e2b055', '#a9692f', '#f3dfb6', '#8a5a34', '#c08a55')))
    nha(h, 'hall', dict(w=2.05, d=.92, f=.62, h=.98, r=1.02, up=1.02, n=23, v=.038, st=4, run=.36, door=.125, sw=1.35, nc=6, cr=.030, seed=5, tr=(13500, 3200, 3000, 4600, 1900), c=('#dfa648', '#a4602f', '#f7e3b8', '#934a2b', '#b57a45')))
    # bản nhẹ cho nhà, cây ở xa
    nha(h, 'nho', dict(w=.62, d=.36, f=.34, h=.44, r=.40, up=.36, n=11, v=.026, st=3, run=.50, tr=(2500, 620, 560, 800, 500), c=('#e2b055', '#a9692f', '#f3dfb6', '#8a5a34', '#c08a55')))
    def blob(c, r, n, seed):
        q = np.random.default_rng(seed); L = [sphere(c, r * .86)]
        for i in range(n): u = 1 - 2 * (i + .5) / n; a = i * 2.39996; L.append(sphere((c[0] + r * .74 * np.sqrt(1 - u * u) * np.cos(a), c[1] + r * .70 * u, c[2] + r * .74 * np.sqrt(1 - u * u) * np.sin(a)), r * (.32 + .09 * q.random())))
        return U(*L, k=.06)
    h('cay.trunk', U(lock([(0, 0, 0), (.03, .4, .02), (-.02, .85, 0)], [.10, .065, .06]), lock([(0, .45, 0), (.16, .62, .06), (.26, .82, .05)], [.05, .04, .035]), k=.04), (-.3, -.04, -.3), (.4, 1.0, .3), .02, 400, '#8a5a3c', 'clay'); h('cay.leaf', U(blob((-.04, 1.12, 0), .42, 18, 1), blob((.33, .98, .10), .27, 12, 2), blob((-.36, .96, .06), .25, 11, 3), k=.05), (-.75, .55, -.6), (.75, 1.7, .6), .030, 1300, '#58b04a', 'leaf', ao_dist=.10)
    # cổng cung: bốn cột gỗ, vách đan hai bên, mái cong hình thuyền, đĩa mặt trời đồng treo giữa
    g = []
    for x in (-.86, .86): g += [stick((x, 0, 0), (x, 2.0, 0), .120, .100), stick((x, .16, 0), (x, .26, 0), .136), stick((x, 1.52, 0), (x, 1.60, 0), .122)]
    for x in (-1.62, 1.62): g += [stick((x, 0, 0), (x, 1.42, 0), .078, .066)]
    g += [cube((0, 1.98, 0), (1.12, .075, .10), .03), cube((0, 1.80, 0), (.80, .034, .05), .015)] + [stick((a, y, 0), (b, y, 0), .040) for a, b in ((-1.62, -.86), (.86, 1.62)) for y in (.22, 1.24)]
    h('cong.frame', cull(g, .025, .15), (-1.8, -.03, -.2), (1.8, 2.12, .2), .024, 2600, '#86502f', 'clay', ao_dist=.12)
    pn = [cube((s_ * 1.24, .73, 0), (.36, .50, .022), .015) for s_ in (-1, 1)] + [stick((s_ * 1.24 + a, .25, .03 * q), (s_ * 1.24 + b, 1.21, .03 * q), .020) for s_ in (-1, 1) for q in (-1, 1) for a, b in [(-.34 + i * .17, -.34 + i * .17 + .17 * q) for i in range(5)] if abs(b) < .36]
    h('cong.wall', cull(pn, .012, .06), (-1.68, .18, -.09), (1.68, 1.28, .09), .017, 2400, '#e6c27a', 'cloth', ao_dist=.04)
    st = []; rg = lambda x: 2.62 + .56 * (abs(x) / 1.45) ** 2.3; ev_ = lambda x: 1.98 + .22 * (abs(x) / 1.45) ** 2.2
    for q in (1, -1):
        for i, x in enumerate(np.linspace(-1.36, 1.36, 18)): st.append(strand([(x * 1.05, rg(x) - .03, 0), (x, (rg(x) * .42 + ev_(x) * .58) - .02, .33 * q), (x * .95, ev_(x) + (i % 3) * .018, .62 * q)], [.074, .084, .098]))
        for x in np.linspace(-1.30, 1.30, 18): st.append(strand([(x * 1.03, rg(x) * .8 + ev_(x) * .2 + .03, .09 * q), (x, rg(x) * .44 + ev_(x) * .56 + .035, .33 * q)], [.068, .088]))
    h('cong.roof', cull(st, .04, .2), (-1.75, 1.76, -.82), (1.75, 3.4, .82), .027, 5400, '#dfa648', 'cloth', ao_dist=.14)
    X = np.linspace(-1.45, 1.45, 25); rb = [stick((a, rg(a) + .03, 0), (b, rg(b) + .03, 0), .088) for a, b in zip(X[:-1], X[1:])] + [strand([(1.43 * q, 3.18, 0), (1.57 * q, 3.27, 0), (1.63 * q, 3.42, 0)], [.085, .065, .030]) for q in (1, -1)]
    h('cong.ridge', cull(rb, .04, .16), (-1.9, 2.45, -.18), (1.9, 3.55, .18), .024, 1700, '#a4602f', 'cloth')
    cy = 1.60; h('cong.sun', U(ell((0, cy, .06), (.27, .27, .045)), torus((0, cy, .075), .245, .026, rot=(90, 0, 0)), torus((0, cy, .095), .165, .011, rot=(90, 0, 0)), sphere((0, cy, .10), .055), *[cap((.06 * np.cos(a), cy + .06 * np.sin(a), .10), (.135 * np.cos(a), cy + .135 * np.sin(a), .094), .020, .007) for a in np.linspace(0, 6.283, 12, endpoint=False)], cap((-.12, cy + .24, .05), (-.12, cy + .40, .03), .011), cap((.12, cy + .24, .05), (.12, cy + .40, .03), .011), k=.008), (-.33, 1.28, -.03), (.33, 2.04, .20), .0125, 1900, '#e8a93c', 'bronze')
    h('cong.base', U(*[ell((x, .03, 0), (.24, .10, .22)) for x in (-.86, .86)], *[ell((x, .02, 0), (.16, .08, .15)) for x in (-1.62, 1.62)], k=.02), (-1.9, -.1, -.35), (1.9, .2, .35), .028, 800, '#b9b3a4', 'clay')
    # chim Lạc đậu đầu nóc: mỏ dài, mào, đuôi xòe
    h('lac.a', U(ell((0, .14, 0), (.17, .075, .070), (0, 0, 14)), cap((.12, .20, 0), (.22, .32, 0), .036, .030), sphere((.235, .335, 0), .045), cap((.25, .335, 0), (.46, .300, 0), .024, .007), lock([(.22, .37, 0), (.14, .42, 0), (.03, .40, 0)], [.024, .020, .006]), *[lock([(-.10, .11, z * .4), (-.27, .12 + abs(z) * .4, z), (-.42, .17 - abs(z), z * 1.7)], [.036, .030, .010]) for z in (-.05, 0, .05)], *[lock([(.05, .19, s_ * .05), (-.08, .30, s_ * .10), (-.24, .37, s_ * .11)], [.045, .036, .010]) for s_ in (-1, 1)], cap((.0, .10, 0), (.0, -.05, 0), .022), k=.025), (-.5, -.1, -.2), (.52, .5, .2), .0145, 1300, '#d8942e', 'bronze')
    # con sóng lớn: cuộn về phía trái, thần Nước đứng ở (0, 1, 0). Phần dưới y = 0 chìm trong nước
    K = np.array([(2.6, -1.7), (1.92, -.55), (1.28, .28), (.74, .78), (.26, .96), (-.12, 1.15), (-.50, 1.33), (-.92, 1.30), (-1.27, 1.03), (-1.40, .64), (-1.17, .82), (-.92, .92), (-.68, .84), (-.46, .56), (-.40, .16), (-.54, -.28), (-.88, -.78), (-1.5, -1.7)], float); m_ = len(K); C2 = []
    for i in range(m_):
        a, b, c, d = K[(i - 1) % m_], K[i], K[(i + 1) % m_], K[(i + 2) % m_]
        for t in np.linspace(0, 1, 6, endpoint=False): C2.append(b if i == m_ - 1 else .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) if 0 < i < m_ - 2 else b + (c - b) * t)
    C2 = np.array(C2)
    def pro(q):
        d = np.full(len(q), 9.); sg = np.zeros(len(q), bool)
        for a, b in zip(C2, np.roll(C2, -1, 0)):
            e_ = b - a; w = q - a; t = np.clip((w @ e_) / max(e_ @ e_, 1e-12), 0, 1); d = np.minimum(d, np.hypot(w[:, 0] - e_[0] * t, w[:, 1] - e_[1] * t)); c = (a[1] > q[:, 1]) != (b[1] > q[:, 1]); sg ^= c & (q[:, 0] < (b[0] - a[0]) * (q[:, 1] - a[1]) / np.where(b[1] == a[1], 1e-9, b[1] - a[1]) + a[0])
        return np.where(sg, -d, d)
    sz = lambda z: np.clip(1 - .60 * np.abs(z / 1.25) ** 2.6, .12, 1); fing = lambda z: .10 * np.cos(z * 11.5) + .05 * np.cos(z * 19 + 1)
    def song(p):
        z = p[..., 2]; s_ = sz(z); y = (p[..., 1] + 1.7) / (.45 + .55 * s_) - 1.7; tip = np.clip(-p[..., 0] - .35, 0, 1) * np.clip(y * 2, 0, 1); x = (p[..., 0] - .35 * (1 - s_)) / (.62 + .38 * s_) + fing(z) * tip * 1.1
        d = pro(np.stack([x, y], -1).reshape(-1, 2)).reshape(z.shape) * .62; e_ = np.abs(z) - 1.26; return np.where(e_ > 0, np.sqrt(np.maximum(d, 0) ** 2 + e_ ** 2), np.maximum(d, e_)) - .045
    h('song.a', song, (-1.75, -1.62, -1.5), (2.75, 1.5, 1.5), .034, 9000, '#1f9fb8', 'gloss', ao_dist=.26)
    # bọt sóng, vệt nước chảy: dựng bằng mã trong sets2.js (hàm bot, song), dùng đúng phép kéo sz, fing ở trên
    h('gon.a', song, (-1.75, -1.62, -1.5), (2.75, 1.5, 1.5), .060, 2400, '#1f9fb8', 'gloss', ao_dist=.26)
    if S.parts: S.save()
    if H.parts: H.save()
if __name__ == '__main__': main()
