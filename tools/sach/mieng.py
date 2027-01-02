"""Cắt hình khoang miệng (ve/mieng.png, khung vẽ 420x420 bắt đầu ở 6,-36) thành nền và ba mảnh cử động: hàm dưới, môi trên, môi dưới. Ra img/sach/mieng-*.webp, js/steps/sound.js dùng."""
import cv2,os,numpy as np
S=os.path.dirname(os.path.abspath(__file__));R=S+'/../../img/sach/';N=1008;K=N/420
im=cv2.resize(cv2.imread(S+'/ve/mieng.png'),(N,N),interpolation=cv2.INTER_AREA);P=lambda L:np.int32([[(x-6)*K,(y+36)*K] for x,y in L])
def khoi(L,mo=2.2): m=np.zeros((N,N),np.uint8);cv2.fillPoly(m,[P(L)],255);return cv2.GaussianBlur(m,(0,0),mo)
b,g,r=[x.astype(int) for x in cv2.split(im)];nen=((b>200)&(g>205)&(r<215)).astype(np.uint8)*255;nen=cv2.morphologyEx(nen,cv2.MORPH_OPEN,np.ones((3,3)));mat=255-cv2.GaussianBlur(cv2.dilate(nen,np.ones((3,3))),(0,0),1)
toi=((r<150)&(g<22)&(b<60)&(r>70)).astype(np.uint8)*255                      # lòng khoang miệng
toi=cv2.morphologyEx(toi,cv2.MORPH_CLOSE,np.ones((5,5)))
# môi: vùng đỏ phía trước răng
do=((r>150)&(g<150)&(r-g>75)).astype(np.uint8)*255;yy,xx=np.mgrid[0:N,0:N];X=xx/K+6;Y=yy/K-36
def manh(m): m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15)));n,l,st,_=cv2.connectedComponentsWithStats(m);i=1+np.argmax(st[1:,4]);m=(l==i).astype(np.uint8)*255;return cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)))
M1=manh(np.where((X>309)&(X<350)&(Y>168)&(Y<207),do,0).astype(np.uint8));M2=manh(np.where((X>309)&(X<350)&(Y>210)&(Y<246),do,0).astype(np.uint8))
def ghi(t,a,anh=im):
    a=cv2.GaussianBlur(a,(0,0),.8);ys,xs=np.where(a>2);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;o=np.dstack([anh,a])[y0:y1,x0:x1];cv2.imwrite(f'{R}mieng-{t}.webp',o,[cv2.IMWRITE_WEBP_QUALITY,90]);print(f'{t}: x="{x0/K+6:.1f}" y="{y0/K-36:.1f}" width="{(x1-x0)/K:.1f}" height="{(y1-y0)/K:.1f}"')
ghi('tren',cv2.erode(M1,np.ones((3,3))));ghi('duoi',cv2.erode(M2,np.ones((3,3))))
c=lambda x,y:np.array(im[int((y+36)*K),int((x-6)*K)],np.float32)
def bo(A,M,da,mep):                                                            # xoá môi: bên trong mép mặt là màu da, ngoài là nền
    m=cv2.GaussianBlur(cv2.dilate(M,np.ones((11,11))),(0,0),1.5)[...,None]/255.*(X>311.5)[...,None];v=np.clip((mep-X)*K/2+.5,0,1)[...,None];return A*(1-m)+(c(*da)*v+c(365,300)*(1-v))*m
G=bo(im.astype(np.float32),M2,(316,256),326);mat=np.where((cv2.dilate(M2,np.ones((11,11)))>0)|(Y<216),np.minimum(mat,(np.clip((326-X)*K/2+.5,0,1)*255).astype(np.uint8)),mat)
# hàm dưới: da cằm, sàn miệng, răng dưới; không lấy lòng khoang và nền
ham=khoi([(146,290),(200,280),(262,262),(284,232),(296,213),(322,213),(340,238),(345,300),(300,325),(232,324),(206,344),(200,372),(146,372)],2)
ham=np.minimum(ham,255-cv2.GaussianBlur(toi,(0,0),.8));ham=np.minimum(ham,mat);chan=np.clip((372-Y)/34,0,1);ham=(ham*chan).astype(np.uint8);ghi('ham',ham,G.astype(np.uint8))
# nền: bỏ môi và hàm dưới, chỗ hàm để lại là lòng khoang miệng
B=bo(im.astype(np.float32),M1,(314,168),322);B=bo(B,M2,(316,256),322).astype(np.uint8)
long=khoi([(120,270),(200,262),(262,240),(284,204),(318,204),(319,262),(300,296),(250,302),(200,306),(160,318),(146,330),(120,330)],1.5)[...,None]/255.;mau=np.full((N,N,3),(26,3,104),np.float32)
tr=khoi([(319,206),(350,206),(350,330),(306,330),(319,262)],2)[...,None]/255.;nm=np.array(im[int(300*K),int(360*K)],np.float32)
giu=((toi>0)|((Y<212)&(toi==0)))[...,None];F=B.astype(np.float32);F=F*(1-tr)+nm*tr;F=np.where(giu&(X[...,None]<318),B,F*(1-long)+mau*long)
cv2.imwrite(R+'mieng-nen.webp',F.clip(0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,84])
