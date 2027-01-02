"""Vẽ các hình lẻ không thuộc tập nào (mũ trong tủ đồ, hình khoang miệng) bằng ChatGPT, ra tools/sach/ve/.
  python3 tools/sach/verieng.py mu mieng      mieng cần mieng0.png (ảnh chụp hình vẽ vector cũ, để giữ đúng chỗ môi, răng, vòm) trong ve/"""
import subprocess,sys,os,glob,re,shutil,time
from concurrent.futures import ThreadPoolExecutor
S=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ve')
V={'mu':(['dmau.png'],"""Create ONE image, landscape 1536x1024. Style: exactly the film-quality 3D CGI of the attached character sheet (materials, soft warm studio light).
SUBJECT: five separate pieces of ancient Vietnamese headwear in one horizontal row, widely spaced, none touching another, each seen STRAIGHT FROM THE FRONT at eye level, perfectly symmetrical and upright, as if worn by an invisible head. No head, no face, no hair, no stand, no mannequin.
From left to right: 1) a red woven cloth headband tied around the forehead, a flat curved band with a small knot and two short tails at the right side; 2) a Vietnamese conical palm-leaf hat (non la), pale straw colour, with fine rib rings; 3) a dark indigo cloth turban (khan van) neatly wrapped in an oval ring, with a thin golden stripe; 4) a Hung king's crown: a gold band with bronze sun disc in the centre and a fan of tall feathers in teal, red and cream; 5) an ancient iron and bronze warrior helmet with a rounded dome, a brow band with sun motif, short side guards, and a small red tassel on top.
Each about 250 pixels wide, all centred vertically. Background: one flat even light grey (#d9d9d9), no shadow on the ground, no text, no labels."""),
'mieng':(['mieng0.png','dmau.png'],"""Create ONE square image 1024x1024. The FIRST attached picture is a flat vector diagram of a head in profile, cut in half to show the inside of the mouth for a pronunciation lesson. REPAINT it in the film-quality 3D CGI style of the SECOND attached picture (soft sculpted skin, groomed black hair, big warm brown eye, subsurface light), so that it looks like a beautiful friendly museum model of the same young character.
Keep the GEOMETRY of the first picture EXACTLY: same framing, same position and outline of forehead, nose, upper lip area, lower jaw, chin, neck, ear, eye, the dark red mouth and throat cavity, the pink ridge of the palate along the top of the cavity, the two white front teeth, the lips slightly apart. Nothing may move, grow or shrink: the two pictures will be laid over each other.
The mouth cavity is EMPTY: smooth, soft, clean deep wine red, NO tongue at all. Skin keeps its natural warm tone. Clean and friendly, not medical, no gore, no wet look. Plain soft light-blue background (#bfeaf0). No text, no labels, no arrows.""")}
def ve(k):
    anh,de=V[k]; ra=f'{S}/{k}.png'
    if os.path.exists(ra): return
    d=f'{S}/w_{k}'; os.makedirs(d,exist_ok=True); L=['codex','exec','--json','--ephemeral','--skip-git-repo-check','-s','workspace-write']; t=time.time()
    for x in anh: L+=['-i',f'{S}/{x}']
    r=subprocess.run(L+['-'],input='Use your built-in image generation tool, exactly once, then stop. Do not write code or files.\n\n'+de,text=True,capture_output=True,cwd=d,timeout=330)
    m=re.search(r'"thread_id":"([0-9a-f-]+)"',r.stdout); f=glob.glob(os.path.expanduser(f'~/.codex/generated_images/{m.group(1)}/*.png')) if m else []
    if f: shutil.copy(f[0],ra)
    print(k,'xong' if f else 'HỎNG '+r.stdout[-400:],round(time.time()-t),flush=True)
with ThreadPoolExecutor(4) as e: list(e.map(ve,sys.argv[1:]))
