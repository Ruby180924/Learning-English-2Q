import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from sdf import *; from pack import *
SK, SK2 = '#ffc79c', '#f6bd92'

def rig(leg=.20, tor=.27, w=1.0, arm=1.0):
    """khung xương: leg = cao hông, tor = dài thân. Tay thả chéo 35 độ"""
    hy, sy = leg, leg + tor; sh = (.088 * w, sy - .055, 0); el = (sh[0] + .058 * arm, sh[1] - .085 * arm, .0); wr = (el[0] + .045 * arm, el[1] - .082 * arm, .012)
    B = {'hips': ((0, hy, 0), (0, hy + .04, 0)), 'spine': ((0, hy + .08, 0), (0, sy - .04, 0)), 'head': ((0, sy, 0), (0, sy + .3, 0))}
    for s, k in ((1, 'L'), (-1, 'R')):
        f = lambda q: (q[0] * s, q[1], q[2])
        B['arm1' + k] = (f(sh), f(el)); B['arm2' + k] = (f(el), f(wr)); B['leg1' + k] = (f((.056 * w, leg - .01, 0)), f((.060 * w, leg * .52, 0))); B['leg2' + k] = (f((.060 * w, leg * .52, 0)), f((.062 * w, .03, 0.02)))
    return B, dict(leg=leg, tor=tor, w=w, sy=sy, sh=sh, el=el, wr=wr, hc=(0, sy + .225, .005))

ARMS = ['arm1L', 'arm2L', 'arm1R', 'arm2R']; LEGS = ['hips', 'leg1L', 'leg2L', 'leg1R', 'leg2R']; TOP = ['hips', 'spine', 'arm1L', 'arm1R', 'arm2L', 'arm2R']

def head_sdf(r=.262):
    k = r / .262
    base = U(ell((0, .012 * k, -.005), (.262 * k, .238 * k, .238 * k)), mirror(sphere((.098 * k, -.092 * k, .075 * k), .135 * k)), ell((0, -.13 * k, .06 * k), (.13 * k, .085 * k, .13 * k)), k=.09)
    ears = mirror(D(ell((.258 * k, -.035 * k, -.012), (.036 * k, .056 * k, .044 * k), (0, -14, 8)), ell((.281 * k, -.035 * k, .012), (.02 * k, .034 * k, .026 * k)), .012))
    return U(base, ears, k=.03)

def head(P, B, r=.262, col=SK, at=None):
    h = U(head_sdf(r), sphere((0, -.048 * r / .262, .233 * r / .262), .0165), k=.022)
    P.add('head', mesh(h, (-.33, -.3, -.3), (.33, .3, .32), .009, 5200, ao_dist=.07, ao_k=.7), col, 'skin', bone='head', at=at)
    # vỏ mặt để dán mắt, miệng: lưới lấy điểm trên mặt đầu
    P.meta.setdefault('face', {})['r'] = r
    return h

def facepatch(h, cx, cy, w, hh, nx=26, ny=20, off=.0022):
    X, Y = np.meshgrid(np.linspace(-1, 1, nx), np.linspace(1, -1, ny)); p = np.stack([cx + X * w / 2, cy + Y * hh / 2, np.full_like(X, .42)], -1).reshape(-1, 3)
    for _ in range(60): p[:, 2] = np.maximum(p[:, 2] - np.minimum(h(p), .04) * .8, .02)
    for _ in range(6): p -= grad(h, p) * h(p)[:, None]
    n = grad(h, p); v = p + n * off; f = []
    for j in range(ny - 1):
        for i in range(nx - 1): a = j * nx + i; f += [[a, a + nx, a + 1], [a + 1, a + nx, a + nx + 1]]
    uv = np.stack([(X.ravel() + 1) / 2, (Y.ravel() + 1) / 2], -1)
    return dict(v=v, n=n, f=np.array(f), ao=np.ones(len(v))), uv

def add_face(P, h, at):
    k = P.meta['face']['r'] / .262
    for key, cx, cy, w, hh in (('eyes', 0, -.018 * k, .345 * k, .21 * k), ('mouth', 0, -.112 * k, .16 * k, .10 * k)):
        m, uv = facepatch(h, cx, cy, w, hh); P.add(key, m, '#ffffff', key, bone='head', at=at); P.parts[key]['uv'] = P._put(np.round(uv * 65535).astype(np.uint16))

def arms(P, B, g, col=SK, long=1.0, th=1.0):
    """th: tay to bao nhiêu lần (Sơn Tinh 1.35)"""
    sh, el, wr = g['sh'], g['el'], g['wr']; hand = (wr[0] + .018 * th, wr[1] - .032 * th, wr[2] + .004); q = th
    f = mirror(U(cap(sh, el, .036 * q, .034 * q), cap(el, wr, .034 * q, .031 * q), ell(hand, (.036 * q, .041 * q, .033 * q), (0, 0, 28)), cap((hand[0] - .012 * q, hand[1] + .008 * q, hand[2] + .02 * q), (hand[0] - .018 * q, hand[1] - .014 * q, hand[2] + .045 * q), .0145 * q, .0135 * q), k=.018))
    m = mesh(f, (-.36 - .1 * (q > 1), .0, -.1), (.36 + .1 * (q > 1), g['sy'] + .03, .12), .0065, 2600); P.meta['hand'] = [round(x, 4) for x in hand]
    if col is None: return m
    P.add('arms', m, col, 'skin', B, ARMS)

