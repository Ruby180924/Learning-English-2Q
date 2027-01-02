"""dựng phim câm cho từng cảnh từ các tư thế đã vẽ: miệng theo độ to giọng đọc, chớp mắt, chuyển tư thế, gió"""
import shutil,sys,os,json,subprocess,cv2,numpy as np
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
'00':dict(p=pp(2)),
'01':dict(ho=1,mieng=(.318,.4,.03,.042),mat=[(.272,.355,.08,.045),(.77,.36,.075,.05)],dau=(.265,.33,.1,.14)),
'02':dict(ho=1,mieng=(.435,.475,.065,.06),mat=[(.435,.37,.09,.05)],dau=(.38,.28,.17,.28)),
'03':dict(ho=1,mieng=(.497,.518,.035,.035),mat=[(.245,.41,.055,.04),(.695,.285,.06,.045)],dau=(.46,.47,.08,.1)),
'04':dict(p=pp(3.1)),
'05':dict(ho=1,mieng=(.347,.45,.035,.045),mat=[(.33,.375,.065,.045),(.755,.39,.085,.04),(.482,.355,.065,.05)],dau=(.27,.28,.15,.25),gio=[(.5,.37,.11,.17,3,8,.35,0)]),
'06':dict(p=mot(.08,.5)),
'07':dict(ho=1,mieng=(.543,.52,.035,.035),mat=[(.52,.465,.08,.05),(.35,.51,.055,.04),(.705,.5,.06,.045),(.547,.215,.065,.05)],dau=(.51,.48,.09,.12),gio=[(.55,.19,.12,.18,3,8,.35,0)]),
'08':dict(ho=1,mieng=(.557,.196,.03,.035),mat=[(.415,.425,.035,.03),(.255,.42,.04,.03)],dau=(.545,.16,.06,.09),gio=[(.68,.38,.25,.15,6,4,.8,4),(.14,.36,.06,.08,5,3,1.6,3),(.1,.65,.1,.1,4,3,1.6,2)]),
'09':dict(p=pp(2.5)),
'23':dict(p=pp(1.25)),
'24':dict(p=mot(.02,.35),gio=[(.9,.15,.12,.12,6,4,.8,4)]),
'25':dict(ho=1,mieng=(.217,.47,.022,.024),mat=[(.203,.425,.04,.025),(.348,.5,.035,.025)],gio=[(.62,.1,.15,.1,5,4,.6,4),(.93,.35,.07,.25,5,6,.5,4),(.51,.27,.08,.15,3,4,.3,0),(.5,.57,.06,.08,2,3,1.7,5)]),
'26':dict(p=mot(.42,.53)),
'27':dict(ho=1,mieng=(.32,.505,.04,.045),mat=[(.293,.43,.065,.045),(.645,.235,.07,.045)],dau=(.25,.43,.12,.16),gio=[(.6,.08,.2,.12,4,3,.35,3)]),
'28':dict(ho=1,mieng=(.57,.35,.04,.035),mat=[(.573,.295,.05,.03),(.23,.255,.055,.035)],dau=(.6,.3,.1,.14),gio=[(.49,.27,.05,.12,6,5,.6,5),(.6,.05,.3,.1,4,3,.35,3)]),
'29':dict(ho=1,mieng=(.54,.265,.06,.05),mat=[(.535,.2,.08,.042),(.2,.435,.055,.04)],gio=[(.5,.45,.17,.5,4,9,2.1,0),(.8,.68,.14,.22,3,8,2.5,0)]),
'30':dict(p=mot(.3,.42)),'31':dict(p=mot(.15,.6)),'33':dict(p=mot(.15,.6)),'35':dict(p=mot(.15,.6)),
'32':dict(ho=1,mieng=(.65,.2,.035,.03),mat=[(.645,.158,.05,.028),(.13,.305,.04,.03),(.31,.4,.035,.025)],dau=(.62,.15,.07,.12),gio=[(.53,.21,.07,.08,5,3,1.6,3),(.53,.6,.07,.08,5,3,1.5,3),(.28,.6,.08,.3,4,8,2.2,0)]),
'34':dict(ho=1,mieng=(.452,.535,.04,.05),mat=[(.455,.375,.075,.055),(.64,.41,.06,.05)],dau=(.33,.35,.2,.35),gio=[(.92,.5,.06,.12,3,3,.8,3)]),
'36b':dict(ho=1,mieng=(.525,.262,.03,.028),mat=[(.51,.208,.05,.03),(.175,.545,.05,.035),(.885,.435,.055,.03)],dau=(.52,.18,.08,.12),gio=[(.37,.12,.1,.1,5,4,.9,4),(.75,.35,.13,.1,5,4,1,4),(.83,.1,.12,.06,5,4,1.2,5)]),
'38':dict(ho=1,mieng=(.54,.715,.035,.042),mat=[(.155,.61,.075,.045),(.315,.635,.065,.045)],dau=(.5,.67,.09,.12),gio=[(.62,.46,.13,.14,6,5,1.8,5),(.87,.35,.12,.22,2,4,.9,0),(.4,.5,.1,.1,4,4,1.8,3)]),
'39':dict(p=mot(.02,.3)),'40':dict(p=mot(.1,.8)),'42':dict(p=mot(.25,.6)),'46':dict(p=mot(.35,.65)),'49':dict(p=pp(1.2)),'50':dict(p=pp(1.5)),
'41':dict(ho=1,mieng=(.487,.327,.022,.022),mat=[(.475,.29,.04,.022)]),
'43':dict(ho=1,mieng=(.377,.435,.035,.04),mat=[(.355,.385,.055,.035),(.48,.56,.05,.035),(.7,.24,.075,.055)],dau=(.33,.35,.12,.17),gio=[(.77,.25,.14,.2,3,8,.35,0)]),
'44':dict(ho=1,mieng=(.5,.513,.035,.04),mat=[(.33,.295,.06,.04),(.72,.335,.06,.04)],dau=(.52,.45,.1,.13),gio=[(.25,.4,.18,.35,2,8,.7,0)]),
'45':dict(ho=1,mieng=(.518,.595,.06,.055),mat=[(.53,.52,.085,.045),(.273,.535,.075,.04)],dau=(.5,.47,.16,.25),gio=[(.77,.72,.15,.2,3,6,1.1,2)]),
'47':dict(gio=[(.28,.2,.25,.12,8,5,2,5),(.5,.65,.3,.35,1,9,2,0),(.8,.35,.1,.15,4,4,1.3,0)]),
'48':dict(ho=1,mieng=(.727,.258,.025,.028),mat=[(.725,.175,.04,.025)],dau=(.7,.17,.08,.12),gio=[(.42,.13,.1,.12,5,4,.8,4),(.9,.2,.1,.2,4,3,.6,3),(.73,.65,.08,.15,5,4,.7,3)]),
'52':dict(p=mot(.3,.42)),'53':dict(p=mot(.2,.7)),'55':dict(p=mot(.2,.5)),'57':dict(p=pp(2.5)),'59':dict(p=mot(.35,.47)),'60':dict(p=mot(.1,.4)),'62':dict(p=mot(.15,.6)),'63':dict(p=mot(.05,.8)),'65':dict(p=mot(.2,.6)),
'51':dict(ho=1,mieng=(.527,.24,.028,.03),mat=[(.537,.195,.045,.025),(.675,.305,.05,.03),(.805,.345,.045,.03)],dau=(.5,.17,.07,.12),gio=[(.3,.15,.12,.1,5,4,.8,4),(.85,.85,.1,.1,4,3,.7,3)]),
'54':dict(ho=1,mieng=(.655,.388,.03,.032),mat=[(.645,.31,.05,.035),(.255,.37,.055,.035),(.465,.365,.045,.035)],dau=(.7,.25,.12,.2),gio=[(.83,.19,.07,.07,5,4,1,4)]),
'56':dict(ho=1,mieng=(.145,.61,.018,.022),mat=[(.29,.475,.03,.025),(.39,.51,.03,.025)],gio=[(.72,.25,.25,.25,4,8,.5,0),(.12,.65,.08,.18,2,9,1.3,0),(.53,.33,.08,.08,5,4,.9,4),(.42,.77,.07,.08,4,2,1.3,3)]),
'58':dict(ho=1,mieng=(.465,.365,.045,.045),mat=[(.45,.295,.075,.04)],dau=(.45,.25,.1,.2),gio=[(.27,.15,.07,.17,9,2,.9,0),(.17,.37,.08,.1,5,5,1,4),(.72,.35,.1,.15,5,4,.8,4)]),
'58p':dict(ho=1,mieng=(.432,.283,.05,.025),mat=[(.412,.246,.085,.022)],dau=(.42,.22,.13,.09),gio=[(.22,.17,.1,.09,9,2,.9,0),(.1,.25,.1,.06,5,5,1,4),(.75,.25,.2,.12,2,5,.4,0)]),
'61':dict(ho=1,mieng=(.445,.49,.025,.035),mat=[(.415,.42,.045,.045),(.675,.325,.055,.035)],dau=(.32,.4,.12,.18)),
'64':dict(ho=1,mieng=(.637,.355,.03,.03),mat=[(.65,.29,.055,.035),(.245,.35,.045,.03),(.385,.35,.045,.03)],dau=(.68,.25,.1,.16),gio=[(.5,.15,.08,.12,3,3,.5,3)]),
'66':dict(ho=1,mieng=(.495,.662,.05,.05),mat=[(.497,.605,.07,.035),(.285,.545,.05,.035)],dau=(.48,.6,.1,.14),gio=[(.77,.28,.1,.12,3,7,.4,0),(.48,.08,.12,.12,3,3,.6,3)]),
'67':dict(gio=[(.53,.6,.2,.3,3,9,2.2,0),(.74,.68,.09,.14,3,8,2.5,0),(.17,.33,.11,.15,3,6,.5,0)]),
'68':dict(ho=1,mieng=(.602,.4,.025,.035),mat=[(.595,.33,.055,.035),(.315,.405,.055,.035)],dau=(.57,.33,.1,.15),gio=[(.13,.55,.09,.14,2,6,.4,0)]),
'36':dict(p=pp(1.6),lap=1.6*3),'36p':dict(p=pp(1.6),lap=1.6*3),'bia':dict(p=pp(3.0),lap=3.0),
}
# cảnh vẽ thêm cho bài học và phim mức Intermediate; m01, m30 có hai người nói nên mỗi người một dòng
C.update({
'm01':dict(mieng=(.315,.465,.035,.045),mat=[(.315,.4,.07,.04),(.745,.435,.065,.04)],dau=(.28,.3,.13,.22)),
'm01q':dict(src='m01',mieng=(.76,.49,.032,.042),mat=[(.315,.4,.07,.04),(.745,.435,.065,.04)],dau=(.76,.35,.12,.24)),
'm15':dict(mieng=(.222,.435,.02,.025),mat=[(.205,.405,.03,.022)],dau=(.19,.42,.07,.1),gio=[(.6,.07,.14,.08,5,4,.5,4),(.95,.4,.06,.25,4,6,.5,4),(.5,.6,.06,.08,2,3,1.7,5)]),
'm20':dict(ho=1,mieng=(.592,.527,.028,.035),mat=[(.45,.38,.06,.04),(.645,.41,.05,.04)],dau=(.72,.35,.18,.3),gio=[(.92,.5,.06,.12,3,3,.8,3)]),
'm22':dict(mieng=(.475,.365,.06,.065),mat=[(.462,.285,.065,.045),(.19,.315,.04,.03),(.755,.37,.045,.035)],dau=(.45,.3,.12,.16),gio=[(.37,.08,.09,.07,5,5,1.6,4),(.5,.6,.17,.4,4,9,2.3,0),(.17,.5,.1,.25,4,8,2.6,0),(.79,.5,.12,.25,4,8,2.5,0),(.7,.24,.12,.06,4,4,1.8,5)]),
'm30':dict(mieng=(.39,.447,.035,.035),mat=[(.365,.36,.085,.05),(.68,.36,.075,.045)],dau=(.31,.3,.13,.24),gio=[(.3,.95,.14,.2,4,2,.6,0),(.7,.95,.14,.2,-4,2,.6,0),(.93,.1,.1,.12,5,4,.5,4)]),
'm30q':dict(src='m30',mieng=(.66,.437,.038,.035),mat=[(.365,.36,.085,.05),(.68,.36,.075,.045)],dau=(.7,.3,.14,.26),gio=[(.3,.95,.14,.2,4,2,.6,0),(.7,.95,.14,.2,-4,2,.6,0),(.93,.1,.1,.12,5,4,.5,4)]),
'm33':dict(ho=1,mieng=(.77,.58,.045,.055),mat=[(.3,.395,.055,.035),(.585,.33,.055,.035)],dau=(.75,.57,.08,.12),gio=[(.13,.55,.09,.14,2,6,.4,0)]),
'qu':dict(mieng=(.5,.295,.065,.07),mat=[(.5,.185,.125,.055)],dau=(.5,.2,.14,.18)),
})
# phim mức Intermediate: mỗi nhịp dùng cảnh nào, im: người trong cảnh không nói ở nhịp đó
B2=['00','m01','m01q','01','07','08','10','11','12 im','14','16','17','20','19','23','m15','30','27','28','31','m20',None,'m22','39','48','49','52','58','57','63','m30','m30q','qu','m33'];DUNG={'27p':('58p',27)}
def mem(h,w,e):
    X,Y=np.meshgrid(np.arange(w),np.arange(h));d=((X/w-e[0])/e[2])**2+((Y/h-e[1])/e[3])**2
    return np.clip((1.25-d)/.6,0,1).astype(np.float32)[...,None]
