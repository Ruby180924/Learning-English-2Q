"""Mở một tập phim mới:
  python3 tools/new_ep.py <mã> "Tên tiếng Anh" "Tên tiếng Việt" <chủ đề>
  ví dụ: python3 tools/new_ep.py ep02 "The River Trap" "Ngô Quyền trên sông Bạch Đằng" history
Máy tạo tools/content/<mã>.py (kịch bản), tools/content/<mã>_bai.py (bài học), thêm một dòng "sắp có" vào content/catalog.json. Không ghi đè tệp đã có.
Phần đồ nghề ở dưới (phim, Bai) để hai tệp đó dùng chung, khỏi chép lại."""
import json, os, re, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..'); CO = os.path.join(ROOT, 'content')
doc = lambda p: json.load(open(p, encoding='utf-8'))
def ghi(d, p): json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

# ---- danh mục phim: mỗi mức, chủ đề, phim nằm gọn một dòng cho dễ sửa tay
CAT = os.path.join(CO, 'catalog.json')
def ghi_danh_muc(C):
    mot = lambda x: '{ ' + ', '.join(f'{json.dumps(k, ensure_ascii=False)}: {mot(v) if isinstance(v, dict) else json.dumps(v, ensure_ascii=False)}' for k, v in x.items()) + ' }'
    khoi = lambda v: '[\n' + ',\n'.join('    ' + mot(x) for x in v) + '\n  ]' if isinstance(v, list) and v and isinstance(v[0], dict) else mot(v) if isinstance(v, dict) else json.dumps(v, ensure_ascii=False)
    open(CAT, 'w', encoding='utf-8').write('{\n' + ',\n'.join(f'  {json.dumps(k)}: {khoi(v)}' for k, v in C.items()) + '\n}\n')

# ---- kịch bản
def B(w, a, b, cam=None, do=(), **k): return dict(w=w, a=list(a), b=list(b), **({'cam': cam} if cam else {}), do=list(do), **k)  # thêm mức học thứ ba thì ghi c=['câu', 'nghĩa']
def O(o, **k): return dict(o=o, **k)
def phim(ma, ten, canh, origin=''):
    ghi(dict(id=ma, title=list(ten), origin=origin, scenes=canh), f'{CO}/{ma}.json'); n = [b for s in canh for b in s['beats']]
    print(len(n), 'câu;', '; '.join(f'mức {l}: {sum(len(b[l][0].split()) for b in n)} từ' for l in [x['id'] for x in doc(CAT)['levels']] if all(l in b for b in n)), '⇒ content/' + ma + '.json')
    for i, b in enumerate(n): print(f'  {i:2}', b['w'], '|', b['a'][0])  # số thứ tự này dùng trong bài học

