"""Bánh chưng, bánh giầy, bản Beginner: dàn cảnh cho kịch bản docs/kich-ban/ep03-beginner.json ⇒ content/ep03a.json
Cách dựng: docs/PHIM-MOI.md. Mẫu: tools/content/ep01a.py"""
import json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..'); K = json.load(open(f'{R}/docs/kich-ban/ep03-beginner.json'))
N = [b for s in (K.get('scenes') or K['canh']) for b in (s.get('beats') or s.get('nhip'))]; S = []; cau = [0]
DAN = {6: 1.35, 7: 1.3, 11: 0.7, 15: 0.9, 20: 0.7, 21: 0.8, 28: 1.6, 30: 0.5, 39: 0.4, 43: 0.5, 57: 2.9, 66: 0.9, 69: 1.3}  # lời dẫn chen vào nhịp vốn không lời: cất tiếng ở giây thứ mấy, để chừa chỗ cho tiếng động và hành động chính
def canh(set, music, cast, noi=None): S.append(dict(set=set, music=music, **({'noi': noi} if noi else {}), cast=cast, beats=[]))
def B(i, cam, *do, cuts=None, camd=None, **k):
    n = N[i]; b = dict(w=n.get('ai') or 'nar', giay=n['giay'])
    if n.get('en'): b['a'] = [n['en'], n['vi']]; b['cau'] = cau[0]; cau[0] += 1
    b.update(cam=cam, do=list(do)); cuts and b.update(cuts=cuts); camd and b.update(camd=camd); b.update(k); i in DAN and b.update(pre=DAN[i]); assert len(S) and i == sum(len(s['beats']) for s in S), i; S[-1]['beats'].append(b)
def O(o, **k): return dict(o=o, **k)
def C(cam, **k): return dict(cam=cam, **k)
ch = lambda n: [n - 1, n - 1]          # từ thứ n, đếm từ 1 (film.js đếm từ 0)

# ------------------------------------------------------------------ 1. Chiếc bánh trở về
# Hush nhả lại chiếc bánh nguyên lành, còn Quy đưa hai bạn đi gặp hoàng tử Lang Liêu.
# Nhạc: River lững thững theo dòng nước, ngừng một nhịp khi chiếc bánh rơi rồi nhanh dần theo bước chân ba bạn.
# Nối sang cảnh sau: Tiếng trống từ kinh thành gọi cả bốn chạy dọc con đê, đến tiếng trống thứ ba thì họ đã ở trong điện vua Hùng.
canh('bosong', 'wonder', dict(hush=dict(p=[.10, .55], y=1.12, r=0, scale=1.30, act='lift'), quan=dict(p=[-.10, 1.02], r=.1, act='haitayhung'), quy=dict(p=[1.12, 1.02], r=1.35, act='botai'), queenie=dict(p=[3.35, .98], r=-1.1), banhto=dict(p=[.10, .85], y=1.2, hide=1), lang=dict(m='langlieu', p=[-5.0, .80], r=1.45), buffalo=dict(p=[-6.0, .45], r=1.45), vongam=dict(p=[-.2, -.6], y=1.9, hide=1), miengnem=dict(m='banhto', p=[0, 0], hide=1)))
# 0 · 3 giây · KHÔNG LỜI
#   Hình: Trên con đê ven sông, Hush nhăn mặt nhả ra nguyên chiếc bánh. Quân đứng ngay bên dưới, hai tay giơ cao.
#   Tiếng: Nước vỗ bờ, một tiếng ọc kéo dài rồi bụp một cái.
B(0, [[-.45, 1.0, 5.6, .16, 1.10, .6, 32], [-.30, 1.0, 5.1, .20, 1.12, .6, 32]],
  O('hush', s=0, face=['shut', 'wavy']), O('quan', s=0, face=['wow', 'grin']), O('hush', grow=[1.30, 1.40], dur=.35, s=.35), O('hush', grow=[1.40, 1.28], dur=.25, s=.80), O('hush', grow=[1.28, 1.52], dur=.45, s=1.15, face=['wow', 'cat']), O('quan', act='jump', s=.55), O('quan', act='haitayhung', s=1.15),
  O('hush', s=1.75, act='burp', face=['shut', 'a']), O('hush', grow=[1.52, .98], dur=.28, s=1.80), O('banhto', show=1, s=1.80, pop=1), O('banhto', y=1.72, to=[.42, .95], dur=.42, lui=1, s=1.80), dict(fx='smoke', p=[.1, 1.30, .95], s=1.80, n=9), dict(fx='spark', p=[.15, 1.45, .95], s=1.82, n=16), dict(shake=.35, s=1.80), O('hush', s=2.35, act='idle', face=['sad', 'wavy']), O('quy', act='botai', s=0, face=['side', 'smile']), pre=.2)
# 1 · 3 giây · KHÔNG LỜI
#   Hình: Chiếc bánh bay quá tay Quân, đáp ngay ngắn lên mai Quy. Quân vừa cúi xuống định ăn thì cả chiếc mai chạy mất.
#   Tiếng: Bánh đáp đánh bộp, hai hàm răng Quân va vào nhau đánh cạch.
B(1, [[.35, .92, 3.95, .55, .78, .85, 31], [.62, .80, 3.55, .78, .50, .9, 31]],
  O('banhto', to=[1.10, 1.02], y=.42, dur=.50, lui=1, s=.02), O('quan', turn=1.0, s=.10, face=['wow', 'o']), O('banhto', act='mai', s=.53), dict(fx='dust', p=[1.1, .40, 1.02], s=.53, n=10), dict(shake=.25, s=.53), O('quy', s=.53, face=['wow', 'o'], grow=[1, .92], dur=.10), O('quy', grow=[.92, 1], dur=.18, s=.66), O('quy', s=1.0, turn=1.2, face=['side', 'smile']),
  O('quan', act='run', to=[.62, 1.06], dur=.45, s=.65, then='khomlung', turn=1.45, face=['happy', 'grin']), O('quan', act='khomlung', s=1.15, turn=1.45, face=['shut', 'a']), O('quy', act='bo', to=[2.65, 1.0], dur=.85, s=1.72, lui=1, turn=1.45, face=['wow', 'a']), dict(fx='dust', p=[1.0, .05, 1.05], s=1.75, n=10), O('quan', s=1.95, face=['shut', 'grin']), O('quan', act='idle', s=2.35, face=['wow', 'wavy'], turn=1.2), pre=.05)
# 2 · 3 giây · quy: Hey! My shell isn't a plate!  (Scurry away, then squeak in protest.)
#   Hình: Quy chạy thẳng tới chỗ Queenie đang giơ hai tay đón bánh.
B(2, [[2.62, .62, 3.55, 2.30, .46, 1.0, 30], [3.0, .66, 3.55, 3.02, .52, 1.0, 30]],
  O('quy', to=[1.55, 1.10], dur=.001, lui=1, s=0, turn=1.25), O('queenie', act='dungdo', turn=-1.0, s=0, face=['wow', 'grin']), O('quy', act='bo', to=[2.50, 1.22], dur=1.6, s=.02, lui=1, turn=.95, face=['wow', 'a']), O('quy', act='botai', s=1.65, turn=.45, face=['grump', 'o']), O('banhto', act='queenie', het=.02), O('queenie', act='dungdo', het=.02, face=['happy', 'smile']), O('quan', to=[.9, 1.0], dur=.001, s=0, lui=1), O('quan', act='run', to=[1.86, .62], dur=1.1, s=1.1, turn=1.2, then='idle'), O('hush', to=[2.30, .30], y=1.15, dur=1.7, s=.3, lui=1, act='fly', turn=.5), pre=.12, post=.5)
# 3 · 2 giây · hush: Cake? No! Words!  (Wince at the cake, then plead softly.)
#   Hình: Hush ôm cái bụng xẹp lép trước chiếc bánh trong tay Queenie.
B(3, [[2.55, .92, 3.35, 2.90, .68, .9, 30], [2.60, .90, 3.10, 2.86, .70, .9, 30]],
  O('hush', to=[2.52, .92], y=.62, dur=.001, lui=1, s=0, turn=.75, act='idle', scale=1.0, face=['side', 'wavy']), O('quy', to=[4.3, 1.4], dur=.001, lui=1, s=0, act='idle', turn=-1.2), O('quan', to=[1.35, .55], dur=.001, lui=1, s=0), O('queenie', act='carry', s=0, turn=-.62, face=['happy', 'smile']), O('hush', chu=ch(1), act='scared', turn=-.10, face=['shut', 'a']), O('hush', chu=ch(2), act='idle', turn=.12, face=['sad', 'o']), O('hush', chu=ch(2), grow=[1.0, .84], dur=.4), O('hush', het=.1, face=['sad', 'wavy']), O('queenie', het=0, face=['side', 'o']), pre=.2, post=.4)
# 4 · 2 giây · queenie: Quy, who's that?  (Look down the path and ask with interest.)
#   Hình: Queenie chỉ về phía một chàng trai áo vải đang đi lên đê cùng con trâu.
B(4, [[2.95, .86, 3.75, 3.20, .70, .95, 30], [2.86, .86, 3.65, 3.05, .70, .95, 30]],
  O('banhto', show=0, s=0), O('queenie', act='idle', s=0, turn=-.55, face=['side', 'smile']), O('quan', to=[4.02, .70], dur=.001, lui=1, s=0, act='give', hold='miengbanh', turn=-.5, face=['happy', 'grin']), O('quy', to=[2.45, 1.22], dur=.001, lui=1, s=0, turn=.55, act='idle', face=['open', 'smile']), O('hush', to=[2.0, .4], y=.9, dur=.001, lui=1, s=0), O('queenie', act='point', s=.05, turn=-.75, face=['wow', 'o']), O('quy', turn=-.6, tu=.9, face=['wow', 'smile']),
  O('lang', act='walk', to=[-1.3, .86], dur=3.9, s=0), O('buffalo', act='walk', to=[-2.35, .45], dur=3.9, s=0),
  cuts=[C([[-.9, 1.0, 4.2, -2.5, .68, .6, 31], [-.5, 1.0, 4.1, -1.9, .68, .6, 31]], het=-.12)], pre=.15, post=1.5)
# 5 · 3 giây · quy: Prince Lang Lieu! Come on!  (Recognize him warmly, then hurry your friends along.)
#   Hình: Quy vẫy gọi Lang Liêu, Quân đã chạy vượt lên trước.
B(5, [[1.20, .74, 3.40, .92, .52, 1.0, 30], [.95, .74, 3.30, .72, .52, 1.0, 30]],
  O('quy', to=[1.10, 1.10], dur=.001, lui=1, s=0, act='wave', turn=-.50, face=['happy', 'a']), O('queenie', to=[1.75, .82], dur=.001, lui=1, s=0, act='wave', turn=-.7, face=['happy', 'smile']), O('quan', to=[2.7, .70], dur=.001, lui=1, s=0, act='run', turn=-1.4), O('quan', act='run', to=[-.35, .72], dur=1.6, s=.3, turn=-1.3, face=['happy', 'grin']), O('hush', to=[1.45, .20], y=1.15, dur=.001, lui=1, s=0, act='fly', turn=-.6), O('lang', to=[-1.30, .86], dur=.001, lui=1, s=0, act='idle', turn=1.1), O('buffalo', to=[-2.35, .45], dur=.001, lui=1, s=0, act='idle', turn=1.2), O('quy', act='jump', tu=.72, face=['happy', 'grin']), pre=.2, post=.35)
# 6 · 4 giây · KHÔNG LỜI
#   Hình: Lang Liêu vừa cúi chào ba bạn thì tiếng trống từ xa vọng tới. Cả bốn chạy dọc con đê về phía kinh thành, Hush bay theo sau.
#   Tiếng: Hai tiếng trống cách nhau một quãng, tiếng chân trên cỏ dần chuyển thành tiếng chân trên nền cứng.
B(6, [[-.10, 1.0, 4.75, -.30, .74, .8, 32], [.10, 1.05, 4.85, -.05, .76, .8, 33]],
  O('lang', act='bow', s=0, turn=1.0, face=['happy', 'smile']), O('quan', to=[-.30, 1.02], dur=.001, lui=1, s=0, act='bow', turn=-1.1), O('queenie', to=[.98, .72], dur=.001, lui=1, s=0, act='bow', turn=-1.2), O('quy', to=[.42, 1.42], dur=.001, lui=1, s=0, act='bow', turn=-1.25), O('hush', to=[1.45, .25], y=1.05, dur=.001, lui=1, s=0),
  O('vongam', show=1, s=1.0, to=[4.6, -.4], dur=.001, lui=1), *[O(w, act='shock', s=1.05, turn=1.35, face=['wow', 'o']) for w in ('lang', 'quan', 'queenie', 'quy')], O('buffalo', s=1.1, act='idle'),
  O('lang', act='run', to=[5.0, .84], dur=2.3, s=1.72, face=['wow', 'smile']), O('quan', act='run', to=[5.9, .98], dur=2.4, s=1.60, face=['happy', 'grin']), O('queenie', act='run', to=[5.6, .70], dur=2.3, s=1.70, face=['happy', 'smile']), O('quy', act='run', to=[4.2, 1.10], dur=2.25, s=1.78, face=['happy', 'grin']), O('hush', act='fly', to=[3.4, .55], y=1.12, dur=2.2, s=1.9, lui=1, turn=1.3, face=['wow', 'o']), O('buffalo', act='graze', s=2.2), dict(fx='dust', p=[-.4, .05, 1.0], s=1.75, n=16),
  cuts=[C([[3.3, 1.30, 4.9, 1.5, .72, .7, 34], [3.3, 1.30, 4.9, 2.7, .76, .7, 34]], s=2.05)], pre=0)

