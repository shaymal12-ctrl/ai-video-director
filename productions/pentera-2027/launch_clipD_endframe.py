import cv2,numpy as np,sys
V,W=sys.argv[1:]
s=cv2.imread(V+'/09_Rocket.png'); r=s[0:745,105:285].copy(); h,w=r.shape[:2]
# grabcut with a hand built prior
m=np.full((h,w),cv2.GC_BGD,np.uint8)
def P(p,v): cv2.fillPoly(m,[np.int32([[x-105,y] for x,y in p])],v)
P([(189,0),(203,0),(205,60),(222,100),(234,200),(250,290),(268,340),(268,744),(120,744),(122,340),(140,290),(157,200),(170,100),(186,60)],cv2.GC_PR_FGD)
P([(194,5),(198,5),(200,70),(212,110),(224,196),(226,683),(165,683),(166,196),(180,110),(192,70)],cv2.GC_FGD)
P([(144,310),(154,345),(154,720),(134,720),(134,345)],cv2.GC_FGD); P([(246,310),(255,345),(255,720),(235,720),(235,345)],cv2.GC_FGD)
cv2.grabCut(r,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
a=np.isin(m,(1,3)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(a); a=(l==1+st[1:,4].argmax()).astype(np.float32)
a=cv2.erode(a,np.ones((2,2)))
S=2.05
r=cv2.resize(r,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4); a=cv2.GaussianBlur(cv2.resize(a,(r.shape[1],r.shape[0]),interpolation=cv2.INTER_CUBIC),(0,0),1.1).clip(0,1)
r=cv2.addWeighted(r,1.5,cv2.GaussianBlur(r,(0,0),1.6),-.5,0)
r=cv2.rotate(r,cv2.ROTATE_90_CLOCKWISE); a=cv2.rotate(a,cv2.ROTATE_90_CLOCKWISE)
pad=cv2.imread(V+'/10_LaunchPad.png'); sky=cv2.rotate(pad[60:740,0:620],cv2.ROTATE_90_CLOCKWISE)
sky=cv2.GaussianBlur(cv2.resize(sky,(1400,1276),interpolation=cv2.INTER_CUBIC),(0,0),3)[250:970,60:1340]
o=sky.astype(np.float32); H,WW=r.shape[:2]; print(r.shape)
y0=360-H//2; x0=1262-WW
xs=max(0,-x0); rr=r[:,xs:].astype(np.float32); aa=a[:,xs:,None]
# warm sun from above-left
yy=np.arange(H)-H/2
g=np.ones(H)
for c,R in ((0,72),(-103,33),(103,33)):
    t=(yy-c)/R; k=np.abs(t)<=1.02; n=np.clip(-t[k],-1,1); g[k]=.50+.62*np.clip(np.cos(np.arcsin(n)-.75),0,1)+.22*np.exp(-((n-.62)/.16)**2)
g=cv2.GaussianBlur(g.astype(np.float32).reshape(-1,1),(1,0),1.2)[:,None] if 0 else g[:,None,None]; rr=np.clip(rr*g*np.float32([.93,1.0,1.09]),0,255)
X=max(0,x0); o[y0:y0+H,X:X+rr.shape[1]]=o[y0:y0+H,X:X+rr.shape[1]]*(1-aa)+rr*aa
gx=np.exp(-np.arange(1280)/260.)[None,:,None]; o=o+gx*np.float32([30,75,120])*.8
rng=np.random.default_rng(1); o=cv2.GaussianBlur(o,(0,0),.5)+rng.normal(0,2.2,o.shape[:2])[...,None]
cv2.imwrite(W+'/d_end.png',np.clip(o,0,255).astype(np.uint8))
