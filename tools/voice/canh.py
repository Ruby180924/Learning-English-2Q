"""Bản đồ âm thanh: cảnh nào có tiếng gì. Tiếng đều là bản thu thật, giấy phép CC0; tệp nào lấy ở đâu ghi trong tieng/NGUON.md. Thêm cảnh mới thì thêm một mục ở đây.
CANH[cảnh] = nen: tiếng nền kéo dài [(tệp, (từ, đến) giây, độ to dB)] · diem: tiếng lẻ [(tệp, đoạn, dB, [thời điểm: dưới 1 là tỉ lệ độ dài cảnh, từ 1 trở lên là giây])] · vang: độ vang của lời
HIEU_UNG[tên sfx trong kịch bản] = [(tệp, đoạn, dB, lệch giây so với đầu câu, (vào, ra) tuỳ chọn)]. Câu nào trong kịch bản có ô sfxt thì lệch giây tính từ mốc đó: đúng lúc đồi mọc, sóng vỡ, Hush nuốt... nên để gần 0
MUA, NUOC: hai lớp tự chạy theo kịch bản: việc rain=0|1 và mực nước (o='water', level) trong ô do. Hình có mưa thì tiếng có mưa, nước rút thì tiếng nước nhỏ dần.

RIENG[tập]: những gì chỉ tập đó có. Câu đánh số từ 0 cho cả phim; mốc ghi như trong kịch bản: s giây từ đầu câu · tu từ lúc cất tiếng · chu=(từ thứ mấy ở mức a, ở mức b) thêm tu để lệch · het từ lúc nói xong · at tỉ lệ độ dài câu
  canh  {cảnh thứ mấy: sửa vài ô của CANH; mua, nuoc = to nhỏ thêm mấy dB; noi = lời phải nổi trên nền mấy dB, không ghi thì 13}
  hieu  {câu số hoặc tên sfx: danh sách như HIEU_UNG}
  them  [(câu, mốc, tệp, đoạn, dB, (vào, ra))]            tiếng thêm, không cần ghi trong kịch bản
  nhac  [(câu, mốc, bản nhạc | None | '', dB, giây chuyển)]  nhạc chạy theo danh sách này thay cho ô music của cảnh: tên bản = đổi sang bản đó từ đầu · '' = giữ bản đang chạy, chỉ to nhỏ · None = tắt
  nen   [(câu, mốc, dB, giây chuyển)]                        kéo to nhỏ mọi tiếng nền (kể cả mưa, nước): lặng đi khi Hush nuốt tiếng, dâng lên khi bão mạnh
  giong {câu: dB}, vang {câu: độ vang}                       một câu to hơn, vang hơn các câu khác"""
import os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); tep = lambda f: f'{H}/tieng/{f}.mp3'
NEN, TIENG = 7, 2  # chỉnh chung cho mọi cảnh (dB): tiếng nền, tiếng hành động
CHO = dict(quan=-.12, queenie=.14, mother=-.10, envoy=.16, smith=-.12, farmer=.14, foe=.18, sontinh=-.16, thuytinh=.18, minuong=-.08,
           lang=-.10, prince1=.16, prince2=-.16, antiem=-.10, leloi=.12, kimquy=.08, fisher=-.14)  # chỗ đứng trái, phải
