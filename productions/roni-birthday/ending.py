# python3 -I ending.py workdir out.mp4 [first last]: new drive-away shot (workdir/dr) + plate text + dusk + fireworks + title. Output frames 366..491.
import cv2,numpy as np,subprocess,sys
W,OUT=sys.argv[1:3];rng=[int(x) for x in sys.argv[3:5]] or [366,492];K=1.5;H,WD=1920,1080
D=[None]*97
def F(i):
    if D[i] is None:D[i]=cv2.imread(f"{W}/dr/{i:04d}.png")
    return D[i]
def sm01(x):x=np.clip(x,0,1);return x*x*(3-2*x)
# plate track
def det(im):
    x0,y0,x1,y1=330,730,580,900;c=im[y0:y1,x0:x1];h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV);m=((h[...,2]>165)&(h[...,1]<60)).astype(np.uint8)
    n,_,s,_=cv2.connectedComponentsWithStats(m,connectivity=4);b=None
    for x,y,w,hh,a in s[1:]:
        if a>150 and 2.5<w/hh<5.5 and a/(w*hh)>.8 and(b is None or a>b[4]):b=(x+x0,y+y0,w,hh,a)
    return b
P={i:det(F(i)) for i in range(97)};P={i:v[:4] for i,v in P.items() if v};k=sorted(P);print("plate found",len(k),P[k[0]],P[k[-1]])
fit=[np.polyfit(k,[P[q][j] for q in k],7) for j in range(4)];print("max residual px",[round(max(abs(np.polyval(fit[j],q)-P[q][j]) for q in k),2) for j in range(4)])
box=lambda s:[float(np.polyval(f,min(s,96))) for f in fit]
T=1-cv2.imread(f"{W}/pr.png",0).astype(np.float32)/255
def plate(big,b):
    x,y,w,h=[v*K for v in b];sh,sw=T.shape;q=np.float32([[x,y],[x+w,y],[x+w,y+h],[x,y+h]])
    s=cv2.GaussianBlur(T,(0,0),max(.6,sw/w*.4));a=cv2.warpPerspective(s,cv2.getPerspectiveTransform(np.float32([[0,0],[sw,0],[sw,sh],[0,sh]]),q),(WD,H),flags=cv2.INTER_LINEAR);big*=1-a[...,None]*.92
# title, from a black frame of the user's own video
b=cv2.imread(f"{W}/f/0426.png").astype(np.float32);b[:200]=0;b[460:]=0;ta=np.clip(b.max(2)/max(1,b.max()),0,1);col=np.array([150,240,255],np.float32) if b.max()<5 else b[ta>.9].mean(0)*255/b[ta>.9].mean(0).max()
ta=cv2.resize(ta,(WD,H),interpolation=cv2.INTER_CUBIC).clip(0,1);band=(cv2.GaussianBlur(ta,(0,0),26)*3).clip(0,1);sh=cv2.GaussianBlur(ta,(0,0),9);sh2=(cv2.GaussianBlur(ta,(0,0),5)*1.6).clip(0,1)
# real speed for 2.4 s, then eases to half speed
def srcpos(o):
    d=o-366
    if d<58:return float(d)
    e=d-58;return min(96.,58+(e-.5*e*e/20*.5 if e<20 else 15+(e-20)*.5))
def get(p):
    a=int(p);u=p-a
    if u<.01 or a>=96:return F(a).astype(np.float32)
    A,B=F(a),F(a+1);q=lambda z:cv2.cvtColor(z,cv2.COLOR_BGR2GRAY);f=cv2.calcOpticalFlowFarneback(q(A),q(B),None,.5,4,21,3,7,1.5,0);yy,xx=np.mgrid[:1280,:720].astype(np.float32)
    A,B=A.astype(np.float32),B.astype(np.float32);return cv2.remap(A,xx-f[...,0]*u,yy-f[...,1]*u,1,borderMode=1)*(1-u)+cv2.remap(B,xx+f[...,0]*(1-u),yy+f[...,1]*(1-u),1,borderMode=1)*u
def skymask(im):                       # im: float 1080x1920
    B,G,R=im[...,0],im[...,1],im[...,2];m=np.clip((B-150)/45,0,1)*np.clip((B-R+6)/14,0,1)*np.clip((G-140)/40,0,1);m[1060:]=0;m[900:1060]*=np.linspace(1,0,160)[:,None];return cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None]
