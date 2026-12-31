"""Đồ vật nặn từ tập 1. Chạy tệp này là GHI LẠI TỪ ĐẦU models/props.json. Món thêm sau này nặn ở props2.py (hoặc tệp riêng) bằng lớp Them trong pack.py, chạy lại các tệp đó sau khi chạy tệp này."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from sdf import *; from pack import *
rng = np.random.default_rng(7)
def main():
    P = Pack('props'); add = lambda k, f, lo, hi, v, t, c, m='clay', **k2: P.add(k, mesh(f, lo, hi, v, t, **k2), c, m)
    # --- nhà tranh mái cong thời Hùng Vương
    ridge = lambda x: 1.12 + .26 * (abs(x) / .72) ** 2.2; eave = lambda x: .56 + .07 * (abs(x) / .72) ** 2
    st = []
    for s in (1, -1):
        for x in np.linspace(-.70, .70, 13): st.append(lock([(x * 1.05, ridge(x) - .03, 0), (x * 1.0, (ridge(x) + eave(x)) / 2 - .015, .30 * s), (x * .94, eave(x), .56 * s)], [.055, .062, .070 + .012 * rng.random()]))
        for x in np.linspace(-.66, .66, 13): st.append(lock([(x * 1.0, ridge(x) * .62 + eave(x) * .38 + .03, .20 * s), (x * .98, .80 + (eave(x) - .56), .40 * s)], [.05, .066]))
    roof = U(*st, k=.022); add('house.roof', roof, (-.95, .42, -.72), (.95, 1.5, .72), .019, 9000, '#e0ad55', 'cloth', ao_dist=.12)
    rc = U(*[cap((x, ridge(x) + .012, 0), (x + .118, ridge(x + .118) + .012, 0), .062) for x in np.linspace(-.80, .682, 14)], mirror(lock([(.76, 1.40, 0), (.90, 1.47, 0), (.98, 1.60, 0)], [.06, .05, .02])), k=.03); add('house.ridge', rc, (-1.05, .95, -.12), (1.05, 1.68, .12), .015, 2200, '#b97f35', 'cloth')
    wall = D(box((0, .44, 0), (.56, .36, .36), .03), box((.0, .36, .36), (.135, .27, .12), .02), .01); add('house.wall', U(D(wall, box((.36, .50, .36), (.09, .085, .12), .015), .008), k=.01), (-.62, .04, -.42), (.62, .84, .42), .016, 3000, '#f3dfb6', 'clay', ao_with=roof, ao_dist=.14)
    slat = mirror(U(*[cap((x, .10, .372), (x, .80, .372), .012) for x in (.22, .50)], *[cap((.22, y, .372), (.55, y, .372), .010) for y in (.24, .68)], k=.004)); add('house.frame', U(slat, mirror(U(cap((.58, .0, .38), (.58, .84, .38), .036), cap((.58, .0, -.38), (.58, .84, -.38), .036), k=.005)), *[cap((-.15, y, .375), (.15, y, .375), .018) for y in (.095, .64)], mirror(cap((.148, .08, .375), (.148, .65, .375), .020)), k=.006), (-.66, -.02, -.44), (.66, .88, .44), .0125, 3600, '#8a5a34', 'clay', ao_with=wall)
    add('house.base', box((0, .045, .02), (.70, .055, .50), .03), (-.76, -.03, -.54), (.76, .13, .58), .02, 700, '#c99b67', 'clay', ao_with=wall, ao_dist=.1)
    # --- tre
    def bam(seed, h=2.1, n=3):
        r = np.random.default_rng(seed); S, L, K = [], [], []
        for i in range(n):
            x, z = (r.random(2) - .5) * .34; bx, bz = x * 2.4 + (r.random() - .5) * .3, z * 2.4; H = h * (.8 + r.random() * .3); m = 9
            pt = lambda t: A(x + bx * t * t * .5, H * t, z + bz * t * t * .5)
            for j in range(m): S.append(cap(pt(j / m), pt((j + 1) / m), .038 - .016 * j / m, .034 - .016 * j / m)); K.append(sphere(pt(j / m), .047 - .018 * j / m))
            for j in range(11):
                t = .42 + .58 * r.random(); c = pt(t); a = r.random() * 6.28; d = A(np.cos(a), .18 - r.random() * .55, np.sin(a)); ln_ = .20 + .12 * r.random()
                for q in (-.5, 0, .5):
                    a2 = a + q; d2 = A(np.cos(a2), d[1] - abs(q) * .2, np.sin(a2)); L.append(ell(c + d2 * ln_ * .62, (.030, .012, ln_ * .52), (np.degrees(-np.arcsin(np.clip(d2[1] / np.linalg.norm(d2), -1, 1))), np.degrees(np.pi / 2 - a2), 0)))
        return S, L, K
    for i, (sd, h) in enumerate(((3, 2.2), (11, 1.8))):
        S, L, K = bam(sd, h); add(f'bamboo{i}.stalk', U(*S, *K, k=.012), (-.9, -.02, -.9), (.9, h * 1.15, .9), .016, 3200, '#7db544', 'clay'); lf = lambda p, L=L: np.min([f(p) for f in L], 0); add(f'bamboo{i}.leaf', lf, (-1.3, .3, -1.3), (1.3, h * 1.3, 1.3), .0165, 4600, '#4f9e3a', 'leaf', ao_dist=.12)
    # --- cây tròn, bụi, đá, rơm
    def blob(c, r, n, seed):
        q = np.random.default_rng(seed); s = [sphere(c, r * .86)]
        for i in range(n): u = 1 - 2 * (i + .5) / n; a = i * 2.39996; s.append(sphere((c[0] + r * .74 * np.sqrt(1 - u * u) * np.cos(a), c[1] + r * .70 * u, c[2] + r * .74 * np.sqrt(1 - u * u) * np.sin(a)), r * (.30 + .09 * q.random())))
        return U(*s, k=.05)
    tr = U(lock([(0, 0, 0), (.03, .4, .02), (-.02, .85, 0)], [.10, .065, .06]), lock([(0, .45, 0), (.16, .62, .06), (.26, .82, .05)], [.05, .04, .035]), *[lock([(0, .12, 0), (.10 * np.cos(a), .03, .10 * np.sin(a)), (.19 * np.cos(a), -.01, .19 * np.sin(a))], [.06, .045, .02]) for a in (0.4, 2.2, 4.4)], k=.04)
    fo = U(blob((-.04, 1.12, 0), .42, 30, 1), blob((.33, .98, .10), .27, 20, 2), blob((-.36, .96, .06), .25, 18, 3), k=.04)
    add('tree.trunk', tr, (-.3, -.04, -.3), (.4, 1.0, .3), .014, 1400, '#8a5a3c', 'clay', ao_with=fo, ao_dist=.15); add('tree.leaf', fo, (-.75, .55, -.6), (.75, 1.7, .6), .021, 3600, '#58b04a', 'leaf', ao_dist=.10)
    add('bush.leaf', blob((0, .13, 0), .20, 22, 5), (-.3, -.1, -.3), (.3, .4, .3), .012, 2000, '#5cb84c', 'leaf', ao_dist=.06)
    add('rock.a', U(ell((0, .07, 0), (.20, .13, .16), (0, 20, 6)), ell((.15, .04, .06), (.11, .08, .10)), k=.03), (-.3, -.05, -.25), (.3, .25, .25), .012, 700, '#a9b0ae', 'clay')
    hs = U(ell((0, .30, 0), (.36, .40, .36)), *[cap((.36 * np.cos(a), .04, .36 * np.sin(a)), (.05 * np.cos(a), .70, .05 * np.sin(a)), .055, .03) for a in np.linspace(0, 6.283, 16, endpoint=False)], cap((0, .6, 0), (.02, .92, 0), .02), k=.03); add('hay.a', I(hs, half(1, .0), .01), (-.46, -.03, -.46), (.46, .98, .46), .015, 3000, '#ecc05f', 'cloth')
    # --- cau, chuối
    pt = lock([(0, 0, 0), (.05, .9, 0), (-.02, 1.9, 0)], [.062, .046, .042]); add('palm.trunk', U(pt, *[torus((.045 * np.sin(y / 1.9 * np.pi), y, 0), .046 - y * .003, .010) for y in np.arange(.1, 1.8, .13)], k=.006), (-.12, -.03, -.12), (.16, 1.95, .12), .010, 2600, '#b39a7c', 'clay'); add('palm.crown', lock([(-.02, 1.8, 0), (-.02, 1.95, 0), (-.02, 2.15, 0)], [.05, .062, .03]), (-.12, 1.7, -.12), (.1, 2.2, .1), .01, 400, '#8cc152', 'clay')
    lv = []
    for i in range(9):
        a = i * 2 * np.pi / 9; e = A(np.cos(a), 0, np.sin(a)); c0 = A(-.02, 2.08, 0); up = .20 if i % 2 else .34; pts = [c0, c0 + e * .32 + A(0, up, 0), c0 + e * .72 + A(0, -.16 if i % 2 else .02, 0)]
        for t in np.linspace(.12, 1, 9):
            q = pts[0] * (1 - t) ** 2 + 2 * pts[1] * t * (1 - t) + pts[2] * t * t; w = .20 * np.sin(min(t * 1.05, 1) * np.pi) ** .6 + .02
            for sd in (-1, 1): sdv = A(-e[2], 0, e[0]) * sd; lv.append(cap(q, q + sdv * w * .72 + e * w * .45 - A(0, w * .42, 0), .019, .009))
        lv.append(lock([tuple(x) for x in pts], [.022, .018, .008]))
    add('palm.leaf', lambda p: np.min([f(p) for f in lv], 0), (-1, 1.7, -1), (1, 2.6, 1), .0145, 5400, '#4fa845', 'leaf', ao_dist=.09)
    # --- mây
    for i, bl in enumerate(([(0, .16, 0, .30), (.34, .10, .02, .22), (-.33, .09, .03, .21), (.16, .30, -.02, .22), (-.15, .27, 0, .20), (.55, .04, 0, .13), (-.54, .04, 0, .13)], [(0, .12, 0, .24), (.27, .07, 0, .17), (-.25, .08, 0, .18), (.08, .22, 0, .16)])): add(f'cloud{i}.a', I(U(*[sphere(b[:3], b[3]) for b in bl], k=.07), lambda p: -.03 - p[..., 1], .06), (-.8, -.15, -.4), (.8, .6, .4), .021, 2000, '#ffffff', 'cloth', ao_dist=.12, ao_k=.6)
    # --- đồ vật
    add('pot.a', D(U(ell((0, .13, 0), (.15, .13, .15)), torus((0, .245, 0), .088, .02), k=.03), ell((0, .22, 0), (.075, .12, .075)), .01), (-.2, -.03, -.2), (.2, .3, .2), .009, 1800, '#b5652f', 'clay')
    bowl = lambda R, y: D(ell((0, y, 0), (R, R * .72, R)), U(ell((0, y, 0), (R * .88, R * .62, R * .88)), half(1, y + .002, -1) if 0 else (lambda p: y - p[..., 1]), k=.001), .006)
    add('bowl.a', U(bowl(.075, .055), torus((0, .055, 0), .071, .007), cone((0, .0, 0), .036, .032, .016, .005), k=.006), (-.1, -.01, -.1), (.1, .08, .1), .0052, 1300, '#2f7fc1', 'gloss'); add('bowl.rice', U(ell((0, .056, 0), (.066, .050, .066)), *[ell((.045 * np.cos(i * 2.4) * (i / 26) ** .5, .056 + .050 * np.sqrt(max(0, 1 - (i / 26) * .46)), .045 * np.sin(i * 2.4) * (i / 26) ** .5), (.011, .006, .006), (0, i * 50, 0)) for i in range(26)], k=.004), (-.08, .03, -.08), (.08, .13, .08), .0042, 2200, '#fffdf4', 'cloth')
    bk = U(D(cone((0, 0, 0), .16, .23, .17, .02), cone((0, .03, 0), .14, .22, .2, .02), .008), *[torus((0, y, 0), .158 + y * .42, .010) for y in np.arange(.02, .18, .03)], k=.006); add('basket.a', bk, (-.27, -.03, -.27), (.27, .21, .27), .0095, 3400, '#c98f4a', 'cloth'); add('basket.rice', U(ell((0, .15, 0), (.205, .15, .205)), *[ell((.17 * np.cos(i * 2.4) * (i / 44) ** .5, .15 + .15 * np.sqrt(max(0, 1 - (i / 44) * .72)), .17 * np.sin(i * 2.4) * (i / 44) ** .5), (.022, .011, .011), (0, i * 50, 0)) for i in range(44)], k=.008), (-.24, .08, -.24), (.24, .34, .24), .0085, 2600, '#fffdf4', 'cloth')
    add('rod.a', U(cap((0, -.26, 0), (0, .62, 0), .024, .032), sphere((0, -.27, 0), .036), *[torus((0, y, 0), .029, .009) for y in (-.06, .05, .22, .36, .50)], sphere((0, .64, 0), .042), k=.008), (-.08, -.34, -.08), (.08, .72, .08), .0068, 2200, '#9aa7bb', 'iron'); add('rod.grip', cap((0, -.06, 0), (0, .05, 0), .034), (-.05, -.12, -.05), (.05, .11, .05), .006, 400, '#e5383b', 'cloth')
    add('spear.a', cap((0, -.40, 0), (0, .62, 0), .014), (-.04, -.45, -.04), (.04, .66, .04), .0062, 500, '#8a5a34'); add('spear.tip', ell((0, .70, 0), (.034, .10, .013)), (-.05, .58, -.03), (.05, .82, .03), .005, 500, '#aab4c4', 'iron'); add('spear.tuft', U(*[lock([(0, .60, 0), (.03 * np.cos(a), .56, .03 * np.sin(a)), (.035 * np.cos(a), .49, .035 * np.sin(a))], [.012, .012, .004]) for a in np.linspace(0, 6.28, 7, endpoint=False)], k=.006), (-.07, .46, -.07), (.07, .64, .07), .0055, 900, '#c23a4b', 'cloth')
    add('stick.a', U(cap((0, -.42, 0), (.03, .75, 0), .030, .024), *[sphere((.03 * (y + .42) / 1.17, y, 0), .037) for y in (-.40, -.16, .08, .32, .56)], k=.01), (-.08, -.48, -.08), (.1, .8, .08), .007, 1500, '#e6c33c'); add('stick.leaf', U(*[ell((.03 + .10 * np.cos(a), .72 + .05 * i, .10 * np.sin(a)), (.022, .008, .10), (18, 90 - np.degrees(a), 0)) for i, a in enumerate(np.linspace(0, 6.28, 6, endpoint=False))], *[ell((.03 + .09 * np.cos(a), .42, .09 * np.sin(a)), (.02, .008, .085), (12, 90 - np.degrees(a), 0)) for a in (1, 3.2, 5)], k=.004), (-.24, .34, -.24), (.28, 1.08, .24), .0072, 1800, '#6cbf45', 'leaf')
    add('gong.a', U(ell((0, 0, 0), (.13, .13, .03)), torus((0, 0, 0), .122, .017, rot=(90, 0, 0)), sphere((0, 0, .028), .034), k=.014), (-.17, -.17, -.07), (.17, .17, .08), .0075, 1800, '#d8912a', 'bronze'); add('gong.rope', torus((0, .155, 0), .055, .009, 1, .8, (90, 0, 0)), (-.08, .08, -.03), (.08, .24, .03), .005, 500, '#8a3b2a', 'cloth')
    add('anvil.a', U(box((0, .20, 0), (.20, .05, .09), .02), cone((0, 0, 0), .15, .07, .18, .02), lock([(.17, .21, 0), (.28, .22, 0), (.35, .235, 0)], [.05, .036, .01]), k=.03), (-.26, -.03, -.2), (.4, .3, .2), .0105, 1400, '#5a6478', 'iron')
    add('hammer.a', cap((0, -.12, 0), (0, .22, 0), .017), (-.04, -.16, -.04), (.04, .26, .04), .006, 400, '#8a5a34'); add('hammer.head', box((0, .25, 0), (.095, .05, .05), .014), (-.12, .18, -.08), (.12, .32, .08), .0068, 700, '#5a6478', 'iron')
    fur = D(U(ell((0, .28, 0), (.44, .58, .38)), cap((0, .7, -.04), (0, 1.25, -.04), .15, .12), torus((0, 1.25, -.04), .125, .032), k=.10), U(ell((0, .24, .32), (.20, .20, .30)), cap((0, .9, -.04), (0, 1.5, -.04), .085), k=.02), .02); add('furnace.a', I(fur, half(1, 0), .01), (-.52, -.03, -.46), (.52, 1.34, .46), .0165, 4200, '#c9714a', 'clay', ao_dist=.14); add('furnace.rim', U(*[box((.225 * np.cos(a), .24 + .225 * np.sin(a), .355 - .06 * abs(np.sin(a))), (.042, .05, .045), .014, (0, 0, np.degrees(a))) for a in np.linspace(-.35, np.pi + .35, 9)], k=.004), (-.32, .05, .24), (.32, .54, .45), .0095, 2200, '#8a4630', 'clay'); add('furnace.coal', U(*[sphere((rng.random() * .28 - .14, .06 + rng.random() * .05, .16 + rng.random() * .14), .045) for _ in range(14)], k=.01), (-.24, -.02, .04), (.24, .2, .38), .0095, 1400, '#ff6a1a', 'glow')
    tent = U(*[cap((.50 * np.cos(a), .0, .50 * np.sin(a)), (0, .80, 0), .055, .02) for a in np.linspace(0, 6.283, 10, endpoint=False)], cone((0, 0, 0), .46, .02, .78, .015), k=.05); add('tent.a', I(D(tent, ell((0, .1, .48), (.12, .34, .3)), .02), half(1, 0), .01), (-.6, -.03, -.6), (.6, .9, .6), .017, 2600, '#6b5b86', 'cloth', ao_dist=.12); add('tent.flag', U(cap((0, .75, 0), (0, 1.12, 0), .012), ell((.10, 1.03, 0), (.12, .06, .012)), k=.01), (-.04, .7, -.04), (.26, 1.16, .04), .0075, 600, '#c23a4b', 'cloth')
    # --- sen
    add('lotus.pad', U(*[I(ell((x, .012, z), (r, .02, r)), lambda p, x=x, z=z, a=a: .02 - np.abs((p[..., 0] - x) * np.sin(a) - (p[..., 2] - z) * np.cos(a)) - np.maximum(0, -((p[..., 0] - x) * np.cos(a) + (p[..., 2] - z) * np.sin(a))) * 3, .01) for x, z, r, a in ((0, 0, .14, .5), (.24, .10, .10, 2.4), (-.18, .16, .09, 4.2))], k=.001), (-.32, -.03, -.2), (.4, .06, .32), .009, 1500, '#3f9d5a', 'gloss')
    pet = [ell((.052 * np.cos(a) * m, .10 + hh, .052 * np.sin(a) * m), (.030, .066, .014), (0, 90 - np.degrees(a), 0)) if 0 else move(ell((0, .055, 0), (.030, .062, .012)), (.018 * np.cos(a), .06, .018 * np.sin(a)), (0, 90 - np.degrees(a), 0) if tilt == 0 else (tilt, 90 - np.degrees(a), 0)) for m, hh, tilt, off, n in ((1, 0, 28, 0, 6), (1.4, 0, 52, .5, 7)) for a in (np.arange(n) + off) * 2 * np.pi / n]
    add('lotus.flower', U(*pet, k=.004), (-.16, .02, -.16), (.16, .24, .16), .0062, 2600, '#ff8fb1', 'cloth'); add('lotus.core', sphere((0, .085, 0), .026), (-.04, .04, -.04), (.04, .13, .04), .006, 200, '#ffd23f', 'clay')
    # --- cỏ, hoa, lúa
    add('grass.a', U(*[lock([(x, 0, z), (x * 1.5, h * .6, z * 1.5), (x * 2.9, h, z * 2.9)], [.016, .013, .003]) for x, z, h in ((.0, .012, .13), (.018, -.01, .10), (-.02, .0, .11), (.004, -.022, .09))], k=.006), (-.1, -.01, -.1), (.1, .15, .1), .0065, 260, '#6cc04a', 'leaf', ao_dist=.03)
    add('flower.a', U(*[ell((.026 * np.cos(a), .10, .026 * np.sin(a)), (.021, .010, .021)) for a in np.linspace(0, 6.283, 5, endpoint=False)], k=.005), (-.06, .08, -.06), (.06, .12, .06), .006, 260, '#fff4e6', 'cloth'); add('flower.core', U(ell((0, .106, 0), (.013, .010, .013)), k=.01), (-.03, .08, -.03), (.03, .13, .03), .0045, 90, '#ffbf2f'); add('flower.stem', cap((0, 0, 0), (0, .095, 0), .005), (-.02, -.01, -.02), (.02, .11, .02), .004, 90, '#5aa83c')
    add('riceplant.a', U(*[lock([(.012 * np.cos(a), 0, .012 * np.sin(a)), (.05 * np.cos(a), .13, .05 * np.sin(a)), (.11 * np.cos(a), .16 + .05 * (i % 2), .11 * np.sin(a))], [.012, .011, .003]) for i, a in enumerate(np.linspace(0, 6.283, 7, endpoint=False))], k=.004), (-.15, -.01, -.15), (.15, .25, .15), .0072, 420, '#9bd14b', 'leaf', ao_dist=.03)
    P.save()
if __name__ == '__main__': main()
