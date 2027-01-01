"""nội suy giữa hai khung cùng cảnh bằng dòng quang học hai chiều"""
import cv2,numpy as np
def doc(p,size=None):
    i=cv2.imread(p); return cv2.resize(i,size,interpolation=cv2.INTER_AREA) if size else i
def khop(a,b):
    """canh b trùng a (nếu máy vẽ xê nhẹ cả hình)"""
    ga,gb=[cv2.GaussianBlur(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),(0,0),2).astype(np.float32)/255 for x in(a,b)]
    M=np.eye(2,3,dtype=np.float32)
    try: _,M=cv2.findTransformECC(ga,gb,M,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,80,1e-5),None,5)
    except cv2.error: return b
    return cv2.warpAffine(b,M,(a.shape[1],a.shape[0]),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
def dong(a,b):
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);d.setFinestScale(1);d.setVariationalRefinementIterations(5)
    g=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY);f=d.calc(g(a),g(b),None);return cv2.GaussianBlur(f,(0,0),3)
class Noi:
    def __init__(s,a,b,canh=True):
        s.a=a;s.b=khop(a,b) if canh else b;s.f=dong(a,s.b);s.g=dong(s.b,a);h,w=a.shape[:2];s.X,s.Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    def o(s,u):
        if u<=.002:return s.a
        if u>=.998:return s.b
        # dòng tại thời điểm u, xấp xỉ tuyến tính hai chiều
        ft0=-(1-u)*u*s.f+u*u*s.g;ft1=(1-u)**2*s.f-u*(1-u)*s.g
        A=cv2.remap(s.a,s.X+ft0[...,0],s.Y+ft0[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);B=cv2.remap(s.b,s.X+ft1[...,0],s.Y+ft1[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        k=u*u*(3-2*u);return cv2.addWeighted(A,1-k,B,k,0)
