# removes the fine mesh pattern from the forest in the window (team shot, 1080p): soft focus only on green/yellow/blue pixels inside the window
# usage: squirrel_trees.py in.mp4 out.mp4 first_frame x0,y0,x1,y1
import cv2,sys,numpy as np,subprocess as sp
f,o,k0=sys.argv[1],sys.argv[2],int(sys.argv[3]);x0,y0,x1,y1=map(int,sys.argv[4].split(','))
c=cv2.VideoCapture(f);n=0;M=None
p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-i',f,'-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt601,format=yuv420p','-colorspace','smpte170m','-c:v','libx264','-crf','9','-preset','fast','-c:a','copy',o],stdin=sp.PIPE)
while 1:
    ok,q=c.read()
    if not ok:break
    if n>=k0:
        r=q[y0:y1,x0:x1].astype(np.float32);b=cv2.GaussianBlur(q[y0:y1,x0:x1],(0,0),2)
        h=cv2.cvtColor(b,cv2.COLOR_BGR2HSV);m=((h[...,0]>24)&(h[...,0]<130)&(h[...,1]>25)).astype(np.uint8)
        m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((13,13)))
        J=np.zeros_like(m);J[250:,740:]=(b[250:,740:].max(2)<75);J=cv2.morphologyEx(J,cv2.MORPH_OPEN,np.ones((15,15)));m[cv2.dilate(J,np.ones((25,25)))>0]=0   # her dark jacket
        m[:4]=0;m[-4:]=0;m[:,:4]=0;m[:,-4:]=0;m=cv2.erode(m,np.ones((9,9)))
        w=cv2.GaussianBlur(m.astype(np.float32),(0,0),3);M=w if M is None else M*.7+w*.3
        # blur made only from forest pixels, so no hair or fur colour leaks in
        a=np.maximum(cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5),1e-3)[...,None];s=cv2.GaussianBlur(r*m[...,None],(0,0),1.5)/a
        v=(M*m)[...,None];q[y0:y1,x0:x1]=np.clip(r*(1-v)+s*v,0,255)
        if n==160:cv2.imwrite('/tmp/claude-0/s/511683449402/scratchpad/lbl/mask.png',(M*255).astype(np.uint8))
    p.stdin.write(q.tobytes());n+=1
p.stdin.close();p.wait()
