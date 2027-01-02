# args: draft edit_out previous_cut sfx_bed final_out previous_length
set -e
ffmpeg -nostdin -v error -y -i $1 -filter_complex "[0:v]fps=24,split=3[a][b][c];
[a]trim=0:1.625,setpts=PTS-STARTPTS,scale=720:1280:force_original_aspect_ratio=increase:flags=lanczos,crop=720:1280,setsar=1[v1];
[b]trim=1.625:4.7083,setpts=PTS-STARTPTS,crop=iw*0.84:ih*0.84:iw*0.09:0,scale=720:1280:force_original_aspect_ratio=increase:flags=lanczos,crop=720:1280,setsar=1[v2];
[c]trim=5.0417,setpts=PTS-STARTPTS,colorbalance=rm=0.05:gm=-0.03:bm=-0.01:rh=0.06:gh=-0.03:bh=-0.05,eq=saturation=1.1,scale=720:1280:force_original_aspect_ratio=increase:flags=lanczos,crop=720:1280,setsar=1[v3];
[v1][v2][v3]concat=n=3:v=1:a=0,format=yuv420p[v];
[0:a]aresample=48000,aformat=channel_layouts=stereo,asplit=2[x][y];[x]atrim=0:4.7083,asetpts=PTS-STARTPTS[a1];[y]atrim=5.0417,asetpts=PTS-STARTPTS,afade=t=in:d=0.05[a2];[a1][a2]concat=n=2:v=0:a=1,apad=pad_dur=0.1[o]" -map "[v]" -map "[o]" -shortest -c:v libx264 -crf 17 -preset fast -c:a aac -b:a 192k -movflags +faststart $2
L=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 $2)
ffmpeg -nostdin -v error -y -i $3 -i $4 -i $2 -filter_complex "[0:v]setsar=1,fps=24,format=yuv420p[a];[2:v]setsar=1,fps=24,format=yuv420p[b];[1:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:$6[c];[2:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:$L[d];[a][c][b][d]concat=n=2:v=1:a=1[v][m];[m]alimiter=limit=0.85:level=false[o]" -map "[v]" -map "[o]" -c:v libx264 -crf 18 -preset fast -c:a aac -b:a 192k -movflags +faststart $5
