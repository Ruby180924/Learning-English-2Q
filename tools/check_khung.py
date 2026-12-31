"""So một tập với khung chương trình (content/khung.json).

    python3 tools/check_khung.py ep03       soát một tập
    python3 tools/check_khung.py ep03 -v    in thêm các câu máy bắt được
    python3 tools/check_khung.py            soát chính tệp khung

SAI = lệch khung, phải sửa. NÊN XEM = máy ngờ, người đọc lại rồi quyết. Máy đếm bằng mẫu chữ nên chỉ gần đúng.
Lời thoại, tiếng, ảnh, cú pháp do tools/check_ep.py soát, tệp này chỉ soát phần dạy tiếng Anh."""
import json, os, re, sys

GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
CHOT = {'a': ['can / can', 'am / is / are + ', 'have / has', 'there is / there are', 'Where is'],
        'b': ['Quá khứ đơn', 'So sánh hơn', 'be going to', 'Quá khứ tiếp diễn', 'must / have to']}  # người dùng đã chốt


def doc(p):
    try:
        return json.load(open(os.path.join(GOC, p), encoding='utf-8'))
    except FileNotFoundError:
        return None


def phang(s):
    return str(s).replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')


def so_tu(s):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9']*", phang(s)))


class Khung:
    def __init__(k):
        k.d = doc('content/khung.json')
        if not k.d:
            sys.exit('Chưa có content/khung.json.')
        k.tap = {t['id']: t for t in k.d['tap']}
        k.nho = {}

    def mau(k, n, m):
        """các mẫu dò của điểm ngữ pháp tập n, mức m"""
        if (n, m) not in k.nho:
            thay = lambda p: re.sub(r'<(\w+)>', lambda x: k.d['nhom_tu'][x.group(1)], p)
            k.nho[n, m] = [re.compile(thay(p), re.I) for p in k.d['tap'][n - 1][m]['do']]
        return k.nho[n, m]

    def co(k, n, m, cau):
        return any(r.search(phang(cau)) for r in k.mau(n, m))

    def diem(k, n, m):
        return k.d['tap'][n - 1][m]['diem']


class So:
    """sổ ghi kết quả"""
    def __init__(s):
        s.dem = dict.fromkeys(('ĐẠT', 'NÊN XEM', 'SAI'), 0)

    def ghi(s, muc, chu, cau=()):
        s.dem[muc] += 1
        print(f'  {muc:<8} {chu}')
        for c in cau:
            print(f'             {c}')

    def neu(s, dung, dat, chua, muc='NÊN XEM', cau=()):
        s.ghi('ĐẠT' if dung else muc, dat if dung else chua, cau)

    def tong(s):
        print('\nTổng: ' + ', '.join(f'{v} {k}' for k, v in s.dem.items()) + '.')


# ---------- lấy câu tiếng Anh từ bài học
def cau_hoi(q, B, m):
    """câu tiếng Anh em nghe hoặc đọc trong một câu hỏi, chỗ trống đã điền đáp án đúng"""
    k = q.get('k')
    if k == 'pic':
        return B[q['b']][m][0] if q['b'] < len(B) else ''
    if k == 'mc':
        dap = str(q['o'][q['a']])
        cau = str(q['q'])
        return re.sub(r'_{2,}', dap, cau) if '__' in cau else cau + ' ' + dap
    if k == 'spell':
        return str(q.get('w', ''))
    return str(q.get('t', '')) if k in ('hear', 'tf', 'build') else ''


def cac_phan(L, B, m):
    """phần học ⇒ danh sách câu tiếng Anh"""
    g = lambda *a: [x for x in a if x]
    noi = [x['t'] for x in L['speak']['lines']]
    for t in L['speak']['call']['turns']:
        noi += g(t.get('q'), t.get('ok'), *(t.get('hint') or []))
    trang = [p['t'] for p in L['read']['pages']]
    viet = re.split(r'(?<=[.!?])\s+', str(L['write']['frame'].get('model', '')))
    return dict(nghe=g(*[cau_hoi(q, B, m) for q in L['listen']]), nói=noi,
                đọc=[c for t in trang for c in re.split(r'(?<=[.!?])\s+', t)], viết=g(*viet))


# ---------- soát một tập
def soat_tap(K, ma, chi_tiet):
    T = K.tap.get(ma)
    if not T:
        sys.exit(f'Khung không có tập "{ma}". Mã có từ ep01 đến ep{len(K.tap):02d}.')
    S, n = So(), T['so']
    print(f'{ma} · {T["en"]} · {T["vi"]} · bảo khí: {T["bao_khi"]["vi"]}')
    P, J = doc(f'content/{ma}.json'), doc(f'content/{ma}.lesson.json')
    if not P:
        S.ghi('NÊN XEM', f'Chưa có content/{ma}.json, chưa soát được phim.')
    if not J:
        S.ghi('NÊN XEM', f'Chưa có content/{ma}.lesson.json, chưa soát được bài học.')
    B = [b for c in (P or {}).get('scenes', []) for b in c['beats']]
    for m in 'ab':
        soat_muc(K, S, T, n, m, B, (J or {}).get(m), chi_tiet)
    S.tong()
    return S


