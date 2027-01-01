"""Sự tích Hồ Gươm, bản Beginner: dàn cảnh cho kịch bản docs/kich-ban/ep05-beginner.json ⇒ content/ep05a.json
Cách dựng: docs/PHIM-MOI.md. Mẫu: tools/content/ep01a.py, tools/content/ep03a.py"""
import json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..'); K = json.load(open(f'{R}/docs/kich-ban/ep05-beginner.json'))
N = [b for s in K['canh'] for b in s['nhip']]; S = []; cau = [0]
SAU = ('nonla', 'chuoi', 'guomvo')          # đồ cầm, đội: xếp sau mọi nhân vật trong vai, không thì lúc cắt cảnh chậm một khung
DAN = {1: 0.5, 3: 1.2, 8: 0.3, 12: 1.7, 15: 1.5, 19: 1.5, 21: 1.5, 27: 0.3, 31: 2.3, 39: 1.7, 57: 0.4, 60: 1.6, 70: 0.9}  # lời dẫn chen vào nhịp vốn không lời: cất tiếng ở giây thứ mấy, để chừa chỗ cho tiếng động và hành động chính
def canh(set, music, cast, noi=None, start=None): cast = {**{k: v for k, v in cast.items() if k not in SAU}, **{k: cast[k] for k in SAU if k in cast}}; S.append(dict(set=set, music=music, **({'noi': noi} if noi else {}), **({'start': start} if start else {}), cast=cast, beats=[]))
def B(i, cam, *do, cuts=None, camd=None, **k):
    n = N[i]; b = dict(w=n.get('ai') or 'nar', giay=n['giay']); i in DAN and b.update(pre=DAN[i])
    if n.get('en'): b['a'] = [n['en'], n['vi']]; b['cau'] = cau[0]; cau[0] += 1
    if n.get('ai') == 'leloi' and 'vua' in S[-1]['cast']: b['noi'] = 'vua'          # cùng một người, thuyền rồng mặc áo vua
    b.update(cam=cam, do=list(do)); cuts and b.update(cuts=cuts); camd and b.update(camd=camd); b.update(k); assert len(S) and i == sum(len(s['beats']) for s in S), i; S[-1]['beats'].append(b)
def O(o, **k): return dict(o=o, **k)
def C(cam, **k): return dict(cam=cam, **k)
def D(o, x, z, s=0, **k): return dict(o=o, to=[x, z], dur=.001, lui=1, s=s, **k)          # đặt sang chỗ mới đúng lúc cắt cảnh
ch = lambda n: [n - 1, n - 1]          # từ thứ n, đếm từ 1 (film.js đếm từ 0)
# khung hình "hai bàn tay mở ra", ngang ngực, cùng một cỡ cho nhịp 12, 55, 63. (x, y, z): chỗ hai bàn tay
TAY = lambda x, y, z, k=1.0: [x, y + .22, z + 2.45 * k, x, y + .06, z, 30]

# ------------------------------------------------------------------ 1. Tiếng gọi dưới hồ
# Quy tìm thấy cụ Rùa Vàng và biết thanh gươm của cụ vẫn còn ở chỗ Lê Lợi
# Nhạc: Wonder mở bằng hai nốt thưa như tiếng gọi từ xa, ngân rộng khi cụ nổi lên rồi thu lại thành hai nốt ấy lúc bóng gươm hiện ra.
# Nối sang cảnh sau: Vòng nước quanh mai cụ mở rộng thành vòng nước quanh một tấm lưới vừa chạm mặt sông.
canh('lake', 'wonder', dict(quy=dict(p=[-3.2, .82], r=1.4, act='run'), quan=dict(p=[-4.5, 1.15], r=1.4), queenie=dict(p=[-5.0, .74], r=1.4), hush=dict(p=[1.55, 1.72], y=.02, r=-.3, scale=.60, act='idle'),
     kimquy=dict(p=[.62, -1.7], y=-2.7, scale=3, act='boi', hide=1), maicu=dict(p=[0, 0], act='kimquy', hide=1), bongbong=dict(p=[2.0, -1.4], r=3.14, act='thua', hide=1), bongrua=dict(p=[-.10, -.42], scale=1.25, hide=1), vongho=dict(p=[1.1, -2.6], act='deu'), bongleloi=dict(p=[-1.55, -.62], scale=2.1, hide=1), nuakiem=dict(p=[-1.7, -.7], hide=1), nuachuoi=dict(p=[-1.3, -.7], hide=1)))
# 0 · 3.5 giây · kimquy: Quy... Quy...  (Call from far away, then a little closer.)
#   Hình: Quy chạy dọc bờ hồ theo tiếng gọi, Quân và Queenie theo sau.
B(0, [[-1.5, 1.05, 5.0, -1.9, .66, .6, 32], [.30, 1.0, 4.5, -.10, .62, .5, 32]],
  O('hush', s=0, face=['shut', 'tiny']), O('quy', act='run', to=[-.05, .78], dur=3.3, s=0, face=['wow', 'smile']), O('quy', act='nghekho', s=3.3, turn=2.4, face=['wow', 'o']), O('quan', act='run', to=[-1.10, 1.18], dur=3.5, s=.25, face=['wow', 'o']), O('queenie', act='run', to=[-1.62, .76], dur=3.6, s=.35, face=['wow', 'o']), pre=.5, post=.5, camd=[[-2.0, 1.0, 5.0, -2.2, .72, .6, 33], [.0, 1.0, 4.8, -.35, .66, .5, 33]])
# 1 · 3.5 giây · KHÔNG LỜI
#   Hình: Quân chạy vượt lên trước tìm quanh gốc cây. Một hàng bong bóng dưới hồ dừng ngay bên bóng Quy in trên mặt nước.
#   Tiếng: Tiếng chân trên cỏ thưa dần, tiếng ù trầm từ dưới nước nghe mỗi lúc một gần.
B(1, [[.90, 1.0, 5.0, .75, .62, .6, 33], [1.55, 1.0, 4.8, 1.40, .62, .6, 33]],
  O('quy', act='idle', s=0, turn=2.5), O('quan', act='run', to=[2.35, 1.02], dur=1.25, s=.02, face=['wow', 'o'], then='nhinquanh'), O('queenie', act='run', to=[-.85, .82], dur=.8, s=.3), O('queenie', s=1.0, act='idle', turn=.6, look=.4),
  D('quy', -.38, .60, s=1.7, turn=2.55, act='cuinhin'), O('bongrua', show=1, s=1.7, act='hien'), D('queenie', 3.6, 1.0, s=1.7, turn=-1.2), D('bongbong', 2.1, -1.30, s=1.7), O('bongbong', show=1, s=1.7), O('bongbong', to=[.42, -.45], dur=1.35, lui=1, s=1.75), O('quy', s=3.1, act='nghekho', turn=2.2, face=['wow', 'o']),
  cuts=[C([[.40, 1.60, 2.75, .02, .20, -.10, 34], [.30, 1.55, 2.60, -.02, .18, -.12, 34]], s=1.70)])
# 2 · 3 giây · queenie: Quy! It's under the water!  (Follow the bubbles and call Quy over in surprise.)
#   Hình: Queenie chỉ về phía hàng bong bóng đang lớn dần.
B(2, [[.45, .98, 3.55, .28, .56, .35, 31], [.38, .92, 3.25, .26, .52, .30, 31]],
  D('quy', -.38, .74, turn=1.2, act='idle', face=['wow', 'o']), O('bongrua', show=0, s=0), D('queenie', .98, .82, turn=-.75, act='chixuong', face=['wow', 'a']), D('quan', 2.3, 1.1, act='idle', turn=-1.2), O('queenie', chu=ch(2), act='chixuong', turn=-.95), O('quy', chu=ch(3), turn=2.3), D('bongbong', .28, -.32), O('bongbong', act='lon', s=.1), O('quy', het=.1, act='shock', turn=2.3), pre=.15, post=.4)
# 3 · 5 giây · KHÔNG LỜI
#   Hình: Một chiếc đầu vàng từ từ nhô lên trước mặt Quy. Máy quay lùi xa đến khi thấy cả chiếc mai lớn như một hòn đảo nhỏ.
#   Tiếng: Bong bóng vỡ lụp bụp, nước đổ ào xuống hai bên mai rồi lắng dần.
B(3, [[-1.10, .86, 3.6, .10, .55, -.1, 32], [-.95, .86, 3.7, .16, .72, -.1, 32]],
  O('bongbong', show=0, s=1.1), D('queenie', -2.15, 1.0, turn=2.0, act='idle', face=['wow', 'o']), D('quan', 2.35, .95, turn=-2.0, act='idle', face=['wow', 'o']), D('quy', -.85, .70, turn=2.0, act='idle', face=['wow', 'o']),
  O('kimquy', show=1, s=0, face=['shut', 'smile']), O('maicu', show=1, s=0), O('kimquy', y=.30, dur=2.7, s=.25), O('vongho', to=[.62, -.55], dur=.001, lui=1, s=0), O('kimquy', s=2.35, face=['happy', 'smile']), *[dict(fx='splash', p=[.62 + x, .05, z], n=n, s=t) for t, x, z, n in ((.55, 0, -.2, 18), (1.05, -.7, -.3, 16), (1.1, .7, -.3, 16), (1.75, -1.5, -1.6, 14), (1.8, 1.6, -1.6, 14))], O('quy', act='shock', s=.8), O('queenie', act='shock', s=1.0), O('quan', act='shock', s=1.1), O('quy', s=2.6, act='idle', face=['happy', 'a']),
  cuts=[C([[-.95, .86, 3.7, .16, .72, -.1, 32], [-1.5, 1.60, 7.3, .50, .98, -.6, 34]], s=2.45)], post=.2)
# 4 · 3.5 giây · quy: Grandpa! You're here! You're so big!  (Cry out with delight, then slow down in wonder.)
#   Hình: Quy ôm lấy má cụ vừa hạ xuống ngang bãi cỏ.
B(4, [[-.55, 1.02, 3.95, -.02, .80, .30, 32], [-.62, 1.0, 3.55, -.08, .80, .35, 32]],
  O('quy', act='run', to=[-.36, .66], dur=.45, s=0, then='omma', turn=.85, face=['happy', 'a']), O('quy', act='omma', s=.45, turn=.85, face=['happy', 'a']), O('kimquy', act='boidui', s=.5, turn=-.05, face=['soft', 'smile']), O('quy', chu=ch(5), act='cheer', turn=.45, face=['happy', 'a']), O('quy', het=.0, act='omma', turn=.85, face=['happy', 'grin']), pre=.4, post=.6)
# 5 · 3 giây · kimquy: Quy, where's my sword?  (Enjoy the hug, then ask very gently.)
#   Hình: Cụ nhìn xuống khoảng nước trống giữa hai chân trước.
B(5, [[.95, 1.05, 4.6, .52, .80, .1, 32], [.82, 1.02, 4.2, .56, .74, .15, 32]],
  O('quy', s=0, act='omma', turn=.85, face=['soft', 'smile']), O('kimquy', act='boi', s=0, turn=0, face=['soft', 'smile']), O('kimquy', act='boicui', chu=ch(4), tu=0, face=['sad', 'o']), O('quy', act='idle', chu=ch(4), turn=.6, face=['wow', 'o']), O('vongho', act='mot', to=[.60, .02], dur=.001, lui=1, chu=ch(4)), pre=.3, post=.5)
# 6 · 2.5 giây · queenie: Who has it, Grandpa?  (Sit beside Quy and ask with quiet interest.)
#   Hình: Queenie ngồi xuống bên Quy đang ngơ ngác nhìn cụ.
B(6, [[-.95, .68, 3.55, -.78, .46, .8, 30], [-.98, .64, 3.30, -.78, .46, .8, 30]],
  D('quy', -.42, .92, turn=.35, act='ngoiday', face=['side', 'wavy']), D('queenie', -1.75, 1.02, turn=1.2, act='idle', face=['open', 'smile']), O('queenie', to=[-1.10, 1.02], dur=.5, s=.02), O('queenie', s=.52, act='ngoiday', turn=.55, face=['open', 'o']), O('kimquy', act='boi', s=0, turn=-.35), O('quy', het=.1, look=-.5, turn=.1, face=['wow', 'tiny']), pre=.6, post=.35)
# 7 · 4 giây · kimquy: Le Loi! But it's still my sword!  (Say his name warmly, then stress MY with a chuckle.)
#   Hình: Trên mặt hồ hiện bóng Lê Lợi cầm một thanh gươm sáng.
B(7, [[-.20, 1.70, 6.0, -.35, .66, -.1, 34], [-.40, 1.70, 5.6, -.55, .66, -.2, 34]],
  D('queenie', -2.45, 1.10, turn=2.6, act='idle'), D('quy', -.05, 1.12, turn=-2.7, act='idle'), D('quan', 2.35, 1.0, turn=-1.6, act='idle'), O('kimquy', act='boi', s=0, turn=-.25, face=['happy', 'a']), O('bongleloi', show=1, act='hien', chu=ch(1)), dict(fx='spark', p=[-1.55, .5, -.6], chu=ch(1), n=26), O('queenie', act='shock', chu=ch(2), turn=2.5), O('quy', act='shock', chu=ch(2), turn=-2.5), O('kimquy', turn=0, chu=ch(3)), O('kimquy', act='boilac', chu=ch(6), face=['happy', 'grin']), O('kimquy', chu=ch(6), grow=[3, 3.05], dur=.18), O('kimquy', chu=ch(7), grow=[3.05, 3], dur=.18), O('bongleloi', act='tan', het=0), O('bongleloi', show=0, het=.68), D('nuakiem', -.95, -.30), D('nuachuoi', -.70, -.30), O('nuakiem', show=1, pop=1, het=.42), O('nuachuoi', show=1, pop=1, het=.42), pre=.2, post=.85)
