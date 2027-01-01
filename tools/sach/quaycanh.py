"""dựng phim câm cho từng cảnh từ các tư thế đã vẽ: miệng theo độ to giọng đọc, chớp mắt, chuyển tư thế, gió"""
import sys,os,json,subprocess,cv2,numpy as np
from math import sin,cos,pi,exp
from concurrent.futures import ProcessPoolExecutor
S=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,S)
from noi import *
R=os.path.join(S,'..','..','');RA=R+'truyen/ep01/hinh/';FPS=24
TL=[b for s in json.load(open(R+'audio/ep01/a.json'))['s'] for b in s['b']]
ease=lambda x:(lambda y:y*y*(3-2*y))(min(1,max(0,x)))
mot=lambda a,b:(lambda t,d:ease((t/d-a)/(b-a)))             # đi một chiều
pp=lambda T:(lambda t,d:(1-cos(2*pi*t/T))/2)                 # đi về lặp lại
# mieng, mat: [cx,cy,rx,ry]; ho: miệng ảnh gốc đang mở; gio: (cx,cy,rx,ry,px ngang,px dọc,Hz,sóng)
C={
'10':dict(p=pp(3.2),gio=[(.5,.05,.25,.2,3,2,.35,3)]),
'11':dict(p=mot(.12,.6),gio=[(.1,.1,.2,.15,3,2,.35,3)]),
'12':dict(mieng=(.452,.418,.05,.05),mat=[(.44,.34,.06,.06),(.65,.35,.06,.055)],dau=(.4,.28,.14,.24),gio=[(.68,.03,.12,.12,5,4,.4,2)]),
'13':dict(ho=1,mieng=(.69,.325,.045,.045),mat=[(.655,.25,.06,.045),(.475,.49,.08,.04),(.21,.31,.06,.05)],dau=(.68,.24,.13,.24),gio=[(.4,.05,.25,.12,4,3,.35,3)]),
'14':dict(ho=1,mieng=(.46,.55,.05,.06),mat=[(.465,.39,.07,.06),(.66,.44,.08,.05)],dau=(.36,.35,.24,.4),gio=[(.1,.1,.15,.2,4,3,.35,3),(.9,.3,.06,.1,2,2,.5,2)]),
'15':dict(p=mot(.15,.6),gio=[(.5,.45,.5,.5,2,4,.22,0)]),
'16':dict(ho=1,mieng=(.688,.215,.028,.032),mat=[(.68,.165,.04,.025)],dau=(.68,.17,.1,.16),gio=[(.58,.55,.22,.4,3,9,1.5,0),(.88,.42,.1,.2,9,8,1.3,5),(.68,.1,.06,.08,3,2,2,4)]),
'17':dict(p=mot(.3,.6),mat=[(.5,.37,.2,.07)],blink=[.25],gio=[(.5,.08,.1,.1,3,1,.6,2)]),
'18':dict(ho=1,mieng=(.53,.28,.035,.045),mat=[(.515,.225,.06,.03)],dau=(.49,.2,.09,.2),gio=[(.56,.46,.05,.06,6,4,1.6,6),(.05,.1,.2,.2,4,3,.5,3)]),
'18p':dict(ho=1,mieng=(.525,.315,.07,.035),mat=[(.5,.265,.13,.022)],dau=(.47,.27,.2,.13),gio=[(.64,.475,.1,.05,6,4,1.6,6),(.85,.25,.15,.1,5,3,.6,3)]),
'19':dict(p=mot(.1,.55),vung=.56,gio=[(.72,.5,.12,.3,2,5,.5,0)]),
'20':dict(mieng=(.327,.327,.035,.045),mat=[(.325,.285,.06,.035)],dau=(.3,.25,.09,.2),gio=[(.66,.2,.1,.12,2,3,.4,2),(.95,.1,.1,.2,4,3,.4,3)]),
'21':dict(gio=[(.56,.3,.24,.3,7,11,.55,1),(.92,.3,.1,.25,6,8,.9,5),(.31,.28,.05,.13,2,7,.9,0),(.22,.38,.1,.2,1,3,.9,0)]),
'22':dict(gio=[(.42,.45,.07,.25,4,9,2.1,0),(.57,.47,.07,.22,4,9,2.4,0),(.7,.57,.05,.13,4,8,2.7,0),(.14,.3,.12,.2,3,3,.5,0),(.9,.4,.07,.25,-5,2,.8,0)]),
'36':dict(p=pp(1.6),lap=1.6*3),'36p':dict(p=pp(1.6),lap=1.6*3),'bia':dict(p=pp(3.0),lap=3.0),
}
def mem(h,w,e):
    X,Y=np.meshgrid(np.arange(w),np.arange(h));d=((X/w-e[0])/e[2])**2+((Y/h-e[1])/e[3])**2
    return np.clip((1.25-d)/.6,0,1).astype(np.float32)[...,None]
