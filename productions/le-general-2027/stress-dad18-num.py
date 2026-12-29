"""Dad's "ad SHMO-ne esre": stress on SHMO (WORLD vocoder, nothing is shortened). args: in.wav out_prefix"""
import sys,numpy as np,pyworld as pw,parselmouth as pm
s=pm.Sound(sys.argv[1]);sr=48000;v=s.values[0].astype(float)
f0,t=pw.harvest(v,sr,75,250);sp=pw.cheaptrick(v,f0,t,sr);ap=pw.d4c(v,f0,t,sr)
# in the recording: ad 1.42-1.50, sh 1.54-1.61, m 1.62-1.69, o 1.70-1.77, n 1.77-1.82, e 1.82-1.94
X=[1.42,1.50,1.62,1.70,1.76,1.82,1.94]
V={'A':([128,122,138,148,142,112,102],1.6,3,-2),'B':([126,120,145,162,152,110,100],2.0,4,-3)}
for n,(F,L,up,dn) in V.items():
    f=f0.copy();k=(t>=1.41)&(t<=1.95)&(f>0);f[k]=np.interp(t[k],X,F)
    r=np.ones_like(t);r[(t>=1.70)&(t<1.77)]=L;r[(t>=1.62)&(t<1.70)]=1.2
    T=np.concatenate([[0],np.cumsum(r)[:-1]])*.005;N=int(T[-1]/.005)
    j=np.clip(np.round(np.interp(np.arange(N)*.005,T,np.arange(len(t)))).astype(int),0,len(t)-1)
    y=pw.synthesize(f[j],sp[j],ap[j],sr,5.0);to=np.interp(np.arange(len(y))/sr,T,t)
    g=np.zeros(len(y));g[(to>=1.62)&(to<1.78)]=up;g[(to>=1.80)&(to<1.95)]=dn;g[(to<1.51)]=-3
    h=np.hanning(int(.03*sr));y*=10**(np.convolve(g,h/h.sum(),'same')/20)
    a=int(1.40*sr);zi=int(1.985*sr);zo=int(np.interp(1.985,t,T)*sr);x=int(.012*sr);w=np.linspace(0,1,x)
    seg=y[a:zo].copy();seg[:x]=v[a:a+x]*(1-w)+seg[:x]*w;seg[-x:]=seg[-x:]*(1-w)+v[zi-x:zi]*w
    o=np.concatenate([v[:a],seg,v[zi:]]);o*=min(1,.95/abs(o).max());pm.Sound(o,sr).save(sys.argv[2]+n+'.wav','WAV');print(n,'added ms',round((len(o)-len(v))/48))
