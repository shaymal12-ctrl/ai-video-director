# Rebuild the picture of FINAL_v1 from Starlight-upscaled sources. Same cut, graphics re-laid on top.
# python3 -I upscale_build.py cardsdir endcards.png out.mp4   (run from the repo root; UP/<name>_sl.mp4 must exist)
import cv2,numpy as np,subprocess,sys,os
CD,CARD,OUT=sys.argv[1:4];E="exports/pentera/";V=E+"stunt/video/";U=E+"stunt/up/";W,H=1920,1080
def vid(f,s=None):
    c=cv2.VideoCapture(f);L=[]
    while True:
        k,x=c.read()
        if not k:return L
        L.append(cv2.resize(x,s,interpolation=cv2.INTER_AREA) if s and x.shape[1]!=s[0] else x)
FHD=(W,H);r=lambda a,b:list(range(a,b+1))
# upscaled file -> list of (clip, source frame)
IDX={"a2":[("clipA_v2",n) for n in r(0,18)+r(49,139)],"f4c1":[("fall_v4",n) for n in r(6,32)+r(61,91)]+[("clipC1_v1",n) for n in r(0,27)],
     "b":[("clipB_v1",n) for n in r(0,91)],"c1b":[("clipC1b_v1",n) for n in r(8,120)],"c2":[("clipC2_v1",n) for n in r(11,144)]}
up={}
for k,l in IDX.items():
    F=vid(U+k+"_sl.mp4",FHD);print(k,len(F),len(l))
    for q,f in zip(l,F):up[q]=f
raw={c:vid(V+c+".mp4") for c in("clipA_v2","fall_v4","clipB_v1","clipC1_v1","clipC1b_v1")}
M=vid(E+"edit/ABC1_cut_v4.mp4")
def sig(x,right):
    x=cv2.resize(cv2.cvtColor(x,6),(192,108),interpolation=cv2.INTER_AREA).astype(np.float32)
    if right:x=x[:,130:]
    x=x.ravel();return (x-x.mean())/(x.std()+1e-3)
rs={c:[np.array([sig(f,b) for f in F]) for b in(False,True)] for c,F in raw.items()}
def clip(i):return "clipA_v2" if i<44 or 99<=i<189 else "fall_v4" if i<99 else "clipB_v1" if i<268 else "clipC1_v1" if i<306 else "clipC1b_v1"
def frame(i):
    if i<25:return M[i]
    c=clip(i);R=c=="clipC1_v1";s=rs[c][R]@sig(M[i],R);L=[n for (k,n) in up if k==c];t=int((s if not R else s[:28]).argmax());n=min(L,key=lambda n:abs(n-t))
    if abs(n-t)>1:print("range warning",i,c,t,n)
    o=up[(c,n)]
    if 99<=i<189:o=cv2.addWeighted(o,.55,cv2.resize(raw[c][n],FHD,interpolation=cv2.INTER_LANCZOS4),.45,0)   # close-up: Starlight over-etches the skin
    if i<44 or R:
        a=cv2.resize(raw[c][n],FHD,interpolation=cv2.INTER_LANCZOS4).astype(np.float32);m=M[i].astype(np.float32);d=m-a
        if i<44:                                               # chalk text on the clapper
            k=np.zeros((H,W,1),np.float32);k[420:935,505:1430]=1;return np.clip(o+np.maximum(d-5,0)*1.6*k,0,255).astype(np.uint8)
        g=(cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),6)>130).astype(np.uint8);g[:,1300:]=0      # the blank white screen in the source
        h=next(q for q in cv2.findContours(g,0,2)[0] if cv2.pointPolygonTest(q,(600,300),False)>0)
        k=np.zeros((H,W),np.uint8);cv2.fillConvexPoly(k,cv2.convexHull(h),255);k=cv2.dilate(k,np.ones((9,9),np.uint8));k=(cv2.GaussianBlur(k,(0,0),1.2)/255.)[...,None]
        return np.clip(o*(1-k)+m*k,0,255).astype(np.uint8)
    return o
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","25","-i","-","-c:v","libx264","-crf","12","-preset","medium","-pix_fmt","yuv420p",OUT],stdin=subprocess.PIPE);n=0
def w(x):
    global n;n+=1;p.stdin.write(x.tobytes())
for a,b in[(0,189),(189,221),(223,242),(243,268),(268,306),(306,433)]:
    for i in range(a,b):w(frame(i))
card={k:cv2.imread(f"{CD}/{k}.png",-1).astype(np.float32) for k in("Login","Payment","Permissions")}
def put(im,k,cx,cy,s,a):
    q=cv2.resize(card[k],None,fx=s,fy=s,interpolation=cv2.INTER_AREA);h,v=q.shape[:2];x,y=int(cx-v/2),int(cy-h/2);A=q[...,3:]/255*a
    z=im[y:y+h,x:x+v].astype(np.float32);im[y:y+h,x:x+v]=(z*(1-A)+q[...,:3]*A).astype(np.uint8)
for a,b,v,k,x,y,t0 in[(.54,2.06,1,"Login",1330,880,.68),(2.33,3.61,1,None,0,0,0),(3.86,4.86,1,"Payment",1560,880,.28),(4.89,6.03,.75,"Permissions",1330,900,.60)]:
    for i in range(round((b-a)/v*25)):
        t=i/25;im=up[("clipC2_v1",min(int(round((a+t*v)*24)),144))].copy()
        if k and t>=t0:
            q=(t-t0)/.2;s=1 if q>=1 else .8+.26*np.sin(min(q,1)*np.pi*.62);put(im,k,x,y,min(s,1.06),min(1,q*2.5+.2))
        w(im)
d3=vid(U+"clipD3_starlight.mp4",FHD);C=cv2.imread(CARD,-1).astype(np.float32);N=639-n;t1,t2,t3=.80,1.10,1.85;mid=N/25-(t2-t1)-(4.0-t3);K=(t3-t2)/mid
for i in range(N):
    o=i/25;t=t1+o if o<t2-t1 else t2+(o-(t2-t1))*K if o<t2-t1+mid else t3+o-(t2-t1)-mid
    A=C[...,3:]/255*min(1,max(0,(i-10)/5));w((d3[min(round(t*24),len(d3)-1)]*(1-A)+C[...,:3]*A).astype(np.uint8))
O=vid(E+"assets/outro/PenteraApps_Outro.mov",FHD)
for i in range(111):w(O[min(i,len(O)-1)])
p.stdin.close();p.wait();print("frames",n)