# ------------------------------------------------------------------ 2. Quà cho cha
# Vua Hùng muốn chọn người nối ngôi qua món quà của các con, còn Lang Liêu chẳng tìm thấy thứ gì sánh được với vàng của anh.
# Nhạc: Court mở ra cùng tiếng trống thứ ba, Contest nhún nhẹ dưới lời khoe của người anh rồi thưa dần khi đến lượt Lang Liêu.
# Nối sang cảnh sau: Tiếng vàng lách cách trong rương nhỏ dần, hòa vào tiếng gạo chảy qua đôi tay Lang Liêu ở nhà.
canh('dien', 'village', dict(king=dict(p=[2.05, -1.85], r=-.45, scale=1.08), prince1=dict(p=[1.28, .30], r=-.55), prince2=dict(p=[.05, .16], r=-.45), ruong=dict(p=[.68, .86], r=-.25, scale=.92), ca=dict(p=[-.62, .52], r=.25, scale=1.0, y=.30), khay=dict(p=[-.62, .52], r=.25), lang=dict(m='langlieu', p=[-4.6, .62], r=1.4), quan=dict(p=[-5.4, .95], r=1.4), queenie=dict(p=[-5.9, .60], r=1.4), quy=dict(p=[-5.1, 1.25], r=1.4), hush=dict(p=[-6.2, .1], y=1.2, r=1.3, scale=.9, act='fly')), noi='tan')
# 7 · 3 giây · KHÔNG LỜI
#   Hình: Lang Liêu đứng vào cuối hàng các hoàng tử. Quy dẫn Quân và Queenie tới ngồi bên chân cột gần chàng.
#   Tiếng: Tiếng trống thứ ba ngân dài giữa điện, tiếng chuyện trò lắng xuống.
B(7, [[.30, 1.50, 6.1, -.45, 1.02, -.3, 36], [-.05, 1.30, 5.5, -.72, .88, .1, 36]],
  O('lang', act='walk', to=[-1.42, .30], dur=1.6, s=.1, turn=.35, then='idle'), O('quy', act='run', to=[-2.12, .98], dur=1.5, s=.15, turn=.75), O('quan', act='run', to=[-2.62, .74], dur=1.6, s=.25, turn=.8), O('queenie', act='run', to=[-2.98, .98], dur=1.7, s=.35, turn=.85), O('quy', act='sit', s=1.7, turn=.75), O('quan', act='sit', s=1.95, turn=.8), O('queenie', act='sit', s=2.12, turn=.85), O('hush', to=[-3.75, -.45], y=1.0, dur=2.2, s=.4, lui=1, turn=.8, face=['side', 'smile']), O('prince2', turn=-.95, s=1.2, face=['happy', 'smile']), O('prince1', s=.6, turn=-.35))
# 8 · 4.5 giây · king: My sons, who has a gift for me?  (Walk among your sons and ask with a warm smile.)
#   Hình: Vua Hùng bước xuống giữa các con, dừng bên người con cả.
B(8, [[1.35, 1.12, 3.75, 1.75, .98, -1.2, 32], [1.45, 1.05, 3.95, 1.42, .84, .0, 32]],
  O('king', act='walk', to=[1.88, .30], dur=2.3, s=.05, turn=-.45, then='talk', face=['happy', 'smile']), O('king', chu=ch(4), act='give', turn=-.65), O('prince1', turn=.10, s=.2), O('prince1', turn=.55, s=2.0, face=['happy', 'smile']), O('prince2', turn=.6, s=.6), pre=.25)
# 9 · 4 giây · king: The one with the best gift becomes king.  (Speak gently, then slow down on the last two words.)
#   Hình: Vua đặt bàn tay tròn lên vai con cả, mắt nhìn lần lượt các con.
B(9, [[1.30, 1.02, 3.35, 1.58, .90, .30, 31], [1.12, 1.02, 3.15, 1.54, .92, .30, 31]],
  O('king', to=[1.90, .34], dur=.001, lui=1, s=0, act='datvaiP', turn=-.22, face=['happy', 'smile'], look=-.35), O('prince1', to=[1.28, .36], dur=.001, lui=1, s=0, turn=.12, face=['happy', 'grin']), O('king', look=-.45, chu=ch(4), face=['open', 'smile']), O('prince1', turn=.35, chu=ch(5)), O('king', look=-.1, het=.05, face=['happy', 'smile']), pre=.2)
# 10 · 4.5 giây · prince1: Easy! I have gold. And a big boat, too!  (Step forward proudly and let each boast grow bigger.)
#   Hình: Hoàng tử cả dang rộng hai tay bên chiếc rương đầy vàng.
B(10, [[.72, .88, 4.05, .98, .66, .75, 30], [.66, .84, 3.65, .94, .66, .80, 30]],
  O('ruong', to=[.40, 1.02], dur=.001, lui=1, s=0), O('king', to=[2.12, .10], dur=.001, lui=1, s=0, act='idle', turn=-.75, face=['happy', 'smile']), O('prince1', to=[1.06, .80], dur=.5, s=.02, lui=1, turn=-.10, act='hips', face=['happy', 'grin']), O('prince1', chu=ch(1), act='give', turn=-.75, face=['side', 'grin']), dict(fx='spark', p=[.40, .45, 1.1], chu=ch(3), n=18), O('prince1', chu=ch(4), act='dangtay', turn=.02, face=['happy', 'a']), O('prince1', chu=ch(6), grow=[1, 1.08], dur=.3), O('prince1', het=.1, grow=[1.08, 1], dur=.3), O('prince2', to=[-.35, .02], dur=.001, lui=1, s=0, turn=.75, act='clap', face=['happy', 'grin']), pre=.2)
# 11 · 3 giây · KHÔNG LỜI
#   Hình: Hoàng tử thứ hai đứng bên con cá lớn, vui vẻ vẫy em út đến đứng cùng. Lang Liêu vẫn ở cuối hàng.
#   Tiếng: Tiếng cười thân mật của các hoàng tử, vài tiếng vỗ tay rồi lặng dần.
B(11, [[-.55, 1.0, 4.35, -.35, .74, .2, 32], [-.95, .98, 4.25, -.85, .72, .2, 32]],
  O('prince1', to=[1.28, .30], dur=.001, lui=1, s=0, act='laugh', turn=-.5), O('prince2', to=[.02, .22], dur=.001, lui=1, s=0, act='laugh', turn=-.25, face=['happy', 'grin']), O('ruong', to=[.68, .86], dur=.001, lui=1, s=0), O('king', to=[2.0, .20], dur=.001, lui=1, s=0), O('prince2', s=.75, act='wave', turn=-.85, face=['happy', 'a']), O('ca', act='giay', s=.3), O('lang', act='idle', s=0, turn=.55, look=.2, face=['open', 'smile']), O('lang', s=1.5, act='khepn', look=0, face=['side', 'shut']))
# 12 · 3 giây · prince2: Little brother, do you have a gift?  (Lean closer, playful at first, then gently curious.)
#   Hình: Người anh cúi xuống gần em, nụ cười dịu đi khi thấy Lang Liêu cúi đầu.
B(12, [[-1.55, .92, 3.35, -.98, .74, .35, 30], [-1.45, .90, 3.05, -1.00, .74, .35, 30]],
  O('ca', to=[.62, .30], dur=.001, lui=1, s=0), O('khay', to=[.62, .30], dur=.001, lui=1, s=0), O('prince2', act='walk', to=[-.64, .42], dur=.55, s=0, turn=-.85, then='khomlung', face=['happy', 'grin']), O('prince2', chu=ch(2), act='khomlung', turn=-.80, face=['happy', 'o']), O('lang', act='khepn', s=0, turn=.45, face=['side', 'shut']), O('prince2', het=-.35, face=['open', 'o']), O('lang', het=-.9, turn=.15), pre=.35, post=.5)
# 13 · 5 giây · lang: No. I don't have gold. I just have rice.  (Answer quietly and almost swallow the last word.)
#   Hình: Lang Liêu nhìn xuống hai bàn tay khép trước bụng, Queenie im lặng nhìn theo.
B(13, [[-1.05, .92, 2.75, -1.55, .72, .35, 29], [-1.12, .88, 2.45, -1.55, .72, .35, 29]],
  O('lang', act='khepn', s=0, turn=.18, face=['sad', 'shut']), O('lang', chu=ch(1), face=['side', 'o']), O('lang', chu=ch(4), face=['sad', 'o']), O('lang', het=.05, face=['sad', 'tiny']), O('prince2', to=[-.50, .30], dur=.001, lui=1, s=0), O('queenie', to=[-2.22, .02], dur=.001, lui=1, s=0, act='idle', turn=.95, face=['open', 'shut']), O('quan', to=[-3.6, .9], dur=.001, lui=1, s=0), O('quy', to=[-3.4, 1.2], dur=.001, lui=1, s=0), O('queenie', chu=ch(4), face=['sad', 'shut']), pre=.3, post=.8)
# 14 · 3 giây · KHÔNG LỜI
#   Hình: Lang Liêu cúi chào cha rồi lui ra cửa. Quân chạy theo chàng, phía sau là Queenie và Quy.
#   Tiếng: Vàng trong rương khẽ lách cách, một tiếng rào rào nhỏ dần nổi lên.
B(14, [[.95, 1.30, 5.1, -.35, .80, .2, 34], [-.75, 1.20, 5.0, -2.25, .78, .2, 34]],
  O('prince2', to=[.02, .16], dur=.001, lui=1, s=0, act='idle', turn=-.7, face=['open', 'o']), O('ca', to=[-.62, .52], dur=.001, lui=1, s=0), O('khay', to=[-.62, .52], dur=.001, lui=1, s=0), O('king', to=[1.95, .25], dur=.001, lui=1, s=0, act='idle', turn=-.9, face=['open', 'smile']), O('lang', act='bow', s=0, turn=1.1, face=['shut', 'smile']), O('lang', act='walk', to=[-5.8, .55], dur=2.6, s=1.05, face=['sad', 'shut']), O('quy', to=[-2.30, 1.0], dur=.001, lui=1, s=0, act='idle', turn=1.1), O('quan', to=[-2.75, .72], dur=.001, lui=1, s=0, act='idle', turn=1.1), O('queenie', to=[-2.35, .15], dur=.001, lui=1, s=0, turn=1.1), O('quan', act='run', to=[-6.2, .72], dur=2.0, s=1.75), O('queenie', act='run', to=[-6.0, .3], dur=2.1, s=1.95), O('quy', act='run', to=[-6.0, 1.05], dur=2.1, s=2.05), O('king', s=1.3, act='reach', turn=-1.2, face=['open', 'o']), O('hush', to=[-5.4, 0], y=1.0, dur=2, s=1.9, lui=1, turn=-1.2))

# ------------------------------------------------------------------ 3. Một nhúm gạo
# Ba bạn tìm đến gian bếp của vị hoàng tử nghèo và quyết định ở lại khi chàng thiếp đi bên thùng gạo.
# Nhạc: Village chỉ còn vài nốt thưa dưới tiếng gạo rơi, Wonder khẽ vào khi gian bếp chìm trong bóng tối.
# Nối sang cảnh sau: Hạt gạo trắng bên má Lang Liêu nhòa thành một đám mây trên đỉnh núi trong giấc mơ.
canh('bep', 'village', dict(gheoi=dict(m='ghe', p=[.02, .06], scale=.82), lang=dict(m='langlieu', p=[.02, .12], r=0, act='ngua'), numgao=dict(p=[.02, .3], act='lang', scale=1.25), gaochay=dict(p=[.02, .3], act='lang'), thunggao=dict(p=[.02, .62], scale=.74), trau=dict(p=[2.6, -.10], r=-1.50), quan=dict(p=[4.6, 1.15], r=-1.4), queenie=dict(p=[5.1, .95], r=-1.4), quy=dict(p=[4.9, 1.45], r=-1.4), hush=dict(p=[5.4, .4], y=1.05, r=-1.3, scale=.85, act='fly'), lanmay=dict(p=[-.25, .85], y=.45, hide=1)), noi='tan')
# 15 · 5 giây · KHÔNG LỜI
#   Hình: Bên thùng gạo trong gian bếp nhỏ, Lang Liêu ngửa đôi bàn tay tròn. Gạo chảy qua khe giữa hai tay, chỉ còn một nhúm nằm lại.
#   Tiếng: Gạo rơi rào rào rồi thưa đến mức nghe rõ từng hạt chạm đáy thùng.
TAYMO = [.02, .98, 2.78, .02, .53, .20, 28]          # khung hình "đôi tay ngửa": dùng lại y hệt ở nhịp 33 và nhịp 60
B(15, [[.02, 1.0, 2.98, .02, .54, .20, 28], TAYMO], O('lang', s=0, act='ngua', face=['side', 'shut']), O('numgao', s=0, grow=[1.0, .62], dur=3.6), O('gaochay', act='chay', s=.05), O('lang', s=3.6, face=['sad', 'tiny']))
# 16 · 3 giây · lang: What do I have for Father?  (Look at the rice and ask yourself under your breath.)
#   Hình: Lang Liêu quay sang con trâu ngoài cửa như chờ một câu trả lời.
B(16, [[-.75, .95, 3.35, .42, .56, .10, 31], [-.62, .92, 3.20, .55, .56, .10, 31]],
  O('gaochay', show=0, s=0), O('lang', act='ngua', s=0, face=['sad', 'o'], turn=.10), O('lang', act='nguangang', chu=ch(4), turn=.75, look=.35, face=['open', 'o']), O('trau', to=[1.42, .02], dur=.001, lui=1, act='idle', s=0), pre=.3, post=.5)
