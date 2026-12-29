# smooth push-in, sub-pixel, rendered at 1920x1080 25 fps. usage: squirrel_push.py in.mp4 out.mp4 start frames zoom left top   (left, top = corner of the last framing, as a part of the width and height)
import cv2,sys,numpy as np,subprocess as sp
f,o=sys.argv[1:3];t0=float(sys.argv[3]);n=int(sys.argv[4]);Z,LX,TY=map(float,sys.argv[5:8])
c=cv2.VideoCapture(f);fps=c.get(5);F=[]
while 1:
    ok,x=c.read()
    if not ok:break
    F.append(x)
h,w=F[0].shape[:2];W,H=1920,1080
p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','25','-i','-','-ss',str(t0),'-i',f,'-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt601,format=yuv420p','-colorspace','smpte170m','-c:v','libx264','-crf','10','-c:a','aac','-b:a','256k','-t',str(n/25),o],stdin=sp.PIPE)
for k in range(n):
    u=k/(n-1);e=u+.18*(u-u**4)   # already moving on the cut, softens at the end
    z=Z**e;g=(1-1/z)/(1-1/Z);x0,y0=LX*w*g,TY*h*g;s=W/w*z
    M=np.float64([[s,0,-x0*s+(s-1)/2],[0,s,-y0*s+(s-1)/2]])
    p.stdin.write(cv2.warpAffine(F[min(int(round((t0+k/25)*fps)),len(F)-1)],M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).tobytes())
p.stdin.close();p.wait()
