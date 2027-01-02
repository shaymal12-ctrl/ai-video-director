# free fix: the mother swallowed a whole strawberry with its leaves. Cut at the bite; the wide shot and the sunset hug are slowed to keep the length (161 frames)
# args: film_with_old_terrace terrace_draft out ; terrace is film frames 750-910
set -e
C="scale=720:1280:force_original_aspect_ratio=increase:flags=lanczos,crop=720:1280,setsar=1"
SM="minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1"
ffmpeg -nostdin -v error -y -i $2 -vf "trim=end_frame=39,setpts=(PTS-STARTPTS)*1.42,$SM,tpad=stop_mode=clone:stop=4,trim=end_frame=54,setpts=PTS-STARTPTS,$C" -an -c:v libx264 -crf 14 $3.a.mp4 &
ffmpeg -nostdin -v error -y -i $2 -vf "trim=start_frame=39:end_frame=81,setpts=PTS-STARTPTS,crop=iw*0.84:ih*0.84:iw*0.09:0,$C" -an -c:v libx264 -crf 14 $3.b.mp4 &
ffmpeg -nostdin -v error -y -i $2 -vf "trim=start_frame=121,setpts=(PTS-STARTPTS)*1.38,$SM,tpad=stop_mode=clone:stop=6,trim=end_frame=65,setpts=PTS-STARTPTS,colorbalance=rm=0.05:gm=-0.03:bm=-0.01:rh=0.06:gh=-0.03:bh=-0.05,eq=saturation=1.1,$C" -an -c:v libx264 -crf 14 $3.c.mp4 &
wait
ffmpeg -nostdin -v error -y -i $1 -i $3.a.mp4 -i $3.b.mp4 -i $3.c.mp4 -filter_complex "[0:v]split[x][y];[x]trim=end_frame=750,setpts=PTS-STARTPTS,setsar=1,format=yuv420p[p];[y]trim=start_frame=911,setpts=PTS-STARTPTS,setsar=1,format=yuv420p[q];[1:v]format=yuv420p[a];[2:v]format=yuv420p[b];[3:v]format=yuv420p[c];[p][a][b][c][q]concat=n=5:v=1:a=0[v]" -map "[v]" -map 0:a -c:v libx264 -crf 17 -preset fast -c:a copy $3
for k in a b c; do ffprobe -v error -show_entries stream=nb_frames -of csv=p=0 $3.$k.mp4; rm $3.$k.mp4; done
