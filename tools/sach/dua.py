"""Đưa tranh một tập đã vẽ vào kho và app: python3 tools/sach/dua.py 2
  ve/d2-*.png (và v, p) → tuthe/*.webp (bản lưu để quay phim câm) · img/ep02a/NN.webp (ảnh từng câu) · img/sach/ep02-<cảnh>.webp (bảng TRANH trong js/sach.js) · bìa ngang, bìa đứng.
Ảnh từng câu lấy theo cách xếp trang ở truyen/trang02.py, chỗ cắt dọc ở bảng DOC của quay02.py (phần trăm từ trên, mặc định 40)."""
import sys,os,re,glob
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
S=os.path.dirname(os.path.abspath(__file__));R=S+'/../../';t=sys.argv[1];sys.path[:0]=[S,R+'truyen']
M=__import__('trang0'+t);Q=__import__('quay0'+t);DOC=getattr(Q,'DOC',{})
moi=lambda ra,f:not os.path.exists(ra) or os.path.getmtime(ra)<os.path.getmtime(f)
def luu(a):
    f,ra,cat,kho,q=a
    if not moi(ra,f): return 0
    im=Image.open(f).convert('RGB')
    if cat is None:                                        # máy vẽ thỉnh thoảng ra khổ lạ: cắt giữa về đúng 3:2 hoặc 2:3, kẻo lúc quay bị bóp méo
        t_=1.5 if im.width>im.height else 2/3;w_,h_=min(im.width,round(im.height*t_)),min(im.height,round(im.width/t_))
        if abs(im.width/im.height/t_-1)>.01: im=im.crop(((im.width-w_)//2,(im.height-h_)//2,(im.width+w_)//2,(im.height+h_)//2)).resize((1536,1024) if t_>1 else (1024,1536),Image.LANCZOS)
    if cat is not None: h=round(im.width*kho[1]/kho[0]);y=round((im.height-h)*cat/100);im=im.crop((0,y,im.width,y+h))
    if kho and im.size!=kho: im=im.resize(kho,Image.LANCZOS)
    os.makedirs(os.path.dirname(ra),exist_ok=True);im.save(ra,quality=q,method=5);return 1
V=[(f,f'{S}/tuthe/{os.path.basename(f)[:-4]}.webp',None,None,90) for f in glob.glob(f'{S}/ve/[dvp]{t}-*.png') if not f.endswith('-mau.png')]
with ThreadPoolExecutor(4) as e: n=sum(e.map(luu,V))
nhip={}
for p in M.TRANG:
    for k in p:
        for b in (range(k[0][0],k[0][1]+1) if isinstance(k[0],tuple) else [k[0]]): nhip[b]=k[1]
T=lambda k:f'{S}/tuthe/d{t}-{k}.webp';W=[(T(M.RONG.get(k,k)),f'{R}img/ep0{t}a/{b:02d}.webp',DOC.get(k,40),(640,400),80) for b,k in nhip.items()]
W+=[(T(x.split()[0]),f'{R}img/ep0{t}b/{i:02d}.webp',DOC.get(x.split()[0],40),(640,400),80) for i,x in enumerate(getattr(Q,'B',[]))]      # ảnh từng câu mức Intermediate
js=re.search(rf"ep0{t}: \{{([^}}]*)\}}",open(R+'js/sach.js').read())
if js: W+=[(T(k),f'{R}img/sach/ep0{t}-{k}.webp',None,(540,360),84) for k in set(re.findall(r"'(\d\d\w*)'",js[1]))]
W+=[(T('ngang'),f'{R}img/sach/ep0{t}-ngang.webp',None,(1152,768),84),(T('bia'),f'{R}img/sach/ep0{t}-bia.webp',None,(832,1248),84)]
thieu=[os.path.basename(a[0]) for a in W if not os.path.exists(a[0])]
with ThreadPoolExecutor(4) as e: m=sum(e.map(luu,[a for a in W if os.path.exists(a[0])]))
print(n,'hình vào tuthe,',m,'ảnh vào img, thiếu:',sorted(set(thieu)))
