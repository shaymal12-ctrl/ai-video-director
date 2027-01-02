# 1080p upscale of only the used parts. "pack" joins them into one file; "unpack" puts the upscaled frames back at their old times (clips *_up.mp4, old sound)
import cv2,sys,subprocess as sp
R=[('A_door',0,6.1),('G_key',0,2.9),('G_txt',3.8,5.2),('G_smile',5.4,7.95),('B_txt',.1,1.45),('B_txt',2.7,4.08),('D1_door',0,2.9),('C_fin',.05,1.2),('C_fin',4.4,6.0),('D_txt',3.85,6.2),('D_txt',6.55,9.05),('H_cv',1.5,3.8)]
def rd(f):
    c=cv2.VideoCapture(f);F=[]
    while 1:
        ok,q=c.read()
        if not ok:return F
        F.append(q)
def wr(o,F,snd=None):
    h,w=F[0].shape[:2];a=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','24','-i','-']+(['-i',snd,'-map','0:v','-map','1:a','-c:a','copy'] if snd else [])
    p=sp.Popen(a+['-vf','scale=out_color_matrix=bt601,format=yuv420p','-colorspace','smpte170m','-c:v','libx264','-crf','9','-preset','fast',o],stdin=sp.PIPE)
    for q in F:p.stdin.write(q.tobytes())
    p.stdin.close();p.wait()
C={n:rd(n+'.mp4') for n in dict.fromkeys(r[0] for r in R)}
I=[(n,k) for n,a,b in R for k in range(int(round(a*24)),min(int(round(b*24)),len(C[n])))]
if sys.argv[1]=='pack':
    wr('pack.mp4',[C[n][k] for n,k in I]);print(len(I),'frames',len(I)/24,'s')
else:
    U=rd(sys.argv[2]);print(len(U),len(I),U[0].shape)
    for n in C:
        F=[cv2.resize(q,(1920,1080),interpolation=cv2.INTER_LANCZOS4) for q in C[n]]
        for i,(m,k) in enumerate(I):
            if m==n and i<len(U):F[k]=cv2.resize(U[i],(1920,1080),interpolation=cv2.INTER_AREA) if U[i].shape[1]!=1920 else U[i]
        wr(n+'_up.mp4',F,n+'.mp4')