CANH = dict(
    museum=dict(vang='bao_tang', nen=[('sanh', (0, 30), -50)], diem=[]),
    village=dict(nen=[('suoi', (4, 40), -40), ('chim', (20, 60), -43)], diem=[('ga-gay', (0, 1.9), -38, [.6]), ('ga-mai', (0, 3.2), -42, [.34, .74]), ('vit', (2, 6), -44, [.55])]),
    forge=dict(vang='lo_ren', nen=[('lua', (2, 34), -37)], diem=[]),
    feast=dict(nen=[('dam-dong', (5, 60), -43), ('chim', (70, 110), -45)], diem=[('ga-mai', (0, 3.2), -44, [.5])]),
    field=dict(nen=[('lua-lon', (10, 60), -39), ('gio', (3, 40), -42)], diem=[]),
    peak=dict(vang='nui', nen=[('gio', (30, 70), -39)], diem=[('chim', (100, 106), -44, [.2])]),
    dawn=dict(nen=[('suoi', (50, 100), -41), ('chim-sang', (20, 80), -41)], diem=[('ga-gay', (0, 1.9), -37, [.6])]),
    palace=dict(vang='san', nen=[('chuong-gio', (0, 23), -46), ('chim', (30, 90), -46), ('dam-dong', (12, 60), -50)], diem=[]),
    gate=dict(vang='san', nen=[('chim-sang', (20, 80), -43), ('suoi', (50, 100), -45)], diem=[('ech', (0, 6), -46, [.06])]),
    flood=dict(vang='troi', noi=10, nen=[('gio-bao', (0, 44), -38), ('song-bien', (0, 59), -39)], diem=[]),
    dike=dict(nen=[('suoi', (10, 60), -42), ('chim', (20, 60), -42)], diem=[('ech', (0, 6), -46, [.2]), ('vit', (2, 6), -45, [.6])]),
    # tập 3
    bosong=dict(nen=[('suoi', (10, 60), -41), ('chim', (20, 60), -43)], diem=[('vit', (2, 6), -45, [.45])]),
    # tập 4: bờ sông hôm nay, sân vua, đảo hoang lúc hoàng hôn, ban ngày, ruộng dưa, bến thuyền
    bank=dict(nen=[('suoi', (4, 60), -41), ('chim', (20, 60), -43)], diem=[]),
    court=dict(vang='san', nen=[('dam-dong', (5, 60), -46), ('chim', (70, 110), -46)], diem=[('ga-mai', (0, 3.2), -45, [.5])]),
    dusk=dict(vang='troi', nen=[('song-bien', (0, 59), -41), ('gio', (3, 40), -45)], diem=[]),
    island=dict(vang='troi', nen=[('song-bien', (0, 59), -42), ('gio', (30, 70), -47)], diem=[]),
    melons=dict(vang='troi', nen=[('song-bien', (0, 59), -43), ('gio', (30, 70), -47)], diem=[]),
    shore=dict(vang='troi', nen=[('song-bien', (0, 59), -41), ('dam-dong', (12, 60), -49)], diem=[]),
    lakeside=dict(nen=[('suoi', (50, 100), -44), ('chim-sang', (20, 80), -43)], diem=[]),
    # tập 5: hồ hôm nay, sông đêm, nhà tranh có lửa, gốc đa đêm, thuyền rồng, Hồ Gươm
    lake=dict(nen=[('suoi', (50, 100), -43), ('chim-sang', (20, 80), -43)], diem=[('ech', (0, 6), -47, [.5])]),
    river=dict(nen=[('suoi', (10, 60), -41)], diem=[('ech', (0, 6), -44, [.1, .6])]),
    hut=dict(nen=[('lua', (2, 34), -42)], diem=[('ech', (0, 6), -50, [.3])]),
    banyan=dict(vang='troi', nen=[('gio', (3, 40), -45)], diem=[('ech', (0, 6), -47, [.2, .7])]),
    kingboat=dict(vang='troi', nen=[('suoi', (10, 60), -41), ('chuong-gio', (0, 23), -49), ('dam-dong', (12, 60), -51)], diem=[]),
    swordlake=dict(nen=[('suoi', (50, 100), -44), ('chim', (20, 60), -43), ('dam-dong', (12, 60), -52)], diem=[]))
MUA = [('mua-to', (0, 45), -37), ('mua-giot', (0, 31), -42)]
NUOC = [('nuoc-lu', (0, 39), -41)]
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
    thunder=[('sam', (.2, 5), -24, 0, .05, 2)],
    sparkle=[('lap-lanh', (0, 1.6), -30, .1)], grow=[('lon-len', (0, 2.8), -29, 0)], portal=[('cong-phep', (0, 2.8), -27, 0)],
    rain=[('sam-ren', (0, 9), -30, 0, .3, 5)],
    rumble=[('dat-rung', (.5, 5), -23, -.1, .15, 2.4), ('da-roi', (0, 3.4), -31, .3, .05, 1.4)],
    splash=[('toe-lon', (.3, 3.3), -23, -.03, .003, 1.2)],
    trumpet=[('voi', (2.42, 4.15), -25, -.04, .03, .3)],
    snore=[('ngay', (.2, 1.7), -30, 0, .05, .1)],
    gulp=[('nuot', (0, 1.1), -22, -.6, .02, .1)],
    crow=[('ga-gay', (0, 1.9), -20, -.03, .005, .2), ('ga-gay', (0, 1.9), -34, .33, .01, .3), ('ga-gay', (0, 1.9), -40, .66, .01, .3)],
    burp=[('o', (.22, 1.95), -22, 0, .01, .1)])