# 17 · 5 giây · KHÔNG LỜI
#   Hình: Con trâu lặng lẽ áp đầu vào vai Lang Liêu. Ngoài ngõ, ba người bạn nhỏ dừng lại bên cửa bếp.
#   Tiếng: Trâu thở phì thật nhẹ, tiếng dế bắt đầu râm ran trong vườn.
B(17, [[.30, .86, 3.15, .42, .54, .10, 30], [.95, 1.0, 4.35, 1.05, .62, .15, 33]],
  O('trau', act='walk', to=[.90, .06], dur=.9, lui=1, s=.1), O('trau', act='tua', s=1.0), O('lang', act='nguangang', s=0, turn=.55, look=.2, face=['sad', 'shut']), O('lang', s=1.5, look=0, turn=.15, face=['shut', 'smile']), O('lang', s=2.0, act='ngua'),
  O('quan', act='run', to=[2.05, .95], dur=1.9, s=1.5, turn=-1.0), O('queenie', act='run', to=[2.55, .72], dur=1.9, s=1.6, turn=-1.0), O('quy', act='run', to=[2.45, 1.30], dur=1.9, s=1.7, turn=-1.0), O('hush', to=[3.05, .10], y=1.15, dur=2.2, s=1.6, lui=1, turn=-.9), O('quan', s=3.6, act='idle', face=['open', 'o']), O('queenie', s=3.6, face=['open', 'shut']), O('quy', s=3.7, face=['open', 'shut']))
# 18 · 3 giây · queenie: He doesn't have a gift.  (Look around the little kitchen and lower your voice.)
#   Hình: Queenie nhìn từ thùng gạo sang chỗ ngồi duy nhất bên cửa.
B(18, [[2.05, .84, 3.85, 1.98, .60, .80, 29], [2.02, .84, 3.65, 1.96, .60, .80, 29]],
  O('queenie', to=[2.05, .92], dur=.001, lui=1, s=0, act='idle', turn=-.55, look=-.55, face=['side', 'o']), O('quan', to=[2.55, .72], dur=.001, lui=1, s=0, turn=-.8, face=['sad', 'shut']), O('quy', to=[1.42, 1.02], dur=.001, lui=1, s=0, turn=-.45, face=['open', 'shut']), O('hush', to=[3.3, .1], y=1.15, dur=.001, lui=1, s=0), O('queenie', look=-.10, chu=ch(2), face=['sad', 'o']), O('queenie', act='shrug', chu=ch(4), turn=-.25), pre=.35, post=.5)
# 19 · 3 giây · quy: He has a buffalo.  (Look at the buffalo and offer a little comfort.)
#   Hình: Quy ngồi xuống bên con trâu vẫn đang tựa đầu vào vai chàng.
B(19, [[.45, .78, 3.55, .78, .50, .30, 30], [.50, .76, 3.35, .80, .49, .30, 30]],
  O('quy', to=[1.35, 1.05], dur=.7, lui=1, s=0, act='walk', turn=-.30, face=['open', 'smile']), O('quy', act='sit', s=.72, turn=-.12, face=['happy', 'o']), O('quy', chu=ch(2), act='sit', turn=-.55, look=-.2, face=['side', 'smile']), O('queenie', to=[2.75, .9], dur=.001, lui=1, s=0), O('quan', to=[3.0, .9], dur=.001, lui=1, s=0), O('hush', to=[3.6, .1], dur=.001, lui=1, s=0), O('trau', act='tua', s=0), O('lang', act='ngua', s=0, turn=.1, face=['shut', 'smile']), pre=.55, post=.5)
# 20 · 6 giây · KHÔNG LỜI
#   Hình: Nắng cuối ngày rời khỏi nền bếp, Lang Liêu đã ngủ bên thùng gạo. Quân vừa bước tới thì Quy giơ tay suỵt, một làn mây trắng từ bên má chàng trôi qua cả ba.
#   Tiếng: Tiếng chân Quân dừng lại, hơi thở đều đều của Lang Liêu hòa vào tiếng gió trên cao.
B(20, [[.62, 1.05, 4.55, .55, .62, .10, 33], [.48, .98, 3.95, .42, .56, .30, 32]],
  O('gio', level=.95, dur=2.6, s=0), O('numgao', show=0, s=0), O('gheoi', to=[-1.0, -.2], dur=.001, lui=1, s=0), O('lang', to=[-.42, .42], dur=.001, lui=1, s=0, turn=.32, act='tuathung'), O('thunggao', to=[-.02, .42], dur=.001, lui=1, s=0), O('trau', to=[2.05, -.42], dur=.001, lui=1, s=0, turn=-1.2, act='graze'), O('quy', to=[.78, 1.0], dur=.001, lui=1, s=0, act='sit', turn=-.6), O('queenie', to=[1.24, .58], dur=.001, lui=1, s=0, act='sit', turn=-.7, face=['soft', 'smile']), O('quan', to=[2.6, .85], dur=.001, lui=1, s=0), O('hush', to=[1.95, .15], y=.55, dur=.001, lui=1, s=0, act='idle', turn=-.5, face=['shut', 'smile']),
  O('quan', act='walk', to=[1.74, 1.02], dur=1.1, s=1.5, turn=-1.0, face=['open', 'a']), O('quy', act='shh', s=2.45, turn=.35, face=['side', 'o']), O('quan', act='shh', s=2.95, face=['wow', 'shut']), O('quy', act='sit', s=3.8, turn=-.6, face=['open', 'smile']), O('lanmay', show=1, act='troi', s=3.4), O('quan', turn=-.8, act='idle', s=3.9, face=['wow', 'o']), O('queenie', s=3.9, face=['wow', 'smile'], look=-.2))

# ------------------------------------------------------------------ 4. Trời và đất
# Cụ già trong mơ giúp Lang Liêu nhận ra hạt gạo quý đến nhường nào, nhưng chàng còn ngại phải làm bánh một mình.
# Nhạc: Wonder mở rộng theo tầng mây, Peak dâng lên khi hai chiếc bánh hiện giữa trời đất rồi lắng xuống ở câu hỏi cuối của Lang Liêu.
# Nối sang cảnh sau: Chiếc bánh vuông xanh hạ xuống trước mặt Queenie, vừa chạm đất đã thành chồng lá trong gian bếp.
canh('giacmo', 'peak', dict(lang=dict(m='langlieu', p=[-.46, .82], r=.35, act='sit'), elder=dict(p=[.46, .72], r=-.40, act='sit', scale=1.06), queenie=dict(p=[1.42, .30], r=-.35), quan=dict(p=[1.95, .62], r=.4, act='pull'), quy=dict(p=[2.50, .95], r=-1.0, act='up'), hush=dict(p=[-1.75, .25], y=.95, r=.7, scale=.85, act='idle'), lanmay=dict(p=[0, 1.1], y=1.0, act='tan'), tron=dict(m='tronbay', p=[-2.6, -1.2], y=2.4, hide=1), vuong=dict(m='vuongbay', p=[3.0, -1.2], y=2.2, hide=1), trontroi=dict(p=[0, -21], y=10.3, scale=.1, hide=1), vuongdat=dict(p=[0, -15.6], y=5.4, scale=11.7, hide=1)), noi='tan')
# 21 · 4 giây · KHÔNG LỜI
#   Hình: Mây tách ra, một cụ già ngồi cạnh Lang Liêu trên đỉnh núi. Quân kéo Quy lên khỏi tầng mây thấp bên chỗ Queenie đứng.
#   Tiếng: Gió lướt qua đỉnh núi, tiếng lúa xào xạc vọng lên từ rất xa.
B(21, [[-.10, 1.25, 5.3, .05, .86, .1, 34], [.55, 1.22, 4.95, .72, .72, .2, 34]],
  O('lang', act='sleep', s=0), O('lang', act='sit', s=1.2, face=['wow', 'o'], turn=.75), O('elder', s=0, face=['happy', 'smile']), O('quy', y=-.95, dur=.001, s=0), O('quy', y=0, dur=1.1, s=1.9), O('quy', to=[2.12, .88], dur=.5, s=2.7, lui=1, act='fall'), O('quan', act='pull', s=1.2, turn=.9), O('quan', to=[1.80, .60], dur=1.0, s=1.9, lui=1), O('quan', act='idle', s=3.2, turn=-.4, face=['happy', 'grin']), O('quy', act='idle', s=3.3, turn=-.5, face=['happy', 'smile']), O('queenie', s=1.0, turn=.9, face=['wow', 'smile']), O('queenie', s=3.1, turn=-.45), O('lanmay', show=0, s=3.4))
# 22 · 3 giây · elder: Lang Lieu, what do you have?  (Sit beside him and ask without any hurry.)
#   Hình: Cụ già nhìn về phía những thửa ruộng trải dài dưới chân núi.
B(22, [[-1.35, 1.25, 3.95, .10, .62, .3, 32], [-1.20, 1.18, 3.65, .12, .62, .3, 32]],
  O('elder', s=0, turn=-1.1, look=-.5, face=['open', 'smile']), O('elder', chu=ch(2), turn=-.75, look=0, face=['happy', 'smile']), O('lang', s=0, turn=.85, face=['open', 'shut']), O('quan', to=[1.95, .45], dur=.001, lui=1, s=0, act='idle'), O('quy', to=[2.15, .95], dur=.001, lui=1, s=0), pre=.35, post=.4)
# 23 · 3 giây · lang: Rice. But my brothers have gold!  (Murmur the first word, then let your worry spill out.)
#   Hình: Lang Liêu ngẩng lên nhìn cụ, hai vai chùng xuống.
B(23, [[.42, .92, 3.35, -.30, .52, .7, 30], [.36, .88, 3.05, -.32, .52, .7, 30]],
  O('lang', s=0, turn=.20, face=['side', 'o']), O('lang', chu=ch(2), turn=.62, face=['sad', 'o']), O('lang', chu=ch(5), act='doze', face=['sad', 'o']), O('elder', to=[.62, .66], dur=.001, lui=1, s=0, turn=-.95, face=['open', 'smile']), pre=.3)
# 24 · 3 giây · elder: What does your father eat?  (Turn to him and ask with gentle curiosity.)
#   Hình: Cụ già nghiêng đầu chờ, Queenie cũng quay sang Lang Liêu.
B(24, [[-.55, .96, 3.45, .62, .60, .5, 31], [-.45, .94, 3.20, .62, .60, .5, 31]],
  O('elder', to=[.46, .72], dur=.001, lui=1, s=0, turn=-.50, face=['happy', 'o']), O('elder', chu=ch(4), act='nghieng', to=[.46, .72], dur=.001, lui=1), O('lang', act='sit', s=0, turn=.9, face=['open', 'shut']), O('queenie', to=[1.30, .42], dur=.001, lui=1, s=0, act='idle', turn=-.2), O('queenie', chu=ch(5), turn=-.8, face=['open', 'smile']), pre=.3, post=.6)
# 25 · 4 giây · KHÔNG LỜI
#   Hình: Lang Liêu nhìn xuống cánh đồng lúa chín. Quân định đáp hộ, Quy khẽ kéo bạn lại.
#   Tiếng: Gió trên núi ngừng một thoáng, tiếng lúa dưới đồng nghe gần hơn.
B(25, [[.9, 2.3, 4.4, -.15, .55, -2.2, 38], [.6, 2.2, 3.9, -.10, .48, -2.2, 38]],
  O('lang', to=[-.30, -.35], dur=.001, lui=1, s=0, act='idle', turn=2.9), O('elder', to=[.60, .55], dur=.001, lui=1, s=0, act='sit', turn=-2.2), O('queenie', to=[1.55, .15], dur=.001, lui=1, s=0, turn=-2.0), O('quan', to=[1.90, .75], dur=.001, lui=1, s=0), O('quy', to=[2.30, 1.0], dur=.001, lui=1, s=0),
  O('quan', act='raise', s=1.85, to=[1.42, .92], dur=.45, lui=1, turn=-.55, face=['happy', 'a']), O('quy', to=[1.98, 1.02], dur=.001, lui=1, s=1.85, turn=-.9), O('quy', to=[2.12, 1.05], dur=.3, lui=1, act='pull', s=2.55, turn=-1.15, face=['side', 'o']), O('quan', s=2.75, to=[1.55, .92], dur=.3, lui=1, act='shock', face=['wow', 'o'], turn=.5), O('quy', act='shh', s=3.15, turn=-.8, face=['side', 'o']), O('quan', act='idle', s=3.35, face=['side', 'shut']),
  cuts=[C([[1.45, .90, 3.45, 1.68, .52, .95, 30], [1.50, .88, 3.25, 1.74, .52, .95, 30]], s=1.85, o='quan')])
# 26 · 3 giây · lang: Rice. We all eat rice!  (Answer slowly, then brighten as the thought grows.)
#   Hình: Lang Liêu quay lại nhìn cụ già, lần đầu tiên mỉm cười.
B(26, [[-.45, 1.05, 2.85, -.22, .76, -.3, 31], [-.38, 1.0, 2.45, -.20, .76, -.3, 31]],
  O('elder', to=[.95, .10], dur=.001, lui=1, s=0, act='idle', turn=-1.2, face=['happy', 'smile']), O('lang', s=0, turn=2.2), O('lang', s=.05, turn=.45, face=['open', 'o']), O('lang', chu=ch(2), turn=.30, act='idle', face=['happy', 'a']), O('lang', chu=ch(4), act='nguangang2', face=['star', 'grin']), O('quan', to=[2.6, .8], dur=.001, lui=1, s=0), O('quy', to=[2.9, 1.0], dur=.001, lui=1, s=0), pre=.4, post=.45)
