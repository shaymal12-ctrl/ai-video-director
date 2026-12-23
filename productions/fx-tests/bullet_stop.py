# Bullet-stop effect, made only in code (no AI credits): perspective bullets, shockwave, freeze, drop.
import sys, math, numpy as np, cv2
bg_path, out_dir = sys.argv[1], sys.argv[2]
W,H,FPS,DUR = 1280,720,25,6.0
src = cv2.imread(bg_path)
h0,w0 = src.shape[:2]; crop = src[:h0//2, :w0//2]          # top-left panel of the sheet
bg = cv2.resize(crop,(int(W*1.15),int(H*1.15)),interpolation=cv2.INTER_CUBIC)
VP = np.array([W*0.50,H*0.43])                                  # vanishing point (table end)
rng = np.random.default_rng(7)
N=7
targets = np.array([[W*0.5+x,H*0.47+y] for x,y in zip(rng.uniform(-420,420,N),rng.uniform(-230,200,N))])
stopz  = rng.uniform(0.06,0.2,N)          # depth where each bullet stops (smaller = nearer)
launch = 0.45+np.sort(rng.uniform(0,0.55,N))
spin   = rng.uniform(-40,40,N)
T_FREEZE, T_DROP = 1.75, 4.1
ease=lambda x: 1-(1-np.clip(x,0,1))**3
def bullet_state(i,t):
    if t<launch[i]: return None
    # depth: far (1.0) -> fast approach; at freeze decelerate to stopz
    z_free = max(0.0, 1.0-(t-launch[i])*0.8)
    if t<T_FREEZE: z = max(z_free, stopz[i]-0.02) if z_free>stopz[i] else stopz[i]
    else:
        zf = max(1.0-(T_FREEZE-launch[i])*0.8, stopz[i])
        z = zf+(stopz[i]-zf)*ease((t-T_FREEZE)/0.25)
    k = (1-z)/(1-0.06)
    p = VP+(targets[i]-VP)*k
    size = 5+120*(1-z)**3
    drop = 0.0; rot=0.0
    if t>=T_FREEZE: rot = spin[i]*(t-T_FREEZE)*0.15
    if t>=T_DROP:
        td=t-T_DROP-i*0.04
        if td>0:
            drop = 0.5*2200*td*td
            floor = H*0.93
            if p[1]+drop>floor:
                over=p[1]+drop-floor; drop=floor-p[1]-min(over*0.25,40)
            rot += td*300
    p = p+np.array([0,drop])
    speed = 0 if t>=T_FREEZE+0.2 else 1
    return p,size,z,speed,rot
def draw_bullet(img,p,size,ang,speed,glow):
    L=size*2.2; R=size*0.45
    c,s=math.cos(ang),math.sin(ang)
    def P(x,y): return (int(p[0]+x*c-y*s),int(p[1]+x*s+y*c))
    if speed:   # motion streak behind
        ov=img.copy(); cv2.line(ov,P(-L*2.6,0),P(0,0),(160,200,255),max(1,int(R*1.2)),cv2.LINE_AA)
        cv2.addWeighted(ov,0.35,img,0.65,0,img)
    if glow>0:
        ov=img.copy(); cv2.circle(ov,P(L*0.2,0),int(R*2.6),(80,160,255),-1,cv2.LINE_AA)
        cv2.addWeighted(ov,0.18*glow,img,1-0.18*glow,0,img)
    body=np.array([P(-L*0.5,-R),P(L*0.25,-R),P(L*0.5,-R*0.55),P(L*0.62,0),P(L*0.5,R*0.55),P(L*0.25,R),P(-L*0.5,R)],np.int32)
    cv2.fillPoly(img,[body],(40,120,190),cv2.LINE_AA)                 # copper
    cv2.fillPoly(img,[np.array([P(-L*0.5,-R),P(-L*0.05,-R),P(-L*0.05,R),P(-L*0.5,R)],np.int32)],(60,150,200),cv2.LINE_AA)  # brass casing
    cv2.line(img,P(-L*0.45,-R*0.45),P(L*0.45,-R*0.3),(190,230,255),max(1,int(R*0.35)),cv2.LINE_AA)  # highlight
def ripple(img,t0,t,cx,cy,amp=14,speed=900,width=60):
    if t<t0 or t>t0+1.2: return img
    r=(t-t0)*speed; yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    dx,dy=xx-cx,yy-cy; d=np.sqrt(dx*dx+dy*dy)+1e-3
    fall=np.exp(-((d-r)/width)**2)*amp*(1-(t-t0)/1.2)
    mx=xx+dx/d*fall; my=yy+dy/d*fall
    return cv2.remap(img,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
for f in range(int(DUR*FPS)):
    t=f/FPS
    zoom=1.0+0.06*t/DUR
    sw,sh=int(W*1.15/zoom*zoom),int(H*1.15)
    ox=int((bg.shape[1]-W*1.0/zoom*1.0)/2*0+ (bg.shape[1]-W/ (1/1.0))/2)
    # slow push-in
    s=1.0+0.05*(t/DUR); cw,ch=int(W/s),int(H/s); x0=(bg.shape[1]-cw)//2; y0=(bg.shape[0]-ch)//2
    frame=cv2.resize(bg[y0:y0+ch,x0:x0+cw],(W,H)).copy()
    # muzzle flashes at the far end
    for i in range(N):
        dt=t-launch[i]
        if 0<=dt<0.08:
            ov=frame.copy(); cv2.circle(ov,(int(VP[0]+(i-3)*9),int(VP[1]+6)),int(10+40*(0.08-dt)/0.08),(150,230,255),-1,cv2.LINE_AA)
            cv2.addWeighted(ov,0.8,frame,0.2,0,frame)
    states=[(i,bullet_state(i,t)) for i in range(N)]
    for i,stt in sorted([x for x in states if x[1]],key=lambda x:-x[1][2]):
        p,size,z,speed,rot=stt
        ang=math.atan2(p[1]-VP[1],p[0]-VP[0])+math.radians(rot)
        glow=1.0 if T_FREEZE<=t<T_DROP else 0
        draw_bullet(frame,p,size,ang,speed,glow)
    # freeze look: cool, slight desat, chromatic aberration, hover haze rings
    if T_FREEZE<=t<T_DROP+0.3:
        a=min(1,(t-T_FREEZE)/0.15)*(1 if t<T_DROP else max(0,1-(t-T_DROP)/0.3))
        g=cv2.cvtColor(cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR)
        cool=cv2.addWeighted(frame,0.55,g,0.45,0); cool[:,:,0]=np.clip(cool[:,:,0].astype(int)+18,0,255)
        frame=cv2.addWeighted(cool,a,frame,1-a,0)
        b,gg,r=cv2.split(frame); M=np.float32([[1,0,2*a],[0,1,0]]); r=cv2.warpAffine(r,M,(W,H),borderMode=cv2.BORDER_REFLECT)
        frame=cv2.merge([b,gg,r])
        for i,stt in states:
            if stt and t<T_DROP:
                p,size,z,_,_=stt; ph=(t*3+i*0.37)%1
                ov=frame.copy(); cv2.circle(ov,(int(p[0]),int(p[1])),int(size*(0.8+1.6*ph)),(255,230,200),1,cv2.LINE_AA)
                cv2.addWeighted(ov,0.5*(1-ph),frame,1-0.5*(1-ph),0,frame)
    frame=ripple(frame,T_FREEZE,t,W*0.5,H*0.5)
    frame=ripple(frame,T_DROP,t,W*0.5,H*0.5,amp=8,speed=1200)
    # flash at freeze
    if T_FREEZE<=t<T_FREEZE+0.08: frame=cv2.addWeighted(frame,0.6,np.full_like(frame,255),0.4,0)
    noise=rng.normal(0,5,(H,W,1)).astype(np.int16)
    frame=np.clip(frame.astype(np.int16)+noise,0,255).astype(np.uint8)
    cv2.imwrite(f"{out_dir}/f{f:04d}.png",frame)
print("done")
