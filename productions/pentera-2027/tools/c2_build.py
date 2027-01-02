# picture edit of clip C2 with cards: python3 -I c2_build.py clip cardsdir out
import cv2,numpy as np,subprocess,sys
V,D,O=sys.argv[1:4];c=cv2.VideoCapture(V);F=[]
while True:
    ok,f=c.read()
    if not ok: break
    F.append(f)
W,H=1920,1080
card={n:cv2.imread(f"{D}/{n}.png",-1).astype(np.float32) for n in("Login","Payment","Permissions")}
def put(im,n,cx,cy,s,a):
    k=cv2.resize(card[n],None,fx=s,fy=s,interpolation=cv2.INTER_AREA);h,w=k.shape[:2];x,y=int(cx-w/2),int(cy-h/2)
    A=k[...,3:]/255*a;r=im[y:y+h,x:x+w].astype(np.float32);im[y:y+h,x:x+w]=(r*(1-A)+k[...,:3]*A).astype(np.uint8)
# (source start s, source end s, speed, card, centre x, centre y, card start in the shot)
SH=[(.42,2.06,1,"Login",1330,880,.80),(2.33,3.62,1,None,0,0,0),(3.72,4.86,1,"Payment",1560,880,.36),(4.89,6.03,.78,"Permissions",1330,900,.60)]
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","25","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-pix_fmt","yuv420p",O],stdin=subprocess.PIPE);L=[]
for a,b,v,n,x,y,t0 in SH:
    N=round((b-a)/v*25);L.append(N)
    for i in range(N):
        t=i/25;j=min(int(round((a+t*v)*24)),len(F)-1);im=cv2.resize(F[j],(W,H),interpolation=cv2.INTER_LANCZOS4)
        if n and t>=t0:
            q=(t-t0)/.2;s=1 if q>=1 else .8+.26*np.sin(min(q,1)*np.pi*.62) ;put(im,n,x,y,min(s,1.06),min(1,q*2.5+.2))
        p.stdin.write(im.tobytes())
p.stdin.close();p.wait();print(L,sum(L)/25)
