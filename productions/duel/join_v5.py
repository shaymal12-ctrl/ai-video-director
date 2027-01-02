import subprocess,wave,numpy as np,cv2
sr=48000;W,H=720,1280
def fr(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,H,W,3)
def rd(f,ss=0,t=99):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(t),'-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
d=fr('draw_v1.mp4'); b2=fr('bul2x.mp4'); print(len(b2))
def level(im,cx,cy,ang,w):
    p=600; b=cv2.copyMakeBorder(im,p,p,p,p,cv2.BORDER_REFLECT_101); s=W/w
    M=cv2.getRotationMatrix2D((cx+p,cy+p),ang,s); M[0,2]+=W/2-cx-p; M[1,2]+=H/2-cy-p
    o=cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_LANCZOS4)
    g=cv2.GaussianBlur(o,(0,0),3); o=cv2.addWeighted(o,1.5,g,-.5,0)
    n=np.random.default_rng().normal(0,3,(H,W,1)); return np.clip(o+n,0,255).astype(np.uint8)
def grey(im):
    h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(np.float32); m=np.clip(1-abs(h[...,0]-103)/22,0,1); h[...,1]*=1-.72*np.clip(m*2,0,1); return cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
seq=[d[i] for i in range(3,12)]+[level(d[i],545,265,-32,330) for i in range(20,28)]+[d[i] for i in range(33,42)]+[level(d[i],180,300,22,330) for i in range(42,49)]+[grey(d[i]) for i in range(51,61)]+[grey(x) for x in b2[20:64]]+[grey(d[i]) for i in range(83,97)]
op=fr('base16.mp4')
h=fr('hit_v1.mp4'); e=fr('end_v1.mp4'); H0,H1=5,47; hat=e[H0:H1]; allf=list(op)+seq+list(hat)+[h[i] for i in range(54,66)]+[h[i] for i in range(66,97)]+[e[i] for i in range(53,87)]+[e[i] for i in range(87,117)]+[e[i] for i in range(117,145)]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','720x1280','-r','24','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p','-an','join_v.mp4'],stdin=subprocess.PIPE)
for f in allf: p.stdin.write(np.ascontiguousarray(f).tobytes())
p.stdin.close();p.wait()
T=len(op)/24; o=np.zeros(int(len(allf)/24*sr)); a=rd('base16.mp4')[:int(T*sr)]; o[:len(a)]+=a
def put(x,t,db=0,out=.05):
    x=x.copy();k=int(out*sr);x[-k:]*=np.linspace(1,0,k);n=int(t*sr);x=x[:len(o)-n];o[n:n+len(x)]+=x*10**(db/20)
def sfx(f,db,dur,th):
    x=rd(f);i=np.argmax(abs(x)>abs(x).max()*th);x=x[max(0,i-190):][:int(dur*sr)];return x/abs(x).max()*10**(db/20)
put(sfx('sfx/bell_opt1.wav',-5,1.2,.2),.80,0,.6)
put(sfx('sfx/shutA.mp3',-4,.45,.25),2.542)
put(sfx('sfx/hg1.mp3',-1.5,.45,.2),4.852)
S1=T+10/24; S2=T+26/24; B=T+33/24
g=sfx('sfx/shot.mp3',-1.5,1.4,.3)
put(rd('draw_v1.mp4',.125,.36),T,8)
put(g[:int((B-S1)*sr)],S1,0,.25); put(rd('draw_v1.mp4',.875,.6),S1,2,.2)
put(g[:int((B-S2+.1)*sr)],S2,-2,.15); put(rd('draw_v1.mp4',1.75,.37),S2,0,.1)
put(rd('slo1.wav',B-5.75,68/24),B,-2,.03)
E=T+len(seq)/24; F=E+len(hat)/24
put(rd('end_v1.mp4',H0/24,(H1-H0)/24),E,4,.15)
put(sfx('sfx/hat.mp3',-3,.5,.25),E+(25-H0)/24,0,.2)
put(rd('hit_v1.mp4',2.25,1.79),F,7,.15)
G=F+43/24; put(rd('end_v1.mp4',53/24,92/24),G,10,.4); print('E',E,'F',F,'G',G)
o[int(E*sr)-1200:int(E*sr)]*=np.linspace(1,.3,1200)
w=wave.open('join.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(np.tanh(o*1.0),-1,1)*.8*32767).astype(np.int16).tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','join_v.mp4','-i','join.wav','-c:v','libx264','-crf','23','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-ac','2','-af','volume=3.5dB,alimiter=limit=0.75:level=0','-movflags','+faststart','duel_v5.mp4'],check=True)
print(len(op),len(allf),T,S1,S2,B)