# ---- bài học: câu nào cũng được ghi vào danh sách cần thu tiếng (lines), câu trùng chỉ thu một lần
class Bai:
    def __init__(s): s.L = {}
    def X(s, t, v='nar'):
        for k, (u, w) in s.L.items():
            if u == t and w == v: return k
        k = 'x%d' % len(s.L); s.L[k] = [t, v]; return k
    def tu(s, w, vi, m, cau, dich): return dict(w=w, vi=vi, m=m, s=cau, sv=dich, x=s.X(cau))            # từ mới: từ, nghĩa, hình 3D, câu mẫu, dịch câu mẫu
    def chon(s, q, o, a, vi='', why='', doc=None): return dict(k='mc', q=q, o=o, a=a, vi=vi, why=why, **({'x': s.X(*doc)} if doc else {}))  # chọn 1 trong 3, a: thứ tự đáp án đúng, đếm từ 0
    def nghe(s, t, o, a, v='nar', why=''): return dict(k='hear', x=s.X(t, v), t=t, o=o, a=a, why=why)     # nghe câu rồi chọn
    def dung_sai(s, t, a, why, vi): return dict(k='tf', t=t, a=a, why=why, x=s.X(t), vi=vi)
    def ghep(s, t, vi, extra=()): return dict(k='build', t=t, vi=vi, extra=list(extra), x=s.X(t))         # ghép chữ thành câu, extra: chữ thừa để đánh lạc hướng
    def go(s, w, vi, m=None): return dict(k='spell', w=w, vi=vi, m=m)                                    # nghe rồi viết từ
    def canh(s, b, o): return dict(k='pic', b=b, o=o)                                                    # nghe câu số b, chọn đúng ảnh trong o
    def xep(s, b): return dict(k='order', b=b)                                                           # xếp các câu theo thứ tự truyện
    def mau(s, m, act, t, vi): return dict(m=m, act=act, t=t, vi=vi, x=s.X(t))                           # nhân vật làm mẫu trong phần Ngữ pháp
    def xong(s, ma, muc, nghia='', cham=None, **them):
        """muc: { 'a': ..., 'b': ... }; nghia: 'từ|nghĩa;từ|nghĩa' cho những từ các tập trước chưa có; cham: { nhân vật: [câu mời chạm, nghĩa] }"""
        for l in muc.values():
            for p in l['sound']['pairs']: p['xa'], p['xb'] = s.X(p['a']), s.X(p['b'])
            for q in l['speak']['lines']: q['x'] = s.X(q['t'], q.setdefault('who', l['speak']['role']))
            c = l['speak']['call']
            for t in c['turns']: t['x'], t['xok'] = s.X(t['q'], c['who']), s.X(t['ok'], c['who'])
            for p in l['read']['pages']: p['x'] = s.X(p['t'])
            l['chantx'] = [s.X(t, 'queenie' if i % 2 else 'quan') for i, t in enumerate(l['chant'])]
        khen = {k: s.X(t, 'quy') for k, t in {**KHEN, **{'tap' + k: v[0] for k, v in (cham or {}).items()}}.items()}
        ep = doc(f'{CO}/{ma}.json'); T = [b[l][0] for c in ep['scenes'] for b in c['beats'] for l in muc] + [p['t'] for l in muc.values() for p in l['read']['pages']] + [w['w'] for l in muc.values() for w in l['words']] + [w for l in muc.values() for w in l['sound']['tail']['words']]
        ws = tu_trong(T); cu = {}
        for p in sorted(glob.glob(f'{CO}/*.lesson.json')):
            if not p.endswith(f'/{ma}.lesson.json'): cu = {**doc(p).get('vi', {}), **cu}  # nghĩa đã viết ở tập trước thì dùng lại
        moi = dict(x.split('|') for x in nghia.replace('\n', '').split(';') if '|' in x); vi = {w: v for w in ws for v in [moi.get(w) or cu.get(w)] if v}
        ghi(dict(**muc, praise=khen, lines=s.L, vi=vi, **({'taps': cham} if cham else {}), **them), f'{CO}/{ma}.lesson.json'); ghi(ws, f'{CO}/{ma}.words.json')
        print(len(ws), 'từ, dùng lại nghĩa của', sum(w in cu and w not in moi for w in ws), 'từ;', len(s.L), 'câu cần thu'); thieu = [w for w in ws if w not in vi]; print('Còn thiếu nghĩa: ' + ', '.join(thieu) if thieu else 'Từ nào cũng có nghĩa.')
KHEN = dict(p1='Great job!', p2='Well done!', p3='You did it!', p4='Fantastic!', n1='Almost! Try again.', n2='Good try! Listen again.', hi="Hi! Let's go!", rec='Your turn!', done='You did it! The words are back!')
def tu_trong(T): return sorted({w for t in T for w in re.sub(r"[^a-z' ]", ' ', t.lower().replace('’', "'")).split() for w in [w.strip("'")] if w})

