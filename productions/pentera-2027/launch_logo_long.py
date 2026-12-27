# Free mock: the original logo along the full rocket body (python3 -I launch_logo_long.py rocket_sheet.png logo.png out.jpg)
import cv2,numpy as np,sys
S,LG,O=sys.argv[1:]
k=3; r=cv2.resize(cv2.imread(S)[0:768,392:814],None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC).astype(np.float32)
L=cv2.imread(LG,-1); a=np.where(L[...,3]>10); L=L[a[0].min():a[0].max()+1,a[1].min():a[1].max()+1]; hy,wx=L.shape[:2]
L=L.astype(np.float32); L[...,:3]*=L[...,3:]/255
Y,X=np.mgrid[:r.shape[0],:r.shape[1]].astype(np.float32); X/=k;Y/=k
def half(y): return 44+(y-139)*(79.5-44)/(544-139)
def cen(y): return 218+(y-139)*(210-218)/(544-139)
u=np.clip((X-cen(Y))/half(Y),-1,1); th=np.arcsin(u)
y0=Y-(1-np.cos(th))*half(Y)*.22                 # rings of the body curve down at the sides
# distance along the body in body widths, 0 at the bottom of the core
top,bot=118,548; z=(1/half(y0)-1/half(bot))/(1/half(top)-1/half(bot))*7.3
hgt=.76; ln=hgt*wx/hy; z0=(7.3-ln)/2+.1
lx=(z-z0)/ln; ly=.5+th/2/hgt
Lb=cv2.GaussianBlur(L,(0,0),wx/(ln*2*60*k)/2.0)
o=cv2.remap(Lb,(lx*(wx-1)).astype(np.float32),(ly*(hy-1)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
a=o[...,3:]/255; lum=cv2.GaussianBlur(r,(0,0),11).mean(2,keepdims=True); sh=np.clip(lum/np.percentile(lum[900:1000,560:720],75),.6,1.08)
r=r*(1-a)+(o[...,:3]*.88+12*a)*sh
r=np.clip(r,0,255).astype(np.uint8); print('length',round(ln,2),'of 7.3')
v=cv2.resize(r,(int(r.shape[1]*1300/r.shape[0]),1300),interpolation=cv2.INTER_AREA)
h=cv2.rotate(r,cv2.ROTATE_90_CLOCKWISE); h=cv2.resize(h,(int(h.shape[1]*715/h.shape[0]),715),interpolation=cv2.INTER_AREA)
c=np.full((1300,h.shape[1],3),255,np.uint8); c[292:1007]=h
cv2.imwrite(O,np.hstack([v,np.full((1300,30,3),255,np.uint8),c]),[1,93])