# 8 · 4 giây · KHÔNG LỜI
#   Hình: Bóng lưỡi gươm và chuôi gươm trôi về hai phía. Quy giậm chân, vòng sáng cuốn cả ba bạn cùng Hush đang ngủ trên cỏ vào giữa hai vệt nước.
#   Tiếng: Hai tiếng ngân tách xa nhau, một tiếng thình êm rồi tiếng lưới xòe phạch.
B(8, [[-.75, 1.95, 3.15, -.80, .18, -.35, 34], [-.75, 1.90, 3.0, -.80, .14, -.35, 34]],
  O('nuakiem', to=[-1.62, -.26], dur=1.15, lui=1, s=.3), O('nuachuoi', to=[.0, -.26], dur=1.15, lui=1, s=.3), *[D(w, x, z, act='idle', turn=2.8) for w, x, z in (('queenie', -3.3, 1.3), ('quy', 1.4, 1.3))],
  D('quy', -.10, 1.10, s=1.55, act='idle', turn=.05, face=['shut', 'wavy']), D('quan', .70, 1.02, s=1.55, act='idle', turn=-.6, face=['wow', 'o']), D('queenie', -.88, 1.02, s=1.55, act='idle', turn=.6, face=['wow', 'o']), D('hush', .38, 1.62, s=1.55, turn=-.2, face=['shut', 'tiny']), O('kimquy', act='boi', s=1.55, turn=-.1, face=['soft', 'smile']), D('nuakiem', -2.1, .02, s=1.55), D('nuachuoi', 1.9, .12, s=1.55),
  O('quy', act='giamchan', s=1.72, face=['shut', 'a']), dict(shake=.55, s=2.02), dict(fx='dust', p=[-.1, .12, 1.15], s=2.02, n=14), dict(portal=[-.05, .72, 1.05], dur=3, s=2.15), *[O(w, act='shock', s=2.2, face=['wow', 'a']) for w in ('quan', 'queenie', 'quy')], O('hush', s=2.35, face=['wow', 'o'], act='shock'), *[O(w, act='fall', to=[-.05, 1.02], y=.55, dur=.85, lui=1, s=2.55 + i * .16) for i, w in enumerate(('hush', 'quan', 'queenie', 'quy'))], *[O(w, grow=[1, .15], dur=.6, s=2.85 + i * .16) for i, w in enumerate(('hush', 'quan', 'queenie', 'quy'))], *[O(w, show=0, s=3.45 + i * .16) for i, w in enumerate(('hush', 'quan', 'queenie', 'quy'))],
  cuts=[C([[-.05, 1.15, 5.0, -.05, .72, .9, 33], [-.05, 1.0, 3.9, -.05, .72, .9, 33]], s=1.55)], post=.1, camd=[[-.50, 1.95, 4.4, -.52, .30, -.35, 34], [-.50, 1.90, 4.2, -.52, .28, -.35, 34]])

# ------------------------------------------------------------------ 2. Chiếc nón đi đâu
# Quân trả nón cho bác Lê Thận đúng lúc bác kéo lên một lưỡi gươm không có chuôi
# Nhạc: River nhún nhẹ theo dây lưới, ngắt một nhịp khi Quy đứng dậy rồi nhường chỗ cho tiếng ngân từ miếng sắt.
# Nối sang cảnh sau: Tiếng sắt chạm đáy giỏ bên sông vang thêm một lần khi chiếc giỏ chạm nền nhà bác Lê Thận.
canh('bensong', 'river', dict(fisher=dict(m='lethan', p=[-1.25, .42], r=2.7, act='keoluoi'), luoikeo=dict(p=[-.62, -1.25]), nonla=dict(p=[1.66, 1.42], act='dat'), gioca=dict(p=[.36, .84]), giosang=dict(p=[-.30, 1.32], act='trong', hide=1), quan=dict(p=[1.88, 1.18], r=-.5, hide=1), queenie=dict(p=[2.75, .98], r=-.8, hide=1), quy=dict(p=[1.05, 1.22], r=-1.2, hide=1), satrong=dict(p=[0, 0], act='fisher', hide=1), luoiguom=dict(p=[0, 0], act='fisher', hide=1)), noi=dict(vong=[.5, .5], dur=1.0))
# 9 · 3.5 giây · KHÔNG LỜI
#   Hình: Ba bạn hiện ra trên bãi cỏ phía sau bác Lê Thận đang kéo lưới. Quân đội ngay chiếc nón bên giỏ cá, vành nón sụp xuống che kín mắt.
#   Tiếng: Dây lưới sàn sạt, cá quẫy trong giỏ, nan nón sột soạt.
B(9, [[.35, 1.20, 5.6, .30, .66, .5, 34], [1.32, .92, 4.0, 1.40, .58, 1.0, 31]],
  *[O(w, show=1, pop=1, s=.10 + i * .14) for i, w in enumerate(('quy', 'quan', 'queenie'))], O('quy', act='botai', s=.55, face=['side', 'smile']), O('quan', act='cuinhin', s=.8, turn=-.3, face=['wow', 'grin']), O('nonla', act='quan', s=1.30), O('quan', act='carry', s=1.25), O('quan', act='up', s=1.75, face=['happy', 'grin']), O('nonla', act='supquan', s=2.05), O('quan', act='somam', s=2.25, turn=-.5, face=['shut', 'o']), O('queenie', act='idle', s=.6, turn=-1.0, face=['open', 'smile']), O('queenie', s=2.3, act='shock', face=['wow', 'o']), pre=.9, post=.4)
# 10 · 2 giây · quan: Where's the fish?  (Listen for the fish and ask eagerly.)
#   Hình: Quân ngồi phịch xuống chiếc mai tròn cạnh giỏ.
B(10, [[1.45, .92, 4.35, 1.36, .70, 1.2, 31], [1.12, .90, 4.05, 1.08, .70, 1.2, 31]],
  O('quan', to=[1.20, 1.26], dur=.55, lui=1, s=0, turn=-.45), O('quan', act='ngoimai', s=.42), O('quan', y=.20, dur=.25, s=.40), O('quy', s=.68, grow=[1, .93], dur=.10, face=['wow', 'o']), O('quy', s=.80, grow=[.93, 1], dur=.15), dict(fx='dust', p=[1.1, .30, 1.3], s=.68, n=8), O('queenie', act='idle', s=.5, face=['wow', 'tiny']), pre=.7, post=.25)
# 11 · 3.5 giây · quy: Hey! My shell isn't a chair!  (Stand up with a grunt, then squeal in protest.)
#   Hình: Bốn chân Quy bật dậy, chở cả Quân lẫn chiếc nón đi mấy bước.
B(11, [[1.08, .90, 4.05, 1.04, .70, 1.25, 31], [.08, .90, 4.15, .16, .70, 1.25, 31]],
  O('quan', act='ngoichao', s=.12, turn=-.45, face=['wow', 'a']), O('nonla', act='dauquan', s=.45), O('quan', y=.26, dur=.2, s=.12), O('quy', act='bo', s=.12, turn=-.85, face=['grump', 'a']), O('quy', to=[.12, 1.34], dur=2.7, lui=1, s=.45), O('quan', to=[.26, 1.38], dur=2.7, lui=1, s=.45), dict(fx='dust', p=[1.1, .05, 1.3], s=.5, n=10), O('quan', s=1.6, face=['happy', 'a']), O('queenie', act='run', to=[1.05, .82], dur=1.9, s=1.2), pre=.15, post=.35)
# 12 · 4.5 giây · KHÔNG LỜI
#   Hình: Queenie chỉ về phía bác Lê Thận đang nheo mắt dưới nắng. Quân đứng trước bác, đưa nón bằng hai tay rồi mở hai tay ra khi bác nhận lấy.
#   Tiếng: Tiếng chân Quy dừng lại, nan nón khẽ kêu, dây lưới bỗng căng đánh phựt.
B(12, [[-.30, 1.05, 4.6, -.38, .72, .6, 32], [-.38, 1.0, 4.35, -.46, .70, .6, 32]],
  O('luoikeo', show=0, s=0), D('fisher', -1.25, .62, turn=.35, act='nheonang', face=['shut', 'wavy']), D('queenie', .66, .80, act='point', turn=-1.05, face=['open', 'o']), D('quy', 1.32, 1.0, act='idle', turn=-1.0, face=['open', 'smile']), D('quan', -.10, 1.0, act='idle', turn=-.9, y=0, face=['open', 'o']), O('quan', act='run', to=[-.55, .66], dur=.75, s=.65), O('quan', s=1.4, act='nangtay', turn=-1.25), O('nonla', act='quan', s=1.35), D('fisher', -1.18, .66, s=1.5, turn=1.25, act='idle', face=['open', 'smile']), D('quan', -.46, .66, s=1.5, turn=-1.25, act='nangtay', face=['open', 'smile']),
  O('fisher', act='nangtay', s=2.0, face=['happy', 'smile']), O('nonla', act='fisher', s=2.55), O('quan', act='motay', s=2.65, face=['soft', 'smile']), O('nonla', act='daufisher', s=3.75), O('fisher', act='up', s=3.55), O('fisher', act='idle', s=4.15),
  cuts=[C([TAY(-.82, .46, .66, 1.06), TAY(-.82, .46, .66)], s=1.5)], pre=.1, post=.35)
# 13 · 5 giây · fisher: And what's this? Iron! It's in my net again!  (Look into the net, then sigh in disbelief.)
#   Hình: Bác Lê Thận kéo lên một miếng sắt dài còn phủ đầy rong.
B(13, [[-.62, 1.0, 4.3, -.85, .74, .3, 32], [-.95, .98, 3.25, -1.02, .74, .4, 31]],
  D('fisher', -1.25, .42, turn=2.5, act='keoluoi', face=['wow', 'o']), O('luoikeo', show=1, act='giat', s=0), D('quan', -.02, .72, turn=-1.3, act='shock', face=['wow', 'o']), D('queenie', .55, .62, turn=-1.2, act='idle'), D('quy', 1.05, .95, turn=-1.4, act='idle'), dict(fx='splash', p=[-.62, .1, -1.2], s=.35, n=16), dict(fx='splash', p=[-.62, .1, -1.2], s=1.0, n=22), O('luoikeo', show=0, s=1.15), O('satrong', show=1, pop=1, s=1.15), O('fisher', act='doguom', s=1.15, turn=.30, face=['wow', 'o']), O('fisher', chu=ch(4), face=['wow', 'a']), O('fisher', chu=ch(6), face=['sad', 'wavy']), O('quan', act='idle', s=1.6), pre=.9, post=.4)
# 14 · 4 giây · queenie: It's a sword! But where's the handle?  (Recognize the blade, then pause at the empty end.)
#   Hình: Queenie chỉ vào chỗ vệt sáng trên lưỡi gươm đột ngột dừng lại.
B(14, [[-.62, .92, 3.75, -.72, .66, .55, 31], [-.68, .88, 3.35, -.74, .64, .55, 30]],
  D('fisher', -1.25, .42, turn=.22, act='doguom', face=['wow', 'o']), O('satrong', show=0, s=.02), O('luoiguom', show=1, s=.02), dict(fx='spark', p=[-1.15, .55, .85], s=.02, n=18), D('queenie', -.12, .70, turn=-.75, act='idle', face=['wow', 'o']), D('quan', .75, .60, turn=-1.2, act='idle'), D('quy', 1.05, 1.1, turn=-1.4, act='idle'), O('queenie', act='shock', chu=ch(1), face=['wow', 'a']), O('queenie', act='point', chu=ch(5), turn=-.95, face=['open', 'o']), O('fisher', look=.35, chu=ch(5)), pre=.3, post=.5)
# 15 · 3.5 giây · KHÔNG LỜI
#   Hình: Bác đặt lưỡi gươm còn bọc lưới vào giỏ. Qua những khe tre, ánh vàng hắt lên khuôn mặt ba bạn đang đứng nhìn.
#   Tiếng: Một tiếng cộp dưới đáy giỏ, tiếng ngân mỏng kéo dài qua tiếng nước sông.
B(15, [[-.42, .84, 4.5, -.42, .58, 1.0, 31], [-.38, .70, 3.95, -.36, .56, 1.1, 30]],
  D('gioca', 1.75, .5), O('giosang', show=1, s=0), D('fisher', -1.12, .98, turn=.85, act='doguomthap', face=['open', 'smile']), D('quan', -.52, .62, turn=.25, act='cuinhin', face=['wow', 'o']), D('queenie', .12, .66, turn=-.25, act='cuinhin', face=['wow', 'smile']), D('quy', .62, .98, turn=-.75, act='cuinhin', face=['wow', 'o']), O('fisher', act='datthap', s=.25), O('luoiguom', show=0, s=.85), O('giosang', act='im', s=.85), dict(shake=.15, s=.88), O('fisher', act='idle', s=1.3), O('giosang', act='sang', s=1.45), *[O(w, s=1.7 + i * .15, face=['wow', 'a']) for i, w in enumerate(('quan', 'queenie', 'quy'))], *[O(w, s=2.5, look=k, face=['happy', 'smile']) for w, k in (('quan', .3), ('quy', -.3))])