# 27 · 4 giây · elder: Make a round cake and a square cake.  (Raise your arms and give each shape its own beat.)
#   Hình: Theo tay cụ, hai chiếc bánh từ trong mây bay ra trước mặt Lang Liêu.
B(27, [[-.10, 1.05, 4.35, .10, .92, .0, 33], [-.10, 1.02, 4.15, .08, .94, .0, 33]],
  O('elder', to=[.92, .28], dur=.001, lui=1, s=0, act='idle', turn=-.35, face=['happy', 'smile']), O('lang', to=[-.92, .28], dur=.001, lui=1, s=0, act='idle', turn=.55, face=['open', 'smile']), O('elder', act='give', chu=ch(2)), O('elder', act='summon', chu=ch(3), face=['happy', 'a']), O('elder', act='dangtay', chu=ch(7), turn=-.2),
  O('tron', show=1, chu=ch(2)), O('tron', to=[-.32, .55], y=1.18, dur=.75, lui=1, chu=ch(2)), O('vuong', show=1, chu=ch(6)), O('vuong', to=[.36, .55], y=1.18, dur=.75, lui=1, chu=ch(6)), dict(fx='spark', p=[-.32, 1.25, .7], chu=ch(4), n=18), dict(fx='spark', p=[.36, 1.25, .7], chu=ch(8), n=18), O('lang', chu=ch(3), face=['wow', 'grin'], look=.15), O('queenie', to=[2.05, .35], dur=.001, lui=1, s=0, turn=-.6, act='shock', face=['wow', 'grin']), O('hush', to=[-2.0, .1], y=1.1, dur=.001, lui=1, s=0), pre=.25, post=.5)
# 28 · 6 giây · KHÔNG LỜI
#   Hình: Bánh tròn trắng nằm giữa vòm trời, bánh vuông xanh vừa khít những thửa ruộng bên dưới. Lang Liêu đứng giữa khoảng trời đất rộng mênh mông, ba bạn nhỏ ở ngay sau lưng chàng.
#   Tiếng: Gió dâng thành một đợt dài, tiếng đồng vọng ngân xa giữa các ngọn núi.
TROIDAT = [0, 4.4, 9.6, 0, 2.62, 0, 44]            # khung hình "trời và đất"
B(28, [[0, 2.9, 6.4, 0, 1.75, 0, 42], TROIDAT],
  O('tron', show=0, s=0), O('vuong', show=0, s=0), O('elder', show=0, s=0), O('hush', show=0, s=0), O('lang', to=[0, .15], dur=.001, lui=1, s=0, act='idle', turn=3.1416, look=0), O('quan', to=[-.80, .98], dur=.001, lui=1, s=0, act='idle', turn=2.95), O('queenie', to=[.62, .92], dur=.001, lui=1, s=0, act='idle', turn=3.25), O('quy', to=[1.18, 1.22], dur=.001, lui=1, s=0, act='idle', turn=3.35),
  O('trontroi', show=1, s=.15), O('trontroi', grow=[.6, 16.5], dur=1.9, s=.15), O('vuongdat', show=1, s=1.5), O('vuongdat', y=1.95, dur=1.6, s=1.5), dict(shake=.25, s=3.05), O('lang', s=3.4, act='dangtay'), O('quan', s=3.5, act='up'), O('quy', s=3.8, act='up'), O('queenie', s=4.0, act='clap'))
# 29 · 3 giây · lang: Two cakes? All by myself?  (Turn back to the elder, suddenly unsure again.)
#   Hình: Chỗ cụ già ngồi chỉ còn mây trắng, chiếc bánh vuông từ từ hạ xuống trước hai tay Queenie.
B(29, [[.30, 1.0, 3.25, .02, .72, .2, 31], [.34, .98, 3.0, .06, .72, .2, 31]],
  O('trontroi', show=0, s=0), O('vuongdat', show=0, s=0), O('lang', to=[-.35, .30], dur=.001, lui=1, s=0, act='idle', turn=.05, face=['wow', 'o']), O('lang', chu=ch(3), turn=1.0, face=['sad', 'o']), O('elder', show=0, s=0), *[dict(fx='smoke', p=[.66 + .11 * (i * 3 % 6), .12 + .10 * (i * 5 % 4), .3], s=.02 + i * .06, n=1) for i in range(16)], O('quan', to=[-3.2, .1], dur=.001, lui=1, s=0, turn=.9, act='idle'), O('quy', to=[-3.6, .55], dur=.001, lui=1, s=0, turn=.9, act='idle'), O('queenie', to=[2.45, .55], dur=.001, lui=1, s=0, turn=-.35, act='haitayhung', face=['wow', 'smile']), O('vuong', show=1, to=[1.72, .98], y=1.75, dur=.001, lui=1, s=0), O('vuong', scale=.78, s=0), O('lang', het=.05, turn=.7, face=['wow', 'shut']), O('queenie', act='dungdo', het=.05), O('vuong', y=.33, to=[2.33, .98], dur=1.5, lui=1, het=0),
  cuts=[C([[2.30, 1.05, 3.55, 2.42, .82, .6, 31], [2.33, .92, 3.25, 2.43, .60, .6, 31]], het=.05, o='queenie')], pre=.3, post=1.8)

# ------------------------------------------------------------------ 5. Anh còn có bọn em
# Câu hỏi trong mơ có lời đáp khi Lang Liêu thức dậy giữa ba người bạn và cùng các bạn làm bánh suốt đêm.
# Nhạc: Village trở lại thật khẽ, Forge bắt nhịp từ tiếng lạt kéo rồi tiếng chày giã, Dawn mở ra sau một nhịp ngáy của Quy.
# Nối sang cảnh sau: Tiếng chày cuối đêm nhường chỗ cho tiếng trống sớm, mâm bánh đi qua cửa bếp rồi tiếp tục đi giữa hai hàng hoàng tử.
canh('bep', 'forge', dict(gheoi=dict(m='ghe', p=[-1.0, -.2], scale=.82), lang=dict(m='langlieu', p=[-.46, .42], r=.32, act='tuathung'), thunggao=dict(p=[-.06, .42], scale=.74), numgao=dict(p=[-.4, .5], act='lang', scale=.9, hide=1), queenie=dict(p=[.78, .82], r=-.95, act='donho'), quan=dict(p=[1.28, .42], r=-1.0), quy=dict(p=[1.62, .92], r=-1.0), laxep=dict(m='chongnam', p=[.38, 1.06], r=1.2, y=.42), dauthit=dict(p=[1.08, 1.02], r=.1, scale=.92), trau=dict(p=[2.9, -.70], r=-.7, act='graze'), hush=dict(p=[2.35, .10], y=.75, r=-.7, scale=.80, act='idle'), noi=dict(p=[2.15, -.62], hide=1), coi=dict(p=[.12, .62], hide=1), chaygia=dict(p=[0, 0], act='lang', hide=1),
     chongla=dict(p=[0, 0], act='quan', hide=1), latung=dict(p=[1.5, .95], act='roi', hide=1), goibanh=dict(p=[-.10, 1.0], act='mo', hide=1), banhbe=dict(m='banhnho', p=[.50, 1.12], y=.02, hide=1), laduoi=dict(p=[-.10, 1.0], hide=1), banhtron=dict(p=[.12, .95], hide=1), mamphu=dict(p=[0, 0], act='lang', hide=1), noinguoi=dict(m='noisach', p=[2.75, -.70], hide=1)), noi='tan')
S[-1]['start'] = dict(gio=1)
# 30 · 3 giây · KHÔNG LỜI
#   Hình: Queenie đặt chồng lá xanh xuống cạnh thùng gạo. Lang Liêu mở mắt, trước mặt chàng là ba bạn nhỏ bên phần đậu và thịt Quy vừa đem tới.
#   Tiếng: Lá chạm nền sột soạt, tiếng dế ngoài sân trở lại.
B(30, [[.28, .84, 3.05, .34, .40, .70, 29], [.36, 1.05, 4.25, .42, .54, .55, 32]],
  O('laxep', y=0, dur=.75, s=.05), O('queenie', s=0, act='donho', face=['happy', 'smile']), O('queenie', s=.95, act='kneel', turn=-1.0), dict(fx='dust', p=[.36, .05, .95], s=.75, n=7), O('lang', s=1.35, act='ngoiday', turn=.55, face=['half', 'o']), O('lang', s=1.95, face=['wow', 'smile'], turn=.8), O('quan', act='wave', s=1.9, face=['happy', 'grin']), O('quy', act='wave', s=2.1, face=['happy', 'grin']))
# 31 · 4 giây · quan: You have rice! You have beans! You have meat!  (Point things out, getting more excited with each one.)
#   Hình: Quân chạy từ thùng gạo sang chỗ đậu và thịt, dừng ngay bên phần đậu.
B(31, [[.42, .92, 3.75, .32, .52, .60, 31], [.86, .88, 3.55, .84, .50, .70, 31]],
  O('queenie', to=[-1.20, .42], dur=.001, lui=1, s=0, act='idle', turn=.8, face=['happy', 'smile']), O('laxep', to=[-.75, 1.15], dur=.001, lui=1, s=0), O('lang', to=[-.62, .36], dur=.001, lui=1, s=0, act='ngoiday', turn=.7, face=['wow', 'smile']), O('thunggao', to=[-.10, .66], dur=.001, lui=1, s=0), O('quy', to=[1.72, .62], dur=.001, lui=1, s=0, act='idle', turn=-.6), O('dauthit', to=[1.12, 1.08], dur=.001, lui=1, s=0),
  O('quan', to=[.34, .82], dur=.001, lui=1, s=0, act='point', turn=-.75, face=['wow', 'a']), O('quan', act='run', to=[.80, .70], dur=.42, chu=ch(4), turn=.55), O('quan', act='point', chu=ch(6), turn=.45, face=['happy', 'a']), O('quan', act='jump', chu=ch(7), to=[1.02, .62], dur=.3, lui=1), O('quan', act='nguangang2', chu=ch(9), turn=.10, face=['star', 'grin']), O('quy', act='clap', chu=ch(8), face=['happy', 'grin']), pre=.25, post=.5)
# 32 · 2 giây · queenie: And you have us!  (Come closer and answer his question warmly.)
#   Hình: Queenie ngồi xuống trước mặt Lang Liêu, sát bên Quân và Quy.
B(32, [[-.55, .88, 3.15, .28, .50, .55, 31], [-.45, .86, 2.95, .26, .50, .55, 31]],
  O('thunggao', to=[-1.05, .20], dur=.001, lui=1, s=0), O('lang', to=[-.52, .55], dur=.001, lui=1, s=0, act='ngoiday', turn=1.05, face=['open', 'smile']), O('queenie', to=[.30, .72], dur=.4, lui=1, s=0, act='sit', turn=-.75, face=['happy', 'smile']), O('quan', to=[.82, .42], dur=.001, lui=1, s=0, act='sit', turn=-.65, face=['happy', 'grin']), O('quy', to=[.98, .98], dur=.001, lui=1, s=0, act='sit', turn=-.75, face=['happy', 'smile']), O('dauthit', to=[1.75, .85], dur=.001, lui=1, s=0), O('laxep', to=[-.95, 1.0], dur=.001, lui=1, s=0), O('queenie', chu=ch(4), act='ngoigang', face=['happy', 'grin']), pre=.45, post=.7)
# 33 · 5 giây · KHÔNG LỜI
#   Hình: Lang Liêu ngửa đôi tay có nhúm gạo như lúc chiều. Máy quay lùi ra thật chậm, bên dưới đã có những bàn tay tròn của Quân, Queenie và hai chân trước bé xíu của Quy.
#   Tiếng: Một tiếng chạm khẽ, rồi tiếng Lang Liêu hít vào thật sâu giữa khoảng lặng.
B(33, [TAYMO, [.02, 1.08, 3.75, .02, .56, .25, 31]],
  O('gheoi', to=[.02, .06], dur=.001, lui=1, s=0), O('thunggao', to=[-1.35, .15], dur=.001, lui=1, s=0), O('laxep', to=[-.85, 1.05], dur=.001, lui=1, s=0), O('dauthit', to=[1.65, .75], dur=.001, lui=1, s=0), O('lang', to=[.02, .12], dur=.001, lui=1, s=0, act='ngua', turn=0, face=['side', 'shut']), O('numgao', show=1, s=0),
  O('quan', to=[-1.30, .62], dur=.001, lui=1, s=0, act='donho', turn=1.15, face=['happy', 'smile']), O('quan', to=[-.42, .40], dur=.75, lui=1, s=.55), O('queenie', to=[1.85, .10], dur=.001, lui=1, s=0, act='cuido', turn=-.80, face=['happy', 'smile']), O('queenie', to=[.50, .06], dur=.75, lui=1, s=.95), O('quy', to=[1.75, .85], dur=.001, lui=1, s=0, act='donho', turn=-1.25, face=['happy', 'smile']), O('quy', to=[.44, .60], dur=.75, lui=1, s=1.35), O('lang', s=1.5, face=['wow', 'o']), O('lang', s=3.2, face=['happy', 'smile']))
