import cv2,numpy as np,sys
im=cv2.imread('v2/22_HalJuneCafe.png').astype(np.float32);H,W=im.shape[:2];S=4
y0,x0,h,w=960,250,H-960,280
yy=(np.arange(h*S)+.5)/S+y0;xx=(np.arange(w*S)+.5)/S+x0;Y,X=np.meshgrid(yy,xx,indexing='ij')
top=982.9-7.6*((X-387.5)/111)**2
m=((X>1.29831933e-01*Y+1.48823529e+02-.4)&(X<-1.56442577e-01*Y+6.51940056e+02+1.5)&(Y>top)).astype(np.float32)
a=cv2.GaussianBlur(cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA),(0,0),.8)[...,None]
r=im[y0:,x0:x0+w];L=r@np.array([.114,.587,.299],np.float32)
ref=np.percentile(L[a[...,0]>.9],80);s=(L/ref)[...,None]
o=np.array([0,100,254],np.float32);lin=(o/255)**2.2
c=255*np.clip(lin*np.clip(s,0,1.15)**2.2*.97+.012*s,0,1)**(1/2.2)       # paint takes the cup's own light and grain, a touch of paper sheen
im[y0:,x0:x0+w]=r*(1-a)+c*a
cv2.imwrite('v2/22_HalJuneCafe_orange.png',im.clip(0,255).astype(np.uint8))
cv2.imwrite(sys.argv[1],cv2.resize(im[880:,230:560].clip(0,255).astype(np.uint8),None,fx=2.5,fy=2.5))
