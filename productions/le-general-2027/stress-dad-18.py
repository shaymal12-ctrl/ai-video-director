"""Move the stress of the dad's "tisperi" to the first syllable (PSOLA). args: in.wav out.wav variant(A,B,C) ; segments: (start, end, pitch x, length x, gain dB)"""
import sys,numpy as np,parselmouth as pm
from parselmouth.praat import call
V={"A":[(1.025,1.09,1.40,1.8,6),(1.09,1.165,1,1,0),(1.165,1.25,1,.8,0),(1.25,1.31,.92,1,-1),(1.31,1.43,.80,.8,-4),(1.43,1.51,.84,1.05,-1)],
"B":[(1.025,1.09,1.35,1.6,5),(1.09,1.25,1,1,0),(1.25,1.31,.95,1,0),(1.31,1.42,.82,.9,-3),(1.42,1.51,.90,1.1,0)],
"C":[(1.025,1.09,1.45,1.9,6),(1.09,1.25,1,.9,0),(1.25,1.31,.90,1,0),(1.31,1.42,.72,.75,-3),(1.42,1.51,.92,1.15,1)]}
S=V[sys.argv[3]]
A,B=.95,1.55
s=pm.Sound(sys.argv[1]);sr=int(s.sampling_frequency);v=s.values[0].copy();t=s.xs()
g=np.zeros_like(t)
for a,b,_,_,d in S:g[(t>=a)&(t<b)]=d
k=np.hanning(int(.02*sr));g=np.convolve(g,k/k.sum(),'same');w=v*10**(g/20)
c=pm.Sound(w[int(A*sr):int(B*sr)],sr);S=[(a-A,b-A,*r) for a,b,*r in S]
m=call(c,'To Manipulation',.005,75,250);pt=call(m,'Extract pitch tier');q=call('Create PitchTier','p',0,c.duration)
for i in range(1,call(pt,'Get number of points')+1):
    x=call(pt,'Get time from index',i);f=call(pt,'Get value at index',i)
    call(q,'Add point',x,f*np.interp(x,[p for a,b,*_ in S for p in(a+.008,b-.008)],[z for _,_,z,*_ in S for _ in(0,1)]))
call([q,m],'Replace pitch tier')
d=call('Create DurationTier','d',0,c.duration)
for a,b,_,l,_ in S:call(d,'Add point',a+.002,l);call(d,'Add point',b-.002,l)
call([d,m],'Replace duration tier')
r=call(m,'Get resynthesis (overlap-add)').values[0]
# fit: the length change is taken from the quiet beat before the word
n=int(.012*sr);x=np.linspace(0,1,n);z=int(B*sr);st=z-len(r)
o=v.copy();h=r.copy()
h[:n]=h[:n]*x+v[st:st+n]*(1-x);h[-n:]=h[-n:]*(1-x)+v[z-n:z]*x
o[st:z]=h
if st>int(A*sr):pass
o*=min(1,.95/abs(o).max());pm.Sound(o,sr).save(sys.argv[2],'WAV');print('shift ms',round((c.duration-len(r)/sr)*1000))