PHIM = r'''"""Kịch bản {MA}: {VI}. Sửa xong chạy: python3 tools/content/{MA}.py
Mỗi câu thoại có hai mức: mức a câu ngắn (3 đến 8 từ), mức b câu dài hơn, kể việc đã qua. Mỗi mức gồm [tiếng Anh, tiếng Việt]. Chỗ nào còn ??? là chưa viết.
Một phim nên có 5 đến 8 cảnh, 25 đến 35 câu, dài khoảng 3 phút."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from new_ep import B, O, phim
S = []

# ---- MỘT CẢNH: set = nơi chốn, music = nhạc nền, cast = ai có mặt
# set    : {SETS}
# music  : {MUSIC}
# nhân vật: {CAST}
#   p = [trái phải, xa gần], r = quay mặt (0 nhìn thẳng ra, .5 quay sang phải, -.5 quay sang trái), hide=1: chưa hiện, hold='rod': cầm đồ, scale: to nhỏ
#   Cần hai lính giống nhau: 'foe2': dict(m='foe', p=[...])
# MỘT CÂU: B(ai nói, [câu mức a, nghĩa], [câu mức b, nghĩa], [máy quay lúc đầu, lúc cuối], [việc xảy ra], sfx='tiếng động', tap='nhân vật em phải chạm')
#   Người kể chuyện là 'nar'. Máy quay = [x, y, z chỗ đặt máy, x, y, z chỗ nhìn, độ rộng], bỏ trống thì quay toàn cảnh.
#   Việc xảy ra: O('quan', act='wave', at=.3): đi được 30% câu thì Quân vẫy tay. Thêm face=['happy', 'grin'] nét mặt, to=[x, z], dur=giây để đi tới chỗ khác, show=1 hiện ra.
#   act    : {ACTS}
#   mắt    : {EYES}
#   miệng  : {MOUTHS}
#   sfx    : {SFX}
S.append(dict(set='museum', music='wonder', cast={'quan': dict(p=[-1.15, .55], r=.55), 'queenie': dict(p=[1.0, .6], r=-.55), 'quy': dict(p=[0, .35], r=0)}, beats=[
  B('nar', ['Quan and Queenie are at the museum.', 'Quân và Queenie đang ở bảo tàng.'], ['Quan and Queenie were at the museum again.', 'Quân và Queenie lại đến bảo tàng.'], [[.6, 1.5, 5.6, 0, .75, 0, 34], [.3, 1.35, 4.8, 0, .75, 0, 34]], [O('quan', act='point', at=.4)], sfx='gong'),
  B('quan', ['???', '???'], ['???', '???'], [[-1.9, .95, 2.9, -.55, .72, .2, 30], [-1.7, .95, 2.7, -.55, .72, .2, 30]], [O('quan', act='talk', face=['wow', 'a'])]),
]))
S.append(dict(set='village', music='village', cast={'farmer': dict(p=[-.6, .7], r=.4), 'mother': dict(p=[.6, .7], r=-.4)}, beats=[
  B('nar', ['???', '???'], ['???', '???']),
  B('farmer', ['???', '???'], ['???', '???'], None, [O('farmer', act='wave'), O('mother', act='clap', at=.6)]),
]))

# ---- sắc thái giọng (không bắt buộc): B(..., tone='vui'). Tên sắc thái của từng vai ghi trong tools/voice/giong/giong.json
if __name__ == '__main__': phim('{MA}', [{EN!r}, {VI!r}], S, origin='???')  # origin: truyện lấy từ đâu
'''
MUC = r'''{L} = dict(
  goal=['???', '8 từ trọng tâm trong phim', '???'],            # ba điều em làm được sau tập này
  school='{TRINH}',
  words=[                                                      # 8 từ. Ô thứ ba là hình 3D: tên nhân vật, hoặc một trong: {HINH}
    T.tu('???', '???', 'village', '???', '???'),
  ],
  listen=[                                                     # 6 câu: 3 câu chọn ảnh, 1 câu xếp cảnh, 2 câu đúng sai
    T.canh(1, [1, 2, 3]),                                      # nghe câu số 1, chọn đúng ảnh trong các câu 1, 2, 3 (số thứ tự máy in ra khi chạy kịch bản)
    T.xep([0, 1, 2, 3]),
    T.dung_sai('???', True, '???', '???'),
  ],
  sound=dict(title='???', vi='???',                            # một điểm phát âm
    pairs=[dict(a='He can walk.', b="He can't walk.", ans=1)], # hai câu gần giống nhau, ans: máy đọc câu nào (0 là câu a)
    tail=dict(title='???', vi='???', words=['horse', 'rice', 'house', 'voice'])),  # 4 từ cùng kết thúc bằng âm s, hoặc 4 động từ đuôi -ed
  speak=dict(role='{VAI}',
    lines=[dict(b=1, t='???', vi='???')],                      # 4 câu em đọc theo nhân vật. b: câu số mấy trong phim, who: ai nói (không ghi thì lấy role)
    call=dict(who='{VAI}', name='???', turns=[                 # 4 lượt trò chuyện. hint: câu gợi ý, ok: nhân vật đáp lại
      dict(q='???', vi='???', hint=['???', '???'], ok='???', okv='???')])),
  read=dict(title='???',
    pages=[dict(b=1, t='???', gap=['???'])],                   # 5 trang, mỗi trang 2 đến 4 câu. b: lấy ảnh của câu số mấy, gap: chữ bị giấu
    qs=[T.chon('???', ['???', '???', '???'], 0, '???', '???')]),  # 3 câu hỏi đọc hiểu: câu hỏi, 3 lựa chọn, đáp án đúng, nghĩa câu hỏi, vì sao
  grammar=dict(title='???', rule='???',
    pat=[['???', 'who'], ['???', 'can'], ['???', 'verb']],     # mẫu câu xếp thành ba khối
    show=[T.mau('{VAI}', 'wave', '???', '???')],               # 4 câu mẫu, nhân vật làm động tác. Bài dạy động từ quá khứ thì viết 'eat → ate'
    items=[T.chon('???', ['???', '???'], 0, '???', '???'), T.ghep('???', '???')]),  # 5 bài tập
  write=dict(spell=[T.go('???', '???', 'village')],            # 3 từ để nghe rồi viết
    frame=dict(ask='???', starters=['???'], bank=['???'], model='???', need=2, must=[])),  # đoạn văn ngắn. need: ít nhất mấy câu
  quiz=[T.nghe('???', ['???', '???', '???'], 0, why='???')],   # 8 câu thử thách, trộn các kiểu ở trên
  chant=['???', '???', '???', '???'])                          # 4 câu đọc theo nhịp
'''
BAI = r'''"""Bài học {MA}: {VI}. Chạy sau khi kịch bản đã xong: python3 tools/content/{MA}_bai.py
Mẫu đã viết đủ để xem theo: tools/content/lesson01.py. Chỗ nào còn ??? là chưa viết. Không cần viết mã câu x..: máy tự đánh."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from new_ep import Bai
T = Bai()
{MUC}
# ---- phần phụ huynh, viết riêng cho phim này. Bỏ trống cũng được: app tự ghép từ phần Nói và lời thoại
NHA = dict(
#  a=dict(can=dict(en='I can swim.', vi='Con biết bơi.', s=[T.X('I can swim.')]),                  # câu "Tuần này con nói được"
#    tonight=[dict(en='Do you like rice?', vi='Con có thích ăn cơm không?', s=[T.X('Do you like rice?')], when='Bữa cơm gia đình', m='rice', o=[['Yes, I do.', 'Có ạ.', [T.X('Yes, I do.')]]], pr=['Great!', 'Hay quá!', [T.X('Great!', 'quy')]])]),
#  who=dict(farmer='Bác nông dân'), tip=dict(village='Nhấn phần đầu: VIL-lage.'),
)
# ---- nghĩa của từ, viết dạng 'từ|nghĩa;từ|nghĩa'. Từ nào các tập trước đã có nghĩa thì khỏi viết. Chạy tệp này, máy in ra những từ còn thiếu
NGHIA = ''
# ---- câu mời em chạm vào nhân vật giữa phim (ô tap trong kịch bản): { 'horse': ['Tap the horse!', 'Chạm vào con ngựa'] }
CHAM = {}
if __name__ == '__main__': T.xong('{MA}', { {CAC_MUC} }, NGHIA, CHAM, parent=NHA)
'''
def ten_co():
    """đọc thẳng từ mã nguồn và thư mục, nên thêm cảnh, nhân vật, cử động mới thì danh sách tự dài ra"""
    r = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read(); st = 'js/stage/'; mang = lambda t, n: re.findall(r"'([^']+)'", re.search(n + r' = \[(.*?)\]', t, re.S).group(1)); khoi = lambda t, n: re.search(r'export const ' + n + r' = \{\n(.*?)\n\};?', t, re.S).group(1)
    sets = r(st + 'sets.js'); face = r(st + 'face.js'); t3 = r('js/three3d.js'); fx = r(st + 'film.js'); vt = lambda d, e: sorted(f[:-len(e)] for f in os.listdir(os.path.join(ROOT, d)) if f.endswith(e))
    rieng = ''.join(r(st + f) for f in sorted(os.listdir(os.path.join(ROOT, st))) if re.fullmatch(r'ep\d+\.js', f)); them = lambda k: re.findall(r'^' + k + r'\.(\w+) =', rieng, re.M)  # vai, vật, bối cảnh, đồ cầm tay riêng của từng tập
    canh = r('tools/voice/canh.py'); sys.path.insert(0, os.path.join(HERE, 'voice'))
    return dict(sets=[x for x in re.findall(r'^  async (\w+)\s*\(', khoi(sets, 'SETS'), re.M) + re.findall(r'^SETS\.(\w+) =', sets, re.M) if x not in ('map', 'studio')] + them('CANH'), nhac=vt('tools/voice/nhac', '.mp3'), nv=[m for m in vt('models', '.json') if m != 'props'] + them('VAT'),
        act=re.findall(r'^  (\w+): \(', khoi(r(st + 'actions.js'), 'ACTIONS'), re.M), thu=sorted(set(re.findall(r"go\('(\w+)'\)", r(st + 'beast.js')))), mat=mang(face, 'EYES'), mieng=mang(face, 'MOUTHS'), cam=re.findall(r'(\w+): \[\'[LR]\'', re.search(r'export const HOLD = \{(.*)\};', fx).group(1)) + them('CAM'),
        fx=sorted(set(re.findall(r"x\.fx === '(\w+)'", fx))), sfx=re.findall(r'[\s,(](\w+)=\[\(', canh[canh.index('HIEU_UNG = dict('):]), hinh=[x for x in re.findall(r"case '(\w+)'", t3) if x != 'hero'], giong=list(doc(os.path.join(HERE, 'voice/giong/giong.json'))))
