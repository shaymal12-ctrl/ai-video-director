import subprocess,wave,numpy as np
sr=48000;B=6.5417;L=68/24;A=5.75;E=B+L+.35
def rd(f,af=None,ss=0,t=99):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(t),'-i',f]+(['-af',af] if af else [])+['-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
full=rd('duel_v4.mp4'); n0=int(A*sr); base=full[n0:int(E*sr)].copy(); b0=int((B-A)*sr); b1=int((B+L-A)*sr)
k=int(.12*sr); clean=base.copy(); clean[b0:b1]=0; clean[b0-k:b0]*=np.linspace(1,.2,k)
def put(o,x,t,db):
    n=b0+int(t*sr)
    if n<0: x=x[-n:];n=0
    x=x[:b1-n]; o[n:n+len(x)]+=x/abs(x).max()*10**(db/20)
def cut(o):
    j=int(.03*sr); o[b1-j:b1]*=np.linspace(1,0,j)
w=rd('sfx/whis.mp3','atempo=0.5'); w=w*np.interp(np.arange(len(w)),[0,.3*sr,2.5*sr,2.9*sr],[0,1,1,0])
h=rd('sfx/heart.mp3','volume=12dB,alimiter=limit=0.6:level=0,highpass=f=50,lowpass=f=420',.04,.6)
bell='sfx/bell_opt1.wav'
low=rd(bell,'asetrate=44100*0.42,aresample=48000,lowpass=f=1500')
rev=low[:int(1.25*sr)][::-1].copy()
c=rd('sfx/cello.mp3','atempo=0.5'); c=c*np.interp(np.arange(len(c)),[0,.4*sr,2.8*sr],[.4,.7,1])
air=rd('sfx/wind.mp3','lowpass=f=300',1.5,2.9)
b=rd('sfx/b1.mp3','asetrate=44100*0.8,aresample=48000,atempo=0.92'); q=rd('sfx/b3.mp3','atempo=0.85'); q=q/abs(q).max(); q=np.tanh(q*3)
gt=rd('sfx/b2.mp3'); g2=rd('sfx/b2.mp3','asetrate=44100*0.749,aresample=48000')
pk=lambda x:np.argmax(np.convolve(abs(x),np.ones(4800),'same'))/sr
X=1.3
o1=clean.copy(); put(o1,b,X-pk(b),-2); put(o1,q,X-pk(q),-20); put(o1,air,0,-20)
o2=clean.copy(); put(o2,gt,.02,-7); put(o2,g2,X-.05,-3); put(o2,b,X-pk(b),-14); put(o2,air,0,-22)
o3=clean.copy(); put(o3,q,X-pk(q),-5); put(o3,b,X-pk(b),-9); put(o3,air,0,-22)
for i,o in enumerate((o1,o2,o3),1):
    cut(o); o=np.clip(o,-.85,.85)
    f=wave.open(f'slo{i}.wav','wb');f.setnchannels(1);f.setsampwidth(2);f.setframerate(sr);f.writeframes((o*32767).astype(np.int16).tobytes());f.close()
    j=int(.2*sr); print(i,[int(20*np.log10(np.sqrt(np.mean(o[b0+q*j:b0+q*j+j]**2))+1e-6)) for q in range(14)])