# ------------------------------------------------------------------ 3. Hai tiếng ngân
# Lưỡi gươm sáng lên khi Lê Lợi tới và gọi một ánh sáng khác từ phía cây đa
# Nhạc: Wonder giữ một nốt rất khẽ dưới lời kể, sau đó để hai tiếng ngân gần xa thay nhau dẫn đường.
# Nối sang cảnh sau: Tiếng ngân ngoài cửa đáp lại tiếng gươm trong nhà rồi dẫn thẳng tới những chiếc lá đang rung trên cây đa.
canh('nhathan', 'wonder', dict(giosang=dict(p=[1.85, -1.02], y=.5, act='im', scale=1.05), fisher=dict(m='lethan', p=[1.25, -.72], r=.5, act='doguomthap'), leloi=dict(p=[-3.9, .1], r=1.4), quan=dict(p=[-.85, .62], r=.3), queenie=dict(p=[-1.45, .35], r=.4), quy=dict(p=[-.30, .92], r=.1), vetsang=dict(p=[1.55, -1.10], r=3.1416, scale=3.9, hide=1), luoiguom=dict(p=[0, 0], act='fisher', hide=1), cuanha=dict(p=[0, 4.0], r=3.1416, hide=1)), noi='cat')
# 16 · 4.5 giây · nar: Le Loi and Le Than fight the invaders.  (Tell this part quietly, with steady resolve.)
#   Hình: Lê Lợi bước vào nhà bác Lê Thận, chiếc giỏ ở góc nhà bỗng sáng lên.
B(16, [[1.35, 1.05, 4.2, 1.35, .62, -.6, 32], [.30, 1.15, 5.2, .15, .82, -.3, 34]],
  O('giosang', y=0, dur=.16, s=.02), dict(fx='dust', p=[1.85, .05, -.85], s=.17, n=12), dict(shake=.2, s=.17), O('fisher', act='idle', s=.45, face=['open', 'smile']), O('leloi', act='walk', to=[.42, .02], dur=2.6, s=.35), O('leloi', s=2.95, act='idle', turn=1.0, face=['wow', 'o']), O('fisher', act='bow', turn=-1.0, s=1.6), *[O(w, turn=t, s=1.2, act='idle') for w, t in (('quan', -.4), ('queenie', -.6), ('quy', -.4))], O('giosang', act='choi', s=2.75), O('fisher', act='shock', s=2.95, turn=.4, face=['wow', 'o']), *[O(w, act='shock', s=3.0, turn=1.2, face=['wow', 'o']) for w in ('quan', 'queenie', 'quy')], pre=.35, post=.4)
# 17 · 4.5 giây · quan: Oh! Where's that light? Is it under the bed?  (Kneel down and ask quickly into the dark.)
#   Hình: Quân quỳ xuống nhìn vệt vàng chạy ngang gầm giường tre.
B(17, [[-.72, .66, 2.75, -1.10, .34, -.7, 33], [-.80, .52, 2.35, -1.22, .30, -.8, 33]],
  O('vetsang', show=1, s=0), D('quan', -.58, -.38, act='idle', turn=-.7, face=['wow', 'o']), D('leloi', 1.95, .1, turn=1.4), D('queenie', 1.3, .15, turn=-.8), D('quy', 1.9, .7, turn=.8), D('fisher', 2.6, -.5, turn=-.5), O('quan', act='quynhin', s=.35, turn=-.42, face=['wow', 'a']), O('quan', chu=ch(6), turn=-.75), pre=.45, post=.4)
# 18 · 4 giây · queenie: No! It's in the corner! It's the sword!  (Trace the light back and call out excitedly.)
#   Hình: Queenie chỉ về chiếc giỏ đang hắt ánh vàng lên hai vách nhà.
B(18, [[.55, 1.0, 4.2, .95, .66, -.4, 33], [.95, .98, 3.85, 1.32, .66, -.5, 32]],
  O('vetsang', show=1, s=0), D('queenie', .42, -.02, turn=-.1, act='idle', face=['open', 'o']), D('quan', -.45, .25, act='idle', turn=1.0), D('leloi', 2.72, .05, turn=-.9, act='idle'), D('fisher', 2.55, -.85, turn=-.6, act='idle'), D('quy', -.95, -.05, turn=1.0), O('queenie', act='lacdau', chu=ch(1)), O('queenie', act='point', chu=ch(3), turn=.75, face=['wow', 'a']), O('giosang', act='choi', chu=ch(5)), O('queenie', chu=ch(8), act='shock', face=['happy', 'a']), O('quan', act='shock', chu=ch(8), face=['wow', 'a']), pre=.2, post=.45)
# 19 · 4 giây · KHÔNG LỜI
#   Hình: Bác Lê Thận nâng lưỡi gươm còn bọc lưới trước mặt Lê Lợi. Hai chữ Thuận Thiên hiện rõ giữa hoa văn giống hệt trên mai cụ Rùa Vàng.
#   Tiếng: Lưới tre cọ nhẹ trên sắt, hai tiếng ngân trong vắt vang lên.
B(19, [[.55, 1.0, 3.8, .50, .74, -.1, 32], [.46, .94, 3.3, .42, .70, -.05, 31]],
  O('giosang', act='trong', s=0), O('vetsang', show=0, s=0), D('fisher', .02, -.05, turn=.25, act='doguom', face=['open', 'smile']), O('luoiguom', show=1, s=0), D('leloi', 1.12, .02, turn=-.95, act='idle', face=['wow', 'o']), D('quan', -.72, .22, turn=1.0), D('queenie', -.85, -.42, turn=1.0), D('quy', -.28, .66, turn=1.0, act='idle', face=['wow', 'o']), O('leloi', act='cuinhin', s=.4), O('quy', s=1.5, face=['happy', 'o']),
  cuts=[C([[.10, .68, 1.75, .06, .56, .2, 30], [.16, .66, 1.55, .10, .56, .2, 30]], s=1.55)])
# 20 · 3.5 giây · KHÔNG LỜI
#   Hình: Quy chạy ra cửa theo tiếng ngân đáp lại. Qua vai cậu, một đốm vàng lóe lên giữa tán đa xa xa.
#   Tiếng: Một tiếng ngân từ xa vọng tới, gió lùa qua lá đa.
B(20, [[.05, 1.20, -1.55, .05, .90, 3.0, 36], [.22, 1.08, .55, .25, 1.10, 4.0, 33]],
  O('luoiguom', show=0, s=0), O('giosang', show=0, s=0), O('cuanha', show=1, s=0), D('fisher', 4.4, -1.0), D('leloi', 4.8, -.4), D('quan', -4.2, .2), D('queenie', -4.6, .4), D('quy', -.55, -.15, turn=.1, act='run'), O('quy', act='run', to=[-.12, 2.55], dur=1.35, s=.05), O('quy', s=1.42, act='idle', turn=.05), O('quy', s=1.75, act='nghekho', turn=.30), O('cuanha', act='loe', s=1.95), O('quy', s=2.6, act='point', turn=.12), pre=.1, post=.2)

# ------------------------------------------------------------------ 4. Dưới một chiếc lá
# Quy nhận ra tiếng gươm gọi và Queenie tìm thấy chuôi gươm nạm ngọc trên cây đa
# Nhạc: Wonder lắng xuống dưới tiếng chân giặc từ xa, để trống một khoảng cho chiếc lá của Quân rồi trở lại bằng hai nốt sáng trên cành đa.
# Nối sang cảnh sau: Viên ngọc trên chuôi gươm chạm khóa thắt lưng Lê Lợi, tiếng cạch ấy theo bước ông ra đầu cánh đồng.
canh('gocda', 'wonder', dict(leloi=dict(p=[-.62, .02], r=.75, act='nepcay'), queenie=dict(p=[-.12, .22], r=.8, act='nepcay'), quy=dict(p=[.26, .40], r=.9, act='nepcay'), quan=dict(p=[.62, .50], r=1.0, act='nepcay'), khungre=dict(p=[1.38, -.55], act='mot'), foe=dict(p=[.95, -3.9], r=2.7, act='walk'), foe2=dict(m='foe', p=[1.55, -4.3], r=2.7, act='walk'),
     latrum=dict(p=[0, 0], act='quan', hide=1), domvang=dict(p=[.45, -.10], y=.35, hide=1), canhthap=dict(p=[1.22, -.26], y=.96, r=-.15), chuoi=dict(p=[1.44, -.14], y=1.13, act='canh')), noi=None)
# 21 · 4 giây · KHÔNG LỜI
#   Hình: Lê Lợi đứng khuất sau thân đa cùng ba bạn. Qua khoảng trống giữa hai rễ lớn, hai bóng lính giặc đi xa dần bên kia cánh đồng.
#   Tiếng: Tiếng chân diễu đều đều nhỏ dần, một chiếc lá khô sột soạt ngay gần máy quay.
B(21, [[.55, 1.10, 4.6, .55, .82, -.5, 33], [.62, 1.02, 4.1, .62, .78, -.5, 33]],
  D('leloi', -.66, .06), D('queenie', -.16, .34), D('quy', .34, .62), D('quan', .98, .66), *[O(w, s=0, face=f) for w, f in (('leloi', ['side', 'shut']), ('queenie', ['side', 'tiny']), ('quy', ['wow', 'tiny']), ('quan', ['open', 'grin']))], O('foe', to=[1.55, -6.6], dur=5.0, s=0), O('foe2', to=[2.35, -6.9], dur=5.0, s=.1), O('quan', act='ronren', to=[-.30, 2.30], dur=1.9, s=2.0, face=['happy', 'grin']), post=.1)
# 22 · 2.5 giây · queenie: Shh! Where's Quan?  (Look beside Quy and whisper with sudden concern.)
#   Hình: Queenie nhìn khoảng trống bên Quy.
B(22, [[.05, .92, 2.95, .02, .66, .2, 31], [.12, .90, 2.70, .10, .66, .2, 31]],
  D('quan', -2.2, 1.5, turn=1.5), O('foe', show=0, s=0), O('foe2', show=0, s=0), D('queenie', -.18, .30, turn=.35, act='idle', face=['side', 'tiny']), D('quy', .34, .36, turn=.2, act='idle', face=['open', 'tiny']), D('leloi', -.95, -.05, turn=.7, act='nepcay'), O('queenie', chu=ch(2), turn=.95, face=['wow', 'o']), O('quy', chu=ch(2), turn=1.0, face=['wow', 'o']), O('queenie', het=.05, turn=-.25), O('quy', het=.15, turn=-.35), pre=.3, post=.5)
# 23 · 4 giây · quan: I'm under this leaf! You can't see me!  (Whisper back, very proud of your hiding place.)
#   Hình: Quân ngồi ngay trước mặt Queenie, chiếc lá chỉ vừa đủ che hai mắt.
B(23, [[.10, .74, 3.55, .06, .46, .9, 31], [.08, .70, 3.35, .05, .44, .9, 31]],
  D('queenie', .52, .72, turn=-.80, act='cuinhin', face=['wow', 'tiny']), D('quy', .98, .52, turn=-.8, act='idle', face=['wow', 'o']), D('leloi', -1.0, -.05, turn=.6), D('quan', -.32, 1.02, turn=.42, act='chela', face=['shut', 'grin']), O('latrum', show=1, act='chequan', s=0), O('quan', chu=ch(6), look=.2), O('queenie', act='idle', chu=ch(6), face=['half', 'flat']), pre=.35, post=.35)
# 24 · 3.5 giây · KHÔNG LỜI
#   Hình: Queenie ngồi xuống ngang mặt Quân. Chiếc lá trong tay Quân từ từ hạ xuống, hai đứa nhìn thẳng vào nhau.
#   Tiếng: Lá khẽ sột soạt, tiếng chân giặc mất hẳn rồi một tiếng ngân rơi từ trên cao xuống.
B(24, [[.14, .66, 3.1, .12, .42, .9, 30], [.16, .62, 2.75, .13, .44, .9, 30]],
  D('quan', -.32, 1.02, turn=.85, act='chela', face=['wow', 'grin']), D('queenie', .52, .92, turn=-.85, act='idle', face=['open', 'flat']), D('quy', 1.25, .45, turn=-.8), O('queenie', act='ngoiday', s=.15, face=['open', 'tiny']), O('quan', act='hala', s=.75), O('latrum', act='quan', s=.75), O('quan', s=1.8, face=['wow', 'tiny']), O('quan', s=2.35, face=['happy', 'grin']), O('queenie', s=2.65, face=['happy', 'smile']), O('domvang', show=1, s=2.5), O('quan', s=3.0, look=.1, face=['wow', 'o']), O('queenie', s=3.05, face=['wow', 'o']), post=.2)