def dien(t, **k):
    for a, b in k.items(): t = t.replace('{' + a + '}', b).replace('{' + a + '!r}', repr(b))
    return t
def main(ma, en, vi, chu_de):
    if not re.fullmatch(r'ep\d\d+', ma): sys.exit(f'Mã tập phải có dạng ep02, ep03, ep10. Bạn viết: {ma}')
    if not en.strip() or not vi.strip(): sys.exit('Cần đủ tên tiếng Anh và tên tiếng Việt.')
    C = doc(CAT); E = C['episodes']; cd = [t['id'] for t in C['topics']]
    if chu_de not in cd: sys.exit(f'Chưa có chủ đề "{chu_de}". Đang có: {", ".join(cd)}. Muốn mở chủ đề mới thì thêm một dòng vào ô "topics" của content/catalog.json rồi chạy lại.')
    f = [f'{HERE}/content/{ma}.py', f'{HERE}/content/{ma}_bai.py']; co = [os.path.relpath(p, ROOT) for p in [*f, f'{CO}/{ma}.json', f'{CO}/{ma}.lesson.json'] if os.path.exists(p)]
    if co or any(e.get('id') == ma for e in E): sys.exit(f'Tập {ma} đã có ({", ".join(co) or "trong danh mục"}). Hãy chọn mã khác.')
    N = ten_co(); nn = lambda L: ' '.join(L); lv = [l['id'] for l in C['levels']]
    open(f[0], 'w', encoding='utf-8').write(dien(PHIM, MA=ma, EN=en, VI=vi, SETS=nn(N['sets']), MUSIC=nn(N['nhac']), CAST=nn(N['nv']), ACTS=nn(N['act']), EYES=nn(N['mat']), MOUTHS=nn(N['mieng']), SFX=nn(N['sfx'])))
    muc = '\n'.join(dien(MUC, L=l.upper(), VAI='quan', HINH=nn(N['hinh']), TRINH='A2 · Tham chiếu Cambridge Flyers' if i else 'Pre-A1 đến A1 · Tham chiếu Cambridge Starters, Movers') for i, l in enumerate(lv))
    open(f[1], 'w', encoding='utf-8').write(dien(BAI, MA=ma, VI=vi, MUC=muc, CAC_MUC=', '.join(f"'{l}': {l.upper()}" for l in lv)))
    cu = next((e for e in E if not e.get('id') and en.strip().lower() == str(e.get('en', '')).lower()), None)  # phim đã hiện "sắp có" thì gắn mã vào dòng đó, không thêm dòng trùng tên
    if cu: i = E.index(cu); E[i] = dict(id=ma, **{**cu, 'vi': vi, 'topic': chu_de, 'ready': False}); E[i].setdefault('levels', lv); E[i].setdefault('stills', 'img/' + ma)
    else: E.append(dict(id=ma, topic=chu_de, en=en, vi=vi, place='', tease='', ready=False, levels=lv, cover='', stills='img/' + ma))
    ghi_danh_muc(C)
    print(f'Đã mở tập {ma}: {en} ({vi}).\n  Kịch bản: tools/content/{ma}.py\n  Bài học : tools/content/{ma}_bai.py\n  Danh mục: content/catalog.json, đang để "sắp có"' + (', gắn vào dòng có sẵn' if cu else ', nhớ viết nơi diễn ra (place), câu giới thiệu (tease) và ảnh bìa (cover)') + f'\nViết xong chạy: python3 tools/check_ep.py {ma}')
if __name__ == '__main__':
    if len(sys.argv) != 5: sys.exit(__doc__)
    main(*sys.argv[1:])