def legs(P, B, g, col=SK, y0=.045):
    w, L = g['w'], g['leg']; P.add('legs', mesh(mirror(cap((.057 * w, L * .8, 0), (.062 * w, y0, 0), .040, .035)), (-.2, 0, -.1), (.2, L + .02, .1), .0065, 900), col, 'skin', B, LEGS)

def shoes(P, B, g, col, sole='#fffdf6', strap=None):
    x = .064 * g['w']; b = mirror(U(ell((x, .038, .022), (.047, .034, .073), (0, 8, 0)), cap((x, .05, -.012), (x, .078, -.012), .040, .037), k=.02))
    P.add('shoes', mesh(I(b, half(1, .018), .008), (-.2, 0, -.1), (.2, .14, .14), .0065, 1700), col, 'clay', B, ['leg2L', 'leg2R'])
    P.add('soles', mesh(I(grow(b, .006), lambda p: p[..., 1] - .024, .008), (-.2, -.02, -.1), (.2, .05, .14), .0065, 900), sole, 'clay', B, ['leg2L', 'leg2R'])

def shirt(P, B, g, col, r0=.128, r1=.082, y0=None, sleeve=.75, sr=.05, key='shirt', flat=.84, long=False, k=.035, tris=3000, mat='cloth', sig=.014):
    sy, sh, el, wr = g['sy'], g['sh'], g['el'], g['wr']; y0 = g['leg'] - .005 if y0 is None else y0
    t = lambda p: cone((0, y0, 0), r0, r1, sy - .02 - y0, .03)(np.stack([p[..., 0], p[..., 1], p[..., 2] / flat], -1)) * .92
    a = tuple(sh[i] + (el[i] - sh[i]) * sleeve for i in range(3)); s = [cap(sh, el if long else a, sr, sr * 1.02)] + ([cap(el, tuple(el[i] + (wr[i] - el[i]) * .72 for i in range(3)), sr * 1.02, sr * 1.06)] if long else [])
    f = U(t, ell((0, sy - .06, 0), (.10 * g['w'], .05, .075)), mirror(U(*s, k=.02) if len(s) > 1 else s[0]), k=k); f = I(f, half(1, y0), .012)
    P.add(key, mesh(f, (-.36, .0, -.24), (.36, sy + .06, .24), .0075, tris, ao_dist=.06), col, mat, B, TOP, sig); return f

def shorts(P, B, g, col, y=.115, r=.064, key='shorts'):
    w, L = g['w'], g['leg']; f = U(ell((0, L + .015, 0), (.112 * w, .055, .092)), mirror(cap((.056 * w, L, 0), (.062 * w, y, 0), r * .95, r)), k=.022); f = I(f, half(1, y - .012), .01)
    P.add(key, mesh(f, (-.24, 0, -.2), (.24, L + .1, .2), .0072, 2000, ao_dist=.05), col, 'cloth', B, LEGS, .014)

def hair_cap(r=.262, t=.026, face=(0, -.085, .30), fr=(.235, .185, .22), back=-.13):
    k = r / .262; b = ell((0, .016 * k, -.008), ((.262 + t) * k, (.24 + t) * k, (.24 + t) * k)); b = D(b, ell(tuple(x * k for x in face), tuple(x * k for x in fr)), .02)
    return I(b, lambda p: (back * k - p[..., 1]) - .55 * p[..., 2], .03)

