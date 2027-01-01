#!/usr/bin/env python3
"""Ghép kịch bản và mốc tiếng đã có của tập 1 thành truyện tranh lật trang: ra ep01/truyen.json.
Sửa trang, khung, chỗ đặt bóng thoại ở TRANG rồi chạy lại: python3 truyen/dung.py"""
import json, os, subprocess
G = os.path.dirname(os.path.abspath(__file__)); D = lambda p: json.load(open(os.path.join(G, '..', p), encoding='utf-8'))
K, T = D('content/ep01a.json'), D('audio/ep01/a.json')
B = [(b, t) for s, ts in zip(K['scenes'], T['s']) for b, t in zip(s['beats'], ts['b'])]; T0 = 0
# trang = [khung]; khung = (nhịp, hình, hạt bay, hướng máy [phóng đầu, phóng cuối, x, y], bóng (x %, y % (âm: tính từ đáy), rộng %, đuôi))
TRANG = [
 [(0, '00', 'bui', [1.0, 1.1, 0, 0], None), (1, '01', 'bui', [1.0, 1.07, 0, 0], (4, 3, 84, 'bl'))],
 [(2, '02', 'bui', [1.0, 1.06, 0, 0], (52, 8, 44, 'bl')), (3, '03', 'bui', [1.0, 1.07, 0, 0], (4, 4, 56, 'br'))],
 [(4, '04', 'sang', [1.0, 1.08, 0, 0], (3, -4, 58, '')), (5, '05', 'bui', [1.0, 1.06, 0, 0], (18, -4, 66, 'tl'))],
 [(6, '06', 'bui', [1.0, 1.08, 0, 0], None), (7, '07', 'bui', [1.0, 1.07, 0, 0], (42, -3, 56, 'tl'))],
 [(8, '08', 'sang', [1.0, 1.08, 0, 0], (46, -4, 52, 'tl')), (9, '09', 'sang', [1.0, 1.16, 0, 0], (42, -4, 54, ''))],
 [(10, '10', 'la', [1.0, 1.1, 0, 0], (4, 5, 50, '')), (11, '11', 'bui', [1.0, 1.08, 0, 0], (4, -5, 62, ''))],
 [(12, '12', 'la', [1.0, 1.08, 0, 0], (5, -5, 50, 'tl')), (13, '13', 'bui', [1.0, 1.08, 0, 0], (26, -5, 70, 'tph'))],
 [(14, '14', 'bui', [1.0, 1.1, 0, 0], (5, -4, 78, 'tl')), (15, '15', 'bui', [1.0, 1.14, 0, 0], None)],
 [(16, '16', 'bui', [1.08, 1.0, 0, 0], (22, -4, 74, 'tph')), (17, '17', '', [1.0, 1.2, 0, 0], None)],
 [(18, '18p', 'sang', [1.0, 1.06, 0, 0], (14, 2.2, 72, 'b'))],
 [(19, '19', 'sang', [1.0, 1.08, 0, 0], None), (20, '20', 'bui', [1.0, 1.1, 0, 0], (4, -5, 62, 'tl'))],
 [(21, '21', 'lua', [1.0, 1.08, 0, 0], (5, -5, 74, 'tl')), (22, '22', 'la', [1.0, 1.06, 0, 0], None)],
 [(23, '23', 'lua', [1.0, 1.08, 0, 0], (2, 2, 96, '')), (24, '24', 'lua', [1.0, 1.08, 0, 0], None)],
 [(25, '25', 'lua', [1.0, 1.06, 0, 0], (2, -2, 96, 'tl')), (26, '26', 'lua', [1.0, 1.08, 0, 0], None)],
 [(27, '27', 'bui', [1.0, 1.06, 0, 0], (3, 3, 54, 'bl')), (28, '28', 'la', [1.0, 1.06, 0, 0], (34, 2.5, 60, 'b'))],
 [(29, '29', 'bui', [1.0, 1.06, 0, 0], (62, 4, 36, 'bl')), (30, '30', 'bui', [1.0, 1.08, 0, 0], (2, -2, 96, ''))],
 [(31, '31', 'bui', [1.0, 1.08, 0, 0], None), (32, '32', 'sang', [1.0, 1.06, 0, 0], (2, 2, 52, 'br'))],
 [(33, '33', 'bui', [1.0, 1.08, 0, 0], (4, -4, 50, '')), (34, '34', 'bui', [1.0, 1.08, 0, 0], (4, -3, 56, 'tph'))],
 [(35, '35', 'bui', [1.0, 1.12, 0, 0], None), (36, '36b', 'la', [1.0, 1.06, 0, 0], (60, 3, 38, 'bl'))],
 [(37, '36p', 'lua', [1.0, 1.08, 0, 0], (8, -3, 84, ''))],
 [(38, '38', 'lua', [1.0, 1.06, 0, 0], (8, 3, 70, 'b')), (39, '39', 'lua', [1.0, 1.06, 0, 0], (3, -3, 60, ''))],
 [(40, '40', 'lua', [1.0, 1.06, 0, 0], None, ('can', 67, 38, 2.1)), (41, '41', '', [1.0, 1.08, 0, 0], (3, 3, 40, 'br'))],
 [(42, '42', '', [1.0, 1.1, 0, 0], None, ('can', 76, 55, 1.5)), (43, '43', '', [1.0, 1.06, 0, 0], (1.5, 1.5, 60, 'bl'), ('can', 73, 39.5, 1.2))],
 [(44, '44', '', [1.0, 1.05, 0, 0], (28, 2, 54, 'b')), (45, '45', '', [1.0, 1.05, 0, 0], (10, 4, 84, 'b'))],
 [(46, '46', '', [1.0, 1.08, 0, 0], None), (47, '47', 'sang', [1.0, 1.1, 0, 0], (42, 3, 30, 'b'))],
 [(48, '48', 'la', [1.0, 1.06, 0, 0], (2, 3, 32, 'br')), (49, '49', 'la', [1.0, 1.06, 0, 0], (3, -3, 94, ''))],
]
RONG = {'18p': '18', '36p': '36'}      # khung cả trang dùng tranh đứng, màn rộng dùng tranh ngang
def khung(n, tranh, hat, may, bong, chu=None):      # chu: từ bay trong tranh (chữ, x %, y %, cỡ em), vì tranh vẽ không có chữ
    if n is None: return dict(tranh=tranh, rong=RONG.get(tranh, ''), hat=hat, may=may)
    b, t = B[n]; k = dict(tranh=tranh, rong=RONG.get(tranh, ''), hat=hat, may=may, t=round(t['t'] - T0, 2), e=round(t['e'] - T0, 2), vai=b['w'])
    if chu: k['chu'] = chu
    if b.get('a'): k.update(en=b['a'][0], vi=b['a'][1], q=round(t['q'] - T0, 2), w=t['w'], bong=bong)
    return k
json.dump(dict(ten=K['title'], tieng='ep01/tieng.mp3', bia='bia', trang=[[khung(*k) for k in p] for p in TRANG]), open(os.path.join(G, 'ep01/truyen.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(TRANG), 'trang')
CUOI = max(B[k[0]][1]['e'] for p in TRANG for k in p if k[0] is not None)      # tiếng cắt tới hết nhịp cuối cùng đã có tranh, nhỏ dần nửa giây cuối
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', G + '/../audio/ep01/a.mp3', '-t', f'{CUOI + .1:.2f}', '-af', f'afade=t=out:st={CUOI - .5:.2f}:d=0.6', '-b:a', '96k', G + '/ep01/tieng.mp3'], check=True); print('tiếng', CUOI, 'giây')
