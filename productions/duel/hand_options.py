import re
S='/tmp/claude-0/s/511683449402/scratchpad/'
src=open(S+'join.py').read()
src=src.replace("put(sfx('sfx/gripB.mp3',-13,.3,.06),5.30)","GRIP()").replace("'duel_v1.mp4'","OUT").replace("'join.wav'","'jg.wav'").replace("'join_v.mp4'","'jgv.mp4'")
head,tail=src.split("T=len(op)/24;"); tail="T=len(op)/24;"+tail
G={}
exec(head,G)
def g1(): G['put'](G['sfx']('sfx/hg1.mp3',-1.5,.45,.2),5.31)
def g2(): G['put'](G['sfx']('sfx/hg2.mp3',-12,.8,.2),5.30,0,.3)
def g3(): G['put'](G['sfx']('sfx/hg3.mp3',-12,.45,.2),5.31)
def g4():
    x=G['rd']('sfx/hg4.mp3'); n=G['np']; i=n.argmax(n.convolve(abs(x),n.ones(960),'same')); x=x[max(0,i-int(.5*48000)):i+int(.03*48000)]; G['put'](x/abs(x).max()*.35,5.625-len(x)/48000,0,.02)
for k,f in enumerate([g1,g2,g3,g4],1):
    G['GRIP']=f; G['OUT']=f'hg_full{k}.mp4'; exec(tail,G)
