"""Cắt nhân vật khỏi nền, kèm mặt nạ đổi màu (đỏ: áo, lục: tóc, lam: giày), ra img/sach/nguoi/. In bảng kích thước để chép vào CO trong js/nguoi.js.
  python3 tools/sach/nguoi.py      chạy trong thư mục có isnet.onnx (github.com/danielgatis/rembg, bản v0.0.0, isnet-general-use.onnx); cần onnxruntime, opencv, numpy
gb-dung.webp cắt từ img/sach/bai/gb.webp, khung (40..860, 205..1140), thu còn 300 điểm."""
import sys,os,json,numpy as np,cv2,onnxruntime as o
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))+'/';s=o.InferenceSession('isnet.onnx');n=s.get_inputs()[0].name
CD={'quan':'dung mung nghi chao jump buon'.split(),'quee':'dung mung nghi chao jump buon'.split(),'quy':'dung mung nghi chao jump buon sleep'.split()}
KQ={}
def mo(a):return cv2.GaussianBlur(a.astype('f4'),(0,0),1.3)
for h,L in CD.items():
  for d in L:
    k=f'{h}-{d}';f=next((p for p in (f'{R}tools/sach/ve/b{h}_{d}.png',f'{R}tools/sach/ve/{k}.png',f'{R}img/sach/bai/{k}.webp') if os.path.exists(p)),None)
    im=cv2.imread(f);im=cv2.resize(im,(1152,round(im.shape[0]*1152/im.shape[1])),interpolation=cv2.INTER_AREA) ;H,W=im.shape[:2]
    a=cv2.resize(im,(1024,1024),interpolation=cv2.INTER_AREA)[:,:,::-1].astype('f4')/255-.5
    y=s.run(None,{n:a.transpose(2,0,1)[None]})[0][0,0];y=(y-y.min())/(y.max()-y.min());m=cv2.resize(y,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1)
    b=(m>.35).astype('u1');c,l,st,_=cv2.connectedComponentsWithStats(b);g=1+np.argmax(st[1:,4]);kk=cv2.dilate((l==g).astype('u1'),np.ones((7,7)));m=np.clip((m*kk-.08)/.84,0,1)
    # màu viền lấy từ phần đặc bên trong để không dính nền cũ
    ho=((m<.93)&(cv2.dilate((m>.02).astype('u1'),np.ones((5,5)))>0)).astype('u1');im=np.where(ho[...,None]>0,cv2.inpaint(im,ho,4,cv2.INPAINT_TELEA),im)
    ys,xs=np.where(m>.1);x0,x1,y0,y1=max(0,xs.min()-4),min(W,xs.max()+5),max(0,ys.min()-4),min(H,ys.max()+5)
    im,m=im[y0:y1,x0:x1],m[y0:y1,x0:x1];hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype('f4');hu,sa,va=hsv[...,0]*2,hsv[...,1]/255,hsv[...,2]/255;hh,ww=m.shape;yy=np.mgrid[0:hh,0:ww][0]/hh;don=m>.3
    ms=np.zeros((hh,ww,3),'f4')
    if h!='quy':
        da=(hu<34)&(sa>.38)&(va>.35);duoi=.72 if d=='jump' else .80
        kin=lambda z,k:cv2.morphologyEx(z.astype('u1'),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)))>0
        if h=='quan':
            ao=(hu>=36)&(hu<68)&(sa>.42)&(va>.3)&(yy>.2)&(yy<.72);xanh=((hu>=68)&(hu<170)&(sa>.2))|((hu>=50)&(va<.5));ao=kin(ao,9)&~da&~xanh&(va>.3)
        else:
            ao=(hu>=100)&(hu<225)&(sa>.16)&(yy>.25)&(yy<.9 if d=='jump' else yy<.82);cuc=(hu>=36)&(hu<62)&(sa>.55)&(va>.5);ao=kin(ao,19)&~da&~cuc&~((sa<.3)&(hu<80))
        toc=(va<.40)&(yy<.42)&~((hu>70)&(hu<160)&(sa>.35));toc=kin(toc,5)&~da&(yy<.45)
        if h=='quan': giay=(yy>duoi)&(sa<.34)&(va>.35);giay=kin(giay,21)&(yy>duoi)&~((hu<30)&(sa>.5))&~((va<.35)&(hu>200))
        else: giay=(yy>duoi)&((hu<14)|(hu>340))&(sa>.45);giay=kin(giay,15)&(yy>duoi)
        for i,z in enumerate((ao,toc,giay)):
            z=(z&don).astype('u1');z=cv2.morphologyEx(z,cv2.MORPH_OPEN,np.ones((3,3)));z=cv2.morphologyEx(z,cv2.MORPH_CLOSE,np.ones((7,7)))
            c,l,st,_=cv2.connectedComponentsWithStats(z);mi=.00035*hh*ww if i!=1 else .02*hh*ww
            for j in range(1,c):
                if st[j,4]<mi: z[l==j]=0
            ms[...,i]=mo(z)
    sc=min(1,620/ hh) if d!='sleep' else .6
    w2,h2=round(ww*sc),round(hh*sc);rs=lambda a:cv2.resize(a,(w2,h2),interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'{R}img/sach/nguoi/{k}.webp',np.dstack([rs(im),(rs(m.astype('f4'))*255).astype('u1')]),[cv2.IMWRITE_WEBP_QUALITY,84])
    if h!='quy': cv2.imwrite(f'{R}img/sach/nguoi/{k}-m.webp',cv2.resize((rs(ms)*255).astype('u1')[...,::-1],(w2//2,h2//2),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,60])
    Hd=globals().setdefault('HD',{}); Hd.setdefault(h,(hh,y1)); KQ[k]=[w2,h2,round(hh/Hd[h][0],3),round((Hd[h][1]-y1)/Hd[h][0],3)];print(k,f.split('/')[-1],w2,h2,round(y0/H,2),round(y1/H,2),flush=True)
print(json.dumps(KQ))
