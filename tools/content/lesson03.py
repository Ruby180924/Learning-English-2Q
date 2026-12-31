"""Bài học đi kèm tập 3 "Two Small Cakes", hai mức. Chạy sau kịch bản: python3 tools/content/lesson03.py ⇒ content/ep03.lesson.json, content/ep03.words.json
Mức a: have / has, ôn can và -ing. Mức b: be going to, ôn past simple và so sánh hơn. Bài đọc viết kiểu công thức nấu bánh.
quiz: 8 câu kiểm tra. quiz2: 8 câu dự trữ cùng dạng, để em làm lại. Hình 3D tên the… nằm ở js/stage/ep03.js."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from new_ep import Bai
T = Bai()
A = dict(
  goal=['Nói và hỏi về đồ mình có với have, has, Do you have…?', '8 từ về bánh và quà trong phim', 'Đọc công thức làm bánh, viết 2 câu về đồ của mình'],
  school='Pre-A1 đến A1 · Tham chiếu Cambridge Starters, Movers',
  words=[
    T.tu('cake', 'chiếc bánh', 'thebanh', 'I have a cake for you.', 'Mình có chiếc bánh cho bạn này.'),
    T.tu('leaf', 'chiếc lá', 'thela', 'This leaf is big and green.', 'Chiếc lá này to và xanh.'),
    T.tu('meat', 'thịt', 'thethit', 'Do you have any meat?', 'Bạn có thịt không?'),
    T.tu('bean', 'hạt đậu', 'thedau', 'I have one yellow bean.', 'Mình có một hạt đậu vàng.'),
    T.tu('round', 'tròn', 'thetron', 'My plate is round.', 'Cái đĩa của mình hình tròn.'),
    T.tu('square', 'vuông', 'thevuong', 'My box is square.', 'Cái hộp của mình hình vuông.'),
    T.tu('gift', 'món quà', 'thequa', 'She has a gift for Mom.', 'Bạn ấy có một món quà cho mẹ.'),
    T.tu('king', 'nhà vua', 'king', 'The king has many sons.', 'Nhà vua có nhiều con trai.'),
  ],
  listen=[
    T.canh(5, [5, 28, 20]), T.canh(11, [17, 11, 8]), T.xep([7, 12, 20, 26, 31]),
    T.dung_sai('Lang Lieu has a big boat.', False, 'His brother has a big boat. Lang Lieu has rice.', 'Lang Liêu có một con thuyền to.'),
    T.dung_sai('Quan has the leaves.', True, 'Quan has big green leaves.', 'Quân có lá.'),
    T.nghe("Do you have gold? No, I don't. I have rice.", ['Anh ấy có vàng.', 'Anh ấy có gạo.', 'Anh ấy có cá.'], 1, 'lang', "No, I don't nghĩa là không có. Sau đó anh ấy nói I have rice."),
  ],
  sound=dict(title='Âm /s/ số nhiều', vi='Nhiều chiếc bánh thì thêm s vào cake. Âm /s/ nghe nhẹ nhưng đừng bỏ quên.',
    tips=['Một chiếc bánh thì đọc đến âm /k/.', 'Nhiều chiếc bánh thì đọc /k/ rồi đến /s/.'],
    pairs=[dict(a='Look at my cake!', b='Look at my cakes!', ans=1), dict(a='I have your gift.', b='I have your gifts.', ans=0), dict(a='Do you have the plate?', b='Do you have the plates?', ans=1), dict(a='He has my book.', b='He has my books.', ans=0)],
    tail=dict(title='Âm /s/ cuối từ', vi='Đọc rõ âm /k/ hoặc /t/ trước, rồi thả hơi nhẹ thành âm /s/. Đọc cả từ trong một nhịp.', words=['cakes', 'gifts', 'plates', 'books'])),
  speak=dict(role='lang',
    lines=[dict(b=7, t="No. I don't have gold. I just have rice.", vi='Chưa ạ. Em không có vàng. Em chỉ có gạo thôi.'), dict(b=18, t='Quan, do you have the leaves?', vi='Quân ơi, em có lá chưa?'), dict(b=26, t='I have rice! I have friends! I have a plan!', vi='Anh có gạo! Anh có bạn bè! Anh có kế hoạch rồi!'), dict(b=33, t='Thank you, my friends. Now you have a little cake, too!', vi='Cảm ơn các em. Giờ các em cũng có một chiếc bánh nhỏ!')],
    call=dict(who='lang', name='Lang Liêu', set='village', turns=[
      dict(q="Hi! I'm Lang Lieu. I have a buffalo. Do you have a pet?", vi='Chào em! Anh là Lang Liêu. Anh có một con trâu. Em có nuôi con gì không?', hint=['Yes, I have a dog.', 'Yes, I have a cat.', "No, I don't."], ok='Thanks! My buffalo says hi!', okv='Cảm ơn em! Trâu của anh gửi lời chào em đấy!'),
      dict(q="I'm making a cake. What do you have in your kitchen?", vi='Anh đang làm bánh. Trong bếp nhà em có gì?', hint=['I have rice.', 'I have eggs.', 'I have beans.'], ok='Great! We can cook together!', okv='Hay quá! Anh em mình cùng nấu được rồi!'),
      dict(q='What do you have in your school bag?', vi='Trong cặp đi học của em có gì?', hint=['I have a book.', 'I have two pencils.', 'I have a ruler.'], ok='Cool! I only have leaves in my bag!', okv='Hay ghê! Túi của anh chỉ toàn lá thôi!'),
      dict(q='Now you ask me!', vi='Giờ đến lượt em hỏi anh nhé!', hint=['Do you have a boat?', 'Do you have gold?', 'Do you have a castle?'], ok="No, I don't. But I have good friends!", okv='Anh không có. Nhưng anh có những người bạn tốt!')])),
  read=dict(title='How to Make a Square Cake',
    pages=[
      dict(b=24, t='Do you have rice, beans, and meat? Do you have big green leaves? You can make a square cake!', gap=['beans', 'square']),
      dict(b=19, t='First, wash the leaves. Then put two big leaves on the table. Now you have a green plate.', gap=['leaves', 'have']),
      dict(b=25, t='Put some rice on the leaves. The beans and the meat go in the middle.', gap=['rice', 'meat']),
      dict(b=30, t='Close the leaves. The cake has four sides, like a box. Tie it with string.', gap=['has']),
      dict(b=27, t="Look, the cake is cooking! It's very hot, so ask Mom or Dad for help. Yum!", gap=['cooking'])],
    qs=[T.chon('What is in the middle of the cake?', ['Leaves', 'Beans and meat', 'Gold'], 1, 'Giữa chiếc bánh có gì?', 'The beans and the meat go in the middle.'),
        T.chon('What does "tie" mean?', ['rửa', 'buộc lại', 'ăn'], 1, 'tie nghĩa là gì?', 'Trong câu Tie it with string, string là sợi dây, tie là buộc lại.'),
        T.chon('Why do you ask Mom or Dad for help?', ['The cake is very hot.', 'The cake is round.', 'The cake is small.'], 0, 'Vì sao em nhờ bố hoặc mẹ giúp?', "It's very hot, so ask Mom or Dad for help.")]),
  grammar=dict(title='have và has', kind='free',
    rule="I, you, we, they đi với have. He, she, it đi với has. Để nói không có, dùng don't have hoặc doesn't have. Khi hỏi, đặt Do hoặc Does lên đầu câu và dùng have.",
    pat=[['I', 'who'], ['have', 'can'], ['rice', 'verb']], reel=[['I', 'You', 'We', 'They'], ['have', "don't have"], ['rice', 'a plan', 'a big fish', 'good friends']],
    show=[T.mau('lang', 'give', 'I have rice.', 'Mình có gạo.'), T.mau('prince1', 'cheer', 'He has a big fish.', 'Anh ấy có một con cá to.'), T.mau('lang', 'shock', "He doesn't have gold.", 'Anh ấy không có vàng.'), T.mau('quan', 'wave', 'Do you have a plan?', 'Bạn có kế hoạch chưa?')],
    items=[T.chon('Lang Lieu ___ a buffalo.', ['have', 'has', 'is'], 1, 'Lang Liêu có một con trâu.', 'Lang Lieu tương ứng với he nên dùng has.'),
           T.chon('We ___ a castle.', ["don't have", "doesn't have", 'not have'], 0, 'Chúng mình không có lâu đài.', "We đi với don't have."),
           T.chon('___ you have a gift?', ['Are', 'Do', 'Has'], 1, 'Bạn có quà không?', 'Hỏi với you thì dùng Do ở đầu câu.'),
           T.ghep('He has a big fish.', 'Anh ấy có một con cá to.', ['have']), T.ghep('Do you have the leaves?', 'Bạn có lá chưa?', ['has'])]),
  write=dict(spell=[T.go('cake', 'chiếc bánh', 'thebanh'), T.go('leaf', 'chiếc lá', 'thela'), T.go('gift', 'món quà', 'thequa')],
    frame=dict(ask='Em viết 2 câu về đồ của mình. Một câu kể về món đồ em có, một câu kể về món đồ em không có.', starters=['I have ', "I don't have "], bank=['a bike', 'a cat', 'a blue bag', 'two pencils', 'a robot', 'a little sister', 'a big box', 'a kite'], model="I have a blue bag. I don't have a cat.", need=2, must=[['\\bi have\\b', 'một câu có I have'], ["\\bi don't have\\b|\\bi do not have\\b", "một câu có I don't have"]])),
  quiz=[T.nghe('I have a big fish!', ['Mình có một con cá to!', 'Mình thấy một con cá to!', 'Mình không có cá!'], 0, why='I have là mình có.'),
        T.chon('The king ___ a lot of sons.', ['have', 'has', 'do'], 1, 'Nhà vua có nhiều con trai.', 'The king tương ứng với he nên dùng has.'),
        T.canh(24, [5, 24, 11]),
        T.chon('Do you have a plan? Yes, I ___.', ['have', 'am', 'do'], 2, 'Bạn có kế hoạch chưa? Có rồi.', 'Hỏi bằng Do thì trả lời Yes, I do.'),
        T.go('cake', 'chiếc bánh', 'thebanh'),
        T.chon('Which one is right?', ["She don't have gold.", "She doesn't have gold.", "She doesn't has gold."], 1, 'Câu nào đúng?', "She đi với doesn't. Sau doesn't dùng have, không dùng has."),
        T.chon('Shh! Lang Lieu is ___.', ['sleep', 'sleeps', 'sleeping'], 2, 'Suỵt! Lang Liêu đang ngủ.', 'Việc đang xảy ra thì dùng is + động từ thêm -ing.'),
        T.ghep('Can I eat the cake?', 'Mình ăn bánh được không?', ['has'])],
  quiz2=[T.nghe("We don't have gold.", ['Chúng mình có vàng.', 'Chúng mình không có vàng.', 'Chúng mình thích vàng.'], 1, why="don't have là không có."),
        T.chon('My friend ___ a red bag.', ['has', 'have', 'is'], 0, 'Bạn của mình có một chiếc cặp đỏ.', 'My friend chỉ một người (he, she) nên dùng has.'),
        T.canh(19, [30, 8, 19]),
        T.chon('Does he have a boat? No, he ___.', ["don't", "isn't", "doesn't"], 2, 'Anh ấy có thuyền không? Không.', "Hỏi bằng Does thì trả lời No, he doesn't."),
        T.go('leaf', 'chiếc lá', 'thela'),
        T.chon('Which one is right?', ['Do you have a gift?', 'Are you have a gift?', 'Do you has a gift?'], 0, 'Câu nào đúng?', 'Hỏi với you: Do you have…?'),
        T.chon('Look! Hush is ___ our words!', ['eat', 'eating', 'eats'], 1, 'Nhìn kìa! Hush đang ăn chữ của chúng mình!', 'Việc đang xảy ra thì dùng is + động từ thêm -ing.'),
        T.ghep('I can make a round cake.', 'Mình làm được một chiếc bánh tròn.', ['making'])],
  chant=['Do you have rice? Yes, I do!', 'Do you have gold? No! Do you?', 'Does he have friends? Yes, he does!', 'He has a cake for all of us!'])
B = dict(
  goal=['Nói về kế hoạch và việc sắp xảy ra với be going to', '8 từ về việc gói bánh và nối ngôi vua', 'Đọc công thức gói bánh, viết kế hoạch bằng ít nhất 5 câu'],
  school='A2 · Tham chiếu Cambridge Flyers, A2 Key for Schools',
  words=[
    T.tu('plan', 'kế hoạch', 'thekehoach', 'I have a plan for Sunday.', 'Mình có kế hoạch cho Chủ nhật.'),
    T.tu('wrap', 'gói', 'thegoi', "I'm going to wrap this gift.", 'Mình sẽ gói món quà này.'),
    T.tu('pound', 'giã', 'thegia', "They're going to pound the rice.", 'Họ sẽ giã xôi.'),
    T.tu('swallow', 'nuốt', 'thenuot', "Chew your food before you swallow it.", 'Nhai kỹ rồi hãy nuốt.'),
    T.tu('ancestor', 'tổ tiên', 'elder', 'My ancestors were farmers.', 'Tổ tiên của mình làm nghề nông.'),
    T.tu('precious', 'quý giá', 'thequy', 'Time is more precious than gold.', 'Thời gian quý hơn vàng.'),
    T.tu('crown', 'vương miện', 'themu', 'The crown is heavier than my hat.', 'Vương miện nặng hơn mũ của mình.'),
    T.tu('treasure', 'kho báu, báu vật', 'theruong', "We're going to find the treasure!", 'Chúng mình sẽ tìm ra kho báu!'),
  ],
  listen=[
    T.canh(18, [24, 18, 27]), T.canh(33, [33, 31, 29]), T.xep([5, 12, 19, 22, 27, 31]),
    T.dung_sai('Hush swallowed the words "going to".', True, "Queenie said, \"Hush ate 'going to'!\"", 'Hush nuốt mất cụm từ "going to".'),
    T.dung_sai('The two cakes were bigger than the fish.', False, 'The cakes were small. The fish was bigger than a boat.', 'Hai chiếc bánh to hơn con cá.'),
    T.nghe("Are you going to catch a fish, too? No, I'm not. I'm going to cook.", ['Anh ấy sẽ đi bắt cá.', 'Anh ấy đã bắt được cá.', 'Anh ấy sẽ nấu ăn.'], 2, 'lang', "No, I'm not nghĩa là không. Sau đó anh ấy nói I'm going to cook."),
  ],
  sound=dict(title='Âm sh và âm ch', vi='Hai âm này dễ lẫn. sh kéo dài được, ch thì bật ra rồi dừng ngay.',
    tips=['Chu môi, thở ra đều và kéo dài âm shhh như lúc nhắc ai đó im lặng.', 'Đầu lưỡi chạm lợi trên rồi bật hơi nhanh để phát âm ch.'],
    pairs=[dict(a="I'm going to wash the rice.", b="I'm going to watch the rice.", ans=1), dict(a="They're going to shop tonight.", b="They're going to chop tonight.", ans=0), dict(a="He's going to mash the beans.", b="He's going to match the beans.", ans=0), dict(a='Is this your share?', b='Is this your chair?', ans=1)],
    tail=dict(title='Âm /s/ cuối từ', vi='prince và precious đều kết thúc bằng âm /s/. Thổi hơi nhẹ qua kẽ răng rồi dừng.', words=['prince', 'precious', 'piece', 'once'])),
  speak=dict(role='lang',
    lines=[dict(b=16, t="That's it! I'm going to make two cakes!", vi='Đúng rồi! Con sẽ làm hai chiếc bánh!'), dict(b=26, t="I'm going to make this cake! Hush isn't going to stop me!", vi='Anh sẽ làm xong chiếc bánh này! Hush không cản được anh đâu!'), dict(b=30, t='I made them myself, Father. One is the sky, and one is the earth.', vi='Con tự tay làm đấy, thưa cha. Một chiếc là trời, một chiếc là đất ạ.'), dict(b=33, t='You gave me back my words, so this little cake is for you.', vi='Các em đã lấy lại chữ cho anh, nên chiếc bánh nhỏ này là của các em.')],
    call=dict(who='lang', name='Lang Liêu', set='village', turns=[
      dict(q="Hi, it's Lang Lieu! I'm going to cook tonight. What are you going to do?", vi='Chào em, Lang Liêu đây! Tối nay anh sẽ nấu ăn. Còn em định làm gì?', hint=["I'm going to do my homework.", "I'm going to watch a movie.", "I'm going to help my mom cook."], ok='That sounds like a good plan!', okv='Kế hoạch hay đấy!'),
      dict(q='My brothers are going to visit me on Sunday. What is your family going to do this weekend?', vi='Chủ nhật này các anh của anh sẽ tới chơi. Cuối tuần này nhà em định làm gì?', hint=["We're going to visit my grandma.", "We're going to clean the house.", "We're going to stay home."], ok='Nice! Say hi to your family for me.', okv='Hay quá! Cho anh gửi lời chào cả nhà nhé.'),
      dict(q='You have a group project at school. How are you going to share the work?', vi='Ở trường em có bài tập nhóm. Em định chia việc thế nào?', hint=["We're going to make a plan first.", "I'm going to draw the pictures.", "I'm going to ask my friends."], ok='Good thinking! My friends helped me, too.', okv='Nghĩ hay đấy! Hồi đó bạn bè cũng giúp anh.'),
      dict(q='Your turn! Ask me about my plans.', vi='Tới lượt em! Hỏi anh về kế hoạch của anh đi.', hint=['What are you going to cook next?', 'Are you going to be a good king?', 'Are you going to keep your buffalo?'], ok="Ha! I'm going to cook for everyone, and my buffalo is going to help!", okv='Ha! Anh sẽ nấu cho tất cả mọi người, và trâu của anh sẽ phụ một tay!')])),
  read=dict(title="Grandma's Square Cake Recipe",
    pages=[
      dict(b=18, t="This weekend, we're going to make a square rice cake, just like the one Lang Lieu made. It's easier with two people, so find a helper first.", gap=['going', 'easier']),
      dict(b=19, t='You need sticky rice, yellow beans, pork, and long green leaves. Soak the rice in water overnight. Soft rice is going to cook faster than dry rice.', gap=['leaves', 'faster']),
      dict(b=24, t='Next, make a box with the leaves. Put in some rice, then beans, then pork. Cover the pork with more beans and more rice.', gap=['pork', 'more']),
      dict(b=25, t="Now wrap the leaves around the cake and tie it with string. Don't pull too hard! The rice is going to get bigger in the pot.", gap=['wrap', 'bigger']),
      dict(b=27, t='Cook the cake in a big pot for about ten hours. An adult is going to watch the fire. When I was little, I always fell asleep before the cake was ready. In the morning, my grandma gave me the first piece.', gap=['watch', 'fell'])],
    qs=[T.chon('What do you put in right after the first rice?', ['Pork', 'Beans', 'Leaves'], 1, 'Ngay sau lớp gạo đầu tiên thì cho gì vào?', 'Put in some rice, then beans, then pork.'),
        T.chon('What does "soak" mean?', ['To leave something in water', 'To cut something into pieces', 'To cook something over a fire'], 0, 'soak nghĩa là gì?', 'Soak the rice in water overnight: ngâm gạo trong nước qua đêm.'),
        T.chon("Why shouldn't you pull the string too hard?", ['The leaves are too small.', 'The string is going to get hot.', 'The rice is going to get bigger.'], 2, 'Vì sao không nên kéo dây quá mạnh?', 'The rice is going to get bigger in the pot.'),
        T.chon('What is the best sentence about this recipe?', ['It takes time, and people help each other.', 'It is fast, and children can do it alone.', 'It is only for kings.'], 0, 'Câu nào nói đúng nhất về công thức này?', "It's easier with two people, and the cake cooks for about ten hours.")]),
  grammar=dict(title='be going to', kind='free',
    rule='Dùng am, is, are + going to + động từ nguyên mẫu để nói về dự định hoặc dự đoán việc sắp xảy ra khi có dấu hiệu rõ ràng. Câu phủ định thêm not sau am, is, are. Câu hỏi đưa am, is, are lên trước chủ ngữ.',
    pat=[["I'm", 'who'], ['going to', 'can'], ['make a cake', 'verb']], reel=[["I'm", "You're", "She's", "They're"], ['going to', 'not going to'], ['make a cake', 'wrap it', 'help him', 'cook tonight']],
    show=[T.mau('lang', 'cheer', "I'm going to make two cakes.", 'Anh sẽ làm hai chiếc bánh.'), T.mau('hush', 'idle', 'Hush is going to swallow our words!', 'Hush sắp nuốt mất chữ của chúng mình!'), T.mau('lang', 'march', "Hush isn't going to stop me.", 'Hush sẽ không cản được anh.'), T.mau('prince2', 'point', 'What are you going to bring?', 'Em định mang gì?')],
    items=[T.chon('Look at Hush! He ___ swallow our words!', ['going to', 'is going to', 'are going to'], 1, 'Nhìn Hush kìa! Nó sắp nuốt mất chữ của chúng mình!', 'He đi với is, rồi tới going to.'),
           T.chon("We're going to ___ a cake.", ['made', 'making', 'make'], 2, 'Chúng mình sẽ làm bánh.', 'Sau going to, động từ giữ nguyên: make.'),
           T.chon('Look at those dark clouds! It ___.', ['is going to rain', 'rained', 'is rain'], 0, 'Nhìn mây đen kìa! Trời sắp mưa.', 'Thấy mây đen, đoán trời sắp mưa: is going to rain.'),
           T.ghep('What are you going to bring?', 'Em định mang gì?', ['is']), T.ghep("He isn't going to help us.", 'Anh ấy sẽ không giúp chúng mình.', ["don't"])]),
  write=dict(spell=[T.go('wrap', 'gói', 'thegoi'), T.go('pound', 'giã', 'thegia'), T.go('crown', 'vương miện', 'themu')],
    frame=dict(ask='Em viết ít nhất 5 câu về kế hoạch làm một món quà tặng người thân. Dùng be going to ít nhất 2 lần và viết một câu so sánh hơn với than.', starters=["Sunday is my mom's birthday, so ", 'First, ', 'Then ', 'In the end, '], bank=["I'm going to make", "she's going to love", "we aren't going to tell", 'wrap', 'draw', 'bigger than', 'better than', 'more precious than'],
      model="Sunday is my mom's birthday, so I'm going to make a card for her. First, I'm going to draw our house. Then my brother is going to write a short poem. We aren't going to tell her about it. A card is smaller than a cake, but it's going to make her smile.", need=5,
      must=[["(\\bam|\\bis|\\bare|'m|'s|'re|n't|\\bnot)\\s+going to\\s+[a-z]+[\\s\\S]*\\bgoing to\\s+[a-z]+", 'ít nhất 2 lần dùng be going to'], ['\\b(\\w+er|more \\w+|less \\w+) than\\b', 'một câu so sánh hơn với than']])),
  quiz=[T.nghe("I'm going to pound the rice.", ["I'm going to pour the rice.", "I'm going to pound the rice.", "I'm going to buy the rice."], 1, why='pound là giã, pour là rót hoặc đổ, buy là mua.'),
        T.chon('Watch out! The pot ___ fall!', ['is going to', 'going to', 'are going to'], 0, 'Cẩn thận! Cái nồi sắp đổ!', 'The pot đi với is, rồi tới going to.'),
        T.canh(31, [13, 5, 31]),
        T.chon('What are you going to ___ tomorrow?', ['did', 'do', 'doing'], 1, 'Ngày mai bạn định làm gì?', 'Sau going to, động từ giữ nguyên: do.'),
        T.go('crown', 'vương miện', 'themu'),
        T.ghep("We aren't going to eat this cake.", 'Chúng mình sẽ không ăn chiếc bánh này.', ["don't"]),
        T.chon('Last night, Hush ___ away.', ['runs', 'is going to run', 'ran'], 2, 'Đêm qua, Hush chạy mất.', 'Last night là đêm qua, nên dùng quá khứ đơn của run là ran.'),
        T.chon('The fish was ___ than the boat.', ['bigger', 'big', 'more big'], 0, 'Con cá to hơn con thuyền.', 'So sánh hơn: big → bigger, rồi tới than.')],
  quiz2=[T.nghe("She's going to wrap the gift.", ["She's going to drop the gift.", "She's going to open the gift.", "She's going to wrap the gift."], 2, why='wrap là gói, drop là làm rơi, open là mở.'),
        T.chon('Lang Lieu ___ be the new king!', ['are going to', 'is going to', 'going to'], 1, 'Lang Liêu sắp lên ngôi vua!', 'Lang Lieu đi với is, rồi tới going to.'),
        T.canh(20, [20, 33, 9]),
        T.chon('Are they going to ___ the king?', ['visited', 'visiting', 'visit'], 2, 'Họ sắp đến thăm nhà vua à?', 'Sau going to, động từ giữ nguyên: visit.'),
        T.go('treasure', 'kho báu, báu vật', 'theruong'),
        T.ghep("I'm not going to tell anyone.", 'Mình sẽ không kể với ai đâu.', ["don't"]),
        T.chon('Long ago, Lang Lieu ___ two cakes for his father.', ['made', 'make', 'is going to make'], 0, 'Ngày xưa, Lang Liêu làm hai chiếc bánh cho vua cha.', 'Long ago nghĩa là ngày xưa nên make đổi thành made.'),
        T.chon('The old man said rice was ___ than gold.', ['precious', 'more precious', 'preciouser'], 1, 'Cụ già nói gạo quý giá hơn vàng.', 'precious là tính từ dài nên dùng more precious than.')],
  chant=['What are you going to make today?', "I'm going to wrap a cake my way!", 'Are you going to stop me, Hush?', "No, I'm not! I'm in a rush!"])

# ---- phần phụ huynh
SUN, CORAL, ROSE, BLUE = '#ffc02e', '#ff9d87', '#ffb7c6', '#b9e4f5'
x = lambda t, v='nar': [T.X(t, v)]
def toi(en, vi, when, m, bg, o, pr, **k): return dict(en=en, vi=vi, s=x(en), when=when, m=m, bg=bg, o=[[e, v, x(e, ('quan', 'queenie')[i % 2])] for i, (e, v) in enumerate(o)], pr=[*pr, x(pr[0], 'quy')], **k)
NHA = dict(
  a=dict(can=dict(en='I have a plan!', vi='Con có kế hoạch rồi!', s=x('I have a plan!', 'quan')),
    track=[[7, 'lang', 'give', SUN], [9, 'buffalo', 'idle', SUN], [12, 'elder', 'give', CORAL], [15, 'thebanh', '', CORAL], [19, 'thela', '', BLUE], [21, 'hush', 'idle', ROSE], [26, 'lang', 'cheer', ROSE], [31, 'king', 'cheer', BLUE]],
    tonight=[toi('Do you have any homework?', 'Con có bài tập về nhà không?', 'Lúc con đi học về', 'quan', SUN, [('Yes, I do.', 'Có ạ.'), ("No, I don't.", 'Không ạ.')], ('Thanks for telling me!', 'Cảm ơn con đã kể nhé!'), act='wave'),
      toi('What do you have in your bowl?', 'Trong bát của con có gì?', 'Bữa cơm gia đình', 'rice', CORAL, [('I have rice.', 'Con có cơm.'), ('I have meat.', 'Con có thịt.'), ('I have beans.', 'Con có đậu.')], ('Yummy!', 'Ngon quá!')),
      toi('Do you have a hug for me?', 'Con có cái ôm nào cho bố mẹ không?', 'Trước giờ đi ngủ', 'queenie', BLUE, [('Yes, I do!', 'Có ạ!'), ('I have a big one!', 'Con có cái ôm thật to!')], ('Thank you!', 'Cảm ơn con!'), act='cheer')],
    tips=dict(grammar='Chỉ vào một món đồ và hỏi “Do you have a…?”, rồi đổi lượt để con hỏi lại.')),
  b=dict(can=dict(en="I'm going to help you.", vi='Con sẽ giúp bố mẹ.', s=x("I'm going to help you.", 'queenie')),
    track=[[7, 'lang', 'give', SUN], [12, 'elder', 'give', SUN], [16, 'lang', 'cheer', CORAL], [18, 'thegia', '', CORAL], [21, 'hush', 'idle', ROSE], [26, 'lang', 'march', ROSE], [28, 'prince1', 'cheer', BLUE], [31, 'king', 'cheer', BLUE]],
    tonight=[toi('Are you going to help me cook?', 'Con giúp bố mẹ nấu cơm nhé?', 'Lúc chuẩn bị nấu ăn', 'thegoi', SUN, [('Yes, I am!', 'Vâng ạ!'), ("Sure! I'm going to wash the rice.", 'Vâng! Con sẽ vo gạo.')], ('Great, thank you!', 'Tuyệt, cảm ơn con!')),
      toi('What are we going to do this weekend?', 'Cuối tuần này nhà mình định làm gì nhỉ?', 'Bữa cơm gia đình', 'thekehoach', CORAL, [("We're going to visit Grandma.", 'Nhà mình sẽ đi thăm bà.'), ("We're going to clean the house.", 'Nhà mình sẽ dọn nhà.'), ("We're going to stay home and play.", 'Nhà mình sẽ ở nhà chơi.')], ('Sounds like a plan!', 'Vậy cứ thế nhé!')),
      toi('What are you going to do tomorrow?', 'Ngày mai con định làm gì?', 'Trước giờ đi ngủ', 'quan', BLUE, [("I'm going to play soccer.", 'Con sẽ đá bóng.'), ("I'm going to study for a test.", 'Con sẽ ôn bài để kiểm tra.')], ('Good luck!', 'Chúc con may mắn nhé!'), act='cheer')],
    tips=dict(grammar='Mỗi tối, hỏi con định làm gì vào ngày mai bằng câu “What are you going to do?”.')),
  who=dict(lang='Lang Liêu', elder='Cụ già trong mơ', king='Vua Hùng', prince1='Hoàng tử cả', prince2='Hoàng tử thứ hai'),
  tip={'cake': 'Bật nhẹ âm k ở cuối từ.', 'leaf': 'Răng trên chạm nhẹ môi dưới ở cuối từ.', 'meat': 'Bật nhẹ âm t ở cuối từ.', 'bean': 'Đầu lưỡi chạm lợi trên ở cuối từ.', 'round': 'Bật nhẹ âm d ở cuối từ.', 'square': 'Đọc liền s, k, w ở đầu từ.', 'gift': 'Đọc rõ cả f và t ở cuối từ.', 'king': 'Cuối từ đọc như ng, không bật thêm âm g.', 'plan': 'Đọc liền p và l ở đầu từ.', 'wrap': 'Chữ w không đọc. Mím môi ở cuối từ.', 'pound': 'Bật nhẹ âm d ở cuối từ.', 'swallow': 'Nhấn phần đầu: SWAL-low.', 'ancestor': 'Nhấn phần đầu: AN-ces-tor.', 'precious': 'Nhấn phần đầu: PRE-cious.', 'crown': 'Đọc liền k và r ở đầu từ.', 'treasure': 'Nhấn phần đầu: TREA-sure.', 'have': 'Răng trên chạm nhẹ môi dưới, cổ họng rung.', 'has': 'Cuối từ đọc như z, cổ họng rung nhẹ.', 'going': 'Đọc go trước rồi nối với ing.', 'earth': 'Cuối từ, đặt đầu lưỡi giữa hai hàm răng.', 'leaves': 'Cuối từ đọc v rồi z.', 'ancestors': 'Nhấn phần đầu: AN-ces-tors.', 'prince': 'Kéo nhẹ âm s ở cuối từ.'},
  draw=dict(title='Cách vẽ bánh chưng', steps=[
    dict(n='Mặt trên hình vuông', en='My box is square.', vi='Cái hộp của mình hình vuông.', s=x('My box is square.'), d='<path d="M137 38 219 76 137 114 55 76z"/>'),
    dict(n='Thân bánh', en='I have a cake for you.', vi='Mình có chiếc bánh cho bạn này.', s=x('I have a cake for you.'), d='<path d="M55 76v48l82 40 82-40V76M137 114v50"/>'),
    dict(n='Dây lạt', en='This leaf is big and green.', vi='Chiếc lá này to và xanh.', s=x('This leaf is big and green.'), d='<path d="M96 57 178 95v49M178 57 96 95v49"/>'),
    dict(n='Chiếc nơ', en='She has a gift for Mom.', vi='Bạn ấy có một món quà cho mẹ.', s=x('She has a gift for Mom.'), d='<path d="M137 74c-12-20-34-20-32-6 2 11 20 10 32 6 12 4 30 5 32-6 2-14-20-14-32 6"/>')]),
  find=dict(title='Đồ vật hình vuông', note='Cái hộp, viên gạch, chiếc khăn. Ai tìm được thì chỉ vào và nói:', w='square', vi='hình vuông'))

# ---- nghĩa của những từ các tập trước chưa có
NGHIA = '''adult|người lớn;am|là, sẽ (am going to);ancestor|tổ tiên;ancestors|tổ tiên;any|bất kỳ, chút nào;anyone|bất kỳ ai;ask|hỏi, nhờ;ball|quả bóng;bank|bờ sông;bean|hạt đậu;beans|hạt đậu;before|trước khi;better|tốt hơn, hay hơn;bigger|to hơn;bite|miếng ăn;boat|thuyền;books|những quyển sách;box|cái hộp;bring|mang đến;brother|anh trai, em trai;brothers|các anh em trai;buffalo|con trâu;cake|chiếc bánh;cakes|những chiếc bánh;castle|lâu đài;catch|bắt, bắt được;caught|đã bắt được (catch);choose|chọn;close|đóng, gập lại;cloud|đám mây;come|đến, nào (come on), lên đây (come up);cook|nấu;cooking|đang nấu;cover|phủ lên, che kín;crown|vương miện;dad|bố;did|đã (do, dùng để hỏi);do|làm, dùng để hỏi;does|làm, dùng để hỏi, có;don't|không, đừng;dream|giấc mơ;dreaming|đang mơ;dry|khô;earth|đất, Trái Đất;easier|dễ hơn;easy|dễ;eating|đang ăn;everybody|mọi người;family|gia đình;faster|nhanh hơn;father|cha, bố;fed|đã cho ăn, đã nuôi sống (feed);fell|đã ngã, đã ngủ thiếp đi (fall);find|tìm, tìm thấy;finish|làm xong, ăn nốt;forgot|đã quên (forget);found|đã tìm thấy (find);four|bốn;friend|bạn;friends|những người bạn;gets|nhận được;gift|món quà;gifts|những món quà;give|cho, tặng;glowing|đang phát sáng;going|đang đi, sắp, định, sẽ;gold|vàng;grandma|bà;green|màu xanh lá;ha|ha (tiếng cười);hard|mạnh, khó;has|có (he, she, it);he's|anh ấy là, anh ấy đang, ông ấy, ông ấy sắp;helper|người phụ giúp;hey|này;hi|chào;hit|va vào, đánh;hours|giờ, tiếng đồng hồ;ideas|ý tưởng;inside|bên trong;isn't|không phải là, không;lang|Lang (Lang Liêu);leaf|chiếc lá;leaves|những chiếc lá;lieu|Liêu (Lang Liêu);listening|đang lắng nghe;meat|thịt;mmm|ừm (khen ngon);mom|mẹ;morning|buổi sáng;myself|tự mình;new|mới;next|tiếp theo;nobody|không ai;not|không;or|hoặc, hay;overnight|qua đêm;piece|miếng, mẩu;plan|kế hoạch;plate|cái đĩa;plates|những cái đĩa;poor|nghèo, tội nghiệp;poorest|nghèo nhất;pork|thịt lợn;pot|cái nồi;pound|giã;precious|quý giá;prince|hoàng tử;princes|các hoàng tử;pull|kéo;put|đặt, để, cho vào, ghép lại;question|câu hỏi;ready|sẵn sàng, xong;really|thật sự;round|tròn;running|đang chạy;sad|buồn;shh|suỵt;shining|đang tỏa sáng;sides|các cạnh, các bên;sleeping|đang ngủ;soak|ngâm nước;soft|mềm;sons|các con trai;special|đặc biệt;square|vuông;sticky|dính, dẻo (sticky rice: gạo nếp);string|sợi dây;swallow|nuốt;table|cái bàn;ten|mười;that's|đó là, thế đấy, đúng rồi;they're|chúng, họ, họ sẽ (they're going to);thing|thứ, vật;tie|buộc lại;together|cùng nhau, lại với nhau;treasure|kho báu, báu vật;us|chúng ta, chúng mình, chúng tôi;wash|rửa;watch|xem, trông chừng, coi chừng;we're|chúng mình là, chúng mình đang, chúng mình sẽ;weekend|cuối tuần;what's|là gì, là cái gì;where's|ở đâu;white|màu trắng;who's|ai là, ai sẽ;winner|người thắng;won|đã thắng (win);worry|lo lắng;wrap|gói;yay|hoan hô;yes|có, vâng, tuyệt quá;you're|bạn là, bạn đang, bạn sẽ;yum|ngon quá;
about|về, khoảng, vì;all|tất cả, suốt, hoàn toàn;are|là, thì, đang, có (there are);asleep|đang ngủ, ngủ thiếp đi (fall asleep);at|ở, tại, vào, lúc, về phía;away|đi xa, chạy trốn (run away), vứt đi (throw away);back|trở lại, trả lại (give back);be|là, thì, ở, trở thành;
can|có thể, biết làm, được phép;even|ngay cả, còn;fire|lửa, đám cháy;first|đầu tiên, trước;for|cho, đối với;gave|đã cho, đã giao, đã trả lại (give);get|lấy, nhận, trở nên, quay lại (get back);go|đi, về;
good|tốt, giỏi, ngon;grew|đã trồng, đã lớn lên (grow);he|cậu ấy, anh ấy, ông ấy, nó;help|giúp, cứu với;him|cậu ấy, anh ấy, ông ấy;hold|nắm, giữ, chờ đã (hold on);hush|Hush (tên đám mây);i'm|mình là, mình sẽ, mình ở;
is|là, đang, ở, có (there is);it's|nó là, nó đang, nó ở;job|việc làm, giỏi lắm (good job);like|thích, như, giống;little|bé nhỏ, em (little brother);more|thêm, hơn, hơn nữa;no|không, không có;of|của, trong số;
old|cũ, già, tuổi, lâu năm;on|ở trên, lên, nào (come on), chờ đã (hold on);one|một, cái, người, quả;our|của chúng ta, của chúng tôi;out|ra ngoài, ra, coi chừng (watch out);people|người, người ta, dân chúng;rice|cơm, gạo, lúa;so|vì vậy, rất, quá, cũng vậy;
some|một ít, một vài;stop|dừng lại, ngừng, ngăn cản;the|(chỉ người hoặc vật đã biết);them|họ, chúng;then|sau đó, vậy thì;to|đến, để, (đứng trước động từ);too|cũng, quá;was|đã là, đã, lúc đó đang (be);
we|chúng ta, chúng tôi;what|cái gì, nào, thật là;with|với, cùng, bằng, có;words|những từ, lời nói;you|bạn, các bạn'''
if __name__ == '__main__': T.xong('ep03', {'a': A, 'b': B}, NGHIA, parent=NHA)
