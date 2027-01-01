"""Soát một tập phim trước khi mở cho học sinh: python3 tools/check_ep.py <mã>   (ví dụ ep01; không ghi mã thì soát mọi tập trong danh mục)
SAI = phải sửa, app sẽ hỏng hoặc em nhìn thấy chỗ trống. NÊN XEM = vẫn chạy nhưng nên coi lại. Tập đang "sắp có" thì thiếu tiếng, thiếu ảnh chỉ là NÊN XEM."""
import glob, json, os, re, sys
from new_ep import ten_co, tu_trong, doc, ROOT, CO, CAT
N = ten_co(); THU = set(re.findall(r"'(\w+)'", re.search(r'export const BEASTS = \[(.*?)\]', open(os.path.join(ROOT, 'js/stage/beast.js'), encoding='utf-8').read()).group(1))); P0 = os.path.join(ROOT, 'js/stage/'); MA = ''.join(open(f, encoding='utf-8').read() for f in sorted(glob.glob(P0 + 'ep*.js') + [P0 + 'beast.js', P0 + 'sets2.js'])); BIEN = set(re.findall(r"\bval\('(\w+)'", MA))  # BIEN: biến cảnh riêng của tập (nước dâng, gió, trời…)
viec = lambda a, K=(): a in ('nam', 'het') or any(t and re.search(r"\b" + re.escape(t) + r"(?:\b|[(\[|])", MA) for t in {a.split('_')[0], *(a[:-len(n)] for n in K if a.endswith(n))})  # việc riêng của đồ vật, con vật: có chữ đó trong mã cảnh là được (om_quan, dauquan: việc om, dau, người quan); nam, het là đứng yên, thôi làm
HINH = set(N['hinh']) | set(N['nv']) | {'hero'}
P = lambda p: os.path.join(ROOT, p)
BAI = set(re.findall(r'(\w+)=\(\'', re.search(r'^GIONG = dict\((.*)\)', open(os.path.join(ROOT, 'tools/voice/bai.py'), encoding='utf-8').read(), re.M).group(1)))  # vai có giọng đọc bài ở bai.py
def vat_canh():
    """vật tự biến đổi của từng bối cảnh (nước dâng, đồi mọc, tường dài ra...): đọc thẳng tên trong val('...') ở mã nguồn"""
    R = {}
    for f in ('sets.js', 'sets2.js'):
        L = re.split(r'\n(?:export async function |  async )(\w+) ?\(', open(P('js/stage/' + f), encoding='utf-8').read())
        for n, t in zip(L[1::2], L[2::2]): R.setdefault(n, set()).update(set(re.findall(r"val\('([a-z]\w*)'", t)))
    return R
