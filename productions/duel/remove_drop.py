import cv2,numpy as np,sys
D=sys.argv[1]
r=[]
for i in range(1,16):
    a=cv2.imread(f'{D}/old/{i:02d}.png');g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)
    bg=cv2.medianBlur(g.astype(np.uint8),21).astype(np.float32)
    m=((g-bg)>7).astype(np.uint8)
    yc=446+(i-1)*(478-446)/14
    z=np.zeros_like(m);cv2.ellipse(z,(int(161+(i-1)*.45),int(yc)),(17,21),0,0,360,1,-1);m=m*z
    m=cv2.dilate(m,np.ones((5,5),np.uint8))
    b=cv2.inpaint(a,m*255,4,cv2.INPAINT_TELEA)
    n=np.random.default_rng(i).normal(0,1.6,a.shape[:2])[...,None]
    s=cv2.GaussianBlur(m.astype(np.float32),(5,5),0)[...,None]
    b=np.clip(a*(1-s)+(b+n)*s,0,255).astype(np.uint8)
    cv2.imwrite(f'{D}/old/c{i:02d}.png',b)
    if i%2: r.append(cv2.resize(b[330:560,40:340],None,fx=2,fy=2,interpolation=3))
cv2.imwrite(f'{D}/d2.jpg',np.vstack([np.hstack(r[:4]),np.hstack(r[4:])]))