# 34 · 5 giây · lang: I have rice! I have friends! I have a plan!  (Start softly, look up at your friends, then burst with joy.)
#   Hình: Lang Liêu ngẩng mặt lên nhìn ba bạn, ánh mắt dừng lại ở chồng lá xanh.
B(34, [[.02, 1.0, 3.75, .02, .60, .25, 31], [.02, 1.02, 3.55, .02, .68, .25, 32]],
  O('quy', to=[.98, .62], dur=.001, lui=1, s=0, act='sit', turn=-.9, face=['happy', 'smile']), O('quan', to=[-.62, .46], dur=.001, lui=1, s=0, act='kneel', turn=.85, face=['happy', 'smile']), O('queenie', to=[.58, .40], dur=.001, lui=1, s=0, act='kneel', turn=-.85, face=['happy', 'smile']), O('laxep', to=[-.55, 1.10], dur=.001, lui=1, s=0), O('lang', act='nguangang', s=0, turn=0, face=['happy', 'smile']), O('lang', chu=ch(4), look=-.4, face=['happy', 'grin']), O('lang', chu=ch(6), look=.4), O('lang', chu=ch(7), look=0, act='idle', face=['wow', 'a']), O('gheoi', to=[-1.7, -.6], dur=.001, lui=1, chu=ch(7)), O('numgao', show=0, chu=ch(7)), O('lang', act='cheer', chu=ch(10), face=['happy', 'grin']), *[O(w, act='cheer', het=0, face=['happy', 'grin']) for w in ('quan', 'queenie', 'quy')], pre=.35, post=.75)
# 35 · 3 giây · KHÔNG LỜI
#   Hình: Quân ôm chồng lá sạch, cúi xuống ăn vụng một hạt đậu chín. Cả chồng lá tuột khỏi tay, xòe tung trên nền đất.
#   Tiếng: Một tiếng nhóp nhép bé xíu, tiếp theo là cả tràng lá rơi phành phạch.
B(35, [[1.60, .80, 3.75, 1.62, .46, .80, 30], [1.62, .74, 3.55, 1.62, .38, .90, 30]],
  O('laxep', show=0, s=0), O('lang', to=[-.60, .30], dur=.001, lui=1, s=0, act='cuctay', turn=.15, face=['happy', 'smile']), O('thunggao', to=[-.55, .80], dur=.001, lui=1, s=0), O('queenie', to=[-1.45, .40], dur=.001, lui=1, s=0, act='idle', turn=.7), O('quy', to=[-1.70, .95], dur=.001, lui=1, s=0), O('dauthit', to=[2.02, 1.02], dur=.001, lui=1, s=0), O('hush', to=[2.9, -.3], dur=.001, lui=1, s=0),
  O('quan', to=[1.45, .86], dur=.001, lui=1, s=0, act='omla', turn=.55, face=['side', 'smile']), O('chongla', show=1, s=0), O('quan', s=.45, act='andau', turn=1.05, face=['side', 'grin']), O('quan', s=1.0, face=['happy', 'cat']), O('chongla', show=0, s=1.62), O('latung', show=1, act='roi', s=1.62, to=[1.62, 1.10], dur=.001, lui=1), O('quan', act='shock', s=1.75, turn=.25, face=['wow', 'cat']))
# 36 · 3 giây · lang: Quan, do you have the leaves?  (Call over your shoulder, unaware of the mishap.)
#   Hình: Lang Liêu đứng bên thùng gạo, lưng vẫn quay về phía Quân.
B(36, [[-.65, .98, 3.45, .10, .66, .55, 32], [-.60, .96, 3.25, .12, .66, .55, 32]],
  O('lang', to=[-.38, .72], dur=.001, lui=1, s=0, act='cuctay', turn=-.70, face=['happy', 'o']), O('thunggao', to=[-.78, 1.12], dur=.001, lui=1, s=0), O('quan', to=[1.32, .62], dur=.001, lui=1, s=0, act='nhatla', turn=.35, face=['wow', 'cat']), O('latung', to=[1.45, .98], act='nam', dur=.001, lui=1, s=0), O('dauthit', to=[2.4, .8], dur=.001, lui=1, s=0), O('quan', act='shock', chu=ch(4), turn=-.6), O('quan', act='nhatla', het=-.1, turn=.35), O('queenie', to=[-2.6, .3], dur=.001, lui=1, s=0), O('quy', to=[-2.8, .6], dur=.001, lui=1, s=0), pre=.25, post=.5)
# 37 · 3 giây · quan: Yes, I do! They're big and green!  (Answer a little too brightly and hurry away.)
#   Hình: Quân ôm chồng lá chạy ngược ra sân rửa lại.
B(37, [[1.42, .90, 3.35, 1.40, .62, .75, 30], [1.70, .92, 3.75, 1.85, .60, .75, 32]],
  O('latung', show=0, s=0), O('chongla', show=1, s=0), O('quan', to=[1.38, .86], dur=.001, lui=1, s=0, act='omla', turn=-.35, face=['wow', 'grin']), O('quan', chu=ch(4), turn=.05, face=['happy', 'a']), O('quan', het=-.55, act='omla', to=[4.4, .72], dur=1.5, lui=1, turn=1.45, face=['wow', 'grin']), O('chongla', show=1, het=0), pre=.2, post=.85)
# 38 · 3 giây · queenie: One more leaf here. Now pull!  (Study the loose corner, then give a bright, clear cue.)
#   Hình: Queenie chỉ vào hai dải lạt đặt chéo dưới gói bánh có một góc lá còn hở.
B(38, [[.34, 1.02, 3.45, .12, .50, .75, 31], [.28, 1.0, 3.30, .10, .50, .75, 31]],
  O('chongla', show=0, s=0), O('thunggao', to=[-1.25, .45], dur=.001, lui=1, s=0), O('quan', to=[5, .7], dur=.001, lui=1, s=0), O('goibanh', show=1, s=0, to=[-.06, 1.02], dur=.001, lui=1), O('laxep', to=[-1.35, 1.0], dur=.001, lui=1, s=0), O('laduoi', show=1, s=0, to=[-.06, 1.02], dur=.001, lui=1), O('banhbe', show=1, s=0, to=[.58, 1.22], dur=.001, lui=1), O('dauthit', to=[1.25, .95], dur=.001, lui=1, s=0), O('lang', to=[-.10, .46], dur=.001, lui=1, s=0, act='kneel', turn=.05, face=['open', 'smile']), O('queenie', to=[.62, .66], dur=.001, lui=1, s=0, act='quychi', turn=-.95, face=['open', 'o']), O('queenie', chu=ch(5), act='quygio', turn=-.65, face=['happy', 'a']), O('goibanh', act='cam', het=-.15), O('lang', act='keolat', het=-.15), pre=.3, post=.25)
# 39 · 3 giây · KHÔNG LỜI
#   Hình: Lang Liêu kéo hai đầu lạt đã luồn sẵn, gói bánh vuông gọn lại. Bên cạnh là một chiếc bánh chưng nhỏ cũng buộc lạt như thế.
#   Tiếng: Lạt trượt soàn soạt rồi siết gọn, lá ướt còn nhỏ nước tí tách.
B(39, [[.28, 1.0, 3.30, .10, .50, .75, 31], [.24, .98, 3.00, .20, .46, .85, 31]],
  O('goibanh', act='keo', s=.05), O('lang', act='keolat', s=0, face=['happy', 'grin']), dict(fx='spark', p=[-.06, .30, 1.05], s=.75, n=12), O('queenie', act='clap', s=.8, face=['happy', 'grin']), O('lang', act='kneel', s=1.85, turn=.45, face=['happy', 'smile']), O('queenie', act='quychi', s=1.9, turn=-.2, face=['happy', 'smile']), O('banhbe', s=2.0, grow=[1, 1.12], dur=.2), O('banhbe', s=2.25, grow=[1.12, 1], dur=.2))
# 40 · 3 giây · KHÔNG LỜI
#   Hình: Lang Liêu giã xôi bên chiếc cối, phía sau là nồi bánh đang sôi. Qua ba nhịp chày, khối xôi trắng nhòa thành chiếc bánh giầy tròn mịn.
#   Tiếng: Nước sôi lục bục dưới ba tiếng chày thình, thình, thình.
B(40, [[.85, 1.02, 3.85, .72, .66, .15, 32], [.70, .98, 3.55, .60, .62, .20, 32]],
  O('goibanh', show=0, s=0), O('banhbe', show=0, s=0), O('laduoi', show=0, s=0), O('dauthit', show=0, s=0), O('coi', show=1, s=0), O('chaygia', show=1, s=0), O('noi', show=1, s=0), O('lang', to=[.12, .30], dur=.001, lui=1, s=0, act='gianhip', speed=1.5, turn=.08), O('queenie', to=[-.85, .42], dur=.001, lui=1, s=0, act='idle', turn=.8, face=['happy', 'smile']), O('quy', to=[3.9, .9], dur=.001, lui=1, s=0), *[dict(shake=.22, s=x) for x in (.5, 1.167, 1.833)], *[dict(fx='smoke', p=[.12, .34, .66], s=x, n=3) for x in (.5, 1.167)],
  O('banhtron', show=1, s=2.06, to=[.12, .84], y=.0, dur=.001, lui=1), O('banhtron', s=2.06, grow=[1.35, 1.5], dur=.5), O('laduoi', show=1, s=2.06, to=[.12, .84], dur=.001, lui=1), O('coi', show=0, s=2.06), O('chaygia', show=0, s=2.06), O('lang', act='quydo', s=2.06, to=[.12, .36], dur=.001, lui=1, face=['happy', 'smile'], turn=0),
  cuts=[C([[.12, 1.0, 2.95, .12, .50, .60, 29], [.12, .98, 2.80, .12, .49, .60, 29]], s=2.06, o='lang')])
# 41 · 4 giây · KHÔNG LỜI
#   Hình: Quy ngồi tận ngoài cửa canh nồi từ xa, đầu gật theo tiếng chày. Chày ngừng, đầu Quy vẫn gật thêm hai cái rồi rụt vào mai.
#   Tiếng: Tiếng chày dứt, hai tiếng cộc nhỏ lọt vào khoảng trống rồi một tiếng ngáy.
B(41, [[2.65, .72, 4.05, 1.75, .56, .55, 32], [2.70, .60, 3.60, 2.30, .42, .75, 31]],
  O('banhtron', show=0, s=0), O('laduoi', show=0, s=0), O('coi', show=1, s=0, to=[.12, .62], dur=.001, lui=1), O('chaygia', show=1, s=0), O('lang', to=[.12, .30], dur=.001, lui=1, s=0, act='gianhip', speed=1.5, turn=.25), O('lang', act='vuotmat', s=2.02, turn=.5, face=['happy', 'smile']), O('chaygia', show=0, s=2.02), O('quy', to=[2.42, 1.12], dur=.001, lui=1, s=0, act='gatnhip', turn=-.10, look=0), O('queenie', to=[-1.6, .3], dur=.001, lui=1, s=0), O('hush', to=[2.95, .55], y=.40, dur=.001, lui=1, s=0, act='idle', turn=-.3, face=['shut', 'smile']), O('noi', to=[1.72, -.62], dur=.001, lui=1, s=0), O('quy', s=3.5, grow=[1, 1.03], dur=.25), O('gio', level=1.35, dur=1.6, s=2.4))
# 42 · 4 giây · KHÔNG LỜI
#   Hình: Nắng sớm trải qua chỗ ba bạn ngủ tựa vào nhau ngoài cửa. Lang Liêu bê mâm bánh phủ lá đi qua, chiếc bánh chưng nhỏ nằm riêng bên mép mâm.
#   Tiếng: Gà gáy ngoài ngõ, tiếng trống từ kinh thành vọng tới giữa tiếng chân trên đất.
B(42, [[1.55, 1.15, 5.0, 1.50, .62, .4, 32], [2.15, 1.0, 4.45, 2.05, .62, .5, 32]],
  O('gio', level=2, dur=1.7, s=0), O('coi', show=0, s=0), O('quan', to=[1.18, .36], dur=.001, lui=1, s=0, act='tuavai', turn=.10), O('queenie', to=[1.66, .30], dur=.001, lui=1, s=0, act='tuavaiP', turn=0), O('quy', to=[2.12, .40], dur=.001, lui=1, s=0, act='tuavaiP', turn=-.10), O('hush', to=[1.42, -.25], y=.62, dur=.001, lui=1, s=0, act='idle', face=['shut', 'smile']), O('noi', show=0, s=0), O('noinguoi', show=1, s=0), O('lang', to=[-.55, .95], dur=.001, lui=1, s=0, act='bemam', turn=1.1, face=['happy', 'smile']), O('mamphu', show=1, s=0), O('lang', act='dimam', to=[3.05, 1.18], dur=3.4, s=.35, lui=1, turn=1.15), O('lang', s=1.9, look=-.5, face=['soft', 'smile']), O('lang', s=3.0, look=0, face=['happy', 'smile']))