# 25 · 3 giây · quy: Grandpa's sword! Where's the light?  (Recognize the sound and look up in a rush.)
#   Hình: Quy chạy theo một đốm vàng đang lay trên rễ đa.
B(25, [[.85, .95, 3.7, .75, .56, .2, 32], [-.60, .95, 3.4, -.72, .62, .0, 32]],
  O('latrum', show=0, s=0), D('quan', 1.42, .22, turn=-1.0, act='idle', face=['wow', 'o']), D('queenie', 1.92, .30, turn=-1.0, act='idle', face=['wow', 'o']), D('leloi', 2.55, .15, turn=-.9, act='idle'), D('quy', .78, .42, turn=.15, act='shock', face=['wow', 'a']), O('domvang', to=[.35, -.30], y=.28, dur=.001, lui=1, s=0), O('domvang', to=[-.98, -.42], y=.24, dur=2.0, lui=1, s=.55), O('quy', act='run', to=[-.42, .66], dur=1.7, s=.75), O('quy', s=2.45, act='idle', turn=-.35, face=['wow', 'o']), O('domvang', to=[-.55, -.55], y=.95, dur=1.0, lui=1, s=2.6), pre=.15, post=.45)
# 26 · 3.5 giây · queenie: There it is! It's in the tree!  (Spot it through the leaves and call softly.)
#   Hình: Queenie chỉ lên một chuôi gươm nạm ngọc nằm giữa hai cành thấp.
B(26, [[.30, .72, 3.7, .55, .92, -.1, 33], [.34, .70, 3.5, .62, .96, -.1, 33]],
  O('domvang', show=0, s=0), D('queenie', .42, .62, turn=.55, act='chitren', face=['wow', 'a']), D('quan', -.18, .42, turn=.7, act='idle', face=['wow', 'o']), D('quy', -.62, .62, turn=.7, act='idle', face=['happy', 'a']), D('leloi', 1.95, .22, turn=-.6, act='idle', face=['wow', 'o']), O('quan', act='cheer', het=.1, face=['happy', 'grin']), O('leloi', to=[2.8, .3], dur=.001, lui=1, chu=ch(4)),
  cuts=[C([[1.28, .98, 1.75, 1.36, 1.12, -.14, 30], [1.32, 1.0, 1.50, 1.38, 1.14, -.14, 30]], chu=ch(4), o='chuoi')], pre=.2, post=.5)
# 27 · 4 giây · KHÔNG LỜI
#   Hình: Lê Lợi với lấy chuôi gươm trên cành thấp. Cận cảnh viên ngọc sáng lên bên khóa thắt lưng ông.
#   Tiếng: Cành đa bật nhẹ trở lên, ngọc chạm khóa đánh cạch, tiếng bước chân trên cỏ.
B(27, [[1.30, .92, 3.7, 1.42, .84, .0, 32], [1.36, .94, 3.5, 1.46, .86, .0, 32]],
  D('leloi', 1.70, .16, turn=.10, act='idle', face=['open', 'smile']), D('queenie', .85, .62, turn=.8, act='idle', face=['wow', 'smile']), D('quan', .40, .42, turn=.9, act='idle', face=['wow', 'o']), D('quy', 2.35, .72, turn=-.7, act='idle', face=['wow', 'smile']), O('leloi', act='voicao', s=.1), O('chuoi', act='leloi', s=.95), O('canhthap', act='bat', s=.98), dict(fx='spark', p=[1.44, 1.15, .1], s=.95, n=14), O('leloi', act='idle', s=1.35, face=['happy', 'smile']), O('chuoi', act='lungleloi', s=2.0), O('leloi', s=2.0, turn=.10), D('quy', 3.6, .9, s=2.0), dict(fx='spark', p=[1.60, .50, .40], s=2.35, n=10), O('leloi', act='walk', to=[1.85, 1.05], dur=1.2, s=3.0),
  cuts=[C([[1.58, .52, 1.22, 1.62, .42, .2, 26], [1.58, .52, 1.12, 1.62, .42, .2, 26]], s=2.0, camd=[[1.54, .46, .86, 1.57, .40, .2, 26], [1.54, .46, .80, 1.57, .40, .2, 26]]), C([[1.95, .80, 3.4, 1.86, .66, .2, 27], [2.0, .80, 4.1, 1.92, .66, .95, 27]], s=3.0)], post=.1)

# ------------------------------------------------------------------ 5. Chú cũng hứa
# Hai nửa gươm thần tìm lại nhau, còn chiếc nón của bác Lê Thận giúp Quân và Lê Lợi cùng hiểu lời hứa trả gươm
# Nhạc: Peak lớn dần từ tiếng ngọc chạm sắt, lắng xuống dưới lời hứa rồi mở rộng cùng tiếng trống và gió đồng.
# Nối sang cảnh sau: Vệt nắng chạy dọc thanh gươm Lê Lợi giơ cao rồi trải thành một dải sáng trên mặt hồ bên thuyền rồng.
canh('dong', 'peak', dict(fisher=dict(m='lethan', p=[-1.02, .42], r=.9, act='idle'), nonla=dict(p=[0, 0], act='daufisher'), giosang=dict(p=[-.42, .52], act='im'), leloi=dict(p=[1.85, -.72], r=-.85, act='walk'), chuoi=dict(p=[0, 0], act='lungleloi'), quan=dict(p=[4.6, .2], r=-1.4, act='walk'), queenie=dict(p=[5.0, .3], r=-1.4, act='walk'), quy=dict(p=[4.4, .8], r=-1.4, act='walk'),
     luoibay=dict(p=[-.42, .52], y=.10, act='', hide=1), guomtran=dict(p=[0, 0], act='gioleloi', hide=1), guomvo=dict(p=[0, 0], act='ngang', hide=1), foe=dict(p=[2.9, -6.4], r=2.8, act='walk', hide=1), foe2=dict(m='foe', p=[3.3, -7.2], r=2.8, act='walk', hide=1), foe3=dict(m='foe', p=[2.7, -8.1], r=2.8, act='walk', hide=1)), noi='cat', start=dict(mua=.05, lan=0))
# 28 · 2.5 giây · fisher: Where's the handle?  (Look at Le Loi's empty hands and ask eagerly.)
#   Hình: Bác Lê Thận đứng bên chiếc giỏ ở đầu bờ đón Lê Lợi.
B(28, [[1.32, .84, 2.60, 1.80, .70, -.65, 27], [.84, .84, 3.05, 1.36, .70, -.25, 27]],
  O('leloi', act='walk', to=[.62, .36], dur=2.2, s=0), D('quan', 1.7, -.45, s=.95), D('quy', 2.3, .80, s=.95), D('queenie', 2.7, .25, s=.95), O('quan', act='run', to=[.06, -.02], dur=1.2, s=.97, face=['open', 'smile']), O('quy', act='walk', to=[1.22, .72], dur=1.2, s=.97, face=['open', 'smile']), O('queenie', act='walk', to=[1.72, .22], dur=1.2, s=.97, face=['open', 'smile']), O('leloi', s=2.2, act='idle', turn=-.8, face=['open', 'smile']), O('fisher', act='wave', s=.9, face=['happy', 'smile']), O('fisher', act='nangtay', chu=ch(1), turn=1.0, face=['wow', 'o']), O('quan', s=2.2, act='idle', turn=-.5),
  cuts=[C([[-.10, 1.0, 4.7, -.12, .66, .4, 32], [-.18, .98, 4.3, -.20, .66, .4, 32]], s=.95)], pre=1.25, post=.35)
# 29 · 3.5 giây · quy: It's on his belt! Where's the sword?  (Point proudly, then turn and ask at once.)
#   Hình: Quy chỉ vào viên ngọc sáng bên thắt lưng Lê Lợi.
B(29, [[.90, .80, 3.4, .92, .54, .5, 31], [.60, .82, 3.5, .60, .56, .5, 31]],
  D('leloi', .62, .32, turn=-.25, act='idle', face=['open', 'smile']), D('quy', 1.22, .72, turn=-.75, act='point', face=['happy', 'a']), D('quan', .06, -.02, turn=.5, act='idle', face=['open', 'smile']), D('queenie', 1.78, .22, turn=-.9, act='idle'), O('leloi', look=-.2, chu=ch(3)), O('quan', chu=ch(5), turn=-.5, face=['wow', 'o']), O('quy', chu=ch(5), act='idle', turn=-.95, face=['wow', 'a']), pre=.15, post=.4)
# 30 · 2.5 giây · quan: It's in the basket!  (Spot the glow and call out at once.)
#   Hình: Quân chỉ về phía ánh vàng đang lọt qua những khe tre.
B(30, [[-.10, .78, 3.3, -.22, .46, .5, 31], [-.18, .74, 3.1, -.28, .44, .5, 31]],
  D('quan', .10, .60, turn=-.55, act='point', face=['wow', 'a']), D('leloi', .82, .20, turn=-.9, act='idle', face=['open', 'smile']), D('quy', 1.6, .7, turn=-1.0), D('queenie', 1.9, .2), O('giosang', act='sang', s=0), O('quan', chu=ch(4), act='point', face=['happy', 'a']), O('quan', het=.15, act='cheer'), pre=.2, post=.4)
# 31 · 5 giây · KHÔNG LỜI
#   Hình: Lê Lợi đưa chuôi ngọc tới gần lưỡi gươm trong giỏ. Hai nửa tự hút vào nhau, một làn sáng vàng lướt qua cả cánh đồng lúa.
#   Tiếng: Hai tiếng ngân hòa làm một, tiếng khớp chắc nịch rồi gió ào qua đồng.
B(31, [[.10, .98, 4.1, .02, .74, .3, 33], [.12, 1.02, 3.9, .04, .82, .3, 33]],
  D('quan', -.92, .92, turn=.9, act='idle', face=['wow', 'o']), D('fisher', -1.42, .30, turn=.9, act='idle', face=['wow', 'o']), D('queenie', 1.20, .58, turn=-.8, act='idle', face=['wow', 'o']), D('quy', 1.05, 1.05, turn=-.9, act='idle', face=['wow', 'o']), D('leloi', .42, .32, turn=-.35, act='idle', face=['open', 'smile']), O('chuoi', act='leloi', s=.12), O('leloi', act='chixuong', s=.05), O('giosang', act='choi', s=.35), O('giosang', act='trong', s=.95), O('luoibay', show=1, s=.95), O('luoibay', act='leloi', s=1.0), O('leloi', act='voicao', s=1.35, face=['wow', 'o']), O('luoibay', show=0, s=2.28), O('chuoi', show=0, s=2.28), O('guomtran', show=1, s=2.28), dict(fx='spark', p=[.12, 1.30, .3], s=2.28, n=24), dict(shake=.45, s=2.28), O('leloi', s=2.35, face=['happy', 'smile']),
  *[O(w, act='cheer', s=2.5 + i * .1, face=['happy', 'a']) for i, w in enumerate(('quan', 'queenie', 'quy'))], O('fisher', act='up', s=2.7, face=['happy', 'smile']), O('lan', level=1, dur=2.2, s=2.65), O('mua', level=.30, dur=2.2, s=2.75),
  cuts=[C([[.0, 1.75, 6.2, .1, 1.0, -3.0, 38], [.1, 2.05, 6.8, .2, 1.0, -4.0, 38]], s=2.62)], post=.2)
# 32 · 3.5 giây · KHÔNG LỜI
#   Hình: Lê Lợi đỡ ngang thanh gươm đã tra vào vỏ. Quân vội ôm thử phần giữa, cả người nghiêng theo sức nặng của nó.
#   Tiếng: Vỏ gươm sượt nhẹ trên tay áo, Quân hít vào một hơi ngắn.
B(32, [[.10, .95, 3.7, .10, .62, .4, 32], [.06, .92, 3.25, .06, .60, .4, 31]],
  O('guomtran', show=0, s=0), O('giosang', show=0, s=0), O('mua', level=.05, dur=.01, s=0), D('leloi', .32, .04, turn=0, act='nangrong', face=['open', 'smile']), O('guomvo', show=1, s=0), D('guomvo', .10, .60, y=.42), D('quan', -.72, .95, turn=1.1, act='idle', face=['wow', 'grin']), D('fisher', -1.55, .20, turn=.9), D('queenie', 1.25, .42, turn=-.8, act='idle', face=['open', 'smile']), D('quy', 1.62, .82, turn=-.8), O('quan', act='run', to=[-.14, .42], dur=.45, s=.35), O('quan', act='omguom', s=.82, turn=0, face=['wow', 'a']), O('guomvo', y=.35, dur=.35, s=.95), O('guomvo', y=.385, dur=.6, s=1.5), O('quan', s=1.7, face=['shut', 'wavy']), O('quan', s=2.6, face=['star', 'grin']), O('leloi', s=1.0, face=['happy', 'smile']), post=.1)
