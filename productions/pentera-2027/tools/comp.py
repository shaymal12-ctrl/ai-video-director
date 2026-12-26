import cv2,numpy as np,subprocess
V="/home/user/ai-video-director/exports/pentera/stunt/video/clipC1_v1.mp4";S="/tmp/claude-0/s/511683449402/scratchpad"
c=cv2.VideoCapture(V);fr=[]
for i in range(27): ok,f=c.read(); fr.append(f)
K=1.5;UI=[cv2.imread(f"{S}/ui/ui{i}.png") for i in range(3)]
def line(p): # fit x = a*t+b
    p=np.array(p,float);m=np.ones(len(p),bool)
    for _ in range(4):
        a=np.polyfit(p[m,0],p[m,1],1);r=abs(np.polyval(a,p[:,0])-p[:,1]);m=r<max(.8,2*np.median(r))
    return a
def corners(f):
    g=cv2.GaussianBlur(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(3,3),0).astype(float);T=130
    def cross(v,s): # first index from inside where it falls below T
        for i in range(s,len(v)-1):
            if v[i]>=T>v[i+1]: return i+(v[i]-T)/(v[i]-v[i+1])
    L=[(y,(300-cross(g[y,300::-1],0))) for y in range(80,440,8)]
    R=[(y,600+cross(g[y,600:],0)) for y in range(10,280,8)]
    B=[(x,150+cross(g[150:,x],0)) for x in range(200,790,12)]
    Tt=[(x,60-cross(g[60::-1,x],0)) for x in range(66,140,4)]
    l,r,b,t=map(line,(L,R,B,Tt))
    def hit(v,h): # x=v0*y+v1 , y=h0*x+h1
        y=(h[0]*v[1]+h[1])/(1-h[0]*v[0]);return (v[0]*y+v[1],y)
    return np.array([hit(l,t),hit(r,t),hit(r,b),hit(l,b)])
C=np.array([corners(f) for f in fr]);print(C[0].round(1).tolist());print("jitter",C.std(0).round(2).tolist())
# TR is extrapolated: keep it rigid relative to the others
k=np.array([.25,.5,.25]);Cs=C.copy()
Cs[:,1]=np.median(C[:,1],0)+(C[:,2]-np.median(C[:,2],0))
for i in range(1,26): Cs[i]=(Cs[i-1]*.0+ (C[i-1]+2*C[i]+C[i+1])/4) if False else Cs[i]
for j in (0,1,2,3):
    for a in (0,1): Cs[:,j,a]=np.convolve(np.pad(Cs[:,j,a],1,'edge'),[.1,.8,.1],'valid')
W,H=1920,1080;out=[]
src=np.array([[0,0],[1600,0],[1600,1000],[0,1000]],np.float32)
def comp(i,ui):
    f=cv2.resize(fr[i],(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    q=((Cs[i]+.5)*K-.5).astype(np.float32);ctr=q.mean(0)
    M=cv2.getPerspectiveTransform(src,q)
    small=cv2.GaussianBlur(ui,(0,0),1.0)
    w=cv2.warpPerspective(small,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    m=np.zeros((H*2,W*2),np.uint8);cv2.fillConvexPoly(m,np.round((ctr+(q-ctr)*(1+7/np.linalg.norm(q-ctr,axis=1,keepdims=True)))*2).astype(np.int32),255)
    m=cv2.GaussianBlur(cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA),(0,0),1.1).astype(np.float32)[...,None]/255
    tex=cv2.GaussianBlur(f,(0,0),1.2)/255.               # screen's own light and tint
    u=(w/255.)*np.clip(tex*1.03,0,1)*.97+.015
    n=np.random.default_rng(i).normal(0,1.6,(H,W,1)).astype(np.float32)
    return np.clip(f*(1-m)+(cv2.GaussianBlur(u*255,(0,0),.9)+n)*m,0,255).astype(np.uint8)
seq=[(i,0 if i<14 else 1 if i<18 else 2) for i in range(27)]
seq+=[(i,2) for i in (25,24,23,22,23,24,25,26,25)]     # quiet hold: hand at rest
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","24","-i","-","-c:v","libx264","-crf","15","-pix_fmt","yuv420p",f"{S}/edit/c1_key.mp4"],stdin=subprocess.PIPE)
for n,(i,u) in enumerate(seq):
    o=comp(i,UI[u]);p.stdin.write(o.tobytes())
    if n in(4,16,30): cv2.imwrite(f"{S}/ui/chk{n}.jpg",cv2.resize(o,(1280,720),interpolation=cv2.INTER_AREA))
p.stdin.close();p.wait();print(len(seq)/24)
