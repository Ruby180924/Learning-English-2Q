"""Kịch bản ep03: Bánh chưng, bánh giầy. Sửa xong chạy: python3 tools/content/ep03.py
Mức a (6 đến 10 tuổi) xoay quanh have / has. Mức b (11 đến 15 tuổi) xoay quanh so sánh nhất: the poorest, the biggest, the most meaningful.
Đang chờ duyệt lời thoại. Máy quay, cử động, nét mặt thêm sau khi duyệt; hiện mọi câu quay toàn cảnh.
Vai mượn nhân vật có sẵn: Lang Liêu (lang) = farmer, hai hoàng tử anh (prince1, prince2) = envoy, cụ già trong mơ (elder) = king, bỏ mũ khi dựng cảnh."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from new_ep import B, O, phim
S = []
# 1. Bảo tàng: Quân có cái bánh chưng, Queenie thắc mắc vì sao bánh vuông
S.append(dict(set='museum', music='wonder', cast={'quan': dict(p=[-1.15, .55], r=.55), 'queenie': dict(p=[1.0, .6], r=-.55), 'quy': dict(p=[0, .35], r=0, hide=1)}, beats=[
  B('quan', ["I'm hungry! Look, I have a cake!", 'Đói bụng quá! Nhìn này, mình có bánh!'], ["I'm so hungry! Good thing Mom put a banh chung in my bag.", 'Đói quá đi mất! May mà mẹ bỏ vào cặp cho mình cái bánh chưng.']),
  B('queenie', ["It's green. And it's square!", 'Bánh màu xanh. Lại còn vuông nữa!'], ['Wait, why is it square? Most cakes are round.', 'Khoan, sao bánh này lại vuông nhỉ? Bánh thường tròn mà.']),
  B('quy', ["Good question! Let's ask a prince!", 'Hỏi hay lắm! Mình đi hỏi một hoàng tử nhé!'], ['Good question! A prince made the first one. He was the poorest prince of all!', 'Hỏi hay lắm! Người làm ra chiếc đầu tiên là một hoàng tử đấy. Hoàng tử nghèo nhất luôn!'], None, [O('quy', show=1, pop=1)]),
  B('quan', ['A prince? Can he cook?', 'Hoàng tử á? Hoàng tử biết nấu ăn à?'], ['A poor prince? How can a prince be poor?', 'Hoàng tử mà nghèo á? Sao lại thế được?']),
  B('quy', ['Come and see! Jump!', 'Đi xem là biết! Nhảy nào!'], ['Come and see! Hold on to my shell. Here we go!', 'Đi xem là biết! Bám chắc vào mai tớ nhé. Đi nào!']),
]))
# 2. Sân hội: vua Hùng ra đề, các anh khoe của
S.append(dict(set='feast', music='village', cast={'king': dict(p=[0, .1], r=0), 'prince1': dict(m='envoy', p=[-1.5, .8], r=.8), 'prince2': dict(m='envoy', p=[-.75, 1.3], r=.5), 'lang': dict(m='farmer', p=[1.5, .9], r=-.8)}, beats=[
  B('nar', ['This is the Hung King. He is old. He has many sons.', 'Đây là vua Hùng. Vua đã già. Vua có nhiều con trai.'], ['Long ago, the land was at peace again. The Hung King was old, and he had to choose the next king.', 'Ngày xưa, đất nước đã yên giặc. Vua Hùng tuổi đã cao, phải chọn người nối ngôi.']),
  B('king', ['Bring me a special gift, and you can be king!', 'Ai mang cho ta món quà đặc biệt, người đó sẽ làm vua!'], ['My sons, bring a gift for our ancestors. The one with the most meaningful gift will be king.', 'Các con, hãy dâng lễ vật cúng tổ tiên. Lễ vật của ai ý nghĩa nhất, người đó sẽ làm vua.']),
  B('prince1', ["That's easy! I have gold and a big boat!", 'Dễ ợt! Anh có vàng, có cả thuyền to!'], ["That's easy! I'll find the rarest food in the forest and the sea.", 'Dễ ợt! Anh sẽ lên rừng xuống biển tìm món hiếm nhất.']),
  B('prince2', ['Little brother, what do you have?', 'Em trai, em có gì nào?'], ['What about you, little brother? All you have is a rice field!', 'Còn em thì sao? Em có mỗi ruộng lúa thôi mà!']),
  B('lang', ["I don't have gold. I have rice.", 'Em không có vàng. Em có gạo.'], ["I know. I'm the poorest one here. But I'll think of something.", 'Em biết. Ở đây em nghèo nhất. Nhưng em sẽ nghĩ ra cách.']),
]))
# 3. Làng quê: Lang Liêu than thở với con trâu
S.append(dict(set='village', music='village', cast={'lang': dict(m='farmer', p=[-.5, .85], r=.5), 'buffalo': dict(p=[1.1, .3], r=-.7)}, beats=[
  B('nar', ['This is Lang Lieu. He is a prince, and he grows rice!', 'Đây là Lang Liêu. Chàng là hoàng tử, và chàng trồng lúa!'], ['Lang Lieu lost his mother when he was little. He lived in a small house and worked in the fields all year.', 'Lang Liêu mất mẹ từ nhỏ. Chàng sống trong một căn nhà nhỏ, quanh năm làm ruộng.']),
  B('lang', ['Hi, Buffalo! What can I make for the king?', 'Trâu ơi! Ta làm món gì cho vua cha đây?'], ['What can I give my father, old friend? I only have rice and sweet potatoes.', 'Trâu ơi, ta biết dâng cha cái gì bây giờ? Nhà ta chỉ có gạo với khoai.']),
  B('lang', ["Grass? No! The king doesn't eat grass!", 'Cỏ à? Không được! Vua cha có ăn cỏ đâu!'], ["Grass? Very funny. The king can't eat grass!", 'Cỏ à? Trâu đùa vui ghê. Vua cha ăn cỏ sao được!']),
  B('nar', ['He thinks and thinks. Now he is sleepy.', 'Chàng nghĩ mãi, nghĩ mãi. Giờ chàng buồn ngủ rồi.'], ['He thought about it for days. Then one night, he had the strangest dream of his life.', 'Chàng nghĩ suốt mấy ngày liền. Rồi một đêm, chàng mơ giấc mơ lạ nhất đời mình.']),
]))
# 4. Giấc mơ trên biển mây (dùng cảnh đỉnh núi): cụ già mách cách làm bánh
S.append(dict(set='peak', music='peak', cast={'lang': dict(m='farmer', p=[-.6, .75], r=.6), 'elder': dict(m='king', p=[.7, .5], r=-.6)}, beats=[
  B('elder', ["Hello, Lang Lieu! Don't be sad.", 'Chào Lang Liêu! Con đừng buồn.'], ["Don't worry, Lang Lieu. The answer is already in your field.", 'Con đừng lo, Lang Liêu. Câu trả lời ở ngay trong ruộng của con đấy.']),
  B('lang', ['Who are you? Can you help me?', 'Ông là ai ạ? Ông giúp con được không?'], ["In my field? But it's just rice!", 'Trong ruộng ạ? Nhưng ở đó chỉ có lúa thôi mà!']),
  B('elder', ["You can't eat gold. But you can eat rice!", 'Vàng thì không ăn được. Nhưng gạo thì ăn được!'], ['Just rice? Nothing is more precious than rice! We eat it every day, and we never get tired of it.', 'Chỉ có lúa thôi ư? Trên đời này không gì quý bằng hạt gạo! Ngày nào ta cũng ăn mà không bao giờ chán.']),
  B('elder', ['Make a round cake and a square cake!', 'Con hãy làm một chiếc bánh tròn và một chiếc bánh vuông!'], ['Make a round cake like the sky, and a square one like the earth.', 'Con hãy làm một chiếc bánh tròn như bầu trời, và một chiếc vuông như mặt đất.']),
  B('lang', ['Rice cakes! Of course! Thank you!', 'Bánh làm từ gạo! Đúng rồi! Con cảm ơn ông!'], ["Rice cakes! Why didn't I think of that? Thank you!", 'Bánh làm từ gạo! Sao con không nghĩ ra nhỉ? Con cảm ơn ông!']),
]))
# 5. Làm bánh: Quân và Queenie nấp xem
S.append(dict(set='village', music='happy', cast={'lang': dict(m='farmer', p=[.5, .7], r=-.2), 'quan': dict(p=[-1.7, 1.1], r=1.0), 'queenie': dict(p=[-1.05, 1.35], r=.9)}, beats=[
  B('nar', ['He cooks the rice. Pound, pound, pound!', 'Chàng nấu xôi rồi giã. Thịch, thịch, thịch!'], ['First, he steamed the rice and pounded it. It became soft, round, and white.', 'Đầu tiên, chàng đồ xôi rồi giã thật nhuyễn. Xôi thành chiếc bánh mềm, tròn và trắng.']),
  B('quan', ["Look! It's round and white, like the moon!", 'Nhìn kìa! Bánh tròn và trắng như mặt trăng!'], ['It looks like a little full moon. Can I have a bite?', 'Trông như mặt trăng rằm bé xíu ấy. Mình cắn một miếng được không?']),
  B('queenie', ['Shh! Look! He has big green leaves!', 'Suỵt! Nhìn kìa! Chàng có lá xanh to lắm!'], ["Shh, not now! Look, he's making the square one. It's just like the one in your bag!", 'Suỵt, để sau đi! Nhìn kìa, chàng đang làm chiếc vuông. Giống hệt cái trong cặp cậu đấy!']),
  B('lang', ['Rice, beans, and pork. Mmm, yummy!', 'Có gạo, có đậu, có thịt. Ôi, ngon quá!'], ['Pork and beans go inside, with rice all around. Then the leaves hug everything together.', 'Thịt với đậu ở giữa, gạo bọc xung quanh. Rồi lá ôm tất cả vào lòng.']),
  B('nar', ["The cake cooks all night. He doesn't sleep!", 'Bánh nấu suốt đêm. Chàng không ngủ!'], ['The square cake cooked all day and all night. He sat by the fire and never left it.', 'Bánh vuông nấu suốt một ngày một đêm. Chàng ngồi bên bếp lửa, không rời nửa bước.']),
]))
# 6. Ngày lễ: vua nếm bánh và chọn Lang Liêu
S.append(dict(set='feast', music='happy', cast={'king': dict(p=[0, .1], r=0), 'prince1': dict(m='envoy', p=[-1.5, .8], r=.8), 'prince2': dict(m='envoy', p=[-.75, 1.3], r=.5), 'lang': dict(m='farmer', p=[1.5, .9], r=-.8)}, beats=[
  B('prince1', ["It's the big day! Father, I have a big fish!", 'Hôm nay là ngày lễ! Cha ơi, con có con cá to!'], ['The big day is here! Look, Father, I caught the biggest fish in the sea!', 'Đến ngày lễ rồi! Cha xem này, con bắt được con cá to nhất biển!']),
  B('prince2', ['Two small cakes? Is that all?', 'Hai chiếc bánh nhỏ? Chỉ có thế thôi à?'], ['Two small cakes? Little brother, is that all you brought?', 'Hai chiếc bánh nhỏ? Em trai ơi, em chỉ mang có thế thôi à?']),
  B('lang', ['Please try my cakes, Father!', 'Mời cha ăn thử bánh của con ạ!'], ['I grew the rice and made them myself. Please try some, Father.', 'Con tự trồng lúa, tự tay làm bánh. Mời cha ăn thử ạ.']),
  B('king', ['Mmm, so good! What are they, my son?', 'Ừm, ngon quá! Bánh gì thế con?'], ['Mmm, delicious! But why is one round and the other one square?', 'Ừm, ngon lắm! Mà sao chiếc thì tròn, chiếc lại vuông?']),
  B('lang', ['This one is the sky. This one is the earth.', 'Chiếc này là trời. Chiếc này là đất ạ.'], ['The round one is the sky. The square one is the earth. An old man told me in a dream.', 'Chiếc tròn là trời, chiếc vuông là đất ạ. Một cụ già mách con trong mơ.']),
  B('king', ['I love them! You are the new king!', 'Ta thích lắm! Con là vua mới!'], ['The leaves hold everything together, just like a family. This is the most meaningful gift. You will be king!', 'Lá ôm lấy tất cả, hệt như một gia đình. Đây là món quà ý nghĩa nhất. Con sẽ làm vua!']),
  B('prince1', ['Good job, little brother! Can I have one?', 'Giỏi lắm, em trai! Cho anh một cái nhé?'], ['You win, little brother! Now, can I have a piece?', 'Em thắng rồi! Giờ cho anh xin một miếng nhé?']),
]))
# 7. Làng tre vàng: chia bánh, Hush lấy chữ, hạt đen mở sang tập dưa hấu
S.append(dict(set='dawn', music='village', cast={'quan': dict(p=[-.78, .85], r=.35), 'queenie': dict(p=[.78, .85], r=-.35), 'quy': dict(p=[0, 1.0], r=0), 'hush': dict(p=[1.55, .2], y=1.35, r=-.5, hide=1)}, beats=[
  B('queenie', ['We have these cakes at Tet!', 'Tết nhà mình có bánh này!'], ["So that's why we make these cakes every Tet!", 'Hóa ra vì thế mà Tết nào nhà mình cũng làm bánh này!']),
  B('quan', ["I have one cake. Let's share it!", 'Mình có một cái bánh. Chia nhau ăn nhé!'], ["So the best gift doesn't have to be the most expensive one. Here, let's share my cake!", 'Vậy là món quà quý nhất đâu cần phải đắt nhất. Đây, chia nhau cái bánh của mình nhé!']),
  B('quy', ['Oh no! Hush has our words! Can you help?', 'Ôi không! Hush lấy mất chữ rồi! Cậu giúp tớ nhé?'], ['Oh no! Hush stole some words while we were eating! Can you help me get them back?', 'Ôi không! Hush lấy trộm mấy chữ trong lúc mình đang ăn! Cậu giúp tớ lấy lại nhé?'], None, [O('hush', show=1, pop=1)]),
  B('queenie', ['Look! The bird has little black seeds!', 'Nhìn kìa! Chú chim có mấy hạt đen bé xíu!'], ['Look! That bird dropped some little black seeds. What are they?', 'Nhìn kìa! Chú chim kia vừa thả mấy hạt đen bé xíu. Hạt gì thế nhỉ?'], None, [O('hush', show=0)]),
]))
if __name__ == '__main__': phim('ep03', ['Two Small Cakes', 'Bánh chưng, bánh giầy'], S, origin='Truyền thuyết Bánh chưng, bánh giầy, thời Hùng Vương')
