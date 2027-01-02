"""Opening shot: replace the white patch on the girl's cheek with fine sand grains that move with the skin. Frames 1-75.
args: frames_dir(f001.png..) out_dir. Reference frame 49; the cheek is tracked frame to frame, then locked to the reference with ECC."""
import cv2,numpy as np,sys
from concurrent.futures import ThreadPoolExecutor
I,O=sys.argv[1:3];N=75;R=49;S=4
fr={i:cv2.imread(f'{I}/f{i:03d}.png') for i in range(1,N+1)}
g={i:cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for i,f in fr.items()}
H,Wd=g[R].shape
z=lambda p:np.array([[300+x/2.679,420+y/2.679] for x,y in p],np.float32)
patch=z([(262,800),(300,770),(400,705),(450,720),(500,775),(480,815),(445,850),(500,935),(485,968),(390,945),(355,945),(330,890),(290,900),(262,850)])
spot=z([(455,985),(500,985),(540,1070),(520,1098),(460,1085)])
box=np.zeros((H,Wd),np.uint8);cv2.fillPoly(box,[z([(200,560),(600,560),(600,1120),(200,1120)]).astype(int)],255)
crit=(3,120,1e-5);M={R:np.eye(2,3,dtype=np.float32)}
bx,by,bw,bh=cv2.boundingRect(box);tpl=g[R][by:by+bh,bx:bx+bw];TB=np.array([[1,0,bx],[0,1,by],[0,0,1]],np.float32)
def up(m):return np.vstack([m,[0,0,1]]).astype(np.float32)
def ecc(cur,m,kind):
    c,q=cv2.findTransformECC(tpl,g[cur],(up(m)@TB)[:2].copy(),kind,crit,None,5);return c,(up(q)@np.linalg.inv(TB))[:2].astype(np.float32)
def step(prev,cur):
    # M maps reference -> frame. Several starting points, the best correlation wins
    p=cv2.goodFeaturesToTrack(g[prev],150,.004,4,mask=cv2.warpAffine(box,M[prev],(Wd,H)));q,s,_=cv2.calcOpticalFlowPyrLK(g[prev],g[cur],p,None,winSize=(31,31),maxLevel=3)
    ok=s[:,0]==1;A,_=cv2.estimateAffinePartial2D(p[ok],q[ok],ransacReprojThreshold=1.5)
    best=(-1,None)
    for m in((up(A)@up(M[prev]))[:2].astype(np.float32),M[prev]):
        try:c,m2=ecc(cur,m,cv2.MOTION_AFFINE)
        except cv2.error as e:print(cur,str(e)[-160:]);continue
        d=np.sqrt(abs(np.linalg.det(m2[:,:2])))/np.sqrt(abs(np.linalg.det(M[prev][:,:2])))
        if c>best[0] and .95<d<1.05:best=(c,m2)
    M[cur]=best[1] if best[1] is not None else (up(A)@up(M[prev]))[:2].astype(np.float32);return best[0]
cc={}
def chain(r):
    for prev,cur in zip(r[:-1],r[1:]):cc[cur]=step(prev,cur)
with ThreadPoolExecutor(2) as e:list(e.map(chain,([*range(R,N+1)],[*range(R,0,-1)])))
print('ecc',sorted((round(float(v),3),k) for k,v in cc.items())[:8])
A=np.stack([M[i] for i in range(1,N+1)]);As=sum(k*A[np.clip(np.arange(N)+o,0,N-1)] for o,k in((-2,.03),(-1,.22),(0,.5),(1,.22),(2,.03)))
for i in range(1,N+1):M[i]=As[i-1].astype(np.float32)
c=np.array([cv2.transform(np.array([[[441,728]]],np.float32),M[i])[0,0] for i in range(1,N+1)]);d2=np.abs(np.diff(c,2,axis=0));print('jitter px',d2.max(0),d2.max(1).argmax()+2);print(c[::6].round().tolist())
# sand layer in reference coordinates, 4x: ratio to the local skin colour (BGR), so it takes the light of every frame
rng=np.random.default_rng(18);x0,y0,w,h=380,660,170,200
lay=np.ones((h*S,w*S,3),np.float32);al=np.zeros((h*S,w*S),np.float32)
def grain(cx,cy,r,col,a):
    cx=(cx-x0)*S;cy=(cy-y0)*S;r*=S;pts=np.array([[cx+r*rng.uniform(.65,1.2)*np.cos(t),cy+r*rng.uniform(.65,1.2)*np.sin(t)] for t in np.linspace(0,6.28,8)[:-1]]).astype(np.int32)
    sh=pts+np.array([int(.5*S),int(.6*S)]);cv2.fillPoly(lay,[sh],(.72,.76,.80));cv2.fillPoly(al,[sh],.6*a);cv2.fillPoly(lay,[pts],col);cv2.fillPoly(al,[pts],a)