RIENG = dict(
    ep01=dict(
        canh={6: dict(mua=1)},
        nhac=[(0, dict(s=0), 'wonder', 0, .4), (4, dict(s=0), '', -9, .25), (5, dict(s=0), '', 2, .6), (5, dict(het=.1), None, 0, .9),
              (6, dict(s=0), 'village', 0, .8), (8, dict(s=0), '', -6, .8), (9, dict(het=0), '', -4, .6), (10, dict(s=0), None, 0, .15), (10, dict(tu=.2), 'forge', -3, .5), (11, dict(s=0), None, 0, .12), (12, dict(s=0), 'village', 0, .5), (13, dict(tu=0), '', 3, .4),
              (14, dict(s=0), 'forge', 1, .3), (15, dict(tu=.3), '', -4, .5),
              (16, dict(s=0), 'happy', 0, .4), (19, dict(tu=0), '', 4, 1.2), (19, dict(chu=(5, 5), tu=-.12), None, 0, .06), (20, dict(s=0), 'happy', -3, .5), (20, dict(chu=(6, 3)), '', 2, .8),
              (21, dict(s=0), 'battle', 1, .3), (23, dict(s=.5), None, 0, .08), (24, dict(chu=(2, 1)), 'battle', 0, .25), (25, dict(tu=0), '', 3, .5),
              (26, dict(s=0), 'peak', -1, 1.0), (27, dict(s=0), '', -4, .8), (28, dict(tu=0), '', 3, 1.0),
              (29, dict(s=0), 'village', 0, 1.0), (32, dict(s=0), '', -7, .3), (33, dict(s=0), None, 0, .5)],
        nen=[(11, dict(s=0), -14, .12), (12, dict(s=0), 0, .8), (23, dict(s=.55), -9, .15), (24, dict(tu=0), 0, .6), (33, dict(s=0), 0, .4)]),
    ep01a=dict(  # Thánh Gióng, mức Beginner, kịch bản mới: 69 nhịp, số nhịp tính cả nhịp không lời. Tiếng động kể chuyện nên to hơn các tập cũ, đặt chủ yếu ở nhịp im
        canh={0: dict(diem=[]), 1: dict(diem=[('ga-mai', (0, 3.2), -44, [.42])]), 2: dict(noi=11), 3: dict(diem=[]), 4: dict(noi=11), 5: dict(diem=[]), 6: dict(diem=[]), 7: dict(diem=[], mua=1)},
        them=[
            # bảo tàng: gõ nhầm mai rùa, tiếng trống bị nuốt
            (0, dict(s=.3), 'ngay', (.2, 1.7), -35, (.05, .1)), (0, dict(s=2.85), 'moc', (0, .2), -20, (.001, .05)), (0, dict(s=3.25), 'moc', (0, .2), -19, (.001, .05)),
            (1, dict(s=.36), 'moc', (0, .2), -27, (.001, .05)), (1, dict(s=.42), 'dat-rung', (1, 1.5), -33, (.01, .3)),
            (4, dict(s=1.45), 'trong-dong', (0, .42), -20, (.002, .1)), (4, dict(s=1.85), 'trong-dong', (.94, 1.64), -18, (.002, .03)), (4, dict(s=1.85), 'cong', (0, .7), -31, (.002, .03)), (4, dict(s=2.5), 'nuot', (0, 1.1), -19, (.02, .1)),
            (6, dict(s=.44), 'nuot', (0, 1.1), -22, (.02, .1)), (6, dict(s=.88), 'nuot', (0, 1.1), -20, (.02, .1)), (6, dict(s=1.75), 'bung-keu', (0, 1.9), -25, (.05, .2)),
            (8, dict(het=-.35), 'cong-phep', (0, 2.8), -25, (.05, .8)), (9, dict(s=.1), 'gio', (8, 11), -27, (.4, 1.2)), (9, dict(s=.9), 'vut-tram', (0, 1.6), -27, (.05, .5)), (9, dict(s=1.45), 'ga-gay', (0, 1.9), -35, (.02, .3)),
            # làng: mẹ chờ con nói
            (11, dict(s=.15), 'ga-gay', (0, 1.9), -32, (.005, .2)), (11, dict(s=1.6), 'da-roi', (0, .7), -39, (.05, .3)), (11, dict(s=.4), 'tre', (0, 5), -37, (.8, 1.5)),
            (15, dict(s=.5), 'tho', (0, .77), -36, (.05, .1)), (15, dict(s=.8), 'tre', (3, 8.5), -33, (1, 1.2)), (15, dict(s=4.4), 'ngua-phi', (1.33, 6.5), -37, (1.2, 1.4)), (16, dict(s=.0), 'ngua-phi', (6.2, 8.2), -31, (.2, .7)), (16, dict(s=.35), 'ngua-hi2', (0, 1.6), -32, (.02, .4)),
            (17, dict(s=.1), 'ngua-hi2', (0, .9), -38, (.05, .4)), (17, dict(s=1.35), 'tho', (0, .77), -27, (.05, .1)), (18, dict(chu=(2, 2)), 'lap-lanh', (0, 1.6), -33, (.02, .5)),
            (19, dict(s=.5), 'keng', (.02, .5), -39, (.001, .3)), (19, dict(s=.52), 'moc', (0, .2), -31, (.001, .05)), (19, dict(s=1.2), 'chim', (100, 104), -38, (.5, 1.2)),
            (22, dict(s=1.97), 'keng', (0, 1.5), -23, (.001, .6)),
            # lò rèn: tiếng thìa thành tiếng búa
            *[(23, dict(s=a), 'de', (b, b + 1.0), d, (.002, .5)) for a, b, d in ((.02, .17, -20), (1.18, 1.38, -22), (2.35, 2.45, -22), (3.53, 3.66, -20))], *[(23, dict(s=a), 'xeo', (0, 1.6), -33, (.02, .6)) for a in (1.2, 3.55)], (23, dict(s=.3), 'phun-lua', (0, 2.6), -33, (.4, 1.2)),
            (24, dict(s=.7), 'ngua-hi2', (0, 1.0), -30, (.03, .3)), (24, dict(s=1.52), 'phun-lua', (0, .8), -24, (.01, .4)), (24, dict(s=1.6), 'xeo', (0, 2.2), -29, (.02, .8)), (24, dict(s=1.8), 'lon-len', (0, 1.2), -36, (.02, .4)),
            (26, dict(s=.75), 'bung-keu', (0, 1.3), -28, (.05, .2)), (26, dict(s=1.7), 'bung-keu', (.2, 2.1), -22, (.05, .2)), (27, dict(s=0), 'bung-keu', (1.2, 2.1), -30, (.05, .3)),
            # sân làng: ăn, lớn vụt
            (30, dict(s=.1), 'nhai', (3, 5.4), -30, (.05, .2)), (30, dict(s=2.4), 'nhai', (5, 9.4), -27, (.05, .4)), *[(30, dict(s=a), 'nuot', (0, 1.1), d, (.02, .1)) for a, d in ((.9, -28), (2.5, -26), (4.1, -24))],
            *[(30, dict(s=a), 'lon-len', (0, 1.3), d, (.02, .3)) for a, d in ((1.15, -30), (2.75, -28), (4.35, -25))], *[(30, dict(s=a), 'keng', (0, .5), -34, (.001, .3)) for a in (.5, 1.9, 2.3, 3.4, 3.7, 4.0, 5.1)], (30, dict(s=4.5), 'reo', (0, 3.4), -31, (.4, 1.6)),
            (31, dict(s=.45), 'o', (.22, 1.95), -28, (.01, .1)), (31, dict(s=2.5), 'moc', (0, .2), -20, (.001, .05)), (31, dict(s=2.5), 'dat-rung', (1, 1.6), -31, (.01, .4)),
            (33, dict(s=.7), 'giap', (0, 1.6), -25, (.002, .4)), (33, dict(s=1.6), 'giap', (.3, 1.4), -31, (.01, .4)), (33, dict(s=.2), 'gio', (30, 33), -37, (.5, 1)),
            (35, dict(s=.4), 'ngua-hi2', (0, 1.0), -35, (.05, .4)), (35, dict(s=1.5), 'trong-dong', (.9, 3.8), -36, (1, .4)), (35, dict(s=2.3), 'ngua-phi', (1.33, 3.6), -32, (.2, .4)), (36, dict(s=.1), 'trong-dong', (5.3, 7.6), -31, (.1, .5)), (36, dict(het=.1), 'ngua-hi', (0, 3.1), -25, (.05, .8)),
            # cánh đồng
            (37, dict(s=0), 'ngua-phi', (1.33, 5.6), -24, (.1, .5)), (37, dict(s=.2), 'ngua-hi', (0, 2.6), -28, (.05, .6)), (37, dict(s=1.65), 'phun-lua', (0, 3), -21, (.02, 1.2)), (37, dict(s=1.8), 'reo', (0, 2), -37, (.2, 1)),
            (39, dict(s=.95), 'de', (.17, 1.2), -22, (.002, .5)), (39, dict(s=1.53), 'de', (1.38, 2.1), -21, (.002, .3)), (39, dict(s=1.55), 'gay', (0, .6), -17, (.001, .1)), (39, dict(s=1.8), 'vut', (0, .5), -27, (.02, .2)), (39, dict(s=2.2), 'gio', (8, 11), -30, (.5, 1.2)),
            (40, dict(s=.5), 'bung-keu', (0, 1.6), -24, (.05, .2)), (40, dict(s=1.95), 'nuot', (0, 1.1), -17, (.02, .1)),
            # mất chữ: chỉ còn im lặng, tới tiếng hô CAN
            (47, dict(s=.56), 'trong-dong', (0, 3.4), -19, (.002, 1.2)), (47, dict(s=.56), 'cong', (0, 5), -28, (.002, 3)), (47, dict(s=.6), 'lap-lanh', (0, 3), -30, (.02, 1)),
            (48, dict(chu=(2, 2), tu=.62), 'dat-rung', (.5, 3), -22, (.05, 1.2)), (48, dict(chu=(2, 2), tu=.86), 'gay', (0, .6), -27, (.002, .2)), (48, dict(chu=(2, 2), tu=.9), 'da-roi', (0, 2.2), -30, (.05, 1)), (48, dict(chu=(2, 2), tu=.9), 'tre', (3, 5), -26, (.05, .8)),
            (49, dict(s=0), 'trong-dong', (5.3, 9.5), -25, (.02, 1)), (49, dict(s=.7), 'vut-tram', (0, 1.6), -22, (.05, .5)), (49, dict(s=.95), 'tre', (3, 6), -25, (.05, 1)), (49, dict(s=1.1), 'dat-rung', (1, 3), -29, (.05, 1.2)), (49, dict(s=2.7), 'phun-lua', (0, 3), -21, (.02, 1.2)), (49, dict(s=3.6), 'ngua-phi', (1.33, 4), -31, (.2, .8)), (49, dict(s=3.2), 'reo', (0, 4.2), -28, (.8, 1.4)),
            (50, dict(s=.7), 'o', (.22, 1.4), -31, (.01, .1)), (50, dict(s=1.6), 'ngua-hi2', (0, 1.6), -27, (.02, .3)), (50, dict(s=.2), 'tre', (6, 9), -36, (.5, 1)), (51, dict(het=.0), 'ngua-phi', (1.33, 4), -30, (.3, .8)),
            # đỉnh núi
            (52, dict(s=0), 'ngua-phi', (2.4, 4.4), -34, (.2, 1.2)), (52, dict(s=1.85), 'ngua-phi', (5.27, 5.8), -33, (.02, .2)), (52, dict(s=3.45), 'giap', (0, 1.6), -25, (.002, .5)), (52, dict(s=3.9), 'da-roi', (0, .5), -34, (.02, .3)),
            (53, dict(s=.3), 'tre', (3, 6.6), -38, (.8, 1)), (55, dict(s=.2), 'tre', (6, 8.4), -39, (.5, .8)), (55, dict(s=1.3), 'moc', (0, .2), -33, (.002, .05)), (55, dict(s=1.75), 'moc', (0, .2), -31, (.002, .05)), (55, dict(s=1.5), 'ngua-hi2', (0, 1), -36, (.05, .4)),
            (56, dict(s=.2), 'gio', (8, 13), -28, (.8, 2)), (56, dict(het=-.2), 'vut-tram', (0, 1.6), -28, (.1, .6)), (57, dict(s=.3), 'ngua-hi', (0, 3.1), -36, (.05, 1.4)),
            # về làng, tre vàng, mưa
            (59, dict(s=.1), 'tre', (3, 8), -33, (1, 1.4)), (59, dict(s=0), 'gio', (30, 34), -40, (.8, 1.4)), (60, dict(s=.2), 'ga-gay', (0, 1.9), -31, (.005, .2)),
            (62, dict(s=.4), 'tre', (3, 8.4), -34, (1, 1.4)), (62, dict(s=3.6), 'tho', (0, .77), -33, (.05, .1)), (63, dict(s=1.0), 'lap-lanh', (0, 3), -36, (.1, 1.2)),
            (65, dict(s=.2), 'tre', (6, 8.2), -38, (.4, .8)), (65, dict(s=1.45), 'lap-lanh', (0, 3), -28, (.02, 1)), (66, dict(chu=(5, 5)), 'lap-lanh', (0, 1.6), -33, (.02, .5)),
            (67, dict(s=.35), 'giot', (0, .25), -22, (.001, .05)), (67, dict(s=.75), 'giot', (0, .25), -24, (.001, .05)), (67, dict(s=.95), 'giot', (0, .25), -25, (.001, .05)), (67, dict(s=1.35), 'sam-ren', (.3, 9), -29, (.2, 5)),
            (68, dict(chu=(5, 5)), 'sam-no', (0, 6), -25, (.004, 3)), (68, dict(chu=(5, 5), tu=.05), 'trong-dong', (.94, 3.4), -27, (.01, 1.2))],
        nhac=[(0, dict(s=0), 'wonder', -5, .4), (0, dict(s=2.5), '', -13, .3), (1, dict(s=0), '', -3, .5), (4, dict(s=1.1), '', -14, .3), (4, dict(s=2.45), None, 0, .06), (7, dict(s=0), 'wonder', -8, .8), (8, dict(tu=0), '', 1, 1.0), (9, dict(s=1.4), None, 0, 1.0),
              (10, dict(s=.1), 'village', -2, 1.2), (12, dict(s=0), '', -6, .8), (13, dict(chu=(3, 3)), '', -11, 1.2), (14, dict(s=0), '', -15, 1.0), (15, dict(s=.2), None, 0, 1.6), (18, dict(chu=(2, 2)), 'village', 0, .3), (19, dict(s=0), '', -9, .6), (20, dict(s=0), '', -4, .6), (22, dict(s=.8), None, 0, .8),
              (23, dict(s=.02), 'forge', 1, .1), (24, dict(s=.15), None, 0, .25), (25, dict(s=0), 'forge', -9, .8), (26, dict(s=.6), None, 0, .4),
              (27, dict(s=.1), 'happy', 0, .3), (30, dict(s=0), '', 2, 1.0), (30, dict(s=4.2), '', 4, .6), (31, dict(s=.1), None, 0, .12), (32, dict(s=.15), 'happy', 0, .3), (33, dict(s=0), '', -2, .5), (33, dict(s=2.4), '', -11, .8), (34, dict(s=0), '', -16, .6), (35, dict(s=.1), None, 0, 1.0),
              (36, dict(het=.0), 'battle', 0, .25), (37, dict(s=0), '', 2, .3), (38, dict(s=0), '', -3, .3), (39, dict(s=0), '', 2, .3), (39, dict(s=1.55), '', -9, .1), (40, dict(s=0), '', -12, .5), (40, dict(s=2.0), '', -19, .5), (41, dict(chu=(2, 2)), None, 0, .7),
              (47, dict(s=.6), 'battle', 2, .5), (48, dict(s=.1), '', -3, .3), (49, dict(s=0), '', 4, .4), (50, dict(s=0), '', -7, .8), (51, dict(s=0), '', -6, .5), (51, dict(het=.1), None, 0, 1.2),
              (52, dict(s=.2), 'peak', -1, 1.6), (53, dict(s=0), '', -6, 1.2), (54, dict(s=0), '', -9, .8), (55, dict(s=0), '', -5, .8), (56, dict(tu=0), '', 3, 1.0), (57, dict(s=.8), '', -3, 1.2), (58, dict(s=0), '', -11, .6), (58, dict(het=0), '', -4, .8), (59, dict(s=.4), None, 0, 2.2),
              (60, dict(s=.3), 'dawn', -5, 1.5), (61, dict(s=0), '', -9, .6), (62, dict(s=.2), '', -12, .8), (62, dict(s=3.6), '', -3, 1.4), (63, dict(s=0), '', -8, .6), (65, dict(s=0), '', -4, .6), (66, dict(tu=0), '', 0, .6), (67, dict(s=.3), None, 0, .15), (67, dict(s=1.6), 'storm', -6, .8), (68, dict(s=0), '', -7, .4), (68, dict(het=.1), '', 3, .5)],
        nen=[(4, dict(s=2.5), -12, .1), (7, dict(s=0), 0, .6), (13, dict(chu=(3, 3)), -4, 1), (15, dict(s=.2), -8, .8), (18, dict(s=0), -8, .3), (19, dict(s=.4), 0, .8), (22, dict(s=1), -6, .5), (23, dict(s=0), 0, .05), (31, dict(s=.1), -10, .15), (32, dict(s=0), 0, .4), (34, dict(s=0), -10, .8), (36, dict(s=0), 0, .8),
             (39, dict(s=1.6), -5, .3), (41, dict(s=0), -9, .5), (41, dict(chu=(2, 2), tu=.1), -60, .6), (47, dict(s=.5), 0, .3), (52, dict(s=0), 0, .4), (53, dict(s=0), -5, 1), (58, dict(s=0), -8, .6), (59, dict(s=0), 0, .4), (62, dict(s=0), -4, .6), (63, dict(s=0), 0, .6), (67, dict(s=1.3), 2, .8)],
        vang={41: 'vong_san', 47: 'vong_san', 58: 'vong'}, giong={5: 3, 34: 1.5}),
    ep02=dict(
        canh={0: dict(noi=11, nen=[('gio-bao', (18, 44), -46)], diem=[('ech', (0, 6), -43, [.3, .7])], mua=2, nuoc=-6), 2: dict(vang='san'), 4: dict(mua=2, nuoc=0), 5: dict(mua=-2)},
        hieu={4: [('trong-dong', (0, 3.4), -23, -.02, .003, 1.6), ('cong', (0, 5), -34, -.02, .005, 3)],  # trống đồng thật, ba tiếng mở màn
              'gong': [('trong-dong', (1.02, 2.05), -21, 0, .003, .5), ('cong', (0, 5), -33, 0, .005, 3)],
              6: [('dat-rung', (.5, 2.6), -25, -.1, .1, 1.3), ('lon-len', (.9, 2.2), -30, -.05, .05, .3), ('da-roi', (2.8, 4.6), -34, .35, .03, .6)],  # quả đồi tí hon
              7: [('song-bien', (14.2, 19.5), -27, -1.6, 1.3, 1.6), ('toe-lon', (.3, 3.3), -21, -.02, .003, 1.2), ('toe-nuoc', (.27, 2.2), -26, .16, .003, .8)],
              16: [('voi', (.12, 1.35), -25, 0, .02, .2)],
              22: [('song-bien', (13.6, 18.5), -29, -1.1, .9, 1.4), ('toe-lon', (.3, 3), -24, 0, .003, 1.2)],
              23: [('sam-no', (0, 8.5), -21, 0, .004, 5)],
              24: [('sam-ren', (.3, 11), -27, -.1, .2, 6)],
              27: [('sam', (.2, 5), -24, 0, .02, 2), ('sam-no', (0, 6), -25, 1.0, .01, 3)],
              30: [('sam-ren', (.6, 3.2), -23, -1.0, .15, .1), ('nuot', (0, 1.1), -19, -.6, .02, .1)],  # đang sấm thì bị nuốt mất
              26: [('dat-rung', (.5, 7), -21, -.05, .1, 3), ('da-roi', (0, 5), -30, .25, .05, 1.6)]},
        them=[(8, dict(s=.12), 'toe-nuoc', (.9, 1.5), -36, (.02, .2)), (12, dict(chu=(0, 0), tu=.1), 'vut', (0, .5), -31, (.002, .1)),
              (12, dict(chu=(6, 8)), 'ga-mai', (0, 1.2), -33, (.02, .2)), (12, dict(chu=(10, 13)), 'ngua-hi2', (0, 1.6), -30, (.02, .3)),
              (15, dict(s=0), 'reo', (0, 1.2), -40, (.02, .6)), (16, dict(chu=(4, 5), tu=.55), 'ngay', (.2, 1.7), -33, (.05, .1)), (17, dict(het=.02), 'ngay', (4.2, 5.2), -31, (.05, .1)), (17, dict(s=0), 'ga-mai', (0, 3), -35, (.05, .5)),
              (21, dict(chu=(8, 12), tu=.3), 'reo', (0, 3.4), -31, (.05, 1.4)), (21, dict(chu=(8, 12), tu=.4), 'voi', (.12, 1.35), -30, (.02, .3)),
              (25, dict(chu=(4, 4), tu=.3), 'toe-nuoc', (.27, 2), -27, (.003, .8)), (26, dict(chu=(3, 1)), 'dat-rung', (3, 6), -27, (.3, 1.2)), (26, dict(het=.55), 'reo', (0, 3), -31, (.1, 1.4)),
              (28, dict(s=.05), 'dat-rung', (.5, 4), -26, (.1, 1.8)), (28, dict(chu=(3, 3)), 'da-roi', (0, 6), -29, (.05, 2)), (30, dict(het=-.5), 'bung-keu', (0, 1.9), -26, (.05, .2)),
              (33, dict(het=.1), 'chim', (100, 104), -40, (.4, 1.5)), (34, dict(chu=(6, 7), tu=-.1), 'sam-ren', (.3, 5), -31, (.2, 2.5)), (34, dict(chu=(8, 9), tu=-.1), 'toe-lon', (.3, 2.6), -27, (.003, 1)),
              (35, dict(chu=(3, 2)), 'da-roi', (4, 9), -33, (.05, 1.6))],
        nhac=[(0, dict(s=0), 'wonder', -5, .5), (2, dict(s=0), '', -2, 1.0), (3, dict(s=0), '', -7, .8), (3, dict(het=.3), None, 0, .5),
              (4, dict(s=.6), 'court', 0, 1.2), (6, dict(het=-.4), '', -8, .2), (7, dict(s=0), '', 0, .6), (7, dict(het=-.1), None, 0, .08), (8, dict(chu=(4, 5)), 'court', -5, 1.0), (10, dict(s=0), '', -7, .5), (10, dict(het=0), '', 1, 1.0),
              (11, dict(tu=0), 'contest', 0, .4), (12, dict(tu=0), '', 2, 3.0), (13, dict(s=0), None, 0, .08), (13, dict(chu=(1, 1)), 'contest', -5, .5), (14, dict(s=0), 'court', 2, .3), (15, dict(s=0), None, 0, .08), (15, dict(het=.05), 'court', 0, .3),
              (16, dict(s=0), 'dawn', -4, 1.2), (18, dict(s=0), 'contest', -4, .4), (19, dict(s=0), None, 0, .12), (20, dict(s=.55), 'dawn', 3, .3), (21, dict(s=0), '', -5, 1.0), (21, dict(chu=(7, 11), tu=.15), '', -20, .3), (21, dict(chu=(8, 12)), '', 4, .15),
              (22, dict(s=0), '', -8, 1.0), (22, dict(chu=(4, 5)), None, 0, .5), (23, dict(tu=0), 'storm', 0, .15),
              (24, dict(s=0), '', -4, .8), (24, dict(het=-.4), '', 1, .8), (25, dict(s=0), '', -5, .4), (26, dict(s=0), '', -3, .6), (26, dict(het=.1), '', 4, .3), (27, dict(s=0), '', -1, .4), (27, dict(het=-.3), '', 3, .3), (28, dict(s=0), '', 2, .4),
              (29, dict(s=0), '', -8, .6), (29, dict(het=0), '', 2, .5), (30, dict(s=.9), None, 0, .12),
              (33, dict(chu=(4, 7)), 'river', -9, 1.6), (34, dict(s=0), '', -3, 1.5), (34, dict(chu=(6, 7)), '', -9, .3), (34, dict(het=.4), '', 1, 1.0), (36, dict(s=0), '', -3, .5), (38, dict(s=0), 'wonder', -5, .8), (38, dict(chu=(8, 7), tu=-.6), '', 2, .6)],
        nen=[(6, dict(s=0), 0, .3), (15, dict(s=0), -10, .1), (15, dict(het=.1), 0, .4), (19, dict(s=0), -40, .15), (20, dict(s=.5), 0, .4), (21, dict(chu=(7, 11), tu=.15), -10, .3), (21, dict(chu=(8, 12)), 0, .3),
             (24, dict(s=0), -2, .3), (24, dict(chu=(4, 5)), 1, 2.4), (26, dict(het=.2), 2, .4), (27, dict(chu=(3, 3)), 3, 1.0), (28, dict(s=0), 0, .6), (29, dict(s=0), -4, .5), (29, dict(het=0), 3, .4), (30, dict(s=.95), -15, .1), (31, dict(s=.75), -22, .1), (31, dict(tu=0), 0, .05), (31, dict(het=-.1), -60, .3),
             (32, dict(s=.2), -14, 1.2), (33, dict(s=0), -12, 1.0), (34, dict(s=0), 0, .8)],
        giong={31: 3}, vang={16: 'vong_san', 31: 'vong'}))
