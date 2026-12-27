#!/bin/bash
# rough cut in film order, temp sound, no narration/music. usage: launch_rough_cut.sh clips_dir out.mp4
cd "$1" || exit 1; T=$(mktemp -d); n=0; L="$T/l.txt"
V="scale=1920:1080:flags=lanczos,fps=25,format=yuv420p,setsar=1"; E="-c:v libx264 -crf 14 -preset fast -c:a pcm_s16le -ar 48000 -ac 2"
seg(){ n=$((n+1)); o=$(printf "$T/%02d.mov" $n); echo "file '$o'" >> $L
 if [ "$4" = mute ]; then ffmpeg -v error -y -ss $2 -t $3 -i $1 -f lavfi -t $3 -i anullsrc=r=48000:cl=stereo -map 0:v -map 1:a -vf "$V" $E -t $3 $o &
 else ffmpeg -v error -y -ss $2 -t $3 -i $1 -vf "$V" -af "afade=t=in:d=0.01,apad" $E -t $3 $o & fi; }
seg logo_card.mp4 0 0.8 mute
seg clipA_v1.mp4 0.4 1.84
seg clipB_v1_fix.mp4 0 3.84
seg clipC_v1.mp4 0.32 2.6
seg insert_fix.mp4 0 2.0 mute
seg clipC_v1.mp4 3.1 1.84
seg insert_ok.mp4 0 0.6 mute
seg clipC_v1.mp4 5.6 1.16
seg clipD_v1_logo.mp4 1.5 2.6
seg clipE_v1_screens.mp4 0.75 2.0
seg clipF_v2.mp4 0.58 1.88
seg clipF_v2.mp4 2.54 2.4
seg end_title.mp4 0 2.0 mute
seg ../../assets/outro/PenteraApps_Outro.mov 0 4.44
wait; ffmpeg -v error -y -f concat -safe 0 -i $L -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$2"; rm -r "$T"
