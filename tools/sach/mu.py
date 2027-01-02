"""Cắt năm chiếc mũ trong ve/mu.png ra img/sach/nguoi/mu-*.webp (bảng MU, MU_DAT trong js/nguoi.js đặt lên đầu)."""
import cv2,os,numpy as np
S=os.path.dirname(os.path.abspath(__file__));im=cv2.imread(S+'/ve/mu.png');H,W=im.shape[:2]
lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32);nen=cv2.GaussianBlur(lab,(0,0),60)*0+np.median(lab[:200].reshape(-1,3),0);D=np.linalg.norm((lab-nen)*[.8,1.6,1.6],axis=2)
m=(D>13).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8));n,l,st,_=cv2.connectedComponentsWithStats(m);L=sorted([i for i in range(1,n) if st[i,4]>6000],key=lambda i:st[i,0])
assert len(L)==5,len(L)
for i,t in zip(L,['band','non','wrap','crown','helmet']):
    a=(l==i).astype(np.uint8)
    lo=cv2.connectedComponentsWithStats(1-a)                                    # lỗ nhỏ giữa mũ là hoa văn sáng, lấp lại; lỗ to là chỗ trống thật
    for j in range(1,lo[0]):
        if lo[2][j,4]<900: a[lo[1]==j]=1
    x,y,w,h=cv2.boundingRect(a)
    if t=='wrap':                                                                # bỏ vành mỏng phía dưới để trán lộ ra
        ho=[j for j in range(1,lo[0]) if 900<=lo[2][j,4]<60000];hj=max(ho,key=lambda j:lo[2][j,4]);hx,hy,hw,hh=lo[2][hj,:4];cx=hx+hw/2
        for X in range(W):
            c=np.where(lo[1][:,X]==hj)[0]
            if len(c): a[c.min():,X]=0
        duoi=np.where(lo[1]==hj);yl=int(np.median(duoi[0]));a[yl+6:]=0
        x,y,w,h=cv2.boundingRect(a)
    al=cv2.GaussianBlur(cv2.erode(a*255,np.ones((3,3),np.uint8)),(0,0),.9)
    o=np.dstack([im,al])[y-2:y+h+2,x-2:x+w+2];cv2.imwrite(f'{S}/../../img/sach/nguoi/mu-{t}.webp',o,[cv2.IMWRITE_WEBP_QUALITY,90]);print(t,o.shape[1],o.shape[0])
