import cv2,numpy as np,sys
D,W=sys.argv[1:]
im=cv2.imread(D+'/17_CafePayment.png'); K=2; b=cv2.resize(im,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC).astype(np.float32)
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); 
for (x,y),n in (((650,415),'ph'),((765,475),'rd')):
    m=im.copy(); mk=np.zeros((722,1282),np.uint8); cv2.floodFill(m,mk,(x,y),(0,0,255),(3,3,3),(3,3,3)); mk=mk[1:-1,1:-1]
    mk=cv2.morphologyEx(mk,cv2.MORPH_OPEN,np.ones((5,5))); c=max(cv2.findContours(mk,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)
    h=cv2.convexHull(c); e=1
    while len(cv2.approxPolyDP(h,e,True))>4: e+=.5
    q=cv2.approxPolyDP(h,e,True)[:,0].astype(np.float32); print(n,q.tolist(),cv2.contourArea(c))
    s=cv2.imread(f'{W}/{n}.png'); hh,ww=s.shape[:2]
    tl=q[np.argmin(q.sum(1))] if n=='rd' else None
    if n=='rd': d=q[:,0]-q[:,1]; q=np.float32([q[q.sum(1).argmin()],q[d.argmax()],q[q.sum(1).argmax()],q[d.argmin()]])
    else: o=q[q[:,1].argsort()]; t=o[:2][o[:2,0].argsort()]; u=o[2:][o[2:,0].argsort()]; q=np.float32([t[0],t[1],u[1],u[0]])
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[ww,0],[ww,hh],[0,hh]]),q*K); sz=(1280*K,720*K)
    s=cv2.GaussianBlur(s,(0,0),1.6)
    a=cv2.resize(cv2.dilate(mk,np.ones((3,3))).astype(np.float32),sz,interpolation=cv2.INTER_CUBIC).clip(0,1)[...,None]
    w=cv2.warpPerspective(s,M,sz,flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); b=b*(1-a)+(w*.92+14)*a
b=np.clip(b,0,255).astype(np.uint8); cv2.imwrite(D+'/preview_payment.jpg',b,[1,93])
F=[D+'/11_Engines.png',D+'/14_RoomTurns.png',D+'/15_JuneWait.png',D+'/16_TheoCaught.png',D+'/10_LaunchPad.png',D+'/preview_payment.jpg',D+'/18_Celebration.png',D+'/19_FinalWindow.png']
o=[cv2.resize(cv2.imread(f),(1000,563),interpolation=cv2.INTER_AREA) for f in F]
o=[cv2.copyMakeBorder(x,0,12,0,12,cv2.BORDER_CONSTANT,value=(255,255,255)) for x in o]
cv2.imwrite(D+'/storyboard_v2.jpg',np.vstack([np.hstack(o[i:i+2]) for i in range(0,8,2)]),[1,91])
C=[cv2.resize(cv2.imread(f'{D}/{n}.png'),(1000,563),interpolation=cv2.INTER_AREA) for n in ('02_Hal','03_Theo','04_LoginOperator','05_PermissionsOperator')]
cv2.imwrite(D+'/cast_v2.jpg',np.vstack([np.hstack(C[:2]),np.hstack(C[2:])]),[1,91])
