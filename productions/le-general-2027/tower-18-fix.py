"""Repair the tower shot of "18" without a new generation.
args: tower_frames_dir official_render out_dir pool_frames_dir
- starts at frame 28, just outside the terrace; the tiny family is turned to face the sea (back of the heads)
- then the drone drops along the facade to the pool on floor 18 (second generation, from its frame 34: before that the roof is wrong)
- then it pulls back: the official render itself (1:1), driven by the tracked move, with a long soft stop
- the three parts are joined by short motion blur, so it reads as one flight"""
import cv2,numpy as np,sys
T,RD,O,PF=sys.argv[1:5];W,H=1080,1920;S=W/480
# head keyframes: crop panel pixels (x/4+120, y/4+410), radii
K={28:[(358,152,20,27),(425,166,17,28),(323,207,19,28)],31:[(366,137,19,25),(428,148,16,26),(338,187,18,26)],
34:[(377,122,18,24),(434,133,15,24),(349,168,16,24)],37:[(385,102,17,22),(437,113,14,22),(361,143,15,22)],
40:[(398,80,15,21),(446,87,12,20),(375,113,14,20)],44:[(411,40,13,18),(453,47,11,17),(390,70,12,17)],48:[(424,2,11,15),(461,8,9,14),(404,30,10,14)]}
C=[(52,60,70),(24,31,54),(28,46,86)]
ks=sorted(K)
def heads(f,n):
    if n>48:return f
    for h in range(3):
        v=[np.interp(n,ks,[K[k][h][j] for k in ks]) for j in range(4)]
        cx,cy=(v[0]/4+120)*S,(v[1]/4+410)*S;rx,ry=v[2]/4*S,v[3]/4*S
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32);q=((xx-cx)/rx)**2+((yy-cy)/ry)**2
        m=1/(1+np.exp(np.clip((q-.9)*6,-40,40)))*.96;sh=1.12-.32*np.clip((yy-cy)/ry,-1,1)-.18*np.clip(q,0,1)
        col=np.array(C[h],np.float32)[None,None]*sh[...,None]
        f=f*(1-m[...,None])+col*m[...,None]
    return f
R0=cv2.imread(RD);rw=R0.shape[1];pyr=[R0]
for _ in range(3):pyr.append(cv2.pyrDown(pyr[-1]))
a=np.array([(60,1.174,-664,-201),(66,.909,-461,-118),(72,.738,-329,-74),(78,.606,-229,-50),(84,.516,-160,-37),(90,.449,-109,-27),(96,.396,-69,-18),(102,.353,-37,-10),(108,.336,-27,-6),(114,.320,-13,-4),(120,.311,-7,-2)],float)
pl=np.polyfit(a[:,0],np.log(a[:,1]),4);cx=np.polyfit(a[:,1],a[:,2],2);cy=np.polyfit(a[:,1],a[:,3],3)
def tower(n):
    z=np.exp(np.polyval(pl,n));x=np.polyval(cx,z);y=np.polyval(cy,z)
    z=max(z,.3140);x=min(0,max(x,480-z*1530));y=min(0,max(y,854-z*2720))
    q=z*1530/rw*S;l=0
    while q<.5 and l<3:q*=2;l+=1
    return cv2.warpAffine(pyr[l],np.float32([[q,0,x*S],[0,q,y*S]]),(W,H),flags=cv2.INTER_AREA if q<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
def grade(f,k):
    g=f/255.;yy=np.linspace(0,1,H,dtype=np.float32)[:,None]
    b,gg,r=g[...,0],g[...,1],g[...,2]
    sky=np.clip((b-r)*5-.1,0,1)*np.clip(1.25-yy*1.1,0,1);sky=cv2.GaussianBlur(sky,(0,0),4)
    o=np.stack([b*.955,gg*.965,r*1.055],-1)
    lo=np.clip(yy*1.7,0,1)
    t=np.stack([np.broadcast_to(.80-.20*lo,b.shape),np.broadcast_to(.68+.02*lo,b.shape),np.broadcast_to(.58+.38*lo,b.shape)],-1)
    s=(sky*.55)[...,None];o=o*(1-s)+t*s
    return (g*(1-k)+o*k)*255
out=0
def save(f):
    global out;out+=1;cv2.imwrite(f"{O}/{out:03d}.jpg",np.clip(f,0,255).astype(np.uint8),[1,95])
def vblur(f,n):
    n=int(n)|1
    return f if n<3 else cv2.blur(f,(1,n))
def zblur(f,a):
    if a<.004:return f
    o=np.zeros_like(f);N=12
    for j in range(N):
        z=1+a*j/(N-1);M=np.float32([[z,0,(1-z)*W/2],[0,z,(1-z)*H*.45]]);o+=cv2.warpAffine(f,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
    return o/N
up=lambda p:cv2.resize(cv2.imread(p),(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
a1=[grade(heads(up(f"{T}/{n:03d}.png"),n),np.clip((n-44)/18,0,1)) for n in range(28,62)]
a2=[up(f"{PF}/{n:03d}.png")*np.array([.90,.995,1.03],np.float32) for n in range(34,122)]
L=40.;a3=[grade(tower(80+L*(1-np.exp(-x/(L*.62)))),1) for x in range(0,82)]
ease=lambda t:t*t*(3-2*t)
def join(x,y,k,fx,m):
    for j in range(k):
        t=(j+1)/k;x[-k+j]=fx(x[-k+j],m*ease(t));y[j]=fx(y[j],m*ease(1-j/k))
    # two mixed frames in the middle of the blur
    b=x.pop();c=y.pop(0);return x+[b*.67+c*.33,b*.33+c*.67]+y
z=join(a1,a2,7,vblur,230)
z=join(z,a3,7,zblur,.32)
for f in z:save(f)
print(out)