def quan():
    P = Pack('quan'); B, g = rig(); hc = g['hc']; h = head(P, B, at=hc); add_face(P, h, hc)
    H = U(hair_cap(), lock([(-.02, .235, .08), (-.13, .20, .23), (-.20, .055, .215)], [.05, .052, .012]), lock([(.0, .245, .08), (-.045, .20, .27), (-.085, .075, .268)], [.05, .05, .012]),
          lock([(.02, .245, .08), (.05, .205, .275), (.02, .085, .272)], [.05, .05, .012]), lock([(.04, .24, .08), (.15, .20, .24), (.135, .065, .25)], [.05, .054, .012]), lock([(.06, .22, .05), (.23, .16, .17), (.225, .02, .175)], [.05, .05, .012]),
          mirror(lock([(.235, .08, .06), (.275, -.02, .08), (.252, -.095, .075)], [.04, .032, .010])),
          lock([(0, .25, -.03), (.02, .34, -.05), (.085, .345, -.01)], [.045, .03, .006]), lock([(-.02, .25, -.05), (-.05, .325, -.09), (-.10, .315, -.07)], [.045, .028, .006]),
          mirror(lock([(.12, -.02, -.2), (.13, -.12, -.20), (.10, -.185, -.165)], [.05, .04, .010])), lock([(0, -.02, -.22), (0, -.13, -.225), (0, -.2, -.175)], [.055, .045, .010]), k=.022)
    P.add('hair', mesh(H, (-.36, -.3, -.34), (.36, .42, .36), .0085, 7000, ao_with=head_sdf(), ao_dist=.06, ao_k=1.2), '#3a2a2c', 'hair', bone='head', at=hc)
    legs(P, B, g); arms(P, B, g); shoes(P, B, g, '#ffffff', '#e5493a'); shorts(P, B, g, '#2f4d8f')
    s = shirt(P, B, g, '#ffbf2f'); sy = g['sy']
    P.add('collar', mesh(torus((0, sy - .018, 0), .058, .017, 1, 1.05), (-.1, sy - .06, -.1), (.1, sy + .03, .1), .006, 700), '#f08a1d', 'cloth', B, ['spine'])
    # ba lô
    bag = U(box((0, .335, -.128), (.088, .098, .052), .04), box((0, .305, -.185), (.06, .045, .02), .018), k=.012); P.add('bag', mesh(bag, (-.13, .2, -.24), (.13, .47, -.04), .0072, 1500), '#1f9d8c', 'cloth', B, ['spine'])
    st = mirror(I(grow(s, .008), box((.064, .36, .0), (.016, .2, .2), .008), .006)); P.add('straps', mesh(st, (-.12, .22, -.14), (.12, .47, .14), .006, 1100), '#157a6d', 'cloth', B, ['spine'])
    P.meta.update(bones=B); P.save()

def queenie():
    P = Pack('queenie'); B, g = rig(); hc = g['hc']; h = head(P, B, at=hc); add_face(P, h, hc)
    bang = [lock([(x * .3, .24, .09), (x * .9, .21, .275), (x * 1.12, .072 - abs(x) * .12, .272 - abs(x) * .33)], [.05, .05, .02]) for x in (-.17, -.10, -.032, .032, .10, .17)]
    H = U(hair_cap(t=.028, back=-.16), *bang, mirror(lock([(.225, .10, .10), (.285, -.04, .115), (.248, -.175, .105)], [.045, .046, .016])),
          mirror(lock([(.15, .0, -.18), (.20, -.13, -.15), (.15, -.215, -.10)], [.07, .06, .02])), lock([(0, .0, -.21), (0, -.14, -.21), (0, -.225, -.15)], [.08, .065, .02]), k=.024)
    P.add('hair', mesh(H, (-.36, -.32, -.34), (.36, .36, .36), .0085, 6500, ao_with=head_sdf(), ao_dist=.06, ao_k=1.2), '#5a3324', 'hair', bone='head', at=hc)
    bun = mirror(U(sphere((.175, .262, -.03), .088), torus((.175, .262, -.03), .062, .036, rot=(20, 0, -35)), k=.012)); P.add('buns', mesh(bun, (-.32, .12, -.16), (.32, .4, .1), .0085, 2400, ao_with=H), '#5a3324', 'hair', bone='head', at=hc)
    bow = mirror(U(torus((.135, .205, .005), .058, .018, rot=(12, 0, -35)), k=.01)); P.add('ties', mesh(bow, (-.25, .1, -.1), (.25, .3, .12), .0075, 1300, ao_with=H), '#ff5a6e', 'cloth', bone='head', at=hc)
    legs(P, B, g); arms(P, B, g); shoes(P, B, g, '#ff5a6e', '#ffffff')
    shirt(P, B, g, '#ffffff', r0=.105, r1=.08, y0=.24, sleeve=.62, sr=.052)
    # váy yếm
    sy = g['sy']; dress = U(cone((0, .125, 0), .175, .092, .2, .022), I(ell((0, .34, 0), (.103, .1, .092)), lambda p: p[..., 1] - .395, .012), k=.03); dress = U(dress, *[cap((.165 * np.cos(a), .135, .165 * np.sin(a)), (.09 * np.cos(a), .30, .085 * np.sin(a)), .018, .004) for a in np.linspace(0, 2 * np.pi, 12, endpoint=False)], k=.02)
    P.add('dress', mesh(dress, (-.22, .09, -.22), (.22, .45, .22), .0078, 3600, ao_dist=.06), '#2aa7c9', 'cloth', B, ['hips', 'spine', 'leg1L', 'leg1R'], .05)
    st = mirror(cap((.055, .39, .078), (.062, .425, .0), .012)); st = U(st, mirror(cap((.062, .425, 0), (.05, .385, -.08), .012)), k=.01); P.add('straps', mesh(st, (-.1, .34, -.12), (.1, .47, .12), .006, 700), '#2aa7c9', 'cloth', B, ['spine'])
    P.add('buttons', mesh(mirror(ell((.055, .383, .087), (.013, .013, .007))), (-.1, .35, .06), (.1, .42, .11), .004, 400), '#ffd23f', 'gloss', B, ['spine'])
    P.meta.update(bones=B); P.save()

