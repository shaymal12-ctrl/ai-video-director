# python3 -I shop.py workdir poster_original.jpg out.mp4 : opening shot (frames 0-47), the bakery becomes a NEUHAUS jewellery shop.
# needs workdir/f (frames), workdir/pm (person masks, seg.py), workdir/poster_2027.png
import cv2,numpy as np,subprocess,sys
W,LG,OUT=sys.argv[1:4];N=48
F=[cv2.imread(f"{W}/f/{i:04d}.png") for i in range(N)];PM=[cv2.dilate(cv2.imread(f"{W}/pm/{i:04d}.png",0),np.ones((3,3))) for i in range(N)];G=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in F]
# camera track: shop front, from frame i to frame 47
st=[np.eye(3)]
for i in range(N-1):
    m=np.zeros((1280,720),np.uint8);m[60:640]=255;m[cv2.dilate(PM[i],np.ones((25,25)))>40]=0
    p=cv2.goodFeaturesToTrack(G[i],500,.008,6,mask=m);q,ok,_=cv2.calcOpticalFlowPyrLK(G[i],G[i+1],p,None,winSize=(25,25),maxLevel=4);ok=ok[:,0]>0;A,inl=cv2.estimateAffinePartial2D(p[ok],q[ok],ransacReprojThreshold=.8);st.append(np.vstack([A,[0,0,1]]))
C=[np.eye(3)]
for i in range(N-1,0,-1):C.append(C[-1]@st[i])
C=C[::-1]                                          # C[i]: frame i -> frame 47
print("shift of frame 0 against frame 47:",C[0][:2,2].round(1),"scale",C[0][0,0].round(4))
OX=400;CW,CH=1500,1280;T0=np.float32([[1,0,OX],[0,1,0],[0,0,1]])
# logo, taken from the poster: symbol and wordmark
L=cv2.imread(LG).astype(np.float32)[755:945,700:950];a=np.clip((L[...,1]-55)/60,0,1);n,lb,s,_=cv2.connectedComponentsWithStats((a>.25).astype(np.uint8),connectivity=8);k=np.zeros(a.shape,np.uint8)
for i in range(1,n):
    if s[i][4]>60 and s[i][0]>15:k[lb==i]=1
a*=cv2.dilate(k,np.ones((3,3)))
def part(r0,r1):
    ys,xs=np.where(a[r0:r1]>.4);y0,y1,x0,x1=ys.min()+r0,ys.max()+r0+1,xs.min(),xs.max()+1;return L[y0:y1,x0:x1],a[y0:y1,x0:x1]
