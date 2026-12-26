# python3 -I final_build.py workdir endcards.png out.mp4 : beat-cut picture + VO + native sound + funk. 25 fps, 639 frames + official outro 111
import cv2,numpy as np,subprocess,sys,wave,os
SND=os.environ.get("SOUND_ONLY")
W,CARD,OUT=sys.argv[1:4];E="exports/pentera/";R=48000;FR=R//25;B=60/118
def au(f,*af): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-vn",*(["-af",af[0]] if af else []),"-ac","2","-ar",str(R),"-f","s16le","-"],capture_output=True,check=True).stdout,np.int16).reshape(-1,2)/32768
def vid(f,s=None):
    c=cv2.VideoCapture(f);L=[]
    while True:
        ok,x=c.read()
        if not ok:return L
        L.append(x)
BASE=E+"edit/ABC1_cut_v4.mp4";D3=E+"stunt/video/clipD3_v1.mp4";C2=E+"stunt/video/clipC2_v1.mp4";OU=E+"assets/outro/PenteraApps_Outro.mov"
base=vid(BASE);c2=vid(W+"/c2.mp4");d3=vid(D3);ou=vid(OU);card=cv2.imread(CARD,-1).astype(np.float32)
seg=[(0,189),(189,221),(223,242),(243,268),(268,306),(306,433)]          # frames kept from the master (cuts land on beats)
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","25","-i","-","-c:v","libx264","-crf","15","-preset","veryfast","-pix_fmt","yuv420p",W+("/skip.mp4" if SND else "/pic.mp4")],stdin=subprocess.PIPE);n=0
def w(x):
    global n;n+=1
    if SND:return
    if x.shape[1]!=1920:x=cv2.resize(x,(1920,1080),interpolation=cv2.INTER_LANCZOS4)
    p.stdin.write(x.tobytes())
for a,b in seg:
    for i in range(a,b):w(base[i])
c2at=n
for x in c2:w(x)
dat=n;N=639-n;t1,t2=.80,1.10;t3=1.85;mid=N/25-(t2-t1)-(4.0-t3);k=(t3-t2)/mid
def src(o):
    if o<t2-t1:return t1+o
    if o<t2-t1+mid:return t2+(o-(t2-t1))*k
    return t3+o-(t2-t1)-mid
for i in range(0 if SND else N):
    im=cv2.resize(d3[min(round(src(i/25)*24),len(d3)-1)],(1920,1080),interpolation=cv2.INTER_LANCZOS4).astype(np.float32);A=card[...,3:]/255*min(1,max(0,(i-10)/5))
    w((im*(1-A)+card[...,:3]*A).astype(np.uint8))
if SND:n+=N
for i in range(111):w(ou[min(i,len(ou)-1)])
p.stdin.close();p.wait();print("frames",n,"tests at",c2at/25,"ending at",dat/25,"mid speed",round(k,2))
# --- sound
L=750*FR;nat=np.zeros((L,2));vo=nat.copy();mu=nat.copy()
def put(T,x,t,g=1.,fi=.004,fo=.012):
    x=x.copy();i=int(round(t*R));a,b=int(fi*R),int(fo*R);x[:a]*=np.linspace(0,1,a)[:,None];x[-b:]*=np.linspace(1,0,b)[:,None];m=min(len(x),L-i);T[i:i+m]+=x[:m]*g
ab=au(BASE);o=0
for a,b in seg:put(nat,ab[a*FR:b*FR],o/25);o+=b-a
ac=au(C2);
for a,b,v,m in[(.54,2.06,1,38),(2.33,3.61,1,32),(3.86,4.86,1,25),(4.89,6.03,.75,38)]:
    x=ac[int(a*R):int(b*R)] if v==1 else au(C2,f"atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={v}")
    put(nat,x[:m*FR],o/25,.60,.01,.03);o+=m
ad=au(D3);put(nat,ad[int(t1*R):int(t2*R)],dat/25,1.6,.01,.05);put(nat,ad[int(t3*R):int(4.0*R)],dat/25+t2-t1+mid,2.0,.05,.05)
def line(f,t,af="anull",g=1.):
    x=au(f,af);put(vo,x*.80*g/np.abs(x).max(),t)
line(E+"vo/vo_r1_chris.mp3",1.62);line(E+"vo/vo_r2_chris.mp3",11.14);line(E+"vo/vo_c2_chris_v1.mp3",c2at/25-.04,"atempo=1.04",1.12)
m=au(E+"music/opt1_funk70.mp3")
def mus(t,s,d,g,fo=.02,fi=.006):put(mu,m[int((s-.02)*R):int((s-.02+d)*R)],max(0,t-.02),g,fi,fo)
F,Q=.62,.62
mus(.06,14.22,.85,.55,.45)                    # logo hit
mus(1.76,1.0,4.02-1.76,F,.12)                 # the fall
mus(7.56-7*B,15.23+B,7*B,Q)                   # "Okay, what's next?" light groove
mus(7.56,7.10,6*B,F*1.15,.03)                 # fire, glass, car: full band
mus(7.56+6*B,15.23,13*B,Q)                    # laptop, who are they
mus(7.56+19*B,9.13,10.5*B+.12,F*.9,.10)       # the tests: groove is back, stops dead on the ending
end=dat/25+t2-t1+mid+(3.06-t3);mus(end+.22,14.22,639/25-end-.22+.02,.62,.30)     # button on the smile
def env(x,at,rel):                            # smooth level follower
    h=480;p=np.abs(x).max(1)[:len(x)//h*h].reshape(-1,h).max(1);y=np.zeros_like(p);c=0
    for i,q in enumerate(p):c=max(q,c*rel) if q>c*rel else c*rel;y[i]=c
    y=np.convolve(y,np.ones(at)/at,"same");return np.interp(np.arange(len(x)),np.arange(len(y))*h+h/2,y)
ev=np.clip(env(vo,7,.93)/.25,0,1);nat*=(10**(-9*ev/20))[:,None]
sp=np.zeros(L)
for a,b in[(1.0,1.45),(4.5,7.35),(14.6,15.25),(15.6,16.8),(dat/25+t2-t1+mid,end)]:sp[int(a*R):int(b*R)]=1
z=int(.12*R);c=np.cumsum(np.r_[np.zeros(z),sp,np.zeros(z)]);sp=(c[2*z:]-c[:-2*z])[:L]/(2*z);sp=np.r_[sp,np.zeros(L-len(sp))]
wd=np.zeros(L)
for a,b in[(7.62,8.2),(8.88,9.45),(9.6,10.4)]:wd[int(a*R):int(b*R)]=1      # Login / Payment / Permissions
c=np.cumsum(np.r_[np.zeros(z),wd,np.zeros(z)]);wd=(c[2*z:]-c[:-2*z])[:L]/(2*z);wd=np.r_[wd,np.zeros(L-len(wd))]
tl=np.clip((np.arange(L)/R-21.0)/.3,0,1)*(np.arange(L)/R<22.7)              # the last VO words stay on top of the brass
mu*=(10**(-(np.maximum(9*np.maximum(ev,sp),6*wd)+5*tl)/20))[:,None]
mix=nat+vo+mu;mix[639*FR:]=0
def wr(f,x):
    q=wave.open(f,"wb");q.setnchannels(2);q.setsampwidth(2);q.setframerate(R);q.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes());q.close()
wr(W+"/body.wav",mix[:639*FR]*.7);wr(W+"/music.wav",mu);oa=au(OU);wr(W+"/outro.wav",np.vstack([oa,np.zeros((111*FR,2))])[:111*FR])
