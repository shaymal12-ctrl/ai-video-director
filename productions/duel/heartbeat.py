import subprocess,wave,numpy as np
sr=48000
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','0.04','-t','0.6','-i','sfx/heart.mp3','-filter_complex','[0:a]aresample=48000,pan=mono|c0=.5*c0+.5*c1,asplit=2[a][b];[b]volume=12dB,alimiter=limit=0.5:level=0,highpass=f=110,lowpass=f=420[c];[a][c]amix=inputs=2:normalize=0','-ar','48000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
a/=abs(a).max(); fd=int(.12*sr); a[-fd:]*=np.linspace(1,0,fd)
T=[.90,1.50,2.07,2.61,3.12,3.60,4.05,4.47,4.86]; o=np.zeros(int(5.63*sr))
for i,t in enumerate(T):
    n=int(t*sr); m=min(len(a),int(.42*sr)) if i==len(T)-1 else len(a); x=a[:m].copy(); x[-600:]*=np.linspace(1,0,600); o[n:n+m]+=x*10**((-9+8*i/8)/20)*.75
w=wave.open('sfx/heartbed.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(o,-1,1)*32767).astype(np.int16).tobytes())