def giongkid():
    P = Pack('giongkid'); B, g = rig(.15, .22, .92, .82); hc = (0, g['sy'] + .218, .005); h = head(P, B, at=hc); add_face(P, h, hc)
    cap0 = I(ell((0, .016, -.008), (.268, .246, .246)), lambda p: (.05 - p[..., 1]) + 1.15 * np.maximum(p[..., 2] - .02, 0) * .9, .03)
    P.add('fuzz', mesh(cap0, (-.32, -.05, -.3), (.32, .3, .3), .0095, 1800), '#8a6a5c', 'cloth', bone='head', at=hc)
    top = U(lock([(0, .22, .09), (.0, .335, .12), (.055, .31, .19)], [.05, .042, .008]), lock([(0, .22, .09), (-.03, .33, .10), (-.075, .30, .16)], [.045, .035, .008]), lock([(0, .23, .07), (.01, .34, .04), (.02, .36, .0)], [.045, .035, .008]), mirror(lock([(.225, .115, -.02), (.315, .13, -.02), (.335, .055, .0)], [.042, .034, .008])), k=.02)
    P.add('hair', mesh(top, (-.4, -.02, -.12), (.4, .42, .26), .0085, 3000, ao_with=head_sdf()), '#2f2325', 'hair', bone='head', at=hc)
    P.add('ties', mesh(U(torus((0, .262, .10), .043, .017, rot=(18, 0, 0)), mirror(torus((.262, .125, -.02), .036, .015, rot=(0, 0, -78))), k=.005), (-.4, .0, -.1), (.4, .34, .2), .0065, 1500), '#e5383b', 'cloth', bone='head', at=hc)
    legs(P, B, g, y0=.03); arms(P, B, g)
    x = .062 * g['w']; P.add('feet', mesh(mirror(U(ell((x, .026, .022), (.040, .028, .058)), cap((x, .03, 0), (x, .06, 0), .034), k=.02)), (-.16, -.01, -.08), (.16, .1, .1), .006, 1100), SK, 'skin', B, ['leg2L', 'leg2R'])
    sy = g['sy']; bod = lambda k0: U(ell((0, .235, .004), (.118 + k0, .125 + k0, .102 + k0)), ell((0, sy - .06, 0), (.085 + k0, .05 + k0, .07 + k0)), k=.05)
    P.add('body', mesh(bod(0), (-.2, .08, -.16), (.2, .42, .16), .0075, 1600), SK, 'skin', B, ['hips', 'spine'], .03)
    shorts(P, B, g, '#8a5a34', .085, .066)
    bib = I(I(bod(.009), half(2, .0), .01), lambda p: np.maximum(np.maximum(np.abs(p[..., 0]) * .92 + (p[..., 1] - (sy - .035)) * .8, (.155 - p[..., 1]) + np.abs(p[..., 0]) * .55), np.abs(p[..., 0]) - .115), .012)
    P.add('bib', mesh(bib, (-.2, .1, -.02), (.2, .42, .18), .0062, 1800), '#e5383b', 'cloth', B, ['hips', 'spine'], .03)
    star = [ell((.0, .262, .114), (.030, .030, .007))]; P.add('knot', mesh(U(*star), (-.05, .2, .08), (.05, .31, .14), .004, 400), '#ffd23f', 'cloth', B, ['spine'])
    P.meta.update(bones=B); P.save()