def soat_muc(K, S, T, n, m, B, L, chi_tiet):
    k, ng = T[m], K.d['nguong']
    lech = 'NÊN XEM' if k.get('gan_dung') else 'SAI'
    print(f'\nMức {m}: {k["diem"]}')
    if B:
        trung = [f'{i}. {b[m][0]}' for i, b in enumerate(B) if K.co(n, m, b[m][0])]
        can, bao = ng['cau_moi_trong_phim'][m], f'Phim: {len(trung)} trên {len(B)} câu có điểm mới'
        if k.get('gan_dung'):
            bao += ' (điểm này máy đếm không chắc, nên đọc lại)'
        S.neu(len(trung) >= can, bao + f', cần từ {can}.', bao + f', cần từ {can}.', 'NÊN XEM' if trung else lech, trung if chi_tiet else ())
        for t, vd in k['on_phim']:
            c = [b[m][0] for b in B if K.co(t, m, b[m][0])]
            S.neu(c, f'Phim: {len(c)} câu nhắc lại điểm cũ của tập {t}, {K.diem(t, m)}.',
                  f'Phim: chưa thấy câu nào nhắc lại điểm cũ của tập {t}, {K.diem(t, m)}. Ví dụ: "{vd}"')
    if not L:
        return
    # tiêu đề phần ngữ pháp
    G = L['grammar']
    dau, than = phang(G.get('title', '')), phang(f'{G.get("rule", "")} {" ".join(map(str, L.get("goal", [])))}')
    r = re.compile(k['tieu_de'], re.I)
    S.neu(r.search(dau), f'Ngữ pháp: tiêu đề "{dau}" khớp khung.', f'Ngữ pháp: tiêu đề "{dau}" chưa khớp khung, khung ghi "{k["diem"]}".',
          'NÊN XEM' if r.search(than) else 'SAI')
    # điểm mới chạy qua các phần
    C = cac_phan(L, B, m)
    for ten, cau in C.items():
        c = [x for x in cau if K.co(n, m, x)]
        S.neu(c, f'Phần {ten}: {len(c)} câu có điểm mới.', f'Phần {ten}: không có câu nào dùng điểm mới.', lech, c if chi_tiet else ())
    # bài đọc
    tong = sum(so_tu(p['t']) for p in L['read']['pages'])
    muc_tieu = k['doc']['tu']
    do_lech = (tong - muc_tieu) / muc_tieu
    S.neu(abs(do_lech) <= ng['lech_so_tu_doc'], f'Bài đọc: {tong} từ, khung ghi {muc_tieu}.',
          f'Bài đọc: {tong} từ, khung ghi {muc_tieu}, lệch {round(abs(do_lech) * 100)}%.')
    if m == 'a':
        dai = [i + 1 for i, p in enumerate(L['read']['pages']) if so_tu(p['t']) > 30]
        if dai:
            S.ghi('NÊN XEM', f'Bài đọc: trang {", ".join(map(str, dai))} dài hơn 30 từ.')
    # bài viết
    F = L['write']['frame']
    if F.get('need'):
        S.neu(F['need'] >= k['viet']['cau'] - 1, f'Bài viết: yêu cầu {F["need"]} câu, khung ghi {k["viet"]["cau"]}.',
              f'Bài viết: yêu cầu {F["need"]} câu, khung ghi {k["viet"]["cau"]}.')
    da_hoc = {w for t in K.d['tap'][:n] for w in t[m].get('dong_tu_bqt', [])}
    la = sorted({w for w in re.findall(r"[a-z']+", phang(F.get('model', '')).lower()) if re.fullmatch(K.d['nhom_tu']['V2'], w)} - da_hoc)
    la = [w for w in la if not re.fullmatch(K.d['nhom_tu']['V'], w)]
    if la:
        S.ghi('NÊN XEM', f'Bài viết: động từ bất quy tắc chưa có trong bảng tới tập {n}: {", ".join(la)}.')
    soat_tu(K, S, T, n, m, L, B, C)
    soat_kiem_tra(K, S, k, n, m, L, B, lech, chi_tiet)


