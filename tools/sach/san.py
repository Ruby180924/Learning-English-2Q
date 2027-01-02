"""Tách tranh "mountain" thành các lớp cho sân đấu (trời, núi, mây, đồng, cỏ), cắt trống đồng làm bục, xoá Quy khỏi sân nhà. Ra img/sach/san/.
  python3 tools/sach/san.py      chạy trong thư mục có isnet.onnx và lama.pt (github.com/Sanster/models, big-lama.pt); cần torch, onnxruntime, opencv, numpy, pillow"""
import os,torch,cv2,numpy as np,onnxruntime as o
G=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))+'/'
im=cv2.imread(G+'tools/sach/ve/btu_nui.png');print(im.shape);im=cv2.resize(im,(1536,1024),interpolation=cv2.INTER_AREA)
net=torch.jit.load('lama.pt',map_location='cpu').eval()
def lap(a,m):
    with torch.no_grad():
        x=torch.from_numpy(a[:,:,::-1].copy()).float().permute(2,0,1)[None]/255;k=torch.from_numpy((m>0).astype('f4'))[None,None]
        y=net(x,k)[0].permute(1,2,0).numpy();return (y[:,:,::-1]*255).clip(0,255).astype('u1')
k=1536/920
def poly(P,g=0):
    m=np.zeros(im.shape[:2],'u1');cv2.fillPoly(m,[(np.array(P)*k).astype(int)],255)
    return cv2.dilate(m,np.ones((g,g),'u1')) if g else m
s_=o.InferenceSession('isnet.onnx')
def tach(a,goc=(0,0)): # mặt nạ vật chính, đặt vào khung 1536x1024
    x=cv2.resize(a,(1024,1024)).astype('f4')[:,:,::-1]/255-.5;y=s_.run(None,{s_.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0,0];y=(y-y.min())/(y.max()-y.min());m=np.zeros((1024,1536),'u1');h,w=a.shape[:2];m[goc[1]:goc[1]+h,goc[0]:goc[0]+w]=(cv2.resize(y,(w,h)).clip(0,1)*255).astype('u1');return m
import glob
def lapnho(a,m,f):
    h,w=a.shape[:2];W=int(w*f)//8*8;H=int(h*f)//8*8
    y=lap(cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA),cv2.resize(m,(W,H),interpolation=cv2.INTER_NEAREST));y=cv2.resize(y,(w,h),interpolation=cv2.INTER_CUBIC)
    k=cv2.GaussianBlur((m>0).astype('f4'),(0,0),2)[...,None];return (y*k+a*(1-k)).astype('u1')
kid=((tach(im[440:960,540:980],(540,440))>30)*255).astype('u1');kid=cv2.dilate(kid,np.ones((21,21),'u1'))
bong=poly([(345,535),(560,530),(560,560),(345,560)])
la=poly([(0,0),(230,0),(230,45),(150,70),(75,180),(0,200)],6)|poly([(810,0),(920,0),(920,218),(845,212),(840,80),(810,30)],6)
p1=lapnho(im,kid|bong|la,.42);
may=poly([(180,140),(250,95),(340,75),(400,78),(355,105),(590,98),(572,72),(660,80),(755,125),(740,155),(640,140),(560,135),(440,130),(330,155),(225,168)],20)
p2=lapnho(p1,may,.55)
H,W=im.shape[:2]
# trời: khớp mặt cong bậc ba theo phần trời thật
ridge=[(0,232),(80,212),(160,190),(250,160),(330,140),(355,105),(400,78),(440,48),(470,28),(484,17),(500,28),(530,55),(572,80),(600,100),(640,130),(700,155),(760,180),(830,205),(920,212)]
nui=poly(ridge+[(920,330),(0,330)])
troi=(cv2.dilate(nui|may|la,np.ones((25,25),'u1'))==0);yy,xx=np.mgrid[0:H,0:W];X=xx/W;Y=yy/H
B=np.stack([X*0+1,X,Y,X*X,X*Y,Y*Y],-1);sel=troi&(yy<330)
sky=np.zeros_like(im,dtype='f4')
for c in range(3):
    w,*_=np.linalg.lstsq(B[sel],im[...,c][sel].astype('f4'),rcond=None);sky[...,c]=B@w
