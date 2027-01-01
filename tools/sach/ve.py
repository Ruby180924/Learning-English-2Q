"""nhờ ChatGPT (Codex CLI đã đăng nhập) vẽ cảnh: d<cảnh> là hình gốc, v<cảnh> là hình nhắm mắt và đổi khẩu hình, p<cảnh> là tư thế nửa giây sau.
  python3 ve.py d14 v14 p14     cần dmau.png (bảng nhân vật, đổi từ tuthe/dmau.webp) nằm trong ve/"""
import subprocess,sys,os,shutil,glob,time,re
from concurrent.futures import ThreadPoolExecutor
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ve')      # ảnh vẽ mới ra đây, xem rồi đổi sang webp bỏ vào tuthe/
os.makedirs(S,exist_ok=True)
STY={'c':"""STYLE: exactly the style of the attached character sheet: hand-painted graphic novel for adults, confident expressive ink linework of varying weight, rich gouache and watercolour, realistic anatomy, natural human proportions, subtle real emotion in the eyes, cinematic light with deep shadows and warm highlights, atmospheric depth, visible paper grain and brush texture. Not 3D, not chibi, not anime.""",
'd':"""STYLE: exactly the style of the attached 3D character lineup: a finished frame from a big-budget computer-animated family feature film. Same rounded stylised 3D characters with large heads and big expressive eyes, smooth sculpted CGI surfaces, groomed hair, woven cloth, subsurface skin, volumetric golden light, shallow depth of field, richly detailed 3D sets, filmic grading. Strong readable emotion and acting. No ink lines, no brush texture, no paper, not a painting, not photorealistic people."""}
W="Setting: ancient Vietnamese village of the Hung Kings era, Red River delta: thatched stilt-and-earth houses with curved palm-leaf roofs, packed-earth yard, bamboo groves, lotus pond, rice paddies, clay jars, woven bamboo trays. No Chinese or Japanese architecture."
# id: (khổ c, mô tả, chỗ trống)
SH={
'10':"Wide establishing shot at golden early morning: the village of Phu Dong by a lotus pond, mist over rice paddies, smoke rising from thatched roofs. In the middle distance, in a small yard, the MOTHER sits on a low bench beside LITTLE GIONG, who sits on a mat. Keep the upper left calm sky.",
'11':"The MOTHER sits on the doorstep holding an empty blue-and-cream clay bowl in her lap, looking at LITTLE GIONG with patient, aching love; LITTLE GIONG sits near her, silent, looking at the ground. QUAN, QUEENIE and QUY peek curiously from behind a big clay jar in the background. Keep the lower left simple and uncluttered.",
'12':"LITTLE GIONG sits cross-legged on a straw mat on the ground (he is three and cannot stand or walk). QUEENIE kneels down to his eye level with a warm, curious smile, hand on her knee; LITTLE GIONG looks back with huge serious eyes, mouth closed. Queenie on the left, Giong on the right. Keep the upper right background simple (soft bamboo leaves).",
'13':"Medium shot: the MOTHER on the right, turned three-quarters to us, speaking softly with a sad brave smile, one hand resting on LITTLE GIONG's shoulder; he sits below her looking at a small wooden ball. QUAN listens at the far left edge, his smile fading. Keep the upper left area simple, dark thatch.",
'14':"Intimate close shot: the MOTHER bends down, face level with LITTLE GIONG, her open palm gently held on his cheek, her eyes shining with hope, her lips just parted. Giong is completely silent: his lips are closed, his eyes serious and searching, no smile. Mother's face on the left, Giong's on the right. Keep the top right area simple, warm and blurred.",
'15':"Extreme intimate close-up: LITTLE GIONG, eyes closed, silently leans his round cheek into his mother's open palm. Only his face, her hand and sleeve. Golden light on his lashes. Deep silent tenderness. No other people.",
'16':"Dramatic shot: the ENVOY of the king (the sixth character of the sheet: a man in his forties with moustache and goatee, golden headband with brown feathers, dark red robe with bronze drum motifs and round bronze breastplate. The seventh character (young warrior in iron armour) does NOT appear in this picture) reins in a dusty horse at the bamboo village gate, one arm raised, calling out urgently, cloak flying, dust and low storm light behind him, villagers turning in alarm, distant smoke on the horizon. Envoy on the right half. Keep the upper left sky simple.",
'17':"Tight close-up of LITTLE GIONG's eyes and face: he has just lifted his head from his mother's palm (her hand still hovering at the edge of the frame) and looks straight past us with sudden, fierce, ancient clarity; the warm light reflects in his irises. Electric moment.",
'18':"Heroic low-angle shot: LITTLE GIONG stands up for the first time in his life, feet planted on the earth, small fists closed, chin up, speaking aloud with total conviction; wind lifts dust, leaves and his red bib, a shaft of golden sunlight breaks through storm clouds right behind him like a halo. Behind and below, out of focus: his MOTHER with her hands to her mouth, QUAN and QUEENIE astonished. Giong in the centre and lower part. Keep the top quarter as open luminous sky.",
'19':"The MOTHER on her knees hugs LITTLE GIONG tightly, tears of joy, eyes closed, laughing and crying at once, her face against his; QUEENIE beside them catches a falling clay bowl just in time. Sunlight pouring in.",
'20':"The ENVOY (the sixth character of the sheet: a man in his forties with moustache and goatee, golden headband with brown feathers, dark red robe with bronze drum motifs and round bronze breastplate. The seventh character (young warrior in iron armour) does NOT appear in this picture) kneels on one knee in the yard before LITTLE GIONG, man and child at the same height; the boy lifts one arm and commands calmly, the envoy looks up in awe. Giong on the left, Envoy on the right. QUAN and QUY peek from behind the bamboo gate. Keep the upper right area simple.",
'21':"LITTLE GIONG in the foreground, seen from behind and slightly to the side, raises a wooden spoon like a warrior's staff. Rising in the sky before him, formed from smoke, embers and golden light, is his vision: a colossal iron horse rearing with glowing eyes and a giant warrior in iron armour. Awe-inspiring scale. Keep the lower strip simple dark ground.",
'22':"The ENVOY (the sixth character of the sheet: a man in his forties with moustache and goatee, golden headband with brown feathers, dark red robe with bronze drum motifs and round bronze breastplate. The seventh character (young warrior in iron armour) does NOT appear in this picture), standing, bows his head gravely and turns to leave through the gate; QUAN, QUEENIE and QUY run eagerly after him, looking back with excitement, dust at their heels; LITTLE GIONG and his MOTHER watch from the yard, his spoon lowered into the bowl. Warm afternoon light.",
'36':"Epic heroic shot: YOUNG HERO GIONG rides a huge black iron warhorse that breathes a torrent of fire, leaping over a burning bamboo field, iron staff raised, red headband and cloth streaming, embers and smoke everywhere, sunset sky, villagers' tiny banners far below. Enormous energy, diagonal composition. No gore.",
'bia':"BOOK COVER illustration, breathtaking: in the foreground, seen from behind, tiny LITTLE GIONG in his red bib stands alone on a grassy dyke; before him, towering to fill the sky, built out of sunset clouds and embers, YOUNG HERO GIONG on a colossal iron horse breathing fire. Village roofs, bamboo and lotus pond below. Emotional scale contrast between child and legend. Keep the lowest quarter darker and simple.",
}
DOC={'18','36','bia'}
MAU="""Create ONE image, landscape 1536x1024: a 3D CHARACTER LINEUP for a big-budget computer-animated family feature film, upgrading the simple toy characters in the first three attached pictures into film-quality CGI. Keep their charm and identity (large round head about one third of body height, big round brown eyes, same hair, same clothes, same colours), but make them alive: sculpted cheeks, eyelids, brows, lips, real fingers, individually groomed hair strands, soft skin with subsurface scattering, woven cloth with seams, rim light and soft global illumination. The fourth attached picture (a painted sheet) is ONLY for costume details and the order of the seven characters; do NOT copy its realistic faces or its painted, inked look. It must read at once as a rendered 3D cartoon feature film: smooth clean 3D surfaces, no ink lines, no brush texture, no paper.
Order: Quan, Queenie, Quy the golden turtle (cute, round, big teal eyes), the Mother, little Giong (3 years old, red bib over cream sleeveless shirt, brown trousers), the royal Envoy, young hero Giong in iron armour. Seven full-body figures, a larger head study above each, plain soft warm studio background. No text."""
V={'13':"The mother's mouth is now closed, lips softly together.",'14':"The mother's mouth is now closed, lips softly together.",'18p':"The small boy in the centre now has his mouth closed, lips together, determined.",'18':"The small boy in the centre now has his mouth closed, lips together, determined.",'20':"The small boy with the red bib now has his mouth wide open, speaking the sound 'ah'.",'12':"The girl's mouth is now open, speaking the sound 'ah', friendly.",'16':"The envoy on the horse now has his mouth closed.",'11':"Mouths stay the same.",'17':"Mouth stays the same."}
# tư thế nửa giây sau: cùng máy quay, cùng bối cảnh
P={'10':"the mother's hand now gently strokes the boy's head and her face tilts closer to him; the smoke has drifted a little; the nearest lotus flowers lean slightly in the breeze",
'11':"the three friends behind the jar have risen a little higher and lean to the right; the mother's head has tilted further toward the boy and she looks at him",
'15':"the boy has snuggled deeper: his head is tilted a little more into the palm and his smile is warmer",
'17':"the boy's eyes are open wider, eyebrows lifted, chin slightly higher, a first bright glint of hope in his eyes; the hand has moved slightly away",
'19':"the mother hugs the boy a bit tighter with her head tilted the other way, and the girl has now safely caught the bowl, holding it in both hands",
'21':"the boy raises the spoon higher, and the iron horse in the clouds has reared slightly higher with its front legs in a different position of the gallop; the clouds have swirled a little",
'22':"everyone who is running is now in the next phase of the running stride (opposite leg and arm forward), having moved only slightly",
'36':"the horse is in the next phase of its leap: front legs reaching a bit further, cape and mane streaming in a slightly different wave, flames from the mouth a bit longer",
'36p':"the horse is in the next phase of its leap: front legs reaching a bit further, cape and mane streaming in a slightly different wave, flames from the mouth a bit longer",
'18p':"", 'bia':"the cloud horse has reared slightly higher, flames and cape streaming in a slightly different wave, the child's bib strings and hair move in the wind"}
SH['18p']=SH['18'];SH['36p']=SH['36'];DD={'18p','36p','bia','47p','58p'}
from canh01 import CANH,V2,P2,MAUPHU,DOT
SH.update({k:c[1] for k,c in CANH.items()});V.update(V2);P.update(P2);HET=[]                       # HET: ChatGPT báo hết lượt thì dừng cả mẻ
import bai01;DOT.update(bai01.DOT)
for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bai0[2-9].py')): m=__import__(os.path.basename(f)[:-3]);DOT.update(m.DOT);bai01.S.update(m.S);bai01.M.update(m.M)
# tập 2 trở đi: canh02.py, canh03.py… mỗi tệp có CANH (mã '2-00': (bối cảnh, lời tả, hình kèm, 'doc' nếu hình đứng)), V, P, MAU (bảng nhân vật), DOT
TAP={}
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'canh0[2-9].py'))):
    m=__import__(os.path.basename(f)[:-3]);TAP[m.TAP]=m;DOT.update(m.DOT);V.update(m.V);P.update(m.P)