def giong():
    P = Pack('giong'); B, g = rig(.34, .37, 1.34, 1.25); sy = g['sy']; hc = (0, sy + .222, .008); h = head(P, B, at=hc); add_face(P, h, hc)
    H = U(hair_cap(t=.022, back=-.12, face=(0, -.075, .31), fr=(.225, .205, .235)), mirror(lock([(.232, .06, .05), (.262, -.04, .07), (.243, -.115, .06)], [.036, .03, .01])), lock([(.0, .235, .10), (.06, .235, .25), (.105, .135, .262)], [.04, .038, .010]), lock([(.0, .235, .10), (-.03, .24, .26), (-.06, .15, .275)], [.04, .036, .010]), sphere((0, .305, -.02), .072), lock([(0, .34, -.03), (.04, .42, -.05), (.11, .39, -.10)], [.05, .035, .008]), lock([(0, .34, -.03), (-.03, .43, -.06), (-.09, .42, -.12)], [.045, .03, .008]), k=.02)
    P.add('hair', mesh(H, (-.36, -.3, -.34), (.36, .5, .36), .0088, 6500, ao_with=head_sdf(), ao_dist=.06, ao_k=1.2), '#2f2325', 'hair', bone='head', at=hc)
    band = I(grow(ell((0, .012, -.005), (.262, .238, .238)), .034), lambda p: np.abs(p[..., 1] - .118 - p[..., 2] * .10) - .021, .012); tails = U(lock([(.02, .10, -.262), (.09, .06, -.36), (.12, -.08, -.38)], [.022, .026, .016]), lock([(-.02, .10, -.262), (-.05, .02, -.35), (-.03, -.12, -.36)], [.022, .026, .016]), k=.01)
    P.add('ties', mesh(U(band, tails, torus((0, .262, -.02), .052, .02), k=.01), (-.33, -.2, -.44), (.33, .33, .33), .0085, 4200), '#e5383b', 'cloth', bone='head', at=hc)
    arms(P, B, g); w = g['w']; L = g['leg']
    # giáp ngực, vai, tấm hông
    ch = U(cone((0, L + .02, 0), .150, .118, .27, .035), ell((0, sy - .085, .01), (.155, .085, .118)), k=.05); ch = lambda p, c=ch: c(np.stack([p[..., 0], p[..., 1], p[..., 2] / .86], -1)) * .93
    rid = [torus((0, y, 0), r, .011, 1, 1.12, (0, 0, 0)) for y, r in ((L + .055, .130), (L + .115, .126), (L + .175, .124))]
    P.add('armor', mesh(U(ch, *rid, k=.012), (-.26, L - .02, -.2), (.26, sy + .03, .2), .0085, 4200, ao_dist=.05), '#8f9bb0', 'iron', B, ['hips', 'spine'], .04)
    sh = g['sh']; pad = mirror(I(U(ell((sh[0] + .02, sh[1] + .006, 0), (.088, .078, .088), (0, 0, -24)), torus((sh[0] + .035, sh[1] - .022, 0), .072, .013, rot=(0, 0, -24)), k=.01), lambda p: (sh[1] - .048 - p[..., 1]) + (p[..., 0] - sh[0]) * -.45, .012))
    P.add('pads', mesh(pad, (-.32, sy - .22, -.14), (.32, sy + .08, .14), .0078, 3000), '#a9b4c6', 'iron', B, ['arm1L', 'arm1R', 'spine'], .03)
    plates = [cap((.128 * w * .82 * np.sin(a), L + .015, .112 * np.cos(a)), (.158 * w * .82 * np.sin(a), L - .115, .140 * np.cos(a)), .038, .034) for a in np.linspace(0, 2 * np.pi, 11, endpoint=False)]
    P.add('skirt', mesh(U(*plates, torus((0, L + .018, 0), .125, .026, 1, 1.12), k=.006), (-.26, L - .18, -.24), (.26, L + .07, .24), .0085, 4200), '#8f9bb0', 'iron', B, LEGS, .05)
    P.add('belt', mesh(U(torus((0, L + .03, 0), .134, .021, 1, 1.12), ell((0, L + .03, .145), (.036, .036, .016)), k=.008), (-.24, L - .03, -.2), (.24, L + .09, .2), .0072, 1800), '#e0a526', 'gold', B, ['hips', 'spine'])
    shirt(P, B, g, '#c78a4e', r0=.138, r1=.078, y0=L - .03, sleeve=.35, sr=.047, tris=2200)
    P.add('under', mesh(mirror(cap((.056 * w, L * .92, 0), (.062 * w, .12, 0), .066, .056)), (-.24, .03, -.12), (.24, L + .05, .12), .0085, 1500), '#7c2f2a', 'cloth', B, LEGS)
    x = .064 * w; bt = mirror(U(ell((x, .048, .03), (.060, .046, .092), (0, 8, 0)), cap((x, .06, -.01), (x, .165, -.01), .056, .062), torus((x, .172, -.01), .055, .016), k=.018)); P.add('boots', mesh(I(bt, half(1, .004), .008), (-.24, -.02, -.12), (.24, .24, .18), .008, 3000), '#8f9bb0', 'iron', B, ['leg2L', 'leg2R'])
    el, wr = g['el'], g['wr']; br = mirror(U(cap(tuple(el[i] * .75 + wr[i] * .25 for i in range(3)), wr, .046, .043), torus(wr, .037, .012, rot=(0, 0, 28)), k=.01)); P.add('bracers', mesh(br, (-.42, .2, -.1), (.42, sy, .12), .0072, 1800), '#a9b4c6', 'iron', B, ARMS)
    P.add('scarf', mesh(U(torus((0, sy - .012, .0), .085, .034, 1, 1.12, (8, 0, 0)), lock([(.03, sy - .02, -.09), (.10, sy - .10, -.20), (.06, sy - .30, -.22)], [.03, .05, .036]), lock([(-.03, sy - .02, -.09), (-.06, sy - .14, -.19), (-.10, sy - .36, -.20)], [.03, .05, .036]), k=.02), (-.24, sy - .42, -.3), (.24, sy + .06, .18), .0085, 2600), '#e5383b', 'cloth', B, ['spine'])
    P.meta.update(bones=B); P.save()

