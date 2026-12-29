# print a word on the blank white box labels (official look: Inter SemiBold), behind anything that covers the label
# usage: squirrel_labels.py in.mp4 out.mp4 'text|f0|f1|x,y,w,h search box|mode' ...   mode = static:<clean frame> or track or quad:x,y,x,y,x,y,x,y (tl tr br bl), add ! to print on a non white surface
import cv2,numpy as np,sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
src,out,jobs=sys.argv[1],sys.argv[2],sys.argv[3:]
c=cv2.VideoCapture(src);fps=c.get(5);F=[]
while True:
    ok,i=c.read()
    if not ok:break
    F.append(i)
WV=int(os.environ.get("WV",190))   # lowest brightness of the white label
def white(i):
    h=cv2.cvtColor(i,cv2.COLOR_BGR2HSV);return ((h[...,1]<32)&(h[...,2]>WV)).astype('uint8')*255
def quad(i,roi):
    x,y,w,h=roi;m=np.zeros(i.shape[:2],'uint8');m[y:y+h,x:x+w]=white(i)[y:y+h,x:x+w]
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5)));ks=cv2.findContours(m,0,2)[0]
    if not ks:return None
    k=max(ks,key=cv2.contourArea);hull=cv2.convexHull(k);p=cv2.arcLength(hull,True)
    if cv2.contourArea(k)<2500:return None
    if 1:
        if 1:
            a=cv2.boxPoints(cv2.minAreaRect(hull)).astype(float);a=a[np.argsort(np.arctan2(a[:,1]-a[:,1].mean(),a[:,0]-a[:,0].mean()))];return a
def art(t,ar):
    W=1200;H=int(W/ar);im=Image.new('L',(W,H),0);d=ImageDraw.Draw(im);s=400
    while True:
        f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',s);b=d.textbbox((0,0),t,font=f)
        if b[2]-b[0]<W*.80 and b[3]-b[1]<H*.46:break
        s-=4
    d.text((W/2,H/2),t,font=f,fill=255,anchor='mm');return np.array(im)
for j in jobs:
    t,a,b,r,mode=j.split('|');a=int(a);b=min(int(b),len(F)-1);r=list(map(int,r.split(',')));Q={}
    if mode.startswith('quad'):
        q=np.array(list(map(float,mode[5:].strip('!~').split(',')))).reshape(4,2);Q={k:q for k in range(a,b+1)}
    elif mode.startswith('static'):
        q=quad(F[int(mode.split(':')[1])],r);Q={k:q for k in range(a,b+1)}
    else:
        for k in range(a,b+1):Q[k]=quad(F[k],r)
        ks=[k for k in Q if Q[k] is not None];A=np.array([Q[k] for k in ks])
        A=np.stack([np.stack([np.interp(range(a,b+1),ks,A[:,p,z]) for z in(0,1)],1) for p in range(4)],1)
        for n,k in enumerate(range(a,b+1)):Q[k]=A[max(0,n-1):n+2].mean(0) if 0<n<b-a else A[n]
    any_=mode.endswith('!');th=130 if mode.endswith('~') else 165   # '~' = label in shadow
    q=Q[(a+b)//2];ar=np.linalg.norm(q[1]-q[0])/np.linalg.norm(q[3]-q[0]);T=art(t,ar);h,w=T.shape
    print(t,a,b,'quad',np.round(q).tolist(),'ar',round(ar,2))
    for k in range(a,b+1):
        M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(Q[k]))
        L=cv2.warpPerspective(cv2.GaussianBlur(T,(0,0),2),M,(F[k].shape[1],F[k].shape[0]),flags=cv2.INTER_AREA)/255.
        hs=cv2.cvtColor(F[k],cv2.COLOR_BGR2HSV).astype(float)
        m=np.clip((hs[...,2]-th)/30,0,1)*np.clip((45-hs[...,1])/15,0,1);m=cv2.GaussianBlur(m,(0,0),.7)
        if any_:m=1   # '!' at the end of quad: print on any surface (steel front)
        al=(L*m*.88)[...,None];F[k]=(F[k]*(1-al)+np.array([30,26,26])*al).round().astype('uint8')
H,W=F[0].shape[:2]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-i',src,'-map','0:v','-map','1:a?','-vf','scale=out_color_matrix=bt601:out_range=tv,format=yuv420p','-colorspace','smpte170m','-c:v','libx264','-crf','10','-preset','fast','-c:a','copy',out],stdin=subprocess.PIPE)
for f in F:p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
