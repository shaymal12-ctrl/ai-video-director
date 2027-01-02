# the key starts hidden under the box and is uncovered when he lifts it. usage: squirrel_key.py G_txt.mp4 out.mp4
import cv2,numpy as np,subprocess,sys
src,out=sys.argv[1:3];c=cv2.VideoCapture(src);F=[]
while True:
    ok,i=c.read()
    if not ok:break
    F.append(i)
X,Y=480,480;A,B=29,68
def rect(i):
    h=cv2.cvtColor(i,cv2.COLOR_BGR2HSV);m=np.zeros(i.shape[:2],'uint8');m[340:560,640:1020]=(((h[...,1]<32)&(h[...,2]>190))*255).astype('uint8')[340:560,640:1020]
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5)));k=max(cv2.findContours(m,0,2)[0],key=cv2.contourArea);(cx,cy),(w,h),a=cv2.minAreaRect(cv2.convexHull(k))
    if w<h:a-=90
    return cx,cy,(a+90)%180-90
R=np.array([rect(F[k]) for k in range(A,B+1)]);R=np.array([np.convolve(np.pad(R[:,j],1,'edge'),[.25,.5,.25],'valid') for j in range(3)]).T
# bottom edge of the box in the last frame (crop coordinates), carried back by the movement of the label
E38=np.array([[60,52],[110,60],[580,150]],float)+[X,Y]
def edge(n):
    a=np.deg2rad(R[n,2]-R[-1,2]);M=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]);return (E38-R[-1,:2])@M.T+R[n,:2]
def refine(i,e):   # snap the line to the real edge (strongest bright to dark step going down)
    g=cv2.GaussianBlur(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),(0,0),1.2).astype(float);xs=[];ys=[]
    for x in range(X+125,X+560,6):
        y0=np.interp(x,e[1:,0],e[1:,1]);r=np.arange(int(y0)-14,int(y0)+15);d=g[r+2,x]-g[r-2,x];j=np.argmin(d)
        if d[j]<-8:xs.append(x);ys.append(r[j])
    if len(xs)<20:return np.polyfit(e[1:,0],e[1:,1],1),0
    xs,ys=np.array(xs),np.array(ys);p=np.polyfit(xs,ys,1)
    for _ in range(3):
        r=abs(ys-np.polyval(p,xs));q=r<max(2,np.median(r)*2);p=np.polyfit(xs[q],ys[q],1)
    return p,len(xs)
P=[refine(F[A+n],edge(n)) for n in range(B-A+1)]
print([ (n+1,round(float(np.polyval(p,X+110)-Y)),round(float(np.polyval(p,X+340)-Y)),c) for n,(p,c) in enumerate(P)][::4])
poly=np.array([[103,170],[107,156],[121,144],[151,139],[203,150],[207,158],[250,150],[295,154],[287,176],[342,187],[342,202],[331,208],[262,192],[244,197],[204,192],[192,188],[160,195],[109,191],[103,182]],float)
yy,xx=np.mgrid[0:240,0:800].astype('float32')
def clean(i,p):
    o=i[Y:720,X:X+800].astype(float).copy();src_=o.copy()
    for x in range(66,384):
        ed=np.polyval(p,X+x)-Y;top=int(max(ed+2,134 if ed<128 else ed+1));bot=222
        if ed>128:      # box still down: contact shadow taken from the free part of the edge on the right
            xs=np.arange(362,560,6);d=np.arange(top,bot+1)-ed
            col=np.mean([np.stack([np.interp(np.polyval(p,X+s)-Y+d,np.arange(240),src_[:,s,ch]) for ch in range(3)],1) for s in xs],0)
            col+= (src_[bot:bot+8,x].mean(0)-col[-1])*np.linspace(.35,1,len(d))[:,None]
        else:
            a=src_[top-4:top,x].mean(0);b=src_[bot:bot+8,x].mean(0);t=np.linspace(0,1,bot+1-top);t=(1-np.exp(-t*(6 if ed>60 else 3)))[:,None]/(1-np.exp(-(6 if ed>60 else 3)));col=a*(1-t)+b*t
        w=np.clip(min(x-66,383-x)/28,0,1);o[top:bot+1,x]=src_[top:bot+1,x]*(1-w)+col*w
    z=o[134:223,66:384];sm=cv2.GaussianBlur(z,(0,0),sigmaX=9,sigmaY=.8);o[138:219,72:378]=sm[4:85,6:312]
    return o
K=F[B][Y:720,X:X+800].astype(np.float32);al=np.zeros((240,800),'uint8');cv2.fillPoly(al,[np.round(poly*8).astype(int)],255,cv2.LINE_AA,3);al=cv2.erode(al,np.ones((3,3)));al=cv2.GaussianBlur(al.astype(np.float32)/255,(0,0),.9)
s=.94;DY=-59;M=np.float32([[s,0,220*(1-s)],[0,s,205*(1-s)+DY]]);KW=cv2.warpAffine(K,M,(800,240),flags=cv2.INTER_CUBIC);AW=cv2.warpAffine(al,M,(800,240))
SH=cv2.GaussianBlur(cv2.warpAffine(AW,np.float32([[1,0,1],[0,1,4]]),(800,240)),(0,0),3)*.45
rng=np.random.default_rng(1)
for n in range(B-A+1):
    f=F[A+n];p,_=P[n];o=clean(f,p);ed=(np.polyval(p,X+xx)-Y);vis=np.clip(yy-ed-.5,0,1);vis=cv2.GaussianBlur(vis.astype(np.float32),(0,0),.7)
    gap=np.clip((np.polyval(p,X+110)-Y-138)/-75,0,1);light=.5+.5*gap
    a=(AW*vis)[...,None];sh=(SH*vis)[...,None]
    g=rng.normal(0,1.1,(240,800))[...,None]*((yy>130)&(xx>66)&(xx<384))[...,None]*vis[...,None]
    o=(o+g)*(1-sh);o=o*(1-a)+KW*light*a
    f[Y:720,X:X+800]=np.clip(o,0,255).round()
H,W=F[0].shape[:2]
q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-i',src,'-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt601:out_range=tv,format=yuv420p','-colorspace','smpte170m','-c:v','libx264','-crf','10','-preset','fast','-c:a','copy',out],stdin=subprocess.PIPE)
for f in F:q.stdin.write(f.tobytes())
q.stdin.close();q.wait()
