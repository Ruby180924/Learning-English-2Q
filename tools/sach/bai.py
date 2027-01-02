"""Đưa tranh bài học đã vẽ (ve/b*.png) vào app: ra img/sach/bai/*.webp và bảng js/tranh-bai.js.
  python3 tools/sach/bai.py          hình nào chưa vẽ thì bỏ qua, vẽ xong chạy lại
Toạ độ theo tỉ lệ khung hình: mieng, mat, dau, than = [x, y, rộng, cao]; gio thêm [px ngang, px dọc, Hz, sóng], cùng nghĩa với quaycanh.py."""
import os,sys,json
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
S=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,S);R=S+'/../../';RA=R+'img/sach/bai/';os.makedirs(RA,exist_ok=True)
from quaycanh import C
VIEC=[]
def xuat(ten,nguon,w,cat=None,q=82):
    """nguon: tên trong ve/ hoặc tuthe/"""
    f=next((p for p in (f'{S}/ve/{nguon}.png',f'{S}/tuthe/{nguon}.webp') if os.path.exists(p)),None); ra=f'{RA}{ten}.webp'
    if f is None: return os.path.exists(ra)
    if os.path.exists(ra) and os.path.getmtime(ra)>os.path.getmtime(f) and '-f' not in sys.argv: return True
    def lam():
        im=Image.open(f).convert('RGB')
        if cat: W,H=im.size;im=im.crop([round(v*(W if i%2==0 else H)) for i,v in enumerate(cat)])
        im.resize((w,round(w*im.height/im.width)),Image.LANCZOS).save(ra,quality=q,method=6)
    VIEC.append(lam); return True
T={}
def them(ten,nguon,w=1200,v=None,the={},**k):
    if not xuat(ten,nguon,w): return print('chưa vẽ',nguon)
    d={x:y for x,y in k.items() if y}
    if v and xuat(ten+'-v',v,w): d['v']=ten+'-v'
    t={a:f'{ten}-{a}' for a,n in the.items() if xuat(f'{ten}-{a}',n,w)}
    if t: d['the']=t
    if 'lap' in d and 'lap' not in t: del d['lap']
    T[ten]=d
LA=[.06,.08,.14,.14,4,3,.5,4];LA2=[.94,.08,.14,.14,4,3,.45,4]
# thẻ từ: lap = [giây ở hình gốc, giây ở hình sau], số thứ ba là chu kỳ trộn liên tục
def tu(n,lap=None,**k): them('tu-'+n,'btu_'+n,the={'lap':f'btu_{n}p'} if lap else {},lap=lap,**k)
tu('trong',[1.5,.55],gio=[LA,LA2],than=[.5,.3,.2,.25]);tu('lang',gio=[[.5,.35,.3,.2,2,2,.35,5],[.5,.9,.5,.12,5,4,.45,3],[.27,.25,.1,.12,4,3,.5,4]],cat=[.5,.5])
tu('ngua',[2.6,1.3],gio=[[.27,.35,.1,.25,7,5,.7,3],[.5,.18,.09,.14,6,4,.8,4],[.5,.9,.5,.1,4,2,.8,6]],cat=[.5,.4]);tu('com',[1.5,1.2],gio=[[.6,.35,.07,.12,5,6,.6,5],LA],cat=[.48,.45])
tu('lua',[1,1,1.5],gio=[[.5,.3,.14,.25,8,10,1.3,7],[.5,.6,.16,.14,5,5,1.6,6]],cat=[.5,.5]);tu('tre',gio=[[.5,.12,.35,.14,8,6,.4,4],[.8,.12,.14,.16,7,5,.45,4],[.6,.55,.08,.12,0,3,.35,0]],cat=[.5,.6])
tu('nui',gio=[[.5,.2,.3,.05,14,2,.12,2],[.05,.3,.12,.3,6,4,.4,4],[.95,.25,.12,.3,6,4,.4,4],[.45,.55,.04,.08,1,2,.4,0]],cat=[.5,.45]);tu('anhhung',[2.4,1.3],gio=[[.75,.5,.17,.25,10,9,.8,5],[.33,.25,.09,.08,8,7,1,6]],cat=[.5,.3])
tu('giac',[.42,.42],cat=[.5,.4]);tu('ren',[1.1,.45],cat=[.5,.4]);tu('giap',gio=[[.35,.75,.08,.2,6,4,.5,4],[.65,.75,.08,.2,-6,4,.5,4],[.24,.48,.06,.08,3,5,1.6,5]],cat=[.5,.45])
tu('roi',gio=[[.73,.15,.09,.1,6,6,1.5,6],[.83,.5,.07,.08,3,5,1.6,5]],cat=[.5,.45]);tu('mat',[2,1.5],gio=[[.65,.35,.2,.3,3,9,.35,0],[.2,.35,.1,.15,6,7,.8,4]],cat=[.5,.4])
# cảnh truyện dùng lại: hình gốc lấy thẳng từ truyen/ep01/hinh
def canh(n,noi=0,**k):
    c=C.get(n,{});d=dict(goc=f'truyen/ep01/hinh/{n}.webp')
    if c.get('gio'): d['gio']=[list(x) for x in c['gio'][:6]]
    if c.get('dau'): d['dau']=[c['dau']]
    if noi and xuat(f'c{n}-v','v'+n,1152): d.update(v=f'c{n}-v',mieng=[c['mieng']],mat=c['mat'][:4],ho=c.get('ho',0))
    T['c'+n]={**d,**k}
