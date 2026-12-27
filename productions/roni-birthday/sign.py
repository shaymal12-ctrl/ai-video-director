import cv2,numpy as np
L=cv2.imread('/root/.claude/uploads/b3543ffc-c414-5cdc-9a61-79d8528ad0ff/257aa5ea-image.jpg').astype(np.float32)
def sign():
    y0,x0=755,700;c=L[y0:945,x0:950];hsv=cv2.cvtColor(c.astype(np.uint8),cv2.COLOR_BGR2HSV);a=np.clip((c[...,1]-55)/60,0,1)
    n,lb,st,_=cv2.connectedComponentsWithStats((a>.25).astype(np.uint8),connectivity=8);keep=np.zeros(a.shape,np.uint8)
    for i in range(1,n):
        x,y,w,h,ar=st[i]
        if ar>60 and x+x0>715:keep[lb==i]=1
    a*=cv2.dilate(keep,np.ones((3,3)));S=640;s=S/250;M=np.float32([[s,0,0],[0,s,(S-190*s)/2]])
    A=cv2.warpAffine(a,M,(S,S),flags=cv2.INTER_CUBIC).clip(0,1)[...,None];C=cv2.warpAffine(c/np.maximum(a,.35)[...,None]*np.minimum(1,np.maximum(a,.35))[...,None],M,(S,S),flags=cv2.INTER_CUBIC)
    g=np.array([44,14,108],np.float32)*(1.1-.3*np.linspace(0,1,S)[:,None,None]);im=np.broadcast_to(g,(S,S,3)).copy();ys,xs=np.where(A[...,0]>.5);dx=S//2-(xs.min()+xs.max())//2;dy=S//2-(ys.min()+ys.max())//2;R=np.float32([[1,0,dx],[0,1,dy]]);A=cv2.warpAffine(A,R,(S,S))[...,None];C=cv2.warpAffine(C,R,(S,S))
    im=im*(1-A)+C*A;cv2.rectangle(im,(0,0),(S-1,S-1),(70,150,205),14);return im.clip(0,255)
def put(big,tex,box,light=1.,blur=.6,glow=0.):
    x,y,w,h=box;H,W=big.shape[:2];th,tw=tex.shape[:2];q=np.float32([[x,y],[x+w,y],[x+w,y+h],[x,y+h]]);M=cv2.getPerspectiveTransform(np.float32([[0,0],[tw,0],[tw,th],[0,th]]),q)
    t=cv2.GaussianBlur(tex,(0,0),max(.1,tw/w*.4));t=cv2.warpPerspective(t,M,(W,H));m=cv2.warpPerspective(np.ones((th,tw),np.float32),M,(W,H))
    t=cv2.GaussianBlur(t,(0,0),blur);m=cv2.GaussianBlur(m,(0,0),blur)[...,None];sh=cv2.GaussianBlur(m,(0,0),10)[...,None]
    big=big*(1-.25*sh*(1-m));big=big*(1-m)+t*light
    if glow:big=big+cv2.GaussianBlur(t,(0,0),32)*glow*(1-m)
    return big.clip(0,255)
if __name__=='__main__':
    s=sign();cv2.imwrite('sign.png',s);d,n=[cv2.imread(f'bg{i}.png').astype(np.float32) for i in(1,3)]
    cv2.rectangle(d,(895,352),(925,360),(35,35,35),-1);cv2.rectangle(n,(985,752),(1010,760),(20,20,20),-1)
    A1=put(d,s,(775,285,125,125),.92,1.0);A2=put(n,s,(828,690,160,160),1.05,.6,.5)
    P=L.copy();cv2.rectangle(P,(0,0),(959,959),(45,45,45),26);n2=cv2.imread('bg3.png').astype(np.float32);cv2.rectangle(n2,(905,1130),(918,1215),(25,25,25),-1);cv2.rectangle(n2,(1022,1130),(1035,1215),(25,25,25),-1);B=put(n2,P,(845,900,235,235),1.0,.5,.35)
    for k,v in(('A1',A1),('A2',A2),('B',B)):cv2.imwrite(k+'.png',v)
    cv2.imwrite('mock.jpg',np.hstack([cv2.resize(v,(720,1280),interpolation=3) for v in(A1,A2,B)]))
