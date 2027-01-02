"""Move the stress of a spoken number: 14 AR-ba, 17 SHVA, 18 SHMO-ne (final choice; the older '18' row has es-RE) (PSOLA: same voice, no new generation). args: in_dir out_dir ; files 14.wav 17.wav 18.wav
segments: (start, end, pitch x, length x, gain dB)"""
import sys,numpy as np,parselmouth as pm
from parselmouth.praat import call
I,O=sys.argv[1:3]
# new recordings (28 cr): 14n and 17n are cut from s04_count_14_17.mp4 at 0.72 and 1.66 s, 18n from s09c_eighteen.mp4 at 0.94 s (its length stays the same, for the lips)
P={'14n':[(.09,.24,1.0,1.55,5),(.24,.35,.85,.75,-2),(.35,.55,.68,.6,-5),(.55,.74,1,.6,-2),(.74,.94,.62,.7,-7)],
'17n':[(.03,.16,1,1,0),(.16,.28,.95,.28,-10),(.28,.35,1,.7,-1),(.35,.54,1.06,1.35,5),(.54,.76,.9,.6,-2),(.76,.92,.95,.8,-3)],
'18n':[(.05,.15,1,1,1),(.15,.30,1.2,1.6,6),(.30,.35,1,.9,-2),(.35,.59,.80,.68,-7),(.59,.78,1,.75,-2),(.78,.97,.96,.9,-2)],
'14':[(.03,.20,1.20,1.45,3),(.20,.29,1,.8,-3),(.29,.47,.82,.62,-7),(.47,.66,1,.55,-3),(.66,.86,1,.75,-2),(.86,1.10,.95,.62,-7)],
'17':[(.07,.21,1.0,.28,-9),(.21,.29,1,.7,-2),(.29,.45,1.03,1.25,2),(.45,.66,1,.6,0),(.66,.84,.97,.8,-3)],
'18':[(.0,.11,1,.9,0),(.11,.29,.98,.8,-3),(.29,.33,.95,.8,-3),(.33,.49,.86,.62,-7),(.49,.67,1,.5,-2),(.67,.74,1.12,1.0,3),(.74,.90,1.34,1.7,8)]}
for n,S in P.items():
    s=pm.Sound(f'{I}/{n}.wav').extract_part(0,1.12 if n=='14' else 1.02 if 'n' in n else .95)
    v=s.values.copy();t=s.xs();g=np.zeros_like(t)
    for a,b,_,_,d in S:g[(t>=a)&(t<b)]=d
    k=np.hanning(int(.03*s.sampling_frequency));g=np.convolve(g,k/k.sum(),'same')
    s=pm.Sound(v*10**(g/20),s.sampling_frequency)
    m=call(s,'To Manipulation',.01,150,480);pt=call(m,'Extract pitch tier');q=call('Create PitchTier','p',0,s.duration)
    for i in range(1,call(pt,'Get number of points')+1):
        x=call(pt,'Get time from index',i);f=call(pt,'Get value at index',i);z=np.interp(x,[p for a,b,*_ in S for p in(a+.015,b-.015)],[c for _,_,c,*_ in S for _ in(0,1)])
        call(q,'Add point',x,f*z)
    call([q,m],'Replace pitch tier')
    d=call('Create DurationTier','d',0,s.duration)
    for a,b,_,l,_ in S:call(d,'Add point',a+.004,l);call(d,'Add point',b-.004,l)
    call([d,m],'Replace duration tier')
    r=call(m,'Get resynthesis (overlap-add)');x=r.values[0];x=x/abs(x).max()*.7;e=int(.02*r.sampling_frequency);x[:e]*=np.linspace(0,1,e);x[-e:]*=np.linspace(1,0,e)
    pm.Sound(x,r.sampling_frequency).save(f'{O}/{n}.wav','WAV');print(n,round(s.duration,2),'->',round(r.duration,2))
