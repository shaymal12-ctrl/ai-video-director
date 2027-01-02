# python3 -I build.py workdir source.mov out.mp4 [first last]: plate text + dusk ending + real fireworks. 24 fps, 1080x1920.
import cv2,numpy as np,subprocess,sys,importlib.util
W,SRC,OUT=sys.argv[1:4];rng=[int(x) for x in sys.argv[4:6]];K=1.5;H,WD=1920,1080
F=lambda t:cv2.imread(f"{W}/f/{t:04d}.png")
def det(im,roi,lo,ar):
    x0,y0,x1,y1=roi;c=im[y0:y1,x0:x1];h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV);m=((h[...,2]>lo)&(h[...,1]<45)).astype(np.uint8)
    n,_,s,_=cv2.connectedComponentsWithStats(m,connectivity=4);b=None
    for x,y,w,hh,a in s[1:]:
        if a>300 and ar[0]<w/hh<ar[1] and a/(w*hh)>.8 and(b is None or a>b[4]):b=(x+x0,y+y0,w,hh,a)
    return b
def fill(d,a,b):
    k=sorted(d);return {t:[float(np.interp(t,k,[d[q][i] for q in k])) for i in range(4)] for t in range(a,b)}
fr={t:det(F(t),(400,600,680,880),135,(3,5.5)) for t in range(93,144)};fr={t:v[:4] for t,v in fr.items() if v}
fr=fill(fr,93,144)
re={}
for t in range(366,415):
    im=F(t);v=det(im,(180,660,540,860),max(20,float(np.percentile(im[660:860,180:540].max(2),99.3))*.72),(2,4.5))
    if v:re[t]=v[:4]
k=sorted(re);re={t:[float(np.polyval(np.polyfit(k,[re[q][i] for q in k],5),min(t,414))) for i in range(4)] for t in range(366,432)}
T={n:1-cv2.imread(f"{W}/{n}.png",0).astype(np.float32)/255 for n in("pf","pr")}
def plate(big,small,box,n,tilt,vy=0):
    x,y,w,h=[v*K for v in box];s=T[n];sh,sw=s.shape;d=np.tan(np.radians(tilt))*w
    q=np.float32([[x,y+max(d,0)],[x+w,y+max(d,0)-d],[x+w,y+h-max(-d,0)-0],[x,y+h]])
    s2=cv2.GaussianBlur(s,(0,0),max(.6,sw/w*.45));a=cv2.warpPerspective(s2,cv2.getPerspectiveTransform(np.float32([[0,0],[sw,0],[sw,sh],[0,sh]]),q),(WD,H),flags=cv2.INTER_AREA)
    if vy>1.5:
        l=int(min(vy*K*.5,22))|1;a=cv2.filter2D(a,-1,np.ones((l,1),np.float32)/l)
    X0,Y0,X1,Y1=int(x)-4,int(y)-14,int(x+w)+5,int(y+h)+15;r=big[Y0:Y1,X0:X1]
    core=r[18:-18,10:-10].reshape(-1,3);c=np.median(core,0);dif=np.abs(cv2.GaussianBlur(r,(0,0),1.2)-c).max(2)
    oc=cv2.morphologyEx((dif>8).astype(np.uint8),cv2.MORPH_OPEN,np.ones((4,4)));oc[:18]=0;oc[-18:]=0;oc[:,:9]=0;oc[:,-9:]=0;oc=cv2.dilate(cv2.morphologyEx(oc,cv2.MORPH_CLOSE,np.ones((11,11))),np.ones((5,5)));vis=1-cv2.GaussianBlur(oc.astype(np.float32),(0,0),1.5)          # notes in front hide the text
    r*=1-(a[Y0:Y1,X0:X1]*vis*.90)[...,None]
# fade of the source (1 = no fade), measured on the road
base=F(396)[1000:1250].astype(float).mean();g=lambda t:max(1e-3,F(t)[1000:1250].astype(float).mean()/base) if t>=399 else 1.
# title: clean copy from a black frame
b=F(426).astype(np.float32);b[:200]=0;b[460:]=0;ta=np.clip(b.max(2)/max(1,b.max()),0,1);col=np.array([150,240,255],np.float32) if b.max()<5 else b[ta>.9].mean(0)*255/b[ta>.9].mean(0).max()
ta=cv2.resize(ta,(WD,H),interpolation=cv2.INTER_CUBIC).clip(0,1);tm=ta>.9;sm=cv2.resize(tm.astype(np.uint8),(720,1280),interpolation=0)>0
lum=lambda t:F(t)[sm].astype(float).mean();l0,l1=lum(374),lum(392)
tk=lambda t:float(np.clip((lum(t)-l0)/(l1-l0),0,1)) if t<392 else 1.
# sky mask
s=F(380).astype(np.float32);hv=cv2.cvtColor(s.astype(np.uint8),cv2.COLOR_BGR2HSV)
sk=((s[...,0]>175)&(s[...,0]>=s[...,2]-2)&(hv[...,1]<110)).astype(np.uint8);sk[190:]=0
sky=cv2.GaussianBlur(cv2.resize(sk.astype(np.float32),(WD,H),interpolation=cv2.INTER_CUBIC),(0,0),1.1).clip(0,1)[...,None]
# timeline of output frames 0..491 -> source position
def srcpos(o):
    if o<398:return float(o)
    if o<438:return 398+(o-398)/2
    return min(425.,418+(o-438)*.5)