# ------------------------------------------------------------------ 6. Điều con không có
# Hush nuốt mất chữ don't khiến vua tưởng con có vàng, ba bạn giúp Lang Liêu nói trọn lời thật và dâng lên cha hai chiếc bánh.
# Nhạc: Court đón mâm bánh vào điện, Contest dồn lên khi vua đòi xem vàng rồi tắt tuyệt đối. Sau tiếng hô DON'T, Peak trở lại cùng hình ảnh trời đất, Dawn lắng thật êm dưới đôi tay cha con.
# Nối sang cảnh sau: Vòng sáng trên lạt chiếc bánh chưng nhỏ trong tay Quân nhòa thành một vòng nước ở bến sông.
TRU = ['quan', 'queenie', 'quy', 'hush', 'chuI', 'chuDont', 'chuHaveA', 'chuGold', 'lo']
CHU = dict(chuI=-.96, chuDont=-.36, chuHaveA=.56, chuGold=1.44)          # chỗ đứng của từng chữ trên hàng chữ
canh('dien', 'happy', dict(king=dict(p=[1.95, -1.85], r=-.5, scale=1.08), prince1=dict(p=[-.42, -.50], r=.35), prince2=dict(p=[-1.95, -.45], r=.4), ruong=dict(p=[.02, -.05], r=.1, scale=.92), khay=dict(p=[-1.62, .02], r=.15), ca=dict(p=[-1.62, .02], r=.15, y=.30), lang=dict(m='langlieu', p=[-3.7, .66], r=1.45, act='dimam'), mamphu=dict(p=[0, 0], act='lang'), mammot=dict(p=[0, 0], act='lang', hide=1), mammo=dict(p=[0, 0], act='lang', hide=1), miengto=dict(p=[0, 0], act='king', hide=1), mamhai=dict(p=[1.95, .05], y=.33, act='dat', hide=1), mammoD=dict(m='mammo', p=[1.95, .05], y=.33, act='dat', hide=1), tronvom=dict(m='trontroi', p=[0, .70], y=1.75, hide=1), vuongnen=dict(m='vuongdat', p=[0, 1.42], y=1.0, scale=1.49, hide=1), vongsang=dict(p=[-1.52, 1.75], y=.40, hide=1), banle=dict(m='ghe', p=[-9, 0], scale=1.5, hide=1),
     quan=dict(p=[-4.5, .95], r=1.4), queenie=dict(p=[-5.0, .62], r=1.4), quy=dict(p=[-5.4, 1.10], r=1.4), hush=dict(p=[-5.8, .75], y=.52, r=1.3, scale=.85, act='idle'), lamo=dict(p=[1.02, 1.12], y=.60, act='roi', hide=1, scale=.62), chuI=dict(p=[CHU['chuI'], 1.25], y=1.62, hide=1, act='yen', scale=1.2), chuDont=dict(p=[CHU['chuDont'], 1.25], y=1.62, hide=1, act='yen', scale=1.2), chuHaveA=dict(p=[CHU['chuHaveA'], 1.25], y=1.62, hide=1, act='yen', scale=1.2), chuGold=dict(p=[CHU['chuGold'], 1.25], y=1.62, hide=1, act='yen', scale=1.2), lo=dict(p=[CHU['chuDont'], 1.25], y=1.62, hide=1, scale=1.2),
     banhnho=dict(p=[0, 0], act='lang', hide=1), banhsang=dict(p=[0, 0], act='quan', hide=1)), noi='cat')
# 43 · 4 giây · KHÔNG LỜI
#   Hình: Lang Liêu bê mâm bánh phủ lá đi qua rương vàng và con cá lớn của hai anh. Ba bạn nhỏ đi sát sau chàng, Hush mệt mỏi trôi ngang tầm vai Quy.
#   Tiếng: Tiếng chân vang trên nền điện, tiếng trống dứt khi Lang Liêu dừng trước cha.
B(43, [[-2.75, 1.02, 4.55, -2.65, .66, .45, 32], [.10, 1.10, 5.0, .10, .72, .20, 33]],
  O('lang', act='dimam', to=[.80, .46], dur=3.3, s=0, lui=1, turn=1.40, face=['open', 'smile']), O('lang', act='bemam', s=3.3, turn=.95), O('quan', act='walk', to=[-.35, 1.02], dur=3.4, s=0, turn=1.1), O('queenie', act='walk', to=[-.95, .80], dur=3.5, s=0, turn=1.1), O('quy', act='walk', to=[-1.35, 1.25], dur=3.5, s=0, turn=1.1), O('hush', to=[-1.95, .90], y=.52, dur=3.6, s=0, lui=1, turn=1.1, face=['half', 'wavy']), O('prince2', s=1.0, turn=.1, face=['open', 'smile']), O('prince2', s=1.8, turn=.9, face=['happy', 'smile']), O('prince1', s=1.6, turn=-.4, face=['open', 'smile']), O('prince1', s=2.6, turn=.75, face=['happy', 'smile']))
# 44 · 4 giây · king: And you, my son? Do you have gold?  (Look at the covered tray and ask with fond curiosity.)
#   Hình: Vua bước xuống đón con út bên chiếc rương vàng của người anh.
B(44, [[.55, 1.12, 4.25, 1.55, .92, -.6, 32], [.50, 1.08, 4.05, 1.18, .84, .1, 32]],
  O('king', act='walk', to=[1.74, .24], dur=1.7, s=.05, turn=-.75, then='idle', face=['happy', 'smile']), O('king', chu=ch(5), act='give', turn=-.80, face=['open', 'smile']), O('lang', act='bemam', s=0, turn=.85), O('king', het=0, act='idle', face=['happy', 'smile']), pre=.3, post=.4)
# 45 · 2 giây · KHÔNG LỜI
#   Hình: Lang Liêu lấy hơi thưa cha, dòng chữ I don't have gold. hiện lên ngang mâm bánh. Hush ngước nhìn dòng chữ.
#   Tiếng: Một hơi hít vào, bụng Hush réo thành hai tiếng ngắn.
HANGCHU = [.30, 1.05, 5.15, .26, 1.03, .6, 33]
DOCCHU = [[.24, 1.06, 5.65, .24, 1.03, .6, 33]] * 2          # khổ dọc: giữ trọn hàng chữ trong khung, không lia theo người nói
B(45, [[.30, 1.05, 5.35, .28, 1.02, .6, 33], HANGCHU],
  O('lang', act='bemam', s=0, turn=.55, face=['open', 'o']), O('quan', to=[-1.20, .50], dur=.001, lui=1, s=0, turn=1.0), O('queenie', to=[-2.12, .48], dur=.001, lui=1, s=0, turn=1.0), O('quy', to=[-1.70, 1.02], dur=.001, lui=1, s=0, turn=.9), O('hush', to=[-.72, 1.15], y=.50, dur=.001, lui=1, s=0, turn=.6, face=['half', 'wavy']),
  *[O(w, show=1, pop=1, s=.25 + i * .22) for i, w in enumerate(('chuI', 'chuDont', 'chuHaveA', 'chuGold'))], O('chuDont', act='nhay', s=1.1), O('hush', s=.9, turn=.35, face=['wow', 'o'], to=[-.70, 1.15], y=.62, dur=.4, lui=1), O('hush', s=1.3, grow=[.85, .95], dur=.15, face=['wow', 'tongue']), O('hush', s=1.5, grow=[.95, .86], dur=.15), O('hush', s=1.7, grow=[.86, .96], dur=.15), camd=DOCCHU)
# 46 · 3 giây · lang: I ... have gold.  (Lose a beat, then sound startled by your own words.)
#   Hình: Hush đớp mất chữ don't giữa câu, để lại dòng I ___ have gold.
B(46, [HANGCHU, [.30, 1.05, 4.95, .26, 1.03, .6, 33]],
  O('chuI', act='nhay', chu=ch(1)), O('hush', act='fly', to=[-.72, 1.42], y=1.30, dur=.32, s=.10, lui=1, turn=.5, face=['wow', 'a']), O('chuDont', to=[-.62, 1.42], y=1.50, dur=.20, s=.44, lui=1), O('chuDont', grow=[1.2, .2], dur=.20, s=.44), O('chuDont', show=0, s=.65), O('hush', s=.64, grow=[.96, 1.30], dur=.2, face=['happy', 'cat']), O('lo', show=1, pop=1, s=.75), O('chuI', act='yen', s=1.0), O('hush', to=[-.78, 1.30], y=.78, dur=.6, s=1.0, lui=1, turn=.25, act='idle', face=['happy', 'cat']), O('lang', s=.2, face=['open', 'o']), O('lang', s=.75, face=['wow', 'o']), O('chuHaveA', act='nhay', chu=ch(3)), O('chuGold', act='nhay', chu=ch(4)), O('lang', het=.05, face=['wow', 'wavy']), O('chuHaveA', act='yen', het=.1), O('chuGold', act='yen', het=.1), O('quan', act='shock', het=.1), O('queenie', act='shock', het=.1), pre=.15, post=.35, camd=DOCCHU)
# 47 · 2.5 giây · king: You do? Let me see!  (Brighten in surprise and reach forward eagerly.)
#   Hình: Vua vui mừng với tay về phía mâm bánh còn phủ kín lá.
B(47, [[.92, 1.02, 3.75, 1.28, .86, .3, 31], [1.00, 1.0, 3.40, 1.26, .84, .3, 31]],
  *[O(w, show=0, s=0) for w in ('chuI', 'chuHaveA', 'chuGold', 'lo')], O('king', act='shock', s=0, turn=-.55, face=['wow', 'o']), O('king', chu=ch(3), act='quaylay', to=[1.66, .30], dur=.5, lui=1, turn=-.85, face=['happy', 'a']), O('lang', act='bemam', s=0, turn=.55, face=['wow', 'wavy']), O('hush', to=[-2.6, 1.2], dur=.001, lui=1, s=0), pre=.15, post=.45)
# 48 · 4 giây · KHÔNG LỜI
#   Hình: Một chiếc lá trượt khỏi mâm rồi đứng im giữa không trung, cả gian điện mất màu. Tay vua dừng ngay trước tay con, dòng I ___ have gold. nằm rõ giữa màn hình.
#   Tiếng: Tiếng lá và nhạc cùng tắt giữa chừng, sau đó im lặng tuyệt đối.
B(48, [[1.00, .92, 3.20, 1.14, .68, .4, 30], [1.02, .90, 3.05, 1.14, .66, .4, 30]],
  O('lamo', show=1, act='roi', s=.15), dict(xam=1, tai=[1.1, .5, .9], dur=1.3, s=.72), dict(dung=1, tru=TRU, s=.72), O('hush', to=[2.05, 1.55], y=.60, dur=.001, lui=1, s=1.62, turn=-.35, face=['wow', 'cat']), O('hush', scale=1.35, s=1.62), O('quan', to=[-1.55, 1.75], dur=.001, lui=1, s=1.62, act='idle', turn=.7, face=['wow', 'o']), O('queenie', to=[-.90, 1.95], dur=.001, lui=1, s=1.62, act='idle', turn=.7, face=['wow', 'o']), O('quy', to=[-.30, 1.80], dur=.001, lui=1, s=1.62, act='idle', turn=.8, face=['wow', 'wavy']),
  *[O(w, show=1, pop=1, s=1.95 + i * .16) for i, w in enumerate(('chuI', 'lo', 'chuHaveA', 'chuGold'))], O('quan', act='shock', s=2.6), O('queenie', s=2.9, look=.3),
  cuts=[C([[.34, 1.08, 5.75, .30, 1.0, .6, 33], [.32, 1.08, 5.55, .28, 1.0, .6, 33]], s=1.62)])
# 49 · 3 giây · queenie: Wait! He doesn't have gold!  (Study the gap, then whisper with sudden urgency.)
#   Hình: Queenie nhìn từ rương vàng của người anh sang khoảng trống trước chữ have.
B(49, [[-.02, 1.0, 5.55, .0, 1.0, 1.25, 33], [-.02, 1.0, 5.35, .0, 1.0, 1.25, 33]],
  O('queenie', to=[-.72, 2.0], dur=.001, lui=1, s=0, act='idle', turn=2.6, face=['open', 'o']), O('queenie', s=.35, turn=.55, face=['wow', 'o']), O('queenie', chu=ch(2), act='point', turn=.25, face=['wow', 'a']), O('queenie', chu=ch(4), act='shrug', turn=.05), O('quan', to=[-1.45, 1.80], dur=.001, lui=1, s=0, act='idle', turn=.75, face=['wow', 'o']), O('quy', to=[.80, 1.86], dur=.001, lui=1, s=0, act='idle', turn=-.7, face=['wow', 'o']), pre=.55, post=.2, camd=[[.12, 1.08, 5.60, .12, 1.0, 1.25, 34]] * 2)
# 50 · 2 giây · quy: Look! Hush has the...  (Spot the letters and rush ahead until Quan cuts in.)
#   Hình: Quy chỉ vào những nét chữ cuộn lại trong bụng Hush.
B(50, [[1.10, .86, 4.55, 1.22, .66, 1.6, 30], [1.13, .84, 4.40, 1.25, .66, 1.6, 30]],
  O('quy', to=[.66, 1.92], dur=.001, lui=1, s=0, act='point', turn=.75, face=['wow', 'a']), O('hush', to=[1.74, 1.62], y=.42, dur=.001, lui=1, s=0, turn=-.45, face=['wow', 'wavy']), O('hush', scale=1.40, s=0), O('chuDont', show=1, act='yen', to=[1.60, 2.18], y=.50, dur=.001, lui=1, s=0), O('chuDont', scale=.62, s=0), O('chuDont', act='nhay', s=.3), O('hush', grow=[1.40, 1.50], dur=.25, s=.8), O('hush', grow=[1.50, 1.40], dur=.25, s=1.2), pre=.15, post=.05, camd=[[1.20, .86, 4.85, 1.20, .66, 1.6, 31]] * 2)