# start s, clip second, speed, source centre, target centre, scale, light BGR, gain
G,RD,WH=(.55,.8,1),(.7,.45,1),(1,.95,.9)
BU=[(16.32,5.80,2.4,(904,600),(470,690),.95,G,1.8),(16.82,26.85,1.3,(920,360),(330,190),.95,RD,1.7),(17.32,12.40,2.0,(912,592),(640,170),1.0,WH,1.6),
    (18.32,5.80,2.2,(904,600),(480,640),1.45,G,2.0),(18.72,26.85,1.2,(920,360),(250,180),1.05,RD,1.8),(19.02,12.40,1.9,(912,592),(660,220),1.1,WH,1.7),(19.32,26.85,1.2,(920,360),(500,720),.95,RD,1.7)]
cap=cv2.VideoCapture(f"{W}/fw/9085317.mp4");ff={}
def fw(sec):
    i=int(round(sec*30000/1001))
    if i not in ff:cap.set(1,i);k,x=cap.read();ff[i]=x.astype(np.float32) if k else np.zeros((1080,1920,3),np.float32)
    return ff[i]
ed=np.ones((1080,1920),np.float32);r=np.linspace(0,1,150,dtype=np.float32);ed[:150]*=r[:,None];ed[-150:]*=r[::-1,None];ed=ed[...,None]
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{WD}x{H}","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","medium","-pix_fmt","yuv420p",OUT],stdin=subprocess.PIPE)
yy=np.linspace(0,1,H,dtype=np.float32)[:,None,None]
for o in range(*rng):
    t=o/24;s=srcpos(o);im=cv2.resize(get(s),(WD,H),interpolation=cv2.INTER_LANCZOS4).clip(0,255);sky=skymask(im);car=box(s);tail=None
    plate(im,car);d=sm01((o-370)/20)
    if d>0:
        hsv=im.max(2)-im[...,:2].max(2);red=np.clip((hsv-60)/60,0,1);cx,cy,cw,ch=[v*K for v in car];m=np.zeros((H,WD),np.float32);cv2.rectangle(m,(int(cx-cw*1.4),int(cy-ch*2)),(int(cx+cw*2.4),int(cy+ch*2.2)),1,-1);red=cv2.GaussianBlur(red*m,(0,0),1.5)[...,None];lit=im.copy()
        im*=(1-.68*d)*np.array([1+.35*d,1-.02*d,1-.22*d],np.float32)
        ns=np.array([62,30,22],np.float32)*(1-yy*1.1).clip(.35,1)+np.array([40,42,70],np.float32)*np.clip((yy-.28)*3,0,1)   # deep blue, a little warm near the horizon
        im=im*(1-sky*d)+ns*sky*d
        im=im*(1-red*d*.8)+lit*red*d*.8;im+=cv2.GaussianBlur(lit*red,(0,0),22)*.7*d                                         # tail lights glow in the dusk
        hs=0
        for q in BU:
            e=t-q[0]
            if 0<=e<1.3:hs=hs+np.array(q[6],np.float32)*np.exp(-e*3.2)*min(1,e*24+.3)*.9
        im*=1+hs*d*(1-sky*.6)
    for q in BU:
        e=t-q[0]
        if 0<=e<2.3:
            x=np.clip(fw(q[1]+e*q[2])-14,0,255)*q[7]*ed*(1-sm01((e-1.5)/.8));M=np.float32([[q[5],0,q[4][0]-q[3][0]*q[5]],[0,q[5],q[4][1]-q[3][1]*q[5]]]);x=cv2.warpAffine(x,M,(WD,H)).clip(0,255)*sky*(1-.55*band[...,None])
            im=255-(255-im.clip(0,255))*(255-x)/255
    v=sm01((o-374)/16)
    if v>0:im=im*(1-.75*np.maximum(sh,sh2)[...,None]*v);A=(ta*v)[...,None];im=im*(1-A)+col*A
    im*=1-sm01((o-476)/15);p.stdin.write(np.clip(im,0,255).astype(np.uint8).tobytes())
p.stdin.close();p.wait()
