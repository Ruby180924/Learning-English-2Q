"""Nặn khối bằng hàm khoảng cách (SDF): nối mềm như đất nặn, tính sẵn bóng đổ kẽ (AO), xuất lưới gọn cho three.js."""
import numpy as np
from skimage import measure
import fast_simplification as fs

A = lambda *v: np.array(v, float)
ln = lambda p: np.sqrt((p * p).sum(-1))

def sphere(c, r): c = A(*c); return lambda p: ln(p - c) - r
def ell(c, r, rot=None):
    c, r = A(*c), A(*r); R = None if rot is None else rotm(*rot)
    def f(p):
        q = p - c
        if R is not None: q = q @ R
        k0 = ln(q / r); k1 = ln(q / (r * r)); return k0 * (k0 - 1) / np.maximum(k1, 1e-9)
    return f
def rotm(x=0, y=0, z=0):
    x, y, z = np.radians([x, y, z]); cx, sx, cy, sy, cz, sz = np.cos(x), np.sin(x), np.cos(y), np.sin(y), np.cos(z), np.sin(z)
    return A([cz, -sz, 0], [sz, cz, 0], [0, 0, 1]) @ A([cy, 0, sy], [0, 1, 0], [-sy, 0, cy]) @ A([1, 0, 0], [0, cx, -sx], [0, sx, cx])
def cap(a, b, ra, rb=None):
    """que tròn thuôn từ a tới b"""
    a, b = A(*a), A(*b); rb = ra if rb is None else rb; ba = b - a; L2 = (ba * ba).sum()
    def f(p):
        h = np.clip(((p - a) @ ba) / L2, 0, 1)[..., None]; return ln(p - a - ba * h) - (ra + (rb - ra) * h[..., 0])
    return f
def lock(pts, rs, n=14):
    """lọn tóc: đường cong qua nhiều điểm; n = số đốt, lọn to thì tăng cho mượt"""
    pts = [A(*q) for q in pts]; out = []; P = []; R = []
    m = len(pts) - 1
    for i in range(n + 1):
        t = i / n
        if m == 1: q = pts[0] * (1 - t) + pts[1] * t
        elif m == 2: q = pts[0] * (1 - t) ** 2 + 2 * pts[1] * t * (1 - t) + pts[2] * t * t
        else: q = pts[0] * (1 - t) ** 3 + 3 * pts[1] * t * (1 - t) ** 2 + 3 * pts[2] * t * t * (1 - t) + pts[3] * t ** 3
        P.append(q); R.append(np.interp(t, np.linspace(0, 1, len(rs)), rs))
    fsn = [cap(P[i], P[i + 1], R[i], R[i + 1]) for i in range(n)]
    return lambda p: np.min([f(p) for f in fsn], 0)
def box(c, b, r, rot=None):
    c, b = A(*c), A(*b); R = None if rot is None else rotm(*rot)
    def f(p):
        q = p - c
        if R is not None: q = q @ R
        q = np.abs(q) - (b - r); return ln(np.maximum(q, 0)) + np.minimum(q.max(-1), 0) - r
    return f
def cone(c, r1, r2, h, r=0.01):
    """nón cụt đứng: tâm đáy c, bán kính đáy r1, đỉnh r2, cao h"""
    c = A(*c)
    def f(p):
        q = p - c; x = np.sqrt(q[..., 0] ** 2 + q[..., 2] ** 2); y = q[..., 1] - h / 2
        k1x, k1y, k2x, k2y = r2 - r, h / 2 - r, (r2 - r1), h - 2 * r
        cax = x - np.minimum(x, np.where(y < 0, r1 - r, r2 - r)); cay = np.abs(y) - (h / 2 - r)
        t = np.clip(((k1x - x) * k2x + (k1y - y) * k2y) / (k2x ** 2 + k2y ** 2), 0, 1)
        cbx = x - k1x + k2x * t; cby = y - k1y + k2y * t
        s = np.where((cbx < 0) & (cay < 0), -1.0, 1.0)
        return s * np.sqrt(np.minimum(cax ** 2 + cay ** 2, cbx ** 2 + cby ** 2)) - r
    return f
