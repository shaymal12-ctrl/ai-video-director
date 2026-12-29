"""Finish "18": titles, captions, end card, tagline voice, song. args: film flight titles_dir captions.json voiceB.wav out_silent_picture.mp4 [song out.mp4]..."""
import json,os,subprocess as sp,sys
F,FL,TI,CJ,VB,PIC=sys.argv[1:7];songs=sys.argv[7:]
S=1.5833 # longer opening
T=52.4+S;E0=46.4583+S;X=.5;caps=json.load(open(CJ))
c=['ffmpeg','-nostdin','-v','error','-y','-i',F,'-i',FL,'-loop','1','-framerate','24','-t',str(T-E0+X),'-i',TI+'/end.png','-framerate','24','-i',TI+'/floor18/%03d.png']
f=f"[0:v]trim=0:{37.9583+S:.4f},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,colorbalance=rm=0.04:bm=-0.05:rh=0.03:bh=-0.05:enable='between(t,{28.24+S:.3f},{31.24+S:.3f})',setsar=1,fps=24,format=yuv420p[a];[1:v]setsar=1,fps=24,format=yuv420p[b];[a][b]concat=n=2:v=1:a=0,settb=1/24[m];[2:v]format=yuv420p,setsar=1,fps=24,settb=1/24[e];[m][e]xfade=transition=fade:duration={X}:offset={E0-X}[z0];[3:v]format=rgba,setpts=PTS+{23.1667+S:.4f}/TB[t];[z0][t]overlay=eof_action=pass:enable='between(t,{23.16+S:.3f},{25.1+S:.3f})'[k0];"
for i,(s,e,_) in enumerate(caps):
    c+=['-i',f'{TI}/c{i:02d}.png'];f+=f"[k{i}][{i+4}:v]overlay=enable='between(t,{s},{e})'[k{i+1}];"
if not os.path.exists(PIC):sp.run(c+['-filter_complex',f.rstrip(';'),'-map',f'[k{len(caps)}]','-t',str(T),'-c:v','libx264','-crf','15','-preset','medium','-pix_fmt','yuv420p',PIC],check=True)
# music goes down under each narration line and up again. Song beds are b1..b4.wav; song 1 has its own quiet break at 39.8-43.9 s, song 4 is quiet under the logo by itself
def V(song):
    k=song[-5]
    hole='*(1-clip((t-S-39.7)/0.3,0,1)*clip((43.9+S-t)/0.2,0,1))' if k=='1' else ''
    tag='' if k=='4' else '*(1-0.55*clip((t-S-46.6)/0.35,0,1)*clip((49.6+S-t)/1.2,0,1))'
    return f"1.08*(1-0.70*clip((t-S-38.6)/0.4,0,1)*clip((46.25+S-t)/0.5,0,1){hole}){tag}*(1+0.5*clip((t-S-47.5)/1.5,0,1))"
ps=[]
for song,out in zip(songs[::2],songs[1::2]):
    # song = continuous bed rendered by song-bed (see script-18.md); the old in-graph trims lost the song from 32.5 s on
    g=f"""[0:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{T}[fx];[1:a]adelay={int(46950+S*1000)}|{int(46950+S*1000)},apad,atrim=0:{T}[vb];[fx][vb]amix=inputs=2:normalize=0,asplit=2[d][k];
[2:a]volume='{V(song).replace('t-S-',f't-{S}-').replace('+S-t',f'+{S}-t')}':eval=frame[mu];[mu][k]sidechaincompress=threshold=0.06:ratio=3.5:attack=30:release=350[md];[d][md]amix=inputs=2:normalize=0,afade=t=out:st={T-.4}:d=0.4[o]"""
    ps.append(sp.Popen(['ffmpeg','-nostdin','-v','error','-y','-i',F,'-i',VB,'-i',song,'-filter_complex',g,'-map','[o]','-c:a','pcm_s16le',out+'.wav']))
for p in ps:assert p.wait()==0
for out in songs[1::2]:
    r=sp.run(['ffmpeg','-nostdin','-hide_banner','-i',out+'.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=14:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    j=json.loads(r[r.rindex('{'):]);I=float(j['input_i']);print(out.split('/')[-1],'mix',I,j['input_tp'])
    sp.run(['ffmpeg','-nostdin','-v','error','-y','-i',PIC,'-i',out+'.wav','-map','0:v','-map','1:a','-af',f'volume={-14-I}dB,alimiter=limit=0.82:level=false:attack=3:release=60','-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-t',str(T),'-movflags','+faststart',out],check=True)