def adult(name, top='#8a5a34', bottom='#4a3428', hair='bun', skirt=False, long=True, headwear=None, hw='#8a5a34', sash='#c98f3a', eyes='boy', shoe=None, w=1.05, leg=.26, tor=.30, beard=False, hairc='#33262a', sk=SK, robe=False):
    P = Pack(name); B, g = rig(leg, tor, w, 1.08); sy = g['sy']; hc = (0, sy + .222, .006); h = head(P, B, at=hc, col=sk); add_face(P, h, hc)
    if hair == 'bun': H = U(hair_cap(t=.02, back=-.15, face=(0, -.075, .31), fr=(.225, .20, .235)), sphere((0, -.05, -.275), .085), mirror(lock([(.0, .245, .10), (.13, .22, .22), (.225, .03, .165)], [.035, .042, .012])), k=.02)
    elif hair == 'short': H = U(hair_cap(t=.02, back=-.10, face=(0, -.07, .31), fr=(.23, .195, .235)), mirror(lock([(.235, .06, .05), (.262, -.03, .07), (.243, -.09, .06)], [.034, .028, .01])), *([] if headwear else [lock([(-.03, .24, .10), (.05, .235, .25), (.13, .13, .25)], [.04, .038, .01])]), *([] if headwear == 'non' else [sphere((0, .275, -.03), .06)]), k=.02)
    P.add('hair', mesh(H, (-.36, -.3, -.4), (.36, .4, .36), .009, 4600, ao_with=head_sdf(), ao_dist=.06, ao_k=1.2), hairc, 'hair', bone='head', at=hc)
    if beard: P.add('beard', mesh(U(mirror(lock([(.20, -.10, .10), (.15, -.20, .19), (.02, -.235, .235)], [.022, .034, .034])), lock([(0, -.17, .225), (0, -.27, .245), (0, -.36, .20)], [.045, .04, .008]), mirror(lock([(.012, -.078, .262), (.05, -.082, .262), (.088, -.118, .235)], [.012, .013, .005])), k=.016), (-.28, -.4, .0), (.28, 0, .32), .008, 2200), hairc, 'hair', bone='head', at=hc)
    if headwear == 'wrap':   # khăn vấn
        f = U(torus((0, .125, -.01), .235, .046, 1.0, 1.05, (-14, 0, 0)), *[cap((.245 * 1.05 * np.sin(a), .125 + .06 * np.cos(a), .235 * np.cos(a)), (.245 * 1.05 * np.sin(a + .35), .145 + .06 * np.cos(a + .35), .235 * np.cos(a + .35)), .035, .042) for a in np.linspace(0, 2 * np.pi, 11, endpoint=False)], k=.02); P.add('wrap', mesh(f, (-.36, -.0, -.33), (.36, .28, .33), .009, 3600), hw, 'cloth', bone='head', at=hc)
    if headwear == 'band':
        f = U(I(grow(ell((0, .012, -.005), (.262, .238, .238)), .032), lambda p: np.abs(p[..., 1] - .115 - p[..., 2] * .1) - .026, .012), mirror(lock([(.02, .165, .245), (.06, .235, .30), (.115, .245, .27)], [.022, .026, .01])), k=.012); P.add('wrap', mesh(f, (-.33, .02, -.33), (.33, .3, .36), .0085, 3200), hw, 'cloth', bone='head', at=hc)
    if headwear == 'non':    # nón lá
        co = lambda p: np.abs(cone((0, .10, -.01), .40, .02, .27, .012)(p) + .004) - .006; f = I(co, half(1, .108), .004); P.add('non', mesh(cone((0, .105, -.01), .40, .012, .26, .010), (-.42, .08, -.43), (.42, .39, .41), .011, 2600, ao_with=head_sdf()), '#f1d798', 'cloth', bone='head', at=hc); P.add('nonrim', mesh(U(*[torus((0, y, -.01), r, .0065) for y, r in ((.112, .392), (.175, .296), (.235, .203), (.295, .110))], k=.002), (-.42, .08, -.43), (.42, .33, .41), .0085, 4200), '#cfa65a', 'cloth', bone='head', at=hc)
    if headwear == 'crown':  # mũ lông chim thời Hùng Vương
        f = U(torus((0, .125, -.01), .252, .032, 1.3, 1.05, (-12, 0, 0)), k=.01); P.add('wrap', mesh(f, (-.36, -.0, -.33), (.36, .28, .33), .0085, 2400), '#e0a526', 'gold', bone='head', at=hc)
        fe = [ell((.205 * np.sin(a) * 1.05, .30 + .06 * np.cos(a), .185 * np.cos(a) - .02), (.042, .15 + .03 * np.cos(a), .014), (np.degrees(.28 * np.cos(a)), np.degrees(a), -np.degrees(.34 * np.sin(a)))) for a in np.linspace(-1.9, 1.9, 9)]
        P.add('feather', mesh(U(*fe[::2], k=.004), (-.42, .1, -.3), (.42, .56, .34), .0088, 3600), '#e5383b', 'cloth', bone='head', at=hc); P.add('feather2', mesh(U(*fe[1::2], k=.004), (-.42, .1, -.3), (.42, .56, .34), .0088, 3000), '#1f9d8c', 'cloth', bone='head', at=hc); P.add('gem', mesh(ell((0, .175, .258), (.03, .034, .016)), (-.06, .12, .2), (.06, .23, .3), .005, 500), '#e5383b', 'gloss', bone='head', at=hc)
    arms(P, B, g, sk); x = .062 * w; L = leg
    if shoe: shoes(P, B, g, shoe, '#5a3b26')
    else: P.add('feet', mesh(mirror(U(ell((x, .028, .024), (.042, .030, .066)), cap((x, .03, 0), (x, .10, 0), .036), k=.02)), (-.18, -.01, -.08), (.18, .16, .12), .0065, 1200), sk, 'skin', B, ['leg2L', 'leg2R'])
    if skirt or robe:
        y0 = .055 if robe else .09; d = U(cone((0, y0, 0), .178, .108, L + .05 - y0, .025), *[cap((.168 * np.cos(a), y0 + .012, .168 * np.sin(a)), (.115 * np.cos(a), L - .01, .108 * np.sin(a)), .02, .004) for a in np.linspace(0, 2 * np.pi, 14, endpoint=False)], k=.02)
        P.add('skirt', mesh(d, (-.24, 0, -.24), (.24, L + .1, .24), .0085, 3600, ao_dist=.06), bottom, 'cloth', B, LEGS, .06)
    else: shorts(P, B, g, bottom, .085, .060, 'trousers')
    if not (skirt or robe): legs(P, B, g, sk)
    shirt(P, B, g, top, r0=.142, r1=.086, y0=L - .035, long=long, sr=.050, sleeve=.35 if not long else .75)
    P.add('sash', mesh(U(torus((0, L + .045, 0), .122, .021, 1.15, 1.08), lock([(.05, L + .04, .118), (.065, L - .02, .150), (.06, L - .10, .155)], [.018, .022, .017]), lock([(.045, L + .04, .118), (.03, L - .02, .150), (.02, L - .075, .150)], [.018, .022, .017]), k=.01), (-.2, L - .15, -.18), (.2, L + .1, .2), .0072, 2200), sash, 'cloth', B, ['hips', 'spine'], .03)
    P.meta.update(bones=B, eyes=eyes); P.save()

