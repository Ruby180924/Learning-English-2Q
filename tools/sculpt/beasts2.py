"""Ba lễ vật tập 2: voi chín ngà, gà chín cựa, ngựa chín hồng mao. Đếm được đủ chín. Chạy: python3 tools/sculpt/beasts2.py [voi ga ngua9]"""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from sdf import *; from pack import *
from people import facepatch
from people2 import la, many, sun, nz
import sdf; sdf.TRI = .62
def eyes(P, H, c, w, hh, kind, off=.0022):
    """dán mắt lên mặt con vật: c = tâm mắt (y, z của tâm đầu)"""
    cy, cz = c; m, uv = facepatch(move(H, (0, -cy, -cz)), 0, 0, w, hh, off=off); m['v'] = m['v'] + A(0, cy, cz)
    P.add('eyes', m, '#ffffff', 'eyes', bone='head', at=(0, 0, 0)); P.parts['eyes']['uv'] = P._put(np.round(uv * 65535).astype(np.uint16)); P.meta['eyes'] = kind

# ---- VOI CHÍN NGÀ: tròn, chân cột, tai to; chín ngà xòe quanh vòi như tia mặt trời, vòi cong lên khoe
def voi():
    P = Pack('elephant'); hy = .47; kn = .20; col, col2 = '#a9a4b8', '#f2b3ab'
    B = {'body': ((0, hy, -.12), (0, hy, .12)), 'rump': ((0, hy, -.12), (0, hy, -.28)), 'chest': ((0, hy, .12), (0, hy + .02, .28)), 'neck': ((0, hy + .12, .30), (0, hy + .24, .40)), 'head': ((0, hy + .26, .42), (0, hy + .26, .60)), 'tail': ((0, hy + .10, -.38), (0, hy - .10, -.48)),
         'trunk1': ((0, hy + .15, .68), (0, hy + .02, .84)), 'trunk2': ((0, hy + .02, .84), (0, hy + .10, 1.00)), 'earL': ((.24, hy + .30, .36), (.46, hy + .24, .30)), 'earR': ((-.24, hy + .30, .36), (-.46, hy + .24, .30))}
    for s, k in ((1, 'L'), (-1, 'R')):
        for z, q in ((.21, 'F'), (-.23, 'B')): B[f'{q}1{k}'] = ((.145 * s, hy - .08, z), (.15 * s, kn, z)); B[f'{q}2{k}'] = ((.15 * s, kn, z), (.15 * s, .03, z + .01))
    bod = U(ell((0, hy + .02, -.01), (.272, .262, .37)), sphere((0, hy + .03, .20), .235), sphere((0, hy + .02, -.24), .235), k=.09); lg = mirror(U(*[U(cap((.145, hy - .06, z), (.150, kn, z), .114, .100), cap((.150, kn, z), (.150, .10, z + .005), .098, .102), k=.03) for z in (.21, -.23)], k=.01)); lg = I(lg, half(1, .006), .02)
    neck = cap((0, hy + .06, .20), (0, hy + .24, .40), .23, .21)
    P.add('body', mesh(U(bod, neck, lg, k=.05), (-.36, -.03, -.56), (.36, hy + .52, .66), .0135, 4800, ao_dist=.1), col, 'clay', B, ['body', 'rump', 'chest', 'neck', 'F1L', 'F1R', 'B1L', 'B1R', 'F2L', 'F2R', 'B2L', 'B2R'], .03)
    P.add('nails', mesh(mirror(many([ell((.150 + .098 * np.sin(a) * .95, .036, z + .012 + .098 * np.cos(a) * .97), (.026, .030, .018), (0, np.degrees(a), 0)) for z in (.21, -.23) for a in (-.62, 0, .62)])), (-.30, -.01, -.36), (.30, .09, .36), .0068, 1500), '#f6ead2', 'clay', B, ['F2L', 'F2R', 'B2L', 'B2R'])
    H = U(ell((0, hy + .31, .44), (.275, .262, .240)), mirror(sphere((.105, hy + .43, .42), .165)), ell((0, hy + .17, .61), (.155, .125, .115)), k=.09)
    P.add('head', mesh(H, (-.34, hy, .16), (.34, hy + .68, .78), .0115, 3600, ao_dist=.08, ao_with=neck, chim=neck), col, 'clay', bone='head', at=(0, 0, 0))
    tk = U(lock([(0, hy + .20, .64), (0, hy + .10, .80), (0, hy - .06, .92), (0, hy + .165, 1.035)], [.108, .088, .070, .058, .050], 26), k=.02); rid = [torus((0, 0, 0), r, .010) for r in ()]
    def bz(t): q = [A(0, hy + .20, .64), A(0, hy + .10, .80), A(0, hy - .06, .92), A(0, hy + .165, 1.035)]; return q[0] * (1 - t) ** 3 + 3 * q[1] * t * (1 - t) ** 2 + 3 * q[2] * t * t * (1 - t) + q[3] * t ** 3
    for t in np.linspace(.34, .90, 7):
        c = bz(t); d = nz(bz(t + .01) - c); rr = np.interp(t, np.linspace(0, 1, 5), [.108, .088, .070, .058, .050]); rid.append(torus(tuple(c), rr - .002, .0095, rot=(np.degrees(np.arctan2(d[2], d[1])), 0, 0)))
    tk = U(tk, *rid, torus(tuple(bz(1.0)), .046, .016, rot=(26, 0, 0)), k=.012); tk = D(tk, sphere(tuple(bz(1.0) + A(0, .022, .010)), .036), .01)
    P.add('trunk', mesh(tk, (-.14, hy - .12, .54), (.14, hy + .32, 1.12), .0085, 2800, ao_with=H), col, 'clay', B, ['trunk1', 'trunk2'], .05)
    # chín ngà: cách đều từ ngang trái, vòng xuống dưới, sang ngang phải
    T = []
    for i in range(9):
        a = np.pi + np.pi * (i / 8) * .94 + np.pi * .03; ux, uy = np.cos(a), np.sin(a); g = lambda r, z, up=0: (ux * r, hy + .165 + uy * r + up, z); T.append(lock([g(.080, .60), g(.200, .71), g(.275, .79), g(.300, .895, .045 + .050 * abs(uy))], [.036, .042, .037, .027, .008], 16))
    P.add('tusks', mesh(many(T), (-.34, hy - .20, .52), (.34, hy + .30, 1.0), .0078, 4800, ao_with=H), '#fff6e2', 'gloss', bone='head', at=(0, 0, 0))
    E = [((.405, hy + .30, .330), (.185, .215, .032), (4, -26, -10)), ((.425, hy + .125, .325), (.105, .110, .030), (4, -26, 12))]
    P.add('ears', mesh(mirror(U(*[move(ell((0, 0, 0), r), c, ro) for c, r, ro in E], k=.07)), (-.66, hy - .06, .12), (.66, hy + .58, .52), .0110, 2600), col, 'clay', B, ['earL', 'earR'], .02)
    c, r, ro = E[0]; inn = move(ell((0, 0, 0), (r[0] * .70, r[1] * .80, r[2])), tuple(A(*c) + rotm(*ro) @ A(.004, -.040, .0125)), ro); P.add('earin', mesh(mirror(inn), (-.66, hy - .06, .12), (.66, hy + .58, .54), .0105, 1600), col2, 'cloth', B, ['earL', 'earR'], .02)
    P.add('tail', mesh(U(lock([(0, hy + .10, -.40), (.01, hy + .02, -.54), (0, hy - .16, -.52)], [.028, .022, .015]), ell((0, hy - .20, -.515), (.034, .058, .034)), k=.015), (-.08, hy - .30, -.62), (.08, hy + .16, -.34), .0078, 800), '#8d879e', 'clay', bone='tail', at=(0, 0, 0))
    # thảm lưng đỏ viền vàng, chuỗi nhạc cổ, khăn trán mặt trời
    cl = I(grow(bod, .020), U(lambda p: np.maximum(np.abs(p[..., 2] + .03) - .185, hy - .035 - p[..., 1]), k=.02), .014); P.add('cloth', mesh(cl, (-.36, hy - .10, -.28), (.36, hy + .36, .22), .0115, 2800), '#d8432f', 'cloth', B, ['body', 'rump', 'chest'], .03)
    edge = I(shell(grow(bod, .024), .011), lambda p: np.minimum(np.abs(np.abs(p[..., 2] + .03) - .170) - .013, np.abs(p[..., 1] - hy + .015) - .013) + np.maximum(0, np.maximum(np.abs(p[..., 2] + .03) - .188, hy - .030 - p[..., 1])) * 4, .006); dots = mirror(many([ell((.29, hy + .10, -.03), (.016, .040, .040), (0, 0, 10)), *[sphere((.300, hy - .055, z), .018) for z in np.linspace(-.18, .12, 6)]]))
    P.add('trim', mesh(U(edge, dots, k=.004), (-.38, hy - .12, -.28), (.38, hy + .36, .22), .0100, 5000), '#f0b429', 'gold', B, ['body', 'rump', 'chest'], .03)
    cp = I(grow(H, .020), lambda p: np.maximum(hy + .500 - p[..., 1] - .30 * np.abs(p[..., 0]), -(p[..., 2] - .34)), .014); P.add('cap', mesh(U(cp, k=.01), (-.32, hy + .36, .28), (.32, hy + .68, .74), .0092, 3000), '#d8432f', 'cloth', bone='head', at=(0, 0, 0))
    P.add('sun', mesh(U(sun((0, hy + .558, .612), .066, 8, .013, (-38, 0, 0)), k=.01), (-.10, hy + .46, .52), (.10, hy + .66, .70), .0050, 1300), '#f0b429', 'gold', bone='head', at=(0, 0, 0))
    eyes(P, H, (hy + .365, .44), .38, .232, 'girl', .003); P.meta.update(bones=B, scale=1.28, seat=[0, hy + .27, -.03], mouth=[0, hy + .06, .72]); P.save()

