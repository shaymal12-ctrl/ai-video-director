set -e
R=/home/user/ai-video-director/exports/le_general_2027
F=$R/frames/noise; E=$R/edit_noise; S=$R/sfx_noise; M=$R/music_noise
mkdir -p $E/seg
T07="$R/kit/03 Renders/1 The tower outside/07 From the sea (west), golden hour.jpg"
# name file dur zoomstart zoomend extra_vf
seg(){ n=$1; img="$2"; d=$3; z0=$4; z1=$5; extra=$6
 fr=$(python3 -c "print(round($d*24))")
 ffmpeg -y -loglevel error -loop 1 -i "$img" -vf "scale=1440:2560:force_original_aspect_ratio=increase,crop=1440:2560,zoompan=z='$z0+($z1-$z0)*on/$fr':x='iw/2-(iw/zoom/2)$extra':y='ih/2-(ih/zoom/2)':d=$fr:s=720x1280:fps=24,format=yuv420p" -frames:v $fr -c:v libx264 -crf 18 $E/seg/$n.mp4; }
seg 01 $F/s01.jpeg 3 1.08 1.12 "+6*sin(on/2)"
seg 02 $F/s02.png 3 1.0 1.03 ""
seg 03 $F/s03.png 3 1.0 1.02 ""
seg 04 $F/s04.jpeg 4 1.0 1.03 ""
seg 05 $F/s05.png 4 1.0 1.01 ""
seg 06 $F/s06.jpeg 4 1.0 1.02 ""
seg 07 $F/s07_render.jpg 5 1.0 1.08 ""
seg 08 $F/s08.png 4 1.0 1.02 ""
seg 09 $F/s09_render.jpg 8 1.0 1.05 ""
seg 10 $F/s10.jpeg 3 1.0 1.02 ""
seg 11 "$T07" 3 1.0 1.06 ""
# fades: shot 3 out to black, shot 4 in from black
ffmpeg -y -loglevel error -i $E/seg/03.mp4 -vf "fade=out:st=2.6:d=0.4" -c:v libx264 -crf 18 $E/seg/03f.mp4 && mv $E/seg/03f.mp4 $E/seg/03.mp4
ffmpeg -y -loglevel error -i $E/seg/04.mp4 -vf "fade=in:st=0:d=0.5" -c:v libx264 -crf 18 $E/seg/04f.mp4 && mv $E/seg/04f.mp4 $E/seg/04.mp4
# caption on 11
ffmpeg -y -loglevel error -i $E/seg/11.mp4 -loop 1 -i $R/edit_noise/caption_tower.png -filter_complex "[1]scale=720:1280,format=rgba,fade=in:st=0.4:d=0.6:alpha=1[c];[0][c]overlay=shortest=1" -c:v libx264 -crf 18 $E/seg/11c.mp4 && mv $E/seg/11c.mp4 $E/seg/11.mp4
ffmpeg -y -loglevel error -loop 1 -i $R/edit/endcard.png -vf "scale=720:1280,fade=in:st=0:d=0.4,format=yuv420p" -t 3.5 -r 24 -c:v libx264 -crf 18 $E/seg/12.mp4
# picture
cd $E/seg
ins=""; pre=""
for k in 01 02 03 04 05 06 07 08 09 10 11 12; do ins="$ins -i $k.mp4"; done
for k in $(seq 0 11); do pre="$pre[$k]fps=24,settb=1/24,setpts=N/24/TB[i$k];"; done
ffmpeg -y -loglevel error $ins -filter_complex "$pre\
[i0][i1][i2][i3][i4][i5][i6][i7]concat=n=8:v=1,settb=1/24[a];\
[a][i8]xfade=transition=wiperight:duration=0.5:offset=29.5[b];\
[b][i9]concat=n=2:v=1,settb=1/24[c];\
[c][i10]xfade=transition=fade:duration=0.5:offset=40.0[d];\
[d][i11]xfade=transition=fade:duration=0.5:offset=42.5,format=yuv420p[v]" -map "[v]" -c:v libx264 -crf 18 $E/picture.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 $E/picture.mp4
