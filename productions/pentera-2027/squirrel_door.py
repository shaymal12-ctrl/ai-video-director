# a real double door has one handle: removes the handle and latch of the right leaf (locked camera).
# usage: squirrel_door.py in.mp4 out.mp4 t0 't1' 'x0,y0,x1,y1' ...   each box is filled, frame by frame, with the wood right above and below it
import cv2,sys,numpy as np,subprocess as sp
f,o,t0,t1=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]);B=[tuple(map(int,b.split(','))) for b in sys.argv[5:]]
c=cv2.VideoCapture(f);fps=c.get(5);W,H=int(c.get(3)),int(c.get(4))
p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-i',f,'-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt601,format=yuv420p','-colorspace','smpte170m','-c:v','libx264','-crf','12','-c:a','copy',o],stdin=sp.PIPE)
i=0
while 1:
    ok,x=c.read()
    if not ok:break
    if t0<=i/fps<=t1:
        for x0,y0,x1,y1 in B:
            s=x.astype(np.float32);n=y1-y0;k=np.arange(n)
            def tri(a,m):a=a%(2*m);return np.where(a<m,a,2*m-1-a)
            up=min(n,y0,60);dn=min(n,H-y1)
            u=s[y0-1-tri(k,up)][:,x0:x1];d=s[y1+tri(n-1-k,dn)][:,x0:x1] if dn>2 else u
            w=((k+.5)/n)[:,None,None] if dn>2 else 0
            r=u*(1-w)+d*w;m=np.ones((n,x1-x0,1),np.float32);e=min(4,(x1-x0)//4)
            for j in range(e):
                v=(j+1)/(e+1)
                if x0>0:m[:,j]=v
                if x1<W:m[:,-1-j]=v
            x[y0:y1,x0:x1]=np.clip(r*m+s[y0:y1,x0:x1]*(1-m),0,255)
    p.stdin.write(x.tobytes());i+=1
p.stdin.close();p.wait()