def mother(): adult('mother', top='#a8683a', bottom='#3b2c33', hair='bun', skirt=True, headwear='wrap', hw='#5c3b2a', sash='#2f9e78', eyes='girl')
def farmer(): adult('farmer', top='#6f8f4a', bottom='#5b4030', hair='short', long=False, headwear='non', sash='#8a5a34')
def smith(): adult('smith', top='#8b4a3a', bottom='#4a3a3a', hair='short', long=False, headwear='band', hw='#d9622b', sash='#3a2d2a', w=1.18, beard=True)
def envoy(): adult('envoy', top='#3a56a8', bottom='#2a2f55', hair='short', long=True, headwear='band', hw='#ffbf2f', sash='#ffbf2f', shoe='#3a2d2a')
def king(): adult('king', top='#e8a317', bottom='#b8322c', hair='short', long=True, robe=True, headwear='crown', sash='#e5383b', shoe='#8b2a24', beard=True, w=1.12)

def foe():
    P = Pack('foe'); B, g = rig(.20, .26, 1.08, 1.0); sy = g['sy']; hc = (0, sy + .222, .006); h = head(P, B, at=hc, col='#e8c3a6'); add_face(P, h, hc)
    hm = U(D(ell((0, .03, -.008), (.292, .272, .272)), U(ell((0, -.10, .28), (.215, .20, .22)), lambda p: p[..., 1] + .16, k=.02), .015), torus((0, .055, -.005), .272, .021, 1, 1.06, (8, 0, 0)), cone((0, .27, -.01), .05, .008, .16, .008), k=.012)
    P.add('hair', mesh(hm, (-.36, -.2, -.33), (.36, .46, .33), .0088, 5200, ao_with=head_sdf()), '#6b5b86', 'iron', bone='head', at=hc); P.add('plume', mesh(U(lock([(0, .40, -.02), (.0, .50, -.12), (.03, .38, -.25)], [.03, .05, .012]), lock([(0, .40, -.02), (.03, .48, -.10), (-.05, .36, -.22)], [.03, .045, .012]), k=.015), (-.16, .3, -.32), (.16, .58, .06), .008, 1300), '#c23a4b', 'cloth', bone='head', at=hc)
    arms(P, B, g, '#e8c3a6'); legs(P, B, g, '#e8c3a6'); shoes(P, B, g, '#4a3c5c', '#2f2540'); shorts(P, B, g, '#4a3c5c', .10, .066)
    shirt(P, B, g, '#5b4a78', r0=.15, r1=.09, y0=.16, long=True); L = g['leg']
    ch = I(U(ell((0, sy - .12, .008), (.132, .125, .112)), k=.02), half(1, L + .03), .015); P.add('armor', mesh(ch, (-.2, L - .02, -.16), (.2, sy + .05, .16), .008, 1800), '#8d7cab', 'iron', B, ['hips', 'spine'], .03)
    P.meta.update(bones=B, eyes='foe', cheek=.15); P.save()

