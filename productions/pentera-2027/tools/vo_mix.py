# python3 -I vo_mix.py film.mp4 out.wav  vo.mp3@start@duck_dB ...   (adds VO lines, ducks the film under them)
import sys,subprocess,wave,numpy as np
R=48000
def load(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-vn","-ac","2","-ar",str(R),"-f","s16le","-"],capture_output=True,check=True).stdout,np.int16).reshape(-1,2)/32768
m=load(sys.argv[1]).copy()
for a in sys.argv[3:]:
    f,t,d=a.rsplit("@",2);v=load(f);v=v/np.abs(v).max()*.80;i=int(float(t)*R);n=min(len(v),len(m)-i)
    loud=np.where(np.abs(v[:n]).max(1)>.02)[0];lo,hi=i+loud[0],i+loud[-1]
    r=int(.12*R);x=np.arange(len(m));k=np.clip(np.minimum((x-(lo-r))/r,((hi+r)-x)/r),0,1)
    m*=(10**(float(d)*k/20))[:,None];m[i:i+n]+=v[:n];print(f.split("/")[-1],round(lo/R,2),round(hi/R,2))
m=np.clip(m,-.97,.97);w=wave.open(sys.argv[2],"wb");w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((m*32767).astype(np.int16).tobytes())
