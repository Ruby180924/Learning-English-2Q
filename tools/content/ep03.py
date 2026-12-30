"""Kịch bản ep03: Bánh chưng, bánh giầy. Sửa xong chạy: python3 tools/content/ep03.py (máy đếm luôn điểm ngữ pháp)
Theo docs/LAM-SONG-SONG.md. Mức a: have / has, don't have, Do you have...? (ôn can, -ing). Mức b: be going to (ôn past simple, so sánh hơn).
Thứ Hush nuốt mất ở cảnh 5 chính là điểm ngữ pháp của tập: "have" ở mức a, "going to" ở mức b.
Đang chờ duyệt lời thoại. Máy quay, cử động, tiếng động thêm sau khi duyệt; hiện mọi câu quay toàn cảnh. dien = lời dặn diễn xuất.
Vai mượn nhân vật có sẵn: Lang Liêu (lang) = farmer, hai hoàng tử anh (prince1, prince2) = envoy, cụ già trong mơ (elder) = king, bỏ mũ khi dựng cảnh.
Cảnh 1 và 7 là con đê ở cuối ep02. Bối cảnh đê do phiên chính làm, trong lúc chờ thì dùng tạm 'dawn'.
NỐI SANG EP04, người dùng đã chốt, khi sửa phải giữ:
- Cảnh cuối ở con đê bên sông, đủ Quân, Queenie, Quy. Giữ nguyên câu cuối của Queenie ở cả hai mức: ep04 mở đầu bằng cách nhắc lại "big green ball" và "hit".
- Không nói đó là dưa hấu, không nhắc trên vỏ có tên hay mặt cười. Khi dựng cảnh, quả chỉ hiện từ xa, chưa chạm bờ.
- Trọng tâm mức a là have / has, mức b là be going to: ep04 gọi lại cả hai.
- 8 từ khoá mỗi mức tránh từ của ep04. a: island beach sand bird seed watermelon sweet ship. b: lonely survive carve fresh plant taste forgive surprise."""
import os, re, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from new_ep import B, O, phim
S = []
# 1. Trên đê, nối cảnh cuối ep02: đang ăn bánh chưng, Quy rủ đi gặp hoàng tử nghèo nhất nước
S.append(dict(set='dawn', music='wonder', cast={'quan': dict(p=[-.78, .85], r=.35), 'queenie': dict(p=[.78, .85], r=-.35), 'quy': dict(p=[0, 1.0], r=0)}, beats=[
  B('quan', ['Wait, Quy! I have one more bite!', 'Khoan đã Quy! Mình còn một miếng nữa!'], ["Wait, Quy! I'm going to finish my cake first!", 'Khoan đã Quy! Để mình ăn nốt cái bánh đã!'], dien='mouth full, playful panic, quick'),
  B('queenie', ['A poor prince? Does he have a castle?', 'Hoàng tử nghèo á? Thế anh ấy có lâu đài không?'], ["A prince made the first one? But princes don't cook!", 'Hoàng tử làm ra chiếc đầu tiên á? Hoàng tử có nấu ăn bao giờ!'], dien='curious, half laughing, not convinced'),
  B('quy', ['No castle! He has a buffalo. Hold on!', 'Không có đâu! Anh ấy có một con trâu thôi. Bám chắc nhé!'], ["This one does! He's the poorest prince in the land, and he's going to need us!", 'Hoàng tử này thì có! Anh ấy nghèo nhất nước, và sắp cần bọn mình giúp đấy!'], dien='cheeky, then excited, ready to leap'),
]))
# 2. Sân nhà vua: vua ra đề, hai người anh khoe của
S.append(dict(set='feast', music='village', cast={'king': dict(p=[0, .1], r=0), 'prince1': dict(m='envoy', p=[-1.5, .7], r=.8), 'prince2': dict(m='envoy', p=[-.8, 1.15], r=.5), 'lang': dict(m='farmer', p=[1.2, .85], r=-.8), 'quan': dict(p=[2.5, 1.0], r=-.9), 'queenie': dict(p=[2.0, 1.45], r=-.8), 'quy': dict(p=[2.9, 1.5], r=-.9)}, beats=[
  B('queenie', ['Look, the Hung King! Wow, he has a lot of sons!', 'Vua Hùng kìa! Ôi, vua có nhiều con trai ghê!'], ["That's the Hung King! He's old now. He's going to choose a new king!", 'Vua Hùng kìa! Vua già rồi. Vua sắp chọn người nối ngôi đấy!'], dien='loud whisper, amazed'),
  B('king', ['Bring me a special gift, my sons. The winner can be king!', 'Các con, hãy mang cho ta món quà đặc biệt. Ai thắng sẽ được làm vua!'], ['My sons, bring a gift for our ancestors. The winner gets my crown!', 'Các con, hãy dâng lễ vật cúng tổ tiên. Ai thắng, ta sẽ truyền ngôi cho!'], dien='warm old king, slow and grand'),
  B('prince1', ['Easy! I have gold. I have a big boat, too!', 'Dễ ợt! Anh có vàng. Anh có cả thuyền to nữa!'], ["Easy! I'm going to catch a fish bigger than my boat!", 'Dễ ợt! Anh sẽ bắt con cá to hơn cả thuyền của anh!'], dien='boastful big brother, funny, not mean'),
  B('prince2', ['Hey, little brother, do you have a gift?', 'Này em trai, em có quà chưa?'], ['What are you going to bring, little brother? More rice?', 'Còn em định mang gì, em trai? Lại gạo à?'], dien='teasing, a small chuckle at the end'),
  B('lang', ["No. I don't have gold. I just have rice.", 'Chưa ạ. Em không có vàng. Em chỉ có gạo thôi.'], ["Me? I don't have a boat. I just have rice.", 'Em á? Em không có thuyền. Em chỉ có gạo thôi.'], dien='shy, quiet, looking down'),
]))
# 3. Làng của Lang Liêu: than thở với con trâu, ba bạn tới làm quen
S.append(dict(set='village', music='village', cast={'lang': dict(m='farmer', p=[-.4, .85], r=.5), 'buffalo': dict(p=[1.1, .3], r=-.7), 'quan': dict(p=[-2.3, 1.0], r=1.0), 'queenie': dict(p=[-1.75, 1.4], r=.9), 'quy': dict(p=[-2.7, 1.5], r=1.0)}, beats=[
  B('lang', ['Buffalo, do you have any ideas?', 'Trâu ơi, có ý gì hay không?'], ['I grew all this rice, Buffalo. But what am I going to make?', 'Trâu ơi, ta trồng được ngần này lúa. Mà biết làm món gì đây?'], dien='tired, talking to an old friend'),
  B('lang', ["Hey! You're eating. You're not listening!", 'Này! Lại ăn rồi. Có nghe ta nói đâu!'], ['Hey! Are you listening, or just eating?', 'Này! Có nghe ta nói không, hay chỉ lo ăn thôi?'], dien='mock annoyed, about to laugh'),
  B('quan', ['Hi, Lang Lieu! You have three new friends!', 'Chào anh Lang Liêu! Anh có ba người bạn mới đây!'], ["Hi, Lang Lieu! Don't worry. We're going to help you!", 'Chào anh Lang Liêu! Anh đừng lo. Bọn em sẽ giúp anh!'], dien='bright, friendly, popping in'),
  B('quy', ["Shh! He's sleeping. Look! He has a dream!", 'Suỵt! Anh ấy đang ngủ. Nhìn kìa, anh ấy có một giấc mơ!'], ["Shh, he fell asleep. Look! He's dreaming!", 'Suỵt, anh ấy ngủ mất rồi. Nhìn kìa, anh ấy đang mơ!'], dien='soft whisper, full of wonder'),
]))
# 4. Trong giấc mơ, ba bạn đứng trên biển mây (dùng cảnh đỉnh núi)
S.append(dict(set='peak', music='peak', cast={'lang': dict(m='farmer', p=[-.5, .75], r=.6), 'elder': dict(m='king', p=[.7, .5], r=-.6), 'quan': dict(p=[-1.75, .8], r=.8), 'queenie': dict(p=[-1.3, 1.25], r=.8), 'quy': dict(p=[-2.1, 1.25], r=.8)}, beats=[
  B('elder', ["Don't be sad, Lang Lieu. You have rice!", 'Đừng buồn, Lang Liêu. Con có gạo mà!'], ["Don't be sad, Lang Lieu. Rice is more precious than gold!", 'Đừng buồn, Lang Liêu. Hạt gạo còn quý hơn vàng!'], dien='gentle grandfather voice, slow, smiling'),
  B('lang', ['But my brothers have gold!', 'Nhưng các anh con có vàng!'], ['Rice? But everybody has rice!', 'Gạo ạ? Nhưng nhà ai mà chẳng có gạo!'], dien='confused, a little hopeless'),
  B('elder', ['Can you eat gold? No! You can eat rice!', 'Vàng có ăn được không? Không! Gạo thì ăn được!'], ['Gold never fed anyone. Rice fed your whole family!', 'Vàng có nuôi được ai đâu. Gạo đã nuôi cả nhà con đấy!'], dien='amused, wise, a soft laugh'),
  B('elder', ['Make a round cake and a square cake. Sky and earth!', 'Con hãy làm một chiếc bánh tròn và một chiếc bánh vuông. Trời và đất!'], ['Make a round cake for the sky, and a square one for the earth.', 'Con hãy làm một chiếc bánh tròn là trời, một chiếc bánh vuông là đất.'], dien='slow and magical, like sharing a secret'),
  B('lang', ['Two cakes! Yes! I have a plan!', 'Hai chiếc bánh! Đúng rồi! Con có cách rồi!'], ["That's it! I'm going to make two cakes!", 'Đúng rồi! Con sẽ làm hai chiếc bánh!'], dien='sudden joy, louder and faster'),
  B('quan', ['Two cakes? I like this dream!', 'Hai chiếc bánh á? Mình thích giấc mơ này!'], ['Two cakes? This dream is better than mine!', 'Hai chiếc bánh á? Giấc mơ này hay hơn giấc mơ của mình!'], dien='dreamy, hungry, joking aside'),
]))
# 5. Cả nhóm làm bánh. Hush nuốt mất "have" / "going to", Lang Liêu khựng lại, ba bạn nhắc từng việc cho chữ quay về
S.append(dict(set='village', music='forge', cast={'lang': dict(m='farmer', p=[.35, .7], r=-.2), 'quan': dict(p=[-.65, 1.05], r=.6), 'queenie': dict(p=[1.35, 1.05], r=-.6), 'quy': dict(p=[-1.45, 1.2], r=.7), 'hush': dict(p=[2.2, -.3], y=1.1, r=-.6, hide=1)}, beats=[
  B('lang', ['Quan, do you have the leaves?', 'Quân ơi, em có lá chưa?'], ["First, I'm going to pound the rice. Quan, did you find the leaves?", 'Đầu tiên, anh sẽ giã xôi. Quân ơi, em tìm được lá chưa?'], dien='busy, cheerful, calling across the yard'),
  B('quan', ["Yes, I do! They're big and green!", 'Có ạ! Lá to, xanh mướt luôn!'], ["I found them! They're bigger than me!", 'Em tìm được rồi! Lá còn to hơn cả em!'], dien='out of breath, proud'),
  B('queenie', ["The round cake is ready! It's white like a cloud!", 'Bánh tròn xong rồi! Trắng như mây!'], ['The round one is ready! Now the square one!', 'Chiếc tròn xong rồi! Giờ tới chiếc vuông!'], dien='delighted, clapping'),
  B('quy', ["Oh no, Hush! He's eating our words!", 'Ôi không, Hush! Nó đang ăn chữ của mình!'], ['Watch out! Hush is going to swallow our words!', 'Cẩn thận! Hush sắp nuốt mất chữ của mình!'], None, [O('hush', show=1, pop=1)], dien='sudden alarm, fast and loud'),
  B('lang', ["I... rice. I... leaves. Oh no! Where's my word?", 'Anh... gạo. Anh... lá. Ôi không! Chữ của anh đâu rồi?'], ["I'm... wrap. I'm... cook. Oh no! I forgot my plan!", 'Anh... gói. Anh... nấu. Ôi không! Anh quên mất định làm gì rồi!'], dien='stuck, long pauses at the dots, then scared'),
  B('queenie', ["Hush has the word 'have'! Help him, Quan!", "Hush giữ chữ 'have' rồi! Giúp anh ấy đi, Quân!"], ["Hush ate 'going to'! Now nobody can make a plan!", "Hush nuốt mất chữ 'going to' rồi! Giờ chẳng ai tính được việc gì nữa!"], dien='quick thinking, urgent'),
  B('quan', ['You have rice! You have beans! You have meat!', 'Anh có gạo! Anh có đậu! Anh có thịt!'], ["You're going to put beans and pork inside!", 'Anh sẽ cho đậu với thịt vào giữa!'], dien='brave, loud and clear, like a coach'),
  B('queenie', ['And you have us! Come on, say it!', 'Và anh có bọn em nữa! Nào, anh nói đi!'], ["And you're going to cook it all night! Come on, say it!", 'Rồi anh sẽ nấu bánh suốt đêm! Nào, anh nói đi!'], dien='cheering him on, building up'),
  B('lang', ['I have rice! I have friends! I have a plan!', 'Anh có gạo! Anh có bạn! Anh có cách rồi!'], ["I'm going to make this cake! Hush isn't going to stop me!", 'Anh sẽ làm xong chiếc bánh này! Hush không cản được anh đâu!'], dien='starts shaky, ends strong and happy'),
  B('quy', ['Yay! Hush is running away!', 'Hoan hô! Hush đang chạy mất kìa!'], ["Ha! Hush ran away! So, who's going to watch the fire all night?", 'Ha! Hush chạy mất rồi! Thế ai trông lửa suốt đêm nay đây?'], None, [O('hush', show=0, at=.4)], dien='triumphant, then a sly joke'),
]))
# 6. Ngày lễ: vua nếm bánh, Lang Liêu trao bảo khí (chiếc bánh chưng nhỏ buộc lạt) cho ba bạn
S.append(dict(set='feast', music='happy', cast={'king': dict(p=[0, .1], r=0), 'prince1': dict(m='envoy', p=[-1.5, .7], r=.8), 'prince2': dict(m='envoy', p=[-.8, 1.15], r=.5), 'lang': dict(m='farmer', p=[1.2, .85], r=-.8), 'quan': dict(p=[2.5, 1.0], r=-.9), 'queenie': dict(p=[2.0, 1.45], r=-.8), 'quy': dict(p=[2.9, 1.5], r=-.9)}, beats=[
  B('prince1', ['Father, look! I have a big fish!', 'Cha ơi, cha xem này! Con có con cá to!'], ["Look, Father! I caught the fish! It's bigger than my boat!", 'Cha xem này! Con bắt được cá rồi! To hơn cả thuyền của con!'], dien='showing off, very proud'),
  B('prince2', ['Two small cakes? Is that all you have?', 'Hai chiếc bánh nhỏ? Em chỉ có thế thôi à?'], ['Two small cakes? Are you really going to give him that?', 'Hai chiếc bánh nhỏ? Em định dâng cha cái đó thật à?'], dien='surprised, trying not to laugh'),
  B('lang', ['This one is the sky. This one is the earth.', 'Chiếc này là trời. Chiếc này là đất ạ.'], ['I made them myself, Father. One is the sky, and one is the earth.', 'Con tự tay làm đấy, thưa cha. Một chiếc là trời, một chiếc là đất ạ.'], dien='calm, sincere, no longer shy'),
  B('king', ['Mmm, so good! Lang Lieu, you are the new king!', 'Ừm, ngon quá! Lang Liêu, con là vua mới!'], ["Mmm! The leaves hold it together, like a family. Lang Lieu, you're going to be king!", 'Ừm! Lá ôm lấy tất cả, như một gia đình. Lang Liêu, con sẽ làm vua!'], dien='enjoys the bite, moved, then proud and grand'),
  B('prince1', ['Good job, little brother! Do you have more?', 'Giỏi lắm, em trai! Em còn bánh không?'], ['You won, little brother! Are you going to eat all that?', 'Em thắng rồi, em trai! Em định ăn hết chỗ đó à?'], dien='good loser, mouth watering'),
  B('lang', ['Thank you, my friends. Now you have a little cake, too!', 'Cảm ơn các em. Giờ các em cũng có một chiếc bánh nhỏ!'], ['You gave me back my words, so this little cake is for you.', 'Các em đã lấy lại chữ cho anh, nên chiếc bánh nhỏ này là của các em.'], dien='tender, grateful, handing over something precious'),
  B('queenie', ["Wow, it's shining! We have a new treasure!", 'Ôi, nó đang phát sáng! Mình có bảo khí mới rồi!'], ["It's glowing! This treasure is going to help us find more words!", 'Nó phát sáng kìa! Bảo khí này sẽ giúp mình tìm thêm nhiều chữ nữa!'], dien='breathless wonder'),
]))
# 7. Về lại con đê: quả lạ trôi vào bờ, mở sang ep04
S.append(dict(set='dawn', music='village', cast={'quan': dict(p=[-.78, .85], r=.35), 'queenie': dict(p=[.78, .85], r=-.35), 'quy': dict(p=[0, 1.0], r=0)}, beats=[
  B('quan', ['I have a question. Can I eat it?', 'Mình có một câu hỏi. Mình ăn nó được không?'], ['So... nobody is going to eat it? Not even one bite?', 'Thế là... không ai định ăn nó à? Một miếng cũng không?'], dien='innocent, hopeful, tiny voice'),
  B('quy', ['No, Quan! Hush has our words. My friend, can you help?', 'Không được, Quân! Hush còn giữ mấy chữ. Bạn ơi, giúp bọn tớ nhé?'], ['No, Quan! Hush still has some words. My friend, can you help us?', 'Không được, Quân! Hush vẫn giữ mấy chữ. Bạn ơi, giúp bọn tớ nhé?'], dien='laughs at Quan, then turns warmly to the viewer'),
  B('queenie', ["Look at the river! What's that big green ball?", 'Nhìn xuống sông kìa! Quả bóng xanh to kia là gì thế?'], ['Look! That big green thing is going to hit the bank! What is it?', 'Nhìn kìa! Cái quả xanh to kia sắp trôi vào bờ! Quả gì thế nhỉ?'], dien='startled, pointing, rising curiosity, stop on a cliffhanger'),
]))
# ---- đếm điểm ngữ pháp trong lời tiếng Anh, theo từng cảnh
def dem():
    g = lambda l, r: [(i, j) for i, s in enumerate(S) for j, b in enumerate(s['beats']) if re.search(r, b[l][0], re.I)]
    for ten, l, r in (('a, have / has', 'a', r"\b(have|has)\b(?!')"), ('a, ôn can', 'a', r"\bcan(?:'t)?\b"), ('a, ôn -ing', 'a', r"(?:'s|'re|'m|\bis|\bare)\s+(?:not\s+)?\w+ing\b"), ('b, be going to', 'b', r"\bgoing to\b(?!')"), ('b, ôn past simple', 'b', r"\b(made|grew|fell|fed|did|found|forgot|ate|ran|caught|won|gave)\b"), ('b, ôn so sánh hơn', 'b', r"\b(bigger|better|more precious) than\b")):
        L = g(l, r); print(f'  {ten}: {len(L)} câu, theo cảnh', [sum(i == k for i, _ in L) for k in range(len(S))])
if __name__ == '__main__': phim('ep03', ['Two Small Cakes', 'Bánh chưng, bánh giầy'], S, origin='Truyền thuyết Bánh chưng, bánh giầy, thời Hùng Vương'); dem()
