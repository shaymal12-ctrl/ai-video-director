# args: film_without_music voice_line voice_start song out.mp4
set -e
N=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 $1); F=$(python3 -c "print($N-1.2)"); V=$(python3 -c "print(int($3*1000))")
ffmpeg -nostdin -v error -y -i $1 -i $2 -i $4 -filter_complex "[1:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,adelay=$V:all=1,apad,atrim=0:$N[vo];
[0:a]aresample=48000,aformat=channel_layouts=stereo[fx];[fx][vo]amix=inputs=2:normalize=0:duration=first,asplit=2[a][k];
[2:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-19:TP=-3:LRA=11,aresample=48000,apad,atrim=0:$N,volume='if(lt(t,8.8),1,if(lt(t,9.1),(9.1-t)/0.3,if(lt(t,19.8),0,if(lt(t,20.1),(t-19.8)/0.3,1))))':eval=frame,afade=t=out:st=$F:d=1.2[m];
[m][k]sidechaincompress=threshold=0.05:ratio=4:attack=30:release=350[md];[a][md]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.84:level=false[o]" -map 0:v -map "[o]" -t $N -c:v copy -c:a aac -b:a 192k -movflags +faststart $5
