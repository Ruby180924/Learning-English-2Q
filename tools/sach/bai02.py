"""Tranh cho các bài học tập 2, cùng cách ghi với bai01.py. Mã vẽ bắt đầu bằng b2-: python3 ve.py bai2a (hình mới) bai2b (hình sửa)
Thẻ từ nào đã có trong cảnh truyện thì dùng lại cảnh truyện (bảng TU2 trong bai.py), ở đây chỉ vẽ phần còn thiếu."""
import canh02 as c
GAN=" The single subject fills the centre of the picture and stays inside the middle half of the width; left and right edges are only soft blurred background, so that the picture can be cropped to a square."
QUY=c.QUY
M={
'2-tu_ga':('n',c.CUNG,f"THE GOLDEN ROOSTER alone, big in the centre, stands proudly on a low grey stone post, chest out, beak closed, seen three-quarters from the front, whole body visible including the golden spurs; morning sun. No people."+GAN,'2-mau'),
'2-tu_thuyen':('n',c.NANG,"Close low-angle view at the water line: one carefully folded plain white PAPER BOAT (classic origami boat) floats in the centre on the calm blue river among tiny ripples and a few lotus leaves; behind it, out of focus, QUEENIE crouches on the bank and watches it, delighted. The paper boat is the hero of the picture, big and very clear, with no writing on it."+GAN,''),
'2-tu_mua':('n',c.MUA,f"Heavy rain falls in the village yard: thick clear raindrops, big splashes in a puddle, rain running from the thatched roof. In the centre QUEENIE stands at a small open wooden window of a thatched house, holds one open hand out into the rain and smiles, mouth closed. The rain is the hero of the picture, very clear."+GAN,'2-00'),
'2-tu_congchua':('n',c.CUNG,"MI NUONG alone, from the knees up, stands in the centre of the courtyard, hands gently folded, kind intelligent closed-mouth smile, looking at us, feathers and ribbon moving in a light wind."+GAN,'2-mau'),
'2-tu_tuong':('n',c.NANG,"A solid new WALL of large rounded grey stones and earth stands across the middle of the picture, about chest high, well built and very clear; QUAN and QUEENIE stand right behind it in the centre with their arms leaning on top of the wall, proud closed-mouth smiles."+GAN,'2-63'),
'2-tu_sam':('n',c.LU,"Dark violet-blue storm sky above the village on the hill: one huge bright zigzag bolt of lightning splits the clouds in the centre and glowing golden rings of sound spread out from it, the clouds lit from inside. Powerful and beautiful, not frightening. No people."+GAN,'2-36'),
'2-gq':('d',c.MUA.replace('in heavy rain','after the rain'),f"Video-call portrait: {QUY} hides behind a leafy green bush, seen from the chest up, leaves partly in front of his shoulders but not in front of his face, looks straight into the camera with a conspiratorial closed-mouth smile, eyes at about 40 percent of the picture height, head in the centre and fully inside the frame with air above. Far behind him, out of focus, THE GOLDEN ROOSTER walks past. Portrait composition.",'2-mau 2-05'),
'2-gt':('d',c.DE,"Video-call portrait: THUY TINH stands close, seen from the chest up, looks straight into the camera with a slightly shy, sorry closed-mouth smile, eyes at about 42 percent of the picture height, head with the whole blue wave crest in the centre and fully inside the frame with air above. Behind him, out of focus, the finished dike and the calm river in soft evening light. Portrait composition.",'2-mau 2-61'),
}
S={
'2-gqv':('2-gq','1',"The turtle's eyes are gently closed, as in a natural blink. His mouth is wide open, speaking the sound 'ah', friendly."),
'2-gtv':('2-gt','1',"The young man's eyes are gently closed, as in a natural blink. His mouth is open, speaking the sound 'ah', friendly."),
'2-gqp':('2-gq',"the turtle waves with one raised open hand next to his head and laughs; his head has tilted a little"),
'2-gtp':('2-gt',"the young man waves with one raised open hand next to his head, with a relieved smile; his head has tilted a little"),
'2-tu_gap':('2-tu_ga',"the rooster stretches his neck up and crows with his beak wide open, eyes closed, wings slightly lifted, a small ring of golden light leaves his beak"),
'2-tu_thuyenp':('2-tu_thuyen',"the paper boat has tipped slightly to the other side on a ripple and drifted a tiny bit, the ripples are in other places"),
'2-tu_samp':('2-tu_sam',"the lightning bolt is gone, the clouds are only softly lit from inside, darker, the golden rings have spread wider and are fading"),
}
DOT={'bai2a':' '.join('b'+k for k in M),'bai2b':' '.join('b'+k for k in S)}
