# full 30.00 s film: 639 story frames at 25 fps + the official outro untouched. usage: squirrel_final.py clips_dir music.mp3 out.mp4 [music2 out2 ...]
import subprocess as sp,sys,os,tempfile
from concurrent.futures import ThreadPoolExecutor
os.chdir(sys.argv[1]);PAIRS=list(zip(sys.argv[2::2],sys.argv[3::2]));T=tempfile.mkdtemp()
O='../../assets/outro/PenteraApps_Outro.mov'
S=[ # clip,start,frames,speed,mute
('../../edit/logo_card_match.mp4',0,17,1,2),
('A_txt.mp4',.10,52,1,0),('A_txt.mp4',2.25,21,1.95,0),('A_txt.mp4',3.92,19,1,0),('A_door.mp4',4.95,26,1,0),
('G_key.mp4',.15,22,1,0),('G_key.mp4',1.21,33,1.2,0),('G_txt.mp4',3.90,31,1,1),
('B_txt.mp4',.15,31,1,0),('C_fin.mp4',.08,21,1.25,0),('B_txt.mp4',2.74,32,1,0),
('D1_door.mp4',.10,68,1,0),('C_fin.mp4',4.44,37,1,0),('D_txt.mp4',3.92,56,1,0),('D_txt.mp4',6.62,59,1,0),
('BEAR',0,53,1,0),('G_push.mp4',0,61,1,0)]
assert sum(s[2] for s in S)==639,sum(s[2] for s in S)
V='scale=1920:1080:flags=lanczos:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,setsar=1'
E=['-c:v','libx264','-crf','14','-preset','fast','-c:a','pcm_s16le','-ar','48000','-ac','2']
def run(*a):sp.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
def seg(k):
    f,ss,n,v,m=S[k];d=n/25;o=f'{T}/{k:02d}.mov'
    if f=='BEAR':  # the doors are already open: a short look, then his line almost in real time
        run('-i','H_cv.mp4','-filter_complex',
        f"[0:v]split[p][q];[p]trim=1.6:1.75,setpts=(PTS-STARTPTS)*2.1,fps=25[b];[q]trim=1.75:3.72,setpts=(PTS-STARTPTS)/1.08,fps=25[c];[b][c]concat=n=2,{V},tpad=stop_mode=clone:stop_duration=1[v];"
        f"[0:a]atrim=1.75:3.72,asetpts=PTS-STARTPTS,atempo=1.08,afade=t=in:d=0.05,adelay=320:all=1,apad[a]",
        '-map','[v]','-map','[a]',*E,'-t',d,o);return
    if m==2: run('-i',f,'-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-map','0:v','-map','1:a','-vf',f'fps=25,{V.replace(":in_color_matrix=bt601:out_color_matrix=bt709","")}',*E,'-t',d,o);return
    run('-ss',ss,'-i',f,'-filter_complex',f"[0:v]setpts=(PTS-STARTPTS)/{v},fps=25,{V},tpad=stop_mode=clone:stop_duration=1[v];[0:a]atempo={v},afade=t=in:d=0.015,afade=t=out:st={d-.03}:d=0.03{',volume=0' if m else ''},apad[a]",'-map','[v]','-map','[a]',*E,'-t',d,o)
with ThreadPoolExecutor(4) as p:list(p.map(seg,range(len(S))))
open(T+'/l.txt','w').write(''.join(f"file '{T}/{k:02d}.mov'\n" for k in range(len(S))))
run('-f','concat','-i',T+'/l.txt','-c','copy',T+'/story.mov') if 0 else run('-f','concat','-safe','0','-i',T+'/l.txt','-c','copy',T+'/story.mov')
cum=[0]
for s in S:cum.append(cum[-1]+s[2]/25)
bear,team=cum[15],cum[16];print('bear',bear,'team',team,'cuts',[round(c,2) for c in cum])
# music: from the first frame, dead stop when the doors open, first beat again on the team shot, then the track's own ending (suno_1): last note on 'box' (24.98), rings out before the outro; ducked by the voices
fc=(f"[0:a]loudnorm=I=-14:TP=-1.5:LRA=8,aresample=48000,asplit=2[d][k];"
f"[1:a]loudnorm=I=-19:TP=-3,aresample=48000,asplit=3[m1][m2][m3];[m1]atrim=0:{bear},afade=t=out:st={bear-.05}:d=0.05[p1];[m2]atrim=0:0.31,asetpts=PTS-STARTPTS,afade=t=out:st=0.26:d=0.05,adelay={int(team*1000)}:all=1[p2];[m3]atrim=30.01:32.17,asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st=2.02:d=0.13,adelay=23410:all=1[p3];"
"[p1][p2][p3]amix=3:normalize=0:duration=longest[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=280[mm];"
"[d][mm]amix=2:normalize=0:duration=first,atrim=0:25.56,asetpts=PTS-STARTPTS[s];[2:a]aresample=48000,volume=6dB[o];[s][o]concat=v=0:a=1,alimiter=limit=0.8:level=0[a];"
"[0:v]setpts=PTS-STARTPTS[v0];[2:v]scale=1920:1080,format=yuv420p,setsar=1,setpts=PTS-STARTPTS[v2];[v0][v2]concat=v=1:a=0[v]")
def mix(q):
    MUS,OUT=q;run('-i',T+'/story.mov','-i',MUS,'-i',O,'-filter_complex',fc,'-map','[v]','-map','[a]','-r','25','-c:v','libx264','-crf','15','-preset','fast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-ar','48000','-t','30','-movflags','+faststart',OUT)
with ThreadPoolExecutor(2) as p:list(p.map(mix,PAIRS))
