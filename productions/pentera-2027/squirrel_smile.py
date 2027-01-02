# puts the approved smile (still edit of one frame) on Nadia's face in the still team shot; only the face inside the hair changes.
# usage: squirrel_smile.py in.mp4 smile.jpg out.mp4 from_second   (still = frame 150, crop x 811-971, y 90-250 in 1280x720)
import cv2,sys,numpy as np,subprocess as sp
f,j,o,t0=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4])
c=cv2.VideoCapture(f);fps=c.get(5);F=[]
while 1:
    ok,q=c.read()
    if not ok:break
    F.append(q)
H,W=F[0].shape[:2];K=W/1280;x0,y0,n=int(811*K),int(90*K),int(160*K)
R=F[150][y0:y0+n,x0:x0+n];s=cv2.resize(cv2.imread(j),(n,n),interpolation=cv2.INTER_AREA)
g=lambda a:cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
# align the still to the frame by everything except the face
m=np.full((n,n),255,'uint8');cv2.ellipse(m,(int(80*K),int(77*K)),(int(20*K),int(27*K)),0,0,360,0,-1)
M=np.eye(2,3,dtype='f4');cc,M=cv2.findTransformECC(g(R),g(s),M,cv2.MOTION_AFFINE,(3,200,1e-7),m,5);print('align',round(cc,3),np.round(M,3).tolist())
s=cv2.warpAffine(s,M,(n,n),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE).astype('f4')
a=np.zeros((n,n),'f4');cv2.ellipse(a,(int(80*K),int(77*K)),(int(17.5*K),int(27*K)),0,0,360,1,-1);a=cv2.GaussianBlur(a,(0,0),2.2*K)[...,None]
# colour: same mean as the frame on the forehead and neck ring
ring=(a[...,0]>.15)&(a[...,0]<.85);d=(R[ring].astype('f4')-s[ring]).mean(0);print('colour shift',np.round(d,1));s=np.clip(s+d,0,255)
D=(s-cv2.GaussianBlur(R,(0,0),.01).astype('f4'))
p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-i',f,'-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt601,format=yuv420p','-colorspace','smpte170m','-c:v','libx264','-crf','10','-c:a','copy',o],stdin=sp.PIPE)
hb=m.copy();dr=[]
for i,q in enumerate(F):
    if i/fps>=t0:
        C=q[y0:y0+n,x0:x0+n];u=np.eye(2,3,dtype='f4')
        try:_,u=cv2.findTransformECC(g(C),g(R),u,cv2.MOTION_EUCLIDEAN,(3,60,1e-5),m,3)   # follow her tiny sway
        except cv2.error:pass
        dr.append((round(float(u[0,2]),2),round(float(u[1,2]),2)))
        fl=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP
        S=cv2.warpAffine(s,u,(n,n),flags=fl,borderMode=cv2.BORDER_REPLICATE);A=cv2.warpAffine(a,u,(n,n),flags=fl)[...,None]
        q=q.copy();q[y0:y0+n,x0:x0+n]=np.clip(C*(1-A)+S*A,0,255)
    p.stdin.write(q.tobytes())
p.stdin.close();p.wait();print('sway',dr[::8])
