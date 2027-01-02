# usage: music_mix.py film.mp4 S1(first shot) F(bullet hits the young man) ; makes film_A/B/C with 1.6 s fade out tail
import sys,subprocess,wave,numpy as np
film,S1,F=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); sr=48000
def rd(f,ss=0):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
D=float(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',film],capture_output=True,text=True).stdout)
TAIL=1.6; a=rd(film)
def rms(x): return np.sqrt(np.mean(x**2))
def env(n,p): return np.interp(np.arange(n)/sr,[q[0] for q in p],[q[1] for q in p])[:,None]
V={'A':('tA2',.6,'eA',0),'B':('tB2',5.5,'eB',0),'C':('tC2',1.4,'eC',0)}
for k,(t,ts,e,es) in V.items():
    if len(sys.argv)>4 and k not in sys.argv[4]: continue
    o=np.zeros((int((D+TAIL)*sr),2)); o[:min(len(a),len(o))]+=a[:len(o)]
    m0=1.75; L=S1-m0
    x=rd(f'mus/{t}.mp3',ts)[:int(L*sr)]; x*=.055/rms(x); x*=env(len(x),[(0,0),(.9,.7),(L-.05,1.25),(L,0)]); n=int(m0*sr); o[n:n+len(x)]+=x
    y=rd(f'mus/{e}.mp3',es)[:len(o)-int(F*sr)]; y*=.115/rms(y[:int(6*sr)]); l=len(y)/sr; y*=env(len(y),[(0,1),(l-1.8,1),(l,0)]); n=int(F*sr); o[n:n+len(y)]+=y
    w=wave.open('mus/mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.tanh(o)*.85*32767).astype(np.int16).tobytes());w.close()
    out=film.replace('.mp4',f'_{k}.mp4')
    subprocess.run(['ffmpeg','-v','error','-y','-i',film,'-i','mus/mix.wav','-map','0:v','-map','1:a','-vf',f'tpad=stop_mode=clone:stop_duration={TAIL},fade=t=out:st={D-.15}:d=1.1','-c:v','libx264','-crf','25','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-af','volume=2.3dB,alimiter=limit=0.76:level=0','-shortest','-movflags','+faststart',out],check=True)
    print(out)
