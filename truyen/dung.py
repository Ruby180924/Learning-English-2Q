#!/usr/bin/env python3
"""Ghép kịch bản và mốc tiếng đã có của tập 1 thành truyện tranh lật trang: ra ep01/truyen.json.
Sửa trang, khung, chỗ đặt bóng thoại ở TRANG rồi chạy lại: python3 truyen/dung.py"""
import json, os
G = os.path.dirname(os.path.abspath(__file__)); D = lambda p: json.load(open(os.path.join(G, '..', p), encoding='utf-8'))
K, T = D('content/ep01a.json'), D('audio/ep01/a.json')
B = [(b, t) for s, ts in zip(K['scenes'], T['s']) for b, t in zip(s['beats'], ts['b'])]; T0 = 33.17
# trang = [khung]; khung = (nhịp, hình, hạt bay, hướng máy [phóng đầu, phóng cuối, x, y], bóng (x %, y % (âm: tính từ đáy), rộng %, đuôi))
TRANG = [
 [(10, '10', 'la', [1.0, 1.1, 0, 0], (4, 5, 50, '')), (11, '11', 'bui', [1.0, 1.08, 0, 0], (4, -5, 62, ''))],
 [(12, '12', 'la', [1.0, 1.08, 0, 0], (5, -5, 50, 'tl')), (13, '13', 'bui', [1.0, 1.08, 0, 0], (26, -5, 70, 'tph'))],
 [(14, '14', 'bui', [1.0, 1.1, 0, 0], (5, -4, 78, 'tl')), (15, '15', 'bui', [1.0, 1.14, 0, 0], None)],
 [(16, '16', 'bui', [1.08, 1.0, 0, 0], (22, -4, 74, 'tph')), (17, '17', '', [1.0, 1.2, 0, 0], None)],
 [(18, '18p', 'sang', [1.0, 1.06, 0, 0], (14, 2.2, 72, 'b'))],
 [(19, '19', 'sang', [1.0, 1.08, 0, 0], None), (20, '20', 'bui', [1.0, 1.1, 0, 0], (4, -5, 62, 'tl'))],
 [(21, '21', 'lua', [1.0, 1.08, 0, 0], (5, -5, 74, 'tl')), (22, '22', 'la', [1.0, 1.06, 0, 0], None)],
 [(None, '36p', 'lua', [1.0, 1.12, 0, 0], None)],
]
RONG = {'18p': '18', '36p': '36'}      # khung cả trang dùng tranh đứng, màn rộng dùng tranh ngang
def khung(n, tranh, hat, may, bong):
    if n is None: return dict(tranh=tranh, rong=RONG.get(tranh, ''), hat=hat, may=may)
    b, t = B[n]; k = dict(tranh=tranh, rong=RONG.get(tranh, ''), hat=hat, may=may, t=round(t['t'] - T0, 2), e=round(t['e'] - T0, 2), vai=b['w'])
    if b.get('a'): k.update(en=b['a'][0], vi=b['a'][1], q=round(t['q'] - T0, 2), w=t['w'], bong=bong)
    return k
json.dump(dict(ten=K['title'], tieng='ep01/tieng.mp3', bia='bia', trang=[[khung(*k) for k in p] for p in TRANG]), open(os.path.join(G, 'ep01/truyen.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(TRANG), 'trang')
