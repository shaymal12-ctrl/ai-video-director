# the Suno song on the film: enters on the hole in the hat, "price on my head" on the poster, ends on the song's own last chord
import subprocess,wave,numpy as np
sr=48000
def rd(f,ss=0,t=99): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(t),'-i',f,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
D=float(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0','pic_v8.mp4'],capture_output=True,text=True).stdout)
END=20.6; a=rd('duel_v7.mp4'); S1=5.5833; HIT=11.04
rms=lambda x:np.sqrt(np.mean(x**2)); env=lambda n,p:np.interp(np.arange(n)/sr,[q[0] for q in p],[q[1] for q in p])[:,None]
for k,(price,head) in {'1':(10.7,13.10),'2':(13.0,15.30)}.items():
    f=f'mus/suno{k}.mp3'; full=rd(f)
    o=np.zeros((int(END*sr),2)); o[:len(a)]+=a*env(len(a),[(0,1),(HIT+.5,1),(HIT+1,.8),(len(a)/sr-.4,.8),(len(a)/sr,0)])
    x=rd('mus/tA2.mp3',.6)[:int((S1-1.75)*sr)]; x*=.055/rms(x); L=len(x)/sr; x*=env(len(x),[(0,0),(.9,.7),(L-.05,1.25),(L,0)]); n=int(1.75*sr); o[n:n+len(x)]+=x
    st=price-(16.55-HIT); y=full[int(st*sr):int((head+.04)*sr)].copy(); g=.13/rms(y); y*=g; L=len(y)/sr; y*=env(len(y),[(0,0),(.12,1),(L-.07,1),(L,0)]); n=int(HIT*sr); o[n:n+len(y)]+=y
    m=full.mean(1); h=int(.05*sr); e=np.array([rms(m[i:i+h]) for i in range(0,len(m)-h,h)]); d=np.diff(np.log(e+1e-4)); lo=int(33/.05); c=[i for i in range(lo,int(37.6/.05)) if e[i+1:i+4].mean()>.6*e[lo:].max()]; j=max(c,key=lambda i:d[i]+.02*(i-lo)/10); t0=j*.05
    z=full[int(t0*sr):].copy()*g; z=z[:len(o)-n-len(y)+int(.07*sr)]; L=len(z)/sr; z*=env(len(z),[(0,0),(.03,.9),(L-1.0,.7),(L,0)]); n2=n+len(y)-int(.07*sr); o[n2:n2+len(z)]+=z
    print(k,'song from',round(st,2),'last chord from',round(t0,2),'at',round(n2/sr,2))
    w=wave.open('mus/mixs.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.tanh(o)*.85*32767).astype(np.int16).tobytes());w.close()
    subprocess.run(['ffmpeg','-v','error','-y','-i','pic_v8.mp4','-i','mus/mixs.wav','-map','0:v','-map','1:a','-vf',f'tpad=stop_mode=clone:stop_duration={END-D},fade=t=out:st={D-.3}:d=1.3','-c:v','libx264','-crf','25','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-af','volume=2.3dB,alimiter=limit=0.76:level=0','-movflags','+faststart',f'duel_v8_song{k}.mp4'],check=True)