# dưới đường chân trời giữ màu sáng gần chân trời
i=int(215*k);sky[i:]=sky[i]+(np.array([235,245,250])-sky[i])*np.clip((yy[i:]-i)/200,0,1)[...,None]*.6
sky=sky.clip(0,255).astype('u1');cv2.imwrite('troi.png',sky)
# núi
gc=np.full((H,W),cv2.GC_BGD,'u1');gc[cv2.dilate(nui,np.ones((31,31),'u1'))>0]=cv2.GC_PR_BGD;gc[nui>0]=cv2.GC_PR_FGD;gc[cv2.erode(nui,np.ones((45,45),'u1'))>0]=cv2.GC_FGD
cv2.grabCut(p2,gc,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK);a=((gc==1)|(gc==3)).astype('u1');n,l,st,_=cv2.connectedComponentsWithStats(a);a=(l==1+np.argmax(st[1:,4])).astype('f4')
a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(0,0),1.2);a*=np.clip((322*k-yy)/(35*k),0,1);cv2.imwrite('nui.png',np.dstack([p2,(a*255).astype('u1')]))
# đồng ruộng phía trước
d=np.clip((yy-262*k)/(34*k),0,1);tre=cv2.GaussianBlur(poly([(0,205),(60,208),(108,240),(112,300),(0,300)]).astype('f4')/255,(0,0),9);d=np.maximum(d,tre)
cv2.imwrite('dong.png',np.dstack([p1,(d*255).astype('u1')]))
# vòng mây: mây trắng nên kênh đỏ sáng, trời xanh và núi thì tối
ss=lambda v,a,b:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
nm=(a>.5).astype('f4');tr=ss(np.linalg.norm(p1.astype('f4')-sky,axis=2),22,70);mn=ss(p1.min(-1).astype('f4'),108,165);al=mn*nm+tr*(1-nm)
# bỏ phần đỉnh núi nhô trên mây: chỉ giữ chỗ sáng
al=np.where(nm>0,mn,np.where(p1[...,0]>p1[...,1]-12,tr,0))
vung=cv2.GaussianBlur((poly([(180,140),(250,95),(340,75),(400,76),(385,100),(600,100),(570,72),(660,80),(757,125),(742,157),(640,145),(560,135),(440,132),(330,158),(225,170)],6)>0).astype('f4'),(0,0),5);al=cv2.GaussianBlur(al*vung,(0,0),1)
al*=np.clip((xx-300*k)/(70*k),0,1);al[al<.06]=0;_n,_l,_s,_=cv2.connectedComponentsWithStats((al>.05).astype('u1'));
for _j in range(1,_n):
    if _s[_j,4]<900: al[_l==_j]=0
cv2.imwrite('may.png',np.dstack([p1,(al*255).astype('u1')])[int(60*k):int(185*k),int(165*k):int(775*k)])
def tron(b,t,dy=0,x=0):
    b=b.astype('f4').copy();h,w=t.shape[:2];y0=max(0,dy);hh=min(H-y0,h-max(0,-dy));t=t[max(0,-dy):][:hh];A=t[...,3:]/255.;b[y0:y0+hh,x:x+w]=b[y0:y0+hh,x:x+w]*(1-A)+t[...,:3]*A;return b
N=cv2.imread('nui.png',-1);D=cv2.imread('dong.png',-1);M=cv2.imread('may.png',-1)
V=[]
for dy in (0,200,360): V.append(tron(tron(tron(sky,N,dy),M,int(60*k)+20,int(165*k)),D))
V.append(p1);V=[cv2.resize(v.clip(0,255).astype('u1'),(920,613)) for v in V];cv2.imwrite('xem3.jpg',np.vstack([np.hstack(V[:2]),np.hstack(V[2:])]))

from PIL import Image
P=G+'img/sach/san/'
def luu(n,a,y0=0,y1=None,q=84,w=None):
    a=a[y0:y1];x=Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA if a.shape[2]==4 else cv2.COLOR_BGR2RGB))
    if w:x=x.resize((w,round(x.height*w/x.width)),Image.LANCZOS)
    x.save(P+n+'.webp',quality=q,method=6);print(n,x.size)
