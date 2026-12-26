import subprocess, sys, wave, numpy as np
src,out=sys.argv[1:3]; R=48000
def load(af=None):
    c=["ffmpeg","-v","error","-i",src,"-vn","-ac","2","-ar",str(R)]
    if af: c+=["-af",af]
    raw=subprocess.run(c+["-f","s16le","-"],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.int16).reshape(-1,2).astype(float)/32768
o=load(); v=load("highpass=f=220,highpass=f=220")
def seg(x,a,b,fi=.02,fo=.03):
    s=x[int(a*R):int(b*R)].copy(); i,f=int(fi*R),int(fo*R)
    s[:i]*=np.linspace(0,1,i)[:,None]; s[-f:]*=np.linspace(1,0,f)[:,None]; return s
A,B,C,D=[float(z) for z in sys.argv[3:7]]
mix=np.zeros((int(round((A+B+C+D)*R)),2))
def put(s,t,g=1.):
    i=int(t*R); n=min(len(s),len(mix)-i); mix[i:i+n]+=s[:n]*g
def word(a,b,peak): 
    s=seg(v,a,b,.015,.05); return s*peak/np.abs(s).max()
# order: hoop A, glass B, car C, Rita D
t=0
for k in (0,.2,.4): put(seg(o,1.84,2.09,.05,.05),t+k)
put(seg(o,1.44,2.10,.05,.05),t+.44,.95)
put(seg(o,1.84,2.09,.05,.05),t+1.05)
put(word(.89,1.46,.72),t+.05)          # Login on the fire hoop
t=A; put(seg(o,0,.80,.001,.08),t,.62); put(word(2.12,2.68,.72),t+.06)   # Payment on the glass
t=A+B; put(seg(o,2.72,3.74,.02,.03),t,.75); put(word(3.72,4.52,.72),t+.03)   # Permissions on the car
# Rita
t=A+B+C; put(seg(o,4.50,5.70,.05,.15),t,1.6); put(seg(o,4.75,6.04,.15,.05),t+1.05,1.6)
mix=np.clip(mix,-.97,.97)
w=wave.open(out,"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((mix*32767).astype(np.int16).tobytes())
print("peak",np.abs(mix).max(),"len",len(mix)/R)