# 33 · 2.5 giây · quan: Can I keep it?  (Look up at Le Loi and ask hopefully.)
#   Hình: Quân ôm sát vỏ gươm vẫn nằm chắc trên tay Lê Lợi.
B(33, [[.02, .88, 2.75, .04, .66, .4, 30], [.02, .86, 2.55, .04, .66, .4, 30]],
  O('quan', act='omguom', s=0, turn=.35, face=['wow', 'smile'], look=.25), O('leloi', act='nangrong', s=0, face=['open', 'smile']), O('quan', chu=ch(4), face=['happy', 'grin']), O('leloi', het=.15, face=['soft', 'smile']), pre=.25, post=.6)
# 34 · 3 giây · queenie: Quan, remember the hat?  (Catch his eye and remind him very softly.)
#   Hình: Queenie nhìn sang chiếc nón trên đầu bác Lê Thận.
B(34, [[-.72, .92, 3.5, -.92, .68, .4, 31], [-.84, .92, 3.2, -1.02, .70, .4, 31]],
  D('queenie', -.72, .82, turn=.55, act='idle', face=['open', 'o']), D('fisher', -1.42, .30, turn=.7, act='idle', face=['happy', 'smile']), O('queenie', chu=ch(4), turn=-.45, face=['open', 'smile']), O('fisher', act='nheonang', chu=ch(5)), D('quy', 1.9, .5), pre=.25, post=.55)
# 35 · 4 giây · KHÔNG LỜI
#   Hình: Quân nhìn chiếc nón một lúc rồi lùi khỏi thanh gươm. Lê Lợi nhìn theo ánh mắt cậu tới chỗ bác Lê Thận.
#   Tiếng: Vải áo khẽ sột soạt, gió luồn qua lúa, tiếng trống đầu tiên vọng lại từ xa.
B(35, [[-1.05, 1.12, 2.0, -1.28, .98, .25, 28], [-1.12, 1.10, 1.8, -1.32, .98, .25, 28]],
  D('fisher', -1.42, .30, turn=.55, act='idle', face=['happy', 'smile']), D('queenie', 1.35, .52, turn=-.8, act='idle', face=['soft', 'smile']), D('quy', 1.80, .92, s=1.05, turn=-.8, act='idle', face=['open', 'smile']), D('quan', -.14, .42, act='omguom', s=1.05, turn=-.65, face=['open', 'flat']), O('quan', act='idle', s=2.0), O('quan', to=[-.62, .80], dur=.95, lui=1, s=2.05, face=['soft', 'smile']), O('guomvo', y=.45, dur=.4, s=2.05), O('leloi', s=2.5, turn=-.55, look=-.2, face=['open', 'smile']), O('leloi', s=3.3, face=['soft', 'smile']),
  cuts=[C([[-.40, 1.0, 4.1, -.42, .66, .4, 32], [-.46, .98, 3.75, -.50, .66, .4, 32]], s=1.05)])
# 36 · 4 giây · leloi: I can give it back, too. I promise.  (Nod to Quan, then make the promise quietly.)
#   Hình: Lê Lợi cúi xuống ngang tầm mắt Quân.
B(36, [[-.12, .84, 3.05, -.14, .56, .55, 31], [-.14, .80, 2.75, -.14, .54, .55, 31]],
  D('quan', -.56, .72, turn=.95, act='idle', face=['open', 'smile']), D('fisher', -2.3, .2), D('leloi', .42, .50, turn=-.75, act='kneel', face=['open', 'smile']), O('guomvo', act='lungleloi', s=0), D('queenie', 1.9, .5), D('quy', 2.4, .8), O('leloi', chu=ch(6), face=['happy', 'smile']), O('quan', chu=ch(8), act='nod', face=['happy', 'grin']), pre=.45, post=.6)
# 37 · 5.5 giây · KHÔNG LỜI
#   Hình: Lê Lợi giơ cao thanh gươm trước cánh đồng rộng, ba bạn đứng trên bờ cỏ vẫy theo. Qua mấy lượt lúa xanh rồi vàng, con đường xa dần vắng bóng giặc.
#   Tiếng: Trống vang rộng, tiếng bước chân xa dần, một đàn chim bay lên trong gió.
B(37, [[.0, 1.15, 5.4, .05, .92, -.6, 34], [.1, 2.30, 7.6, .25, 1.20, -4.0, 37]],
  O('guomvo', show=0, s=0), O('guomtran', show=1, s=0), D('leloi', .05, -.25, turn=.20, act='voicao', face=['happy', 'smile']), D('quan', -1.15, .62, turn=.55, act='wave', face=['happy', 'a']), D('queenie', -1.75, .30, turn=.6, act='wave', face=['happy', 'smile']), D('quy', 1.10, .62, turn=-.8, act='cheer', face=['happy', 'a']), D('fisher', 1.80, .25, turn=-.8, act='wave', face=['happy', 'smile']), *[O(w, show=1, s=0) for w in ('foe', 'foe2', 'foe3')], O('foe', to=[1.6, -15], dur=4.2, s=0), O('foe2', to=[1.5, -16], dur=4.2, s=0), O('foe3', to=[1.2, -17], dur=4.2, s=0), *[O(w, show=0, s=4.2) for w in ('foe', 'foe2', 'foe3')], *[O('mua', level=v, dur=.9, s=x) for v, x in ((1, .8), (0, 2.0), (1, 3.2))], post=.1)

CHU = dict(chuPut=[-1.28, 1.74], chuThe=[-.46, 1.74], chuSword=[.60, 1.74], lorong=[-.30, 1.27], chuThan=[.92, 1.27])          # chỗ đứng của từng chữ, hai hàng
TRU = ['quan', 'queenie', 'quy', 'hush', 'bachu', 'chuNuoc', *CHU]
hien = lambda s=0, d=.18: [O(w, show=1, pop=1, s=s + i * d) for i, w in enumerate(CHU)]
# ------------------------------------------------------------------ 6. Trả gươm ở đâu
# Hush nuốt mất lời chỉ chỗ trả gươm, ba bạn phải tìm lại ba chữ ấy để nhà vua giữ được lời hứa
# Nhạc: Court khoan thai theo mái chèo, chậm dần qua ba lần đặt gươm sai rồi tắt hẳn khi hình đứng lại. Sau tiếng hô, Peak trở về bằng một tiếng trống trầm rồi nhường chỗ cho tiếng nước.
# Nối sang cảnh sau: Vệt nước sau mai cụ Rùa Vàng khép thành vòng sáng đưa ba bạn về bãi cỏ nơi Quy nghe tiếng gọi đầu phim.
canh('thuyen', 'court', dict(vua=dict(m='vualoi', p=[.22, -.12], r=0, act='idle'), queenie=dict(p=[-.24, .46], r=.2, act='ngoiday'), quan=dict(p=[.64, .50], r=.0, act='ngoiday'), quy=dict(p=[1.0, .52], r=-.1, act='tuaban'), guomvo=dict(p=[0, 0], act='lungvua'), maithap=dict(p=[-.48, .16], scale=.55), ghedai=dict(p=[1.58, .30]), nonla=dict(p=[1.58, .30], y=.36, act='dat'), hush=dict(p=[1.58, .28], y=.40, scale=.15, r=-.6, hide=1), dainang=dict(p=[-7.0, 1.0]),
     bongbong=dict(p=[3.0, 1.12], act='thua', hide=1), kimquy=dict(p=[-2.75, .62], y=-2.7, r=.80, scale=2.6, act='boi', hide=1), maicu=dict(p=[0, 0], act='kimquy', hide=1), giot=dict(p=[-1.62, 1.95], y=.62, hide=1), bachu=dict(p=[.9, 1.0], hide=1), chuNuoc=dict(p=[0, 1.25], y=1.2, hide=1, act='yen', scale=1.45), vongho=dict(p=[.3, 1.3], act='deu', hide=1),
     **{k: dict(p=[x, 1.25], y=y, hide=1, scale=1.45, act='yen') for k, (x, y) in CHU.items()}), noi=dict(vong=[.45, .50], dur=1.0))
# 38 · 4.5 giây · nar: The invaders are gone. Le Loi is king.  (Let the relief settle before naming the king.)
#   Hình: Dải nắng trên hồ lướt qua thuyền rồng, ba bạn ngồi trên sàn rộng bên chân vua Lê Lợi.
B(38, [[-.60, 1.75, 9.6, -.30, 1.0, 0, 34], [.35, 1.35, 5.6, .42, .92, .1, 33]],
  O('dainang', to=[5.5, 1.0], dur=4.6, lui=1, s=.2), O('vua', s=0, face=['open', 'smile']), *[O(w, s=0, face=['happy', 'smile']) for w in ('quan', 'queenie')], O('quy', s=0, face=['soft', 'smile']), pre=.8, post=.6)
# 39 · 4 giây · KHÔNG LỜI
#   Hình: Quy đang tựa vào Quân bỗng ngồi thẳng dậy. Hàng bong bóng quen thuộc chạy dọc mạn thuyền tới chỗ Queenie ngồi.
#   Tiếng: Mái chèo khua nước hai lần rồi dừng, bong bóng vỡ lụp bụp.
B(39, [[.62, 1.05, 3.9, .60, .72, .4, 31], [.28, 1.02, 3.9, .26, .62, .5, 32]],
  O('dainang', show=0, s=0), O('bongbong', show=1, s=0), O('bongbong', to=[.05, 1.12], dur=2.6, lui=1, s=.3), O('bongbong', act='lon', s=2.0), O('quy', act='ngoiday', s=1.0, face=['wow', 'o'], turn=.15), O('quan', s=1.3, turn=.35, face=['open', 'o']), O('quy', s=2.0, turn=-.35, face=['wow', 'smile']), O('queenie', s=2.6, turn=.25, face=['wow', 'o']), O('vua', s=2.9, look=-.2), post=.1)
# 40 · 3.5 giây · kimquy: Hello, my king! Where's my sword?  (Bow in greeting, then ask like an old friend.)
#   Hình: Cụ Rùa Vàng nhô lên bên thuyền, cúi đầu chào nhà vua.
B(40, [[-1.05, 1.25, 6.1, -.95, .80, .5, 34], [-1.15, 1.20, 5.7, -1.05, .82, .5, 34]],
  O('bongbong', show=0, s=.9), O('kimquy', show=1, s=0, face=['happy', 'smile']), O('maicu', show=1, s=0), O('kimquy', y=.30, dur=1.1, s=.05), *[dict(fx='splash', p=[-1.9 + x, .05, 1.3 + z], n=n, s=t) for t, x, z, n in ((.30, .3, .5, 18), (.45, -.8, .1, 16), (.6, .9, 0, 14))], *[O(w, act='idle', s=.5 + i * .1, turn=-.7, face=['happy', 'a']) for i, w in enumerate(('queenie', 'quan', 'quy'))], O('vua', s=.6, turn=-.7, face=['happy', 'smile']), O('kimquy', act='boichao', chu=ch(1), face=['happy', 'smile']), O('vua', act='bow', chu=ch(3)), O('kimquy', act='boi', chu=ch(4), face=['open', 'smile']), pre=1.2, post=.4)
# 41 · 3 giây · leloi: It's on my belt.  (Answer readily, then soften as you look down.)
#   Hình: Nhà vua nhìn viên ngọc trên chuôi gươm thật lâu.
B(41, [[.12, 1.40, 3.35, .38, 1.08, .0, 30], [.24, 1.32, 2.85, .46, 1.00, .0, 30]],
  D('vua', .50, -.06, turn=-.35, act='idle', face=['open', 'smile']), D('queenie', -.90, .52), D('quan', -.24, .40, turn=.7, act='idle', face=['open', 'smile']), D('quy', 1.6, .56, turn=-.7), O('vua', act='nhinchuoi', chu=ch(4), face=['open', 'smile']), O('vua', het=.15, face=['soft', 'shut']), pre=.15, post=1.1)
# 42 · 4 giây · KHÔNG LỜI
#   Hình: Nhà vua bắt gặp ánh mắt Quân đang ngước lên chờ. Ông gật đầu với cậu như giữa cánh đồng ngày nào.
#   Tiếng: Khóa thắt lưng khẽ bật, tiếng sóng vỗ mạn thuyền nghe rõ hơn.
B(42, [[.10, 1.12, 3.95, .16, .88, .2, 31], [.12, 1.08, 3.65, .18, .86, .2, 31]],
  D('queenie', -.62, .52, turn=.6, act='idle', face=['open', 'smile']), D('quan', -.14, .46, turn=.55, act='idle', face=['wow', 'tiny']), D('quy', 1.05, .56, turn=-.6, act='idle', face=['open', 'smile']), D('vua', .50, -.06, turn=-.35, act='nhinchuoi', face=['soft', 'shut']), O('vua', act='idle', s=.8, turn=-.62, face=['open', 'smile']), O('quan', s=1.2, look=.2, face=['open', 'smile']), O('vua', act='nod', s=1.7, face=['happy', 'smile']), O('quan', act='nod', s=2.4, face=['happy', 'grin']), O('vua', act='doguom', s=3.0, turn=-.45), O('guomvo', act='vua', s=3.1), post=.1)
