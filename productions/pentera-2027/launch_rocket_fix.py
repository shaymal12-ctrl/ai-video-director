# Swap the look-alike rocket in the control-room window for the film's own rocket (taken from image 19). No credits.
# run: python3 -I launch_rocket_fix.py <image folder> <output folder>
import cv2,numpy as np,sys
D,O=sys.argv[1:3]
s=cv2.imread(D+'/19_Key_FinalWindow.png').astype(np.float32)[384:541,656:762]
sky=cv2.GaussianBlur(np.repeat(s[:,-22:-8].mean(1,keepdims=True),s.shape[1],1),(1,9),sigmaX=.1,sigmaY=2)
sky[138:]=sky[136]
al=np.clip((np.abs(s-sky).max(2)-7)/22,0,1)
al[:,:4]=0; al[:,76:]=0
# the body is nearly sky-bright: fill it between its two edges
y,x=np.mgrid[:157,:106]
body=(np.abs(x-25)<np.interp(y,[8,30,60,125],[0,7,10,11]))&(y>9)&(y<139)
al=np.maximum(al,cv2.GaussianBlur(body.astype(np.float32),(0,0),.6))
al[-16:]*=np.linspace(1,0,16)[:,None]
P={'07_ControlRoom_Front':(1553,1647,318,150,0,0),'08_ControlRoom_JuneDesk':(1423,1521,300,158,0,0),
   '14_Key_RoomTurns':(1553,1631,321,146,0,0),'16_Key_TheoCaught':(1484,1630,362,232,4,0),'18_Key_Celebration':(119,176,313,122,0,1)}
z=[]
for k,(a,b,base,h,bl,onlyleft) in P.items():
    im=cv2.imread(f'{D}/{k}.png').astype(np.float32); org=im.copy()
    top=base-h-22; n=b-a
    e=6 if bl==0 else 14
    L=im[top:base,a+1:a+e].mean(1); R=L if onlyleft else im[top:base,b-e:b-1].mean(1)
    L=cv2.GaussianBlur(L[:,None],(1,15),sigmaX=.1,sigmaY=4)[:,0]; R=cv2.GaussianBlur(R[:,None],(1,15),sigmaX=.1,sigmaY=4)[:,0]
    t=np.linspace(0,1,n)[None,:,None]; new=L[:,None]*(1-t)+R[:,None]*t
    # clean the sky only down to the pad, soft lower edge
    m=np.ones((base-top,n,1),np.float32); m[:18]*=np.linspace(0,1,18)[:,None,None]; m[-4:]*=np.linspace(1,.0,4)[:,None,None]
    im[top:base,a:b]=im[top:base,a:b]*(1-m)+new*m
    f=h/150; w=round(106*f); H=round(157*f); it=cv2.INTER_AREA if f<1 else cv2.INTER_CUBIC
    c=cv2.resize(s,(w,H),interpolation=it); A=np.clip(cv2.resize(al,(w,H),interpolation=it),0,1)
    if bl:
        pd=((0,16),(8,8)); c=np.pad(c,pd+((0,0),),mode='edge'); A=np.pad(A,pd); w+=16; H+=16
        c=cv2.GaussianBlur(c,(0,0),bl); A=cv2.GaussianBlur(A,(0,0),bl)
    # light haze so it sits at the distance of the room view
    c=c*.93+np.array([228,234,240])*.07
    x0=a+(n-round(76*f))//2-(0 if not onlyleft else -4)-(8 if bl else 0); y0=base+round(2*f)-round(152*f)
    for yy in range(H):
        for xx in range(w):
            X=x0+xx;Y=y0+yy
            if a<=X<b and Y<base+(30 if bl else 3): im[Y,X]=im[Y,X]*(1-A[yy,xx])+c[yy,xx]*A[yy,xx]
    if k[:2]=='16':
        e2=np.zeros(im.shape[:2],np.float32); e2[:,a:b]=1; e2=cv2.GaussianBlur(e2,(0,0),2)[...,None]; im=org*(1-e2)+im*e2
    im=np.clip(im,0,255).astype(np.uint8); cv2.imwrite(f'{O}/{k}.png',im)
    q=im[max(0,base-h-50):base+50,max(0,a-50):b+50]; z.append(cv2.resize(q,(int(q.shape[1]*650/q.shape[0]),650)))
cv2.imwrite(O+'/_zoom.jpg',np.hstack(z))
