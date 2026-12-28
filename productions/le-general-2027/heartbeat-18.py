# original synthesized heartbeat: lub-dub, speeds up while he runs out of air
import math,wave,array,sys
R=48000;D=25.2084;b=[0.0]*int(D*R)
A,Z=9.05,19.95                      # under water, seconds in the cut
girl=[(10.58,11.33),(14.33,15.42),(17.17,18.13)]
def hit(t,f,amp,d):
    n=int(d*4*R);i0=int(t*R);ph=0
    for i in range(n):
        if i0+i>=int(Z*R)+2400: break
        x=i/R;ph+=2*math.pi*f*(1+.55*math.exp(-x*45))/R
        e=min(1,x/.006)*math.exp(-x/d)
        b[i0+i]+=amp*e*math.tanh(2.2*(math.sin(ph)+.35*math.sin(2*ph)+.18*math.sin(3*ph)))
t=A+.1
while t<Z-.2:
    p=(t-A)/(Z-A);g=.42+.45*p
    if any(a<=t<c for a,c in girl): g*=.45
    gap=.98-.5*p
    hit(t,54,g,.075);hit(t+min(.27,gap*.34),68,g*.62,.055);t+=gap
o=array.array('h')
for x in b: v=int(max(-1,min(1,x))*30000);o.append(v);o.append(v)
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes(o.tobytes())