# thin dusty base where the sand is dense, then fine warm grains; few and soft dark ones
D=np.zeros((h*S,w*S),np.float32)
# (centre x, y, spread x, y, grains, biggest radius): clumps that stick to the cheekbone, thinner to the edges
for (cx,cy,sx,sy,n,rm) in ((436,724,23,12,260,2.0),(424,722,9,6,90,2.4),(452,736,9,7,90,2.4),(468,756,13,10,80,1.8),(486,806,11,9,75,2.0),(410,700,15,9,45,1.5)):
    for _ in range(n):
        x,y=rng.normal(cx,sx),rng.normal(cy,sy);y-=(x-cx)*.35
        if not(x0+6<x<x0+w-6 and y0+6<y<y0+h-6):continue
        cv2.circle(D,(int((x-x0)*S),int((y-y0)*S)),4*S,1.,-1)
        k=rng.uniform(1.16,1.5);col=(k*1.0,k*1.02,k*.90) if rng.random()<.84 else (.66,.74,.80)
        grain(x,y,.6+(rm-.6)*rng.random()**2.2,col,rng.uniform(.65,.95))
D=cv2.GaussianBlur(D,(0,0),4*S)*.42;base=np.array([1.14,1.16,1.06],np.float32)
A2=al+(1-al)*D;lay=(lay*al[...,None]+base*((1-al)*D)[...,None])/np.maximum(A2,1e-4)[...,None];al=A2
lay=cv2.GaussianBlur(lay,(0,0),S*.5);al=cv2.GaussianBlur(al,(0,0),S*.5)
T=np.array([[1/S,0,x0],[0,1/S,y0],[0,0,1]],np.float32)
def one(i):
    f=fr[i].astype(np.float32);m=np.vstack([M[i],[0,0,1]]);sc=np.sqrt(abs(np.linalg.det(M[i][:,:2])))
    mk=np.zeros((H,Wd),np.uint8)
    for poly in(patch,spot):cv2.fillPoly(mk,[(cv2.transform(poly[None],M[i])[0]).astype(int)],255)
    mk=cv2.dilate(mk,np.ones((3,3),np.uint8),iterations=max(2,int(3*sc)))
    ys,xs=np.where(mk);a,b,c,d=ys.min()-12,ys.max()+13,xs.min()-12,xs.max()+13;r=f[a:b,c:d].copy();k=mk[a:b,c:d]>0
    base=cv2.GaussianBlur(r,(0,0),2.2);u=base.copy();u[k]=base[~k].mean(0)
    for _ in range(700):
        v=(np.roll(u,1,0)+np.roll(u,-1,0)+np.roll(u,1,1)+np.roll(u,-1,1))/4;u[k]=v[k]
    n=cv2.GaussianBlur(np.random.default_rng(5).normal(0,1,r.shape[:2]),(0,0),.9)*2.2
    w=cv2.GaussianBlur(k.astype(np.float32),(0,0),2)[...,None];w=np.maximum(w,k[...,None]*.98) if 0 else w
    k2=cv2.dilate(k.astype(np.uint8),np.ones((3,3),np.uint8),iterations=2).astype(np.float32);w=cv2.GaussianBlur(k2,(0,0),1.6)[...,None]
    f[a:b,c:d]=r*(1-w)+(u+n[...,None])*w
    P=(m@T)[:2];q=cv2.warpAffine(lay,P,(Wd,H),flags=cv2.INTER_AREA,borderValue=(1,1,1)) if 0 else None
    # antialias before shrinking 4x layer to the frame
    ss=.5*S/ max(sc,.2)*.55;L=cv2.GaussianBlur(lay*al[...,None],(0,0),ss);AA=cv2.GaussianBlur(al,(0,0),ss)
    L=cv2.warpAffine(L,P,(Wd,H),flags=cv2.INTER_LINEAR);AA=cv2.warpAffine(AA,P,(Wd,H),flags=cv2.INTER_LINEAR)[...,None]
    skin=cv2.GaussianBlur(f,(0,0),3);f=f*(1-AA)+skin*L
    cv2.imwrite(f'{O}/f{i:03d}.png',np.clip(f,0,255).astype(np.uint8));return M[i]
with ThreadPoolExecutor(8) as e:list(e.map(one,range(1,N+1)))
