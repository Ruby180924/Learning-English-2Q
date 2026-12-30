"""Bản đồ âm thanh: cảnh nào có tiếng gì. Tiếng thật lấy ở BigSoundBank (CC0), tên tệp = mã trên trang đó. Thêm cảnh mới thì thêm một mục ở đây.
CANH[cảnh] = nen: tiếng nền kéo dài [(tệp, (từ, đến) giây, độ to dB)] · diem: tiếng lẻ [(tệp, đoạn, dB, [thời điểm: dưới 1 là tỉ lệ độ dài cảnh, từ 1 trở lên là giây])] · vang: độ vang của lời
HIEU_UNG[tên sfx trong kịch bản] = [(tệp, đoạn, dB, lệch giây so với đầu câu, (vào, ra) tuỳ chọn)]"""
import os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); tep = lambda f: f'{H}/tieng/{f}.mp3'
NEN, TIENG = 7, 2  # chỉnh chung cho mọi cảnh (dB): tiếng nền, tiếng hành động
CHO = dict(quan=-.12, queenie=.14, mother=-.10, envoy=.16, smith=-.12, farmer=.14, foe=.18)  # chỗ đứng trái, phải
CANH = dict(
    museum=dict(vang='bao_tang', nen=[('sanh', (0, 30), -50)], diem=[]),
    village=dict(nen=[('suoi', (4, 40), -40), ('chim', (20, 60), -43)], diem=[('ga-gay', (0, 1.9), -38, [.6]), ('ga-mai', (0, 3.2), -42, [.34, .74]), ('vit', (2, 6), -44, [.55])]),
    forge=dict(vang='lo_ren', nen=[('lua', (2, 34), -37)], diem=[]),
    feast=dict(nen=[('dam-dong', (5, 60), -43), ('chim', (70, 110), -45)], diem=[('ga-mai', (0, 3.2), -44, [.5])]),
    field=dict(nen=[('lua-lon', (10, 60), -39), ('gio', (3, 40), -42)], diem=[]),
    peak=dict(vang='nui', nen=[('gio', (30, 70), -39)], diem=[('chim', (100, 106), -44, [.2])]),
    dawn=dict(nen=[('suoi', (50, 100), -41), ('chim-sang', (20, 80), -41)], diem=[('ga-gay', (0, 1.9), -37, [.6])]))
HIEU_UNG = dict(
    gong=[('cong', (0, 5), -25, -.05, .005, 3)],
    neigh=[('ngua-hi', (0, 3.1), -23, .15)],
    gallop=[('ngua-hi2', (0, 1.6), -23, -.1), ('ngua-phi', (1, 9), -26, .5, .4, 2.5), ('phun-lua', (0, 2.6), -25, 2.1, .2, 1.4)],
    clang=[('de', (0, 4.6), -27, 0)],
    munch=[('nhai', (3, 8), -31, .3)],
    crack=[('gay', (0, 1.2), -23, .55, .002, .5)],
    cheer=[('reo', (0, 4.2), -28, .3)],
    fly=[('vut', (0, .8), -26, .1), ('gio', (8, 14), -30, .2, 1.2, 3)],
    whoosh=[('vut-tram', (0, 1.6), -25, 0)],
    thunder=[('sam', (.2, 5), -24, 0, .05, 2), ('mua', (4, 12), -33, .6, 1.5, 2)],
    sparkle=[('lap-lanh', (0, 1.6), -30, .1)], grow=[('lon-len', (0, 2.8), -29, 0)], portal=[('cong-phep', (0, 2.8), -27, 0)])
_n = {}
def nhac(kind, rd, L):
    """nhạc của cảnh: tools/voice/nhac/<tên>.mp3, ngắn hơn cảnh thì lặp nối mềm"""
    if kind not in _n: _n[kind] = rd(f'{H}/nhac/{kind}.mp3', 2)
    x = _n[kind]; n = x.shape[1]; S = 3 * 44100
    if n >= L: return x[:, :L]
    y = np.zeros((2, L + n)); k = 0; w = np.linspace(0, 1, S)
    while k < L: z = x.copy(); (k and z.__setitem__((slice(None), slice(0, S)), z[:, :S] * w)); z[:, -S:] *= w[::-1]; y[:, k:k + n] += z; k += n - S
    return y[:, :L]