sy,wo=part(0,145),part(145,190);print("symbol",sy[1].shape,"word",wo[1].shape)
CO=np.zeros((CH,CW,3),np.float32);AL=np.zeros((CH,CW),np.float32)
def lay(p,x,y,w,h):
    c=cv2.resize(p[0],(w,h),interpolation=cv2.INTER_CUBIC).clip(0,255);b=cv2.resize(p[1],(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1);CO[y:y+h,x+OX:x+OX+w]=np.where(b[...,None]>.02,c/np.maximum(b,.5)[...,None]*np.maximum(b,.5)[...,None],0);AL[y:y+h,x+OX:x+OX+w]=b
lay(sy,22,247,86,86);wh=int(round(318*wo[1].shape[0]/wo[1].shape[1]));lay((np.full_like(wo[0],238),wo[1]),130,290-wh//2,318,wh)
AL=cv2.GaussianBlur(AL,(0,0),1.35);AW=cv2.dilate((AL>.05).astype(np.uint8),np.ones((9,9)));fil=cv2.GaussianBlur(CO*(AL>.02)[...,None],(0,0),1.0)/np.maximum(cv2.GaussianBlur((AL>.02).astype(np.float32),(0,0),1.0),.05)[...,None]
# window poster over the pastries
PO=cv2.imread(f"{W}/poster_2027.png").astype(np.float32);PZ=196;px,py=-84,436;PC=np.zeros((CH,CW,3),np.float32);PA=np.zeros((CH,CW),np.float32);b=np.full((PZ,PZ,3),(60,120,165),np.float32);b[3:-3,3:-3]=cv2.resize(PO,(PZ-6,PZ-6),interpolation=cv2.INTER_AREA);PC[py:py+PZ,px+OX:px+OX+PZ]=b;PA[py:py+PZ,px+OX:px+OX+PZ]=1;PC=cv2.GaussianBlur(PC,(0,0),.8);PA=cv2.GaussianBlur(PA,(0,0),.8)
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","medium","-pix_fmt","yuv420p",OUT],stdin=subprocess.PIPE)
yy,xx=np.mgrid[:1280,:720].astype(np.float32)
for i in range(N):
    im=F[i].astype(np.float32);M=np.linalg.inv(T0@C[i]);w=lambda x:cv2.warpAffine(x,M[:2],(720,1280),flags=cv2.INTER_LINEAR)
    wx=C[i][0,0]*xx+C[i][0,1]*yy+C[i][0,2];wy=C[i][1,0]*xx+C[i][1,1]*yy+C[i][1,2];pm=PM[i].astype(np.float32)/255;bgk=(1-np.clip((pm-.03)/.35,0,1))[...,None]
    # lamp post in front of the shop: grey, not burgundy
    hs=cv2.cvtColor(F[i],cv2.COLOR_BGR2HSV);sl=(wy>240)&(wy<351);new=im.copy()
    # clean awning colour per row
    ok=(pm<.03)&(wx>226)&(wx<508)&(np.abs(im[...,2]-im[...,1])>22);band=np.where(sl.any(1))[0];rows=np.zeros((1280,3),np.float32)
    for r in band:
        v=im[r][ok[r]];rows[r]=np.median(v,0) if len(v)>12 else np.nan
    g=[r for r in band if not np.isnan(rows[r,0])]
    for c in range(3):rows[band,c]=cv2.GaussianBlur(np.interp(band,g,rows[g,c])[:,None].astype(np.float32),(1,13),sigmaX=.1,sigmaY=2)[:,0]
    txt=((wx>0)&(wx<218)&(wy>274)&(wy<341)).astype(np.float32);txt=cv2.GaussianBlur(txt,(0,0),2.5)[...,None]
    new=new*(1-txt)+rows[:,None]*txt
    post=cv2.GaussianBlur(((np.abs(im[...,2]-im[...,1])<18)&(hs[...,1]<70)&sl&(wx>200)).astype(np.float32),(0,0),1.2)[...,None]
    A=w(AL)[...,None]*.94*(1-post);sh=np.clip(rows.mean(1)/max(1,np.nanmedian(rows[band].mean(1))),.85,1.1)[:,None,None]
    new=new*(1-A)+w(fil)*.90*sh*A
    # pastries -> cool, soft display light
    wi=((wy>455)&(wy<662)&(wx<520)).astype(np.float32);o=((hs[...,0]>4)&(hs[...,0]<30)&(hs[...,1]>85)&(hs[...,2]>45)).astype(np.float32);o=cv2.GaussianBlur(cv2.dilate(o,np.ones((3,3)))*wi,(0,0),2)[...,None].clip(0,1);gy=new.mean(2,keepdims=True);new=new*(1-o)+(gy*np.array([.98,.96,.98],np.float32)*.8)*o
    gc=((np.abs(im[...,2]-im[...,1])<20)&(hs[...,1]<75)&(hs[...,2]>70)&(pm<.03));bd=(wy>250)&(wy<280);col=(gc&bd).sum(0)>.6*bd.sum(0).clip(1);col&=(wx[300]<150)
    if col.sum()>8:x=np.where(col)[0];col[max(0,x.min()-3):x.max()+5]=True
    else:col[:]=False
    pc=cv2.GaussianBlur(np.repeat(col[None].astype(np.float32),1280,0),(0,0),1.2)[...,None]
    B=w(PA)[...,None]*(1-pc);new=new*(1-B)+(w(PC)*.84+im.mean(2,keepdims=True)*.08)*B
    # white rim of the old letters along the face and neck
    core=(cv2.imread(f"{W}/pm/{i:04d}.png",0)>150).astype(np.uint8);rim=((txt[...,0]>.4)&(hs[...,1]<85)&(hs[...,2]>105)&(core==0)).astype(np.uint8);rim=(cv2.GaussianBlur(cv2.dilate(rim,np.ones((3,3))).astype(np.float32),(0,0),.7)*(1-cv2.GaussianBlur(core.astype(np.float32),(0,0),.6)))[...,None];edge=np.clip((pm-.03)/.35,0,1)[...,None]
    im=im*(1-bgk)+new*bgk;rf=rim*edge;im=im*(1-rf)+rows[:,None]*rf
    p.stdin.write(cv2.resize(im,(1080,1920),interpolation=cv2.INTER_LANCZOS4).clip(0,255).astype(np.uint8).tobytes())
p.stdin.close();p.wait()