def get(p):
    a=int(p);u=p-a;x=F(a).astype(np.float32)
    if u<.01:return x/g(a)
    A,B=F(a),F(a+1);ga,gb=g(a),g(a+1);A=A.astype(np.float32)/ga;B=B.astype(np.float32)/gb
    q=lambda z:cv2.cvtColor(np.clip(z,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY)
    f=cv2.calcOpticalFlowFarneback(q(A),q(B),None,.5,4,25,3,7,1.5,0);yy,xx=np.mgrid[:1280,:720].astype(np.float32)
    return (cv2.remap(A,xx-f[...,0]*u,yy-f[...,1]*u,1,borderMode=1)+cv2.remap(B,xx+f[...,0]*(1-u),yy+f[...,1]*(1-u),1,borderMode=1))/2
def sm01(x):x=np.clip(x,0,1);return x*x*(3-2*x)
# bursts: start s, source second, speed, source centre, target centre, scale, masked by sky, colour of the light (BGR), gain
BU=[(16.32,5.80,2.4,(904,600),(800,150),.95,1,(.55,.8,1),1.7),
    (16.82,26.85,1.3,(920,360),(930,215),.85,1,(.7,.45,1),1.6),
    (17.32,12.40,2.0,(912,592),(700,95),1.1,1,(1,.95,.9),1.5),
    (18.32,5.80,2.2,(904,600),(540,930),1.2,0,(.55,.8,1),1.9),
    (18.72,26.85,1.2,(920,360),(250,1330),.95,0,(.7,.45,1),1.7),
    (19.02,12.40,1.9,(912,592),(850,1400),1.1,0,(1,.95,.9),1.6),
    (19.32,26.85,1.2,(920,360),(800,240),.75,0,(.7,.45,1),1.6)]
cap=cv2.VideoCapture(f"{W}/fw/9085317.mp4");ff={}
def fw(sec):
    i=int(round(sec*30000/1001))
    if i not in ff:
        cap.set(1,i);k,x=cap.read();ff[i]=x.astype(np.float32) if k else np.zeros((1080,1920,3),np.float32)
    return ff[i]
ed=np.ones((1080,1920),np.float32);r=np.linspace(0,1,150,dtype=np.float32);ed[:150]*=r[:,None];ed[-150:]*=r[::-1,None];ed=ed[...,None]
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{WD}x{H}","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","medium","-pix_fmt","yuv420p",OUT],stdin=subprocess.PIPE)
N=492;a0,a1=rng or(0,N)
for o in range(a0,a1):
    t=o/24;sp=srcpos(o);im=F(int(sp)) if sp<398 else np.clip(get(sp),0,255)
    im=cv2.resize(im.astype(np.float32),(WD,H),interpolation=cv2.INTER_LANCZOS4).clip(0,255)
    if o in fr:plate(im,None,fr[o],"pf",.5,abs(fr[min(o+1,143)][1]-fr[max(o-1,93)][1])/2)
    if o>=366:
        i=int(sp);u=sp-i;bx=[x*(1-u)+y*u for x,y in zip(re[i],re[min(i+1,431)])];plate(im,None,bx,"pr",0)
        d=sm01((o-372)/22)                                                       # dusk
        if d>0:
            L=1-.66*d;tint=np.array([1+.35*d,1-.02*d,1-.22*d],np.float32);im*=L*tint
            im=im*(1-sky*d*.62)
            hs=0
            for q in BU:
                e=t-q[0]
                if 0<=e<1.3:hs=hs+np.array(q[7],np.float32)*np.exp(-e*3.2)*min(1,e*24+.3)*(.9 if q[6] else .6)
            im*=1+hs*d
            im*=1-sm01((o-424)/15)
        for q in BU:
            e=t-q[0]
            if 0<=e<2.3:
                x=np.clip(fw(q[1]+e*q[2])-14,0,255)*q[8]*ed*(1-sm01((e-1.5)/.8))
                M=np.float32([[q[5],0,q[4][0]-q[3][0]*q[5]],[0,q[5],q[4][1]-q[3][1]*q[5]]]);x=cv2.warpAffine(x,M,(WD,H)).clip(0,255)
                if q[6]:x=x*sky*(1-sm01((o-424)/15))
                im=255-(255-im.clip(0,255))*(255-x)/255
        if o>=374:
            v=tk(o)*(1-sm01((o-474)/14));A=(ta*v)[...,None]
            im=im*(1-.8*cv2.GaussianBlur(ta,(0,0),9)[...,None]*v*d) if d>0 else im
            im=im*(1-A)+col*A
        im*=1-sm01((o-478)/13)
    p.stdin.write(np.clip(im,0,255).astype(np.uint8).tobytes())
p.stdin.close();p.wait()