# 51 · 3 giây · quan: Quick! What's the missing word?  (Cut in and call straight to the viewer.)
#   Hình: Quân bước lên trước hai bạn, nhìn thẳng vào người xem.
HOI = [.24, 1.12, 6.25, .24, .98, 1.0, 32]          # khung hình câu hỏi: dòng chữ trên cao, ba bạn bên dưới, giữ nguyên tới lúc hô
B(51, [[.24, 1.10, 6.45, .24, .96, 1.0, 32], HOI],
  O('chuDont', show=0, s=0), O('hush', to=[2.35, 1.45], y=.35, dur=.001, lui=1, s=0, turn=-.5, face=['shut', 'cat']), O('queenie', to=[-.62, 2.05], dur=.001, lui=1, s=0, act='idle', turn=.15, face=['open', 'smile']), O('quy', to=[1.10, 2.10], dur=.001, lui=1, s=0, act='idle', turn=-.15, face=['open', 'smile']), O('quan', to=[.12, 1.95], dur=.001, lui=1, s=0, act='idle', turn=0, look=0, face=['wow', 'o']), O('quan', to=[.22, 2.38], dur=.45, lui=1, s=.02), O('quan', act='wave', chu=ch(1), face=['open', 'a']), O('quan', act='point', chu=ch(2), turn=0), O('lo', pop=1, chu=ch(4)), pre=.1, post=.25)
# 52 · 3 giây · KHÔNG LỜI
#   Hình: Giữ nguyên dòng I ___ have gold. trên nền điện xám đứng im. Ba bạn chờ người xem, đến cuối nhịp mới cùng giơ hai tay lấy đà.
#   Tiếng: Im lặng trọn ba giây, không nhạc, không tiếng đếm.
B(52, [HOI, HOI],
  *[O(w, act='layhoi', s=0, turn=t, face=['open', 'smile'], look=0) for w, t in (('quan', 0), ('queenie', .12), ('quy', -.12))], O('lo', pop=1, s=.9), O('lo', pop=1, s=1.8), O('hush', s=1.2, face=['side', 'cat']), *[O(w, act='haitayhung', s=2.35, face=['happy', 'grin']) for w in ('quan', 'queenie', 'quy')])
# 53 · 1.5 giây · quan: DON'T!  (Shout with Queenie and Quy in one strong voice.)
#   Hình: Theo tiếng hô của cả ba, chữ don't bật khỏi miệng Hush vào đúng khoảng trống.
B(53, [HOI, [.24, 1.12, 5.95, .24, 1.0, 1.0, 32]],
  *[O(w, act='cheer', s=0, face=['happy', 'a']) for w in ('quan', 'queenie', 'quy')], O('hush', act='shock', s=.08, face=['wow', 'a'], y=.62, to=[2.15, 1.45], dur=.15, lui=1), dict(shake=.8, s=.12), O('chuDont', show=1, s=.12, act='nhay', to=[2.05, 1.75], y=.80, dur=.001, lui=1), O('chuDont', to=[CHU['chuDont'], 1.27], y=1.62, dur=.42, lui=1, s=.15), O('chuDont', s=.15, grow=[.4, 1.24], dur=.42), O('lo', show=0, s=.5), O('hush', s=.2, grow=[1.40, .95], dur=.4), dict(fx='spark', p=[CHU['chuDont'], 1.62, 1.4], s=.56, n=46, song=1), dict(shake=.5, s=.56), pre=.08, post=.5)
# 54 · 3 giây · KHÔNG LỜI
#   Hình: Màu xanh từ chiếc lá đang rơi lan khắp gian điện. Hush xẹp xuống, nép bên chiếc mai của Quy.
#   Tiếng: Một tiếng trống đồng vang sâu, tiếng lá rơi và hơi thở trở lại cùng lúc.
B(54, [[.90, .92, 3.60, 1.05, .74, .5, 31], [.55, 1.05, 5.30, .45, .96, .6, 33]],
  *[O(w, show=0, s=0) for w in CHU], O('quan', to=[-1.55, 1.10], dur=.001, lui=1, s=0, act='cheer', turn=.7), O('queenie', to=[-2.05, .85], dur=.001, lui=1, s=0, act='cheer', turn=.8), O('quy', to=[-1.15, 1.55], dur=.001, lui=1, s=0, act='idle', turn=.6, face=['happy', 'smile']), O('hush', to=[-.55, 1.55], y=.75, dur=.001, lui=1, s=0, act='scared', turn=-.6, face=['sad', 'wavy']), O('hush', scale=.95, s=0),
  dict(xam=0, tai=[1.1, .42, .95], dur=1.9, s=.25, giu=TRU), dict(dung=0, s=.55), dict(fx='spark', p=[1.1, .5, 1.0], s=.3, n=14, song=1), O('hush', to=[-.80, 1.42], y=.02, dur=1.1, lui=1, s=.9), O('hush', grow=[.95, .72], dur=1.0, s=.9), O('hush', s=2.0, act='idle', face=['shut', 'tiny'], turn=.5), O('king', act='idle', s=.7, face=['open', 'o'], to=[1.66, .26], dur=.4, lui=1), O('lang', act='bemam', s=.6, face=['open', 'smile'], turn=.75), O('lamo', show=0, s=2.95), O('quy', s=2.0, look=.5, face=['soft', 'smile']))
# 55 · 3 giây · lang: I don't have gold.  (Meet your father's eyes and stress DON'T clearly.)
#   Hình: Lang Liêu đứng thẳng trước cha, dòng I don't have gold. sáng rõ rồi tan đi.
B(55, [[.24, 1.06, 5.55, .24, 1.03, .6, 33], [.24, 1.06, 5.35, .24, 1.03, .6, 33]],
  O('lang', act='bemam', s=0, turn=.55, face=['open', 'smile']), O('king', s=0, act='idle', turn=-.75, face=['open', 'o']), O('lamo', show=0, s=0), *[O(w, show=1, pop=1, s=0, act='yen') for w in CHU], O('chuI', act='nhay', chu=ch(1)), O('chuDont', act='nhay', chu=ch(2)), O('chuDont', pop=1, chu=ch(2)), O('chuHaveA', act='nhay', chu=ch(3)), O('chuGold', act='nhay', chu=ch(4)), dict(fx='spark', p=[.25, 1.62, 1.4], het=.35, n=40), *[O(w, y=2.7, dur=.6, het=.35) for w in CHU], *[O(w, show=0, het=.95) for w in CHU], pre=.35, post=1.0, camd=DOCCHU)
# 56 · 3.5 giây · lang: Father, I have two small cakes.  (Lift the tray, steady at first, then quietly proud.)
#   Hình: Lang Liêu nâng cao mâm bánh vừa lộ ra dưới chiếc lá cuối cùng.
B(56, [[1.38, 1.02, 3.55, 1.12, .82, .45, 31], [1.30, 1.0, 3.35, 1.10, .84, .45, 31]],
  O('mamphu', show=0, s=0), O('mammot', show=1, s=0), O('king', to=[1.80, .10], dur=.001, lui=1, s=0, act='idle', turn=-.85, face=['open', 'smile']), O('lang', act='bemam', s=0, turn=.42, face=['open', 'smile']), O('mammot', show=0, chu=ch(4)), O('mammo', show=1, chu=ch(4)), O('lamo', show=1, act='roi', chu=ch(4), to=[1.05, .95], dur=.001, lui=1), dict(fx='spark', p=[.98, .72, .95], chu=ch(4), n=16), O('lang', act='nangmam', chu=ch(4), face=['happy', 'smile']), O('king', s=1.8, face=['wow', 'smile']), O('lamo', show=0, het=.6), pre=.35, post=.6)
# 57 · 5 giây · KHÔNG LỜI
#   Hình: Nhìn từ dưới lên, bánh giầy trắng nằm giữa vòm điện cao, bánh chưng xanh vừa khít những ô vuông trên nền. Trong thoáng chốc, sau lưng Lang Liêu lại là trời rộng và đồng lúa trong mơ.
#   Tiếng: Tiếng gió trên đỉnh núi và tiếng lúa xào xạc trở về dưới một hồi trống dài.
B(57, [[0, .35, 2.65, 0, 1.55, .6, 58], [0, .32, 2.60, 0, 2.10, .6, 66]],
  O('mammo', show=1, s=0), O('lang', to=[0, .25], dur=.001, lui=1, s=0, act='bemam', turn=0, look=0, face=['happy', 'smile']), O('king', to=[3.2, -.6], dur=.001, lui=1, s=0), O('ruong', to=[-2.9, -.8], dur=.001, lui=1, s=0), O('prince1', to=[-3.3, -.9], dur=.001, lui=1, s=0),
  *[O(w, show=0, s=0) for w in ('quan', 'queenie', 'quy', 'hush', 'khay', 'ca')], O('tronvom', show=1, s=.10), O('tronvom', y=4.55, to=[0, .15], dur=1.15, lui=1, s=.10), O('tronvom', grow=[.5, 5.2], dur=1.15, s=.10), O('tronvom', show=0, s=1.62), O('vuongnen', show=1, s=1.62), O('vuongnen', y=.0, dur=.75, s=1.70), dict(fx='dust', p=[0, .05, 1.42], s=2.40, n=8), O('vuongnen', show=0, s=3.02), O('mo', level=1, dur=.45, s=3.02), O('mo', level=0, dur=.4, s=4.6),
  *[O(w, show=0, s=1.62) for w in ('king', 'prince1', 'prince2', 'ruong', 'khay', 'ca', 'quan', 'queenie', 'quy', 'hush')],
  cuts=[C([[0, 4.3, 2.05, 0, .1, .98, 34], [0, 4.0, 2.00, 0, .1, 1.02, 34]], s=1.62), C([[0, 1.30, 3.90, 0, .90, .2, 34], [0, 1.45, 4.70, 0, 1.05, .2, 36]], s=3.02)])
# 58 · 4 giây · lang: This one's the sky. This one's the earth.  (Look up for sky, pause, then soften your voice for earth.)
#   Hình: Lang Liêu đưa mâm bánh lại gần để cha nhìn rõ cả hai chiếc.
B(58, [[1.28, 1.05, 3.60, 1.12, .80, .4, 31], [1.24, 1.02, 3.30, 1.12, .78, .4, 31]],
  *[O(w, show=1, s=0) for w in ('king', 'prince1', 'prince2', 'ruong', 'khay', 'ca', 'quan', 'queenie', 'quy', 'hush')], O('ruong', to=[.02, -.05], dur=.001, lui=1, s=0), O('king', to=[1.72, .22], dur=.001, lui=1, s=0, act='khomlung', turn=-.80, face=['open', 'smile']), O('lang', to=[.72, .46], dur=.001, lui=1, s=0, act='bemam', turn=.60, face=['happy', 'smile']), O('lang', chu=ch(4), look=0, act='nangmam', face=['wow', 'smile']), O('lang', chu=ch(6), act='bemam', to=[.86, .44], dur=.4, lui=1, face=['happy', 'smile']), O('king', chu=ch(8), face=['happy', 'smile']), pre=.3, post=.3)
# 59 · 3 giây · KHÔNG LỜI
#   Hình: Vua ăn một miếng bánh chưng. Ông nhìn thật lâu phần nhân đậu vàng giữa lớp nếp trắng.
#   Tiếng: Một tiếng nhai khẽ, tiếng trống lùi xa rồi tắt.
B(59, [[1.22, 1.02, 3.05, 1.55, .84, .35, 29], [1.30, 1.0, 2.60, 1.58, .84, .35, 28]],
  O('king', to=[1.66, .30], dur=.001, lui=1, s=0, act='anbanh', turn=-.22, face=['happy', 'cat']), O('miengto', show=1, s=0), O('king', s=1.35, face=['open', 'smile'], look=0), O('king', s=2.3, face=['happy', 'smile']), O('lang', to=[.78, .30], dur=.001, lui=1, s=0, act='bemam', turn=.8, face=['open', 'smile']))
# 60 · 6 giây · KHÔNG LỜI
#   Hình: Lang Liêu ngửa đôi bàn tay dưới mâm, đúng như lúc chỉ có nhúm gạo trong bếp. Đôi tay cha từ từ luồn xuống đón cả mâm lẫn tay con.
#   Tiếng: Mâm khẽ chạm vào tay vua, sau đó chỉ còn tiếng thở rất gần của hai cha con.
B(60, [[.62, .98, 3.18, .62, .55, .60, 28], [.86, 1.02, 3.50, .92, .72, .60, 31]],
  O('miengto', show=0, s=0),
  O('ruong', to=[-.55, -.35], dur=.001, lui=1, s=0), O('prince1', to=[-1.1, -.75], dur=.001, lui=1, s=0), O('king', to=[2.5, .55], dur=.001, lui=1, s=0, act='domam', turn=-1.15, face=['open', 'smile']), O('lang', to=[.62, .52], dur=.001, lui=1, s=0, act='nguamam', turn=0, face=['side', 'shut']), O('king', to=[1.40, .60], dur=2.2, lui=1, s=1.0), O('lang', s=3.3, face=['open', 'o']), O('lang', s=4.2, face=['soft', 'smile']))
# 61 · 3.5 giây · king: My son, you have a good heart.  (Hold his hands and speak very softly to him alone.)
#   Hình: Vua vẫn đỡ đôi tay con, Lang Liêu từ từ ngẩng mặt lên.
B(61, [[.86, 1.02, 3.50, .92, .72, .60, 31], [.90, 1.0, 3.20, .96, .78, .60, 30]],
  O('king', act='domam', s=0, turn=-.90, face=['open', 'smile']), O('lang', act='nguamamngang', s=.6, turn=.45, face=['open', 'smile']), O('lang', chu=ch(6), face=['happy', 'smile']), O('king', chu=ch(5), face=['happy', 'smile']), pre=.35, post=.5)
