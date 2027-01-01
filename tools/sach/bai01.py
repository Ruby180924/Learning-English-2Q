"""Tranh cho các bài học tập 1 (Từ mới, gọi với Gióng, Quy đồng hành, bài hát, trận gặp Hush, trò ghép câu, màn khen).
Mã bắt đầu bằng b:  python3 ve.py btu_trong bqu   hoặc cả đợt: python3 ve.py bai1
M: vẽ mới (khổ, lời tả, ảnh kèm). S: sửa từ một hình đã vẽ (ảnh gốc, lời tả thay đổi) để hai hình chồng khít lên nhau."""
from canh01 import LANG,LO,DONG,BAO
GAN=" The single subject fills the centre of the picture and stays inside the middle half of the width; left and right edges are only soft blurred background, so that the picture can be cropped to a square."
DUNG=" Portrait composition."
M={
# thẻ từ
'tu_trong':('n',LANG,"QUAN stands behind a large ancient bronze Dong Son drum (squat, flat round top engraved with a many-pointed star and rings of flying birds) and lifts a wooden mallet with a red cloth head high, about to strike it, laughing. The drum is the hero of the picture, big and golden, in the lower centre."+GAN,'d00'),
'tu_lang':('n',LANG,"Lovely view from slightly above of one small Vietnamese village: a cluster of five thatched houses around a pond with pink lotus, a bamboo gate, a buffalo, thin cooking smoke, green rice paddies behind, morning sun. No people in the foreground. The cluster of houses sits in the centre."+GAN,'d10'),
'tu_ngua':('n',LANG,"One strong, beautiful chestnut-brown living horse (not iron, no armour) with a thick dark mane stands proudly on a grassy river dyke, head high, powerful neck and legs, seen three-quarters from the front, whole body visible, morning sunlight."+GAN,''),
'tu_com':('n',LANG,"LITTLE GIONG sits on a straw mat hugging a very big blue-and-cream bowl heaped with fluffy steaming white rice, a wooden spoon full of rice in his right hand in front of his smiling mouth, cheeks round with happiness. The heap of white rice is very large and very clear."+GAN,'d30'),
'tu_lua':('n',LANG,"A bright campfire burning on a ring of stones in the village yard at dusk: tall lively orange and yellow flames, glowing logs, sparks rising into the blue evening. Queenie and Quy far behind, small and out of focus, warm their hands. The fire is the hero of the picture."+GAN,''),
'tu_tre':('n',LANG,"A few very tall green bamboo stems with fresh leaves rise from the ground to the top of the picture, seen from a low angle, sun rays between the leaves; at the foot QUY the golden turtle stands small, looks up in wonder, to show how tall the bamboo is."+GAN,''),
'tu_nui':('n',LANG,"One majestic green mountain with a clear pointed peak in the centre, a ring of white clouds around its shoulder, rice paddies and a river below, clear morning sky. In the lower centre, small and seen from behind, QUAN and QUY on a grassy rise, Quan shading his eyes with one hand to look at the mountain."+GAN,''),
'tu_anhhung':('n',LANG,"YOUNG HERO GIONG in iron armour with red headband stands facing us on a hill, fists on his hips, confident kind smile, red cape and headband flying, golden sunrise right behind him like a halo. Waist-up to knees."+GAN,'d36b'),
'tu_giac':('n',DONG,"Three INVADER soldiers from the cast sheet (funny, grumpy, plum-coloured leather armour, round shields, spears pointing straight up) march towards us in step across the dusty field, the chubby one in front in the centre scowling. Comic, not frightening, no blood."+GAN,'phu'),
'tu_ren':('n',LO,"The BLACKSMITH from the cast sheet stands at his anvil, a big hammer raised high above his shoulder, holding a glowing orange iron bar on the anvil with tongs; concentrated, proud; furnace glowing behind him."+GAN,'phu d23'),
'tu_giap':('n',LO,"Young hero Giong's empty iron armour displayed on a simple wooden stand in the forge: dark iron scales, round shoulder plates, gold sun disc on the chest, red cloth underneath and a red cape; warm firelight glinting along the edges. Nobody wears it, no person in the picture."+GAN,'d33'),
'tu_roi':('n',LO,"One long straight heavy iron rod (a plain round dark-metal fighting staff with two thin gold rings at each end, no blade, no point) lies diagonally across a stone anvil, its one end still glowing orange, sparks flying. The rod is complete from end to end and very clear. No people."+GAN,'d23'),
'tu_mat':('n',"Setting: soft purple evening sky above a quiet ancient Vietnamese village.","HUSH the small lilac cloud creature from the attached frame floats in the centre, cheeks puffed, sucking in a swirling ribbon of glowing golden sparkles; the sparkles fade to nothing as they reach his mouth. On the left a golden bird made of light is half gone: its tail is already dissolving into dust. Feeling of something vanishing."+GAN,'d46'),
# gọi hình với Gióng
'gb':('d',LANG,"Video-call portrait: LITTLE GIONG stands close, seen from the chest up, looking straight into the camera with a friendly curious closed-mouth smile, eyes at about 40 percent of the picture height, head in the centre and fully inside the frame with air above his hair. Behind him, out of focus, the village yard and the big dark iron horse with red mane looking over his shoulder."+DUNG,'d24'),
'gl':('d',"Setting: green top of Soc Mountain above a sea of pink clouds at golden sunrise.","Video-call portrait: YOUNG HERO GIONG, wearing his simple brown cloth tunic and red headband like in the attached frame, seen from the chest up, looks straight into the camera with a warm closed-mouth smile, eyes at about 40 percent of the picture height, head in the centre and fully inside the frame with air above his hair. Behind him, out of focus, the big dark iron horse with red mane."+DUNG,'d54'),
# Quy đồng hành
'qu':('n',LANG,"QUY the golden turtle alone, whole body, stands upright facing us in the exact centre of a sunny village yard, arms relaxed at his sides, friendly closed-mouth smile, big teal eyes looking at us. The background is very soft and blurred: warm thatch, bamboo and light. Quy is about 70 percent of the picture height, feet visible."+GAN,'d45'),
# hát quanh trống
'ha':('n',LANG,"Festive morning in the village yard with coloured paper lanterns without writing and yellow bamboo. In the centre a large ancient bronze Dong Son drum (flat round top with a star). QUY stands on top of the drum in the middle, QUAN stands left of it and QUEENIE right of it, very close to the drum. All three look at us with closed-mouth smiles, arms at their sides, ready to start a song. Compact group: all three and the drum fit in the middle 60 percent of the width."+GAN.split(';')[0]+'.','d64'),
# màn khen
'kh':('n',LANG,"QUAN, QUEENIE and QUY celebrate together in the sunny village yard: seen from the knees up, close together, arms half raised, big delighted open smiles, looking straight at us, golden petals floating in the air. Compact group in the centre."+GAN,'d47'),
# trận gặp Hush
'hu':('n',"Setting: grassy top of Soc Mountain under a dark violet stormy evening sky, sea of dim clouds below.","HUSH, the cloud creature of the attached frame, is now huge, dark slate-purple and grumpy, and fills the upper right two thirds of the sky, cheeks bulging, faint golden sparkles glowing inside his body. In the lower left QUAN, QUEENIE and QUY stand small together, seen from behind three-quarters, brave, Quan pointing up at Hush. Playful, not horrifying. The whole group and Hush's face stay inside the middle 70 percent of the width.",'d46'),
# cảnh còn thiếu của phim mức Intermediate (các nhịp khác dùng lại cảnh đã vẽ)
'm01':('n',BAO,"QUAN and QUEENIE stand on both sides of the large bronze drum and bend over its flat top together, discovering it: Quan (left) points at the star in the middle with amazed eyes, Queenie (right) follows the ring of birds with one finger. Both faces clearly visible, turned three-quarters to us, both mouths closed in a smile. Only these two children, no turtle, no cloud.",'d05'),
'm15':('n',LO,"The BLACKSMITH from the cast sheet stands on the left with his arms wide in astonishment, face turned three-quarters to us, mouth closed under his moustache, looking up at the finished huge dark IRON HORSE with red mane which towers on the right.",'phu d25'),
'm22':('n',DONG,"Three INVADER soldiers from the cast sheet run away towards us in comic panic, arms up, helmets slipping, shields dropped; the chubby one in front in the centre, big scared eyes, mouth closed tight. Far behind them, small, the iron horse breathes a long stream of fire. Funny, no one is hurt.",'phu d38'),
'm30':('n',LANG,"Morning after the battle: QUEENIE (left) and QUAN (right) walk slowly side by side towards us on a path between tall golden-yellow bamboo, talking; both seen from the waist up, faces turned a little to each other, mouths closed in a warm thoughtful smile. Village roofs behind.",'d63'),
}
O="a picture divided into a strict 2 by 2 grid of four equal panels (each 768x512), with no gap, no lines and no borders between panels, each panel its own picture with the same soft blurred sunny village-yard background. In every panel the same single character, whole body, centred in the panel, same size (about 75 percent of the panel height), nothing cut off. "
AI={'quan':("QUAN",'d44'),'quee':("QUEENIE",'d43'),'giong':("YOUNG HERO GIONG, in his simple brown cloth tunic, red sash and red headband, barefoot, without armour, like in the attached frame",'d32'),'quy':("QUY the golden turtle",'d45'),'ngua':("the big dark IRON HORSE with red mane, armour plates and gold sun disc of the attached frame, without rider",'d25')}
BO={'1':"Top left: stands relaxed, facing us, friendly smile. Top right: walks happily towards the right. Bottom left: runs fast towards the right, dust at the feet. Bottom right: jumps high in the air with joy.",
'2':"Top left: flies through the blue sky above small clouds, body stretched out like a superhero, no wings. Top right: sleeps soundly on the ground on a straw mat, eyes closed, at blue moonlit night. Bottom left: eats happily from a big bowl of white rice. Bottom right: dances, one leg and both arms up, petals in the air.",
'3':"Top left: sad and embarrassed, shoulders down, shaking the head, cannot do it. Top right: cheers with both arms up, eyes closed with joy. Bottom left: waves one hand at us with a big smile. Bottom right: thinks hard, one hand on the chin, looking up."}
NG={'1':BO['1'].replace('stands relaxed, facing us, friendly smile','stands calmly, three-quarters to us').replace('jumps high in the air with joy','jumps over a low bamboo fence'),
'2':BO['2'].replace('body stretched out like a superhero','legs galloping in the air').replace('on a straw mat','lying down with folded legs').replace('eats happily from a big bowl of white rice','eats fresh green grass from a basket, head down').replace('one leg and both arms up','rearing playfully on the hind legs')}
for a,(ten,kem) in AI.items():
    for k,t in (NG if a=='ngua' else BO).items(): M[f'{a}{k}']=('n','',f"{O}Character: {ten}. {t}",kem)
