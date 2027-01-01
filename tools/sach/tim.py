"""Tìm chỗ mắt, miệng bằng cách so hình gốc d với hình nhắm mắt v: python3 tim.py <ra.jpg> <mã...>
In từng vùng khác nhau [x, y, rộng, cao] theo tỉ lệ khung hình, vẽ số lên ảnh để chọn."""
import sys,os,cv2,numpy as np
S=os.path.dirname(os.path.abspath(__file__))
from noi import khop
def doc(k):
    for f in (f'{S}/tuthe/{k}.webp',f'{S}/ve/{k}.png'):
        if os.path.exists(f): return cv2.resize(cv2.imread(f),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
def vung(d,v):
    a,b=doc(d),doc(v);b=khop(a,cv2.resize(b,(a.shape[1],a.shape[0])));h,w=a.shape[:2]
    g=lambda x:cv2.GaussianBlur(cv2.cvtColor(x,cv2.COLOR_BGR2LAB),(0,0),1.5).astype(np.float32)
    D=np.abs(g(a)-g(b)).sum(2);m=(D>max(26,np.percentile(D,98.2))).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,15),np.uint8))
    n,_,st,_=cv2.connectedComponentsWithStats(m);L=[]
    for x,y,bw,bh,s in st[1:]:
        if s<w*h*.00012: continue
        L.append((float(D[y:y+bh,x:x+bw].mean()*s),x,y,bw,bh))
    return a,[tuple(round(float(z),3) for z in ((x+bw/2)/w,(y+bh/2)/h,bw/w/2*1.3+.004,bh/h/2*1.3+.005)) for _,x,y,bw,bh in sorted(L,reverse=True)[:10]]
if __name__=='__main__':
    O=[]
    for k in sys.argv[2:]:
        t=k[1:] if k[0]=='b' else k;d,v=('b'+t,'b'+t+'v') if k[0]=='b' else ('d'+k,'v'+k);a,L=vung(d,v);h,w=a.shape[:2];print(k,' '.join(f'{i}:{x}' for i,x in enumerate(L)))
        for i,(x,y,r,c) in enumerate(L):
            p=(int((x-r)*w),int((y-c)*h));cv2.rectangle(a,p,(int((x+r)*w),int((y+c)*h)),(0,0,255),2);cv2.putText(a,str(i),(p[0],p[1]-4),0,.9,(0,0,0),5);cv2.putText(a,str(i),(p[0],p[1]-4),0,.9,(255,255,0),2)
        cv2.putText(a,k,(8,30),0,1,(255,255,255),3);O.append(cv2.resize(a,(620,int(620*h/w))))
    while len(O)%3: O.append(np.full_like(O[0],255))
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(O[i:i+3]) for i in range(0,len(O),3)]))