def quy():
    P = Pack('quy'); B, g = rig(.135, .22, 1.22, 1.02); sy = g['sy']; hc = (0, sy + .205, .02); r = .255
    hd = U(head_sdf_t(r), k=.02); h = hd; G1 = '#ffc53a'
    P.meta['face'] = dict(r=r); P.add('head', mesh(h, (-.33, -.3, -.3), (.33, .3, .34), .009, 4800, ao_dist=.07, ao_k=.7), G1, 'skin', bone='head', at=hc); add_face(P, h, hc)
    P.add('spots', mesh(I(grow(h, .003), U(sphere((0, .245, .02), .062), mirror(sphere((.12, .215, -.02), .048)), mirror(sphere((.06, .235, -.115), .045)), mirror(sphere((.185, .14, -.10), .042)), k=.004), .006), (-.3, .05, -.25), (.3, .3, .2), .0068, 2400), '#ff9f1c', 'skin', bone='head', at=hc)
    w = g['w']; x = .07 * w
    P.add('feet', mesh(mirror(U(ell((x, .034, .022), (.052, .036, .070)), cap((x, .04, 0), (x * .9, .13, 0), .046, .05), k=.02)), (-.2, -.01, -.1), (.2, .2, .13), .007, 1500), G1, 'skin', B, LEGS); arms(P, B, g, G1)
    P.add('body', mesh(U(ell((0, .235, .0), (.142, .142, .118)), k=.02), (-.2, .07, -.16), (.2, .42, .16), .008, 1600), '#fff0c2', 'skin', B, ['hips', 'spine'], .04)
    # mai rùa = trống đồng
    sc = (0, .275, -.115); dome = I(ell((sc[0], sc[1], sc[2] + .02), (.255, .255, .125)), lambda p: p[..., 2] - (sc[2] + .035), .03); P.add('shell', mesh(U(dome, torus((0, sc[1], sc[2] + .02), .236, .032, rot=(90, 0, 0)), k=.02), (-.32, -.05, -.28), (.32, .6, .0), .0085, 4200), '#2f9e86', 'gloss', B, ['spine'])
    P.add('rim', mesh(U(torus((0, sc[1], sc[2] + .038), .240, .021, rot=(90, 0, 0)), *[sphere((.262 * np.cos(a), sc[1] + .262 * np.sin(a), sc[2] + .03), .021) for a in np.linspace(0, 2 * np.pi, 14, endpoint=False)], k=.01), (-.32, -.05, -.17), (.32, .6, .02), .0078, 4200), '#d8912a', 'bronze', B, ['spine'])
    P.add('tail', mesh(lock([(0, .13, -.12), (0, .10, -.19), (0, .13, -.24)], [.035, .026, .008]), (-.06, .04, -.27), (.06, .2, -.07), .006, 500), G1, 'skin', B, ['hips'])
    P.meta.update(bones=B, eyes='gold', cheek=.6, drum=[0, sc[1], sc[2] - .108, .185]); P.save()
def hush():
    P = Pack('hush'); B, g = rig(.1, .1, 1, 1); hc = (0, g['sy'] + .1, 0)
    b = U(ell((0, .02, 0), (.27, .23, .21)), *[sphere(c, r) for *c, r in ((.20, -.10, .02, .15), (-.20, -.10, .02, .15), (.0, -.16, .03, .16), (.15, .17, -.02, .14), (-.14, .19, -.02, .15), (.29, .04, -.03, .11), (-.29, .05, -.03, .11), (.02, .25, -.03, .12))], k=.07); b = U(b, lock([(.05, -.24, 0), (.16, -.36, .0), (.32, -.34, .0)], [.10, .07, .01]), k=.08); P.meta['face'] = dict(r=.262)
    P.add('head', mesh(b, (-.5, -.5, -.3), (.5, .5, .35), .012, 5200, ao_dist=.09), '#8f8aa6', 'cloth', bone='head', at=hc); add_face(P, b, hc); P.meta.update(bones=B, eyes='foe', cheek=0); P.save()
def head_sdf_t(r=.255):
    k = r / .262; return U(ell((0, .015 * k, -.01), (.268 * k, .238 * k, .235 * k)), mirror(sphere((.095 * k, -.075 * k, .10 * k), .138 * k)), ell((0, -.09 * k, .13 * k), (.13 * k, .085 * k, .13 * k)), mirror(sphere((.022 * k, -.045 * k, .247 * k), .010 * k)), k=.09)


if __name__ == '__main__':
    import time
    for n in (sys.argv[1:] or ['quan', 'queenie', 'giongkid', 'giong', 'mother', 'farmer', 'smith', 'envoy', 'king', 'foe', 'quy', 'hush']):
        t = time.time(); globals()[n](); print(n, round(time.time() - t, 1), 's')