VI="Output exactly the same picture, same size, same framing, same background, same light, same body: nothing may move or change except the following. "
S={
'tu_trongp':('tu_trong',"the mallet has just struck the centre of the drum top: Quan's arms are down, the mallet touches the star, his mouth is open in a shout of joy, a small ring of golden light and dust jumps from the drum"),
'tu_nguap':('tu_ngua',"the horse has lifted one front hoof and turned its head a little towards us, ears pricked, mane and tail blown by the wind"),
'tu_comp':('tu_com',"the spoon is now in his mouth, his eyes are closed with delight and his cheeks are full"),
'tu_luap':('tu_lua',"the flames have a different wave shape and lean slightly to the other side, new sparks are rising"),
'tu_anhhungp':('tu_anhhung',"he has raised his right fist to the sky, mouth open in a proud cheer, cape blown in a different wave"),
'tu_giacp':('tu_giac',"the soldiers are in the next phase of their marching step, opposite legs forward, helmets a little lower"),
'tu_renp':('tu_ren',"the hammer has just struck the glowing bar on the anvil, arm down, a fan of bright sparks flying"),
'tu_matp':('tu_mat',"the golden bird of light is now gone except for a few last sparkles near Hush's mouth, and Hush's eyes are closed in satisfaction, mouth shut, cheeks full"),
'gbv':('gb',"1","The boy's eyes are gently closed, as in a natural blink. His mouth is wide open, speaking the sound 'ah', friendly."),
'glv':('gl',"1","The young man's eyes are gently closed, as in a natural blink. His mouth is open, speaking the sound 'ah', friendly."),
'gbp':('gb',"the boy waves happily with one raised open hand next to his head and laughs; his head has tilted a little"),
'glp':('gl',"the young man waves with one raised open hand next to his head, with a big smile; his head has tilted a little"),
'quv':('qu',"1","The turtle's eyes are gently closed, as in a natural blink. His mouth is wide open, speaking the sound 'ah', friendly."),
'quh':('qu',"Quy jumps for joy: both arms up, mouth open laughing, eyes happy, feet just off the ground"),
'qun':('qu',"Quy thinks hard: one hand on his chin, head tilted, eyes looking up to the side, mouth closed"),
'quc':('qu',"Quy points with one arm to the right side of the picture, looking at us, encouraging open smile, other hand on his hip"),
'hav':('ha',"1","All three characters have their eyes open and happy and their mouths wide open, singing the sound 'ah'."),
'hap':('ha',"all three hop and clap: Quan and Queenie have jumped a little off the ground with both hands clapping above their heads, Quy has both arms up, mouths open singing"),
'khp':('kh',"they have jumped: arms stretched up high, fists and open hands in the air, eyes closed with laughter, petals in other places"),
'hu2':('hu',"2","Hush has shrunk to half his size, his colour is now a lighter lilac, his face is surprised and unsure; the sky behind has become brighter violet with some warm light at the horizon; Quan, Queenie and Quy stand in the same place"),
'hu3':('hu2',"2","Hush is now small, soft white and smiling shyly with pink cheeks, floating at the same spot; the sky is clear and golden, sunrise light over white clouds; Quan, Queenie and Quy stand in the same place, arms raised, cheering"),
'hup':('hu',"Hush flinches as if tickled: eyes squeezed shut, mouth open in a round 'oh', body squashed a little, a burst of golden sparkles leaves his mouth"),
'm01v':('m01',"1","Both children's eyes are gently closed, as in a natural blink, and both mouths are open, speaking the sound 'ah'."),
'm15v':('m15',"1","The blacksmith's eyes are gently closed, as in a natural blink, and his mouth is open, speaking the sound 'ah'."),
'm22v':('m22',"1","The eyes of all three soldiers are closed and the mouth of the chubby soldier in front is wide open, shouting 'ah'."),
'm30v':('m30',"1","Both children's eyes are gently closed, as in a natural blink, and both mouths are open, speaking the sound 'ah'."),
'm20':('>d34',"1","The mother's mouth is now closed in a proud smile, and the young man's mouth is open, speaking gently the sound 'ah'. All eyes stay open as they are."),
'm33':('>d68',"1","The boy's mouth is now closed, and the golden turtle's mouth is wide open, calling out, its eyes wide. All other eyes stay as they are."),
}
DOT={'bai1':' '.join('b'+k for k in M if k.startswith('tu_') or k in('gb','gl','qu','ha','kh','hu')),
'bai2':' '.join('b'+k for k in S if k[0]!='m'),
'bai4':' '.join('b'+k for k in [*M,*S] if k[0]=='m'),
'bai3':' '.join('b'+a+k for k in '123' for a in AI if a+k in M)}