import rieng_moi as _RM; RIENG.update(_RM.RIENG); CANH.update(_RM.CANH)  # tập 2 đến 5 bản mới
def canh(ep, j, s): return {**CANH.get(s['set'], {}), **RIENG.get(ep, {}).get('canh', {}).get(j, {})}  # tiếng của cảnh thứ j, đã sửa theo tập
def hieu(ep, i, b): R = RIENG.get(ep, {}).get('hieu', {}); f = b.get('sfx'); return (R.get(i) or R.get(f) or HIEU_UNG.get(f, [])) if f else []
_n = {}
def nhac(kind, rd, L):
    """nhạc của cảnh: tools/voice/nhac/<tên>.mp3, ngắn hơn cảnh thì lặp nối mềm"""
    if kind not in _n: _n[kind] = rd(f'{H}/nhac/{kind}.mp3', 2)
    x = _n[kind]; n = x.shape[1]; S = 3 * 44100
    if n >= L: return x[:, :L]
    y = np.zeros((2, L + n)); k = 0; w = np.linspace(0, 1, S)
    while k < L: z = x.copy(); (k and z.__setitem__((slice(None), slice(0, S)), z[:, :S] * w)); z[:, -S:] *= w[::-1]; y[:, k:k + n] += z; k += n - S
    return y[:, :L]
