#!/bin/bash
# final 1080 cut from the upscaled clips (hd/, up_out/cm/); sound comes from the approved mix. usage: launch_final_cut.sh clips_dir mix.mp4 out.mp4
cd "$1" || exit 1; T=$(mktemp -d); n=0; L="$T/l.txt"
for s in login perm pay wide; do echo "file '$PWD/hd/scr_$s.mp4'"; done > "$T/b.txt"; ffmpeg -v error -y -f concat -safe 0 -i "$T/b.txt" -c copy hd/scr_b.mp4
V="scale=1920:1080:flags=lanczos,fps=25,format=yuv420p,setsar=1"; E="-c:v libx264 -crf 14 -preset fast -c:a pcm_s16le -ar 48000 -ac 2"
seg(){ n=$((n+1)); o=$(printf "$T/%02d.mov" $n); echo "file '$o'" >> $L
 if [ "$4" = mute ]; then ffmpeg -v error -y -ss $2 -t $3 -i $1 -f lavfi -t $3 -i anullsrc=r=48000:cl=stereo -map 0:v -map 1:a -vf "$V" $E -t $3 $o &
 else ffmpeg -v error -y -ss $2 -t $3 -i $1 -vf "$V" -af "afade=t=in:d=0.01,apad" $E -t $3 $o & fi; }
seg logo_card.mp4 0 0.8 mute
[ -n "$GAG" ] && DA=1.44 DL=2.2 DJ=0.72 || DA=1.84 DL=2.6 DJ=2.4     # GAG=clip,start: the cut with the cafe gag after the outro
[ -n "$OPEN" ] && seg "$OPEN" 0 $DA mute || seg up_out/cm/A.mp4 0.4 $DA mute     # OPEN=clip: the whole rocket instead of the engines
seg hd/scr_b.mp4 0 3.84 mute
seg up_out/cm/C.mp4 0.32 2.6 mute
seg insert_fix.mp4 0 2.0 mute
seg hd/scr_theo.mp4 0.1 1.84 mute
seg insert_ok.mp4 0 0.6 mute
seg up_out/june_go_cm.mp4 0.1 1.16 mute
seg hd/clipD_logo.mp4 1.5 $DL mute
seg ${CAFE:-hd/clipE_screens.mp4} 0.75 2.0
seg hd/scr_hal.mp4 0.08 1.88 mute
seg hd/scr_joy.mp4 0.04 $DJ mute
seg hd/scr_window.mp4 0 2.0 mute
seg ../../assets/outro/PenteraApps_Outro.mov 0 4.44
[ -n "$GAG" ] && seg "${GAG%,*}" "${GAG#*,}" 2.48 mute
wait; ffmpeg -v error -y -f concat -safe 0 -i $L -i "$2" -map 0:v -map 1:a -c:v libx264 -crf 15 -pix_fmt yuv420p -c:a copy -movflags +faststart "$3"; rm -r "$T"
