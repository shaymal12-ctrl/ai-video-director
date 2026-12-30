# one continuous song under the whole film, volume riding up and down
import subprocess,wave,numpy as np,sys
sr=48000
def rd(f,ss=0): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
D=float(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0','pic_v9.mp4'],capture_output=True,text=True).stdout)
END=23.4; a=rd('duel_v7.mp4'); rms=lambda x:np.sqrt(np.mean(x**2))
env=lambda n,p:np.interp(np.arange(n)/sr,[q[0] for q in p],[q[1] for q in p])[:,None]
V={'1':(.80,0.,20.55,34.55),'2':(0.,1.2,22.85,33.5)}   # film start, song start, end of "alone", last chord
k=sys.argv[1]; fs,ss,al,ch=V[k]
RIDE=[(0,.30),(.7,.34),(1.4,.5),(4.6,.62),(5.35,.66),(5.55,.34),(6.45,.34),(6.7,.62),(7.5,.62),(7.8,.52),(8.3,.6),(10.9,.62),(11.05,.42),(11.4,.66),(11.95,.5),(12.5,.72),(13.7,.8),(16.4,.86),(17,1),(END,1)]
full=rd(f'mus/suno{k}.mp3'); g=.15/rms(full[:int(27*sr)]); m=np.zeros((int(END*sr),2))
y=full[int(ss*sr):int((al+.03)*sr)]*g; L=len(y)/sr; y=y*env(len(y),[(0,0),(.08,1),(L-.07,1),(L,0)]); n=int(fs*sr); m[n:n+len(y)]+=y
n2=n+len(y)-int(.07*sr); z=full[int(ch*sr):]*g; z=z[:len(m)-n2]; L=len(z)/sr; z=z*env(len(z),[(0,0),(.03,.9),(L-1.2,.7),(L,0)]); m[n2:n2+len(z)]+=z
o=m*env(len(m),RIDE); o[:len(a)]+=a*env(len(a),[(0,1),(12.5,1),(13.5,.8),(len(a)/sr-.4,.8),(len(a)/sr,0)])
print(k,'pic',D,'chord at',round(n2/sr,2))
w=wave.open(f'mus/mixf{k}.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.tanh(o)*.85*32767).astype(np.int16).tobytes());w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','pic_v9.mp4','-i',f'mus/mixf{k}.wav','-map','0:v','-map','1:a','-vf',f'tpad=stop_mode=clone:stop_duration={END-D},fade=t=out:st={D-.6}:d=1.9','-c:v','libx264','-crf','25','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-af','volume=2.3dB,alimiter=limit=0.76:level=0','-movflags','+faststart',f'duel_v9_song{k}.mp4'],check=True)