# 43 · 3 giây · KHÔNG LỜI
#   Hình: Hush bụng lép trôi ra từ dưới vành nón trên ghế. Một cái ngáp thật rộng hướng về phía cụ Rùa Vàng.
#   Tiếng: Bụng réo khe khẽ, tiếng ngáp kéo dài thành tiếng hút hơi.
B(43, [[1.35, 1.35, 3.45, 1.50, .98, .3, 30], [1.05, 1.42, 3.45, 1.22, 1.08, .3, 30]],
  D('quy', .10, .5), D('vua', .2, -.1), O('nonla', y=.42, dur=.25, s=.25), O('nonla', y=.36, dur=.25, s=.5), O('nonla', y=.50, dur=.35, s=.8), O('hush', show=1, s=.75, face=['half', 'tiny']), O('hush', grow=[.15, .62], dur=.55, s=.8), O('hush', to=[1.18, .52], y=.62, dur=.8, lui=1, s=.85), O('nonla', y=.36, dur=.3, s=1.45), O('hush', turn=-.55, s=1.3, face=['half', 'wavy']), O('hush', s=1.75, face=['shut', 'a']), O('hush', s=1.75, grow=[.62, .74], dur=.8), O('hush', s=2.7, grow=[.74, .64], dur=.25, face=['half', 'o']))
QC = [-.62, 1.52, 6.9, -.62, 1.24, .6, 33]; QCD = [[-.10, 1.52, 7.0, -.10, 1.24, .6, 34]] * 2          # khung có hàng chữ: ngang và dọc
# 44 · 3 giây · kimquy: Put the sword...  (Begin clearly and lose the last words mid-breath.)
#   Hình: Hush nuốt ực ba chữ in the water vừa bay tới, trên hình chỉ còn Put the sword ___!
B(44, [[-.62, 1.50, 7.2, -.62, 1.22, .6, 33], QC],
  D('vua', 1.62, -.12, turn=-.7, act='doguom', face=['open', 'smile']), D('queenie', -.35, .56, turn=-.7, act='idle', face=['open', 'smile']), D('quan', .18, .52, turn=-.8, act='idle', face=['open', 'smile']), D('quy', .62, .62, turn=-.8, act='idle', face=['open', 'smile']), D('hush', 1.18, .95, y=.85), O('hush', s=0, turn=-.45, scale=.66, face=['half', 'o']), O('kimquy', s=0, act='boi', face=['open', 'smile']),
  *[O(w, to=[-1.30, 1.6], y=.62, dur=.001, lui=1, s=0) for w in ('chuPut', 'chuThe', 'chuSword', 'chuNuoc')], *[x for i, w in enumerate(('chuPut', 'chuThe', 'chuSword')) for x in (O(w, show=1, chu=ch(i + 1)), O(w, grow=[.2, 1.45], dur=.35, chu=ch(i + 1)), O(w, to=[CHU[w][0], 1.25], y=CHU[w][1], dur=.45, lui=1, chu=ch(i + 1)))],
  O('chuNuoc', show=1, het=-.05), O('chuNuoc', grow=[.2, 1.2], dur=.3, het=-.05), O('chuNuoc', to=[.62, 1.25], y=1.05, dur=.55, lui=1, het=-.05), O('hush', act='fly', het=.15, face=['wow', 'a']), O('hush', grow=[.66, 1.0], dur=.2, het=.35), O('chuNuoc', grow=[1.2, .15], dur=.22, het=.48), O('chuNuoc', to=[1.12, 1.15], y=1.05, dur=.22, lui=1, het=.48), O('chuNuoc', show=0, het=.70), O('hush', het=.68, act='idle', face=['happy', 'cat']), O('hush', grow=[1.0, 1.25], dur=.25, het=.68), *[O(w, show=1, pop=1, het=.85) for w in ('lorong', 'chuThan')], O('kimquy', het=.75, face=['wow', 'o']), *[O(w, act='shock', het=1.0, face=['wow', 'o']) for w in ('quan', 'queenie', 'quy')], O('vua', het=1.0, face=['wow', 'o']), pre=.35, post=1.7, camd=QCD)
BA = [-.22, 1.28, 5.9, -.20, .86, .3, 34]          # một khung cho cả ba lần đặt gươm sai chỗ
# 45 · 2.5 giây · KHÔNG LỜI
#   Hình: Nhà vua thử đặt thanh gươm trong vỏ lên mái thuyền thấp. Cụ Rùa Vàng lắc đầu.
#   Tiếng: Một tiếng cộc trên mái gỗ, nhạc hụt một nhịp.
B(45, [BA, BA],
  *[O(w, show=0, s=0) for w in CHU], D('hush', 1.12, -.10, y=.62, turn=-.5), D('vua', .15, -.18, turn=-.4, act='doguom', face=['open', 'smile']), D('queenie', .30, .58, turn=-.8, act='idle', face=['open', 'o']), D('quan', .68, .50, turn=-.8, act='idle', face=['open', 'o']), D('quy', 1.02, .64, turn=-.8, act='idle', face=['open', 'o']), O('kimquy', s=0, act='boi', face=['open', 'flat']), O('vua', to=[-.48, -.16], dur=.4, lui=1, s=0, turn=0), O('vua', act='datlen', s=.42), O('guomvo', act='ngang', s=.85), D('guomvo', -.48, .16, s=.85, y=.54), O('vua', act='idle', s=.95, turn=-.8, face=['happy', 'smile']), O('kimquy', act='boilac', s=1.1, face=['shut', 'flat']), O('vua', s=1.9, face=['wow', 'o']))
# 46 · 2.5 giây · KHÔNG LỜI
#   Hình: Nhà vua thử đặt gươm dưới ghế. Cụ lại lắc đầu.
#   Tiếng: Một tiếng cạch dưới gầm ghế, nhạc chậm thêm một nhịp.
B(46, [BA, BA],
  D('vua', 1.0, -.22, turn=1.2, act='doguom', face=['open', 'smile']), O('guomvo', act='vua', s=0), O('hush', show=0, s=0), O('vua', to=[1.58, -.18], dur=.4, lui=1, s=0, turn=0), O('vua', act='datthap', s=.42), O('guomvo', act='ngang', s=.9), D('guomvo', 1.58, .30, s=.9, y=.13), *[O(w, turn=.7, s=.3) for w in ('quan', 'queenie', 'quy')], O('kimquy', act='boi', s=0, face=['open', 'flat']), O('vua', act='idle', s=1.05, turn=-.8, face=['happy', 'smile']), O('kimquy', act='boilac', s=1.15, face=['shut', 'flat']), O('vua', s=1.95, face=['wow', 'o']))
# 47 · 3 giây · KHÔNG LỜI
#   Hình: Nhà vua đặt gươm vào chiếc nón ngửa trên ghế. Hai đầu gươm thò hẳn ra ngoài, chính giữa là chiếc nón bé tí.
#   Tiếng: Nan nón kêu rộp, một tiếng ngân chao đi rồi tắt.
B(47, [BA, BA],
  O('guomvo', act='vua', s=0), D('vua', 2.12, .14, turn=-1.2, act='doguom', face=['open', 'smile']), O('nonla', act='ngua', s=.05), O('vua', act='datlen', s=.35), O('guomvo', act='ngang', s=.80), D('guomvo', 1.58, .30, s=.80, y=.67), O('nonla', s=.80, grow=[1, .92], dur=.12), O('nonla', s=.95, grow=[.92, 1], dur=.2), O('vua', act='idle', s=1.0, turn=-.9, face=['happy', 'grin']), O('kimquy', act='boi', s=0, face=['open', 'flat']), O('kimquy', act='boilac', s=1.15, face=['shut', 'flat']), O('quan', s=1.5, face=['happy', 'grin']), O('quy', s=1.7, face=['shut', 'wavy']), O('vua', s=2.0, face=['side', 'wavy']),
  cuts=[C([[1.62, 1.35, 3.35, 1.68, .98, .2, 30], [1.62, 1.33, 3.15, 1.68, .98, .2, 30]], s=1.9)])

HOI = [-.50, 1.52, 6.9, -.50, 1.24, .6, 33]; HOID = [[-.17, 1.52, 7.0, -.17, 1.24, .6, 34]] * 2          # khung câu hỏi, giữ nguyên từ lúc dòng chữ đứng im tới lúc hô
# 48 · 3 giây · KHÔNG LỜI
#   Hình: Dòng Put the sword ___! đứng im trên mặt hồ mất màu. Nhà vua khựng lại với thanh gươm ôm trước ngực, một giọt nước treo bên má cụ.
#   Tiếng: Im lặng tuyệt đối, không nhạc, không sóng, không hơi thở.
B(48, [[-.34, 1.30, 5.4, -.32, .92, .3, 34], HOI],
  O('nonla', act='dat', s=0), D('vua', 2.12, .22, turn=-.55, act='omdung', face=['wow', 'o']), O('guomvo', act='omvua', s=0), O('hush', scale=1.25, s=0), O('kimquy', act='boi', s=0, face=['sad', 'o']), O('hush', show=1, s=0), O('giot', show=1, s=0), D('giot', -1.05, 2.02), dict(xam=1, tai=[-1.6, .2, 1.6], dur=1.2, s=.35), dict(dung=1, tru=TRU, s=.35), D('queenie', -.42, .62, turn=.1, act='idle', face=['wow', 'o']), D('quan', .10, .60, turn=0, act='idle', face=['wow', 'o']), D('quy', .60, .66, turn=-.1, act='idle', face=['wow', 'wavy']), *hien(1.0, .16), D('hush', 1.05, .62, y=.62, s=.0, turn=-.4, act='idle', face=['happy', 'cat']), O('quan', act='nhinquanh', s=1.6), O('queenie', s=1.7, turn=-.5), O('quy', s=1.9, act='shock'), camd=HOID)
# 49 · 2.5 giây · queenie: Hush has the words!  (Study the gap, then whisper in sudden recognition.)
#   Hình: Queenie chỉ vào ba đốm sáng mờ trong bụng Hush.
B(49, [[.42, 1.22, 3.6, .48, .92, .6, 31], [.48, 1.18, 3.35, .56, .90, .6, 31]],
  *[O(w, show=0, s=0) for w in CHU], D('queenie', .10, .62, turn=.75, act='idle', face=['half', 'tiny']), D('quan', -.62, .40, turn=.8, act='idle', face=['wow', 'o']), D('quy', -.30, .75, turn=.8), D('hush', .98, .66, y=.38, turn=-.35, face=['happy', 'cat']), O('hush', scale=1.30, s=0), O('bachu', show=1, s=.15), D('bachu', .95, 1.20, y=.46), O('queenie', act='point', chu=ch(1), face=['wow', 'a']), O('hush', chu=ch(3), face=['wow', 'wavy']), O('hush', grow=[1.30, 1.38], dur=.2, chu=ch(3)), pre=.5, post=.25, camd=[[.55, 1.20, 3.9, .55, .90, .6, 32]] * 2)
# 50 · 2.5 giây · quy: Hush, please! Grandpa needs...  (Reach for Hush and plead until Quan cuts in.)
#   Hình: Quy đỡ Hush đang cố há miệng nhả chữ.
B(50, [[.30, 1.12, 3.45, .34, .84, .6, 31], [.32, 1.08, 3.25, .36, .84, .6, 31]],
  D('quy', -.08, .62, turn=.40, act='omhush', face=['sad', 'a']), D('queenie', -.78, .45, turn=.8, act='idle', face=['sad', 'o']), D('quan', 1.35, .35, turn=-.8, act='idle', face=['open', 'o']), D('hush', .68, .60, y=.10, turn=-.12, act='idle', face=['shut', 'a']), O('hush', scale=.98, s=0), D('bachu', .66, 1.0, y=.15), *[O('hush', grow=[.98, 1.06], dur=.18, s=.4 + i * .7) for i in range(3)], *[O('hush', grow=[1.06, .98], dur=.18, s=.62 + i * .7, face=['shut', 'o' if i % 2 else 'a']) for i in range(3)], O('quan', s=1.6, face=['wow', 'a']), pre=.15, post=.05, camd=[[.32, 1.12, 3.7, .32, .84, .6, 32]] * 2)
# 51 · 3 giây · quan: I know! Where's Grandpa?  (Cut in excitedly, then ask the viewer directly.)
#   Hình: Quân chỉ về phía cụ đang nổi giữa mặt nước.
B(51, [[-.72, 1.22, 5.0, -.72, .86, .5, 33], [-.72, 1.20, 4.8, -.72, .86, .5, 33]],
  O('bachu', show=0, s=0), D('hush', 1.02, .58, y=.30, turn=-.4, act='idle', face=['side', 'cat']), O('hush', scale=1.2, s=0), D('quan', .05, .66, turn=-.1, act='idle', face=['wow', 'a']), D('queenie', -.52, .52, turn=.5, act='idle', face=['open', 'o']), D('quy', .55, .54, turn=-.4, act='idle', face=['wow', 'o']), O('quan', act='shout', chu=ch(1)), O('quan', act='point', chu=ch(4), turn=-.75, face=['open', 'a']), O('quan', chu=ch(5), turn=-.05, look=0, act='nangtay', face=['open', 'a']), *[O(w, chu=ch(4), turn=-.7) for w in ('queenie', 'quy')], pre=.05, post=.3, camd=[[-.35, 1.25, 5.6, -.35, .86, .5, 34]] * 2)
