import cv2,numpy as np,subprocess,sys
c=cv2.VideoCapture(sys.argv[1]);F=[]
while True:
    ok,f=c.read()
    if not ok:break
    F.append(f)
card=cv2.imread(sys.argv[2],-1).astype(np.float32)
m=np.ones((720,1280,1),np.float32);m[:,250:]=0;m=cv2.GaussianBlur(m,(0,0),5)[...,None]
# playback: 0.58-2.0 s at 2x, then normal to the end, then hold 0.5 s
T=[.58+i/25*2 for i in range(18)]+[2.02+i/25 for i in range(49)]+[3.98]*13
R=3.42 # source time at which the thumb now goes up
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","25","-i","-","-c:v","libx264","-crf","16","-preset","veryfast","-pix_fmt","yuv420p",sys.argv[3]],stdin=subprocess.PIPE)
for i,t in enumerate(T):
    a=F[min(int(round(t*24)),len(F)-1)].astype(np.float32)
    tt=t if i<67 else 3.98+(i-66)/25
    if tt<R: k=int(tt*24)%14;k=k if k<7 else 13-k
    else: k=min(8+int((tt-R)*24),40)
    im=(a*(1-m)+F[k].astype(np.float32)*m).clip(0,255).astype(np.uint8)
    im=cv2.resize(im,(1920,1080),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    A=card[...,3:]/255*min(1,max(0,(i-12)/5));im=(im*(1-A)+card[...,:3]*A).astype(np.uint8);p.stdin.write(im.tobytes())
p.stdin.close();p.wait();print(len(T)/25)
