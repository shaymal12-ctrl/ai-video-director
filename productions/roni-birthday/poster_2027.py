# 2023 -> 2027 on the user's own poster: only the last digit changes
import cv2,numpy as np
P=cv2.imread('/root/.claude/uploads/b3543ffc-c414-5cdc-9a61-79d8528ad0ff/257aa5ea-image.jpg').astype(np.float32);S=8;ox,oy=500,140
def bez(p0,segs):
    o=[]
    for a,b,c in segs:
        t=np.linspace(0,1,60)[:,None];a,b,c,p=map(np.array,(a,b,c,p0));o.append((1-t)**3*p+3*(1-t)**2*t*a+3*(1-t)*t*t*b+t**3*c);p0=tuple(c)
    return np.vstack(o)
pts=bez((484,262),[((482,150),(512,78),(588,77)),((655,76),(690,112),(765,104)),((800,100),(822,90),(838,74)),((838,150),(806,206),(770,268)),((722,350),(706,425),(716,512)),((722,562),(698,597),(650,597)),((600,597),(572,560),(576,508)),((584,408),(668,322),(772,206)),((735,222),(690,222),(640,210)),((566,192),(504,196),(484,262))])
q=pts/2+[ox,oy]                                     # poster pixels
m=np.zeros((400*S,300*S),np.uint8);X0,Y0=700,120;cv2.fillPoly(m,[np.round((q-[X0,Y0])*S).astype(np.int32)],255);m=cv2.resize(m,(300,400),interpolation=cv2.INTER_AREA).astype(np.float32)/255
M7=np.zeros((960,960),np.float32);w=min(300,960-X0);M7[Y0:Y0+400,X0:X0+w]=m[:,:w]
# old digit: bright copper pixels, one big component
b=((P[...,1]>95)&(P[...,2]>140)).astype(np.uint8);b[:,:733]=0;b[340:352,:738]=0;b[:172]=0;b[446:]=0
n,l,s,_=cv2.connectedComponentsWithStats(b,connectivity=4);big=np.isin(l,[i for i in range(1,n) if s[i][4]>400]).astype(np.uint8);print([int(s[i][4]) for i in range(1,n) if s[i][4]>1500])
fillh=cv2.morphologyEx(big,cv2.MORPH_CLOSE,np.ones((7,7)));old=cv2.dilate(fillh,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
# colour of the metal as a function of the diagonal, measured on the old digit
yy,xx=np.mgrid[:960,:960];dg=xx+yy;core=cv2.erode(big,np.ones((5,5)))>0;lo,hi=int(dg[core].min()),int(dg[core].max());D=np.arange(lo,hi+1)
lut=np.array([[np.median(P[...,c][core&(abs(dg-d)<=1)]) if (core&(abs(dg-d)<=1)).sum()>4 else np.nan for c in range(3)] for d in D])
for c in range(3):
    v=lut[:,c];k=~np.isnan(v);lut[:,c]=cv2.GaussianBlur(np.interp(D,D[k],v[k])[None].astype(np.float32),(0,0),2.2)[0]
metal=np.stack([np.interp(dg,D,lut[:,c]) for c in range(3)],-1).astype(np.float32)
# background under the old digit: smooth surface fitted on clean dark pixels nearby
R=np.s_[150:470,715:960];r=P[R];Y,X=[(v[R]-c)/150 for v,c in((yy,310),(xx,840))];cl=(r[...,2]<118)&(r[...,1]<45)&(cv2.dilate(old,np.ones((5,5)))[R]==0)
T=np.stack([X**i*Y**j for i in range(5) for j in range(5-i)],-1);bg=np.stack([(T@np.linalg.lstsq(T[cl],r[...,c][cl],rcond=None)[0]) for c in range(3)],-1).astype(np.float32);print('fit error',np.abs(bg-r)[cl].mean().round(2))
o=P.copy();a=cv2.GaussianBlur(old.astype(np.float32),(0,0),1.2)[R][...,None];o[R]=r*(1-a)+(bg+np.random.default_rng(1).normal(0,1.2,bg.shape))*a
A=M7[...,None];o=o*(1-A)+metal*A
o=o.clip(0,255);cv2.imwrite('poster.jpg',o,[1,97]);cv2.imwrite('poster_2027.png',o.astype(np.uint8));cv2.imwrite('p7.png',np.hstack([cv2.resize(o,(960,960)),cv2.resize(o[140:480,500:960],None,fx=2.0,fy=2.0,interpolation=3)[:680].repeat(1,0) if 0 else cv2.copyMakeBorder(cv2.resize(o[140:480,500:960],None,fx=2,fy=2,interpolation=3),0,280,0,0,cv2.BORDER_CONSTANT)]))
