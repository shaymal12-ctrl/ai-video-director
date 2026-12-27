#!/bin/bash
# rough cut in film order, temp sound, no narration/music. usage: launch_rough_cut.sh clips_dir out.mp4
cd "$1" || exit 1; T=$(mktemp -d); n=0; L="$T/l.txt"
V="scale=1280:720:flags=lanczos,fps=25,format=yuv420p,setsar=1"; E="-c:v libx264 -crf 14 -preset fast -c:a pcm_s16le -ar 48000 -ac 2"
seg(){ n=$((n+1)); o=$(printf "$T/%02d.mov" $n); echo "file '$o'" >> $L
 if [ "$4" = mute ]; then ffmpeg -v error -y -ss $2 -t $3 -i $1 -f lavfi -t $3 -i anullsrc=r=48000:cl=stereo -map 0:v -map 1:a -vf "$V" $E -t $3 $o &
 else ffmpeg -v error -y -ss $2 -t $3 -i $1 -vf "$V" -af "afade=t=in:d=0.01,apad" $E -t $3 $o & fi; }
seg clipA_v1.mp4 0.4 2.0
seg clipB_v1_fix.mp4 0 4.0
seg clipC_v1.mp4 0.32 2.6
seg insert_fix.mp4 0 2.0 mute
seg clipC_v1.mp4 3.0 2.1
seg insert_ok.mp4 0 0.6 mute
seg clipC_v1.mp4 5.6 1.32
seg clipD_v1_logo.mp4 1.5 3.0
seg clipE_v1_screens.mp4 0.75 2.0
seg clipF_v1.mp4 0.2 0.68
n=$((n+1)); o=$(printf "$T/%02d.mov" $n); echo "file '$o'" >> $L   # Hal, then loudspeaker starts 0.24 s before the cut
ffmpeg -v error -y -i clipF_v1.mp4 -filter_complex "[0:v]trim=1.4:3.08,setpts=PTS-STARTPTS[a];[0:v]trim=3.6667:5.05,setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1,$V[v];[0:a]atrim=1.4:3.08,asetpts=PTS-STARTPTS[x];[0:a]atrim=3.3867:5.05,asetpts=PTS-STARTPTS,adelay=1400:all=1[y];[x][y]amix=2:normalize=0:duration=longest,apad[z]" -map "[v]" -map "[z]" $E -t 3.0 $o &
wait; ffmpeg -v error -y -f concat -safe 0 -i $L -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$2"; rm -r "$T"