def soat_tu(K, S, T, n, m, L, B, C):
    k = T[m]
    W = [w['w'].lower() for w in L['words']]
    S.neu(len(W) == 8, 'Từ mới: đủ 8 từ.', f'Từ mới: có {len(W)} từ, khung ghi 8.')
    lap, gap = [], {}
    for t in K.d['tap'][:n - 1]:
        J, D = doc(f'content/{t["id"]}.lesson.json'), doc(f'content/{t["id"]}.words.json')
        cu = {w['w'].lower() for w in J[m]['words']} if J and J.get(m) else {w for w, _ in t[m]['tu']}
        lap += [f'{w} ({t["id"]})' for w in W if w in cu]
        for w in W:
            if D and w in D and w not in cu:
                gap.setdefault(w, t['id'])
    S.neu(not lap, 'Từ mới: không trùng từ khoá của tập trước.' + (f' Đã gặp thoáng qua: {", ".join(f"{w} ({t})" for w, t in gap.items())}.' if gap else ''),
          f'Từ mới: trùng từ khoá của tập trước: {", ".join(lap)}.', 'SAI')
    khung = [w.lower() for w, _ in k['tu']]
    la, thieu = [w for w in W if w not in khung], [w for w in khung if w not in W]
    S.neu(not la, 'Từ mới: đúng 8 từ của khung.', f'Từ mới: khác khung ở {", ".join(la)}. Khung có mà bài chưa có: {", ".join(thieu) or "không"}.')
    sau = [f'{w} (tập {t["so"]})' for t in K.d['tap'][n:] for w, _ in t[m]['tu'] if w in la]
    if sau:
        S.ghi('NÊN XEM', f'Từ mới: khung để dành cho tập sau: {", ".join(sau)}.')
    if k['tu_cu']:
        chu = phang(' '.join([b[m][0] for b in B] + C['nghe'] + C['đọc'] + C['nói'])).lower()
        mat = [f'{w} (tập {t})' for w, t in k['tu_cu'] if not re.search(rf"\b{w[:-1] if w[-1] in 'ey' else w}\w{{0,3}}\b", chu)]
        S.neu(not mat, f'Từ cũ: đủ {len(k["tu_cu"])} từ quay lại trong phim, nghe, nói, đọc.', f'Từ cũ: chưa thấy {", ".join(mat)} trong phim, nghe, nói, đọc.')


def soat_kiem_tra(K, S, k, n, m, L, B, lech, chi_tiet):
    ng = K.d['nguong']
    for ten, nhan in (('quiz', 'Bài kiểm tra'), ('quiz2', 'Bài kiểm tra, bộ dự trữ')):
        Q = L.get(ten)
        if not Q:
            S.ghi('NÊN XEM', f'{nhan}: chưa có ("{ten}").')
            continue
        cau = [cau_hoi(q, B, m) for q in Q]
        moi = [i for i, c in enumerate(cau) if K.co(n, m, c)]
        lo = ng['cau_diem_moi'][0]
        S.neu(len(Q) == ng['cau_kiem_tra'], f'{nhan}: đủ {len(Q)} câu.', f'{nhan}: có {len(Q)} câu, khung ghi {ng["cau_kiem_tra"]}.')
        S.neu(len(moi) >= lo, f'{nhan}: {len(moi)} câu có điểm mới, cần từ {lo}.', f'{nhan}: {len(moi)} câu có điểm mới, cần từ {lo}.',
              'NÊN XEM' if moi else lech, [cau[i] for i in moi] if chi_tiet else ())
        on = k.get('on_kiem_tra_2') if ten == 'quiz2' and k.get('on_kiem_tra_2') else k['on_kiem_tra']
        if on:
            cu = {t: [i for i, c in enumerate(cau) if K.co(t, m, c)] for t in on}
            co = set().union(*cu.values())
            thieu = [f'tập {t}, {K.diem(t, m)}' for t, v in cu.items() if not v]
            S.neu(not thieu and len(co) >= ng['cau_diem_cu'], f'{nhan}: {len(co)} câu có điểm cũ của tập {", ".join(map(str, cu))}.',
                  (f'{nhan}: cần {ng["cau_diem_cu"]} câu điểm cũ, đang có {len(co)}.' if len(co) < ng['cau_diem_cu'] else f'{nhan}: đủ số câu điểm cũ.')
                  + (f' Chưa hỏi lại điểm của {"; ".join(thieu)}.' if thieu else ''))
        if m == 'b' and n >= 11 and not any(set(map(str.lower, map(str, q.get('o') or []))) & {'a', 'an', 'the'} for q in Q):
            S.ghi('NÊN XEM', f'{nhan}: từ tập 11 cần một câu chọn a, an, the.')