# ---- NGỰA CHÍN HỒNG MAO: ngựa thật màu kem, chín chòm bờm đỏ hồng dựng rõ từng chòm (khác ngựa sắt của Gióng)
def ngua9():
    P = Pack('horse9'); hy = .46; col, col2 = '#fff0dc', '#f3c3ac'
    B = {'body': ((0, hy, -.12), (0, hy, .12)), 'rump': ((0, hy, -.10), (0, hy, -.26)), 'chest': ((0, hy, .10), (0, hy + .02, .26)), 'neck': ((0, hy + .10, .26), (0, hy + .30, .36)), 'head': ((0, hy + .33, .38), (0, hy + .33, .60)), 'tail': ((0, hy + .10, -.36), (0, hy - .10, -.50))}
    for s, k in ((1, 'L'), (-1, 'R')):
        for z, q, bz in ((.22, 'F', .0), (-.24, 'B', -.015)): B[f'{q}1{k}'] = ((.115 * s, hy - .08, z), (.12 * s, .24, z + bz)); B[f'{q}2{k}'] = ((.12 * s, .24, z + bz), (.12 * s, .03, z + .01))
    legs = mirror(U(*[U(cap((.115, hy - .06, z), (.12, .24, z + bz), .080, .058), cap((.12, .24, z + bz), (.12, .085, z + .005), .056, .054), k=.02) for z, bz in ((.22, 0), (-.24, -.015))], k=.01))
    neck = cap((0, hy + .06, .22), (0, hy + .30, .37), .150, .120); head = U(ell((0, hy + .37, .40), (.165, .165, .165)), ell((0, hy + .310, .560), (.115, .105, .125)), k=.10); ears = mirror(ell((.082, hy + .555, .36), (.036, .080, .026), (-10, 0, -14))); H = U(head, ears, k=.03)
    bod = U(ell((0, hy, 0), (.200, .200, .33)), sphere((0, hy + .01, .20), .185), sphere((0, hy + .015, -.22), .200), k=.08); W = U(bod, neck, k=.08)
    P.add('body', mesh(U(W, legs, k=.05), (-.3, .05, -.5), (.3, hy + .5, .6), .0125, 5000, ao_dist=.09), col, 'clay', B, [b for b in B if b not in ('tail', 'head')], .03)
    P.add('head', mesh(H, (-.3, hy + .02, .15), (.3, hy + .70, .74), .0105, 4000, ao_dist=.08, ao_with=neck, chim=neck), col, 'clay', bone='head', at=(0, 0, 0))
    P.add('muzzle', mesh(I(grow(H, .004), sphere((0, hy + .285, .645), .135), .01), (-.2, hy, .45), (.2, hy + .5, .74), .0085, 1400), col2, 'clay', bone='head', at=(0, 0, 0))
    P.add('nostril', mesh(U(mirror(ell((.042, hy + .330, .672), (.015, .018, .012))), k=.002), (-.08, hy + .29, .62), (.08, hy + .37, .72), .0045, 400), '#a3574c', 'clay', bone='head', at=(0, 0, 0))
    P.add('earin', mesh(mirror(ell((.082, hy + .562, .379), (.020, .052, .014), (-10, 0, -14))), (-.14, hy + .48, .33), (.14, hy + .64, .42), .006, 500), '#f7a6a0', 'cloth', bone='head', at=(0, 0, 0))
    P.add('hoofs', mesh(mirror(U(*[cone((.12, .0, z + .012), .076, .060, .095, .016) for z in (.22, -.24)], k=.005)), (-.24, -.02, -.36), (.24, .12, .36), .009, 1800), '#b9772f', 'gloss', B, ['F2L', 'F2R', 'B2L', 'B2R'])
    # chín chòm bờm: chòm 1 rủ trán, chòm 2 tới 9 chạy dọc gáy, đỏ và hồng xen kẽ cho dễ đếm
    pts = [((0, hy + .515, .40), A(0, .55, .85))] + [((0, hy + .505 - (i / 7) ** 1.05 * .41, .335 - (i / 7) ** .92 * .325), nz(A(0, 1.05 - .20 * i / 7, -.62 - .10 * i / 7))) for i in range(8)]; L = []
    for i, (c, d) in enumerate(pts):
        c = A(*c); q = .185 if i else .150; tn = A(0, -.45, -.9); s = .012 * (-1) ** i
        if i == 0: L.append(lock([tuple(c), (0, hy + .625, .47), (.02, hy + .530, .575)], [.046, .050, .010], 12))
        else: L.append(lock([tuple(c - d * .03), tuple(c + d * q * .62 + A(s, 0, .012)), tuple(c + d * q * 1.10 + tn * .070 + A(s * 2.4, 0, 0))], [.034, .041, .008], 12))
    for k, cc, sel in (('mane', '#f5405a', L[::2]), ('mane2', '#ff93a8', L[1::2])): P.add(k, mesh(many(sel), (-.10, hy + .0, -.24), (.10, hy + .74, .64), .0082, 2600, ao_with=W), cc, 'cloth', B, ['neck', 'head', 'chest'], .04)
    tl = U(lock([(0, hy + .10, -.38), (0, hy + .20, -.56), (0, hy - .06, -.60), (.02, hy - .28, -.70)], [.045, .075, .066, .012]), lock([(0, hy + .10, -.38), (.07, hy + .12, -.54), (.06, hy - .12, -.54), (.09, hy - .22, -.60)], [.04, .052, .042, .01]), lock([(0, hy + .10, -.38), (-.07, hy + .13, -.54), (-.06, hy - .10, -.55), (-.08, hy - .24, -.62)], [.04, .052, .042, .01]), k=.016); P.add('tail', mesh(tl, (-.16, hy - .34, -.78), (.18, hy + .28, -.32), .0095, 2200), '#f5405a', 'cloth', bone='tail', at=(0, 0, 0))
    # yên xanh ngọc viền vàng, lục lạc
    sad = I(grow(bod, .018), U(box((0, hy + .1, -.02), (.3, .20, .130), .05), k=.02), .02); P.add('saddle', mesh(sad, (-.3, hy - .15, -.25), (.3, hy + .30, .16), .0105, 2000), '#1f9d8c', 'cloth', B, ['body'])
    P.add('trim', mesh(U(*[I(shell(grow(bod, .021), .011), lambda p, z=z: np.maximum(np.abs(p[..., 2] - z) - .013, hy - .13 - p[..., 1]), .006) for z in (-.145, .105)], I(shell(grow(W, .012), .012), lambda p: np.abs((p[..., 2] - .27) * .75 + (p[..., 1] - hy - .08) * -.66) - .018, .008), sphere((0, hy - .020, .398), .032), *[sphere((s * .070, hy + .005, .385), .022) for s in (1, -1)], k=.004), (-.3, hy - .28, -.2), (.3, hy + .34, .5), .0095, 4600), '#f0b429', 'gold', B, ['body', 'chest', 'neck'], .03)
    eyes(P, H, (hy + .435, .40), .29, .177, 'girl'); P.meta.update(bones=B, scale=1.12, seat=[0, hy + .20, -.03], mouth=[0, hy + .275, .68]); P.save()