luu('troi',sky,w=480);luu('nui',N,0,int(324*k));luu('dong',D,int(200*k));luu('may',M)
print('dong y',int(200*k),'may',int(165*k),int(60*k))

print('dải trời trên cùng',['#%02x%02x%02x'%tuple(int(v) for v in sky[2,int(x*(W-1))][::-1]) for x in np.linspace(0,1,7)])

# ---- bãi cỏ gần và trống đồng
R=G
R=G+'';p=cv2.imread('p1.png') if False else None
d=cv2.imread('dong.png',-1)[...,:3];k=1536/920;H,W=d.shape[:2]
P=[(0,478),(40,484),(62,515),(85,520),(120,519),(150,548),(185,556),(215,552),(232,556),(250,540),(280,545),(286,532),(325,520),(352,524),(362,536),(400,531),(440,527),(500,524),(545,527),(566,526),(600,517),(650,519),(690,532),(712,556),(735,566),(760,566),(790,520),(820,498),(870,505),(895,486),(920,482),(920,614),(0,614)]
m=np.zeros((H,W),'u1');cv2.fillPoly(m,[(np.array(P)*k).astype(int)],255)
gc=np.where(cv2.erode(m,np.ones((27,27),'u1'))>0,1,np.where(m>0,3,np.where(cv2.dilate(m,np.ones((15,15),'u1'))>0,2,0))).astype('u1')
cv2.grabCut(d,gc,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK);g=((gc==1)|(gc==3)).astype('f4')
a=cv2.GaussianBlur(.5*g+.5*(m/255.).astype('f4'),(0,0),3);a=np.clip((a-.25)/.5,0,1);y0=int(470*k)
o=np.dstack([d,(a*255).astype('u1')])[y0:];cv2.imwrite(R+'img/sach/san/co.webp',o,[cv2.IMWRITE_WEBP_QUALITY,84]);print('co',o.shape,y0)
t=cv2.imread(R+'img/sach/bai/tu-trong.webp');q=1200/920;m=np.zeros((t.shape[0]*4,t.shape[1]*4),'u1');Q=q*4
e=lambda c,r,a0,a1:[(c[0]+r[0]*np.cos(x),c[1]+r[1]*np.sin(x)) for x in np.radians(np.linspace(a0,a1,80))]
B=e((458,313),(214.5,65),180,360)+[(672,325),(668,345),(648,366),(632,395),(630,425),(640,470),(655,505),(667,532),(671,545)]+e((456,541),(215,40),0,180)+[(241,545),(246,530),(262,500),(276,465),(286,425),(285,395),(272,366),(248,345),(244,325)]
cv2.fillPoly(m,[(np.array(B)*Q).astype(int)],255);m=cv2.resize(cv2.GaussianBlur(m,(0,0),5),(t.shape[1],t.shape[0]),interpolation=cv2.INTER_AREA)
ys,xs=np.where(m>8);o=np.dstack([t,m])[ys.min():ys.max()+1,xs.min():xs.max()+1];o=cv2.resize(o,(420,round(o.shape[0]*420/o.shape[1])),interpolation=cv2.INTER_AREA);cv2.imwrite(R+'img/sach/san/trong.webp',o,[cv2.IMWRITE_WEBP_QUALITY,86]);print('trong',o.shape)

# ---- sân nhà trống
print(im.shape);a=cv2.imread(G+'img/sach/bai/qu.webp');a=cv2.resize(a,(1536,1024))
m=tach(a);m=((m>20)*255).astype('u1');m=cv2.dilate(m,np.ones((27,27),'u1'));yy,xx=np.mgrid[0:1024,0:1536];m[((xx-768)/330.)**2+((yy-925)/75.)**2<1]=255
o=lapnho(a,m,.4);cv2.imwrite(G+'img/sach/san/nha.webp',cv2.resize(o,(1280,853)),[cv2.IMWRITE_WEBP_QUALITY,80]);cv2.imwrite('nha.jpg',cv2.resize(o,(920,613)))