def tap(kieu,i):              # lời tả cho hình gốc của tập 2 trở đi
    m=TAP[i[0]]
    if i[2:]=='mau': return m.MAU[0],[f'{S}/dmau.png']+[f'{S}/{x}.png' for x in m.MAU[1]]
    k=m.CANH[i] if kieu=='d' else (lambda q:(q[1],q[2],q[3],*(['doc'] if q[0]=='d' else [])))(bai01.M[i]); doc='doc' in k[3:]; them=k[2].split(); anh=[f'{S}/dmau.png']+[f'{S}/d{x}.png' for x in them]
    ten=['the main cast sheet']+['the supporting cast sheet' if x=='phu' else TAP[x[0]].TENMAU.replace('this episode','another episode' if x[0]!=i[0] else 'this episode') if x.endswith('mau') else 'an EARLIER FRAME of the same film (keep its set, props, light and costumes consistent, but make the new composition described in SCENE)' for x in them]
    return f'''Create ONE image, {'portrait 1024x1536' if doc else 'landscape 1536x1024'}. Attached pictures, in order: {'; '.join(f'{n+1}) {t}' for n,t in enumerate(ten))}. Characters must be recognisably the same people as on the cast sheets: faces, hair, clothes, colours, body proportions.
{STY['d']}
{k[0]}
SCENE: {k[1]}
Draw only the characters named in SCENE. {'' if doc else 'Cinematic widescreen composition, keep all heads fully inside the frame and away from the top and bottom 12 percent.'} Skin keeps its natural warm tone in any light. Every hand has five natural fingers. Full-bleed picture: no frame, no border, no panels, no speech bubbles, no text or letters anywhere.''',anh
def mot(a):
    kieu,i=a; ra=f'{S}/{kieu}{i}.png'
    if os.path.exists(ra) or HET: return
    if i[1:2]=='-' and kieu in 'db' and i not in bai01.S: de,anh=tap(kieu,i)
    elif kieu=='b' and i in bai01.S:
        q=bai01.S[i]; anh=[f'{S}/{q[0][1:]}.png' if q[0][0]=='>' else f'{S}/b{q[0]}.png']; de=('EDIT the attached picture. '+bai01.VI+q[2]+' No text.') if q[1]=='1' else f'''Here is one frame of a 3D animated film. Draw {'a LATER moment of' if q[1]=='2' else 'the frame half a second LATER in'} the same shot: identical camera, framing, set, characters, clothes and style, same size and orientation. The only change: {q[-1]}. Everything else stays in the same place. No text.'''
    elif kieu=='b':
        k=bai01.M[i]; doc=k[0]=='d'; them=k[3].split(); anh=[f'{S}/dmau.png']+[f'{S}/dphu.png' if x=='phu' else f'{S}/{x}.png' for x in them]
        de=f"""Create ONE image, {'portrait 1024x1536' if doc else 'landscape 1536x1024'}. Use the attached character sheet for faces, hair, clothes and colours, they must be recognisably the same people.
{STY['d']}
{k[1]}
SCENE: {k[2]}
Draw only the characters named in SCENE. Every hand has five natural fingers. Full-bleed picture: no frame, no border, no speech bubbles, no text or letters anywhere."""
        if 'phu' in them: de+=' The second attached picture is the cast sheet for the supporting roles.'
        if any(x!='phu' for x in them): de+=' The last attached picture is an earlier frame of the same film: keep props, light and costumes consistent with it, but make the new composition described in SCENE.'
    elif kieu=='v':
        nguon=f'{S}/d{i}.png'; de=f'''EDIT the attached picture. Output exactly the same picture, same size and orientation, same framing, same pixels, same positions, same light: nothing may move or change except the following. 1) Every person's eyes are gently closed, as in the middle of a natural blink. 2) {V[i]} No other change.'''; anh=[nguon]
    elif i=='22' and kieu=='d':
        de='''EDIT the first attached picture: replace ONLY the young warrior in iron armour walking out of the gate on the right by the royal ENVOY, the sixth character of the second attached picture: man in his forties with moustache and goatee, golden headband with brown feathers, dark red robe with bronze drum motifs, round bronze breastplate, no weapon, no staff, walking out with a grave nod. Everything else stays exactly the same: camera, framing, all other people, set, light, size.'''; anh=[f'{S}/bo/d22s.png',f'{S}/dmau.png']
    elif kieu=='p':
        de=f'''Here is one frame of a 3D animated film. Draw the frame half a second LATER in the same shot: identical camera, framing, set, light, characters, clothes and style, same size and orientation, every object in the same place. The only change is a small natural movement: {P[i]}. Keep the change modest so that the two frames can be played one after the other. No text.'''; anh=[f'{S}/d{i}.png']
    elif i=='phu': de,anh=MAUPHU,[f'{S}/dmau.png']+[f'{S}/{x}.png' for x in ('a23','a28','a40','d36')]
    elif i=='mau': de,anh=MAU,[f'{S}/../r03.png' if 0 else os.path.join(S,x) for x in ('r03.png','r13.png','r36.png','mau.png')]
    else:
        doc=i in DD
        de=f"""Create ONE image, {'portrait 1024x1536' if doc else 'landscape 1536x1024'}. Use the attached character sheet for faces, hair, clothes and colours, they must be recognisably the same people.
{STY[kieu]}
{CANH[i][0] if i in CANH else W}
SCENE: {SH[i]}
{'' if doc or kieu=='c' else 'Cinematic widescreen composition, keep all heads fully inside the frame and away from the top and bottom 12 percent.'} Every hand has five natural fingers. Full-bleed picture: no frame, no border, no panels, no speech bubbles, no text or letters anywhere."""
        anh=[f'{S}/mau.png' if kieu=='c' else f'{S}/dmau.png']; them=CANH[i][2].split() if i in CANH else []
        anh+=[f'{S}/dphu.png' if x=='phu' else f'{S}/{x}.png' for x in them]
        if 'phu' in them: de+=' The second attached picture is the cast sheet for the supporting roles; draw only the characters named in SCENE.'
        if any(x!='phu' for x in them): de+=' The last attached picture is an earlier frame of the same film: keep its set, props, light and costumes consistent, but make the new composition described in SCENE.'
    for x in anh:
        h=time.time()
        while not os.path.exists(x) and not HET and time.time()-h<900: time.sleep(2)
        if not os.path.exists(x): print(kieu+i,'thiếu',x,flush=True); return
    d=f'{S}/w_{kieu}{i}'; os.makedirs(d,exist_ok=True); home=f'{d}/h'; t=time.time()
    L=['codex','exec','--json','--ephemeral','--skip-git-repo-check','-s','workspace-write']
    for x in anh: L+=['-i',x]
    for lan in range(2):
        try: r=subprocess.run(L+['-'],input='Use your built-in image generation tool, exactly once, then stop. Do not write code or files.\n\n'+de,text=True,capture_output=True,cwd=d,timeout=330)
        except subprocess.TimeoutExpired: print(kieu+i,'quá giờ',flush=True); continue
        m=re.search(r'"thread_id":"([0-9a-f-]+)"',r.stdout); f=glob.glob(os.path.expanduser(f'~/.codex/generated_images/{m.group(1)}/*.png')) if m else []
        if f: shutil.copy(f[0],ra); print(kieu+i,'xong',round(time.time()-t),flush=True); return
        if 'usage limit' in r.stdout+r.stderr: HET.append(1); print(kieu+i,'HẾT LƯỢT',(re.findall(r'try again[^"]*',r.stdout+r.stderr) or [''])[0][:60],flush=True); return
        print(kieu+i,'HỎNG',r.stdout[-500:],flush=True)
if __name__=='__main__':
    VIEC=[(x[0],x[1:]) for y in sys.argv[1:] for x in DOT.get(y,y).split()]
    with ThreadPoolExecutor(7) as e: list(e.map(mot,VIEC))