# ---- GÀ CHÍN CỰA: gà trống vênh váo, ngực ưỡn, mào to, đuôi cong; chân trái năm cựa, chân phải bốn cựa
def ga():
    P = Pack('rooster'); lx, hy = .070, .225
    B = {'body': ((0, .31, -.03), (0, .31, .06)), 'neck': ((0, .38, .055), (0, .46, .075)), 'head': ((0, .49, .075), (0, .56, .075)), 'jaw': ((0, .495, .185), (0, .490, .235)), 'tail': ((0, .36, -.13), (0, .48, -.24)), 'wingL': ((.128, .36, .035), (.160, .28, -.06)), 'wingR': ((-.128, .36, .035), (-.160, .28, -.06)), 'legL': ((lx, hy, 0), (lx, .02, 0)), 'legR': ((-lx, hy, 0), (-lx, .02, 0))}
    bod = U(ell((0, .300, -.010), (.136, .124, .152)), sphere((0, .325, .066), .110), lock([(0, .33, -.08), (0, .37, -.14), (0, .43, -.175)], [.095, .070, .040]), mirror(ell((lx, .215, .0), (.056, .066, .062))), k=.05)
    P.add('body', mesh(bod, (-.20, .12, -.25), (.20, .50, .21), .0078, 2600, ao_dist=.06), '#d4482b', 'clay', B, ['body'])
    # cổ áo lông vàng: hai tầng phủ ngoài ngực
    fe = lambda n, o, y1, r1, y2, r2, w: [la((r1 * np.sin(a), y1, .060 + r1 * np.cos(a)), (r2 * np.sin(a), y2, .052 + r2 * np.cos(a) * 1.02), (np.sin(a), .55, np.cos(a)), w, .013, .30) for a in (np.arange(n) + o) * 2 * np.pi / n]
    nk = U(cap((0, .36, .050), (0, .48, .075), .104, .080), many(fe(11, 0, .440, .074, .345, .135, .040)), k=.010); P.add('hackle', mesh(nk, (-.19, .22, -.14), (.19, .56, .23), .0070, 3000, ao_dist=.04), '#ffc23d', 'cloth', B, ['neck', 'body'], .03)
    P.add('hackle2', mesh(many(fe(12, .5, .390, .100, .268, .158, .044)), (-.20, .22, -.15), (.20, .46, .24), .0070, 2600, ao_dist=.04), '#ee8a22', 'cloth', B, ['neck', 'body'], .04)
    H = U(ell((0, .545, .085), (.116, .106, .110)), k=.01); P.add('head', mesh(H, (-.14, .42, -.04), (.14, .67, .21), .0066, 1400), '#ffc23d', 'clay', bone='head', at=(0, 0, 0))
    comb = U(*[lock([(0, .622 - abs(i - 1.6) * .010, z0), (0, .622 + h * .62, z0 - .006), (0, .622 + h, z0 - .026)], [.034, .031, .014], 8) for i, (z0, h) in enumerate(((.152, .062), (.108, .098), (.060, .110), (.014, .088), (-.022, .048)))], k=.016); wat = mirror(ell((.027, .440, .172), (.025, .044, .020), (8, 0, 6)))
    P.add('comb', mesh(U(comb, wat, k=.002), (-.07, .37, -.09), (.07, .76, .22), .0064, 2200), '#e5262f', 'gloss', bone='head', at=(0, 0, 0))
    P.add('beak', mesh(lock([(0, .528, .168), (0, .534, .228), (0, .500, .268)], [.042, .030, .007], 10), (-.06, .46, .12), (.06, .59, .29), .0052, 700), '#ff9a1f', 'gloss', bone='head', at=(0, 0, 0)); P.add('jaw', mesh(lock([(0, .500, .172), (0, .494, .212), (0, .490, .240)], [.030, .022, .006], 10), (-.05, .45, .12), (.05, .54, .26), .0050, 400), '#e8821a', 'gloss', bone='jaw', at=(0, 0, 0))
    # đuôi: bảy lông liềm
    def liem(a, r, w, y0=.40): d = np.radians(a); s, c = np.sin(d), np.cos(d); return lock([(s * .035, y0, -.165), (s * .16, y0 + r * .95, -.215), (s * .26, y0 + r * .90, -.40), (s * .30, y0 + r * .28 , -.455)], [w * .8, w, w, w * .85, w * .25], 16)
    P.add('tail', mesh(U(liem(0, .34, .038), liem(34, .29, .036), liem(-34, .29, .036), k=.004), (-.24, .34, -.52), (.24, .82, -.12), .0080, 2600), '#17685a', 'gloss', bone='tail', at=(0, 0, 0)); P.add('tail2', mesh(U(liem(17, .375, .033, .41), liem(-17, .375, .033, .41), liem(58, .20, .033, .37), liem(-58, .20, .033, .37), k=.004), (-.34, .30, -.52), (.34, .86, -.12), .0080, 2600), '#c8322a', 'cloth', bone='tail', at=(0, 0, 0))
    wg = mirror(many([la((.132, .375, .045), (.164, .285, -.085), (1, .15, 0), .074, .028, .80), *[la((.150, .345 - i * .030, .0), (.176 - i * .006, .315 - i * .048, -.175 + i * .026), (1, .1, -.1), .033, .018, .45) for i in range(4)]])); P.add('wings', mesh(wg, (-.23, .11, -.22), (.23, .46, .13), .0072, 2400), '#8f2a1c', 'cloth', B, ['wingL', 'wingR'], .01)
    lg = []; sp = []
    for s, n in ((1, 5), (-1, 4)):
        x = lx * s; lg += [cap((x, .220, 0), (x, .035, 0), .0245, .0225), *[cap((x, .024, .004), (x + dx, .016, dz), .0205, .0155) for dx, dz in ((0, .094), (.056, .068), (-.056, .068), (0, -.050))], *[sphere((x + dx, .016, dz), .0180) for dx, dz in ((0, .096), (.057, .070), (-.057, .070))]]
        for i in range(n):  # cựa cong như ngà nhỏ, xếp dọc ống chân, so le từ sau ra ngoài cho nhìn đâu cũng thấy
            y = .058 + i * (.128 / (n - 1)); a = np.radians((158, 92)[i % 2]) * s; d = A(np.sin(a), 0, np.cos(a)); c = A(x, y, 0); sp.append(lock([tuple(c + d * .010), tuple(c + d * .062 - A(0, .004, 0)), tuple(c + d * .092 + A(0, .040, 0))], [.0190, .0165, .0036], 9))
    P.add('legs', mesh(U(*lg, k=.008), (-.17, -.01, -.09), (.17, .26, .13), .0058, 2400), '#ff9a1f', 'clay', B, ['legL', 'legR']); P.add('spurs', mesh(many(sp), (-.19, .02, -.12), (.19, .25, .06), .0048, 2800), '#fff6e2', 'gloss', B, ['legL', 'legR'])
    eyes(P, H, (.566, .085), .182, .111, 'ga', .0018); P.meta.update(bones=B, kind='bird', scale=.78, mood='grump', seat=[0, .42, -.03], mouth=[0, .51, .25]); P.save()
if __name__ == '__main__':
    import time
    for n in (sys.argv[1:] or ['voi', 'ngua9', 'ga']): t = time.time(); globals()[n](); print(n, round(time.time() - t, 1), 's')
