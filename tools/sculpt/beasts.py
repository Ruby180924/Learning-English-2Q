import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from sdf import *; from pack import *
from people import facepatch
def quad(name, iron=False):
    P = Pack(name); hy = .46
    B = {'body': ((0, hy, -.12), (0, hy, .12)), 'rump': ((0, hy, -.10), (0, hy, -.26)), 'chest': ((0, hy, .10), (0, hy + .02, .26)), 'neck': ((0, hy + .10, .26), (0, hy + .30, .36)), 'head': ((0, hy + .33, .38), (0, hy + .33, .60)), 'tail': ((0, hy + .10, -.36), (0, hy - .10, -.50))}
    for s, k in ((1, 'L'), (-1, 'R')):
        for z, q, bz in ((.22, 'F', .0), (-.24, 'B', -.015)): B[f'{q}1{k}'] = ((.115 * s, hy - .08, z), (.12 * s, .24, z + bz)); B[f'{q}2{k}'] = ((.12 * s, .24, z + bz), (.12 * s, .03, z + .01))
    x = .115; col, col2 = ('#7f8da6', '#a7b4c8') if iron else ('#6b5f6b', '#8b7d86'); m = 'iron' if iron else 'clay'; hc = (0, hy + .36, .42)
    legs = mirror(U(*[U(cap((x, hy - .06, z), (.12, .24, z + bz), .082, .062), cap((.12, .24, z + bz), (.12, .085, z + .005), .060, .056), k=.02) for z, bz in ((.22, 0), (-.24, -.015))], k=.01))
    if iron: neck = cap((0, hy + .06, .22), (0, hy + .30, .37), .155, .125); head = U(ell((0, hy + .37, .40), (.165, .165, .165)), ell((0, hy + .315, .555), (.118, .108, .125)), k=.10); ears = mirror(ell((.085, hy + .545, .36), (.034, .072, .026), (-12, 0, -16)))
    else: neck = cap((0, hy + .06, .22), (0, hy + .22, .36), .17, .14); head = U(ell((0, hy + .27, .42), (.18, .155, .165)), ell((0, hy + .205, .575), (.138, .108, .115)), k=.10); ears = mirror(ell((.215, hy + .27, .37), (.085, .036, .05), (0, 20, -18)))
    H = U(head, ears, k=.03); bod = U(ell((0, hy, 0), (.205, .205, .33)), sphere((0, hy + .01, .20), .19), sphere((0, hy + .015, -.22), .20), k=.08); W = U(bod, neck, k=.08)
    P.add('body', mesh(U(W, legs, k=.05), (-.3, .05, -.5), (.3, hy + .5, .6), .0125, 5200, ao_dist=.09), col, m, B, [b for b in B if b != 'tail' and b != 'head'], .03)
    P.add('head', mesh(H, (-.36, hy + .02, .15), (.36, hy + .68, .74), .0105, 4200, ao_dist=.08, ao_with=neck), col, m, bone='head', at=(0, 0, 0))
    P.add('hoofs', mesh(mirror(U(*[cone((.12, .0, z + .012), .078, .062, .095, .016) for z in (.22, -.24)], k=.005)), (-.24, -.02, -.36), (.24, .12, .36), .009, 2200), '#3a3f52' if iron else '#3b3236', 'iron' if iron else 'clay', B, ['F2L', 'F2R', 'B2L', 'B2R'])
    P.add('muzzle', mesh(I(grow(H, .004), sphere((0, (hy + .29) if iron else (hy + .185), .64), .135), .01), (-.2, hy, .45), (.2, hy + .5, .74), .0085, 1500), col2 if iron else '#a8989c', m, bone='head', at=(0, 0, 0))
    ny = hy + .335 if iron else hy + .225; nz = .66 if iron else .675
    P.add('nostril', mesh(mirror(ell((.042, ny, nz + .004), (.017, .02, .014))), (-.08, ny - .04, nz - .04), (.08, ny + .04, nz + .04), .0045, 500), '#ff8a1f' if iron else '#3b3236', 'glow' if iron else 'clay', bone='head', at=(0, 0, 0))
    if iron:
        mane = [ell((0, hy + .53 - i * .058, .345 - i * .052 + (.02 if i == 0 else 0)), (.030, .072, .058), (-34 - i * 3, 0, 0)) for i in range(7)] + [lock([(0, hy + .52, .38), (0, hy + .60, .46), (.0, hy + .47, .555)], [.045, .042, .012])]
        P.add('mane', mesh(U(*mane, k=.012), (-.08, hy + .05, -.1), (.08, hy + .68, .62), .009, 3600), '#ff7a1a', 'glow', B, ['neck', 'head', 'chest'], .04)
        P.add('tail', mesh(U(lock([(0, hy + .10, -.38), (0, hy + .16, -.56), (0, hy - .08, -.58), (0, hy - .26, -.66)], [.045, .07, .06, .012]), lock([(0, hy + .10, -.38), (.05, hy + .10, -.54), (.05, hy - .12, -.52), (.06, hy - .22, -.56)], [.04, .05, .04, .01]), k=.02), (-.12, hy - .32, -.74), (.16, hy + .24, -.32), .0095, 2200), '#ff7a1a', 'glow', bone='tail', at=(0, 0, 0))
        sad = U(I(grow(bod, .022), U(box((0, hy + .1, -.02), (.3, .22, .125), .05), k=.02), .02), torus((0, hy + .175, -.12), .10, .026, .9, 1.1, (62, 0, 0)), k=.02); P.add('saddle', mesh(sad, (-.3, hy - .15, -.25), (.3, hy + .36, .16), .0105, 2600), '#c5302f', 'cloth', B, ['body'])
        P.add('trim', mesh(U(*[I(shell(grow(bod, .024), .012), lambda p, z=z: np.abs(p[..., 2] - z) - .014, .006) for z in (-.145, .105)], I(shell(grow(W, .012), .012), lambda p: np.abs((p[..., 2] - .27) * .75 + (p[..., 1] - hy - .08) * -.66) - .022, .008), k=.004), (-.3, hy - .28, -.2), (.3, hy + .34, .5), .0095, 5200), '#f0b429', 'gold', B, ['body', 'chest', 'neck'], .03)
        P.add('plates', mesh(U(I(grow(head, .012), lambda p: np.maximum(np.abs(p[..., 0]) - .055 + np.maximum(p[..., 2] - .5, 0) * .2, (hy + .36) - p[..., 1]), .015), k=.01), (-.12, hy + .3, .2), (.12, hy + .6, .72), .0085, 1500), '#f0b429', 'gold', bone='head', at=(0, 0, 0))
    else:
        P.add('horns', mesh(mirror(lock([(.11, hy + .40, .36), (.34, hy + .44, .30), (.40, hy + .62, .20), (.22, hy + .70, .10)], [.045, .042, .034, .008])), (-.46, hy + .3, .0), (.46, hy + .78, .44), .0095, 2600), '#e9d8bd', 'gloss', bone='head', at=(0, 0, 0))
        P.add('tail', mesh(U(lock([(0, hy + .08, -.40), (0, hy + .02, -.50), (0, hy - .16, -.47)], [.022, .018, .014]), ell((0, hy - .2, -.465), (.032, .055, .032)), k=.015), (-.08, hy - .3, -.56), (.08, hy + .14, -.34), .0075, 900), col, m, bone='tail', at=(0, 0, 0))
    ey = hy + .435 if iron else hy + .335; hh = move(H, (0, -ey, -.40 if iron else -.42)); mm, uv = facepatch(hh, 0, 0, .29, .177); mm['v'] = mm['v'] + A(0, ey, .40 if iron else .42)
    P.add('eyes', mm, '#ffffff', 'eyes', bone='head', at=(0, 0, 0)); P.parts['eyes']['uv'] = P._put(np.round(uv * 65535).astype(np.uint16))
    P.meta.update(bones=B, eyes='fire' if iron else 'boy', seat=[0, hy + .20, -.03]); P.save()
if __name__ == '__main__': quad('horse', True); quad('buffalo')
