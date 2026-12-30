# last shot (28 source frames) in one pass: normal speed through the tear, then one smooth ease into slow motion -> pic_v10.mp4
import subprocess,numpy as np,sys
S=sys.argv[1]; X=8; A0=394  # poster shot starts at film frame 394
def fr(f,vf='null'):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',vf,'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,1280,720,3)
allf=fr('join_v.mp4'); n=len(allf); src=allf[A0:]; m=len(src); print(n,m)
subprocess.run(['ffmpeg','-v','error','-y','-i','join_v.mp4','-vf',f"select='gte(n,{A0+12})',setpts=N/24/TB,minterpolate=fps={24*X}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none",'-c:v','libx264','-crf','10','-preset','ultrafast',f'{S}/slow.mp4'],check=True)
sl=fr(f'{S}/slow.mp4'); print('slow',len(sl))
out=[src[i] for i in range(13)]; p=12.; v=1.; top=12+(len(sl)-1)/X
while True:
    u=np.clip((p-12)/5.5,0,1); v=1-(1-.125)*(u*u*(3-2*u)); p+=v
    if p>min(top,m-1): break
    out.append(sl[int(round((p-12)*X))])
print('last shot',len(out),'film',A0+len(out),(A0+len(out))/24)
q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','720x1280','-r','24','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p','pic_v10.mp4'],stdin=subprocess.PIPE)
for f in list(allf[:A0])+out: q.stdin.write(np.ascontiguousarray(f).tobytes())
q.stdin.close(); q.wait()
