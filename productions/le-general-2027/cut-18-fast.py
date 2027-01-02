import subprocess as sp,sys
D,W,O=sys.argv[1:4]
src=[D+'/rough_v6.mp4',D+'/s04_count_4_17.mp4',W+'/c2.wav',W+'/c3p.wav',W+'/ct.wav',D+'/s05_swim_d1.mp4',D+'/s07_out_of_air_d1.mp4']
T={3:(4,2.22,2.78),4:(2,.42,.84),9:(2,5.46,5.92),10:(3,.32,.76),11:(3,1.0,1.7),14:(2,8.42,9.44),17:(3,4.16,4.92)}
g=1/24
# video input, start, end, bed (input,start,vol), muffled numbers [(n,at)]
S=[(0,.125,3.25,None,[]),(0,4.0,5.333,None,[]),(0,5.75,6.458,None,[]),(0,7.208,9.125,None,[]),
(0,9.75,11.708,None,[]),
(0,15.708,17.25,(5,2.958),[(3,.08),(4,.9)]),
(1,4.333,5.083,'v',[]),
(0,17.25,20.25,(5,4.5),[(9,.15),(10,1.05),(11,1.95)]),
(1,6.417,7.5,'v',[]),
(0,22.6,24.35,(6,.8),[(14,.3)]),
(1,9.958,10.917,'v',[]),
(0,25.0,26.75,(6,3.2),[(17,.35)]),
(0,27.25,29.0,None,[]),(0,29.292,30.792,None,[]),(0,31.125,33.208,None,[])]
V='scale=720:1280:force_original_aspect_ratio=increase:flags=lanczos,crop=720:1280,setsar=1,fps=24,format=yuv420p'
A='aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo'
P='highpass=f=180,lowpass=f=1300,lowpass=f=1800,aecho=0.9:0.5:45|90:0.25|0.12,volume=1.5'
f='';j='';t=0
for i,(k,a,b,bed,nums) in enumerate(S):
    d=round((b-a)*24)/24
    C='crop=iw*0.72:ih*0.72:0:ih*0.27,' if a==15.708 else ''
    f+=f'[{k}:v]trim={a}:{a+d+.03},setpts=PTS-STARTPTS,{C}{V},trim=end_frame={round(d*24)},setpts=PTS-STARTPTS[v{i}];'
    if bed=='v': bi,bs,vol=2,a,1
    elif bed: bi,bs,vol=bed[0],bed[1],.8
    else: bi,bs,vol=0,a,1
    fo=f'afade=t=in:d=0.025,afade=t=out:st={d-.03:.3f}:d=0.03'
    f+=f'[{bi}:a]atrim={bs}:{bs+d},asetpts=PTS-STARTPTS,{A},volume={vol},apad=whole_dur={d},atrim=0:{d},{fo}[b{i}];'
    if nums:
        m=f'[b{i}]'
        for n,at in nums:
            q,s,e=T[n];s-=.05;L=e-s+.1
            f+=f'[{q}:a]atrim={s}:{s+L},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={L-.07}:d=0.07,{A},{P},adelay={int(at*1000)}:all=1[n{i}_{n}];';m+=f'[n{i}_{n}]'
        f+=f'{m}amix=inputs={len(nums)+1}:normalize=0:duration=first[a{i}];'
    else: f+=f'[b{i}]anull[a{i}];'
    j+=f'[v{i}][a{i}]';print(round(t,2),k,a);t+=d
f+=f'{j}concat=n={len(S)}:v=1:a=1[v][x];[x]alimiter=limit=0.85[o]'
c=['ffmpeg','-nostdin','-v','error','-y']
for s in src:c+=['-i',s]
sp.run(c+['-filter_complex',f,'-map','[v]','-map','[o]','-c:v','libx264','-preset','fast','-crf','17','-c:a','aac','-b:a','192k','-movflags','+faststart',O],check=True)
print('total',round(t,2))