# 62 · 4 giây · king: Lang Lieu, you are the new king!  (Turn to the hall and let pride fill your voice.)
#   Hình: Vua đưa Lang Liêu đứng bên mình trước các hoàng tử.
B(62, [[.55, 1.05, 3.95, .72, .86, .3, 32], [.25, 1.15, 5.05, .20, .86, .1, 34]],
  O('mammo', show=0, s=0), O('banle', show=1, to=[1.95, .05], dur=.001, lui=1, s=0), O('mammoD', show=1, s=0), O('king', to=[1.05, .25], dur=.001, lui=1, s=0, act='datvaiP', turn=-.12, face=['happy', 'smile']), O('lang', to=[.42, .30], dur=.001, lui=1, s=0, act='idle', turn=.10, face=['open', 'smile']), O('king', chu=ch(5), act='quangtay', turn=-.10, face=['happy', 'a']), O('lang', chu=ch(7), face=['wow', 'grin']), O('ruong', to=[-1.05, -.55], dur=.001, lui=1, s=0), O('prince1', to=[-.62, .10], dur=.001, lui=1, s=0, act='idle', turn=.75), O('prince2', to=[-1.30, .30], dur=.001, lui=1, s=0, act='idle', turn=.8), O('khay', to=[-2.5, -.6], dur=.001, lui=1, s=0), O('ca', to=[-2.5, -.6], dur=.001, lui=1, s=0), O('quan', to=[-2.62, .70], dur=.001, lui=1, s=0, act='sit', turn=.9), O('queenie', to=[-2.98, 1.0], dur=.001, lui=1, s=0, act='sit', turn=.9), O('quy', to=[-2.20, 1.02], dur=.001, lui=1, s=0, act='sit', turn=.9), O('hush', to=[-2.65, 1.40], y=.02, dur=.001, lui=1, s=0), O('prince1', het=-.3, act='cheer', face=['happy', 'grin']), O('prince2', het=-.2, act='cheer', face=['happy', 'grin']), pre=.25, post=.6)
# 63 · 5 giây · KHÔNG LỜI
#   Hình: Giữa tiếng vỗ tay của hai người anh, Lang Liêu quay về ôm cha, mặt tựa vào vai ông. Ở chân cột, ba bạn nhỏ ngồi sát bên nhau.
#   Tiếng: Tiếng reo dâng đầy gian điện rồi lùi xa, chỉ còn một hơi thở nhẹ nhõm.
B(63, [[.30, 1.05, 4.40, .42, .84, .2, 32], [.62, 1.0, 3.35, .74, .82, .25, 30]],
  O('prince1', act='clap', s=0, turn=.8, face=['happy', 'grin']), O('prince2', act='clap', s=.1, turn=.85, face=['happy', 'grin']), O('king', act='omcon', to=[1.16, .18], dur=.3, lui=1, s=.35, turn=-.30, face=['shut', 'smile']), O('lang', act='omcha', to=[.58, .34], dur=.45, lui=1, s=.25, turn=.38, face=['shut', 'smile']),
  O('quan', act='sit', s=3.1, face=['happy', 'smile']), O('queenie', s=3.1, to=[-3.02, .86], dur=.001, lui=1, act='ngoituaP', turn=.55, face=['happy', 'smile']), O('quan', to=[-2.60, .84], dur=.001, lui=1, s=3.1, act='sit', turn=.45), O('quy', to=[-2.18, .92], dur=.001, lui=1, s=3.1, act='ngoitua', turn=.35, face=['happy', 'smile']), O('hush', to=[-3.55, 1.05], y=.02, dur=.001, lui=1, s=3.1, turn=.4, face=['shut', 'smile']),
  cuts=[C([[-2.05, .82, 3.75, -2.45, .48, .85, 30], [-2.10, .80, 3.50, -2.45, .48, .85, 30]], s=3.1, o='quan')])
# 64 · 4.5 giây · lang: Thank you, my friends. This little cake is yours.  (Kneel beside your friends and soften as you say goodbye.)
#   Hình: Lang Liêu quỳ xuống trao chiếc bánh chưng nhỏ buộc lạt cho Quân trước mặt Queenie và Quy.
B(64, [[-1.20, .95, 4.25, -1.75, .60, .85, 32], [-1.30, .90, 3.90, -1.78, .58, .85, 32]],
  O('mammoD', show=0, s=0), O('mamhai', show=1, s=0, to=[1.95, .05], y=.33, dur=.001, lui=1), O('banhnho', show=1, s=0), O('lang', to=[-1.05, .80], dur=.001, lui=1, s=0, act='quydo', turn=-.72, face=['happy', 'smile']), O('king', to=[1.05, .1], dur=.001, lui=1, s=0, act='idle', turn=-.7), O('quan', to=[-1.78, .84], dur=.001, lui=1, s=0, act='idle', turn=.80, face=['wow', 'smile']), O('queenie', to=[-2.36, .74], dur=.001, lui=1, s=0, act='idle', turn=.8, face=['happy', 'smile']), O('quy', to=[-2.86, 1.12], dur=.001, lui=1, s=0, act='idle', turn=.85, face=['happy', 'smile']), O('hush', to=[-3.5, .85], y=.05, dur=.001, lui=1, s=0), O('prince1', to=[.2, -.5], dur=.001, lui=1, s=0, act='idle', turn=-.5), O('banle', show=1, s=0), O('prince2', to=[-.45, -.75], dur=.001, lui=1, s=0, act='idle', turn=-.4), O('quan', act='dungdo', chu=ch(5)), O('lang', chu=ch(5), to=[-1.02, .88], dur=.35, lui=1), O('banhnho', act='quan', chu=ch(8)), O('quan', chu=ch(8), face=['star', 'grin']), pre=.35, post=.55)
# 65 · 4 giây · KHÔNG LỜI
#   Hình: Quân ôm chiếc bánh đang tỏa ánh sáng ấm vào lòng. Qua vai Quân, Queenie và Quy vẫy chào Lang Liêu đứng bên cha.
#   Tiếng: Một tiếng ngân trong trẻo lan xa, cuối tiếng ngân có nước khẽ vỗ bờ.
B(65, [[-.55, 1.05, 4.60, -.80, .72, .6, 32], [-1.35, .74, 3.10, -1.52, .52, 1.3, 27]],
  O('banhnho', show=0, s=0), O('banhsang', show=1, s=0), O('quan', to=[-1.52, 1.42], dur=.001, lui=1, s=0, act='ombanh', turn=.05, face=['happy', 'smile']), O('queenie', to=[-2.10, .70], dur=.001, lui=1, s=0, act='wave', turn=1.25, face=['happy', 'smile']), O('quy', to=[-.95, .92], dur=.001, lui=1, s=0, act='wave', turn=1.35, face=['happy', 'smile']), O('king', to=[.95, -.55], dur=.001, lui=1, s=0, act='wave', turn=-.5, face=['happy', 'smile']), O('lang', to=[.32, -.45], dur=.001, lui=1, s=0, act='wave', turn=-.45, face=['happy', 'smile']), O('prince1', to=[1.9, -.9], dur=.001, lui=1, s=0, act='clap', turn=-.6), O('prince2', to=[2.6, -.7], dur=.001, lui=1, s=0, act='clap', turn=-.6), O('hush', to=[-2.75, .75], y=.30, dur=.001, lui=1, s=0, turn=.9, face=['happy', 'smile']), O('banhsang', act='quan', s=2.2), O('vongsang', show=1, s=2.9))

# ------------------------------------------------------------------ 7. Ngược dòng
# Ở bến sông, ba bạn nhận ra một quả xanh tròn to đang trôi ngược dòng về phía mình.
# Nhạc: River trở lại với giai điệu đầu phim chậm hơn, một nốt Wonder ngân lửng khi hai vệt nước đi ngược chiều nhau.
# Nối sang cảnh sau: Quả xanh chạm bờ, tiếng sóng biển vọng lên từ phía hạ nguồn dẫn vào tập sau.
canh('bosong', 'village', dict(vongnuoc=dict(p=[.72, -2.85]), quan=dict(p=[-.10, -1.80], r=1.5, act='rualay', hold='ladong'), queenie=dict(p=[-.95, -1.20], r=1.0, act='sit'), quy=dict(p=[1.32, -1.42], r=.75, act='sit'), noinguoi=dict(m='noisach', p=[-.62, -1.55], scale=.85), banhnho=dict(p=[1.48, -1.02], act='dat'), hush=dict(p=[-1.55, -1.05], y=.10, r=1.0, scale=.72, act='idle'), latroi=dict(p=[.55, -2.80], hide=1), quaxanh=dict(p=[3.6, -3.35], act='ngam', hide=1)), noi='tan')
# 66 · 4 giây · KHÔNG LỜI
#   Hình: Vòng sáng quanh lạt bánh tan thành vòng nước ở bến sông. Quân ngồi trên bờ rửa lá, bên cạnh là chiếc nồi nguội đã rửa sạch và Quy đang trông bánh.
#   Tiếng: Nước róc rách, lá ướt quệt nhẹ trên mặt nước.
B(66, [[.55, .55, -.85, .72, -.70, -2.85, 32], [1.70, 1.45, 1.35, .35, -.24, -1.8, 34]], O('quan', s=0, face=['happy', 'smile']), O('quy', s=0, face=['happy', 'smile']), O('latroi', show=1, s=2.6), O('latroi', to=[1.05, -2.85], dur=1.4, s=2.6, lui=1))
# 67 · 3 giây · queenie: Quan, look at that leaf.  (Follow the leaf and grow puzzled halfway through.)
#   Hình: Queenie chỉ theo một chiếc lá trôi sang phải, ngay bên một vệt nước đang rẽ sang trái.
B(67, [[1.05, 1.05, 1.15, -.45, .20, -1.3, 32], [1.00, 1.02, 1.00, -.45, .20, -1.3, 32]], O('queenie', to=[-.98, -1.02], dur=.001, lui=1, act='idle', s=0, turn=1.0, face=['open', 'o']), O('queenie', chu=ch(2), act='point', turn=1.05, face=['open', 'o']), O('queenie', chu=ch(5), face=['wow', 'o']), O('quan', act='idle', chu=ch(2), turn=1.35, face=['open', 'smile']), O('latroi', to=[.95, -2.85], dur=.001, lui=1, s=0), O('quaxanh', show=1, act='ngam', to=[3.1, -3.35], dur=.001, lui=1, s=0),
  O('latroi', to=[2.40, -2.75], dur=3.4, chu=ch(5), lui=1), O('quaxanh', to=[1.15, -3.15], dur=3.4, chu=ch(5), lui=1), cuts=[C([[1.75, .42, -1.75, 1.75, -.70, -3.10, 36], [1.75, .42, -1.75, 1.75, -.70, -3.10, 36]], het=-.10)], pre=.3, post=1.5)
# 68 · 5 giây · KHÔNG LỜI
#   Hình: Một quả xanh tròn to nổi lên ở bên phải khung hình, trôi ngược chiều chiếc lá về phía bờ. Quân vẫn giơ tay theo hướng chiếc lá vừa đi.
#   Tiếng: Nước ục lên một tiếng, hai đợt sóng nhỏ vỗ ngược vào nhau.
B(68, [[1.35, 1.55, 1.85, .80, -.20, -1.95, 38], [1.40, 1.48, 1.60, .86, -.20, -1.95, 38]], O('quan', to=[-.02, -1.55], dur=.001, lui=1, s=0, act='point', hold=None, turn=1.25, face=['happy', 'smile']), O('queenie', to=[-.80, -1.10], dur=.001, lui=1, s=0, act='idle', turn=1.1, face=['open', 'o']), O('latroi', to=[1.75, -2.75], dur=.001, lui=1, s=0), O('latroi', to=[3.7, -2.70], dur=4.6, s=.02, lui=1), O('quaxanh', to=[2.85, -3.25], dur=.001, lui=1, s=0), O('quaxanh', act='noi', s=.5), O('quaxanh', to=[1.98, -2.48], dur=3.6, s=1.2, lui=1), dict(fx='splash', p=[2.85, -.60, -3.2], s=.55, n=16), O('queenie', act='shock', s=.95, face=['wow', 'o']), O('quan', s=2.0, face=['wow', 'o']), O('quy', s=1.3, turn=1.15, face=['wow', 'o']))
# 69 · 4 giây · KHÔNG LỜI
#   Hình: Quả xanh nhẵn bóng chạm bờ ngay trước mặt Quy. Một giọt nước bắn lên miệng cậu, Quy ngẩng đầu nhìn về phía hạ nguồn.
#   Tiếng: Một tiếng chạm bờ rất êm, rồi tiếng sóng biển xa dần hiện rõ giữa tiếng sông.
B(69, [[2.35, .62, .10, 1.52, -.18, -1.85, 32], [2.15, 1.05, .85, 1.72, -.02, -1.85, 34]], O('quaxanh', act='dat', to=[1.80, -2.22], dur=.7, s=0, lui=1), O('quy', to=[1.32, -1.62], dur=.001, lui=1, s=0, act='kneel', turn=1.0, face=['wow', 'o']), dict(fx='splash', p=[1.70, -.55, -1.95], s=.68, n=12), O('quy', s=.95, face=['shut', 'wavy']), O('quy', s=1.6, face=['side', 'tongue']), O('quy', s=2.3, act='idle', turn=1.0, look=.25, face=['wow', 'o']), O('quan', to=[.28, -1.45], dur=.001, lui=1, s=0, act='idle', turn=1.1, face=['wow', 'o']), O('queenie', to=[-.35, -1.10], dur=.001, lui=1, s=0, act='idle', turn=1.1, face=['wow', 'smile']))

from tach import xep; xep('ep03a', S)
json.dump(dict(id='ep03a', lv='a', title=['Two Small Cakes', 'Bánh chưng, bánh giầy'], scenes=S), open(f'{R}/content/ep03a.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('ep03a', len(S), 'cảnh', sum(len(s['beats']) for s in S), 'nhịp', cau[0], 'câu')
