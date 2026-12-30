# orbit that eases to a stop, then both bullets keep flying straight on parallel lines (14 frames) -> orbit2.npy
import subprocess,numpy as np,sys,cv2
S=sys.argv[1]; W,H=720,1280
def fr(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,H,W,3)
parts=[fr(f'{S}/o{i}.mp4') for i in range(3)]
orb=fr('orbit_v1.mp4'); last=orb[96].copy()
N=74; TOT=381
u=np.linspace(0,1,4000); sp=1.6-0.95*np.exp(-((u-.45)/.2)**2); sp*=1-.93*np.clip((u-.80)/.2,0,1)**1.3
pos=np.concatenate([[0],np.cumsum(sp)[:-1]]); pos=pos/pos[-1]*(TOT-1)
idx=np.interp(np.linspace(0,1,N),u,pos).round().astype(int); idx[-1]=TOT-1
out=[]
for k in idx:
    p=min(2,k//128); j=k-p*128; out.append(parts[p][min(j,len(parts[p])-1)])
print('cross',np.argmin(abs(idx-176)),'last steps',np.diff(idx)[-8:])
out[-1]=last
def cut(rect):
    m=np.zeros((H,W),np.uint8); a=np.zeros((1,65));b=np.zeros((1,65)); cv2.grabCut(last,m,rect,a,b,8,cv2.GC_INIT_WITH_RECT)
    m=((m==1)|(m==3)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(st[1:,4])).astype(np.uint8)
    c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); h=cv2.convexHull(max(c,key=len)); m[:]=0; cv2.fillConvexPoly(m,h,1); return m
md=cut((44,485,256,220)); ms=cut((392,527,202,204))
cv2.imwrite(f'{S}/masks.png',np.hstack([last,cv2.cvtColor((md+ms)*255,cv2.COLOR_GRAY2BGR)]))
hole=cv2.dilate(((md+ms)>0).astype(np.uint8),np.ones((17,17)))
# clean street behind the bullets: real pixels from the frames just before, aligned to the last one
def bm(k):  # generous bullet zone on screen, the bullets barely move
    m=np.zeros((H,W),np.uint8); cv2.rectangle(m,(20,470),(320,725),1,-1) if False else None
    m|=hole; 
    for dx in range(0,int((96-k)*9)+1,6): m|=np.roll(hole,dx,1)|np.roll(hole,-dx//3,1)
    return cv2.dilate(m,np.ones((9,9)))
g=lambda x:cv2.GaussianBlur(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),(0,0),2)
st=[];va=[]; M=np.eye(3,dtype=np.float32)
for k in range(95,88,-1):
    M=M.copy(); M[0,2]+=46 if k==95 else (M[0,2]/(95-k) if k<95 else 0)
    mk=(1-(bm(k)|hole)); mk[:,W-10-int(M[0,2]):]=0
    cc,M=cv2.findTransformECC(g(last),g(orb[k]),M,cv2.MOTION_HOMOGRAPHY,(3,150,1e-6),(1-hole),5)
    w=cv2.warpPerspective(orb[k],M,(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP); v=cv2.warpPerspective(1-bm(k),M,(W,H),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP)
    st.append(w.astype(np.float32)); va.append(v>0); print(k,round(cc,4),M[0,2].round(1))
st=np.stack(st);va=np.stack(va); st[~va]=np.nan
import warnings; warnings.simplefilter('ignore')
med=np.nanmedian(st,0); miss=np.isnan(med[...,0]); print('missing in hole',int((miss&(hole>0)).sum()),'of',int(hole.sum()))
med[miss]=last[miss]; ringmiss=miss; bad=(miss&(hole>0)).astype(np.uint8)
if bad.sum(): med=cv2.inpaint(np.clip(med,0,255).astype(np.uint8),cv2.dilate(bad,np.ones((3,3))),5,cv2.INPAINT_TELEA).astype(np.float32)
med=np.where((hole>0)[...,None],cv2.GaussianBlur(med,(0,0),3.5),med)
a=cv2.GaussianBlur(cv2.dilate(hole,np.ones((5,5))).astype(np.float32),(0,0),4)[...,None]
plate0=last*(1-a)+med*a
yy,xx=np.mgrid[:H,:W]; r=np.hypot(xx-405,yy-597); ring=np.exp(-((r-355)/38.)**4)*(xx<560); ring=cv2.GaussianBlur((ring*(1-cv2.dilate(miss.astype(np.uint8),np.ones((41,41))))).astype(np.float32),(0,0),9)[...,None]
plate1=plate0*(1-ring)+med*ring
cv2.imwrite(f'{S}/plate.png',np.hstack([plate0,plate1]).clip(0,255).astype(np.uint8))
VP=np.array([612.,583.])
def lay(img,m,sc,dst):
    al=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3))).astype(np.float32),(0,0),1.1)
    M=np.array([[sc,0,VP[0]*(1-sc)],[0,sc,VP[1]*(1-sc)]],np.float32); fl=cv2.INTER_AREA if sc<1 else cv2.INTER_CUBIC
    i=cv2.warpAffine(img.astype(np.float32),M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); al=cv2.warpAffine(al,M,(W,H),flags=cv2.INTER_LINEAR)[...,None]
    return dst*(1-al)+i*al
s=lambda t:.62*(max(t,0)/12.5)**1.4
for f in range(1,15):
    acc=np.zeros((H,W,3),np.float32); t=min(1,f/8); plate=plate0*(1-t)+plate1*t
    for q in range(8):
        z=s(f-.5+q/14); d=lay(last,ms,1/(1+z),plate.astype(np.float32))
        if z<.93: d=lay(last,md,1/(1-z),d)
        acc+=d/8
    out.append(np.clip(acc,0,255).astype(np.uint8))
np.save(f'{S}/orbit2.npy',np.stack(out)); print(len(out))
cv2.imwrite(f'{S}/fly.jpg',np.vstack([np.hstack([cv2.resize(out[i],(260,462)) for i in range(a,a+8)]) for a in (72,80)]))
