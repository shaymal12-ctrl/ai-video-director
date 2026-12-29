# args: song.mp3 out.wav ; one continuous 52.4 s bed: 0-9.3 s, silence for the dive, back at 19.75 s so that the song ends with the film. Same loudness for every song (-16 LUFS)
set -e
S=1.5833; T=$(python3 -c "print(52.4+$S)"); n=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $1)
I=$(ffmpeg -nostdin -hide_banner -i $1 -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}')
A=$(python3 -c "print(max(0,19.75+$S-($T-$n)))"); G=$(python3 -c "print(-16-($I))")
ffmpeg -nostdin -v error -y -i $1 -af "volume=${G}dB,aresample=48000,aformat=channel_layouts=stereo,atrim=0:$(python3 -c "print(9.3+$S)"),afade=t=out:st=$(python3 -c "print(8.7+$S)"):d=0.6" $2.1.wav
ffmpeg -nostdin -v error -y -ss $A -i $1 -af "volume=${G}dB,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.3" $2.2.wav
ffmpeg -nostdin -v error -y -i $2.1.wav -i $2.2.wav -filter_complex "[1]adelay=21333|21333[b];[0][b]amix=inputs=2:normalize=0:duration=longest,apad=whole_dur=$T,atrim=0:$T" $2
rm $2.1.wav $2.2.wav; echo "$1 I=$I from=$A"