def torus(c, R, r, sy=1, sx=1, rot=None):
    c = A(*c); M = None if rot is None else rotm(*rot)
    def f(p):
        q = p - c
        if M is not None: q = q @ M
        x = np.sqrt((q[..., 0] / sx) ** 2 + q[..., 2] ** 2) - R; return np.sqrt(x * x + (q[..., 1] / sy) ** 2) - r
    return f
def smin(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25
def U(*fsn, k=.02):
    def f(p):
        d = fsn[0](p)
        for g in fsn[1:]: d = smin(d, g(p), k)
        return d
    return f
def D(a, b, k=.01): return lambda p: -smin(-a(p), b(p), k)
def I(a, b, k=.01): return lambda p: -smin(-a(p), -b(p), k)
def grow(f, r): return lambda p: f(p) - r
def shell(f, t): return lambda p: np.abs(f(p)) - t
def mirror(f): return lambda p: f(np.stack([np.abs(p[..., 0]), p[..., 1], p[..., 2]], -1))
def move(f, t=(0, 0, 0), rot=None, s=1):
    t = A(*t); R = None if rot is None else rotm(*rot)
    def g(p):
        q = (p - t) / s
        if R is not None: q = q @ R
        return f(q) * s
    return g
def half(axis, v, side=1):
    """nửa không gian: side=1 giữ phần lớn hơn v"""
    return lambda p: (v - p[..., axis]) * side

def ev(f, P, chunk=400000):
    return np.concatenate([f(P[i:i + chunk]) for i in range(0, len(P), chunk)])
def grad(f, P, e=1.5e-3):
    g = np.stack([ev(f, P + d) - ev(f, P - d) for d in np.eye(3) * e], -1); return g / np.maximum(ln(g), 1e-9)[:, None]

TRI = .62
def mesh(f, lo, hi, vox=.008, tris=2000, ao_with=None, ao_dist=.05, ao_k=1.0, ao_floor=.45, chim=None, sau=.010):
    """chim: khối che phía ngoài; tam giác nằm sâu hơn `sau` trong khối đó không ai thấy nên bỏ, tệp nhẹ hơn"""
    tris = int(max(tris * TRI, min(tris, 500))); lo, hi = A(*lo), A(*hi); n = np.ceil((hi - lo) / vox).astype(int) + 1
    ax = [lo[i] + np.arange(n[i]) * vox for i in range(3)]
    # thô trước, chỉ tính mịn gần bề mặt
    G = np.stack(np.meshgrid(*ax, indexing='ij'), -1).reshape(-1, 3)
    v = ev(f, G).reshape(n)
    V, F, _, _ = measure.marching_cubes(v, 0); V = lo + V * vox
    if len(F) > tris:
        V, F = fs.simplify(V.astype(np.float32), F.astype(np.uint32), target_reduction=1 - tris / len(F), agg=4)
    V = V.astype(float)
    for _ in range(4): V = V - grad(f, V) * ev(f, V)[:, None]
    N = grad(f, V)
    # hướng tam giác theo pháp tuyến
    a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; fn = np.cross(b - a, c - a); flip = (fn * N[F].mean(1)).sum(-1) < 0
    F = F.astype(np.int64); F[flip] = F[flip][:, ::-1]
    if chim is not None:
        F = F[~(ev(chim, V) < -sau)[F].all(1)]; dung = np.unique(F); m = np.zeros(len(V), int); m[dung] = np.arange(len(dung)); V, N, F = V[dung], N[dung], m[F]
    g = f if ao_with is None else (lambda p: np.minimum(f(p), ao_with(p)))
    occ = np.zeros(len(V)); w = 1.0
    for i in range(1, 6):
        h = ao_dist * i / 5 + .002; occ += np.maximum(h - ev(g, V + N * h), 0) / h * w; w *= .8
    ao = np.clip(1 - occ / 3.36 * ao_k, ao_floor, 1)
    return dict(v=V, n=N, f=F, ao=ao)