def quay(k):
    cv2.setNumThreads(1);c=C[k];n=int(k[:2]) if k!='bia' else 0;g=cv2.imread(f'{S}/tuthe/d{k}.webp');doc_=g.shape[0]>g.shape[1];W,H=(832,1248) if doc_ else (1152,768);a=cv2.resize(g,(W,H),interpolation=cv2.INTER_AREA)
    b=TL[n] if 'lap' not in c else None;D=c.get('lap') or b['e']-b['t'];P=Noi(a,doc(f'{S}/tuthe/p{k}.webp',(W,H))) if 'p' in c else None
    V=None;f=f'{S}/tuthe/v{k}.webp'
    if os.path.exists(f) and c.get('mat'):
        N=Noi(a,doc(f,(W,H)));V=[N.o(i/8).astype(np.float32) for i in range(9)];mm=mem(H,W,c['mieng']) if c.get('mieng') else None;mt=[mem(H,W,e) for e in c['mat']]
    vu=None
    if 'vung' in c: vu=np.clip((c['vung']-np.arange(W)/W)/.06+.5,0,1).astype(np.float32)[None,:,None]
    X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32));gs=lambda e:np.exp(-(((X/W-e[0])/e[2])**2+((Y/H-e[1])/e[3])**2)).astype(np.float32)
    gi=[(gs(x),x) for x in c.get('gio',[])];dau=gs(c['dau']) if c.get('dau') else None
    nhay=c.get('blink') or [x for x in (.55,2.7,4.6,6.9) if x<D-.4];poster=.0
    pr=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','slow','-crf','28','-pix_fmt','yuv420p','-g','24','-movflags','+faststart',f'{RA}{k}.mp4'],stdin=subprocess.PIPE);e=0.;nd=0.
    for i in range(round(D*FPS)):
        t=i/FPS;F=a
        if P is not None:
            F=P.o(c['p'](t,D))
            if vu is not None:F=(F*vu+a*(1-vu))
        F=F.astype(np.float32);m=0.
        if b and b['m']:
            j=(t+b['t']-b['q'])*20;j0=int(j);z=lambda q:int(b['m'][q])/9 if 0<=q<len(b['m']) else 0.;m=z(j0)*(1-j%1)+z(j0+1)*(j%1) if j>=0 else 0.
        m=min(1,m*1.15);e+=(m-e)*.55;nd+=(m-nd)*.12
        if V:
            if mm is not None and c.get('mieng'):
                u=ease((e-.12)/.62);u=(1-u) if c.get('ho') else u;F=F*(1-mm)+V[round(u*8)]*mm
            for q,M in enumerate(mt):
                l=max([max(0,1-abs(t-x-q*.9%1.3)/.11) for x in nhay]+[0]);l=min(1,l*1.5)
                if l>0:
                    x=c['mat'][q];ln=(x[1]-x[3]+2.1*x[3]*l)*H;MM=M if l>=.99 else M*np.clip((ln-np.arange(H))/5,0,1).astype(np.float32)[:,None,None];F=F*(1-MM)+V[8]*MM
        if gi or dau is not None:
            dx=np.zeros((H,W),np.float32);dy=dx.copy()
            for w,x in gi:
                ph=2*pi*x[6]*t;s=np.sin(ph-x[7]*(X/W*6+Y/H*3)).astype(np.float32) if x[7] else sin(ph);s2=np.cos(ph*.93-x[7]*(X/W*5)).astype(np.float32) if x[7] else sin(ph+1);dx+=w*x[4]*s;dy+=w*x[5]*s2
            if dau is not None:dx+=dau*(3*sin(1.7*t)+4*nd);dy+=dau*(2*sin(2.3*t+1)+9*nd)
            F=cv2.remap(F,X-dx,Y-dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        F=np.clip(F,0,255).astype(np.uint8)
        if i==0:cv2.imwrite(f'{RA}{k}.webp',F,[cv2.IMWRITE_WEBP_QUALITY,84])
        pr.stdin.write(F.tobytes())
    pr.stdin.close();pr.wait();print(k,round(D,1),'giây',os.path.getsize(f'{RA}{k}.mp4')//1024,'KB','V' if V else '',flush=True)
if __name__=='__main__':
    K=sys.argv[1:] or list(C);K=[k for k in K if os.path.exists(f'{S}/tuthe/d{k}.webp') and ('p' not in C[k] or os.path.exists(f'{S}/tuthe/p{k}.webp')) and (not C[k].get('mat') or os.path.exists(f'{S}/tuthe/v{k}.webp'))];print(K)
    with ProcessPoolExecutor(4) as x:list(x.map(quay,K))
