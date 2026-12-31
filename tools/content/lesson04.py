"""Bài học đi kèm ep04, hai mức. Chạy sau tools/content/ep04.py: python3 tools/content/lesson04.py ⇒ content/ep04.lesson.json, content/ep04.words.json
Mức a: there is / there are (gọi lại have / has, can). Mức b: past continuous (gọi lại past simple, be going to).
Mỗi mức có 16 câu kiểm tra: 8 câu quiz, 8 câu dự trữ cùng dạng quiz2. Số câu trong phim (b=...) đếm từ 0 theo content/ep04.json.
Bài đọc hai mức đều là thư trong chai, không kể lại phim: mức a bạn Mai mời kết bạn, mức b anh Lâm lạc trên đảo và thấy một quả dưa có khắc tên người."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from new_ep import Bai
S = Bai(); X = S.X
def goi(q, vi, hint, ok, okv): return dict(q=q, vi=vi, hint=hint, ok=ok, okv=okv)  # một lượt trò chuyện
def noi(b, who, t, vi): return dict(b=b, who=who, t=t, vi=vi)                      # một câu nhập vai
def cap(a, b, ans): return dict(a=a, b=b, ans=ans)

# ---------------------------------------------------------------- MỨC A
A = dict(
  goal=['Dùng There is và There are để nói ở đâu có gì', 'Học 8 từ về hòn đảo và quả dưa hấu', 'Đọc một lá thư trong chai và viết 2 câu về nơi em ở'],
  school='Pre-A1 đến A1 · Tham chiếu Cambridge Starters, Movers',
  words=[
    S.tu('island', 'hòn đảo', 'island', 'There is one tree on the island.', 'Trên đảo có một cái cây.'),
    S.tu('beach', 'bãi biển', 'beach', 'We can play on the beach.', 'Chúng mình có thể chơi trên bãi biển.'),
    S.tu('sand', 'cát', 'sand', 'There is sand in my shoe.', 'Có cát trong giày mình.'),
    S.tu('bird', 'con chim', 'bird', 'The bird has white wings.', 'Con chim có đôi cánh trắng.'),
    S.tu('seed', 'hạt giống', 'seed', 'There are three black seeds.', 'Có ba hạt màu đen.'),
    S.tu('watermelon', 'quả dưa hấu', 'watermelon', 'The watermelon is big and green.', 'Quả dưa hấu to và xanh.'),
    S.tu('sweet', 'ngọt', 'sweet', 'This melon is so sweet!', 'Quả dưa này ngọt quá!'),
    S.tu('ship', 'con tàu', 'ship', 'There is a ship on the sea.', 'Có một con tàu trên biển.')],
  listen=[
    S.canh(14, [14, 19, 32]), S.canh(13, [13, 11, 20]), S.canh(33, [33, 7, 26]),
    S.nghe('Is there a house? No, but there is a boat.', ['Is there a house? No, but there is a boat.', 'Is there a horse? No, but there is a boat.', 'Is there a house? No, but there is a goat.'], 0, why='“House” là ngôi nhà, “horse” là con ngựa. “Boat” là con thuyền, “goat” là con dê.'),
    S.xep([4, 10, 14, 19, 30, 33]),
    S.dung_sai('There are three birds on the sand.', False, 'There is one white bird. There are seeds on the sand.', 'Có ba con chim trên cát.'),
    S.dung_sai('There is a smile on the melon.', True, 'Quan can draw. There is a smile on the melon.', 'Có một nụ cười trên quả dưa.')],
  sound=dict(title='ship và sheep', vi='Hai âm này nghe gần giống nhau. Em nghe từng từ và chú ý xem âm giữa ngắn hay dài.',
    tips=['Ship là con tàu. Đọc âm giữa thật ngắn, thả lỏng môi.', 'Sheep là con cừu. Em kéo dài âm i, môi hơi mở sang hai bên.'],
    pairs=[cap('Look at the ship!', 'Look at the sheep!', 0), cap('They can slip here.', 'They can sleep here.', 1), cap('Fill this bowl, please.', 'Feel this bowl, please.', 0), cap('We live on Sunday.', 'We leave on Sunday.', 1)],
    tail=dict(title='Âm /s/ cuối từ', vi='Trong từ ships, chữ s cuối đọc là /s/. Em nhớ đọc rõ âm này nhé.', words=['rocks', 'gifts', 'ships', 'plants'])),
  speak=dict(role='antiem',
    lines=[noi(12, 'antiem', "There's water. There are fish.", 'Có nước. Có cá.'), noi(13, 'quan', "There's a crab in my shoe!", 'Có con cua trong giày mình!'), noi(28, 'antiem', "There's a big melon! There's a small melon!", 'Có một quả dưa to! Có một quả dưa nhỏ!'), noi(29, 'quan', 'There are ten melons!', 'Có mười quả dưa!')],
    call=dict(who='antiem', name='An Tiêm', set='island', b=12, turns=[
      goi("Hello! I'm An Tiem. There is one tree on my island. Are there any trees near your home?", 'Chào cháu! Chú là An Tiêm. Trên đảo của chú có một cái cây. Gần nhà cháu có cây nào không?', ['Yes, there are.', "No, there aren't."], 'Thank you! I love trees.', 'Cảm ơn cháu! Chú thích cây lắm.'),
      goi('There are two people in my family. How many people are there in your family?', 'Nhà chú có hai người. Nhà cháu có mấy người?', ['There are three.', 'There are four.', 'There are five.'], 'What a nice family!', 'Nhà cháu đáng mến quá!'),
      goi("I'm hungry. Is there any food in your kitchen?", 'Chú đói quá. Trong bếp nhà cháu có đồ ăn không?', ['Yes, there is some fruit.', 'There are two eggs.', "No, there isn't."], 'Thanks for looking!', 'Cảm ơn cháu đã xem giúp chú!'),
      goi('Now ask me! What do you want to know about my island?', 'Giờ cháu hỏi chú đi! Cháu muốn biết gì về hòn đảo của chú?', ['Is there a boat?', 'Are there any birds?', 'Is there a beach?'], 'Good question! Come and see!', 'Câu hỏi hay đấy! Cháu ra đảo xem nhé!')])),
  read=dict(title='A Letter from Mai', pages=[
      dict(b=30, t='Hello, friend! My name is Mai. I am eight. I live on a small island.', gap=['island']),
      dict(b=14, t='There is a white beach here. There are many birds. They can sing!', gap=['is', 'birds']),
      dict(b=12, t='There are ten houses, but there is no school. My father has a boat. He takes me to school.', gap=['are', 'has']),
      dict(b=19, t='We have a garden. There are watermelons in it. They are so sweet!', gap=['watermelons', 'sweet']),
      dict(b=33, t='Is there a beach near your home? Are there any ships? Please write to me! Your friend, Mai.', gap=['there', 'ships'])],
    qs=[
      S.chon('How many houses are there on the island?', ['Two', 'Eight', 'Ten'], 2, 'Trên đảo có mấy ngôi nhà?', 'There are ten houses.'),
      S.chon('What does "garden" mean?', ['A place for plants', 'A place for ships', 'A big white bird'], 0, '“Garden” nghĩa là gì?', 'We have a garden. There are watermelons in it.'),
      S.chon('Why does Mai need a boat?', ['There is no school on the island.', 'There are no birds here.', 'She has a white ship.'], 0, 'Vì sao Mai cần thuyền?', 'There are ten houses, but there is no school.'),
      S.chon('What does Mai ask you to do?', ['Write to her', 'Visit her island', 'Send her a melon'], 0, 'Mai nhờ em làm gì?', 'Please write to me!')]),
  grammar=dict(kind='free', title='There is, There are', rule='Dùng There is với một vật hoặc với nước, cát. Dùng There are với hai vật trở lên, tên vật thường thêm s. Khi nói không có, em thêm no sau is hoặc are như trong There is no boat, There are no melons. Muốn hỏi thì đưa is hoặc are lên đầu câu.',
    pat=[['There are', 'can'], ['ten', 'who'], ['melons', 'verb']], reel=[['There are'], ['two', 'five', 'ten', 'many'], ['melons']],
    show=[
      S.mau('ship', '', 'There is a ship.', 'Có một con tàu.'),
      S.mau('seed', '', 'There are three seeds.', 'Có ba hạt giống.'),
      S.mau('island', '', 'There is no house on the island.', 'Trên đảo không có nhà.'),
      S.mau('bird', '', 'Is there a bird?', 'Có con chim nào không?')],
    items=[
      S.chon('___ a white bird on the rock.', ['There is', 'There are'], 0, 'Có một con chim trắng trên tảng đá.', 'Có một con chim nên dùng There is.'),
      S.chon('There are ten ___.', ['melon', 'melons', 'a melon'], 1, 'Có mười quả dưa.', 'Có mười quả dưa nên dùng melons, có s ở cuối.'),
      S.chon('Câu “Trên bàn có hai quả táo” nói thế nào bằng tiếng Anh?', ['There are two apples on the table.', 'On the table have two apples.', 'There is two apples on the table.'], 0, '', 'Có hai quả táo nên dùng There are. Không dùng have sau On the table.'),
      S.chon('___ there a boat on the beach?', ['Is', 'Are', 'Has'], 0, 'Có con thuyền nào trên bãi biển không?', 'Có một con thuyền nên câu hỏi bắt đầu bằng Is there.'),
      S.ghep('There are no houses here.', 'Ở đây không có ngôi nhà nào.', ['is']),
      S.ghep('There is a crab in my shoe.', 'Có con cua trong giày mình.', ['are'])]),
  write=dict(spell=[S.go('bird', 'con chim', 'bird'), S.go('beach', 'bãi biển', 'beach'), S.go('island', 'hòn đảo', 'island')],
    frame=dict(ask='Em viết 2 câu về phòng mình hoặc lớp học của mình. Một câu dùng There is, một câu dùng There are.', starters=['There is a ', 'There are two ', 'There is no '],
      bank=['big bed', 'desk', 'books', 'toys', 'window', 'chairs', 'in my room', 'in my class'], model='There is a big bed in my room. There are ten books on my desk.', need=2,
      must=[["\\bthere(\\s+is|'s)\\b", 'một câu có There is'], ['\\bthere\\s+are\\b', 'một câu có There are']])),
  quiz=[
    S.nghe('There are no melons!', ['Không có quả dưa nào!', 'Có một quả dưa!', 'Có mười quả dưa!'], 0, 'queenie', 'No melons nghĩa là không có quả dưa nào.'),
    S.chon('There ___ a crab in my shoe!', ['is', 'are', 'has'], 0, 'Có con cua trong giày mình!', 'Có một con cua nên dùng is.'),
    S.canh(14, [14, 30, 11]),
    S.chon('Which one is right?', ['There are two birds.', 'There have two birds.', 'There is two birds.'], 0, 'Câu nào đúng?', 'Có hai con chim nên dùng There are.'),
    S.go('seed', 'hạt giống', 'seed'),
    S.chon('The bird ___ white wings.', ['has', 'have', 'is'], 0, 'Con chim có đôi cánh trắng.', 'The bird chỉ một con chim nên dùng has.'),
    S.ghep('Little melons can swim far.', 'Những quả dưa nhỏ có thể bơi xa.', ['swims']),
    S.ghep('Is there any fresh water?', 'Có nước ngọt không?', ['are'])],
  quiz2=[
    S.nghe('There is one big rock.', ['Có một tảng đá to.', 'Có nhiều tảng đá to.', 'Không có tảng đá nào.'], 0, why='There is one là có một.'),
    S.chon('There ___ five of us!', ['is', 'are', 'have'], 1, 'Chúng mình có năm người!', 'Có năm người nên dùng are.'),
    S.canh(13, [13, 17, 24]),
    S.chon('Which one is right?', ['Are there a ship?', 'Is there a ship?', 'Have there a ship?'], 1, 'Câu nào đúng?', 'Hỏi về một con tàu thì dùng Is there.'),
    S.go('sand', 'cát', 'sand'),
    S.chon('We ___ a melon at Tet.', ['have', 'has', 'are'], 0, 'Tết nhà mình có một quả dưa.', 'We đi với have.'),
    S.ghep('Birds can eat these seeds.', 'Chim ăn được những hạt này.', ['eats']),
    S.ghep('There are black seeds inside.', 'Bên trong có hạt đen.', ['is'])],
  chant=['Is there a ship? Yes, there is!', 'Is this melon yours or his?', 'Are there ten? Yes, there are!', 'Swim, little melons! Swim so far!'])

# ---------------------------------------------------------------- MỨC B
B = dict(
  goal=['Kể lại việc đang diễn ra trong quá khứ bằng was hoặc were + động từ thêm -ing', 'Học 8 từ về cuộc sống trên đảo và lời xin lỗi', 'Viết đoạn văn ít nhất 5 câu kể về một chuyện bất ngờ'],
  school='A2 · Tham chiếu Cambridge Flyers, A2 Key for Schools',
  words=[
    S.tu('lonely', 'cô đơn, vắng vẻ', 'lonely', 'He was feeling lonely on the island.', 'Chú thấy cô đơn trên đảo.'),
    S.tu('survive', 'sống sót', 'survive', 'They survived because they worked together.', 'Họ sống sót nhờ cùng nhau làm việc.'),
    S.tu('carve', 'khắc', 'carve', 'He carved his name on the melon.', 'Chú khắc tên mình lên quả dưa.'),
    S.tu('fresh', 'tươi, ngọt (chỉ nước)', 'fresh', 'We need fresh water to drink.', 'Chúng ta cần nước ngọt để uống.'),
    S.tu('plant', 'trồng, gieo', 'plant', 'I am going to plant these seeds.', 'Mình sắp gieo những hạt này.'),
    S.tu('taste', 'nếm', 'taste', 'Do you want to taste it?', 'Cậu có muốn nếm thử không?'),
    S.tu('forgive', 'tha lỗi', 'forgive', 'Please forgive me. I was wrong.', 'Tha lỗi cho mình nhé. Mình sai rồi.'),
    S.tu('surprise', 'điều bất ngờ', 'surprise', 'We were planning a surprise for her.', 'Chúng mình đang chuẩn bị một điều bất ngờ cho bạn ấy.')],
  listen=[
    S.canh(13, [13, 17, 28]), S.canh(32, [32, 7, 20]),
    S.nghe('What were you doing? I was carrying wood.', ['What were you doing? I was carrying wood.', 'What was he doing? He was carrying wood.', 'What were you doing? I was carrying water.'], 0, why='Em nghe thấy you, I và wood (củi).'),
    S.nghe('Where was the bird when you saw it? It was flying over the beach.', ['Where was the bird when you saw it? It was flying over the beach.', 'Where was the bird when you saw it? It was sitting on the beach.', 'Where was the bird when you saw it? It was flying over the ship.'], 0, why='Flying là đang bay, còn over the beach là phía trên bãi biển.'),
    S.xep([4, 10, 14, 20, 30, 33]),
    S.dung_sai('An Tiem was carving his name when Hush came.', True, 'He said, "I was carving my name!"', 'An Tiêm đang khắc tên thì Hush đến.'),
    S.dung_sai('The king was sleeping when the melon hit his foot.', False, 'He was walking by the sea.', 'Vua đang ngủ thì quả dưa va vào chân vua.')],
  sound=dict(title="wasn't và was", vi='Trong câu, was thường đọc lướt, còn wasn\'t đọc rõ hơn. Em chú ý âm /n/ trong wasn\'t để phân biệt hai từ.',
    tips=['Khi đọc wasn\'t, em nhớ phát âm /n/ rồi đặt đầu lưỡi ở lợi trên để đọc /t/.', 'Khi không được nhấn mạnh, was thường được đọc lướt là /wəz/.'],
    pairs=[cap("He wasn't sleeping.", 'He was sleeping.', 1), cap('I was listening.', "I wasn't listening.", 1), cap('The king was smiling.', "The king wasn't smiling.", 0), cap('We were working.', "We weren't working.", 1)],
    tail=dict(title='Giữ âm /s/ ở cuối', vi='Cả bốn từ đều kết thúc bằng âm /s/. Riêng once có âm /n/ ngay trước âm /s/.', words=['miss', 'juice', 'serious', 'once'])),
  speak=dict(role='antiem',
    lines=[noi(13, 'quan', 'I was carrying wood when a crab climbed into my shoe!', 'Mình đang vác củi thì một con cua chui vào giày mình!'), noi(17, 'antiem', "I'm going to plant them!", 'Ta sẽ gieo chúng!'), noi(28, 'antiem', 'I was carving my name! My wife was watering the plants!', 'Ta đang khắc tên mình! Vợ ta đang tưới cây!'), noi(35, 'king', 'I was wrong, my son. Please forgive me.', 'Ta sai rồi, con ạ. Con tha lỗi cho ta nhé.')],
    call=dict(who='antiem', name='An Tiêm', set='island', b=12, turns=[
      goi('Hello! I was watering my melons when you called. What were you doing before this lesson?', 'Chào cháu! Chú đang tưới dưa thì cháu gọi. Trước khi vào bài học này, cháu đang làm gì?', ['I was having a snack.', 'I was playing with my friends.', 'I was doing my homework.'], 'That sounds nice!', 'Nghe thích đấy!'),
      goi('Last night, the wind was singing and I was looking at the stars. What was your family doing last night?', 'Tối qua, gió thổi vi vu còn chú đang ngắm sao. Tối qua, cả nhà cháu đang làm gì?', ['My father was cooking dinner.', 'We were watching a film.', 'My sister was sleeping.'], 'Thank you. Now I can picture your home.', 'Cảm ơn cháu. Giờ chú hình dung ra nhà cháu rồi.'),
      goi('My father said sorry, and I forgave him. What do you say when a friend says sorry?', 'Cha chú đã xin lỗi và chú đã tha lỗi cho cha. Khi bạn xin lỗi, cháu nói gì?', ["It's okay.", "Don't worry about it.", 'I forgive you.'], 'Those are kind words.', 'Cháu nói thật tử tế!'),
      goi('Now you ask me! What do you want to know about my days on the island?', 'Giờ cháu hỏi chú đi! Cháu muốn biết gì về những ngày chú sống trên đảo?', ['Were you feeling lonely?', 'What were you doing when the bird came?', 'Are you going to go back?'], "Good question! Visit me, and I'll tell you the whole story.", 'Câu hỏi hay đấy! Ra đảo chơi, chú kể cháu nghe cả câu chuyện nhé!')])),
  read=dict(title='The Letter in the Bottle', pages=[
      dict(b=10, t='To anyone who finds this bottle: my name is Lam. Nine days ago, I was fishing with my brother when a storm hit our boat.', gap=['was', 'hit']),
      dict(b=11, t='When I woke up, I was lying on a beach. The sun was shining and birds were singing, but nobody was answering me. I felt lonely.', gap=['lying', 'lonely']),
      dict(b=25, t='How did I survive? I was looking for fresh water when I saw a big green melon. There was a name on it! Somebody carved it, so somebody was here before me.', gap=['survive', 'fresh', 'carved']),
      dict(b=12, t='My brother and I were arguing before the storm. I was angry about one small fish. Now I look at the sea every morning and I just want to say sorry. I hope he can forgive me.', gap=['were', 'forgive']),
      dict(b=30, t='I kept the seeds, and I am going to plant them while I wait. Look for an island with one tall tree. Come soon, and you can taste the first melon! Lam', gap=['plant', 'taste'])],
    qs=[
      S.chon('What was Lam doing when the storm came?', ['He was fishing.', 'He was sleeping.', 'He was planting seeds.'], 0, 'Khi bão đến, anh Lâm đang làm gì?', 'I was fishing with my brother when a storm hit our boat.'),
      S.chon('What does "arguing" mean?', ['Talking in an angry way', 'Eating at the same table', 'Swimming very fast'], 0, '“Arguing” nghĩa là gì?', 'I was angry about one small fish.'),
      S.chon('Why did the name on the melon matter to Lam?', ['It showed that someone was there before him.', 'It showed that the melon was sweet.', 'It showed him the way home.'], 0, 'Vì sao cái tên trên quả dưa quan trọng với anh Lâm?', 'Somebody carved it, so somebody was here before me.'),
      S.chon('What is the main reason for this letter?', ['Lam wants someone to find him.', 'Lam wants to sell melons.', 'Lam wants to learn to fish.'], 0, 'Anh Lâm viết thư này chủ yếu để làm gì?', 'Look for an island with one tall tree. Come soon!')]),
  grammar=dict(kind='free', title='Thì quá khứ tiếp diễn', rule='Dùng was hoặc were + động từ thêm -ing để kể việc đang diễn ra vào một lúc trong quá khứ. I, he, she, it đi với was, còn we, you, they đi với were. Khi một việc khác xen vào, ta thường dùng thì quá khứ đơn cho việc đó và nối hai ý bằng when hoặc while. Khi đặt câu hỏi, đưa was hoặc were lên trước chủ ngữ.',
    pat=[['I', 'who'], ['was carving', 'can'], ['my name', 'verb']], reel=[['I', 'He', 'She', 'An Tiem'], ['was carving'], ['a name', 'a smile', 'a melon']],
    show=[
      S.mau('carve', '', 'He was carving his name.', 'Chú đang khắc tên mình.'),
      S.mau('plant', '', 'They were planting seeds.', 'Họ đang gieo hạt.'),
      S.mau('quan', 'shock', 'I was eating when Hush came.', 'Mình đang ăn thì Hush đến.'),
      S.mau('queenie', 'think', 'What were you doing?', 'Lúc đó cậu đang làm gì?')],
    items=[
      S.chon('They ___ the plants when the sun came up.', ['was watering', 'were watering', 'are watering'], 1, 'Họ đang tưới cây thì mặt trời mọc.', 'They đi với were. Chuyện đã qua nên không dùng are.'),
      S.chon('I was walking home when it ___ to rain.', ['started', 'starting', 'starts'], 0, 'Mình đang đi bộ về nhà thì trời bắt đầu mưa.', 'Trời bắt đầu mưa nên dùng quá khứ đơn.'),
      S.chon('___ you sleeping when I called?', ['Did', 'Was', 'Were'], 2, 'Lúc mình gọi, cậu đang ngủ à?', 'You đi với were. Khi hỏi, đặt Were trước you.'),
      S.chon('While Quan ___, Queenie was counting the melons.', ['was drawing', 'drawing', 'draws'], 0, 'Quân đang vẽ trong khi Queenie đang đếm dưa.', 'Hai việc đang diễn ra cùng lúc. Quân và Queenie đều đi với was.'),
      S.ghep('The bird was flying over us.', 'Con chim đang bay qua đầu chúng mình.', ['were']),
      S.ghep('What were they doing last night?', 'Tối qua họ đang làm gì?', ['did'])]),
  write=dict(spell=[S.go('carve', 'khắc', 'carve'), S.go('lonely', 'cô đơn, vắng vẻ', 'lonely'), S.go('surprise', 'điều bất ngờ', 'surprise')],
    frame=dict(ask='Em hãy viết ít nhất 5 câu kể về một chuyện bất ngờ, chẳng hạn như trời đổ mưa, mất điện hoặc có khách đến chơi. Lúc đó em đang làm gì? Mọi người đang làm gì? Rồi chuyện gì xảy ra?', starters=['Last Sunday, I was ', 'My family was ', 'When ', 'While ', 'In the end, '],
      bank=['was playing', 'were watching', 'was cooking', 'when', 'suddenly', 'it started to rain', 'the lights went out', 'we laughed'],
      model='Last Sunday, I was playing chess with my sister. My father was cooking dinner. Suddenly, the lights went out. While my mother was looking for a lamp, our cat jumped onto the table. In the end, we ate dinner in the dark, and it was fun.', need=5,
      must=[['\\b(was|were)\\s+(not\\s+)?[a-z]{2,}ing\\b', 'was hoặc were + động từ thêm -ing'], ['\\b(when|while)\\b', 'when hoặc while'], ['\\b(went|came|saw|ran|ate|fell|said|told|found|took|left|made|got|heard|woke|began|had|gave|sat|stood|knew|felt|broke|did|lost|bought|brought|caught|thought|met|won|rang|threw|wrote|drew|sang|[a-z]{2,}ed)\\b', 'một động từ ở thì quá khứ đơn']])),
  quiz=[
    S.nghe('I was counting the melons when they disappeared.', ['I was counting the melons when they disappeared.', 'I was carving the melons when they disappeared.', 'I counted the melons, and they disappeared.'], 0, 'queenie', 'Was counting nghĩa là “đang đếm”.'),
    S.chon('While everyone ___, the leaves came up.', ['was sleeping', 'is sleeping', 'sleeps'], 0, 'Khi mọi người đang ngủ, những chiếc lá non nhú lên.', 'Lúc lá nhú lên, mọi người đang ngủ.'),
    S.canh(32, [32, 13, 35]),
    S.chon('Which one is right?', ['She was cook when I called.', 'She was cooking when I called.', 'She cooking when I called.'], 1, 'Câu nào đúng?', 'Sau was, dùng cooking để nói “đang nấu ăn”.'),
    S.go('forgive', 'tha lỗi', 'forgive'),
    S.chon('Yesterday, the bird ___ some seeds on the sand.', ['dropped', 'drops', 'dropping'], 0, 'Hôm qua, con chim thả vài hạt xuống cát.', 'Chim đã thả hạt hôm qua nên dùng thì quá khứ đơn.'),
    S.ghep("I'm going to send him some melons.", 'Ta sẽ gửi cho người vài quả dưa.', ['sent']),
    S.chon('What ___ you doing when Hush came?', ['were', 'was', 'did'], 0, 'Lúc Hush đến, cậu đang làm gì?', 'you đi với were.')],
  quiz2=[
    S.nghe('We were waiting on the beach when the ship arrived.', ['We were waiting on the beach when the ship arrived.', 'We were working on the beach when the ship arrived.', 'We waited on the beach, and the ship arrived.'], 0, why='waiting là đợi, working là làm việc.'),
    S.chon('Quan ___ wood when a crab climbed into his shoe.', ['were carrying', 'was carrying', 'carries'], 1, 'Quân đang vác củi thì con cua chui vào giày.', 'Quân là chủ ngữ số ít nên dùng was.'),
    S.canh(14, [14, 28, 23]),
    S.chon('Which one is right?', ['We were eating when the king came.', 'We was eating when the king came.', 'We were eat when the king came.'], 0, 'Câu nào đúng?', 'We đi với were, còn eat thêm -ing thành eating.'),
    S.go('survive', 'sống sót', 'survive'),
    S.chon('Long ago, the king ___ An Tiem away.', ['sends', 'sending', 'sent'], 2, 'Ngày xưa, nhà vua đuổi An Tiêm đi.', 'Quá khứ của send là sent.'),
    S.ghep('She is going to open the melon.', 'Cô ấy sắp bổ quả dưa.', ['opening']),
    S.chon('___ the king walking by the sea when he found it?', ['Was', 'Were', 'Did'], 0, 'Khi tìm thấy nó, vua có đang đi dạo bên bờ biển không?', 'The king là chủ ngữ số ít nên dùng Was.')],
  chant=['What were you doing when the white bird flew?', 'I was planting seeds, and the melons grew!', 'What was he doing when the melon came?', 'He was walking by the sea, and he saw my name!'])

NGHIA = '''drew|đã vẽ (draw);eleven|mười một;grow|trồng, lớn lên;sent|đã gửi, đã phái đi (send);morning|buổi sáng;shining|đang tỏa nắng;aah|á á;alive|còn sống;along|suốt, dọc theo, từ đầu đến giờ;am|là, đang, sẽ (am going to);angry|tức giận;answering|đang trả lời;any|nào, bất kỳ, chút nào;anyone|bất cứ ai;arguing|đang cãi nhau;as|như, bằng;ball|quả bóng;beach|bãi biển;
before|trước, trước khi, trước đây;bird|con chim;black|đen;blowing|đang thổi;boat|con thuyền;bottle|cái chai;brother|anh, em trai;by|bên cạnh;call|gọi;calling|đang gọi;carrying|đang vác, đang mang;carve|khắc;
carved|đã khắc (carve);carving|đang khắc;catch|bắt, đỡ;chewing|đang nhai;climbed|đã trèo, đã bò vào (climb);cold|lạnh;come|đến, nào (come on), lên đây (come up);counting|đang đếm;crab|con cua;days|ngày, những ngày;did|đã (do, dùng để hỏi);do|làm, dùng để hỏi;doing|đang làm;don't|đừng, không;
down|xuống, lặn (mặt trời);draw|vẽ;drawing|đang vẽ;dropped|đã đánh rơi, đã thả rơi (drop);earn|kiếm được;eating|đang ăn;eight|tám;every|mỗi;face|khuôn mặt;father|cha;feeding|đang cho ăn;felt|đã cảm thấy (feel);find|tìm;finds|tìm thấy;fine|ổn, được thôi;
fishing|đang câu cá, đang đánh cá;five|năm;foot|bàn chân;forgive|tha lỗi;four|bốn;fresh|tươi, ngọt (nước);friend|người bạn;friends|những người bạn;garden|khu vườn;gifts|những món quà;give|cho, đưa, trả lại (give back);going|đang đi, sắp, sẽ, đang lặn (going down);
green|màu xanh lá;hands|đôi tay, những bàn tay;has|có, phải (has to);he's|cậu ấy đang, chú ấy đang, chú ấy còn sống (he's alive);heart|trái tim;hee|hi hi;hey|này;his|của anh ấy, của ông ấy, của nó;hit|đã va vào, đã ập vào (hit);home|nhà, quê nhà, về nhà;houses|những ngôi nhà;how|như thế nào;if|nếu;inside|bên trong;
island|hòn đảo;juice|nước ép, nước quả;know|biết;lake|cái hồ;lam|Lâm (tên người);landed|đã cập bờ (land);leaves|những chiếc lá;live|sống;living|đang sống;lonely|cô đơn, vắng vẻ;looking|đang nhìn, đang tìm;
looks|trông có vẻ;loves|yêu quý;lying|đang nằm;mai|Mai (tên người);melon|quả dưa;melons|những quả dưa;miss|nhớ;mmm|ưm;name|cái tên;near|gần;nine|chín;nobody|không ai;nose|cái mũi;not|không;once|một lần;
ones|những cái, những quả;open|mở, bổ ra;ouch|ái đau;over|phía trên, qua;own|của riêng;plant|trồng, gieo hạt;plants|cây cối;plenty|nhiều, đủ;quick|nhanh lên;raised|đã nuôi lớn (raise);red|đỏ;remember|nhớ lại;rock|tảng đá;
rocks|những tảng đá;ruin|làm hỏng;running|đang chạy;sad|buồn;sand|cát;saw|đã nhìn thấy (see);saying|đang nói;says|nói;school|trường học;sea|biển;secret|bí mật;seed|hạt giống;seeds|những hạt giống;send|gửi;
serious|nghiêm túc;shh|suỵt;ship|con tàu;ships|những con tàu;shoe|chiếc giày;sing|hát, hót;singing|đang hót, đang hát;sleeping|đang ngủ;smile|nụ cười;smiley|mặt cười;smiling|đang cười;somebody|ai đó;soon|sớm;
sorry|xin lỗi;storm|cơn bão;sun|mặt trời, ánh nắng;surprise|điều bất ngờ;survive|sống sót;sweet|ngọt;takes|đưa đi;taste|nếm;ten|mười;tet|Tết;thanking|đang cảm ơn;that's|đó là, thế đấy, đúng rồi;these|những cái này;
they're|chúng là, họ đang;three|ba;tiem|Tiêm (tên người);tiny|bé xíu;tree|cái cây;us|chúng ta, chúng tôi;waiting|đang đợi;walking|đang đi bộ;watered|đã tưới (water);watering|đang tưới;watermelon|quả dưa hấu;
watermelons|những quả dưa hấu;we're|chúng ta đang, chúng ta sẽ;week|tuần;west|phía tây;western|của phía tây;where|ở đâu;while|trong khi;white|trắng;whoa|ồ;wife|vợ;woke|đã thức dậy (wake);wood|gỗ, củi;work|làm việc;write|viết, viết thư;
wrong|sai;yours|của bạn;
about|về, khoảng, vì;all|tất cả, suốt, hoàn toàn;are|là, thì, đang, có (there are);at|ở, tại, vào, lúc, về phía;back|trở lại, trả lại (give back);be|là, thì, ở, trở thành;came|đã đến (come), đã mọc lên (come up);can|có thể, biết làm, được phép;
disappeared|đã biến mất (disappear);fire|lửa, đám cháy;first|đầu tiên, trước;for|cho, đối với;get|lấy, nhận, trở nên, quay lại (get back);go|đi, về;good|tốt, giỏi, ngon;he|cậu ấy, anh ấy, ông ấy, nó;
help|giúp, cứu với;him|cậu ấy, anh ấy, ông ấy;hush|Hush (tên đám mây);i'm|mình là, mình sẽ, mình ở;is|là, đang, ở, có (there is);it's|nó là, nó đang, nó ở;kept|đã giữ lại (keep);last|cuối cùng, trước;
like|thích, như, giống;little|bé nhỏ, em (little brother);more|thêm, hơn, hơn nữa;no|không, không có;of|của, trong số;on|ở trên, lên, nào (come on), chờ đã (hold on);one|một, cái, người, quả;our|của chúng ta, của chúng tôi;
people|người, người ta, dân chúng;rice|cơm, gạo, lúa;saved|đã cứu (save);so|vì vậy, rất, quá, cũng vậy;some|một ít, một vài;stop|dừng lại, ngừng, ngăn cản;the|(chỉ người hoặc vật đã biết);them|họ, chúng;
there|ở đó, có, kia kìa;to|đến, để, (đứng trước động từ);too|cũng, quá;up|lên trên, dậy, mọc lên;was|đã là, đã, lúc đó đang (be);we|chúng ta, chúng tôi;were|đã là, đã, lúc đó đang (be);what|cái gì, nào, thật là;
with|với, cùng, bằng, có;words|những từ, lời nói;you|bạn, các bạn'''
if __name__ == '__main__':
    S.xong('ep04', dict(a=A, b=B), NGHIA,
      names=dict(antiem='An Tiêm', king='Vua Hùng', mother='Vợ An Tiêm', nar='Người kể'))
    for l, m in (('a', A), ('b', B)): print(f'mức {l}: bài đọc {sum(len(p["t"].split()) for p in m["read"]["pages"])} từ, {len(m["quiz"])} + {len(m["quiz2"])} câu kiểm tra')