# ---------- soát chính tệp khung
def soat_khung(K):
    S, D = So(), K.d
    T = D['tap']
    print('Khung chương trình: content/khung.json')
    S.neu([t['id'] for t in T] == [f'ep{i:02d}' for i in range(1, 25)], 'Đủ 24 tập, mã liền nhau.', 'Chưa đủ 24 tập hoặc mã lộn thứ tự.', 'SAI')
    thieu = [f'{t["id"]} mức {m}' for t in T for m in 'ab' if not t.get(m) or any(not t[m].get(o) for o in ('diem', 'cau', 'do', 'tieu_de', 'loi', 'tu', 'hieu', 'am', 'nghe', 'noi', 'doc', 'viet'))]
    S.neu(not thieu, 'Tập nào cũng đủ hai mức, đủ các ô.', f'Thiếu ô: {", ".join(thieu)}.', 'SAI')
    S.neu(len({t['bao_khi']['id'] for t in T}) == 24, '24 bảo khí, không trùng.', 'Có bảo khí trùng mã.', 'SAI')
    kieu = [t['hush']['kieu'] for t in T]
    ke = [f'{i + 1}, {i + 2}' for i in range(23) if kieu[i] == kieu[i + 1]]
    S.neu(not ke and max(map(kieu.count, kieu)) <= 5, 'Trò Hush: không tập liền nhau nào trùng kiểu, mỗi kiểu tối đa 5 tập.', f'Trò Hush lặp: tập {"; ".join(ke) or "một kiểu dùng quá 5 lần"}.')
    for m in 'ab':
        print(f'\nMức {m}')
        diem = [t[m]['diem'] for t in T]
        S.neu(len(set(diem)) == 24, '24 điểm ngữ pháp mới, không trùng.', 'Có điểm ngữ pháp trùng.', 'SAI')
        S.neu(all(d.startswith(c) for d, c in zip(diem, CHOT[m])), 'Năm tập đầu đúng điểm người dùng đã chốt.', 'Năm tập đầu lệch điểm người dùng đã chốt.', 'SAI')
        noi, trung = {}, []
        for t in T:
            if len(t[m]['tu']) != 8:
                trung.append(f'{t["id"]} có {len(t[m]["tu"])} từ')
            for w, _ in t[m]['tu']:
                w in noi and trung.append(w)
                noi[w] = t['so']
        S.neu(not trung, f'{len(noi)} từ khoá, mỗi tập 8 từ, không trùng.', f'Từ khoá lỗi: {", ".join(trung)}.', 'SAI')
        ve = [(w, a, t['so']) for t in T for w, a in t[m]['tu_cu']]
        hong = [w for w, a, b in ve if noi.get(w) != a or a >= b]
        S.neu(not hong, 'Từ cũ quay lại đều đúng tập gốc.', f'Từ cũ ghi sai tập: {", ".join(hong)}.', 'SAI')
        quen = [w for w, a in noi.items() if a <= 16 and w not in {x for x, *_ in ve}]
        cho = sum(a > 16 and w not in {x for x, *_ in ve} for w, a in noi.items())
        S.neu(not quen, f'Từ của tập 1 đến 16 đều quay lại ít nhất một lần. {cho} từ của tập 17 đến 24 chờ kho báu thứ hai và tập 25 trở đi.', f'Từ chưa quay lại lần nào: {", ".join(quen)}.')
        on = [f'{t["id"]}' for t in T if any(x >= t['so'] for x, _ in t[m]['on_phim']) or set(t[m]['on_kiem_tra'] + t[m].get('on_kiem_tra_2', [])) - {x for x, _ in t[m]['on_phim']}]
        S.neu(not on, 'Lịch ôn hợp lệ: điểm hỏi lại đều đã nhắc trong phim.', f'Lịch ôn lệch ở {", ".join(on)}.', 'SAI')
        hoi = [sum(i in t[m]['on_kiem_tra'] for t in T) for i in range(1, 25)]
        S.ghi('ĐẠT', f'Số bài kiểm tra hỏi lại từng điểm, từ 1 đến 24: {" ".join(map(str, hoi))}.')
        truot = [f'{t["id"]}' for t in T if not K.co(t['so'], m, t[m]['cau'][0])] + [f'{t["id"]} nhắc tập {a}' for t in T for a, c in t[m]['on_phim'] if not K.co(a, m, c)]
        S.neu(not truot, 'Mẫu dò bắt được mọi câu mẫu và câu nhắc lại.', f'Mẫu dò trượt câu mẫu ở {", ".join(truot)}.')
        for o, ten, bo in (('nghe', 'Đoạn nghe liền', 2), ('doc', 'Bài đọc', 0), ('viet', 'Bài viết', 2)):
            so = [t[m][o]['lien' if o == 'nghe' else 'tu'] for t in T][bo:]
            S.neu(so == sorted(so), f'{ten} dài dần: {so[0]} đến {so[-1]} từ.', f'{ten} không tăng dần: {so}.')
    S.tong()
    return S


if __name__ == '__main__':
    tham = [a for a in sys.argv[1:] if not a.startswith('-')]
    K = Khung()
    S = soat_tap(K, tham[0].lower(), '-v' in sys.argv) if tham else soat_khung(K)
    sys.exit(1 if S.dem['SAI'] else 0)
