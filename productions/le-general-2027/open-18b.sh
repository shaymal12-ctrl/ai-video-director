# new opening + rest of the film. args: girl.mp4 dad.mp4(raw timing, starts at source 0.5 s) dad_voice.wav sea.wav film_up.mp4 out.mp4 girl_dB dad_dB
set -e
ffmpeg -nostdin -v error -y -i $1 -i $2 -i $3 -i $4 -i $5 -i $1 -filter_complex "\
[0:v]scale=1080:1920:flags=lanczos,setsar=1,fps=24,trim=end_frame=86,setpts=PTS-STARTPTS,format=yuv420p,setparams=colorspace=smpte170m[a];\
[1:v]scale=1080:1920:flags=lanczos,setsar=1,fps=24,trim=end_frame=59,setpts=PTS-STARTPTS,format=yuv420p,setparams=colorspace=smpte170m[b];\
[4:v]setsar=1,fps=24,trim=start_frame=107,setpts=PTS-STARTPTS,format=yuv420p,setparams=colorspace=smpte170m[c];[a][b][c]concat=n=3:v=1:a=0[v];\
[5:a]aresample=48000,aformat=channel_layouts=mono,apad=whole_dur=3.5833,afade=t=out:st=3.55:d=0.033,volume=${7}dB,alimiter=limit=0.89:level=false[g];\
[2:a]aresample=48000,atrim=0:1.62,atempo=1.12,highpass=90,equalizer=f=3500:t=q:w=1:g=-2,volume=1.5dB,adelay=300,apad[x];[3:a]atrim=0:2.4583,asetpts=PTS-STARTPTS[s];[s][x]amix=inputs=2:duration=first:normalize=0,afade=t=in:d=0.02,afade=t=out:st=2.4:d=0.058,volume=${8}dB,alimiter=limit=0.89:level=false[d];\
[4:a]aresample=48000,aformat=channel_layouts=stereo,atrim=start=4.4583,asetpts=PTS-STARTPTS,afade=t=in:d=0.02[r];[g]aformat=channel_layouts=stereo[g2];[d]aformat=channel_layouts=stereo[d2];[g2][d2][r]concat=n=3:v=0:a=1[o]" \
-map "[v]" -map "[o]" -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p -c:a pcm_s16le $6
