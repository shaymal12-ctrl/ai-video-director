"""Swap the spoken 14, 17 and 18 in the finished cut. The old word is subtracted from the mix (same source, same filters, found by correlation), then the new one is added at the same place.
args: work_dir video_dir film_in film_out"""
import subprocess as sp,numpy as np,wave,sys
W,D,F,OUT=sys.argv[1:5];SR=48000
def ff(*a):sp.run(['ffmpeg','-nostdin','-v','error','-y',*a],check=True)
def rd(f):
    w=wave.open(f);x=np.frombuffer(w.readframes(-1),np.int16).astype(float)/32768;return x.reshape(-1,w.getnchannels())
def st(f,af='anull'):
    ff('-i',f,'-vn','-af',af+',aresample=48000,aformat=sample_fmts=s16:channel_layouts=stereo',W+'/_t.wav');return rd(W+'/_t.wav')
def find(film,o,t):
    a=int((t-.3)*SR);z=film[a:a+len(o)+SR].mean(1);m=o.mean(1);n=len(z)+len(m)
    c=np.fft.irfft(np.fft.rfft(z,n)*np.conj(np.fft.rfft(m,n)),n)[:len(z)-len(m)];k=np.abs(c).argmax();return a+k,c[k]/(m@m)
act=lambda x:np.sqrt((x[np.abs(x)>.15*np.abs(x).max()]**2).mean())
P='highpass=f=180,lowpass=f=1300,lowpass=f=1800,aecho=0.9:0.5:45|90:0.25|0.12,volume=1.5'
# the new words are a little clearer under water than the old ones, so that the stress is heard
P2='highpass=f=180,lowpass=f=2600,treble=g=-4:f=1800,aecho=0.9:0.5:45|90:0.2|0.1'
ff('-i',F,'-vn','-ar','48000','-ac','2',W+'/fa.wav');fa=rd(W+'/fa.wav')
for n,src,s,e,at in ((14,W+'/c2.wav',8.42,9.44,15.716),(17,W+'/c3p.wav',4.16,4.92,18.474)):
    s-=.05;L=e-s+.1
    o=st(src,f'atrim={s}:{s+L},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={L-.07}:d=0.07,{P}');k,g=find(fa,o,at)
    x=st(f'{W}/st/{n}n.wav',P2);fa[k:k+len(o)]-=g*o;x*=1.45*g*act(o)/act(x);fa[k:k+len(x)]+=x;print(n,round(k/SR,3),round(g,3))
o=st(D+'/s09b_eighteen.mp4');a,b=int(21.625*SR),int(23.125*SR)
# 18: the old clip's own sound is found by its word, removed inside the shot, and the new clip's sound takes its place
w=o[int(.95*SR):int(1.9*SR)];k,g=find(fa,w,21.95);off=k-int(.95*SR);print(18,'old clip starts',round(off/SR,3),'gain',round(g,3))
i=np.arange(a,b);old=o[np.clip(i-off,0,len(o)-1)];r0=np.sqrt((fa[a:b]**2).mean());fa[a:b]-=g*old;print('rms before/after',r0,np.sqrt((fa[a:b]**2).mean()))
S=.72;c=st(D+'/s09c_eighteen.mp4').copy();x=st(W+'/st/18n.wav');k0=int(.94*SR);h=int(.03*SR)
amb=c[int(2.0*SR):int(2.9*SR)];x=x*act(c[k0:k0+SR])/act(x)
e=k0+len(x);ramp=np.linspace(0,1,h)[:,None];y=c.copy();seg=x.copy();seg[:h]=seg[:h]*ramp+c[k0:k0+h]*(1-ramp);seg[-h:]=seg[-h:]*ramp[::-1]+c[e-h:e]*(1-ramp[::-1]);y[k0:e]=seg
y=y[int(S*SR):int(S*SR)+(b-a)];y=y*g*act(w)/act(x);f=int(.02*SR);y[:f]*=np.linspace(0,1,f)[:,None];y[-f:]*=np.linspace(1,0,f)[:,None];fa[a:b]+=y
fa=np.clip(fa,-.97,.97);q=wave.open(W+'/fn.wav','wb');q.setnchannels(2);q.setsampwidth(2);q.setframerate(SR);q.writeframes((fa*32767).astype(np.int16).tobytes());q.close()
ff('-i',F,'-ss',str(S),'-i',D+'/s09c_eighteen.mp4','-i',W+'/fn.wav','-filter_complex',"[0:v]split[a][b];[a]trim=end_frame=519,setpts=PTS-STARTPTS[a1];[b]trim=start_frame=555,setpts=PTS-STARTPTS[b1];[1:v]fps=24,trim=end_frame=36,setpts=PTS-STARTPTS,scale=720:1280:force_original_aspect_ratio=increase:flags=lanczos,crop=720:1280,setsar=1,format=yuv420p[m];[a1][m][b1]concat=n=3:v=1:a=0[v]",'-map','[v]','-map','2:a','-c:v','libx264','-crf','16','-preset','fast','-c:a','aac','-b:a','256k','-movflags','+faststart',OUT)
