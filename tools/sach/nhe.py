"""Ảnh nhẹ để hiện ngay: python3 tools/sach/nhe.py   (chạy lại sau mỗi lần thêm hay đổi tranh)
  truyen/<tập>/hinh/n/NN.webp   bản 864 px của từng cảnh, khoảng 65 KB, hiện trước khi phim câm tải xong
  truyen/<tập>/truyen.json ▸ mo  tranh mờ 16 px nhúng thẳng trong tệp, hiện từ giây đầu nên không có ô trống
  js/tranh-mo.js                tranh mờ của các phần học"""
import os,io,glob,json,base64
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../')+'/'
def mo(f):
    im=Image.open(f).convert('RGB');b=io.BytesIO();im.resize((16,max(1,round(16*im.height/im.width))),Image.LANCZOS).save(b,'webp',quality=30,method=6);return base64.b64encode(b.getvalue()).decode()
def nhe(f):
    d,t=os.path.split(f);ra=f'{d}/n/{t}'
    if os.path.exists(ra) and os.path.getmtime(ra)>=os.path.getmtime(f): return 0
    os.makedirs(d+'/n',exist_ok=True);im=Image.open(f).convert('RGB');w=864 if im.width>im.height else 720;im.resize((w,round(w*im.height/im.width)),Image.LANCZOS).save(ra,quality=70,method=6);return 1
with ThreadPoolExecutor(4) as e:
    F=sorted(glob.glob(R+'truyen/ep*/hinh/*.webp'));n=sum(e.map(nhe,F));K=dict(zip([os.path.relpath(f,R+'truyen')[:-5] for f in F],e.map(mo,F)))
    for j in sorted(glob.glob(R+'truyen/ep*/truyen.json')):
        tap=os.path.basename(os.path.dirname(j));D=json.load(open(j,encoding='utf-8'));ten={D.get('bia') or 'bia'}|{k.get(x) for p in D['trang'] for k in p for x in('tranh','rong')}
        D['mo']={t:K[t if '/' in t else f'{tap}/hinh/{t}'] for t in sorted(filter(None,ten)) if (t if '/' in t else f'{tap}/hinh/{t}') in K}
        json.dump(D,open(j,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    B=sorted(glob.glob(R+'img/sach/bai/*.webp'));M=dict(zip([os.path.basename(f)[:-5] for f in B],e.map(mo,B)))
open(R+'js/tranh-mo.js','w',encoding='utf-8').write('// Tranh mờ hiện ngay khi tranh thật chưa tải xong. Tệp do tools/sach/nhe.py ghi ra, không sửa tay.\nexport const MO = '+json.dumps(M,separators=(',',':'))+';\n')
print(n,'ảnh nhẹ mới,',len(K),'cảnh,',len(M),'tranh bài học')
