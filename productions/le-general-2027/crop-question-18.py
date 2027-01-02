"""Hide the stray elbow/cloth on the right edge of the girl's shot with a crop that opens slowly. args: in out"""
import sys,cv2,subprocess as sp
i,o=sys.argv[1:3];S=10
c=cv2.VideoCapture(i);W,H=720,1280
p=sp.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-ss',str(S/24),'-i',i,'-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt601:out_range=tv','-c:v','libx264','-crf','12','-pix_fmt','yuv420p','-colorspace','smpte170m','-c:a','aac','-b:a','192k','-shortest',o],stdin=sp.PIPE)
n=0
while True:
    ok,f=c.read()
    if not ok:break
    if n>=S:
        h,w=f.shape[:2];t=n/95;r=.82+.18*t*t*(3-2*t)
        cw,ch=w*r,h*r;y=(h-ch)*.2
        M=cv2.getAffineTransform(__import__('numpy').float32([[0,y],[cw,y],[0,y+ch]]),__import__('numpy').float32([[0,0],[W,0],[0,H]]))
        p.stdin.write(cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).tobytes())
    n+=1
p.stdin.close();p.wait()
