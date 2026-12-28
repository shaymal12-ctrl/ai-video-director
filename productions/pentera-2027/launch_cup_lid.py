"""Black lid on the orange cup of the gag still. usage: launch_cup_lid.py in.png out.png zoom.png"""
import cv2,numpy as np,sys
im=cv2.imread(sys.argv[1]).astype(np.float32);S=8;x0,y0,w,h=230,880,330,130
el=lambda xa,xb,ye,yc,n=60:[(x,ye+(yc-ye)*np.sqrt(max(0,1-((x-(xa+xb)/2)/((xb-xa)/2))**2))) for x in np.linspace(xa,xb,n)]     # half ellipse
P=el(175,787,122,79)                                                                     # top edge, left to right
P+=[(791,145),(797,178),(822,186),(836,200),(841,216),(838,232),(846,248),(852,264),(846,276),(826,283)]
P+=el(826,124,283,309)                                                                   # lower edge, right to left
P+=[(104,276),(98,264),(104,248),(116,232),(114,214),(120,198),(136,186),(162,180),(168,150)]
p=np.float32(P)/3*S
m=np.zeros((h*S,w*S),np.float32);cv2.fillPoly(m,[np.int32(p.round())],1)
m=cv2.dilate(m,np.ones((13,13)))                                                        # cover the pale edge pixels
a=cv2.GaussianBlur(cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA),(0,0),.8)[...,None]
r=im[y0:y0+h,x0:x0+w];L=cv2.GaussianBlur(r@np.array([.114,.587,.299],np.float32),(0,0),.6);q=L[a[...,0]>.95];lo,hi=np.percentile(q,[2,99]);t=np.clip((L-lo)/(hi-lo),0,1.1)
c=(16+74*t**2.2)[...,None]*np.array([1.,1.,1.05],np.float32)                              # dark plastic: same light, more contrast
im[y0:y0+h,x0:x0+w]=r*(1-a)+c*a
im=im.clip(0,255).astype(np.uint8);cv2.imwrite(sys.argv[2],im);cv2.imwrite(sys.argv[3],cv2.resize(im[870:,215:580],None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC))
