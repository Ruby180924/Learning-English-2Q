#!/usr/bin/env python3
"""Ghép kịch bản và mốc tiếng đã có của tập 1 thành truyện tranh lật trang: ra ep01/truyen.json.
Sửa trang, khung, chỗ đặt bóng thoại ở TRANG rồi chạy lại: python3 truyen/dung.py (mức Starter, ep01/) hoặc python3 truyen/dung.py b (mức Intermediate, ep01b/)"""
import json, os, subprocess, sys
G = os.path.dirname(os.path.abspath(__file__)); D = lambda p: json.load(open(os.path.join(G, '..', p), encoding='utf-8'))
LV = 'b' if 'b' in sys.argv[1:] else 'a'; TAP = next((x for x in sys.argv[1:] if x in '2345678'), '1'); EP = 'ep0' + TAP      # tập 2 trở đi: python3 truyen/dung.py 2 [b], trang xếp ở trang02.py, trang03.py…
RA = EP + {'a': '', 'b': 'b'}[LV]; K, T = D(f'content/{EP}{LV if LV == "a" else ""}.json'), D(f'audio/{EP}/{LV}.json')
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

 [(50, '50', 'la', [1.0, 1.07, 0, 0], None), (51, '51', 'la', [1.0, 1.05, 0, 0], (30, -3, 68, 'tl'))],
 [(52, '52', 'sang', [1.0, 1.07, 0, 0], (3, -3, 94, '')), (53, '53', 'la', [1.0, 1.08, 0, 0], (4, -4, 60, ''))],
 [(54, '54', 'sang', [1.0, 1.06, 0, 0], (45, -3, 54, 'tl')), (55, '55', 'la', [1.0, 1.06, 0, 0], None)],
 [(56, '56', 'sang', [1.0, 1.05, 0, 0], (2, 2, 56, 'bl')), (57, '57', 'sang', [1.0, 1.1, 0, 0], None)],
 [(58, '58p', 'sang', [1.0, 1.06, 0, 0], (22, -2.5, 75, 'tl'))],
 [(59, '59', 'la', [1.0, 1.08, 0, 0], (4, -4, 60, '')), (60, '60', 'bui', [1.0, 1.06, 0, 0], (2, -2, 96, ''))],
 [(61, '61', 'bui', [1.0, 1.06, 0, 0], (2, -3, 46, 'tph')), (62, '62', 'bui', [1.0, 1.12, 0, 0], None)],
 [(63, '63', 'sang', [1.0, 1.05, 0, 0], (50, -2, 49, '')), (64, '64', 'sang', [1.0, 1.06, 0, 0], (47, -3, 52, 'tl'))],
 [(65, '65', 'bui', [1.0, 1.08, 0, 0], None), (66, '66', 'sang', [1.0, 1.05, 0, 0], (56, -3, 43, 'tl'))],
 [(67, '67', 'mua', [1.0, 1.05, 0, 0], None), (68, '68', 'mua', [1.0, 1.06, 0, 0], (48, -3, 51, 'tl'))],
]
M1, M2 = [1.0, 1.07, 0, 0], [1.0, 1.1, 0, 0]
TRANG_B = [
 [(0, '00', 'bui', M2, (3, -4, 94, '')), (1, '01', 'bui', M1, (16, -3, 81, 'tl'))],
 [(2, '02', 'bui', M1, (3, -3, 82, 'tph')), (3, '03', 'bui', M1, (3, -3, 94, 'tl'))],
 [(4, '04', 'sang', M1, (3, -3, 94, 'tl')), (5, '05', 'sang', M1, (36, -3, 62, 'tl'))],
 [(6, '06', 'la', M2, (3, 4, 66, '')), (7, '07', 'bui', M1, (3, -4, 94, ''))],
 [(8, '08', 'la', M1, (3, -4, 94, '')), (9, '09', 'bui', M2, (4, -4, 84, 'tl'))],
 [(10, '10', 'bui', [1.08, 1.0, 0, 0], (16, -3, 81, 'tph')), (11, '11', '', [1.0, 1.15, 0, 0], (3, -3, 94, ''))],
 [(12, '12', 'bui', M1, (3, -3, 88, 'tl')), (13, '13', 'sang', M1, (52, 4, 44, 'bl'))],
 [(14, '14', 'lua', M1, (2, 2, 96, '')), (15, '15', 'lua', M1, (2, 3, 40, 'bl'))],
 [(16, '16', 'bui', M1, (2, -2, 96, '')), (17, '17', 'bui', M1, (3, 3, 50, 'bl'))],
 [(18, '18', 'la', M1, (2, -2.5, 68, 'tph')), (19, '19', 'bui', M1, (2, -3, 64, ''))],
 [(20, '20', 'bui', M1, (35, -2.5, 63, 'tl')), (21, 'ep01/hinh/36', 'lua', M1, (3, -3, 94, ''))],
 [(22, '22', 'lua', M1, (28, -3, 69, 'tl')), (23, '23', 'lua', M1, (3, -3, 94, ''))],
 [(24, '24', 'la', M1, (3, 2.5, 48, 'br'), None, 82)],
 [(25, '25', 'la', M1, (3, -3, 94, '')), (26, '26', 'sang', M1, (3, -3, 94, ''))],
 [(27, '27p', 'sang', M1, (16, -2.5, 81, 'tl'))],
 [(28, '28', 'sang', M2, (3, -3, 94, '')), (29, '29', 'sang', M1, (3, -3, 94, ''))],
 [(30, '30', 'la', M1, (3, -3, 78, 'tl')), (31, '31', 'la', M1, (18, -3, 79, 'tph'))],
 [(32, '32', 'bui', M1, (3, -3, 94, 'tl')), (33, '33', 'mua', M1, (26, -2, 72, 'tph'))],
]
RONG = {'58p': '58', '18p': '18', '36p': '36', '27p': '27', 'ep01/hinh/36p': 'ep01/hinh/36'}
if LV == 'b': TRANG = TRANG_B      # khung cả trang dùng tranh đứng, màn rộng dùng tranh ngang
if TAP != '1': sys.path.insert(0, G); M = __import__('trang0' + TAP); TRANG = M.TRANG_B if LV == 'b' else M.TRANG; RONG.update(M.RONG)
def khung(n, tranh, hat, may, bong, chu=None, lech=None):      # n: nhịp, hoặc (nhịp đầu, nhịp cuối) khi một tranh dùng cho mấy nhịp liền; chu: từ bay trong tranh (chữ, x %, y %, cỡ em), vì tranh vẽ không có chữ
    if n is None: return dict(tranh=tranh, rong=RONG.get(tranh, ''), hat=hat, may=may)
    n, cuoi = n if isinstance(n, tuple) else (n, n); b, t = B[n]; k = dict(tranh=tranh, rong=RONG.get(tranh, ''), hat=hat, may=may, t=round(t['t'] - T0, 2), e=round(B[cuoi][1]['e'] - T0, 2), vai=b['w'])
    if chu: k['chu'] = chu
    if lech: k['lech'] = lech      # tranh ngang nằm trọn trang đứng: chỗ cần thấy, phần trăm từ trái
    c = b.get(LV)
    if c: k.update(en=c[0], vi=c[1], q=round(t['q'] - T0, 2), w=t['w'], bong=bong)
    return k
json.dump(dict(ten=K['title'], tieng=f'{RA}/tieng.mp3', bia='bia' if LV == 'a' else EP + '/hinh/bia', trang=[[khung(*k) for k in p] for p in TRANG]), open(os.path.join(G, RA + '/truyen.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(TRANG), 'trang')
CUOI = max(B[k[0][1] if isinstance(k[0], tuple) else k[0]][1]['e'] for p in TRANG for k in p if k[0] is not None)      # tiếng cắt tới hết nhịp cuối cùng đã có tranh, nhỏ dần nửa giây cuối
if LV == 'b': sys.exit()      # trong app dùng thẳng audio/<tập>/b.mp3
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{G}/../audio/{EP}/{LV}.mp3', '-t', f'{CUOI + .1:.2f}', '-af', f'afade=t=out:st={CUOI - .5:.2f}:d=0.6', '-b:a', '96k', f'{G}/{RA}/tieng.mp3'], check=True); print('tiếng', CUOI, 'giây')
