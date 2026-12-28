# sound pass for "18" on rough_v10: sfx bed (args: video sfx_dir out.wav)
# file:start:gain:length
set -e
I="";F="";M="";i=1
for x in steps_wet:4.5:0.45:2.4 dive:6.85:0.75:2.4 under:9.04:0.22:1.54 under:11.33:0.22:3.0 bubbles:15.5:0.9:1.6 under:15.42:0.22:1.75 under:18.13:0.22:1.7 push:18.95:0.8:0.95 surface:19.85:0.55:2.1 terrace:19.88:2.2:7.9 towel_whoosh:27.0:2.2:0.9 bite:29.85:0.7:0.6; do
IFS=: read n s g l <<< "$x"; I="$I -i $2/$n.mp3"
F="$F[$i:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:$l,afade=t=in:d=0.04,afade=t=out:st=0$(echo "$l-0.15"|bc):d=0.15,volume=$g,adelay=$(printf %.0f $(echo "$s*1000"|bc)):all=1[s$i];"; M="$M[s$i]"; i=$((i+1)); done
ffmpeg -nostdin -v error -y -i $1 $I -filter_complex "[0:a]aresample=48000,aformat=channel_layouts=stereo[b];$F[b]${M}amix=inputs=$i:normalize=0:duration=first[o]" -map "[o]" $3
