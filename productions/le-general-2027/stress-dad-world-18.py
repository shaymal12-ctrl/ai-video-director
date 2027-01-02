import sys,numpy as np,pyworld as pw,parselmouth as pm
W=sys.argv[1]
s=pm.Sound(W+'/d4.wav');sr=48000;v=s.values[0].astype(float)
f0,t=pw.harvest(v,sr,75,250);sp=pw.cheaptrick(v,f0,t,sr);ap=pw.d4c(v,f0,t,sr)
# pitch only (P), pitch + longer TI with no shortening except the silent closure (Q), (R) flatter end
V={'P':([1.02,1.09,1.25,1.34,1.43,1.50],[165,158,135,122,118,116],[(1.02,1.09,1.0)],[(1.02,1.09,5),(1.30,1.51,-4)]),
'Q':([1.02,1.09,1.25,1.34,1.43,1.50],[168,158,132,120,116,115],[(1.02,1.09,1.6),(1.165,1.235,.55)],[(1.02,1.09,5),(1.30,1.51,-4)]),
'R':([1.02,1.09,1.25,1.34,1.43,1.50],[160,152,138,130,122,118],[(1.02,1.09,1.35),(1.165,1.235,.75)],[(1.02,1.09,4),(1.30,1.51,-2)])}
for n,(tx,fx,du,ga) in V.items():
    m=(t>=1.0)&(t<=1.515);f=f0.copy();k=m&(f>0);f[k]=np.interp(t[k],tx,fx)
    rate=np.ones_like(t)
    for a,b,l in du:rate[(t>=a)&(t<b)]=l
    T=np.concatenate([[0],np.cumsum(rate)[:-1]])*.005;N=int(T[-1]/.005)
    src=np.interp(np.arange(N)*.005,T,np.arange(len(t)));j=np.clip(np.round(src).astype(int),0,len(t)-1)
    y=pw.synthesize(f[j],sp[j],ap[j],sr,5.0)
    g=np.zeros(len(y));to=np.interp(np.arange(len(y))/sr,T,t)
    for a,b,d in ga:g[(to>=a)&(to<b)]=d
    h=np.hanning(int(.03*sr));y*=10**(np.convolve(g,h/h.sum(),'same')/20)
    # splice only the word: 0.95 .. d-closure after "ad" (1.535), rest is the untouched recording
    a=int(.95*sr);zi=int(1.535*sr);zo=int(np.interp(1.535,t,T)*sr);x=int(.015*sr);r=np.linspace(0,1,x)
    seg=y[a:zo].copy();out=np.concatenate([v[:a],seg,v[zi:]]);
    out[a:a+x]=v[a:a+x]*(1-r)+seg[:x]*r
    e=len(v[:a])+len(seg);out[e-x:e]=seg[-x:]*(1-r)+v[zi-x:zi]*r
    out*=min(1,.95/abs(out).max());pm.Sound(out,sr).save(f'{W}/w{n}.wav','WAV');print(n,'added ms',round((len(out)-len(v))/48))
