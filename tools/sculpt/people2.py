"""Nhân vật tập 2: Sơn Tinh, Thủy Tinh, Mị Nương. Chạy: python3 tools/sculpt/people2.py [sontinh thuytinh minuong]
Trang phục lấy ý từ hoa văn, tượng đồng Đông Sơn (khăn cắm lông chim, khố, hộ tâm phiến vuông, vòng ống tay, mặt trời trên mặt trống), không dùng áo mũ triều đại sau."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from sdf import *; from pack import *
import sdf; sdf.TRI = .56  # áo choàng nhiều lá, nhiều vảy: bớt tam giác cho tệp dưới 500 KB
from people import rig, head_sdf, add_face, arms, legs, facepatch, ARMS, LEGS, TOP, SK

nz = lambda v: v / max(np.linalg.norm(v), 1e-9)
def la(p0, p1, n, w, t, tip=.55):
    """lá / lông chim / vảy: phiến tròn từ p0 xuống p1, n = hướng mặt ngoài, w = nửa rộng, t = nửa dày, tip = thuôn đầu tới đâu (1 = bầu dục)"""
    p0, p1 = A(*p0), A(*p1); y = nz(p1 - p0); z = nz(A(*n) - y * (A(*n) @ y)); x = np.cross(y, z); R = np.stack([x, y, z], 1); L = np.linalg.norm(p1 - p0) / 2; c = (p0 + p1) / 2
    def f(p):
        q = (p - c) @ R; s = np.clip(q[..., 1] / L, -1, 1); k = 1 - (1 - tip) * np.clip(s, 0, 1) ** 1.5; q = np.stack([q[..., 0] / k, q[..., 1], q[..., 2]], -1); r = A(w, L, t)
        k0 = ln(q / r); k1 = ln(q / (r * r)); return k0 * (k0 - 1) / np.maximum(k1, 1e-9) * np.minimum(k, .9)
    return f
def many(F):
    """hợp cứng nhiều mảnh nhỏ (giữ mép rõ)"""
    return lambda p: np.min([f(p) for f in F], 0)
def sun(c, r, rays=8, t=.012, rot=None):
    """mặt trời Đông Sơn: đĩa, gờ tròn, ngôi sao nổi. Nằm trong mặt phẳng xy, quay mặt ra trước (+z)"""
    star = [cap((0, 0, t), (r * .62 * np.cos(a), r * .62 * np.sin(a), t * .8), r * .16, r * .035) for a in np.arange(rays) * 2 * np.pi / rays + np.pi / 2]
    f = U(D(ell((0, 0, 0), (r, r, t * 1.6)), lambda p: p[..., 2] + t * 1.2, .004), torus((0, 0, t * .5), r * .92, r * .10, rot=(90, 0, 0)), sphere((0, 0, t * .7), r * .22), *star, k=.004); return move(f, c, rot)
def hoop(y, rx, rz, r, sy=1.0, n=1):  # vòng nằm ngang hình bầu dục
    return lambda p: torus((0, y, 0), rx, r, sy)(np.stack([p[..., 0], p[..., 1], p[..., 2] * rx / rz], -1)) * min(1, rz / rx)
def big_head(r=.262, jaw=0.0, chin=0.0):
    """jaw > 0: hàm rộng; chin > 0: cằm thon"""
    b = head_sdf(r)
    if jaw: b = U(b, mirror(sphere((.118 + jaw, -.118, .055), .118)), ell((0, -.165, .085), (.115 + jaw, .062, .105)), k=.07)
    if chin: b = U(b, ell((0, -.175, .10), (.07, .06 + chin, .085)), k=.07)
    return b
def put_head(P, B, h, col, at):
    P.add('head', mesh(U(h, sphere((0, -.048, .233), .0165), k=.022), (-.36, -.32, -.3), (.36, .3, .32), .009, 5200, ao_dist=.07, ao_k=.7), col, 'skin', bone='head', at=at); P.meta.setdefault('face', {})['r'] = .262; add_face(P, U(h, sphere((0, -.048, .233), .0165), k=.022), at)
def feet_mesh(g, q=1.0):
    x = .062 * g['w']; return mesh(mirror(U(ell((x, .030 * q, .024), (.044 * q, .031 * q, .070 * q), (0, 8, 0)), *[sphere((x + dx * q, .022 * q, .024 + dz * q), rr * q) for dx, dz, rr in ((-.020, .062, .0185), (.004, .068, .0165), (.024, .060, .0150))], cap((x, .03, 0), (x, .12, 0), .037 * q), k=.018)), (-.24, -.01, -.1), (.24, .18, .14), .0062, 1300)
def ring(n, off, r0, y0, r1, y1, ww, t, a0=0, a1=360, close=False, skip=(), up=.75, tip=.42):
    """một vòng lá quanh vai: r0, y0 = chỗ mọc; r1, y1 = đầu lá"""
    F = []
    for i in range(n):
        if i in skip: continue
        a = np.radians(a0 + (a1 - a0) * (i + off) / (n - 1 if close else n)); s, c = np.sin(a), np.cos(a); F.append(la((r0[0] * s, y0, r0[1] * c), (r1[0] * s, y1, r1[1] * c), (s, up, c), ww, t, tip))
    return F
def along(a, b, t): return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))

# ---- SƠN TINH: thần núi Tản Viên. Người to ngang, ấm, chắc. Khăn cắm ba lông lớn như ba đỉnh núi Ba Vì, áo choàng lá nhiều tầng xòe như sườn núi, hộ tâm phiến đồng vuông
def sontinh():
    P = Pack('sontinh'); sk = '#f0b185'; B, g = rig(.32, .39, 1.74, 1.3); sy, L, w = g['sy'], g['leg'], g['w']; hc = (0, sy + .226, .008)
    h = big_head(jaw=.012); put_head(P, B, h, sk, hc)
    hcap = U(ell((0, .016, -.012), (.290, .266, .266)), ell((0, -.05, -.10), (.258, .165, .172)), k=.06); hcap = D(hcap, ell((0, -.115, .30), (.215, .215, .240)), .02); hcap = D(hcap, ell((0, -.26, .16), (.29, .20, .22)), .03)
    lk = [lock([(x * .85, .135, .225 - abs(x) * .35), (x * 1.05, .115, .292 - abs(x) * .42), (x * 1.25 + dx, y, .272 - abs(x) * .50)], [.034, .038, .009]) for x, dx, y in ((-.175, -.02, .030), (-.100, -.015, .062), (-.030, .02, .078), (.045, .03, .066), (.120, .03, .055), (.180, .02, .020))]
    back = [lock([(x * .95, .02, -.20 + abs(x) * .30), (x * 1.10, -.12, -.27 + abs(x) * .42), (x * 1.22 + dx, y, -.285 + abs(x) * .45)], [.080, .070, .012]) for x, dx, y in ((-.225, -.03, -.160), (-.140, -.02, -.215), (-.05, -.03, -.235), (.045, .03, -.230), (.135, .02, -.215), (.225, .03, -.165))]
    H = U(hcap, *lk, *back, mirror(U(lock([(.236, .06, .05), (.268, -.03, .085), (.246, -.125, .095)], [.042, .036, .012]), lock([(.262, .04, -.06), (.315, -.02, -.08), (.345, -.075, -.055)], [.050, .040, .010]), k=.02)), k=.02)
    P.add('hair', mesh(H, (-.40, -.32, -.38), (.40, .36, .36), .009, 5200, ao_with=h, ao_dist=.06, ao_k=1.2, chim=h), '#40302a', 'hair', bone='head', at=hc)
    # khăn vải quấn hai vòng, ba lông lớn, mặt trời đồng giữa trán
    band = U(*[I(grow(ell((0, .012, -.008), (.262, .238, .242)), .047), lambda p, y=y: np.abs(p[..., 1] - y - p[..., 2] * .10) - .020, .012) for y in (.128, .164)], k=.006)
    P.add('band', mesh(band, (-.35, .0, -.34), (.35, .28, .34), .0085, 2600), '#c9822f', 'cloth', bone='head', at=hc)
    pk = lambda x, y0, y1, z0, z1, ww, tilt: la((x * .5, y0, z0), (x + tilt, y1, z1), (tilt * .6, .10, 1), ww, .022, .42)
    P.add('peak', mesh(U(pk(0, .15, .575, .205, .10, .094, 0), pk(.12, .14, .435, .190, .085, .082, .095), pk(-.12, .14, .435, .190, .085, .082, -.095), k=.004), (-.36, .06, -.02), (.36, .62, .28), .0088, 2800, ao_dist=.06), '#2f8a4c', 'cloth', bone='head', at=hc)
    tipz = lambda x, y: (pk(0, .15, .575, .205, .10, .094, 0) if not x else pk(np.sign(x) * .12, .14, .435, .190, .085, .082, np.sign(x) * .095))
    P.add('eye', mesh(I(grow(U(pk(0, .15, .575, .205, .10, .094, 0), pk(.12, .14, .435, .190, .085, .082, .095), pk(-.12, .14, .435, .190, .085, .082, -.095), k=.004), .007), many([sphere((0, .475, .135), .044), sphere((.186, .362, .115), .036), sphere((-.186, .362, .115), .036)]), .006), (-.25, .30, .05), (.25, .54, .20), .006, 1500), '#ffc23d', 'gloss', bone='head', at=hc)
    P.add('sun', mesh(sun((0, .152, .262), .064, 8, .013, (-21, 0, 0)), (-.09, .07, .20), (.09, .24, .32), .0046, 1700), '#e2a02f', 'gold', bone='head', at=hc)
    # da: tay to, chân chắc, ngực nở
    tor = U(cone((0, L - .02, 0), .158, .146, .26, .05), ell((0, sy - .115, .008), (.186, .108, .122)), mirror(ell((.064, sy - .125, .074), (.074, .056, .046))), cap((0, sy - .08, 0), (0, sy + .02, 0), .078), k=.05); tor = (lambda f: lambda p: f(np.stack([p[..., 0], p[..., 1], p[..., 2] / .92], -1)) * .95)(tor)
    P.gop('skin', [(arms(P, B, g, None, th=1.42), ARMS, .018), (mesh(mirror(cap((.056 * w, L * .9, 0), (.062 * w, .06, 0), .062, .048)), (-.26, 0, -.1), (.26, L + .06, .1), .0075, 900), LEGS, .018), (feet_mesh(g, 1.25), ['leg2L', 'leg2R'], .018), (mesh(tor, (-.27, L - .06, -.2), (.27, sy + .08, .2), .0088, 1600, ao_dist=.06), ['hips', 'spine'], .03)], sk, 'skin', B)
    # khố: váy ngắn xếp nếp, vạt trước dài viền răng cưa
    kil = U(cone((0, L - .115, 0), .204, .150, .165, .022), *[cap((.194 * np.cos(a), L - .10, .194 * np.sin(a)), (.146 * np.cos(a), L + .03, .146 * np.sin(a)), .022, .006) for a in np.linspace(0, 2 * np.pi, 14, endpoint=False)], k=.02); kil0 = kil; kil = D(kil, cone((0, L - .20, 0), .178, .150, .12, .01), .012)
    P.gop('kilt', [(mesh(kil, (-.27, L - .16, -.27), (.27, L + .08, .27), .0085, 2800, ao_dist=.05), LEGS, .05), (mesh(mirror(cap((.054 * w, L * .92, 0), (.060 * w, L * .62, 0), .072, .068)), (-.26, .1, -.12), (.26, L + .08, .12), .0085, 900), LEGS, .018)], '#a9632f', 'cloth', B)
    fl = U(box((0, L - .02, .190), (.066, .070, .014), .012, (-17, 0, 0)), box((0, L - .135, .214), (.066, .075, .014), .012, (-3, 0, 0)), k=.03); FB = ['hips', 'leg1L', 'leg1R']
    P.add('hem', mesh(U(box((0, L - .200, .219), (.071, .017, .017), .012, (-3, 0, 0)), *[ell((x, L - .166, .224), (.017, .024, .010)) for x in (-.044, 0, .044)], k=.004), (-.1, L - .24, .17), (.1, L - .12, .26), .0055, 700), '#ffc23d', 'cloth', B, FB, .09)
    # áo choàng lá: hai tầng trên vai, năm tầng sau lưng xòe dần
    P.add('mantle', mesh(U(many(ring(12, .5, (.085, .078), sy + .016, (.262, .182), sy - .074, .062, .020)), hoop(sy + .000, .096, .092, .032), k=.012), (-.34, sy - .16, -.27), (.34, sy + .07, .27), .0085, 2600, ao_dist=.05), '#7dbb4c', 'cloth', B, ['spine', 'arm1L', 'arm1R'], .05)
    cp = []; rows = ((-.10, .215, .150), (-.20, .250, .178), (-.30, .284, .204), (-.40, .314, .226), (-.49, .338, .242))
    for j, (y, rx, rz) in enumerate(rows):
        n = 7 if j % 2 == 0 else 8
        for i in range(n): a = np.pi + np.radians(np.linspace(-74, 74, n)[i]); s, c = np.sin(a), np.cos(a); cp.append(la((rx * s * .90, y + sy + .075, rz * c * .90), (rx * s * 1.10, y + sy - .105, rz * c * 1.12), (s, .25, c), .072 + .007 * j, .018, .42))
    # lớp lót kín phía trong cho áo choàng khỏi hở khe
    lot = lambda p: (lambda y, a: np.maximum(np.maximum(np.abs(np.sqrt((p[..., 0] / (.180 + .175 * y)) ** 2 + (p[..., 2] / (.122 + .125 * y)) ** 2) - 1) * .12 - .010, (np.abs(a) - 1.27) * .15), np.maximum(p[..., 1] - sy + .03, sy - .565 - p[..., 1])))(np.clip((sy - .05 - p[..., 1]) / .5, 0, 1.1), np.arctan2(p[..., 0], -p[..., 2])); cp.append(lot)
    P.gop('leaf', [(mesh(many(ring(13, 0, (.170, .122), sy - .026, (.340, .212), sy - .186, .070, .020, skip=(0,))), (-.42, sy - .26, -.29), (.42, sy + .02, .29), .0088, 2700, ao_dist=.05), ['spine', 'arm1L', 'arm1R'], .05),
                   (mesh(many(cp), (-.48, sy - .64, -.37), (.48, sy + .02, .14), .0102, 3900, ao_dist=.06), ['spine'], .06), (mesh(fl, (-.1, L - .24, .12), (.1, L + .08, .26), .0068, 700), FB, .09)], '#2c7f47', 'cloth', B)
    # đồng: hộ tâm phiến, thắt lưng, vòng tay, vòng chân
    c = (0, sy - .150, .152); r_ = (-7, 0, 0); pl = U(box(c, (.066, .062, .014), .012, r_), D(box((0, c[1], c[2] + .008), (.072, .068, .017), .010, r_), box((0, c[1], c[2] + .02), (.051, .048, .03), .008, r_), .004), sphere((0, c[1], c[2] + .010), .022), torus((0, c[1], c[2] + .013), .036, .007, rot=(83, 0, 0)), k=.004)
    el, wr = g['el'], g['wr']; x = .062 * w
    P.gop('bronze', [(mesh(pl, (-.1, sy - .24, .1), (.1, sy - .06, .2), .0048, 1500), ['spine'], .02), (mesh(U(hoop(L + .045, .158, .150, .026, 1.15), sun((0, L + .045, .168), .048, 6, .011), k=.006), (-.22, L - .02, -.2), (.22, L + .11, .22), .0066, 2200), ['hips', 'spine'], .03),
                     (mesh(mirror(U(cap(along(el, wr, .36), along(el, wr, .94), .056, .054), *[torus(along(el, wr, t), .053, .010, rot=(0, 0, 28)) for t in (.28, .62, .98)], k=.006)), (-.44, .3, -.1), (.44, sy, .12), .0072, 1700), ARMS, .018),
                     (mesh(mirror(torus((x, .112, 0), .051, .015, 1.2)), (-.2, .06, -.1), (.2, .16, .1), .0065, 800), ['leg2L', 'leg2R'], .018)], '#d9952f', 'bronze', B)
    P.meta.update(bones=B, eyes='son', cheek=.45); P.save()

# ---- THỦY TINH: thần Nước. Cao, thanh, kiêu, điệu. Tóc cuộn thành ngọn sóng có bọt trắng, cổ áo dựng như sóng bắn, áo choàng chảy xuống như thác, vảy cá trên áo
def thuytinh():
    P = Pack('thuytinh'); sk = '#f9d0b4'; B, g = rig(.40, .335, 1.16, 1.24); sy, L, w = g['sy'], g['leg'], g['w']; hc = (0, sy + .226, .008)
    h = big_head(chin=.03); put_head(P, B, h, sk, hc)
    hcap = hair = U(ell((0, .016, -.012), (.290, .266, .266)), ell((0, -.09, -.10), (.255, .17, .170)), k=.06); hcap = D(hcap, ell((0, -.115, .30), (.208, .205, .235)), .02); hcap = D(hcap, ell((0, -.27, .16), (.28, .20, .20)), .03)
    # ngọn sóng lớn: dâng từ gáy, trườn qua đỉnh đầu, cuộn xuống phía trước lệch một bên; hai ngọn nhỏ nối theo
    WP = [(-.09, .10, -.16), (-.17, .50, -.15), (.15, .60, .05), (.250, .33, .16)]; WR = [.150, .148, .115, .085, .045, .018]; W1 = lock(WP, WR, 30)
    curl = lock([(.250, .33, .16), (.240, .245, .205), (.135, .275, .215)], [.030, .034, .010])
    W2 = lock([(-.17, .08, .02), (-.33, .34, .02), (-.20, .42, .14), (-.115, .285, .19)], [.095, .085, .050, .012]); W3 = lock([(.13, .16, -.14), (.30, .36, -.17), (.365, .25, -.06)], [.095, .070, .012])
    bang = [lock([(x0, .20, .15), (x1, .16, .285), (x2, y, z)], [.050, .046, .010]) for x0, x1, x2, y, z in ((-.06, -.15, -.215, .000, .205), (-.02, -.075, -.125, .055, .252), (.06, .10, .175, .020, .230))]
    back = [lock([(x, .02, -.21 + abs(x) * .35), (x * 1.18, -.14, -.27 + abs(x) * .42), (x * 1.0 + .03, y, -.22 + abs(x) * .40), (x * 1.25 + .06, y - .055, -.26 + abs(x) * .4)], [.075, .068, .038, .010]) for x, y in ((-.20, -.175), (-.11, -.215), (-.02, -.235), (.08, -.22), (.18, -.180))]
    side = mirror(lock([(.236, .06, .05), (.275, -.06, .08), (.238, -.16, .10), (.285, -.215, .095)], [.040, .034, .022, .007]))
    H = U(hcap, W1, curl, W2, W3, *bang, *back, side, k=.03)
    P.add('hair', mesh(H, (-.42, -.36, -.40), (.44, .64, .36), .0098, 6400, ao_with=h, ao_dist=.06, ao_k=1.2, chim=h), '#1f5fb0', 'hair', bone='head', at=hc)
    # bọt trắng dọc lưng sóng
    def bez(q, t): q = [A(*x) for x in q]; return q[0] * (1 - t) ** 3 + 3 * q[1] * t * (1 - t) ** 2 + 3 * q[2] * t * t * (1 - t) + q[3] * t ** 3
    fo = []
    for i, t in enumerate(np.linspace(.44, .97, 11)):
        c = bez(WP, t); rr = np.interp(t, np.linspace(0, 1, 6), WR); d = bez(WP, min(t + .01, 1)) - c; up = nz(np.cross(np.cross(d, A(0, 0, 1)), d)); up = up if up[1] > 0 or t > .8 else -up; fo.append(sphere(tuple(c + up * rr * .90), np.interp(t, (.44, .6, .85, 1), (.020, .040, .034, .022)) * (1.12 if i % 2 else .80)))
    fo += [sphere(c, q) for *c, q in ((.258, .300, .170, .027), (.266, .255, .196, .025), (.228, .232, .218, .022), (-.205, .395, .110, .026), (-.262, .372, .070, .026), (-.150, .345, .170, .022), (.352, .300, -.095, .022), (.330, .335, -.130, .022))]
    P.add('foam', mesh(U(*fo, k=.010), (-.36, .15, -.26), (.42, .70, .30), .0078, 2600, ao_with=H), '#eefaff', 'cloth', bone='head', at=hc)
    P.add('gem', mesh(U(ell((0, .118, .300), (.028, .038, .020), (-12, 0, 0)), k=.01), (-.05, .05, .25), (.05, .18, .35), .0052, 420), '#5fe3f7', 'gloss', bone='head', at=hc)
    P.add('frame', mesh(U(D(ell((0, .118, .292), (.042, .054, .018), (-12, 0, 0)), ell((0, .118, .310), (.027, .037, .03), (-12, 0, 0)), .004), mirror(lock([(.030, .130, .292), (.090, .165, .288), (.135, .140, .262)], [.012, .013, .005])), k=.01), (-.17, .04, .20), (.17, .22, .34), .0056, 1300), '#d5e2ee', 'iron', bone='head', at=hc)
    # da
    tor = U(cone((0, L, 0), .110, .104, .25, .04), ell((0, sy - .10, .004), (.130, .09, .092)), cap((0, sy - .08, 0), (0, sy + .03, 0), .060), k=.05)
    P.gop('skin', [(arms(P, B, g, None, th=1.05), ARMS, .018), (feet_mesh(g, 1.05), ['leg2L', 'leg2R'], .018), (mesh(tor, (-.2, L - .04, -.16), (.2, sy + .08, .16), .0085, 1000, ao_dist=.06), ['hips', 'spine'], .03)], sk, 'skin', B)
    # áo vảy cá
    base = grow(tor, .012); sc = []
    for j, y in enumerate(np.linspace(L + .03, sy - .055, 6)):
        n = 12
        for i in range(n):
            a = (i + .5 * (j % 2)) * 2 * np.pi / n; q = A(np.sin(a), 0, np.cos(a)); p0 = A(0, y + .035, 0)
            t = .05
            for _ in range(24): t += float(-0 + max(0, -base((p0 + q * t)[None])[0])) if base((p0 + q * t)[None])[0] < 0 else 0
            sc.append(la(tuple(p0 + q * (t - .004)), tuple(p0 + q * (t + .012) - A(0, .078, 0)), tuple(q + A(0, .15, 0)), .040, .011, .9))
    vest = U(I(base, lambda p: np.maximum(L - .01 - p[..., 1], p[..., 1] - sy + .035), .01), many(sc), k=.004)
    P.add('scale', mesh(vest, (-.22, L - .06, -.18), (.22, sy + .02, .18), .0068, 3700, ao_dist=.035), '#29a9c4', 'gloss', B, ['hips', 'spine'], .03)
    # quần, khố hai vạt lượn sóng
    tr = mirror(U(cap((.056 * w, L * .95, 0), (.062 * w, .15, 0), .066, .052), torus((.062 * w, .125, 0), .046, .016, 1.1), k=.02)); hips = ell((0, L + .01, 0), (.128, .065, .104))
    P.add('trousers', mesh(U(tr, hips, k=.03), (-.2, .09, -.16), (.2, L + .1, .16), .0085, 1900), '#1c3f86', 'cloth', B, LEGS, .016)
    FB = ['hips', 'leg1L', 'leg1R']
    # áo choàng: thác nước, mép dưới gợn sóng có bọt, xòe lệch một bên
    def cape(p, off=0):
        y = np.clip((sy - .02 - p[..., 1]) / (sy - .06), 0, 1); a = np.arctan2(p[..., 0], -p[..., 2]); rx = .150 + .185 * y ** 1.25; rz = .112 + .205 * y ** 1.2; cx = .05 * y * y
        X = p[..., 0] - cx; q = np.sqrt((X / rx) ** 2 + (p[..., 2] / rz) ** 2) - 1; rip = .120 * y * np.sin(a * 7 + y * 2.2) + .03 * np.sin(a * 3)
        return (np.abs(q - rip) * np.minimum(rx, rz) * .72 - .011 - off)
    lim = 1.32; bot = lambda p: (.040 + .030 * np.sin(np.arctan2(p[..., 0], -p[..., 2]) * 7 + 2.4))
    cpf = I(cape, lambda p: np.maximum(np.maximum(p[..., 1] - sy + .012, bot(p) - p[..., 1]), (np.abs(np.arctan2(p[..., 0], -p[..., 2])) - lim) * .12), .012)
    P.add('cape', mesh(cpf, (-.42, -.02, -.40), (.46, sy + .02, .20), .0088, 4600, ao_dist=.06), '#1c87c9', 'gloss', B, ['spine'], .06)
    # vạt trước như một giọt nước, hai dải sóng sáng chạy ngang áo choàng
    wv = lambda y0, h: I(grow(cpf, .004), lambda p: np.abs(p[..., 1] - y0 - .022 * np.sin(np.arctan2(p[..., 0], -p[..., 2]) * 7 + 1.2)) - h, .005)
    P.gop('aqua', [(mesh(la((0, L + .03, .108), (0, L - .275, .170), (0, .15, 1), .070, .015, .30), (-.1, L - .30, .07), (.1, L + .06, .21), .0068, 900), FB, .09), (mesh(U(wv(.150, .020), wv(.245, .011), k=.002), (-.42, .08, -.42), (.46, .32, .20), .0088, 2600), ['spine'], .06)], '#7fdcf2', 'gloss', B)
    fm = []
    for a in np.linspace(-1.24, 1.24, 21): y = 1.0 - .02; rx, rz = .335, .317; rip = .120 * np.sin(a * 7 + 2.2) + .03 * np.sin(a * 3); q = 1 + rip; fm.append(sphere((.05 + rx * q * np.sin(a), .052 + .030 * np.sin(a * 7 + 2.4), -rz * q * np.cos(a)), .024 + .007 * np.sin(a * 11)))
    P.add('foam2', mesh(U(*fm, k=.016), (-.44, -.02, -.43), (.48, .14, .05), .0078, 2200), '#eefaff', 'cloth', B, ['spine'], .06)
    # cổ áo dựng: hai ngọn sóng bắn hai bên vai
    col = mirror(U(lock([(.045, sy - .025, -.055), (.19, sy - .005, -.075), (.275, sy - .095, -.03), (.345, sy + .045, -.015)], [.046, .056, .048, .034, .010]), lock([(.10, sy - .035, .02), (.19, sy - .035, .03), (.235, sy - .09, .045), (.285, sy - .015, .065)], [.036, .040, .030, .008]), lock([(.075, sy - .03, .03), (.10, sy - .035, .075), (.05, sy - .06, .105)], [.026, .028, .012]), k=.022))
    P.add('collar', mesh(U(col, torus((0, sy - .022, 0), .072, .024, 1, 1.05), k=.02), (-.38, sy - .16, -.18), (.38, sy + .10, .16), .0078, 2500), '#1c87c9', 'gloss', B, ['spine'], .03)
    # bạc: đai xoáy ốc, vòng tay, vòng chân
    el, wr = g['el'], g['wr']; x = .062 * w; spi = [cap(*[(.037 * (k / 40) * np.cos(k * .33), L + .035 + .037 * (k / 40) * np.sin(k * .33), .160 - .004 * (k / 40)) for k in (j, j + 1)], .0062) for j in range(2, 40)]
    P.gop('silver', [(mesh(U(hoop(L + .035, .142, .126, .023, 1.15), k=.004), (-.19, L - .03, -.17), (.19, L + .1, .17), .0068, 1300), ['hips', 'spine'], .03), (mesh(U(ell((0, L + .035, .146), (.050, .050, .015)), U(*spi, k=.003), k=.003), (-.07, L - .03, .11), (.07, L + .1, .18), .0042, 1100), ['hips', 'spine'], .03),
                     (mesh(mirror(U(*[torus(along(el, wr, t), .036, .0105, rot=(0, 0, 28)) for t in (.45, .70, .95)], k=.006)), (-.36, .3, -.08), (.36, sy, .1), .0062, 1300), ARMS, .018), (mesh(mirror(torus((x, .100, 0), .044, .013, 1.2)), (-.16, .06, -.08), (.16, .14, .08), .0062, 700), ['leg2L', 'leg2R'], .018)], '#d5e2ee', 'iron', B)
    P.meta.update(bones=B, eyes='thuy', cheek=.35); P.save()

# ---- MỊ NƯƠNG: công chúa thời Hùng Vương, nhanh nhẹn, sắn tay áo làm việc. Búi tóc cao cắm lông chim Lạc trắng, tóc dài sau lưng, khuyên tai vòng lớn, yếm và váy hồng sen, áo ngắn màu ngà
def minuong():
    P = Pack('minuong'); sk = '#ffcda6'; B, g = rig(.27, .285, .98, 1.02); sy, L, w = g['sy'], g['leg'], g['w']; hc = (0, sy + .222, .006)
    h = big_head(chin=.012); put_head(P, B, h, sk, hc); hr = '#2c1f26'
    hcap = U(ell((0, .016, -.008), (.284, .262, .262)), ell((0, -.07, -.10), (.25, .17, .165)), k=.06); hcap = D(hcap, ell((0, -.105, .30), (.215, .205, .235)), .02); hcap = D(hcap, ell((0, -.27, .15), (.28, .20, .20)), .03)
    fr = [lock([(-.045, .235, .13), (-.10, .175, .272), (-.205, .060, .215), (-.232, -.045, .150)], [.040, .046, .036, .010]), lock([(-.045, .235, .13), (.09, .185, .272), (.205, .070, .215), (.236, -.035, .150)], [.040, .050, .038, .010]), lock([(-.045, .235, .14), (-.045, .165, .285), (-.105, .085, .268)], [.034, .034, .008])]
    side = U(lock([(.236, .02, .06), (.272, -.10, .085), (.245, -.215, .10)], [.030, .026, .008]), lock([(-.236, .02, .06), (-.272, -.10, .085), (-.245, -.20, .10)], [.030, .026, .008]), k=.01)
    tail = U(lock([(-.05, .02, -.22), (-.08, -.16, -.30), (-.03, -.36, -.25), (-.07, -.53, -.27)], [.085, .088, .070, .014]), lock([(.06, .02, -.22), (.09, -.18, -.29), (.05, -.34, -.25), (.02, -.47, -.26)], [.085, .080, .060, .014]), lock([(.0, .0, -.22), (.0, -.18, -.31), (.02, -.36, -.27), (-.02, -.50, -.28)], [.08, .08, .06, .014]), k=.025)
    P.add('hair', mesh(U(hcap, *fr, side, tail, k=.022), (-.36, -.60, -.44), (.36, .36, .36), .009, 6600, ao_with=h, ao_dist=.06, ao_k=1.2, chim=h), hr, 'hair', bone='head', at=hc)
    # búi cao quấn khăn hồng, cắm ba lông chim Lạc
    bun = U(ell((0, .345, -.05), (.105, .098, .100)), lock([(-.07, .30, .03), (.02, .40, .055), (.095, .36, -.02)], [.040, .045, .030]), lock([(.07, .30, .02), (-.03, .455, -.03), (-.10, .37, -.07)], [.036, .042, .026]), k=.02)
    P.add('bun', mesh(bun, (-.16, .20, -.18), (.16, .50, .12), .0085, 1900), hr, 'hair', bone='head', at=hc)
    P.add('ties', mesh(U(torus((0, .262, -.045), .098, .026, 1.1), lock([(.02, .262, -.14), (.07, .22, -.24), (.10, .06, -.27)], [.020, .026, .016]), lock([(-.02, .262, -.14), (-.04, .20, -.25), (-.06, .04, -.29)], [.020, .026, .016]), k=.01), (-.2, .0, -.34), (.2, .32, .1), .0075, 1500), '#ee5d86', 'cloth', bone='head', at=hc)
    fe = [la((.05, .33, -.06), (.05 + dx, .33 + dy, -.10 + dz), (dx * -.3, .25, 1), .036, .012, .5) for dx, dy, dz in ((.105, .30, -.02), (.215, .235, -.04), (.285, .120, -.06))]
    P.add('feather', mesh(many(fe), (.0, .26, -.22), (.40, .68, .0), .0072, 1500), '#fffdf6', 'cloth', bone='head', at=hc)
    P.add('featip', mesh(I(grow(many(fe), .004), many([sphere((.05 + dx, .33 + dy, -.10 + dz), .050) for dx, dy, dz in ((.105, .30, -.02), (.215, .235, -.04), (.285, .120, -.06))]), .006), (.05, .36, -.24), (.42, .70, .0), .0066, 700), '#f0a92e', 'cloth', bone='head', at=hc)
    ear = mirror(torus((.276, -.128, .005), .044, .0105, rot=(90, 24, 0))); P.add('gold', mesh(U(ear, sun((0, .272, .058), .034, 6, .009, (-12, 0, 0)), k=.002), (-.36, -.2, -.08), (.36, .33, .12), .0056, 1500), '#f0b429', 'gold', bone='head', at=hc)
    # da
    tor = U(cone((0, L, 0), .092, .092, .20, .035), ell((0, sy - .07, 0), (.100, .06, .076)), cap((0, sy - .08, 0), (0, sy + .02, 0), .052), k=.04)
    P.gop('skin', [(arms(P, B, g, None), ARMS, .018), (feet_mesh(g, .92), ['leg2L', 'leg2R'], .018), (mesh(tor, (-.16, L - .04, -.13), (.16, sy + .06, .13), .008, 800, ao_dist=.06), ['hips', 'spine'], .03)], sk, 'skin', B)
    # yếm hồng sen
    yem = I(I(grow(tor, .008), half(2, .0), .01), lambda p: np.maximum(np.abs(p[..., 0]) * .9 + (p[..., 1] - (sy - .012)) * .75, L - .02 - p[..., 1]), .012)
    # váy dài xếp nếp
    y0 = .062; sk0 = U(cone((0, y0, 0), .176, .102, L + .055 - y0, .024), *[cap((.170 * np.cos(a), y0 + .012, .170 * np.sin(a)), (.106 * np.cos(a), L, .100 * np.sin(a)), .021, .004) for a in np.linspace(0, 2 * np.pi, 15, endpoint=False)], k=.02)
    P.gop('dress', [(mesh(sk0, (-.24, 0, -.24), (.24, L + .1, .24), .0085, 3400, ao_dist=.06), LEGS, .06), (mesh(yem, (-.15, L - .04, -.02), (.15, sy + .03, .14), .0065, 1000), ['hips', 'spine'], .03)], '#ee5d86', 'cloth', B)
    bandf = lambda lo, hi, gr: I(grow(sk0, gr), lambda p: np.maximum(lo - p[..., 1], p[..., 1] - hi), .006)
    P.add('hem', mesh(bandf(y0 + .006, y0 + .050, .005), (-.24, .02, -.24), (.24, .16, .24), .0075, 2200), '#7c2147', 'cloth', B, LEGS, .06)
    tri = many([la((.185 * np.sin(a), y0 + .050, .185 * np.cos(a)), (.166 * np.sin(a), y0 + .094, .166 * np.cos(a)), (np.sin(a), .3, np.cos(a)), .022, .010, .12) for a in np.linspace(0, 2 * np.pi, 22, endpoint=False)])
    # áo ngắn màu ngà, tay sắn tới khuỷu
    sh, el, wr = g['sh'], g['el'], g['wr']; ja = U(grow(tor, .017), mirror(cap(sh, along(sh, el, .72), .049, .052)), k=.03); ja = I(ja, lambda p: np.maximum(L + .055 - p[..., 1], p[..., 1] - sy + .006), .012); ja = D(ja, lambda p: np.maximum(np.abs(p[..., 0]) - .030 - np.maximum(p[..., 1] - L - .06, 0) * .16, .0 - p[..., 2]), .012)
    P.gop('jacket', [(mesh(ja, (-.32, L, -.14), (.32, sy + .05, .14), .0072, 2600, ao_dist=.05), ['spine', 'arm1L', 'arm1R', 'arm2L', 'arm2R'], .014), (mesh(mirror(torus(along(sh, el, .74), .046, .017, rot=(0, 0, 34))), (-.32, L, -.12), (.32, sy, .12), .0065, 900), ['arm1L', 'arm1R'], .014), (mesh(tri, (-.23, .08, -.23), (.23, .18, .23), .0062, 1500), LEGS, .06)], '#fff1da', 'cloth', B)
    # thắt lưng xanh ngọc, hai dải buông, khóa mặt trời
    P.add('sash', mesh(U(hoop(L + .050, .106, .096, .028, 1.2), lock([(.05, L + .04, .10), (.075, L - .03, .140), (.070, L - .13, .168)], [.018, .024, .018]), lock([(.045, L + .04, .10), (.035, L - .03, .142), (.030, L - .10, .160)], [.018, .024, .018]), k=.01), (-.18, L - .18, -.16), (.18, L + .11, .21), .0070, 2000), '#1fa57c', 'cloth', B, ['hips', 'spine'], .03)
    x = .062 * w; P.gop('trim', [(mesh(sun((.045, L + .050, .120), .030, 6, .008), (-.0, L, .08), (.1, L + .1, .16), .0045, 700), ['hips', 'spine'], .03), (mesh(mirror(torus(along(el, wr, .86), .036, .0085, rot=(0, 0, 28))), (-.3, .2, -.07), (.3, sy, .09), .0058, 700), ARMS, .018), (mesh(torus((0, sy - .022, 0), .064, .010, 1, 1.05, (12, 0, 0)), (-.1, sy - .06, -.1), (.1, sy + .02, .1), .0056, 500), ['spine'], .02)], '#f0b429', 'gold', B)
    P.meta.update(bones=B, eyes='nuong', cheek=.6); P.save()

if __name__ == '__main__':
    import time
    for n in (sys.argv[1:] or ['sontinh', 'thuytinh', 'minuong']): t = time.time(); globals()[n](); print(n, round(time.time() - t, 1), 's')