# 52 · 3 giây · KHÔNG LỜI
#   Hình: Queenie chỉ khoảng trống trong câu. Cả ba nhìn thẳng ra ngoài màn hình chờ người xem, phía sau vẫn là giọt nước đứng im.
#   Tiếng: Trọn ba giây im lặng, không nhạc, không đếm, không đọc gợi ý.
B(52, [HOI, HOI],
  *[O(w, show=1, s=0) for w in CHU], D('queenie', -.42, .62, turn=.1), D('quan', .10, .64, turn=0), D('quy', .60, .66, turn=-.1), D('hush', 1.10, .62, y=.40, turn=-.4, face=['side', 'cat']), *[O(w, act='layhoi', s=0, face=['open', 'smile'], look=0) for w in ('quan', 'quy')], O('queenie', act='chitren', s=.1, face=['open', 'smile'], look=0), O('queenie', act='layhoi', s=1.1), O('lorong', pop=1, s=.15), O('lorong', pop=1, s=1.0), O('lorong', pop=1, s=1.9), *[O(w, act='haitayhung', s=2.4, face=['happy', 'grin']) for w in ('quan', 'queenie', 'quy')], camd=HOID)
# 53 · 2 giây · quan: IN THE WATER!  (Shout all three words together with Queenie and Quy.)
#   Hình: Tiếng hô của ba bạn đẩy ba chữ sáng khỏi miệng Hush vào đúng khoảng trống.
B(53, [HOI, [-.42, 1.52, 6.5, -.42, 1.26, .6, 33]],
  *[O(w, act='cheer', s=0, face=['happy', 'a']) for w in ('quan', 'queenie', 'quy')], O('hush', act='shock', s=.08, face=['wow', 'a'], y=.60), dict(shake=.8, s=.12), O('chuNuoc', show=1, s=.12), D('chuNuoc', 1.02, 1.20, y=.95, s=.12), O('chuNuoc', act='nhay', s=.12), O('chuNuoc', to=[CHU['lorong'][0], 1.27], y=CHU['lorong'][1], dur=.42, lui=1, s=.15), O('chuNuoc', s=.15, grow=[.4, 1.38], dur=.42), O('lorong', show=0, s=.5), O('hush', s=.2, grow=[1.2, .80], dur=.4), dict(fx='spark', p=[CHU['lorong'][0], CHU['lorong'][1] + .36, 1.4], s=.56, n=46, song=1), dict(shake=.5, s=.56), pre=.08, post=.55, camd=HOID)
# 54 · 3.5 giây · kimquy: Put the sword in the water!  (Say the whole line warmly, with a strong IN.)
#   Hình: Màu xanh từ chữ in lan khắp mặt hồ đúng lúc giọt nước bên má cụ rơi xuống.
B(54, [[-.60, 1.48, 6.3, -.60, 1.18, .6, 33], [-.75, 1.42, 6.0, -.75, 1.12, .6, 33]],
  dict(xam=0, tai=[-.75, 1.63, 1.3], dur=1.9, s=.15, giu=TRU), dict(dung=0, s=.35), O('giot', act='roi', s=.45), dict(fx='splash', p=[-1.05, .05, 2.02], s=.90, n=12), O('vongho', show=1, act='mot', s=.9), D('vongho', -1.05, 2.02, s=.9), O('kimquy', act='boi', s=.4, face=['happy', 'smile']), O('kimquy', act='boichao', het=.1), O('hush', act='idle', s=0, face=['sad', 'wavy']), O('hush', y=.02, dur=.9, s=.4), O('hush', s=1.4, face=['shut', 'tiny']), *[O(w, act='idle', s=.6, turn=-.6, face=['happy', 'smile']) for w in ('quan', 'queenie', 'quy')], O('vua', act='omdung', s=.4, turn=-.7, face=['wow', 'smile']), O('chuNuoc', act='yen', s=0), *[O(w, act='nhay', chu=ch(i + 1)) for i, w in enumerate(('chuPut', 'chuThe', 'chuSword', 'chuNuoc'))], O('chuNuoc', pop=1, chu=ch(4)), O('vua', het=0, act='nod', face=['happy', 'smile']), dict(fx='spark', p=[-.3, 1.9, 1.4], het=.35, n=30), *[O(w, y=3.0, dur=.6, het=.35) for w in ('chuPut', 'chuThe', 'chuSword', 'chuNuoc', 'chuThan')], *[O(w, show=0, het=.95) for w in ('chuPut', 'chuThe', 'chuSword', 'chuNuoc', 'chuThan')], pre=.7, post=1.0, camd=[[-.38, 1.50, 7.0, -.38, 1.20, .6, 35]] * 2)
# 55 · 6 giây · KHÔNG LỜI
#   Hình: Nhà vua quỳ bên mạn thuyền, hai tay nâng ngang thanh gươm xuống mặt nước. Khi cụ Rùa Vàng ngậm lấy gươm, hai bàn tay vua từ từ mở ra.
#   Tiếng: Một tiếng trống đồng trầm, tiếng gươm ngân dài đến khi chạm nước rồi chỉ còn sóng vỗ.
B(55, [TAY(-.44, .72, .95, 1.30), TAY(-.66, .58, .95, 1.16)],
  O('vongho', show=0, s=0), D('vua', .10, .52, turn=-.72, act='quynang', face=['soft', 'smile']), O('guomvo', act='vua', s=0), D('kimquy', -2.85, .72, turn=1.12, act='boi', face=['open', 'smile']), D('queenie', 1.3, .2), D('quan', 1.7, .3), D('quy', 2.1, .4), O('hush', show=0, s=0), O('vua', act='quyhamat', s=.7), O('kimquy', to=[-2.62, .80], dur=1.6, lui=1, s=.5), O('kimquy', act='boicui', s=.7), O('guomvo', act='trao', s=2.0), O('kimquy', act='boi', s=2.9, face=['happy', 'smile']), O('kimquy', to=[-2.92, .70], dur=2.2, lui=1, s=3.1), O('vua', act='quymo', s=2.7, face=['soft', 'smile']), post=.2, camd=[TAY(-.36, .72, .95, 1.6), TAY(-.72, .60, .95, 1.65)])
# 56 · 3 giây · leloi: Thank you, Golden Turtle.  (Bow deeply and speak with quiet gratitude.)
#   Hình: Nhà vua vẫn quỳ, cúi đầu trước cụ đang ngậm gươm.
B(56, [[-.55, 1.20, 5.4, -.55, .78, .6, 32], [-.55, 1.15, 5.1, -.55, .76, .6, 32]],
  O('guomvo', act='miengkimquy', s=0), O('vua', act='quymo', s=0, face=['soft', 'smile']), O('vua', act='quycui', chu=ch(2)), O('kimquy', s=0, act='boi', face=['soft', 'smile']), D('kimquy', -2.92, .70, turn=.80), O('kimquy', act='boicui', chu=ch(4)), D('queenie', .98, .40, turn=-.8, act='idle', face=['happy', 'smile']), D('quan', 1.40, .48, turn=-.8, act='idle', face=['soft', 'smile']), D('quy', 1.80, .46, turn=-.8, act='idle', face=['happy', 'smile']), pre=.35, post=.6)
# 57 · 4 giây · KHÔNG LỜI
#   Hình: Quy ôm Hush đứng giữa Quân và Queenie đang vẫy chào nhà vua. Vòng nước sau mai cụ khép lại quanh ba bạn rồi mở ra trên bãi cỏ ven hồ.
#   Tiếng: Nước rẽ sang hai bên, tiếng mái chèo lùi xa trong tiếng lá ven hồ.
B(57, [[.60, 1.12, 4.6, .55, .78, .5, 32], [.62, 1.05, 3.9, .60, .76, .5, 32]],
  O('kimquy', show=0, s=0), O('maicu', show=0, s=0), O('guomvo', show=0, s=0), D('vua', -.55, .10, turn=.9, act='wave', face=['happy', 'smile']), D('quy', .62, .60, turn=-.1, act='omhush', face=['happy', 'smile']), O('hush', show=1, s=0), D('hush', .62, .88, y=.0, turn=0, face=['shut', 'tiny']), O('hush', scale=.58, s=0), D('quan', 1.08, .52, turn=-.55, act='wave', face=['happy', 'a']), D('queenie', .14, .54, turn=-.35, act='wave', face=['happy', 'a']), O('vongho', show=1, act='deu', s=.8), D('vongho', .6, 1.25, s=.8), *[O(w, s=2.2, turn=0) for w in ('quan', 'queenie')], post=.2)

# ------------------------------------------------------------------ 7. Lần này được giữ
# Quy nhận món quà của cụ, lảng tránh câu hỏi về Hush rồi cùng hai bạn nhìn thấy một mảnh vỏ trứng khổng lồ nổi lên
# Nhạc: Dawn khẽ nhắc lại hai nốt gọi Quy đầu phim, rút hết trước câu hỏi của cụ và chỉ trở lại bằng một nốt Wonder ngân lửng bên mảnh vỏ trứng.
# Nối sang cảnh sau: Tiếng rạn từ lòng vỏ trứng còn vang trên mặt hồ khi hình tối dần để nối sang tập sau.
canh('swordlake', 'dawn', dict(queenie=dict(p=[.48, .95], r=2.7, act='idle'), quan=dict(p=[.98, 1.10], r=2.7, act='idle'), quy=dict(p=[-.05, 1.05], r=2.7, act='omhush'), hush=dict(p=[-.14, 1.24], y=.10, r=0, scale=.62), kimquy=dict(p=[1.5, -2.5], y=-2.7, scale=3, r=-.45, act='boi', hide=1), maicu=dict(p=[0, 0], act='kimquy', hide=1), guomtran=dict(p=[0, 0], act='miengkimquy', hide=1),
     suong=dict(p=[-2.55, -5.2], act='yen'), vay=dict(p=[1.0, -1.6], y=1.4, act='troi', hide=1), vongho=dict(p=[.6, .2], act='deu', hide=1), anhguom=dict(p=[.45, -.05], hide=1, scale=.6), trunglon=dict(p=[0, -3.4], hide=1), badau=dict(p=[0, -3.0], y=1.34, scale=1.75, hide=1)), noi=dict(vong=[.52, .62], dur=1.0))
# 58 · 4 giây · queenie: Hey, I know this lake! It's in Hanoi!  (Look across the lake and brighten with recognition.)
#   Hình: Queenie nhận ra ngọn tháp giữa hồ qua màn sương mỏng.
B(58, [[.45, 1.05, 5.6, .20, .82, .4, 34], [.52, 1.05, 4.1, .32, .80, .5, 33]],
  O('suong', act='tan', s=.6), O('queenie', s=.5, turn=2.5, face=['open', 'o']), O('queenie', act='shock', s=1.3, turn=-.3, face=['wow', 'a']), O('queenie', act='point', chu=ch(4), turn=-1.1, face=['wow', 'a']), O('queenie', chu=ch(6), turn=.0, act='jump', face=['happy', 'a']), O('quan', s=1.5, turn=-.9, face=['wow', 'o']), O('quy', s=1.6, turn=.9, face=['happy', 'smile']), pre=.9, post=.2)
# 59 · 2.5 giây · quan: It's Sword Lake!  (See the sword and say the name in wonder.)
#   Hình: Quân nhìn thanh gươm cụ đang ngậm ngay trước bóng tháp in trên hồ.
B(59, [[.95, 1.35, 6.0, -.10, .92, .2, 36], [.75, 1.25, 5.4, -.22, .92, .2, 36]],
  O('suong', show=0, s=0), D('queenie', -1.24, .92, turn=1.3, act='idle', face=['wow', 'o']), D('quan', -.80, 1.18, turn=1.1, act='idle', face=['wow', 'o']), D('quy', -1.68, 1.14, turn=1.2, act='omhush', face=['happy', 'smile']), D('hush', -1.50, 1.28), O('kimquy', show=1, s=0, face=['happy', 'smile']), O('maicu', show=1, s=0), O('guomtran', show=1, s=0), O('kimquy', y=.62, dur=1.0, s=0), *[dict(fx='splash', p=[.7 + x, .05, -.7 + z], n=14, s=t) for t, x, z in ((.25, -.6, 0), (.4, .6, .1), (.5, 0, .3))], O('quan', act='point', chu=ch(2), turn=1.1, face=['wow', 'a']), O('quan', het=0, act='cheer', turn=.6, face=['happy', 'grin']), pre=1.0, post=.4)
