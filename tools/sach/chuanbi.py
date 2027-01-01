"""đổi ảnh gốc trong tuthe/ và vài ảnh app cũ sang png vào ve/, để ve.py dùng làm mẫu. Chạy một lần mỗi phiên mới."""
import os,glob
from PIL import Image
S=os.path.dirname(os.path.abspath(__file__));V=S+'/ve';os.makedirs(V,exist_ok=True)
L={os.path.basename(f)[:-5]:f for f in glob.glob(S+'/tuthe/*.webp')};L.update({'a'+n:f'{S}/../../img/ep01a/{n}.webp' for n in ('23','28','40')})
for n,f in L.items():
    if not os.path.exists(f'{V}/{n}.png'): Image.open(f).convert('RGB').save(f'{V}/{n}.png')
print(len(L),'ảnh')
