"""Bài học đi kèm tập 2: Sơn Tinh, Thủy Tinh, hai mức. Chạy sau kịch bản: python3 tools/content/ep02.py && python3 tools/content/lesson02.py ⇒ content/ep02.lesson.json, content/ep02.words.json
Mẫu câu: mức a nói việc đang diễn ra (He's sleeping), mức b so sánh hơn (louder than, better than).
Mỗi phần nhìn câu chuyện từ một chỗ khác, không chép lại lời phim:
  a · Nói: Quy trốn con gà trống, gọi em giúp tìm chỗ ngồi khác cho nó. Đọc: chính con gà trống kể lại buổi sáng của nó
  b · Nói: Thủy Tinh hối hận, gọi hỏi em cách xin lỗi. Đọc: nhật ký của Mị Nương. Viết: so sánh hai vị thần, nêu lý do
Mọi câu tiếng Anh app đọc thành tiếng đều có mã x.. trong `lines` [câu, vai]. Lời chỉ đạo giọng nằm ở ô `dien` của tệp bài học: { mã câu: chỉ đạo }, viết tiếng Anh như ô dien của kịch bản.
Trang đọc: chữ bị giấu (gap) của mọi trang làm chữ gây nhiễu cho nhau, nên mỗi chỗ trống chỉ được hợp với đúng một chữ trong cả bài."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..'))
from new_ep import KHEN, CO, doc, ghi, tu_trong
MA = 'ep02'; L, D = {}, {}
def X(t, v='nar', d=''):
    """ghi một câu cần thu tiếng: câu, vai nói, chỉ đạo giọng. Câu trùng vai thì chỉ thu một lần"""
    k = next((i for i, x in L.items() if x == [t, v]), None) or 'x%d' % len(L); L.setdefault(k, [t, v])
    if d and k not in D: D[k] = d
    return k
W = lambda w, vi, m, s, sv, v='nar', d='': dict(w=w, vi=vi, m=m, s=s, sv=sv, x=X(s, v, d))
MC = lambda q, o, a, vi='', why='': dict(k='mc', q=q, o=o, a=a, vi=vi, why=why)
HEAR = lambda t, o, a, v='nar', why='', d='': dict(k='hear', x=X(t, v, d), t=t, o=o, a=a, why=why)
BUILD = lambda t, vi, extra=(), v='nar', d='': dict(k='build', t=t, vi=vi, extra=list(extra), x=X(t, v, d))
SPELL = lambda w, vi, m=None: dict(k='spell', w=w, vi=vi, m=m)
PIC = lambda b, o: dict(k='pic', b=b, o=o)
ORDER = lambda b: dict(k='order', b=b)
TF = lambda t, a, why, vi, d='': dict(k='tf', t=t, a=a, why=why, vi=vi, x=X(t, 'quy', d))  # trên màn hình là Quy nói, nên Quy đọc
SHOW = lambda m, act, t, vi, v='nar', d='': dict(m=m, act=act, t=t, vi=vi, x=X(t, v, d))
PAIR = lambda a, b, ans, v='nar', d='Clear and friendly, natural speed. Say both sentences of the pair with the same tune, so only one word is different.': dict(a=a, b=b, ans=ans, xa=X(a, v, d), xb=X(b, v, d))
SAY = lambda b, who, t, vi, d='': dict(b=b, who=who, t=t, vi=vi, x=X(t, who, d))
TURN = lambda who, q, vi, hint, ok, okv, dq='', dok='': dict(q=q, vi=vi, hint=hint, hintx=[X(h, ('quan', 'queenie')[i % 2], 'A child answering a friend on a video call. Relaxed, a little smile, not reading.') for i, h in enumerate(hint)], ok=ok, okv=okv, x=X(q, who, dq), xok=X(ok, who, dok))
PAGE = lambda b, t, gap, v='nar', d='': dict(b=b, t=t, gap=gap, x=X(t, v, d))

A = dict(
  goal=["Nói được ai đang làm gì, như He's sleeping", '8 từ về mưa, nước, đồi và con vật', 'Đọc chuyện con gà trống kể và viết 2 câu'],
  school='Pre-A1 đến A1 · Tham chiếu Cambridge Starters, Movers',
  words=[
    W('rain', 'mưa', 'rain', 'Listen to the rain!', 'Nghe tiếng mưa kìa!', 'queenie', 'Hushed and cosy, face at the window, enjoying the sound.'),
    W('princess', 'công chúa', 'minuong', 'The princess asks good questions.', 'Nàng công chúa hỏi những câu hay.', 'nar', 'Warm and a little proud of her. Light stress on good.'),
    W('hill', 'ngọn đồi', 'mountain', 'Their house is on a hill.', 'Nhà họ ở trên một ngọn đồi.', 'nar', 'Easy and pictorial, voice climbing a little on hill.'),
    W('wave', 'con sóng', 'wave', 'Run! A big wave is coming!', 'Chạy đi! Một con sóng lớn đang ập tới!', 'quan', 'Shouting on a beach, half scared, half laughing. Fast.'),
    W('elephant', 'con voi', 'elephant', "Hey! That elephant's sitting on my chair!", 'Này! Con voi kia đang ngồi trên ghế của mình!', 'quan', 'Outraged and amazed at once. Big stress on elephant.'),
    W('rooster', 'con gà trống', 'rooster', 'Shh! The rooster is sleeping.', 'Suỵt! Con gà trống đang ngủ.', 'quy', 'Real whisper. Relieved that the bird is quiet at last.'),
    W('boat', 'chiếc thuyền', 'boat', 'Look! My paper boat is floating!', 'Nhìn kìa! Thuyền giấy của mình đang nổi!', 'queenie', 'Delighted, the first time it works. Quick breath before my.'),
    W('wall', 'bức tường', 'wall', "We're painting the wall blue.", 'Tụi mình đang sơn bức tường màu xanh dương.', 'queenie', 'Busy and cheerful, talking while working.')],
  listen=[  # ba câu hay lẫn: đồi hay sóng, vua ngủ hay dậy, mai Quy là ô, ghế hay thuyền
    PIC(6, [6, 7, 12]), PIC(16, [16, 20, 14]), PIC(25, [25, 1, 17]), ORDER([4, 12, 20, 23, 32]),
    TF('Thuy Tinh gets there first.', False, 'Son Tinh gets there first.', 'Thủy Tinh đến nơi trước.', 'Very sure of himself and wrong. Matter-of-fact, then a tiny doubt at the end.'),
    TF('The people are helping Mi Nuong.', True, "They're building the wall together.", 'Người dân đang giúp Mị Nương.', 'Impressed and a bit out of breath, watching the villagers.')],
  sound=dict(title='Âm r và âm l', vi='Hai âm này khác nhau ở cách đặt lưỡi.',
    tips=['Đầu lưỡi cong lên, không chạm vào đâu cả.', 'Đầu lưỡi chạm vào lợi, ngay sau răng trên.'],
    pairs=[PAIR('Bring a rock!', 'Bring a lock!', 0), PAIR('This is wrong.', 'This is long.', 1), PAIR('Take the right bag.', 'Take the light bag.', 0), PAIR('Look at the grass.', 'Look at the glass.', 1)],
    tail=dict(title='Âm s cuối từ', vi='Với các từ này, từ hai trở lên thì thêm s: one rock, two rocks. Em đọc rõ âm s nhé.', words=['rocks', 'boats', 'cakes', 'elephants'])),
  speak=dict(role='quan', lines=[
    SAY(0, 'quan', "Whoa! It's raining! I'm all wet!", 'Ôi! Mưa rồi! Mình ướt hết rồi!', 'Same as the film: soaked, laughing, teeth chattering.'),
    SAY(6, 'sontinh', "Watch! I'm making a hill!", 'Xem này! Ta đang tạo ra một ngọn đồi!', 'Relaxed and proud. Effort in the voice on making, a chuckle at the end.'),
    SAY(28, 'minuong', "Come on, everyone! We're building a wall!", 'Nhanh lên, mọi người ơi! Chúng ta đang xây một bức tường!', 'Calling across a storm, clapping people into action.'),
    SAY(31, 'minuong', "I'm not a prize! STOP!", 'Ta không phải là phần thưởng! DỪNG LẠI!', 'Strong and slow on not a prize. One breath. Then a full-body shout on STOP.')],
    call=dict(who='quy', name='Quy', set='dawn', turns=[
      TURN('quy', "Shh! It's me, Quy. I'm hiding! The rooster is looking for me! Can you help?", 'Suỵt! Quy đây. Tớ đang trốn! Con gà trống đang tìm tớ! Cậu giúp tớ nhé?', ['Yes, I can!', "OK! I'm listening."], "Phew! I'm so happy you're here!", 'Phù! Có cậu ở đây, tớ mừng quá!', 'Whispering behind a bush, eyes darting. Quick little breaths between sentences.', 'Big sigh of relief, still half whispering.'),
      TURN('quy', "I can't see him from here. What's he doing? Can you guess?", 'Từ đây tớ không thấy nó. Nó đang làm gì thế? Cậu đoán xem?', ["He's sleeping.", "He's eating rice.", "He's coming!"], "Hmm... I hope he doesn't sit on my shell again!", 'Ừm... Mong là nó không ngồi lên mai tớ nữa!', 'Nervous, stretching his neck to look. Curious lift on guess.', 'Thinking out loud, a little worried. Tiny grumble on again.'),
      TURN('quy', "My shell isn't a chair! So... where can he sit?", 'Mai tớ không phải cái ghế! Vậy... nó ngồi ở đâu được nhỉ?', ['On the wall.', "On the king's chair!", 'On your head!'], "Hmm... Hey, rooster! My friend is talking to you!", 'Ừm... Này, gà trống! Bạn tớ đang nói với cậu đấy!', 'The old huffy tune on the first sentence, then a real, slow, thinking question.', 'Considers it, then calls out loud to the bird, bossy and hopeful.'),
      TURN('quy', "Look! He's walking away! Phew! So... what are you doing now?", 'Nhìn kìa! Nó đang bỏ đi! Phù! Thế... giờ cậu đang làm gì đấy?', ["I'm learning English.", "I'm playing.", "I'm helping my mom."], "OK! Thanks for talking to me. Bye-bye!", 'Ừ! Cảm ơn cậu đã nói chuyện với tớ. Tạm biệt nhé!', 'Whisper turns into a cheer. Then calm and interested in the child.', 'Warm, happy, waving goodbye.')])),
  read=dict(title="The Rooster's Big Morning", pages=[  # con gà trống tự kể
    PAGE(17, "I'm a rooster. I sing every morning. Guess what I'm sitting on! A turtle!", ['sitting'], 'nar', 'Told by a vain little rooster: chest out, crisp and proud. A teasing pause before A turtle, enjoying the joke.'),
    PAGE(19, 'I open my mouth. No sound! Look! A little cloud is eating my song!', ['eating'], 'nar', 'Same proud rooster, now shocked. Dead stop after No sound. Outraged on my song.'),
    PAGE(20, 'I sing again. The king wakes up. Son Tinh is the first one here!', ['first'], 'nar', 'Rooster getting his dignity back. Builds up, then announces the winner like a sports reporter.'),
    PAGE(24, "Oh no! Now it's raining. The water is rising. We need a boat!", ['raining', 'boat'], 'nar', 'Rooster hates wet feet. Worried, faster with each sentence.'),
    PAGE(31, 'The princess shouts STOP! The rain stops. Good! Now I can sing again!', ['sing'], 'nar', 'Shout the Stop. Quiet and amazed after it. Then very pleased with himself.')],
    qs=[MC('Who is telling this story?', ['The rooster', 'The king', 'The turtle'], 0, 'Ai đang kể câu chuyện này?', "I'm a rooster. I sing every morning."),
      MC('Why is there no sound?', ['The cloud is eating it.', 'The rooster is sleeping.', 'The rooster is eating.'], 0, 'Vì sao không có tiếng gì?', 'A little cloud is eating my song!'),
      MC('Who shouts STOP?', ['The turtle', 'The princess', 'The rooster'], 1, 'Ai hét lên “Dừng lại!”?', 'She shouts STOP! Then the rain stops.')]),
  grammar=dict(kind='free', title='am, is, are và -ing',
    rule="Khi nói về việc đang diễn ra, em dùng am, is, are và thêm -ing. I đi với am, he và she với is, we và they với are. Nếu việc đó không diễn ra, em thêm not, như isn't sleeping. Muốn hỏi, em nói What are you doing?",
    pat=[['He', 'who'], ['is', 'can'], ['sleeping', 'verb']], reel=[['He', 'She', 'Quy'], ['is', "isn't"], ['sleeping', 'running', 'eating', 'singing']],
    show=[SHOW('king', 'doze', 'The king is sleeping.', 'Nhà vua đang ngủ.', 'nar', 'Amused, soft, trying not to wake him.'), SHOW('quan', 'run', "I'm running.", 'Mình đang chạy.', 'quan', 'Puffing, really running.'), SHOW('king', 'cheer', "He isn't sleeping now.", 'Giờ ông không ngủ.', 'nar', 'Laughing, stress on isn\'t.'), SHOW('queenie', 'talk', 'What are you doing?', 'Cậu đang làm gì thế?', 'queenie', 'Friendly and curious, catching a friend in the middle of something.')],
    items=[MC('Shh! The king ___.', ['is sleeping', 'sleeping', 'is sleep'], 0, 'Suỵt! Nhà vua đang ngủ.', 'Em cần hai phần: is và đuôi -ing.'),
      MC('Look! They ___ building a wall.', ['is', 'are', 'am'], 1, 'Nhìn kìa! Họ đang xây một bức tường.', 'They chỉ nhiều người: em dùng are.'),
      MC("Quan's in the kitchen. He ___ outside.", ['is playing', "isn't playing", 'not playing'], 1, 'Quân đang ở trong bếp. Bạn ấy không chơi ở ngoài.', 'Việc này không diễn ra: em thêm not sau is.'),
      BUILD('What is the rooster doing?', 'Con gà trống đang làm gì?', ['does'], 'queenie', 'Suspicious and amused.'), BUILD("I'm helping my mom cook.", 'Mình đang giúp mẹ nấu ăn.', ['am'], 'quan', 'Proud of himself, a bit busy.')]),
  write=dict(spell=[SPELL('rain', 'mưa', 'rain'), SPELL('hill', 'ngọn đồi', 'mountain'), SPELL('boat', 'chiếc thuyền', 'boat')],
    frame=dict(ask='Em viết 2 câu về việc đang diễn ra. Một câu về em, một câu về người thân hoặc bạn của em.', starters=["I'm ", 'My mom is ', 'My friend is '],
      bank=['reading', 'eating', 'cooking', 'watching TV', 'learning English'],
      mean={'reading': 'đang đọc', 'eating': 'đang ăn', 'cooking': 'đang nấu ăn', 'learning English': 'đang học tiếng Anh', 'watching TV': 'đang xem tivi'},
      model="I'm learning English. My mom is cooking.", x=X("I'm learning English. My mom is cooking.", 'queenie', 'A child reading out her own two sentences, pleased with them.'), ing=1, need=2,
      must=[["\\bi(?:'m| am) (?:not )?[a-z]+ing\\b", "một câu có I'm và đuôi -ing"], ["(?:\\b(?:is|are)|n't|(?!i')\\b[a-z]+'(?:s|re)) (?:not )?[a-z]+ing\\b", 'một câu có is hoặc are và đuôi -ing']])),
  quiz=[HEAR('The water is rising.', ['Nước đang dâng lên.', 'Trời đang tạnh mưa.', 'Họ đang uống nước.'], 0, 'queenie', 'rising: đang dâng lên.', 'Worried, watching it climb.'),
    PIC(20, [20, 16, 19]),
    MC('Quy is a turtle. He ___ swim.', ['can', "can't", 'is'], 0, 'Quy là rùa. Cậu ấy bơi được.', 'Rùa bơi được nên dùng can.'),
    SPELL('wave', 'con sóng', 'wave'),
    MC('Which one is right?', ['She singing.', "She's singing.", "She's sing."], 1, 'Câu nào đúng?', "She's là viết tắt của She is."),
    HEAR("Where's the rooster sitting?", ["Where's the rooster sitting?", "Where's the rooster singing?", "Where's the rooster sleeping?"], 0, 'quan', 'sitting là đang ngồi, singing là đang hát.', 'Looking all over the yard for it. Playful.'),
    BUILD('The children are sitting in a boat.', 'Các bạn nhỏ đang ngồi trong một chiếc thuyền.', ['is'], 'nar', 'Calm and smiling, like describing a picture.'),
    {**MC('Why do they need a wall?', ['It can stop the water.', 'It can sing a song.', 'It can carry a boat.'], 0, 'Vì sao họ cần một bức tường?', 'Nước đang dâng. Bức tường ngăn được nước.'), 'skill': 'read'}],
  quiz2=[HEAR('The princess is building a wall.', ['Công chúa đang xây một bức tường.', 'Công chúa đang ngồi trong thuyền.', 'Công chúa đang đi bộ.'], 0, why='is building là đang xây.', d='Clear and warm, describing a picture.'),
    MC("The king's awake now. He ___ sleeping.", ["isn't", 'is', "aren't"], 0, 'Nhà vua đã thức dậy. Ông không ngủ nữa.', "Nhà vua đã thức nên dùng isn't sleeping."),
    PIC(25, [25, 14, 6]),
    MC('An elephant ___ fly.', ['can', "can't", 'is'], 1, 'Con voi không bay được.', "Voi không bay được nên dùng can't."),
    SPELL('rain', 'mưa', 'rain'),
    HEAR('I can make a wave.', ['I can make a wave.', "I can't make a wave.", 'I can make a cave.'], 0, 'queenie', 'wave là con sóng, cave là cái hang.', 'Playing in the water, proud and happy.'),
    BUILD("The rooster isn't sleeping.", 'Con gà trống không ngủ.', ["aren't"], 'nar', 'Light and amused.'),
    MC('What are they doing?', ["They're bringing rocks.", 'They bringing rocks.', "They're bring rocks."], 0, 'Họ đang làm gì?', "Để nói họ đang làm gì, dùng They're và động từ thêm -ing.")],
  chant=["Rain, rain! It's raining on me!", "Hop on, hop on! One, two, three!", "Water's rising! What can we do?", "We're building a wall! You can help, too!"])

B = dict(
  goal=['So sánh hai người, hai vật với louder than, better than', '8 từ về bão, lũ và con đê', 'Viết 4 đến 5 câu so sánh hai vị thần và nêu lý do'],
  school='A2 · Tham chiếu Cambridge Flyers, A2 Key for Schools',
  words=[
    W('storm', 'cơn bão', 'storm', 'The storm kept me awake all night.', 'Cơn bão làm mình thức cả đêm.', 'queenie', 'Yawning the next morning, a bit dramatic.'),
    W('hill', 'ngọn đồi', 'mountain', 'The view is better from the top of the hill.', 'Từ đỉnh đồi nhìn xuống, cảnh đẹp hơn.', 'nar', 'Relaxed, taking in the view. Gentle stress on better.'),
    W('wave', 'con sóng', 'wave', 'That wave was taller than my dad!', 'Con sóng đó cao hơn cả bố mình!', 'quan', 'Telling friends about the beach, exaggerating happily.'),
    W('tusk', 'ngà voi', 'elephant', "Did you know an elephant's tusks are teeth?", 'Các cậu có biết ngà voi chính là răng không?', 'quy', 'Sharing a fun fact, slightly smug.'),
    W('dawn', 'lúc rạng sáng', 'dawn', 'My grandpa always gets up before dawn.', 'Ông mình luôn dậy trước khi trời sáng.', 'queenie', 'Fond, a little amazed at him.'),
    W('flood', 'trận lũ', 'flood', 'After the flood, we cleaned the house together.', 'Sau trận lũ, tụi mình cùng dọn nhà.', 'nar', 'Quiet and honest. Warmer on together.'),
    W('thunder', 'tiếng sấm', 'thunder', 'My dog hides when he hears thunder.', 'Chó nhà mình cứ nghe tiếng sấm là trốn.', 'quan', 'Laughing kindly at the dog.'),
    W('dike', 'con đê', 'dike', 'We fly kites on the dike every summer.', 'Mùa hè nào tụi mình cũng thả diều trên đê.', 'queenie', 'Happy memory, breezy.')],
  listen=[PIC(7, [7, 6, 13]), PIC(33, [33, 32, 26]), ORDER([5, 12, 19, 22, 28, 34]),
    TF('Son Tinh came later than Thuy Tinh.', False, 'Thuy Tinh was the one who came late.', 'Sơn Tinh đến muộn hơn Thủy Tinh.', 'Confident gossip. He has completely mixed them up.'),
    TF('The test was easier for Son Tinh.', True, "Elephants don't live in the sea!", 'Thử thách ấy dễ hơn với Sơn Tinh.', 'Fair-minded, a bit sorry for the other one.'),
    HEAR('Nobody is faster than me!', ['Nobody is faster than me!', 'Nobody is as fast as me!', 'Everybody is faster than me!'], 0, 'quy', 'nobody là không ai, everybody là mọi người.', 'Quy doing a big, bad impression of Thuy Tinh. Enjoying himself.')],
  sound=dict(title='Đuôi -er và than', vi='Em đọc đuôi -er nhẹ và ngắn. Từ than cũng đọc lướt, gần như /ðən/. Chỉ nhấn vào phần đầu của tính từ.',
    tips=['Em đọc rõ một tiếng rồi dừng.', 'Em đọc thêm đuôi -er thật nhẹ ở cuối.'],
    pairs=[PAIR('The waves are high.', 'The waves are higher.', 1), PAIR('You need a long rope.', 'You need a longer rope.', 0), PAIR('Is your dog fast?', 'Is your dog faster?', 1), PAIR('Can you be loud?', 'Can you be louder?', 0)],
    tail=dict(title='Cụm âm cuối có s', vi='Em đọc đủ các âm ở cuối từ. Bắt đầu từ dễ trước nhé.', words=['dikes', 'gifts', 'elephants', 'tusks'])),
  speak=dict(role='minuong', lines=[
    SAY(5, 'minuong', 'Strong is good, but kind is better.', 'Khỏe thì tốt, nhưng tốt bụng còn quý hơn.', 'Gentle but pointed. A small pause before but, a smile on better.'),
    SAY(7, 'thuytinh', 'My waves are bigger than your hill!', 'Sóng của ta to hơn ngọn đồi của ngươi!', 'Show-off, silky, swelling on bigger like a stage magician.'),
    SAY(28, 'minuong', "Together, we're stronger than the water!", 'Cùng nhau, chúng ta mạnh hơn nước!', 'A leader in the rain. Lift on Together, solid on stronger.'),
    SAY(33, 'sontinh', "You're stronger than I thought. Go get some sleep.", 'Ngươi mạnh hơn ta tưởng. Về ngủ một giấc đi.', 'Out of breath, kind, no winning tone at all.')],
    call=dict(who='thuytinh', name='Thủy Tinh', set='dike', turns=[
      TURN('thuytinh', 'Hi. It\'s Thuy Tinh. I got really angry, and now I feel bad. What makes you angry?', 'Chào cậu. Ta là Thủy Tinh. Ta đã rất giận. Giờ ta thấy có lỗi. Điều gì làm cậu giận?', ['When my brother breaks my things.', "When someone isn't fair.", 'When I lose a game.'], 'You know what makes me angry? Losing!', 'Cậu biết điều gì làm ta giận không? Thua cuộc!', 'Awkward start, clearing his throat. Quieter than in the film, embarrassed. A real question at the end.', 'Confessing. Holds it back, then Losing bursts out.'),
      TURN('thuytinh', 'When I get angry, I flood the whole village. What do you do?', 'Khi giận, ta làm ngập cả làng. Còn cậu thì làm gì?', ['I listen to music.', 'I go for a walk.', 'I talk to a friend.'], "Hmm. I need a better way to calm down.", 'Ừm. Ta cần một cách tốt hơn để bình tĩnh lại.', 'Admits it quickly and quietly, wincing at how it sounds.', 'Slow and thoughtful, talking to himself.'),
      TURN('thuytinh', 'I want to say sorry. Which is better, a letter or a gift?', 'Ta muốn xin lỗi. Gửi thư hay tặng quà thì tốt hơn?', ["A letter is better. It's more personal.", 'A gift is better. Bring some fish!', 'Just say sorry. It\'s faster.'], "Thanks. I really want to say sorry. I'm just a little nervous.", 'Cảm ơn cậu. Ta thật lòng muốn xin lỗi. Chỉ là ta hơi hồi hộp.', 'Trying hard to do the right thing. Careful, weighing the two choices.', 'Deep breath, brave little nod in the voice.'),
      TURN('thuytinh', 'One more thing. The rainy season is coming. How can your town get ready?', 'Còn một chuyện nữa. Mùa mưa sắp đến. Nơi cậu ở có thể chuẩn bị thế nào?', ['We can build stronger dikes.', 'Plant more trees.', 'Check the weather.'], "I can help, too. Smaller waves this year, I promise! Bye!", 'Ta cũng có thể giúp. Năm nay sóng sẽ nhỏ hơn, ta hứa đấy! Tạm biệt!', 'Slightly guilty, warning a friend. Lowers his voice on is coming.', 'Light and relieved, half joking. Cheerful goodbye.')])),
  read=dict(title="Mi Nuong's Diary", pages=[
    PAGE(8, 'Two lords came to see Father today. One made a hill. The other made a wave, and now my best dress is wetter than the river.', ['wetter'], 'minuong', 'Writing alone in the evening, dry and amused. Lets the wet dress land as a joke.'),
    PAGE(13, 'Father gave them a test. He wanted rice, cakes, and some very strange animals. Finding elephants was easier for Son Tinh. He lives in the mountains!', ['easier'], 'minuong', 'Shaking her head at her father, then fair and thoughtful.'),
    PAGE(21, 'Son Tinh came at dawn. Thuy Tinh came a few minutes later. Father only cared about that. I had my own test: who listens to me? Only Son Tinh did.', ['later'], 'minuong', 'Matter-of-fact about the race, a small eye-roll on Father. Slows down for her own test, real warmth on the last line.'),
    PAGE(28, 'Thuy Tinh got angry, and the river rose higher and higher. We were scared, but we worked together. Basket by basket, we built a long dike.', ['rose', 'dike'], 'minuong', 'Remembering the danger, tense at first. Grows proud basket by basket.'),
    PAGE(31, "Nobody could hear me in the storm, so I took a deep breath. STOP! I was louder than the thunder! He'll be back next year, but we'll be ready.", ['louder'], 'minuong', 'A real shout on STOP, then a bit surprised at her own voice. Ends calm, smiling, sure.')],
    qs=[MC("What was Mi Nuong's own test?", ['To see who listens', 'To see who is first', 'To see who is stronger'], 0, 'Thử thách riêng của Mị Nương là gì?', 'I had my own test: who listens to me?'),
      MC('What does "rose" mean here?', ['Went up', 'Went down', 'Moved faster'], 0, 'Ở đây, “rose” nghĩa là gì?', 'The river rose higher and higher.'),
      MC('How does Mi Nuong feel at the end?', ['Worried about next year', 'Ready for next year', "Sure he won't come back"], 1, 'Cuối nhật ký, Mị Nương cảm thấy thế nào?', "He'll be back next year, but we'll be ready.")]),
  grammar=dict(kind='free', title='So sánh hơn',
    rule='Với tính từ ngắn, em thêm -er, như louder than. Với tính từ dài, em đặt more ở trước, như more useful than. Một số tính từ đổi hẳn, như good → better, bad → worse. Khi so sánh bằng, em đặt tính từ giữa hai từ as, như as high as.',
    pat=[['louder', 'can'], ['than', 'verb'], ['me', 'who']], reel=[['louder', 'faster', 'kinder', 'better'], ['than'], ['me', 'you', 'her', 'him']],
    show=[SHOW('minuong', 'cheer', 'Her voice is louder than thunder.', 'Giọng nàng to hơn tiếng sấm.', 'nar', 'Impressed, big stress on louder.'), SHOW('boat', '', 'Boats are more useful than bikes.', 'Thuyền có ích hơn xe đạp.', 'quy', 'Smug, because he was the boat.'), SHOW('minuong', 'think', 'Kind is better than strong.', 'Tốt bụng quý hơn khỏe mạnh.', 'minuong', 'Thinking it through, then sure of it.'), SHOW('sontinh', 'up', 'My hill is as high as your waves.', 'Đồi của ta cao bằng sóng của ngươi.', 'sontinh', 'Calm, pushing hard, enjoying the match.')],
    items=[MC('The waves were ___ than a house.', ['big', 'bigger', 'more big'], 1, 'Những con sóng to hơn một ngôi nhà.', 'Với big, em viết hai chữ g rồi thêm -er: bigger.'),
      MC('This movie is ___ than the last one.', ['gooder', 'more good', 'better'], 2, 'Phim này hay hơn phim trước.', 'Từ good đổi hẳn sang dạng khác: better.'),
      MC('The last question was ___ than the first one.', ['more difficult', 'difficulter', 'most difficult'], 0, 'Câu hỏi cuối khó hơn câu đầu.', 'Với tính từ dài, em đặt more ở trước: more difficult.'),
      BUILD('Our dike is higher than last year.', 'Con đê của tụi mình cao hơn năm ngoái.', ['more'], 'nar', 'Satisfied, like a builder stepping back to look.'), BUILD("I'm not as brave as Mi Nuong.", 'Mình không dũng cảm bằng Mị Nương.', ['than'], 'queenie', 'Honest and admiring, a small sigh.')]),
  write=dict(spell=[SPELL('dike', 'con đê', 'dike'), SPELL('flood', 'trận lũ', 'flood'), SPELL('thunder', 'tiếng sấm', 'thunder')],
    frame=dict(ask='Em viết 4 đến 5 câu so sánh Sơn Tinh và Thủy Tinh. Ai khỏe hơn? Ai ồn hơn? Em thích ai hơn? Vì sao?', starters=['I think ', 'Son Tinh is ', 'Thuy Tinh is ', 'I like '], bank=['stronger than', 'louder than', 'kinder than', 'as strong as', 'better', 'because'],
      model='I think Son Tinh is as strong as Thuy Tinh. Thuy Tinh is louder than thunder, but Son Tinh is kinder than him. I like Son Tinh better because he listens to people. Thuy Tinh can be a good friend, too.',
      x=X('I think Son Tinh is as strong as Thuy Tinh. Thuy Tinh is louder than thunder, but Son Tinh is kinder than him. I like Son Tinh better because he listens to people. Thuy Tinh can be a good friend, too.', 'quan', 'A boy giving his honest opinion in class. Weighs both sides, then makes up his mind.'), need=4,
      must=[['(?:\\b(?:[a-z]+er|worse|more (?!(?:strong|loud|fast|kind|big|high|tall|brave|nice|good|bad|easy|hard|angry|happy|funny|smart) )[a-z]+) than\\b[\\s\\S]*?){2}', 'hai câu so sánh như louder than'], ['\\bbecause\\b', 'một lý do dùng because']])),
  quiz=[HEAR("The water isn't as high as yesterday.", ['Nước thấp hơn hôm qua.', 'Nước cao hơn hôm qua.', 'Nước cao bằng hôm qua.'], 0, 'minuong', "isn't as high as: không cao bằng.", 'Relieved, checking the river in the morning.'),
    MC('The villagers built a long ___ to keep the river out.', ['bridge', 'dike', 'road'], 1, 'Dân làng đắp một con đê dài để ngăn nước sông.', 'Cần ngăn nước sông tràn vào: dike là con đê.'),
    PIC(26, [26, 27, 28]),
    MC('My brother is as tall as my dad. Who is taller?', ['My brother', 'My dad', "They're the same height."], 2, 'Anh mình cao bằng bố mình. Ai cao hơn?', 'as tall as: cao bằng nhau.'),
    SPELL('storm', 'cơn bão', 'storm'),
    MC('Which one is right?', ['My bag is more heavy than yours.', 'My bag is heavier than yours.', 'My bag is heavier as yours.'], 1, 'Câu nào đúng?', 'heavy đổi y thành i, thêm -er: heavier.'),
    BUILD('Was she louder than thunder?', 'Giọng nàng có to hơn tiếng sấm không?', ['more'], 'queenie', 'Curious, asking about something she missed.'),
    HEAR("It's harder than I thought.", ["It's harder than I thought.", "It's hotter than I thought.", "It's harder than you thought."], 0, 'quan', 'harder là khó hơn, hotter là nóng hơn.', 'Pushing something heavy, groaning, half laughing.')],
  quiz2=[HEAR('Son Tinh got there earlier.', ['Sơn Tinh đến nơi sớm hơn.', 'Sơn Tinh đến nơi muộn hơn.', 'Sơn Tinh đến nơi cuối cùng.'], 0, why='earlier là sớm hơn.', d='Telling the result, pleased.'),
    MC('This hill is ___ than that one.', ['higher', 'more high', 'high'], 0, 'Ngọn đồi này cao hơn ngọn đồi kia.', 'high là tính từ ngắn, thêm -er thành higher.'),
    PIC(23, [23, 5, 34]),
    MC('The flood ___ fast, but the dike stopped it.', ['came', 'comed', 'come'], 0, 'Nước lũ tràn đến rất nhanh, nhưng con đê đã ngăn dòng nước lại.', 'came là dạng quá khứ của come.'),
    SPELL('thunder', 'sấm', 'thunder'),
    HEAR('We left before dawn.', ['We left before dawn.', 'We left before dinner.', 'We leave before dawn.'], 0, 'quan', 'left là dạng quá khứ của leave. dawn là lúc bình minh.', 'Tired but proud, telling a friend about an early trip.'),
    BUILD('My idea is better than yours.', 'Ý tưởng của mình hay hơn của bạn.', ['good'], 'queenie', 'Teasing a friend, playful.'),
    MC("The thunder was loud, but Mi Nuong's shout was even ___.", ['louder', 'loudest', 'more loud'], 0, 'Tiếng sấm to, nhưng tiếng hét của Mị Nương còn to hơn.', 'louder là dạng so sánh hơn của loud.')],
  chant=['Higher, higher! Up it goes!', "Quy's our boat! Off he rows!", 'Big waves! Louder thunder!', "Build that dike! Don't go under!"])

NHIP = ['Chanting to a drum, bouncy and playful. Land on the last word of the line.', 'Answering the first voice in the same beat, brighter and cheekier.']
for lv in (A, B): lv['chantx'] = [X(t, ('quan', 'queenie')[i % 2], NHIP[i % 2]) for i, t in enumerate(lv['chant'])]
# ---- lời của Quy: khen, gợi ý (dùng chung mọi tập)
KIEU = dict(n1='Kind and light, no disappointment at all.', n2='Kind and light, no disappointment at all.', hi='Bright and quick, glad to see the child.', rec='Inviting, handing over the turn.', done='Big happy finish, really proud of the child.')
PRAISE = {k: X(t, 'quy', KIEU.get(k, 'Short, sincere burst of joy. Different energy from the other praise lines.')) for k, t in KHEN.items()}
# ---- phần phụ huynh. can: câu con nói được. track: 8 câu phim cho 1 phút nghe [câu số, nhân vật, cử động, màu nền]. tonight: ba câu hỏi gắn với mưa, nước, núi
SUN, CORAL, ROSE, BLUE = '#ffc02e', '#ff9d87', '#ffb7c6', '#b9e4f5'
HOI, KHENB = 'A parent asking at home, relaxed and really curious.', 'Quy cheering for the family. Short and warm.'
Q = lambda en, vi, when, m, bg, o, pr, prv, act=None: dict(en=en, vi=vi, when=when, m=m, bg=bg, **({'act': act} if act else {}), s=[X(en, 'nar', HOI)], o=[[t, v, [X(t, ('quan', 'queenie')[i % 2], 'A child answering at home, natural, not reciting.')]] for i, (t, v) in enumerate(o)], pr=[pr, prv, [X(pr, 'quy', KHENB)]])
NHA = dict(
  a=dict(can=dict(en="It's raining.", vi='Trời đang mưa.', s=[X("It's raining.", 'queenie', 'Simply noticing it at the window, pleased to know the words.')]),
    track=[[0, 'quan', 'cheer', BLUE], [1, 'quy', 'shock', BLUE], [6, 'sontinh', 'up', SUN], [7, 'thuytinh', 'cheer', BLUE], [16, 'sontinh', 'wave', CORAL], [25, 'quy', 'talk', ROSE], [28, 'minuong', 'up', SUN], [32, 'thuytinh', 'sit', BLUE]],
    tonight=[Q('Is it raining?', 'Trời có đang mưa không?', 'Lúc nhìn ra cửa sổ', 'rain', BLUE, [('Yes, it is.', 'Có ạ.'), ("No, it isn't.", 'Không ạ.')], 'Good job!', 'Giỏi lắm!'),
      Q('What are you drinking?', 'Con đang uống gì đấy?', 'Lúc ăn cơm', 'queenie', SUN, [("I'm drinking water.", 'Con đang uống nước.'), ("I'm drinking milk.", 'Con đang uống sữa.')], 'Cheers!', 'Cụng cốc nào!', 'eat'),
      Q('What are you building?', 'Con đang xây gì đấy?', 'Lúc xếp gối, xếp hình', 'mountain', CORAL, [("I'm building a hill!", 'Con đang xây một ngọn đồi!'), ("I'm building a wall!", 'Con đang xây một bức tường!')], 'Wow! Can I help?', 'Ôi! Cho ba mẹ giúp nhé?')],
    tips=dict(grammar='Khi con đang chơi, ba mẹ hỏi “What are you doing?” để con kể việc mình đang làm.')),
  b=dict(can=dict(en='Being kind is better than being strong.', vi='Tốt bụng quý hơn khỏe mạnh.', s=[X('Being kind is better than being strong.', 'minuong', 'Something she has believed for a long time. Gentle and sure.')]),
    track=[[5, 'minuong', 'think', SUN], [7, 'thuytinh', 'cheer', BLUE], [10, 'sontinh', 'talk', SUN], [15, 'minuong', 'point', ROSE], [18, 'quan', 'clap', CORAL], [28, 'minuong', 'up', SUN], [32, 'thuytinh', 'sit', BLUE], [35, 'minuong', 'cheer', ROSE]],
    tonight=[Q('Do you like rainy days better?', 'Con có thích ngày mưa hơn không?', 'Lúc nhìn ra cửa sổ', 'rain', BLUE, [('Yes! I sleep better.', 'Có ạ! Con ngủ ngon hơn.'), ('No, I like sunny days better.', 'Không ạ, con thích ngày nắng hơn.')], 'That makes sense!', 'Con nói có lý đấy!'),
      Q('Which is heavier, the water or the rice?', 'Nước và gạo, thứ nào nặng hơn?', 'Lúc nấu cơm, đong mỗi thứ một cốc', 'rice', SUN, [('I think the water is heavier.', 'Con nghĩ nước nặng hơn.'), ('I think the rice is heavier.', 'Con nghĩ gạo nặng hơn.')], "Let's check!", 'Mình cùng thử nhé!'),
      Q("What's taller than our house?", 'Cái gì cao hơn nhà mình?', 'Lúc đi dạo', 'mountain', CORAL, [('A mountain is taller.', 'Ngọn núi cao hơn.'), ('That tree is taller.', 'Cái cây kia cao hơn.')], 'Good one!', 'Hay đấy!')],
    tips=dict(grammar='Ba mẹ đưa cho con hai quả cam rồi hỏi “Which is bigger?” để con so sánh.')),
  who=dict(nar='Người kể', sontinh='Sơn Tinh', thuytinh='Thủy Tinh', minuong='Mị Nương', king='Vua Hùng', rooster='Gà trống'),
  tip={'rain': 'Cong nhẹ đầu lưỡi lúc đầu. Cuối từ có âm n.', 'princess': 'Nhấn phần đầu: PRIN-cess.', 'hill': 'Cuối từ, đầu lưỡi chạm lợi trên.', 'wave': 'Cuối từ, răng trên chạm nhẹ môi dưới.', 'elephant': 'Nhấn phần đầu: EL-e-phant.', 'rooster': 'Nhấn phần đầu: ROO-ster.', 'boat': 'Bật nhẹ âm t ở cuối.', 'wall': 'Cuối từ, đầu lưỡi chạm lợi trên.', 'storm': 'Mím môi lại ở cuối từ.', 'tusk': 'Đọc đủ hai âm cuối s và k.', 'dawn': 'Mở miệng, tròn môi. Cuối từ có âm n.', 'flood': 'Bật nhẹ âm d ở cuối.', 'thunder': 'Đặt đầu lưỡi giữa hai hàm răng khi bắt đầu.', 'dike': 'Bật nhẹ âm k ở cuối.', 'rock': 'Bật nhẹ âm k ở cuối.', 'higher': 'Nhấn phần đầu: HIGH-er.', 'louder': 'Nhấn phần đầu: LOUD-er.', 'stronger': 'Nhấn phần đầu: STRONG-er.', 'better': 'Nhấn phần đầu: BET-ter.', 'rising': 'Nhấn phần đầu: RIS-ing.'},
  # vẽ theo 4 bước trong khung 8 6 258 184, mỗi bước một câu đang diễn ra
  draw=dict(title='Tranh đồi và sóng', steps=[
    dict(n='Ngọn đồi cao', en="I'm making a hill!", vi='Con đang vẽ một ngọn đồi!', s=[X("I'm making a hill!", 'quan', 'Drawing and talking, tongue out, pleased with it.')], d='<path d="M14 150C34 146 44 92 62 58c10-19 28-19 38 0 16 30 24 78 50 92"/><path d="M58 70c8 6 14-4 22 2s14-3 22 0"/>'),
    dict(n='Những con sóng', en='The water is rising.', vi='Nước đang dâng lên.', s=[X('The water is rising.', 'queenie')], d='<path d="M112 128c8-26 34-32 46-14-12-2-18 6-14 16 10 14 26 4 32-8 6-18 30-20 40-4-11-1-16 6-12 15 8 12 30 10 50-3"/><path d="M96 172c14-10 26-10 40 0s26 10 40 0 26-10 40 0 26 8 40 0"/>'),
    dict(n='Quy làm thuyền', en='Quy is our boat!', vi='Quy là chiếc thuyền của nhà mình!', s=[X('Quy is our boat!', 'queenie', 'Shouting it proudly over the waves.')], d='<path d="M166 92c4-28 58-28 62 0z"/><path d="M228 88c4-14 20-14 20-2 0 9-10 12-20 8"/><path d="M182 74c8 6 22 6 30 0"/><path class="dot" d="M241 84h.1"/>'),
    dict(n='Mưa rơi', en="It's raining.", vi='Trời đang mưa.', s=[X("It's raining.", 'queenie')], d='<path d="M126 24l-7 15M156 18l-7 15M186 26l-7 15M216 16l-7 15M246 28l-7 15M140 54l-6 13M28 22l-7 15"/>')]),
  find=dict(title='Trò tìm đồ đựng nước', note='Cốc, xô, bình hoa. Ai tìm thấy thì chỉ vào và nói:', w='water', vi='nước'))
TEN = dict(sontinh='Sơn Tinh', thuytinh='Thủy Tinh', minuong='Mị Nương', king='vua Hùng', elephant='con voi', rooster='con gà trống')
# ---- nghĩa của từ: chỉ ghi từ tập 1 chưa có, hoặc ở truyện này mang nghĩa khác (son, rose, like...)
NGHIA = '''
ahem|e hèm;along|theo cùng;looks|trông;singing|đang hát, đang gáy;angry|giận, tức giận;an elephant|một con voi;animals|những con vật;answer|câu trả lời;any|bất cứ;anybody|có ai, bất cứ ai;as|bằng, như;asks|hỏi
basket|cái giỏ;before|trước khi, trước;best|đẹp nhất;better|tốt hơn, ngon hơn, đẹp hơn;bigger|to hơn;blue|màu xanh dương;boat|cái thuyền;boats|những cái thuyền;breath|hơi thở;bring|mang đến
building|đang xây;built|đã xây (build);by|từng;cake|cái bánh;cakes|những cái bánh;cared|đã quan tâm (care);chair|cái ghế;cleaned|đã lau dọn (clean);cloud|đám mây;dad|bố;daughter|con gái;dawn|rạng sáng;deep|sâu
did|đã làm (do), đã (dùng để hỏi);dike|con đê;dikes|những con đê;dirt|đất;do|làm, có ... không;does|có ... không;dog|con chó;doing|đang làm;dress|cái váy
early|sớm;easier|dễ hơn;eating|đang ăn, ăn;eighteenth|thứ mười tám;elephant|con voi;elephant's|voi đang, của voi;elephants|những con voi;enough|đủ;every|mỗi, mọi;excuse|xin lỗi, này
fair|công bằng;fast|nhanh;faster|nhanh hơn;father|cha, bố;few|một vài;finding|việc tìm;fine|được thôi, ổn;floating|đang nổi trên nước;flood|trận lũ;friend|người bạn;full|no, đầy
game|trò chơi;gets|đến, dậy;getting|đang trở nên;gifts|những món quà;goes|đi, về;got|có, đã có, đã trở nên (get);grab|lấy nhanh;grandpa|ông;guess|đoán;guys|các cậu
had|đã có (have);harder|khó hơn, to hơn;he'll|anh ấy sẽ;hears|nghe thấy;hi|xin chào;hides|trốn;higher|cao hơn;hill|ngọn đồi;hill's|ngọn đồi đang;hills|những ngọn đồi
hmm|ừm;home|nhà, về nhà;homework|bài tập về nhà;horses|những con ngựa;huh|hả;if|nếu;is sleeping|đang ngủ;isn't|không phải, không;isn't playing|đang không chơi
keep|giữ;kites|những con diều;know|biết;late|muộn;later|sau đó, muộn hơn;let|để, cho phép;listened|đã lắng nghe (listen);listens|lắng nghe;live|sống;looking|đang nhìn;lord|vị thần, chúa tể;lords|những vị thần;louder|to hơn;lovely|hay thật, dễ thương
making|đang tạo ra;manes|những cái bờm;marries|cưới;marry|cưới, kết hôn;meet|gặp;mi|Mị (Mị Nương);minutes|phút;mmm|ưm, ngon quá;more difficult|khó hơn;morning|buổi sáng;mountains|vùng núi, những ngọn núi
next|sau, tiếp theo;nine|chín;nobody|không ai;nobody's|không ai;nuong|Nương (Mị Nương);ok|được rồi;open|mở;other|người kia, cái kia;own|của riêng mình;painting|đang sơn;pairs|những cặp, những đôi
paper|giấy;pizza|bánh pizza;poorest|nghèo nhất;prince|hoàng tử;princess|công chúa;prize|phần thưởng;push|đẩy;questions|những câu hỏi;rained|đã mưa (rain);raining|đang mưa;rainy|mưa, có mưa
ready|sẵn sàng;right|phải không, đúng;rise|dâng lên, cao lên;rising|đang dâng lên, đang cao lên;rocks|những hòn đá;rooster|con gà trống;rooster's|của con gà trống;roosters|những con gà trống
safe|an toàn;scared|sợ;sea|biển;season|mùa;she's|cô ấy, cô ấy là, cô ấy đang;she's singing|cô ấy đang hát;shh|suỵt;shouts|hét to;sing|gáy, hát;sitting|đang ngồi
sleep|giấc ngủ, ngủ;sleeping|đang ngủ;song|tiếng gáy, bài hát;sound|âm thanh;spurs|những cái cựa;started|đã bắt đầu (start);starts|bắt đầu;sticky|dẻo, dính (sticky rice: xôi);stopping|đang dừng lại;stops|tạnh, dừng lại
storm|cơn bão;strange|lạ;summer|mùa hè;sunrise|lúc mặt trời mọc;taller|cao hơn;tan|Tản (núi Tản Viên);teeth|những cái răng;test|thử thách;the princess|nàng công chúa;the rooster|con gà trống
thinking|đang suy nghĩ;thought|đã nghĩ (think);thuy|Thủy (Thủy Tinh);tie|hòa nhau;tinh|Tinh (Sơn Tinh, Thủy Tinh);tiny|bé tí;tired|mệt;together|cùng nhau, lại với nhau;top|đỉnh;tusk|ngà voi;tusks|những cái ngà
um|ừm;umbrella|cái ô;vien|Viên (núi Tản Viên);view|phong cảnh;wake|đánh thức;wakes|thức dậy;wall|bức tường;wasn't|đã không, lúc đó không (be);watch|xem này;water's|nước đang
wave|con sóng;waves|những con sóng;we'll|chúng ta sẽ;we're|chúng ta là, chúng ta đang, chúng ta;went|đã đi, đã về (go);went up|đã dâng lên (go up);wet|ướt;wetter|ướt hơn;where's|ở đâu;who'll|ai sẽ;who's|ai đang;winning|đang thắng;worse|tệ hơn;year|năm;you're|bạn là, bạn đang, bạn;yummy|ngon quá
back|trở lại, trả lại (give back);can|có thể, được phép;come|đến, nào (come on);ever|mọi khi, từ trước đến nay;fly|thả (diều), bay;get|lên (get on), có được, ngủ (get some sleep);great|tuyệt, hay ghê;he's|anh ấy là, anh ấy đang, cậu ấy;her|cô ấy, của cô ấy;him|anh ấy, ông ấy;hush|Hush (tên đám mây);i'm|mình là, đang
it's|nó là, nó đang, trời đang;i've|mình đã, mình có;kept|đã khiến (keep);like|giống như;lives|sống;look|trông, nhìn;more|thêm, nữa;one|người, một, cái;people|người dân;rose|đã dâng lên (rise);so|vậy, vì vậy, quá;some|một ít, vài
son|Sơn (Sơn Tinh);still|vẫn;stronger|khỏe hơn, mạnh hơn;took|đã hít (take);too|quá, cũng;trays|những cái mâm;well|ừm, à;
about|về, khoảng, vì;after|sau, sau khi, đuổi theo;all|tất cả, suốt, hoàn toàn;are|là, thì, đang, có (there are);at|ở, tại, vào, lúc, về phía;awake|thức, tỉnh giấc;be|là, thì, ở, trở thành;came|đã đến (come), đã mọc lên (come up);
coming|đang đến, đang nổi lên (coming up);could|đã có thể (can);first|đầu tiên, trước;for|cho, đối với;gave|đã cho, đã giao, đã trả lại (give);go|đi, về;good|tốt, giỏi, ngon;he|cậu ấy, anh ấy, ông ấy, nó;
help|giúp, cứu với;hundred|trăm, một trăm;is|là, đang, ở, có (there is);king's|nhà vua đang;little|bé nhỏ, em (little brother);no|không, không có;of|của, trong số;on|ở trên, lên, nào (come on), chờ đã (hold on);
our|của chúng ta, của chúng tôi;rice|cơm, gạo, lúa;see|nhìn thấy, gặp;stop|dừng lại, ngừng, ngăn cản;take|lấy, cầm, mang theo;that's|đó là, thế đấy, đúng rồi;the|(chỉ người hoặc vật đã biết);them|họ, chúng;
then|sau đó, vậy thì;to|đến, để, (đứng trước động từ);up|lên trên, dậy, mọc lên;wanted|đã muốn (want);was|đã là, đã, lúc đó đang (be);we|chúng ta, chúng tôi;were|đã là, đã, lúc đó đang (be);what|cái gì, nào, thật là;
will|sẽ, ý muốn;with|với, cùng, bằng, có;worked|đã làm việc (work);yes|có, đúng vậy, đồng ý;you|bạn, các bạn;
ha|ha (tiếng cười);hey|này;not|không;only|chỉ, mới có;ooh|ồ;quick|nhanh;uh|ôi;uh oh|ôi thôi;
whoa|ôi chà'''
NHIEU = lambda T: [t.lower().replace('’', "'").strip(" .!?") for t in T]
if __name__ == '__main__':
    ep = doc(f'{CO}/{MA}.json'); phim = [b[l][0] for c in ep['scenes'] for b in c['beats'] for l in 'ab']; muc = (A, B)
    T = phim + [p['t'] for l in muc for p in l['read']['pages']] + [w['w'] for l in muc for w in l['words']] + [w for l in muc for w in l['sound']['tail']['words']]
    T += [x['t'] for l in muc for x in l['speak']['lines']] + [w['s'] for l in muc for w in l['words']]  # em chạm từng từ để nghe
    hai = {t for x in phim for t in re.findall(r"[a-z]+-[a-z]+", x.lower())}; ngan = {t for l in muc for q in [*l['quiz'], *l['grammar']['items'], *l['read']['qs']] if q['k'] == 'mc' for t in NHIEU([q['o'][q['a']]]) if len(t.split()) < 3}  # từ có gạch nối và đáp án ngắn: app đọc cả cụm một lần
    ws = sorted(set(tu_trong(T)) | {t.replace('-', ' ') for t in hai} | ngan); cu = doc(f'{CO}/ep01.lesson.json')['vi']; moi = dict(x.strip().split('|') for x in NGHIA.replace('\n', ';').split(';') if '|' in x); vi = {w: v for w in ws for v in [moi.get(w) or cu.get(w)] if v}
    ghi(dict(a=A, b=B, praise=PRAISE, names=TEN, lines=L, dien=D, vi=vi, parent=NHA), f'{CO}/{MA}.lesson.json'); ghi(ws, f'{CO}/{MA}.words.json')
    thieu = [w for w in ws if w not in vi]; print(len(ws), 'từ,', len(L), 'câu cần thu,', len(D), 'câu có chỉ đạo giọng;', 'thừa nghĩa:', [w for w in moi if w not in ws]); print('Còn thiếu nghĩa: ' + ', '.join(thieu) if thieu else 'Từ nào cũng có nghĩa.'); print('Chưa có chỉ đạo:', [L[k][0] for k in L if k not in D])