# 60 · 4 giây · KHÔNG LỜI
#   Hình: Thanh gươm nằm yên trên mặt nước sáng dưới cằm cụ. Một chiếc vảy xanh ngọc rời khỏi mai cụ, trôi tới trước ngực Quy.
#   Tiếng: Nước róc rách trên mai, một tiếng ngân nhỏ như tiếng viên ngọc trên chuôi gươm.
B(60, [[.20, 1.85, 4.9, .20, .55, -.6, 33], [-.10, 1.75, 4.7, -.05, .55, -.5, 33]],
  O('guomtran', act='noi', s=0), D('guomtran', .55, -.78, y=.58), O('anhguom', show=1, s=0), D('anhguom', .55, -.78), O('anhguom', scale=.8, s=0), D('kimquy', 1.65, -3.25, y=.62), O('kimquy', s=0, face=['soft', 'smile']), D('quy', -.72, .92, turn=1.0, act='idle', face=['wow', 'o']), O('hush', show=0, s=0), D('quan', -1.75, 1.0, turn=1.2, act='idle', face=['wow', 'o']), D('queenie', -2.2, .85, turn=1.3, act='idle', face=['wow', 'o']), O('kimquy', act='boicui', s=.5), O('maicu', act='lokimquy', s=.7), O('vay', show=1, s=.7), O('vay', to=[1.15, -2.3], y=2.55, dur=.7, lui=1, s=.75), O('vay', to=[-.25, -.30], y=1.75, dur=.9, lui=1, s=1.42), O('vay', to=[-.44, 1.20], y=.22, dur=1.25, lui=1, s=2.28), dict(fx='spark', p=[1.0, 1.5, -1.5], s=.7, n=14), O('quy', s=1.6, act='nangtay'), O('quy', s=2.9, turn=.7, face=['wow', 'smile']), O('quy', s=0, look=.35), post=.2)
# 61 · 3 giây · kimquy: Where's my green scale, Quy?  (Look at Quy and ask with playful tenderness.)
#   Hình: Cụ nghiêng mai về phía Quy để lộ một chỗ trống.
B(61, [[.55, 1.75, 5.4, .75, .80, -.8, 34], [.75, 1.70, 4.9, .92, .82, -.8, 34]],
  O('kimquy', s=0, act='boinghieng', face=['open', 'smile'], turn=-.62), O('vay', show=0, s=0), D('quy', -.72, .92, turn=1.6, act='omnguc', face=['open', 'o']), O('quy', chu=ch(5), look=.2, face=['wow', 'o']), pre=.2, post=.3)
# 62 · 3.5 giây · quy: It's in my hand! Here, Grandpa!  (Find it in surprise and offer it back at once.)
#   Hình: Quy đưa chiếc vảy về phía cụ bằng hai tay như nhà vua vừa làm.
B(62, [[-.15, 1.05, 3.9, -.02, .66, .3, 32], [-.05, 1.0, 3.5, -.02, .64, .3, 32]],
  O('vay', show=1, act='quy', s=0), O('kimquy', y=.30, dur=.001, s=0), O('guomtran', show=0, s=0), O('anhguom', show=0, s=0), D('kimquy', 2.0, -.95, turn=-1.0, act='boi', face=['open', 'smile']), D('quy', -.62, .72, turn=.45, act='omnguc', face=['wow', 'o']), O('quy', chu=ch(4), act='somam', face=['wow', 'a']), O('quy', chu=ch(5), act='nangtay', turn=.75, face=['happy', 'a']), O('quy', chu=ch(6), to=[-.52, .74], dur=.4, lui=1), pre=.25, post=.35)
# 63 · 4.5 giây · KHÔNG LỜI
#   Hình: Cụ khẽ dùng má đẩy đôi tay Quy trở về trước ngực cậu. Hai bàn tay tròn từ từ mở ra, chiếc vảy vẫn nằm giữa hai tay.
#   Tiếng: Một hơi thở ấm của cụ, tiếng sóng nhỏ tràn lên rồi rút khỏi mép cỏ.
B(63, [TAY(-.28, .60, .95, 1.16), TAY(-.34, .52, .95, 1.0)],
  D('quy', -.52, .74, turn=.55, act='nangtay', face=['open', 'smile']), D('kimquy', 2.05, -.65, turn=-1.12, act='boi', face=['soft', 'smile']), O('kimquy', act='boidui', s=.4), O('kimquy', to=[1.92, -.60], dur=1.6, lui=1, s=.4), O('quy', act='omnguc', s=1.1), O('quy', act='xoetay', s=2.3, face=['soft', 'smile']), post=.6, camd=[TAY(-.28, .60, .95, 1.35), TAY(-.34, .52, .95, 1.2)])
# 64 · 3 giây · kimquy: Keep it. It's yours.  (Speak close to him and let the last word linger.)
#   Hình: Quy ôm chiếc vảy vào ngực, áp má vào má cụ.
B(64, [[-.10, .98, 3.7, .05, .66, .3, 32], [-.12, .92, 3.3, .02, .64, .3, 32]],
  O('kimquy', s=0, act='boi', face=['happy', 'smile']), O('quy', act='idle', s=0, turn=.8, face=['wow', 'smile']), O('vay', act='nguc', s=.0), O('quy', act='omnguc', chu=ch(2), turn=.6, face=['open', 'smile']), O('quy', chu=ch(3), to=[-.30, .66], dur=.5, lui=1, face=['happy', 'smile']), O('quy', chu=ch(4), act='apcu', face=['soft', 'smile']), O('kimquy', chu=ch(4), act='boidui', face=['soft', 'smile']), pre=.3, post=.7)
# 65 · 4 giây · KHÔNG LỜI
#   Hình: Hush trôi tới rúc vào khoảng dưới cằm Quy, vừa khít như vẫn thường nằm ở đó. Cụ nhìn sang Quân và Queenie đang ngồi ngắm hồ.
#   Tiếng: Hush thở khò khè thật nhỏ, hai nốt nhạc cuối tan dần.
B(65, [[-.55, 1.02, 4.3, -.45, .64, .3, 33], [-.75, 1.05, 4.8, -.62, .66, .3, 34]],
  O('vay', show=0, s=.9), O('quy', act='idle', s=0, turn=.2, face=['open', 'smile']), O('hush', show=1, s=0, face=['half', 'tiny']), D('hush', -.85, 1.35, y=.95, turn=.6), O('hush', scale=.55, s=0), O('hush', to=[-.30, .93], y=.05, dur=1.5, lui=1, s=.15), O('hush', s=1.4, turn=.0), O('hush', s=1.8, face=['shut', 'tiny']), O('quy', act='omhush', s=1.2, face=['soft', 'smile']), O('kimquy', act='boi', s=0, turn=-1.0), O('kimquy', act='boinhin', s=2.0, face=['open', 'smile']), D('quan', -1.58, .78, turn=2.7, act='ngoiday'), D('queenie', -1.12, .70, turn=2.9, act='ngoiday'), post=.1)
# 66 · 3.5 giây · kimquy: Quy... Do they know?  (Lean close and ask so only Quy can hear.)
#   Hình: Cụ nhìn xuống Hush đang ngủ trong vòng tay Quy.
B(66, [[.02, .98, 3.45, .10, .66, .3, 32], [-.04, .92, 3.15, .04, .62, .3, 32]],
  O('kimquy', act='boicui', s=0, face=['soft', 'smile']), O('kimquy', to=[1.84, -.58], dur=1.0, lui=1, s=.1), O('kimquy', chu=ch(1), face=['open', 'o']), O('quy', s=.4, turn=.6, face=['open', 'smile']), O('quy', chu=ch(4), face=['wow', 'o'], act='omhush'), O('hush', s=0, turn=.1), pre=.35, post=.35)
# 67 · 4 giây · KHÔNG LỜI
#   Hình: Quy ôm Hush sát hơn, mắt nhìn hai bạn rồi trở về phía cụ. Cụ vẫn chờ.
#   Tiếng: Chỉ có tiếng lá cọ nhau và hơi thở đều đều của Hush.
B(67, [[-.62, 1.05, 4.5, -.52, .66, .3, 33], [-.42, 1.0, 3.9, -.30, .66, .3, 33]],
  O('quy', s=.1, turn=-.9, look=-.3, face=['side', 'wavy']), O('hush', s=.3, to=[-.32, .90], y=.07, dur=.5, lui=1), O('quy', s=1.7, turn=.6, look=.2, face=['open', 'wavy']), O('quy', s=2.8, face=['wow', 'tiny']), O('kimquy', act='boi', s=0, face=['open', 'smile']), O('kimquy', s=2.2, face=['happy', 'smile']), O('queenie', s=.6, turn=2.4), post=.1)
# 68 · 4.5 giây · quy: Um... Bye-bye, Grandpa! Oh, look at the lake!  (Hesitate, then turn away and speak much louder.)
#   Hình: Quy quay về phía mặt hồ tránh ánh mắt cụ.
B(68, [[-.40, 1.0, 3.6, -.22, .66, .3, 32], [-.75, 1.0, 3.8, -.55, .66, .3, 33]],
  O('quy', s=0, turn=.4, face=['side', 'wavy']), O('quy', chu=ch(2), turn=.3, face=['shut', 'grin']), O('quy', chu=ch(4), turn=-.80, face=['wow', 'a']), O('hush', chu=ch(4), to=[-.50, .88], y=.04, dur=.35, lui=1, turn=-.4), O('quy', chu=ch(6), act='omhush', face=['happy', 'a']), O('kimquy', act='boi', s=0, face=['open', 'smile']), O('kimquy', chu=ch(5), face=['soft', 'smile']), O('queenie', chu=ch(4), turn=1.4, face=['wow', 'o']), O('quan', chu=ch(4), turn=1.4, face=['wow', 'o']), O('queenie', het=0, turn=2.7), O('quan', het=0, turn=2.7), pre=.4, post=.35)
# 69 · 5.5 giây · KHÔNG LỜI
#   Hình: Cụ ngậm lại thanh gươm rồi lặn xuống giữa hồ. Ánh vàng của gươm chìm sâu dần cho tới khi mặt nước tối hẳn.
#   Tiếng: Một tiếng nước sâu và êm, tiếng gươm ngân xa dần rồi im.
B(69, [[0, 1.75, 6.0, 0, .62, -1.2, 36], [0, 2.05, 5.0, 0, -.05, -2.6, 34]],
  D('quy', .98, 1.0, turn=2.7, act='omhush'), D('hush', .92, .78, y=.05, turn=2.9), D('queenie', -1.30, .92, turn=2.6, act='idle'), D('quan', -.80, 1.08, turn=2.8, act='wave'), O('guomtran', show=1, act='miengkimquy', s=0), D('kimquy', 0, -3.9, turn=0, act='boi', face=['happy', 'smile'], y=.85), O('kimquy', act='boichao', s=.5), O('kimquy', y=-2.9, dur=2.1, s=1.5), *[dict(fx='splash', p=[x, .05, -2.6 + z], n=16, s=t) for t, x, z in ((1.7, -.6, 0), (2.1, .6, .1), (2.6, 0, .3))], O('kimquy', show=0, s=3.4), O('maicu', show=0, s=3.4), O('guomtran', show=0, s=3.0), O('anhguom', show=1, act='chim', s=2.2), D('anhguom', 0, -2.3, s=0), O('anhguom', scale=1.5, s=0), O('vongho', show=1, s=2.2, act='mot'), D('vongho', 0, -2.3, s=2.2), O('quan', act='idle', s=3.0), post=.1)
# 70 · 4 giây · KHÔNG LỜI
#   Hình: Từ chính chỗ gươm vừa chìm, một mảnh vỏ trứng khổng lồ nổi lên giữa hồ. Mảnh vỏ nghiêng theo sóng, để lộ lòng vỏ màu xanh dương.
#   Tiếng: Nước chảy ào khỏi lòng vỏ, một tiếng rạn khe khẽ vọng ra từ bên trong.
B(70, [[0, 2.05, 5.0, 0, -.05, -2.6, 34], [0, 1.75, 3.9, 0, .42, -2.8, 34]],
  O('anhguom', show=0, s=0), O('trunglon', show=1, act='noi', s=.2), *[dict(fx='splash', p=[x, .05, -2.7 + z], n=20, s=t) for t, x, z in ((.7, -.7, 0), (.95, .7, .1), (1.25, 0, .4), (1.6, -.4, .3))], dict(shake=.35, s=.8), O('vongho', act='deu', s=.6), *[O(w, act='shock', s=.9 + i * .1) for i, w in enumerate(('quan', 'queenie'))], O('quy', s=1.1, turn=2.9), post=.1)
# 71 · 3.5 giây · queenie: Whose egg is this?  (Stare at the shell and ask in hushed wonder.)
#   Hình: Trong lòng vỏ xanh phản chiếu ba cái đầu nhỏ đang cùng nghiêng về một phía.
B(71, [[.02, .66, -.75, 0, .74, 1.0, 40], [.02, .70, -.95, 0, .76, 1.0, 38]],
  D('queenie', 0, .92, turn=3.14, act='idle', face=['wow', 'a']), D('quan', -.64, .98, turn=2.9, act='idle', face=['wow', 'o']), D('quy', .66, .98, turn=-2.95, act='omhush', face=['wow', 'o']), D('hush', .66, .72, y=.02, turn=3.14, face=['shut', 'tiny']), O('hush', scale=.50, s=0), *[O(w, act='nghieng3', chu=ch(3)) for w in ('queenie', 'quan', 'quy')], O('badau', show=1, het=-.1), pre=.15, post=2.3,
  cuts=[C([[0, 1.20, .6, 0, .85, -3.0, 32], [0, 1.15, -.2, 0, .92, -3.0, 32]], het=-.1)])
from tach import xep; xep('ep05a', S)
json.dump(dict(id='ep05a', lv='a', title=['The Turtle and the Sword', 'Sự tích Hồ Gươm'], scenes=S), open(f'{R}/content/ep05a.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('ep05a', len(S), 'cảnh', sum(len(s['beats']) for s in S), 'nhịp', cau[0], 'câu')
