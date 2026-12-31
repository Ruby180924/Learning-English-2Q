"""Nặn hình của tập 5: python3 tools/sculpt/ep05.py [kimquy leloi vualoi fisher do]
kimquy = Rùa Vàng, leloi = Lê Lợi lúc đánh giặc, vualoi = Lê Lợi khi đã làm vua (cùng một người, khác áo), fisher = Lê Thận.
do = đồ vật của tập, ghi vào models/ep05do.json, tên mảnh dạng "đồ.mảnh" như props.json."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from people import *
np.random.seed(5)
V = '#ffc83a'

def kimquy():
    P = Pack('kimquy'); B, g = rig(.17, .27, 1.42, 1.12); sy = g['sy']; hc = (0, sy + .205, .03); r = .262; k = r / .262; w = g['w']
    h = U(head_sdf_t(r), k=.02); P.meta['face'] = dict(r=r); P.add('head', mesh(h, (-.33, -.3, -.3), (.33, .3, .34), .009, 4600, ao_dist=.07, ao_k=.7), V, 'skin', bone='head', at=hc); add_face(P, h, hc)
    # vảy trên đỉnh đầu, chỏm sừng nhỏ như rùa thần
    sc = [sphere((x, y, z), q) for x, y, z, q in ((0, .245, .05, .058), (.10, .225, .03, .050), (-.10, .225, .03, .050), (.055, .232, -.075, .050), (-.055, .232, -.075, .050), (.17, .165, -.04, .044), (-.17, .165, -.04, .044), (0, .19, -.17, .048), (.125, .15, -.14, .044), (-.125, .15, -.14, .044))]
    P.add('spots', mesh(I(grow(h, .006), U(*sc, k=.002), .008), (-.3, .05, -.27), (.3, .32, .2), .0068, 2600), '#e8951c', 'gold', bone='head', at=hc)
    # mày, ria, râu trắng của cụ
    brow = mirror(lock([(.045, .098, .238), (.12, .150, .225), (.215, .085, .195), (.275, -.01, .165)], [.020, .030, .024, .007]))
    tache = mirror(lock([(.040, -.070, .280), (.095, -.080, .285), (.16, -.12, .268), (.215, -.225, .230)], [.014, .027, .021, .006]))   # chừa giữa cho miệng cử động
    beard = U(lock([(0, -.205, .215), (0, -.30, .255), (.015, -.42, .215)], [.056, .054, .010]), mirror(lock([(.075, -.185, .200), (.09, -.28, .225), (.05, -.365, .205)], [.046, .042, .009])), k=.03)
    P.add('beard', mesh(U(brow, tache, beard, k=.012), (-.32, -.45, .05), (.32, .22, .36), .0078, 4200, ao_with=h), '#fffaf0', 'hair', bone='head', at=hc)
    x = .074 * w
    P.add('feet', mesh(mirror(U(ell((x, .040, .026), (.066, .044, .086)), cap((x, .05, 0), (x * .9, .17, 0), .060, .064), *[sphere((x + d, .024, .098), .019) for d in (-.036, 0, .036)], k=.02)), (-.26, -.01, -.12), (.26, .26, .15), .0075, 1900), V, 'skin', B, LEGS); arms(P, B, g, V)
    P.add('body', mesh(U(ell((0, .30, .01), (.176, .178, .145)), k=.02), (-.22, .09, -.18), (.22, .52, .2), .0085, 1500), '#fff1c4', 'skin', B, ['hips', 'spine'], .04)
    P.add('belly', mesh(U(*[I(shell(ell((0, .30, .01), (.178, .180, .147)), .005), lambda p, y=y: np.abs(p[..., 1] - y - (p[..., 0] * 1.4) ** 2 * .5) - .005, .004) for y in (.215, .275, .335)], k=.002), (-.2, .18, .05), (.2, .42, .18), .0058, 1500), '#e5b45c', 'skin', B, ['hips', 'spine'], .04)
    # mai vàng: 13 vảy lục giác nổi, vành vảy tròn quanh mép
    c = (0, .345, -.135); dome = I(ell((c[0], c[1], c[2] + .02), (.335, .325, .175)), lambda p: p[..., 2] - (c[2] + .035), .03)
    P.add('shell', mesh(U(dome, torus((0, c[1], c[2] + .02), .300, .040, rot=(90, 0, 0)), k=.02), (-.42, -.08, -.36), (.42, .76, .02), .0095, 3600), '#b8741a', 'bronze', B, ['spine'])
    hexs = []
    for ring, n in ((0, 1), (.150, 6), (.255, 12)):
        for i in range(n):
            a = 2 * np.pi * (i + .5 * (ring > .2)) / max(n, 1); u, v = ring * np.cos(a), ring * np.sin(a); hexs.append((u, v, .088 if ring < .2 else .066))
    def scutes(p):
        d = np.full(p.shape[:-1], 9.)
        for u, v, q in hexs:
            X, Y = p[..., 0] - c[0] - u, p[..., 1] - c[1] - v; m = np.max([np.abs(X * np.cos(t) + Y * np.sin(t)) for t in (0, np.pi / 3, 2 * np.pi / 3)], 0) - q * .86; d = np.minimum(d, m)
        return np.maximum(d, p[..., 2] - (c[2] + .01))
    P.add('scutes', mesh(I(shell(ell((c[0], c[1], c[2] + .02), (.343, .333, .183)), .013), scutes, .014), (-.42, -.08, -.36), (.42, .76, .02), .0085, 7000, ao_with=dome), '#ffc42e', 'gold', B, ['spine'])
    P.add('rim', mesh(U(torus((0, c[1], c[2] + .042), .305, .022, rot=(90, 0, 0)), *[ell((.332 * np.cos(a), c[1] + .332 * np.sin(a), c[2] + .034), (.045, .045, .022)) for a in np.linspace(0, 2 * np.pi, 18, endpoint=False)], k=.010), (-.42, -.08, -.17), (.42, .76, .04), .0085, 4600), '#f0a52a', 'gold', B, ['spine'])
    P.add('tail', mesh(lock([(0, .16, -.15), (0, .11, -.25), (0, .15, -.32)], [.045, .032, .009]), (-.07, .04, -.36), (.07, .24, -.08), .0065, 500), V, 'skin', B, ['hips'])
    P.meta.update(bones=B, eyes='gold', cheek=.5); P.save()

def tuong(name, vua):
    """Lê Lợi: dáng người lớn, vai rộng, râu gọn. vua=False: áo xanh, giáp vảy đồng, áo choàng đỏ. vua=True: long bào vàng, mũ vua"""
    P = Pack(name); B, g = rig(.32, .345, 1.24, 1.18); sy, L, w = g['sy'], g['leg'], g['w']; hc = (0, sy + .222, .008); h = head(P, B, at=hc); add_face(P, h, hc); HC = '#2b2226'
    H = [hair_cap(t=.021, back=-.12, face=(0, -.075, .31), fr=(.228, .205, .235)), mirror(lock([(.232, .06, .05), (.262, -.04, .07), (.243, -.115, .06)], [.036, .03, .01]))]
    if not vua: H += [mirror(lock([(.0, .240, .10), (.11, .225, .235), (.20, .10, .20)], [.036, .040, .012])), sphere((0, .305, -.02), .066), lock([(0, .34, -.03), (.03, .42, -.05), (.10, .40, -.11)], [.046, .034, .008])]
    P.add('hair', mesh(U(*H, k=.02), (-.36, -.3, -.34), (.36, .5, .36), .0088, 6000, ao_with=head_sdf(), ao_dist=.06, ao_k=1.2), HC, 'hair', bone='head', at=hc)
    P.add('beard', mesh(U(mirror(lock([(.012, -.080, .262), (.055, -.083, .262), (.108, -.135, .228)], [.013, .015, .005])), lock([(0, -.172, .230), (0, -.225, .245), (0, -.285, .225)], [.030, .026, .006]), k=.010), (-.2, -.34, .08), (.2, .0, .32), .0065, 1300), HC, 'hair', bone='head', at=hc)
    arms(P, B, g); el, wr, sh = g['el'], g['wr'], g['sh']; x = .064 * w
    if not vua:
        P.add('band', mesh(U(I(grow(ell((0, .012, -.005), (.262, .238, .238)), .033), lambda p: np.abs(p[..., 1] - .118 - p[..., 2] * .10) - .021, .012), torus((0, .262, -.02), .050, .019), k=.01), (-.33, -.0, -.33), (.33, .33, .33), .0085, 3200), '#e0a526', 'gold', bone='head', at=hc)
        P.add('gem', mesh(ell((0, .148, .262), (.030, .036, .016)), (-.05, .09, .22), (.05, .21, .30), .005, 450), '#2f9e86', 'gloss', bone='head', at=hc)
        shirt(P, B, g, '#24567a', r0=.146, r1=.082, y0=L - .03, long=True, sr=.052, tris=3000)
        P.add('trousers', mesh(mirror(cap((.056 * w, L * .92, 0), (.062 * w, .12, 0), .066, .058)), (-.24, .03, -.12), (.24, L + .05, .12), .0085, 1500), '#1c3f5c', 'cloth', B, LEGS)
        ch = U(cone((0, L + .02, 0), .150, .122, .245, .035), ell((0, sy - .085, .01), (.150, .085, .116)), k=.05); ch = lambda p, c=ch: c(np.stack([p[..., 0], p[..., 1], p[..., 2] / .86], -1)) * .93
        # giáp vảy: từng hàng vảy tròn xếp so le
        vay = [ell(((.150 - .10 * (y - L - .03) * .5) * np.sin(a), y, (.132 - .06 * (y - L - .03) * .5) * np.cos(a)), (.030, .036, .030)) for j, y in enumerate(np.linspace(L + .045, L + .20, 4)) for a in np.linspace(0, 2 * np.pi, 16, endpoint=False) + j * .196]
        P.add('armor', mesh(U(ch, *vay, k=.006), (-.26, L - .02, -.2), (.26, sy + .03, .2), .0085, 6000, ao_dist=.05), '#c98633', 'bronze', B, ['hips', 'spine'], .04)
        pad = mirror(I(U(ell((sh[0] + .02, sh[1] + .006, 0), (.088, .078, .088), (0, 0, -24)), torus((sh[0] + .035, sh[1] - .022, 0), .072, .013, rot=(0, 0, -24)), k=.01), lambda p: (sh[1] - .048 - p[..., 1]) + (p[..., 0] - sh[0]) * -.45, .012))
        P.add('pads', mesh(pad, (-.32, sy - .22, -.14), (.32, sy + .08, .14), .0078, 2600), '#e0a040', 'bronze', B, ['arm1L', 'arm1R', 'spine'], .03)
        plates = [cap((.128 * w * .82 * np.sin(a), L + .015, .112 * np.cos(a)), (.158 * w * .82 * np.sin(a), L - .10, .140 * np.cos(a)), .038, .034) for a in np.linspace(0, 2 * np.pi, 11, endpoint=False)]
        P.add('skirt', mesh(U(*plates, torus((0, L + .018, 0), .125, .026, 1, 1.12), k=.006), (-.26, L - .18, -.24), (.26, L + .07, .24), .0085, 3800), '#a9662a', 'bronze', B, LEGS, .05)
        P.add('belt', mesh(U(torus((0, L + .03, 0), .138, .021, 1, 1.12), ell((0, L + .03, .150), (.036, .036, .016)), k=.008), (-.24, L - .03, -.2), (.24, L + .09, .2), .0072, 1600), '#7c2f2a', 'cloth', B, ['hips', 'spine'])
        bt = mirror(U(ell((x, .046, .028), (.056, .044, .086), (0, 8, 0)), cap((x, .06, -.01), (x, .150, -.01), .054, .058), torus((x, .156, -.01), .052, .015), k=.018)); P.add('boots', mesh(I(bt, half(1, .004), .008), (-.24, -.02, -.12), (.24, .22, .18), .008, 2400), '#5a3b2c', 'clay', B, ['leg2L', 'leg2R'])
        br = mirror(U(cap(tuple(el[i] * .7 + wr[i] * .3 for i in range(3)), wr, .048, .045), torus(wr, .038, .011, rot=(0, 0, 28)), k=.01)); P.add('bracers', mesh(br, (-.42, .2, -.1), (.42, sy, .12), .0072, 1500), '#e0a040', 'bronze', B, ARMS)
        cape = U(torus((0, sy - .012, .0), .088, .034, 1, 1.15, (8, 0, 0)), I(shell(ell((0, L + .02, .02), (.23, .46, .245)), .013), lambda p: np.maximum(np.maximum(p[..., 2] + .055 + np.abs(p[..., 0]) * .28, .10 - p[..., 1]), p[..., 1] - sy + .01), .012), k=.03)
        P.add('cape', mesh(cape, (-.32, .06, -.32), (.32, sy + .06, .18), .0085, 4200), '#c5302f', 'cloth', B, ['spine', 'hips'], .09)
    else:
        y0 = .05; d = U(cone((0, y0, 0), .205, .118, L + .06 - y0, .03), *[cap((.196 * np.cos(a), y0 + .014, .196 * np.sin(a)), (.124 * np.cos(a), L, .118 * np.sin(a)), .024, .006) for a in np.linspace(0, 2 * np.pi, 14, endpoint=False)], k=.022)
        P.add('robe', mesh(d, (-.27, 0, -.27), (.27, L + .12, .27), .0088, 3800, ao_dist=.06), '#f2b01e', 'cloth', B, LEGS, .07)
        P.add('hem', mesh(U(torus((0, y0 + .022, 0), .206, .022, 1.2), k=.01), (-.27, 0, -.27), (.27, .13, .27), .0085, 1800), '#c5302f', 'cloth', B, LEGS, .07)
        shirt(P, B, g, '#f2b01e', r0=.150, r1=.090, y0=L - .03, long=True, sr=.056, tris=3200)
        e_, w_ = A(*el), A(*wr); u_ = (w_ - e_) / np.linalg.norm(w_ - e_); cuf = mirror(I(D(cap(tuple(e_ * .35 + w_ * .65), tuple(w_ + u_ * .03), .058, .070), cap(tuple(w_ - u_ * .01), tuple(w_ + u_ * .08), .052, .060), .006), lambda p: np.maximum((p - w_) @ u_ - .008, (e_ - p) @ u_ + .045), .006))   # ống tay loe, để hở bàn tay
        P.add('cuffs', mesh(cuf, (-.44, .15, -.14), (.44, sy, .16), .0072, 2200), '#c5302f', 'cloth', B, ARMS)
        P.add('collar', mesh(U(torus((0, sy - .016, 0), .072, .022, 1, 1.05), mirror(cap((.055, sy - .03, .062), (.008, sy - .125, .108), .017)), k=.012), (-.13, sy - .18, -.12), (.13, sy + .04, .15), .0068, 1500), '#c5302f', 'cloth', B, ['spine'])
        # rồng cuộn trước ngực: vành tròn, thân cuộn vào viên ngọc
        cy, cz = L + .165, .137; dr = U(torus((0, cy, cz - .010), .062, .0075, rot=(90, 0, 0)), *[cap((np.cos(a) * (.046 - .006 * a), cy + np.sin(a) * (.046 - .006 * a), cz), (np.cos(a + .35) * (.046 - .006 * (a + .35)), cy + np.sin(a + .35) * (.046 - .006 * (a + .35)), cz), .0055 + .0010 * a) for a in np.arange(0, 6.2, .35)], sphere((.008, cy + .002, cz + .004), .015), k=.004)
        P.add('dragon', mesh(dr, (-.09, cy - .09, cz - .04), (.09, cy + .09, cz + .04), .0042, 2600), '#fff0b0', 'gold', B, ['spine'])
        P.add('belt', mesh(U(torus((0, L + .045, 0), .140, .023, 1.15, 1.12), ell((0, L + .045, .154), (.040, .034, .016)), k=.008), (-.24, L - .03, -.2), (.24, L + .11, .2), .0072, 1700), '#2f8f7a', 'gloss', B, ['hips', 'spine'])
        shoes(P, B, g, '#7c2420', '#f3e3c0')
        # mũ vua: thân mũ đen, viền vàng, hai cánh chuồn vểnh lên, ngọc đỏ
        cap1 = U(I(ell((0, .05, -.01), (.285, .262, .262)), lambda p: (.085 - p[..., 1]) - p[..., 2] * .10, .02), ell((0, .285, -.07), (.125, .105, .095)), k=.05); P.add('hat', mesh(cap1, (-.34, .02, -.33), (.34, .45, .33), .0088, 2600), '#33262f', 'cloth', bone='head', at=hc)
        P.add('crown', mesh(U(torus((0, .098, -.01), .268, .022, 1.3, 1.05, (-5, 0, 0)), lock([(-.13, .20, .215), (0, .335, .165), (.13, .20, .215)], [.013, .016, .013]), torus((0, .262, -.07), .118, .012, 1, 1.05), mirror(U(lock([(.24, .13, -.12), (.40, .20, -.13), (.50, .36, -.10)], [.018, .022, .012]), ell((.445, .262, -.115), (.075, .036, .014), (0, 0, 52)), k=.012)), k=.008), (-.56, .03, -.33), (.56, .46, .33), .0085, 5200), '#ffca45', 'gold', bone='head', at=hc)
        P.add('gem', mesh(U(ell((0, .205, .250), (.030, .036, .018)), mirror(sphere((.105, .155, .258), .015)), k=.002), (-.14, .12, .2), (.14, .26, .3), .0048, 700), '#e5383b', 'gloss', bone='head', at=hc)
    P.meta.update(bones=B); P.save()
def leloi(): tuong('leloi', False)
def vualoi(): tuong('vualoi', True)
def fisher(): adult('fisher', top='#3f7f86', bottom='#4a4038', hair='short', long=False, headwear='non', sash='#d98a35', beard=True, hairc='#6d625f', w=1.10, leg=.27, tor=.30, sk='#eeb183')

def net_chu(strokes, x, y, k, z, r=.0030):
    """chữ khắc: danh sách nét, mỗi nét là chuỗi điểm trong ô 1x1"""
    return [cap((x + a[0] * k, y + a[1] * k, z), (x + b[0] * k, y + b[1] * k, z), r) for n in strokes for a, b in zip(n, n[1:])]
THUAN = [[(-.44, .38), (-.44, -.05), (-.50, -.42)], [(-.30, .30), (-.30, -.20)], [(-.16, .40), (-.16, -.42)], [(-.02, .42), (.48, .42)], [(.23, .42), (.18, .26)], [(.04, .26), (.42, .26), (.42, -.18), (.04, -.18), (.04, .26)], [(.04, .11), (.42, .11)], [(.04, -.04), (.42, -.04)], [(.14, -.18), (.0, -.44)], [(.32, -.18), (.48, -.44)]]
THIEN = [[(-.34, .36), (.34, .36)], [(-.44, .06), (.44, .06)], [(0, .36), (-.06, .02), (-.44, -.44)], [(.0, .06), (.12, -.14), (.46, -.44)]]

def mat(pts, ao=None, kin=False):
    """mặt cong từ lưới điểm [hàng][cột][3]; kin = khép vòng theo cột"""
    G = np.array(pts, float); n, m = G.shape[:2]; V = G.reshape(-1, 3); F = []
    for i in range(n - 1):
        for j in range(m if kin else m - 1): a, b, c, d = i * m + j, i * m + (j + 1) % m, (i + 1) * m + j, (i + 1) * m + (j + 1) % m; F += [[a, b, c], [b, d, c]]
    F = np.array(F); N = np.zeros_like(V); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); [np.add.at(N, F[:, k], fn) for k in range(3)]; N /= np.maximum(ln(N), 1e-9)[:, None]
    return dict(v=V, n=N, f=F, ao=np.ones(len(V)) if ao is None else np.clip(np.array(ao, float).reshape(-1), .45, 1))
def gop(*L):
    o, F = 0, []
    for m in L: F.append(m['f'] + o); o += len(m['v'])
    return dict(v=np.concatenate([m['v'] for m in L]), n=np.concatenate([m['n'] for m in L]), f=np.concatenate(F), ao=np.concatenate([m['ao'] for m in L]))
def ong(pts, r, n=7):
    """ống tròn chạy qua các điểm"""
    Q = np.array(pts, float); T = np.gradient(Q, axis=0); T /= ln(T)[:, None]; out = []
    for q, t in zip(Q, T):
        a = np.cross(t, [0, 1, 0]); a /= max(ln(a), 1e-9); b = np.cross(a, t); out.append([q + r * (np.cos(k) * a + np.sin(k) * b) for k in np.linspace(0, 2 * np.pi, n, endpoint=False)])
    return mat(out, kin=True)
def thuyen(L, W, edge, sau, san, day=.05, n=33, mu=2.6, e=.75):
    """thân thuyền: vỏ ngoài, lòng có sàn phẳng ở y = san. Trả vỏ, sàn, hàm bề rộng"""
    wd = lambda x: np.maximum(W * max(1 - abs(x / L) ** mu, 0) ** e, .012); X = L * np.sin(np.linspace(-np.pi / 2, np.pi / 2, n)); vo, lo, av, al = [], [], [], []
    for x in X:
        w, y = wd(x), edge(x); d = sau * (1 - abs(x / L) ** 4) + .02; c = np.linspace(np.pi, 0, 15); vo.append([(x, y - d * np.sin(k) ** .75, w * np.cos(k)) for k in c]); av.append([1 - .45 * np.sin(k) for k in c])
        v = max(w - day, .004); s0 = min(max(san, y - d + .03), y - .01); z = [-w, -v, -v, -v * .5, 0, v * .5, v, v, w]; lo.append([(x, h, q) for q, h in zip(z, (y, y, s0, s0, s0, s0, s0, y, y))]); al.append([1, 1, .55, .85, .95, .85, .55, 1, 1])
    return mat(vo[::-1], av[::-1]), mat(lo, al), wd

def do():
    P = Pack('ep05do'); add = lambda k, f, lo, hi, v, t, c, m='clay', **k2: P.add(k, mesh(f, lo, hi, v, t, **k2), c, m)
    # ---- gươm: tay cầm nằm ở gốc toạ độ, lưỡi hướng lên. blade = lưỡi, hilt = chuôi, sword = cả hai (ghép bằng mã)
    def luoi(p, g=0, y0=.10, y1=.80):
        y = p[..., 1]; w = .058 + g - .012 * np.clip((y - y0) / (y1 - y0), 0, 1); w = np.minimum(w, np.maximum((y1 - y) * .62, -.02)); x = np.abs(p[..., 0]); z = np.abs(p[..., 2])
        return np.maximum(np.maximum((x + z * 3.6 - w) * .27, y0 - y), y - y1)
    add('blade.a', U(luoi, box((0, .085, 0), (.017, .05, .006), .004), k=.006), (-.07, .02, -.03), (.07, .83, .03), .0055, 1500, '#dff3ff', 'glow')
    add('blade.words', U(*net_chu(THUAN, 0, .56, .058, .0125), *net_chu(THIEN, 0, .475, .058, .0125), *net_chu(THUAN, 0, .56, .058, -.0125), *net_chu(THIEN, 0, .475, .058, -.0125), k=.001), (-.05, .42, -.022), (.05, .61, .022), .0021, 6000, '#d98a12', 'gold')
    grip = U(cap((0, -.105, 0), (0, .055, 0), .021, .023), *[torus((0, y, 0), .0225, .0052) for y in np.arange(-.09, .05, .0165)], k=.003); add('hilt.grip', grip, (-.05, -.15, -.05), (.05, .1, .05), .0045, 1500, '#7a3b2a', 'gloss')
    guard = U(lock([(-.125, .118, 0), (-.085, .055, 0), (0, .070, 0)], [.011, .021, .024]), lock([(.125, .118, 0), (.085, .055, 0), (0, .070, 0)], [.011, .021, .024]), mirror(torus((.118, .118, 0), .020, .0085, rot=(90, 0, 0))), sphere((0, -.128, 0), .031), torus((0, -.100, 0), .024, .009), k=.012); add('hilt.guard', guard, (-.17, -.18, -.05), (.17, .17, .05), .0052, 2600, '#ffc63a', 'gold')
    add('hilt.jade', U(mirror(U(*[ell((0, y, .026), (.013, .017, .010)) for y in (-.055, .0)], *[ell((0, y, -.026), (.013, .017, .010)) for y in (-.055, .0)], k=.001)), ell((0, .070, .026), (.019, .017, .012)), ell((0, .070, -.026), (.019, .017, .012)), mirror(sphere((.066, .066, .018), .010)), sphere((0, -.160, 0), .013), k=.001), (-.09, -.19, -.05), (.09, .1, .05), .0040, 1600, '#1fbf8a', 'gloss')
    add('hilt.tua', U(lock([(0, -.165, 0), (.018, -.215, .012), (.006, -.285, .0)], [.007, .013, .019]), lock([(0, -.165, 0), (-.012, -.215, -.01), (-.018, -.270, .008)], [.006, .011, .016]), k=.01), (-.06, -.32, -.05), (.06, -.13, .05), .0052, 700, '#e5383b', 'cloth')
    rs = np.random.default_rng(4); gi = [ell((rs.uniform(-.035, .035), y, rs.uniform(-.006, .006)), (rs.uniform(.016, .030), rs.uniform(.018, .036), rs.uniform(.014, .020))) for y in np.linspace(.12, .72, 17)]
    add('iron.a', U(box((0, .42, 0), (.042, .34, .013), .010), box((-.012, .775, 0), (.026, .035, .012), .008, (0, 0, 28)), *gi, k=.014), (-.09, .02, -.05), (.09, .87, .05), .0062, 1700, '#8a5138', 'clay'); add('iron.moss', U(*[ell((x, y, z), (.030, .026, .012)) for x, y, z in ((.014, .26, .014), (-.016, .45, .012), (.010, .62, -.012), (-.010, .18, -.013))], k=.004), (-.07, .1, -.04), (.07, .7, .04), .0060, 700, '#6f9a4e', 'cloth')
    # ---- chiếc vảy của Rùa Vàng: bảo khí của tập. Hình quạt như vảy rùa, nền xanh ngọc, viền vàng, thanh gươm in chìm ở cả hai mặt
    def vien2(x, y):
        t = np.clip((.02 - y) / .180, 0, 1.3); return np.where(y > .02, np.sqrt(x * x + (y - .02) ** 2) - .150, np.maximum((np.abs(x) - .150 * (1 - t ** 1.9)) / np.sqrt(1 + (1.58 * t ** .9) ** 2), -(y + .165)))
    cong = lambda x, y: .030 * (1 - (x * x + (y - .02) ** 2) / .0225)
    def vay(p, g=0, day=.015): x, y, z = p[..., 0], p[..., 1], p[..., 2]; return np.maximum(vien2(x, y) - g, np.abs(z - cong(x, y)) - day)
    def guom2(p):
        x, y = np.abs(p[..., 0]), p[..., 1]; o = lambda y0, y1, w: np.maximum(np.maximum(y0 - y, y - y1), x - w)
        return np.min([o(-.040, .128, np.minimum(.0175, np.maximum((.128 - y) * .55, -.02))), np.hypot(np.maximum(x - .042, 0), y + .047) - .0095, o(-.098, -.040, .0085), np.hypot(x, y + .104) - .0135], 0)
    add('scale.a', D(vay, lambda p: np.maximum(guom2(p), .0095 - np.abs(p[..., 2] - cong(p[..., 0], p[..., 1]))), .003), (-.17, -.19, -.05), (.17, .19, .08), .0034, 9000, '#22b88f', 'gloss')
    add('scale.guom', lambda p: np.maximum(guom2(p) - .002, np.abs(p[..., 2] - cong(p[..., 0], p[..., 1])) - .0105), (-.07, -.13, -.05), (.07, .15, .08), .0028, 5200, '#0a5c4a', 'gloss')
    add('scale.vien', I(lambda p: np.abs(vien2(p[..., 0], p[..., 1]) + .005) - .0100, lambda p: np.abs(p[..., 2] - cong(p[..., 0], p[..., 1])) - .0200, .008), (-.18, -.19, -.06), (.18, .19, .08), .0040, 6400, '#ffc63a', 'gold')
    gan = [I(I(lambda p, q=q: np.abs(np.sqrt(p[..., 0] ** 2 + ((p[..., 1] + .14) * .92) ** 2) - q) - .0034, lambda p: vay(p, -.016, .0185), .003), lambda p: .010 - guom2(p), .003) for q in (.085, .135, .185, .235)]; add('scale.gan', U(*gan, k=.002), (-.19, -.21, -.05), (.19, .2, .08), .0046, 3000, '#7fe6c4', 'gloss')
    # ---- mảnh vỏ trứng khổng lồ (mở sang tập 6): nửa vỏ, mép răng cưa như vương miện, ngoài trắng ngà, lòng xanh biển, có nét núi một bên và nét sóng một bên
    goc = lambda p: np.arctan2(p[..., 0], -p[..., 2])   # 0 là vách sau, âm là bên trái
    def rang(p, h=0): a = goc(p) * 9 / (2 * np.pi); return (p[..., 1] - (.34 + .06 * np.sin(goc(p) * 2 + .7) + (np.abs((a + .5) % 1 - .5) * 2 - .5) * (.30 + .07 * np.sin(goc(p) * 3 + 1.1))) + h) * .55
    trong = ell((0, 0, 0), (.755, .965, .755))
    add('trung.vo', I(D(ell((0, 0, 0), (.80, 1.01, .80)), ell((0, 0, 0), (.750, .960, .750)), .004), rang, .012), (-.85, -1.06, -.85), (.85, .85, .85), .0165, 8000, '#fff3dc', 'gloss', ao_dist=.10)
    add('trung.long', I(lambda p: np.abs(trong(p) + .004) - .011, lambda p: rang(p, .035), .006), (-.80, -1.0, -.80), (.80, .85, .80), .0125, 7000, '#2f9fe0', 'gloss', ao_dist=.16)
    def net(ham, a0, a1, w): return lambda p: np.maximum(np.maximum(np.abs(p[..., 1] - ham(goc(p))) * .6 - w, np.maximum(a0 - goc(p), goc(p) - a1) * .7), np.abs(trong(p) + .014) - .013)
    nui = lambda a: np.max([.14 - np.abs(a + .98) * .85, .25 - np.abs(a + .60) * .95, .10 - np.abs(a + .24) * .85], 0)
    add('trung.net', I(U(net(nui, -1.28, -.06, .013), net(lambda a: nui(a) - .10, -1.18, -.10, .009), *[net(lambda a, y=y, q=q: y + .034 * np.sin(a * 13 + q), .08, 1.30, .011) for y, q in ((.16, 0), (.03, 1.6), (-.10, 3.2))], k=.002), lambda p: rang(p, .07), .004), (-.80, -.6, -.80), (.80, .6, .1), .0095, 7000, '#eafaff', 'gloss')
    # ---- thuyền rồng: mũi rồng ở +x, đuôi ở -x, mặt sàn y = .36, mép nước y = 0
    lenx = 2.20; edge = lambda x: .43 + .36 * (abs(x) / lenx) ** 3; vo, san, wd = thuyen(lenx, .86, edge, .62, .36); P.add('rong.hull', vo, '#b32d25', 'gloss'); P.add('rong.deck', san, '#a8693c', 'clay')
    XX = np.linspace(-2.12, 2.12, 40); vien = lambda dy, dw, r, f=lambda x: 0: gop(*[ong([(x, edge(x) + dy + f(x), s * (wd(x) * dw)) for x in XX], r) for s in (1, -1)]); P.add('rong.rail', gop(vien(.012, .985, .034), vien(-.135, 1.0, .012), ong([(-2.15, edge(-2.15) + .012, z) for z in np.linspace(-.2, .2, 4)], .034)), '#ffc63a', 'gold')
    P.add('rong.song', gop(*[ong([(x, edge(x) - .235 - .030 * np.sin(x * 11), s * (wd(x) * .945 + .008)) for x in np.linspace(-1.95, 1.95, 90)], .012, 5) for s in (1, -1)]), '#ffd25e', 'gold')
    B0 = (1.95, .68, 0); hx, hy = 2.42, 1.42
    neck = U(lock([(1.72, .48, 0), (2.35, .62, 0), (1.98, 1.16, 0), (2.34, 1.36, 0)], [.20, .185, .165, .150]), k=.02); hd = U(ell((hx, hy, 0), (.235, .185, .190)), ell((hx + .25, hy - .055, 0), (.185, .095, .130)), sphere((hx + .39, hy - .005, 0), .062), k=.09); jaw = lock([(hx + .02, hy - .15, 0), (hx + .20, hy - .25, 0), (hx + .37, hy - .20, 0)], [.085, .070, .045])
    add('rong.head', U(neck, hd, jaw, k=.05), (1.5, .3, -.32), (3.0, 1.75, .32), .0125, 5200, '#35a06a', 'gloss')
    tz = lambda f: (lambda p: f(np.stack([p[..., 0], p[..., 1], np.abs(p[..., 2])], -1)))
    add('rong.gold', U(tz(U(lock([(hx - .06, hy + .13, .085), (hx - .16, hy + .33, .13), (hx - .36, hy + .42, .16)], [.034, .028, .008]), lock([(hx - .15, hy + .20, .11), (hx - .10, hy + .34, .14), (hx - .06, hy + .40, .17)], [.020, .018, .007]), lock([(hx + .36, hy - .02, .045), (hx + .55, hy + .10, .13), (hx + .48, hy + .26, .20)], [.018, .014, .005]), ell((hx + .11, hy + .125, .115), (.075, .030, .042), (0, 0, 20)), k=.012)), *[lock([(x, y, 0), (x - .11, y + .07, 0), (x - .17, y + .17, 0)], [.050, .040, .008]) for x, y in ((hx - .19, hy + .06), (hx - .24, hy - .09), (hx - .36, hy - .24), (hx - .37, hy - .42), (hx - .30, hy - .58))], *[torus((hx + .39, hy - .005, z), .022, .010) for z in (-.055, .055)], k=.012), (1.6, .6, -.36), (3.05, 1.95, .36), .0105, 5200, '#ffc63a', 'gold')
    add('rong.eye', tz(sphere((hx + .125, hy + .060, .135), .056)), (2.4, 1.3, -.25), (2.75, 1.65, .25), .009, 600, '#ffffff', 'gloss'); add('rong.pupil', tz(sphere((hx + .160, hy + .062, .165), .034)), (2.4, 1.3, -.25), (2.75, 1.65, .25), .007, 400, '#2b2226', 'gloss'); add('rong.tongue', U(lock([(hx + .10, hy - .16, 0), (hx + .32, hy - .16, 0), (hx + .47, hy - .10, 0)], [.040, .034, .012]), sphere((hx + .60, hy - .28, 0), .001), k=.01), (2.4, 1.1, -.1), (3.0, 1.45, .1), .009, 500, '#e5383b', 'clay')
    add('rong.tail', U(lock([(-1.75, .50, 0), (-2.30, .62, 0), (-2.18, 1.06, 0), (-2.46, 1.22, 0)], [.17, .15, .10, .05]), k=.01), (-2.75, .3, -.25), (-1.5, 1.45, .25), .013, 1500, '#35a06a', 'gloss'); add('rong.tuft', U(*[lock([(-2.44, 1.18, 0), (-2.60 + d * .5, 1.36 + abs(d) * -.05, 0), (-2.74 + d * 1.5, 1.52 - abs(d) * .18, 0)], [.055, .066, .010]) for d in (-.12, .06, .26)], k=.02), (-3.05, 1.05, -.12), (-2.15, 1.65, .12), .011, 1300, '#ffc63a', 'gold')
    # ---- thuyền nan: dài theo x
    ed2 = lambda x: .20 + .24 * (abs(x) / 1.05) ** 3; vo, san, w2 = thuyen(1.05, .31, ed2, .24, .06, .03, 25, 2.4, .7); P.add('nan.hull', gop(vo, san), '#9a6236', 'clay'); P.add('nan.rail', gop(*[ong([(x, ed2(x) + .004, s * w2(x) * .97) for x in np.linspace(-1.03, 1.03, 26)], .017, 6) for s in (1, -1)], *[mesh(box((x, .155, 0), (.045, .012, w2(x) - .02), .008), (x - .08, .12, -.34), (x + .08, .19, .34), .010, 500) for x in (-.55, .0, .55)]), '#c98f4a', 'clay')
    # ---- Tháp Rùa ba tầng trên gò cỏ
    def cua(x, y, w, h, z=1): return U(box((x, y + h * .42, 0), (w, h * .42, z), .006), ell((x, y + h * .80, 0), (w, h * .26, z)), k=.004)
    def cua2(y, w, h, x=1): return U(box((0, y + h * .42, 0), (x, h * .42, w), .006), ell((0, y + h * .80, 0), (x, h * .26, w)), k=.004)
    t1 = D(box((0, .27, 0), (.50, .27, .34), .016), U(*[cua(x, .02, .085, .40) for x in (-.29, 0, .29)], *[(lambda q: (lambda p: q(p - A(0, 0, z))))(cua2(.02, .080, .40)) for z in (-.14, .14)], k=.003), .008)
    t2 = D(box((0, .77, 0), (.38, .20, .25), .014), U(*[cua(x, .61, .062, .28) for x in (-.21, 0, .21)], cua2(.61, .062, .28), k=.003), .008); t3 = D(box((0, 1.14, 0), (.25, .15, .17), .012), U(cua(0, 1.03, .062, .21), cua2(1.03, .055, .21), k=.003), .008)
    add('thap.wall', U(t1, t2, t3, box((0, -.03, 0), (.56, .05, .40), .012), k=.004), (-.62, -.1, -.46), (.62, 1.34, .46), .0125, 8200, '#d9cba6', 'clay', ao_dist=.12)
    def mai(y, a, b, h): return lambda p: np.maximum(np.maximum((np.abs(p[..., 0]) - a + (p[..., 1] - y) * (a * .38 / h)) * .8, (np.abs(p[..., 2]) - b + (p[..., 1] - y) * (b * .55 / h)) * .8), np.abs(p[..., 1] - y - h / 2 - .10 * (np.abs(p[..., 0]) / a) ** 4 * .5) - h / 2)
    add('thap.roof', U(mai(.545, .565, .405, .055), mai(.965, .435, .305, .050), mai(1.285, .310, .230, .130), *[mirror(lock([(a - .03, y + .05, b - .03), (a + .02, y + .075, b + .02), (a + .04, y + .125, b + .04)], [.018, .016, .006])) for y, a, b in ((.545, .55, .39), (.965, .42, .29), (1.285, .30, .22))], k=.008), (-.66, .5, -.5), (.66, 1.5, .5), .0125, 4200, '#8d6a52', 'clay'); add('thap.top', U(box((0, 1.44, 0), (.17, .035, .025), .01), mirror(lock([(.15, 1.45, 0), (.21, 1.49, 0), (.22, 1.55, 0)], [.022, .018, .006])), sphere((0, 1.505, 0), .034), k=.008), (-.27, 1.36, -.07), (.27, 1.6, .07), .0085, 700, '#d8a24a', 'clay')
    # ---- cây đa: gốc xù, rễ phụ thả xuống, tán chia cụm
    ro = [lock([(.26 * np.cos(a), .55, .26 * np.sin(a)), (.46 * np.cos(a), .14, .46 * np.sin(a)), ((.80 + .16 * np.sin(i * 2.3)) * np.cos(a + .16), -.05, (.80 + .16 * np.sin(i * 2.3)) * np.sin(a + .16))], [.15, .125, .045]) for i, a in enumerate(np.linspace(0, 2 * np.pi, 9, endpoint=False))]
    canh = [lock([(0, 1.35, 0), (.42, 1.86, .10), (1.10, 1.98, .42)], [.24, .150, .055]), lock([(0, 1.35, 0), (-.45, 1.92, .05), (-1.20, 2.12, .22)], [.24, .150, .055]), lock([(0, 1.4, 0), (.10, 2.0, -.2), (.50, 2.55, -.35)], [.24, .15, .06]), lock([(0, 1.4, 0), (-.12, 2.1, -.05), (-.45, 2.65, -.1)], [.22, .14, .05])]
    than = U(cap((0, .0, 0), (0, 1.45, 0), .34, .25), *ro, *canh, *[cap((.24 * np.cos(a), .1, .24 * np.sin(a)), (.17 * np.cos(a + .5), 1.5, .17 * np.sin(a + .5)), .11, .09) for a in np.linspace(.3, 6.6, 7, endpoint=False)], k=.07); add('da.trunk', than, (-1.4, -.12, -1.15), (1.4, 2.85, 1.15), .024, 7500, '#8b6248', 'clay', ao_dist=.2)
    rp = [(.62, 1.86, .20, .70, .40), (.86, 1.93, .32, 1.02, .52), (-.66, 1.98, .10, -.74, .26), (-.95, 2.06, .16, -1.12, .34), (-.42, 1.80, .06, -.52, .42), (.40, 1.74, .10, .46, .52)]; add('da.reph', U(*[lock([(x, y, z), ((x + X) / 2 + .05, y * .5, (z + Z) / 2), (X, -.04, Z)], [.022, .017, .028]) for x, y, z, X, Z in rp], k=.01), (-1.3, -.1, -.1), (1.3, 2.2, .75), .0135, 2600, '#a87c5a', 'clay')
    r5 = np.random.default_rng(12); cum = [sphere(tuple(np.array([np.cos(a) * np.cos(b) * .40, np.sin(b) * .22, np.sin(a) * np.cos(b) * .40])), .17 + .05 * r5.random()) for a, b in zip(r5.random(17) * 6.28, r5.uniform(-.5, 1.2, 17))]; add('la.leaf', U(ell((0, 0, 0), (.42, .24, .42)), *cum, k=.05), (-.75, -.45, -.75), (.75, .55, .75), .022, 2600, '#3f8f4c', 'leaf', ao_dist=.12)
    P.save()

if __name__ == '__main__':
    import time
    for n in (sys.argv[1:] or ['kimquy', 'leloi', 'vualoi', 'fisher', 'do']):
        t = time.time(); globals()[n](); print(n, round(time.time() - t, 1), 's')
