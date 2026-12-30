"""Gói lưới + trọng số xương thành models/<tên>.json (lưới nén số nguyên, chuỗi base64)"""
import json, base64, os, numpy as np
from sdf import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'models')

RAD = {'spine': .098, 'hips': .11, 'head': .10, 'leg1L': .055, 'leg1R': .055, 'body': .2, 'chest': .19, 'rump': .19, 'neck': .10}
def weights(V, bones, use, sigma=.018):
    """bones: {tên: (a, b)}; use: danh sách xương được phép. Trả chỉ số + trọng số 4 xương"""
    names = list(bones); D = []
    for nme in names:
        if nme not in use: D.append(np.full(len(V), 9.)); continue
        a, b = A(*bones[nme][0]), A(*bones[nme][1]); D.append(cap(a, b, 0)(V) - RAD.get(nme, .036))
    D = np.stack(D, 1); W = np.exp(-(D - D.min(1, keepdims=True)) / sigma)
    idx = np.argsort(-W, 1)[:, :4]; w = np.take_along_axis(W, idx, 1); w /= w.sum(1, keepdims=True)
    return idx.astype(np.uint8), np.round(w * 255).astype(np.uint8)

class Pack:
    def __init__(s, name): s.name, s.bin, s.parts, s.meta = name, bytearray(), {}, {}
    def _put(s, a):
        while len(s.bin) % 4: s.bin += b'\0'
        o = len(s.bin); s.bin += a.tobytes(); return o
    def add(s, key, m, color, mat='clay', bones=None, use=None, sigma=.018, **kw):
        V, N, F, ao = m['v'], m['n'], m['f'], m['ao']; lo, hi = V.min(0), V.max(0); sc = np.maximum((hi - lo), 1e-6) / 65535
        d = dict(c=color, m=mat, n=len(V), t=len(F), lo=[round(float(x), 5) for x in lo], sc=[float('%.7g' % x) for x in sc], **kw)
        d['p'] = s._put(np.round((V - lo) / sc).astype(np.uint16)); d['q'] = s._put(np.round(N * 127).astype(np.int8)); d['a'] = s._put(np.round(ao * 255).astype(np.uint8))
        assert len(V) < 65536; d['i'] = s._put(F.astype(np.uint16))
        if bones is not None:
            i, w = weights(V, bones, use or list(bones), sigma); d['si'], d['sw'] = s._put(i), s._put(w)
        s.parts[key] = d; return s
    def save(s):
        os.makedirs(OUT, exist_ok=True)
        json.dump(dict(parts=s.parts, **s.meta, b64=base64.b64encode(bytes(s.bin)).decode()), open(f'{OUT}/{s.name}.json', 'w'), separators=(',', ':'))
        print(s.name, len(s.bin) // 1024, 'KB', sum(p['t'] for p in s.parts.values()), 'tam giác')