for n in '12 21 31 33 36 49 59 39'.split(): canh(n)
for n in '20 27 32 48 58'.split(): canh(n,1)
for n in ('30',):
    canh(n)
    if xuat(f'c{n}-p','p'+n,1152): T['c'+n].update(the={'lap':f'c{n}-p'},lap=[1.4,1.4])
T['c32']['cat']=[.62,.3];T['c27']['cat']=[.35,.5];T['c20']['cat']=[.35,.4];T['c48']['cat']=[.72,.4];T['c58']['cat']=[.45,.4];T['c21']['cat']=[.4,.4];T['c12']['cat']=[.6,.45]
# gọi hình với Gióng, khổ đứng
them('gb','bgb',900,'bgbv',{'chao':'bgbp','mung':'bgbp'},mieng=[[.55,.545,.15,.075]],mat=[[.52,.443,.25,.07]],dau=[[.5,.42,.33,.25]],gio=[[.45,.2,.1,.06,5,4,.9,4],[.75,.05,.2,.08,7,5,.6,4]],than=[.5,.5,.4,.35],cat=[.5,.45])
them('gl','bgl',900,'bglv',{'chao':'bglp','mung':'bglp'},mieng=[[.475,.51,.1,.06]],mat=[[.468,.403,.2,.04]],dau=[[.48,.35,.25,.25]],gio=[[.82,.47,.1,.08,9,7,.8,5],[.76,.25,.12,.07,6,4,.7,4]],than=[.48,.45,.35,.35],cat=[.5,.45])
them('qu','bqu',1200,'bquv',{'mung':'bquh','chao':'bquh','nghi':'bqun','chi':'bquc'},mieng=[C['qu']['mieng']],mat=C['qu']['mat'],dau=[C['qu']['dau']],gio=[LA2],than=[.5,.5,.2,.45],cat=[.5,.45])
them('ha','bha',1200,'bhav',{'mung':'bhap'},mieng=[[.272,.285,.045,.05],[.703,.3,.045,.05],[.497,.235,.05,.05]],mat=[],dau=[[.28,.2,.09,.17],[.7,.2,.09,.17],[.49,.18,.08,.1]],gio=[[.06,.1,.14,.14,4,3,.5,4],[.94,.1,.14,.14,4,3,.45,4],[.5,.08,.3,.08,2,5,.5,5]],than=[.5,.4,.3,.35],cat=[.5,.45])
them('kh','bkh',1200,None,{'mung':'bkhp'},gio=[LA],than=[.5,.55,.25,.4],cat=[.5,.45])
them('hu','bhu',1200,None,{'giat':'bhup'},gio=[[.68,.28,.28,.28,5,10,.3,0],[.1,.9,.4,.1,6,3,.8,6]],than=[.68,.28,.25,.25],cat=[.5,.4])
for i in '23': them('hu'+i,'bhu'+i,1200,gio=[[.67,.31,.13,.2,4,12,.35,0],[.1,.9,.4,.1,6,3,.8,6]],than=[.67,.31,.13,.2],cat=[.5,.4])
# trò ghép câu: mỗi tấm vẽ bốn việc, cắt ra từng ô
O4=[(0,0,.5,.5),(.5,0,1,.5),(0,.5,.5,1),(.5,.5,1,1)];VIEC4={'1':'dung walk run jump','2':'fly sleep eat dance','3':'buon mung chao nghi'}
for a in ('quan','quee','giong','quy','ngua'):
    the={}
    for t,L in VIEC4.items():
        for o,v in zip(O4,L.split()):
            c=(o[0]+.004,o[1]+.006,o[2]-.004,o[3]-.006)
            if xuat(f'{a}-{v}',f'b{a}{t}',768,c,84): the[v]=f'{a}-{v}'
    if 'dung' in the: g=the.pop('dung');T['g_'+{'ngua':'horse'}.get(a,a)]=dict(goc=g,the=the,than=[.5,.5,.24,.5],cat=[.5,.5])