def quay(k,ra=None,b=None):
    cv2.setNumThreads(1);c=C[k];n=int(k[:2]) if k[:2].isdigit() else 0;ten=k;k=c.get('src',k);g=cv2.imread(f'{S}/tuthe/d{k}.webp');doc_=g.shape[0]>g.shape[1];W,H=(832,1248) if doc_ else (1152,768);a=cv2.resize(g,(W,H),interpolation=cv2.INTER_AREA)
    b=b or (TL[n] if 'lap' not in c else None);O=ra or f'{RA}{ten}';D=c.get('lap') or b['e']-b['t'];P=Noi(a,doc(f'{S}/tuthe/p{k}.webp',(W,H))) if 'p' in c else None
    V=None;f=f'{S}/tuthe/v{k}.webp'
    if os.path.exists(f) and (c.get('mat') or c.get('mieng')):
        N=Noi(a,doc(f,(W,H)));V=[N.o(i/8).astype(np.float32) for i in range(9)];mm=np.maximum.reduce([mem(H,W,e) for e in (c['mieng'] if isinstance(c['mieng'],list) else [c['mieng']])]) if c.get('mieng') else None;mt=[mem(H,W,e) for e in c.get('mat',[])]
    vu=None
    if 'vung' in c: vu=np.clip((c['vung']-np.arange(W)/W)/.06+.5,0,1).astype(np.float32)[None,:,None]
    X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32));gs=lambda e:np.exp(-(((X/W-e[0])/e[2])**2+((Y/H-e[1])/e[3])**2)).astype(np.float32)
    gi=[(gs(x),x) for x in c.get('gio',[])];dau=gs(c['dau']) if c.get('dau') else None
    nhay=c.get('blink') or [x for x in (.55,2.7,4.6,6.9) if x<D-.4];poster=.0
    pr=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','slow','-crf','28','-pix_fmt','yuv420p','-g','24','-movflags','+faststart',f'{O}.mp4'],stdin=subprocess.PIPE);e=0.;nd=0.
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
                ph=2*pi*x[6]*t;s=np.sin(ph-x[7]*(X/W*6+Y/H*3)).astype(np.float32) if x[7] else sin(ph);s2=np.cos(ph*(1 if 'lap' in c else .93)-x[7]*(X/W*5)).astype(np.float32) if x[7] else sin(ph+1);dx+=w*x[4]*s;dy+=w*x[5]*s2
            if dau is not None:dx+=dau*(3*sin(1.7*t)+4*nd);dy+=dau*(2*sin(2.3*t+1)+9*nd)
            F=cv2.remap(F,X-dx,Y-dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        F=np.clip(F,0,255).astype(np.uint8)
        if i==0:cv2.imwrite(f'{O}.webp',F,[cv2.IMWRITE_WEBP_QUALITY,84])
        pr.stdin.write(F.tobytes())
    pr.stdin.close();pr.wait();print(ten,round(D,1),'giây',os.path.getsize(f'{O}.mp4')//1024,'KB','V' if V else '',flush=True)
def quayb(a):
    ten,k,n=a;im=k.endswith(' im');b=dict([b for s in json.load(open(R+'audio/ep01/b.json'))['s'] for b in s['b']][n])
    if im: b['m']=''
    os.makedirs(R+'truyen/ep01b/hinh',exist_ok=True);quay(k.split()[0],R+'truyen/ep01b/hinh/'+ten,b)
# tập 2 trở đi: quay02.py, quay03.py… mỗi tệp có C (như bảng C ở trên, thêm n = nhịp nếu khác số trong mã, den = nhịp cuối khi một tranh dùng cho mấy nhịp liền)
def tap(t):                                                  # python3 quaycanh.py 2 [mã...]: phim câm của tập 2, tự bỏ qua hình chưa có
    global C,TL,RA
    C={f'{t}-{k}':v for k,v in __import__(f'quay0{t}').C.items()};TL=[b for s in json.load(open(R+f'audio/ep0{t}/a.json'))['s'] for b in s['b']];RA=R+f'truyen/ep0{t}/hinh/';os.makedirs(RA,exist_ok=True)
def quayt(a):
    t,k=a;tap(t)
    if 'lap' in C[k]:                                        # bìa: chạy vòng lap giây (Hz của gio phải là bội của 1/lap cho khớp vòng), kèm bản ở img/sach
        quay(k,RA+k[2:]);shutil.copy(RA+k[2:]+'.mp4',R+f'img/sach/ep0{t}-{k[2:]}.mp4');return
    n=C[k].get('n') or int(k[2:4]);b=dict(TL[n]);b['e']=TL[C[k].get('den',n)]['e'];quay(k,RA+k[2:],b)
def quaytb(a):                                               # python3 quaycanh.py 2b [nhịp...]: phim mức Intermediate, cảnh của từng nhịp ở bảng B trong quay02.py ('57 im': người trong cảnh không nói)
    t,i,k=a;tap(t);k,*im=k.split();b=dict([b for s in json.load(open(R+f'audio/ep0{t}/b.json'))['s'] for b in s['b']][i])
    if im: b['m']=''
    ra=R+f'truyen/ep0{t}b/hinh/';os.makedirs(ra,exist_ok=True);quay(f'{t}-{k}',f'{ra}{i:02d}',b)
co=lambda k,c:all(os.path.exists(f'{S}/tuthe/{x}{c.get("src",k)}.webp') for x in ['d']+['p']*('p' in c)+['v']*bool(c.get('mat') or c.get('mieng')))
if __name__=='__main__' and sys.argv[1:2] and sys.argv[1] in '2345678':
    t=sys.argv[1];tap(t);K=[k for k in C if (k[2]!='b' or k[2:]=='bia') and (not sys.argv[2:] or k[2:] in sys.argv[2:]) and co(k,C[k])];print(len(K),'cảnh, thiếu hình:',[k for k in C if not co(k,C[k])])
    with ProcessPoolExecutor(4) as x:list(x.map(quayt,[(t,k) for k in K]))
elif __name__=='__main__' and sys.argv[1:2] and sys.argv[1][0] in '2345678' and sys.argv[1][1:]=='b':
    t=sys.argv[1][0];tap(t);L=[(t,i,k) for i,k in enumerate(__import__('quay0'+t).B) if not sys.argv[2:] or f'{i:02d}' in sys.argv[2:]];d=lambda x:(lambda k:k in C and co(k,C[k]))(f'{t}-'+x[2].split()[0])
    print('thiếu hình:',[x[1:] for x in L if not d(x)])
    with ProcessPoolExecutor(4) as x:list(x.map(quaytb,[x for x in L if d(x)]))
elif __name__=='__main__' and sys.argv[1:2]==['b']:             # python3 quaycanh.py b [nhịp...]: phim mức Intermediate
    L=[(f'{i:02d}',k,i) for i,k in enumerate(B2) if k]+[(t,k,n) for t,(k,n) in DUNG.items()];L=[x for x in L if not sys.argv[2:] or x[0] in sys.argv[2:]]
    with ProcessPoolExecutor(4) as x:list(x.map(quayb,L))
elif __name__=='__main__':
    K=sys.argv[1:] or list(C);K=[k for k in K if os.path.exists(f'{S}/tuthe/d{k}.webp') and ('p' not in C[k] or os.path.exists(f'{S}/tuthe/p{k}.webp')) and (not C[k].get('mat') or os.path.exists(f'{S}/tuthe/v{k}.webp'))];print(K)
    with ProcessPoolExecutor(4) as x:list(x.map(quay,K))
