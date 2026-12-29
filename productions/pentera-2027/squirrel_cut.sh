#!/bin/bash
# fast montage of the approved squirrel shots. usage: squirrel_cut.sh clips_dir out.mp4   (add D/F lines when they exist)
cd "$1" || exit 1; T=$(mktemp -d); n=0; L="$T/l.txt"
V="scale=1920:1080:flags=lanczos,format=yuv420p,setsar=1"; E="-c:v libx264 -crf 15 -preset fast -c:a pcm_s16le -ar 48000 -ac 2"
seg(){ # clip start length speed
 n=$((n+1)); o=$(printf "$T/%02d.mov" $n); echo "file '$o'" >> $L; s=${4:-1}; d=$(python3 -c "print(round($3/$s*25)/25)")
 ffmpeg -v error -y -ss $2 -t $3 -i $1 -filter_complex "[0:v]setpts=(PTS-STARTPTS)/$s,fps=25,$V,tpad=stop_mode=clone:stop_duration=0.1[v];[0:a]atempo=$s,afade=t=in:d=0.015,afade=t=out:st=$(python3 -c "print($d-0.03)"):d=0.03,apad[a]" -map '[v]' -map '[a]' $E -t $d $o & }
ffmpeg -v error -y -i ../../edit/logo_card_1s.mp4 -f lavfi -i anullsrc=r=48000:cl=stereo -map 0:v -map 1:a -vf "fps=25,$V" $E -t 0.8 $T/00.mov; echo "file '$T/00.mov'" >> $L
seg A_v1.mp4 0.10 2.08        # box arrives, "Every morning, she brings me a box."
seg A_v1.mp4 2.25 1.65 1.5    # latch, faster
seg A_v1.mp4 3.92 0.74        # "I open it."
seg A_v1.mp4 4.95 1.05        # sticker, "She fixes it."
seg B_v1.mp4 0.15 1.27        # hinge pin, "She says it's an app."
seg C_v1.mp4 0.08 1.05 1.15   # lid
seg B_v1.mp4 2.46 1.56        # inside, "I say it's nuts."
[ -f D_v1.mp4 ] && [ -n "$D1" ] && seg D_v1.mp4 $D1
seg C_v1.mp4 4.44 1.50        # "Better me than someone else."
[ -f D_v1.mp4 ] && [ -n "$D2" ] && seg D_v1.mp4 $D2
[ -f D_v1.mp4 ] && [ -n "$D3" ] && seg D_v1.mp4 $D3
[ -f F_v1.mp4 ] && [ -n "$F1" ] && seg F_v1.mp4 $F1 && seg F_v1.mp4 $F2
wait; ffmpeg -v error -y -f concat -safe 0 -i $L -af "loudnorm=I=-15:TP=-1.5,aresample=48000" -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$2"; rm -r "$T"