for a,o in (('quan',O4[2]),('quee',O4[2])):           # ảnh nhỏ của người học trong cuộc gọi, lấy ô đang vẫy tay
    w=.1;c=(.25-w,.52,.25+w,.84)
    if not xuat(a+'-mat',f'b{a}3',240,c,86): xuat(a+'-mat',f'b{a}1',240,(.25-.055,.05,.25+.055,.05+.105*2.0*.9),86)
TU=dict(drum='trong',village='lang',horse='ngua',rice='com',fire='lua',bamboo='tre',mountain='nui',hero2='anhhung',invader='giac',blacksmith='ren',armour='giap',rod='roi',hush='mat',battle='c49',giong='anhhung',foe='giac',smith='ren')
TU={k:(v if v[0]=='c' and v[1:].isdigit() else 'tu-'+v) for k,v in TU.items()};TU={k:v for k,v in TU.items() if v in T}
CANH=dict(grammar=dict(a=[['c12'],['c32'],['c21'],['c49']],b=[['c27','c30'],['c31','c32'],['c33','c36'],['c36','c39']]),
 speak=dict(a={20:['c20','c21'],27:['c27','c30'],32:['c32','g_giong_run'],48:['c48','c49']},b={12:['c20','c21'],17:['c27','c30'],24:['c48','c49'],27:['c58','c59']}))
if 'g_giong' in T: T['g_giong_run']=dict(goc='giong-run',than=[.5,.5,.24,.5],cat=[.5,.5])
TU,CANH={'ep01':TU},{'ep01':{**CANH,'goi':{'giongkid':['gb',.64],'giong':['gl',.59]}}}     # goi: người gọi hình, tranh, mép dưới miệng (tỉ lệ chiều cao) để khung câu hỏi không che
# tập 2 trở đi: xep02.py, xep03.py… có hàm xep(them,xuat,T,TU,CANH). Tên tranh riêng bắt đầu bằng số tập ('2-ga'). Quy, bài hát, trận Hush, màn khen dùng chung của tập 1
import glob
for f in sorted(glob.glob(S+'/xep0[2-9].py')):
    m=__import__(os.path.basename(f)[:-3]);m.xep(them,xuat,T,TU,CANH)
with ThreadPoolExecutor(4) as e: list(e.map(lambda f:f(),VIEC))
gon=lambda o:round(o,3) if isinstance(o,float) else {k:gon(v) for k,v in o.items()} if isinstance(o,dict) else [gon(v) for v in o] if isinstance(o,(list,tuple)) else o
j=lambda o:json.dumps(gon(o),ensure_ascii=False,separators=(',',':'))
open(R+'js/tranh-bai.js','w').write('''// Tệp này do tools/sach/bai.py ghi ra, sửa ở đó rồi chạy lại. Tranh của các phần học, cách dùng ở js/tranh-song.js
const TAP = '''+j({k:1 for k in CANH})+'''; // tập đã vẽ đủ tranh bài học. Tập khác vẫn dùng hình 3D
export const coTranh = ep => !!TAP[ep];
export const HINH = {
'''+',\n'.join(f'  {json.dumps(k)}: {j(v)}' for k,v in T.items())+'''
};
// từ mới của từng tập, theo tên vật 3D cũ
const TU = '''+j(TU)+''';
export const tranhTu = (m, ep) => TU[ep]?.[m] || 'qu';
export const CANH = '''+j(CANH)+''';
''')
print(len(T),'tranh',len(VIEC),'tệp mới',sum(os.path.getsize(RA+f) for f in os.listdir(RA))//1024,'KB')
import re
L=sorted(f[:-5] for f in os.listdir(RA) if f.endswith('.webp'));CHUNG=re.compile(r'(qu|ha|kh|hu|hu2|hu3|quan|quee)(-|$)')
GOC=sorted(set(re.findall(r'"goc":"(truyen/[^"]+)"',open(R+'js/tranh-bai.js').read())))   # tranh lấy thẳng từ sách
json.dump({e:[f for f in L if (not f[1:2]=='-' if e=='ep01' else f.startswith(e[3]+'-') or CHUNG.match(f))]+[g for g in GOC if g.startswith('truyen/'+e)] for e in CANH},open(R+'content/tranh-bai.json','w'),separators=(',',':'))   # để sw.js giữ sẵn tranh bài học khi mất mạng
