"""Repair the tower shot of "18" without a new generation.
args: tower_frames_dir official_render out_dir
- starts at frame 28, just outside the terrace; the tiny family is turned to face the sea (back of the heads)
- from frame 66 the tower is the official render itself (1:1), driven by the tracked drone move, with a long soft stop"""
import cv2,numpy as np,sys
T,RD,O=sys.argv[1:4];W,H=1080,1920;S=W/480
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
    o=np.stack([b*.90,gg*.985,r*1.06],-1)
    lo=np.clip(yy*1.7,0,1)
    t=np.stack([np.broadcast_to(.80-.20*lo,b.shape),np.broadcast_to(.68+.02*lo,b.shape),np.broadcast_to(.58+.38*lo,b.shape)],-1)
    s=(sky*.55)[...,None];o=o*(1-s)+t*s
    return (g*(1-k)+o*k)*255
out=0
def save(f):
    global out;out+=1;cv2.imwrite(f"{O}/{out:03d}.jpg",np.clip(f,0,255).astype(np.uint8),[1,95])
A,B,L=66,72,56.
for n in range(28,B+1):
    f=cv2.resize(cv2.imread(f"{T}/{n:03d}.png"),(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32);f=heads(f,n)
    k=np.clip((n-A)/(B-A),0,1);k=k*k*(3-2*k)
    if k>0:f=f*(1-k)+tower(n)*k
    save(grade(f,np.clip((n-44)/18,0,1)))
for x in range(1,111):save(grade(tower(B+L*(1-np.exp(-x/L))),1))
print(out)