VAT = vat_canh()
class Soat:
    def __init__(s, ma): s.ma, s.loi, s.xem, s.cho = ma, [], [], {}
    def sai(s, c, *a): s.loi.append(' '.join(map(str, (c, *a)))); return False
    def nen(s, c): s.xem.append(c); return False
    def trong(s, t, L, o, gi, ds=1): return t in L or s.sai(f'{o}: {gi} "{t}" chưa có.' + (f' Đang có: {" ".join(map(str, L))}.' if ds and len(L) < 32 else ''))
    def chu(s, t, o):
        """một đoạn chữ em sẽ đọc: phải có, không còn ???"""
        if not isinstance(t, str) or not t.strip(): return s.sai(f'{o}: chưa có chữ.')
        if '???' in t: k = o.split(', '); k = re.sub(r'( (x?\d+|câu( số)?|\(.*))+$', '', ': '.join(k[:2]) if k[0].startswith('Mức') else k[0]); s.cho[k] = s.cho.get(k, 0) + 1; return False  # gom lại, báo một dòng
        return True
    def file(s, p):
        try: return doc(P(p))
        except FileNotFoundError: s.sai(f'Chưa có tệp {p}.')
        except json.JSONDecodeError as e: s.sai(f'Tệp {p} viết sai cú pháp ở dòng {e.lineno}.')
    def lv_cam(s, e, lv): t = e.get('tieng'); return [] if t is None or t is True else list(e.get('levels') or lv) if t is False else [l for l in e.get('levels') or lv if l not in t]  # mức phim chưa thu giọng: "tieng": false là cả tập, ["a"] là chỉ mức a có giọng
    # ---- 1. danh mục
    def danh_muc(s):
        C = s.file('content/catalog.json') or {}; lv = [l['id'] for l in C.get('levels', []) if l.get('id')]; e = next((e for e in C.get('episodes', []) if e.get('id') == s.ma), None); s.lv = lv or ['a', 'b']; s.anh, s.mo = f'img/{s.ma}', False
        if not e: return s.sai('content/catalog.json: chưa có dòng nào ghi "id": "' + s.ma + '", app sẽ không thấy tập này.')
        if sum(x.get('id') == s.ma for x in C['episodes']) > 1: s.sai(f'content/catalog.json: có hai dòng cùng "id": "{s.ma}", app chỉ nhận dòng đầu. Đổi mã hoặc bỏ bớt.')
        s.mo = bool(e.get('ready')); s.cam = set(s.lv_cam(e, lv)); o = 'content/catalog.json'; s.anh = e.get('stills') or s.anh; s.rieng = {l: v['id'] for l, v in (e.get('phim') or {}).items() if v.get('id')}; s.lv = [l for l in e.get('levels') or lv if s.trong(l, lv, o, 'mức học')] or s.lv; s.trong(e.get('topic'), [t.get('id') for t in C.get('topics', [])], o, 'chủ đề'); s.chu(e.get('en'), f'{o}: tên tiếng Anh'); s.chu(e.get('vi'), f'{o}: tên tiếng Việt')
        for k, t in (('place', 'nơi diễn ra (place)'), ('tease', 'câu giới thiệu (tease)')): e.get(k) or s.nen(f'{o}: chưa viết {t}.')
        if not e.get('cover'): s.nen(f'{o}: chưa có ảnh bìa (cover).')
        elif not os.path.exists(P(e['cover'])): s.sai(f'{o}: không thấy ảnh bìa {e["cover"]}.')
        if not s.mo: s.nen(f'{o}: tập đang để "sắp có". Xong hết thì đổi "ready" thành true.')
    # ---- 2. kịch bản
    def phim(s):
        s.P = {}  # mức: (kịch bản, các câu, mã phim)
        for l, m in s.rieng.items(): s.mot_phim(m, [l]); s.P[l] = (s.E, s.B, m)
        s.mot_phim(s.ma, s.lv); [s.P.setdefault(l, (s.E, s.B, s.ma)) for l in s.lv]
    def mot_phim(s, ma, muc):
        s.B = []; s.E = None; s.lvs = muc; E = s.file(f'content/{ma}.json'); rieng = ma != s.ma
        if not E: return
        o = f'Kịch bản {ma}' if rieng else 'Kịch bản'; E.get('id') == ma or s.sai(f'{o}: "id" đang là {E.get("id")}, phải là {ma}.'); [s.chu(t, f'{o}: tên phim') for t in (E.get('title') or [''])]; ai = {}; so = 0
        for i, c in enumerate(E.get('scenes') or []):
            q = f'{ma}, cảnh {i + 1}' if rieng else f'Cảnh {i + 1}'; s.trong(c.get('set'), N['sets'], q, 'nơi chốn'); s.trong(c.get('music'), N['nhac'], q, 'nhạc'); K = c.get('cast') or {}
            for k, v in K.items():
                m = v.get('m') or k; s.trong(m, N['nv'], q, 'nhân vật')
                if k in N['nv'] and k != m and not rieng: s.sai(f'{q}: "{k}" là tên của một nhân vật khác, đừng dùng làm tên phụ cho "{m}". Đặt tên như {m}2.')
                if ai.setdefault(k, m) != m: s.sai(f'{q}: "{k}" ở cảnh trước là {ai[k]}, ở đây lại là {m}. Mỗi tên chỉ dùng cho một nhân vật trong cả phim.')
                if len(v.get('p') or []) != 2: s.sai(f'{q}: {k} chưa có chỗ đứng p=[trái phải, xa gần].')
                v.get('hold') and s.trong(v['hold'], N['cam'], f'{q}, {k}', 'đồ cầm tay'); v.get('ride') and s.trong(v['ride'], list(K), f'{q}, {k}', 'con vật để cưỡi')
                if v.get('hide') and not any(d.get('o') == k and d.get('show') for b in c['beats'] for d in b.get('do', [])): s.nen(f'{q}: {k} ẩn từ đầu mà không có lúc nào hiện ra.')
            if not c.get('beats'): s.sai(f'{q}: chưa có câu nào.')
            for b in c.get('beats') or []:
                w = f'{q}, câu số {so}'; so += 1; b['cast'] = K; b['ai'] = (K.get(b.get('w')) or {}).get('m') or b.get('w'); s.B.append(b)
                if b.get('w') != 'nar': s.trong(b.get('noi') or b.get('w'), list(K), w, 'người nói không có mặt trong cảnh,')
                if b.get('w') not in N['giong'] and not os.path.exists(P(f'tools/voice/ngoai/{ma}.json')): s.nen(f'{w}: vai "{b.get("w")}" chưa có giọng riêng, máy sẽ dùng giọng người kể. Giọng khai ở tools/voice/giong/giong.json.')
                for l in muc if not rieng or b.get(muc[0]) else []:  # phim riêng có nhịp không lời, khi đó phải ghi số giây
                    t = b.get(l) or []; s.chu(t[0] if t else '', f'{w}, mức {l}, tiếng Anh'); s.chu(t[1] if len(t) > 1 else '', f'{w}, mức {l}, tiếng Việt')
                if len((b.get('a') or [''])[0].split()) > 14 and 'a' in s.lv: s.nen(f'{w}: câu mức a dài {len(b["a"][0].split())} từ, nên dưới 14.')
                if b.get('sfx'): s.trong(b['sfx'], N['sfx'], w, 'tiếng động')
                [s.moc(b[k], b, w) for k in ('sfxt', 'anh') if b.get(k)]
                if b.get('tap'): s.sai(f'{w}: bỏ ô tap. Phim chạy liền một mạch, không dừng mời em chạm nữa.')
                if b.get('cam') and not all(isinstance(m, list) and len(m) == 7 and all(isinstance(x, (int, float)) for x in m) for m in b['cam']): s.sai(f'{w}: máy quay phải là hai dãy, mỗi dãy 7 số.')
                for m in [b, *(b.get('cuts') or [])]:
                    for k in ('cam', 'camd'):
                        if m is b and k == 'cam' or not m.get(k): continue
                        [len(z) for z in m[k]] == [7, 7] or s.sai(f'{w}: góc máy {k} phải là hai dãy, mỗi dãy 7 số.')
                    if m is not b: m.get('cam') or s.sai(f'{w}: một nhát cắt cảnh (cuts) chưa có cam.'); m.get('o') and s.trong(m['o'], list(K), w, 'nhân vật'); s.moc(m, b, w)
                b.get('noi') and s.trong(b['noi'], list(K), w, 'nhân vật')
                for d in b.get('do') or []:
                    x = d.get('o'); s.moc(d, b, w)
                    if x not in K and (x in VAT.get(c.get('set'), ()) or x in BIEN): any(k in d for k in ('level', 'rise', 'build', 'go', 'show', 'k')) or s.sai(f'{w}: "{x}" chưa ghi giá trị (level, rise, build, go hoặc show).'); continue
                    if x and x != 'drum' and not s.trong(x, list(K), w, 'nhân vật'): continue
                    m = (K.get(x) or {}).get('m') or x
                    for k in ('act', 'then'): not d.get(k) or (m in N['rieng'] or m in THU) and viec(d[k], ('leloi', 'kimquy', *K)) or s.trong(d[k], N['thu'] if m in THU else N['act'], f'{w}, {x}', 'cử động')
                    if d.get('hold'): s.trong(d['hold'], N['cam'], f'{w}, {x}', 'đồ cầm tay')
                    if d.get('ride'): s.trong(d['ride'], list(K), f'{w}, {x}', 'con vật để cưỡi')
                    if d.get('face'): f = d['face']; s.trong(f[0], N['mat'], f'{w}, {x}', 'mắt'); len(f) > 1 and s.trong(f[1], N['mieng'], f'{w}, {x}', 'miệng')
                    if d.get('fx'): s.trong(d['fx'], N['fx'], w, 'hiệu ứng'); d.get('on') and s.trong(d['on'], list(K), w, 'nhân vật')
                    if not 0 <= (d.get('at') or 0) <= 1: s.sai(f'{w}: at={d["at"]} phải nằm giữa 0 và 1.')
        s.E = E; len(s.B) < 12 and s.nen(f'{o}: mới có {len(s.B)} câu, một phim nên có 25 đến 35 câu.')
    def moc(s, d, b, w):
        """mốc chu = [thứ tự từ ở mức a, ở mức b]: phải có từ đó trong câu"""
        for i, n in enumerate(d.get('chu') or []):
            l = 'ab'[i]
            if l not in s.lvs: continue
            n < len((b.get(l) or [''])[0].split()) or s.sai(f'{w}: mốc chu={d["chu"]} trỏ tới từ không có ở mức {l}.')
    # ---- 3. bài học
    def cau(s, o, i):
        if o.startswith('Mức '): s.B = s.P[o[4]][1]
        return isinstance(i, int) and 0 <= i < len(s.B) or s.sai(f'{o}: câu số {i} không có trong phim (phim có câu 0 đến {len(s.B) - 1}).')
    def ma_cau(s, o, x): return x in s.J.get('lines', {}) or s.sai(f'{o}: mã câu {x} không có trong "lines", sẽ không có tiếng thu.')
    def hinh(s, o, m): return s.trong(m, HINH, o, 'hình 3D', 0)
    def hoi(s, o, q):
        k = q.get('k'); o = f'{o} ({k})'
        if k not in ('mc', 'hear', 'pic', 'order', 'tf', 'build', 'spell'): return s.sai(f'{o}: không có kiểu câu hỏi này.')
        if k in ('mc', 'hear'):
            L = q.get('o') or []; s.chu(q.get('q' if k == 'mc' else 't'), o); [s.chu(t, f'{o}, lựa chọn {i + 1}') for i, t in enumerate(L)]; '???' in L or len(set(L)) == len(L) >= 2 or s.sai(f'{o}: cần ít nhất hai lựa chọn khác nhau.'); isinstance(q.get('a'), int) and 0 <= q['a'] < len(L) or s.sai(f'{o}: đáp án đúng a={q.get("a")} nằm ngoài các lựa chọn.')
        if k == 'mc' and q.get('vi') == '': s.nen(f'{o}: câu hỏi chưa có nghĩa tiếng Việt.')
        if k == 'pic': L = q.get('o') or []; q.get('b') in L or s.sai(f'{o}: các ảnh {L} không có ảnh đúng là câu {q.get("b")}.'); len(set(L)) == len(L) == 3 or s.sai(f'{o}: cần đúng 3 ảnh khác nhau.'); [s.cau(o, i) for i in L]
        if k == 'order': L = q.get('b') or []; [s.cau(o, i) for i in L]; L == sorted(set(L)) and 3 <= len(L) <= 6 or s.sai(f'{o}: cần 3 đến 6 câu, ghi theo thứ tự tăng dần.')
        if k == 'tf': s.chu(q.get('t'), o); s.chu(q.get('vi'), f'{o}, nghĩa'); isinstance(q.get('a'), bool) or s.sai(f'{o}: a phải là đúng (True) hoặc sai (False).')
        if k == 'build': s.chu(q.get('t'), o); s.chu(q.get('vi'), f'{o}, nghĩa'); '???' not in str(q.get('t')) and len(str(q.get('t')).split()) < 3 and s.sai(f'{o}: câu để ghép quá ngắn.')
        if k == 'spell': w = str(q.get('w')); s.chu(w, o) and (re.fullmatch(r"[A-Za-z]{2,12}", w) or s.sai(f'{o}: "{w}" không viết được bằng ô chữ (chỉ dùng một từ, 2 đến 12 chữ cái).')); s.chu(q.get('vi'), f'{o}, nghĩa'); s.hinh(o, q['m']) if q.get('m') else s.nen(f'{o}: chưa có hình.')
        if k in ('hear', 'tf', 'build') or 'x' in q: s.ma_cau(o, q.get('x'))
    def bai(s):
        s.J = J = s.file(f'content/{s.ma}.lesson.json')
        if not J: return
        for k in ('lines', 'vi', 'praise'): isinstance(J.get(k), dict) or s.sai(f'Bài học: thiếu ô "{k}".') or J.update({k: {}})
        for k, v in J['lines'].items(): s.chu(v[0], f'Câu cần thu {k}'); v[1] in N['giong'] or v[1] in BAI or s.nen(f'Câu cần thu {k}: vai "{v[1]}" chưa có giọng riêng.')
        for k in ('p1', 'p2', 'p3', 'p4', 'n1', 'n2', 'hi', 'rec', 'done'): k in J['praise'] and s.ma_cau(f'Lời khen {k}', J['praise'][k]) or s.nen(f'Bài học: thiếu lời của Quy "{k}".')
        if J.get('taps'): s.sai('Bài học: bỏ ô taps (CHAM). Phim không dừng mời em chạm nữa.')
        for l in s.lv:
            L = J.get(l); q = f'Mức {l}'
            if not isinstance(L, dict): s.sai(f'Bài học: chưa có mức {l}.'); continue
            thieu = [k for k in ('goal', 'words', 'listen', 'sound', 'speak', 'read', 'grammar', 'write', 'quiz', 'chant') if not L.get(k)]
            if thieu: s.sai(f'{q}: chưa có phần {", ".join(thieu)}.'); continue
            try: s.muc(l, L, q)
            except (KeyError, TypeError, IndexError, AttributeError) as e: s.sai(f'{q}: bài học thiếu ô hoặc sai kiểu dữ liệu ({type(e).__name__} {e}).')
        s.nghia()
    def muc(s, l, L, q):
        [s.chu(t, f'{q}, mục tiêu {i + 1}') for i, t in enumerate(L['goal'])]; W = L['words']; len(W) >= 4 or s.sai(f'{q}, Từ mới: cần ít nhất 4 từ, nên có 8.'); 4 <= len(W) != 8 and s.nen(f'{q}, Từ mới: có {len(W)} từ, nên có 8.')
        for i, w in enumerate(W): o = f'{q}, từ mới {i + 1}'; [s.chu(w.get(k), f'{o}, {t}') for k, t in (('w', 'từ'), ('vi', 'nghĩa'), ('s', 'câu mẫu'), ('sv', 'nghĩa câu mẫu'))]; s.hinh(o, w.get('m')); s.ma_cau(o, w.get('x'))
        if len({w['w'] for w in W}) < len(W): s.sai(f'{q}, Từ mới: có từ bị lặp.')
        for ten, D in (('Nghe', L['listen']), ('Đọc, câu hỏi', L['read']['qs']), ('Ngữ pháp, bài tập', L['grammar']['items']), ('Viết từ', L['write']['spell']), ('Thử thách', L['quiz'])): [s.hoi(f'{q}, {ten} {i + 1}', x) for i, x in enumerate(D)] or s.sai(f'{q}, {ten}: chưa có câu nào.')
        S = L['sound']; o = f'{q}, Phát âm'; s.chu(S['title'], o); s.chu(S['vi'], o)
        for i, p in enumerate(S['pairs']):
            w = f'{o}, cặp {i + 1}'; a, b = str(p['a']).split(), str(p['b']).split(); s.chu(p['a'], w) and s.chu(p['b'], w) and (len(a) == len(b) and sum(x != y for x, y in zip(a, b)) == 1 or s.sai(f'{w}: hai câu chỉ được khác nhau đúng một từ.')); p['ans'] in (0, 1) or s.sai(f'{w}: ans phải là 0 hoặc 1.'); s.ma_cau(w, p.get('xa')); s.ma_cau(w, p.get('xb'))
        T = S['tail']['words']; s.chu(S['tail']['title'], o); s.chu(S['tail']['vi'], o); T and (all(re.search(r'ed$', t) for t in T) or all(re.search(r'(ss|se|ce|s|x)$', t) for t in T)) or s.sai(f'{o}, âm cuối: các từ {T} phải cùng kết thúc bằng âm s, hoặc cùng là động từ đuôi -ed.')
        K = L['speak']; o = f'{q}, Nói'; s.trong(K.get('role'), N['nv'], o, 'nhân vật')
        for i, x in enumerate(K['lines']): w = f'{o} câu {i + 1}'; s.chu(x.get('t'), w); s.chu(x.get('vi'), f'{w}, nghĩa'); s.cau(w, x.get('b')); s.ma_cau(w, x.get('x')); s.trong(x.get('who') or K['role'], [*N['nv'], 'nar'], w, 'nhân vật')
        c = K['call']; s.trong(c.get('who'), N['nv'], f'{o}, trò chuyện', 'nhân vật'); s.chu(c.get('name'), f'{o}, tên người trò chuyện'); c.get('set') and s.trong(c['set'], N['sets'], f'{o}, trò chuyện', 'nơi chốn')
        for i, t in enumerate(c['turns']): w = f'{o}, lượt trò chuyện {i + 1}'; [s.chu(t.get(k), w) for k in ('q', 'vi', 'ok', 'okv')]; [s.chu(h, f'{w}, gợi ý') for h in t.get('hint') or ['']]; s.ma_cau(w, t.get('x')); s.ma_cau(w, t.get('xok'))
        R = L['read']; s.chu(R['title'], f'{q}, Đọc')
        for i, p in enumerate(R['pages']):
            w = f'{q}, Đọc trang {i + 1}'; s.chu(p.get('t'), w); s.cau(w, p.get('b')); s.ma_cau(w, p.get('x'))
            for g in p.get('gap') or []: re.search(r"(?<![A-Za-z'])" + re.escape(g) + r"(?![A-Za-z'])", p['t']) or s.sai(f'{w}: chữ bị giấu "{g}" không có trong trang.')
        G = L['grammar']; o = f'{q}, Ngữ pháp'; s.chu(G['title'], o); s.chu(G['rule'], o); G.get('kind') and s.trong(G['kind'], ['past', 'can', 'free'], o, 'kiểu bài'); len(G['pat']) == 3 or s.sai(f'{o}: mẫu câu (pat) phải có đúng 3 khối.'); [s.chu(x[0], f'{o}, mẫu câu') for x in G['pat']]; G['show'] or s.sai(f'{o}: chưa có câu mẫu.')
        for i, x in enumerate(G['show']): w = f'{o}, câu mẫu {i + 1}'; s.hinh(w, x.get('m')); s.chu(x.get('t'), w); s.chu(x.get('vi'), f'{w}, nghĩa'); s.ma_cau(w, x.get('x')); x.get('act') and x.get('m') in N['nv'] and s.trong(x['act'], N['thu'] if x['m'] in THU else N['act'], w, 'cử động')
        F = L['write']['frame']; o = f'{q}, Viết đoạn'; s.chu(F.get('ask'), o); s.chu(F.get('model'), f'{o}, bài mẫu'); [s.chu(t, f'{o}, gợi ý') for t in [*(F.get('starters') or ['']), *(F.get('bank') or [''])]]
        if isinstance(F.get('model'), str) and '???' not in F['model']:
            n = len(re.findall(r'[.!?](\s|$)', F['model'])); n >= (F.get('need') or 1) or s.sai(f'{o}: bài mẫu có {n} câu, ít hơn số câu yêu cầu ({F["need"]}).')
            for r, ten in F.get('must') or []: re.search(r, F['model'], re.I) or s.sai(f'{o}: bài mẫu chưa có "{ten}" như đề yêu cầu.')
        [s.chu(t, f'{q}, bài đọc nhịp') for t in L['chant']]; len(L.get('chantx') or []) == len(L['chant']) or s.sai(f'{q}: số mã câu của bài đọc nhịp (chantx) không khớp.'); [s.ma_cau(f'{q}, bài đọc nhịp', x) for x in L.get('chantx') or []]
    def nghia(s):
        J = s.J; T = [(b.get(l) or [''])[0].replace('â', 'a') for l in s.lv for b in s.P[l][1]]
        for l in s.lv: L = J.get(l) or {}; T += [p.get('t') or '' for p in (L.get('read') or {}).get('pages') or []] + [w.get('w') or '' for w in L.get('words') or []] + ((L.get('sound') or {}).get('tail') or {}).get('words', [])
        s.tu = tu_trong(T); m = [w for w in s.tu if not str(J['vi'].get(w) or '').strip() or '???' in J['vi'][w]]; m and s.sai(f'{len(m)} từ chưa có nghĩa tiếng Việt: {", ".join(m)}.')
        w = s.file(f'content/{s.ma}.words.json'); w is not None and set(s.tu) - set(w) and s.sai(f'content/{s.ma}.words.json cũ rồi, thiếu {len(set(s.tu) - set(w))} từ. Chạy lại tệp bài học.')
    # ---- 4. tiếng và ảnh
    def tiengvang(s):
        cam = getattr(s, 'cam', set()); bao = s.sai if s.mo and len(cam) < len(s.lv) else s.nen; d = f'audio/{s.ma}'; co = lambda p, k=2000, l=None: os.path.exists(P(p)) and os.path.getsize(P(p)) > k or (s.nen if l in cam else bao)(f'Chưa có {p}.')
        for l in s.lv if s.B else []:
            E, B, _ = s.P[l]
            if not all([co(f'{d}/{l}.mp3', l=l), co(f'{d}/{l}-v.mp3', l=l), co(f'{d}/{l}.json', 50, l)]): continue
            TL = s.file(f'{d}/{l}.json') or {}; X = [b for c in TL.get('s', []) for b in c['b']]; C = [len(c['beats']) for c in E['scenes']]
            if [len(c['b']) for c in TL.get('s', [])] != C: s.nen(f'{d}/{l}.json: mốc thời gian có {len(X)} câu, kịch bản có {len(B)} câu. Tiếng cũ hơn kịch bản, cần dựng lại.') if not s.mo else s.sai(f'{d}/{l}.json: mốc thời gian có {len(X)} câu, kịch bản có {len(B)} câu. Dựng lại tiếng.'); continue
            le = [i for i, (x, b) in enumerate(zip(X, B)) if len(x['w']) != len((b.get(l) or [''])[0].split())]; le and s.nen(f'{d}/{l}.json: câu {", ".join(map(str, le))} có số từ khác kịch bản, chữ sẽ sáng lệch tiếng. Dựng lại tiếng mức {l}.')
        if s.J and all([co(f'{d}/dict.json', 50), co(f'{d}/words.mp3'), co(f'{d}/extra.mp3')]):
            D = s.file(f'{d}/dict.json') or {}; m = [w for w in getattr(s, 'tu', []) if w not in D.get('w', {})]; x = [k for k in s.J['lines'] if k not in D.get('x', {})]
            m and s.nen(f'{len(m)} từ chưa thu tiếng (app dùng giọng máy): {", ".join(m[:12])}.'); x and s.nen(f'{len(x)} câu luyện tập chưa thu tiếng (app dùng giọng máy): {", ".join(x[:12])}.')
            v = [w for w in getattr(s, 'tu', []) if s.J['vi'].get(w) and not D.get('vi', {}).get(w)]; v and s.nen(f'{d}/dict.json thiếu nghĩa của {len(v)} từ. Chạy lại: python3 tools/voice/tron.py {s.ma} bai')
        for B, anh in [(s.B, s.anh), *((s.P[l][1], f'img/{m}') for l, m in s.rieng.items())]: t = [i for i in range(len(B)) if not os.path.exists(P(f'{anh}/{i:02}.webp'))]; t and bao(f'Thiếu {len(t)} ảnh trong {anh}: ' + ', '.join(f'{i:02}.webp' for i in t[:10]) + (' và các ảnh sau' if len(t) > 10 else '') + '. Mỗi câu một ảnh, đánh số từ 00.')
    def chay(s):
        s.J = s.E = None; s.danh_muc(); s.phim(); s.bai(); s.tiengvang(); one = lambda L: list(dict.fromkeys(L)); L, X = one(s.loi), one(s.xem)
        if s.cho: L.insert(0, f'Còn {sum(s.cho.values())} chỗ chưa viết (???). ' + ', '.join(f'{k} ({v})' for k, v in s.cho.items()) + '.')
        print(f'\n{s.ma}: {len(s.B)} câu, mức {", ".join(s.lv)}, {len(getattr(s, "tu", []))} từ, {"đang mở" if s.mo else "sắp có"}')
        for t, D in (('SAI', L), ('NÊN XEM', X)): D and print(f' {t} ({len(D)})\n' + '\n'.join('  - ' + x for x in D[:60]) + (f'\n  … và {len(D) - 60} chỗ nữa' if len(D) > 60 else ''))
        print(' Đạt, dùng được.' if not L else ' Chưa đạt. Sửa các chỗ SAI rồi chạy lại.'); return not L
if __name__ == '__main__':
    ds = sys.argv[1:] or [e['id'] for e in doc(CAT)['episodes'] if e.get('id')]
    sys.exit(0 if all([Soat(m).chay() for m in ds]) else 1)
