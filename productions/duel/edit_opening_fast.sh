S=sfx  # run inside exports/duel/clips
V(){ echo "[$1:v]trim=start_frame=$2:end_frame=$3,setpts=(PTS-STARTPTS)/$4,fps=24,trim=end_frame=$5,setpts=PTS-STARTPTS,format=yuv420p,setsar=1[$6];"; }
F="$(V 0 22 50 1.27 22 v1)$(V 1 72 88 1 16 v2)$(V 2 47 78 1.83 17 v4)$(V 2 94 97 1 3 v4b)$(V 8 0 26 1 26 v5)$(V 1 36 67 1.1 28 v7)$(V 0 113 121 1 8 v8)
[v1][v2][v4][v4b][v5][v7][v8]concat=n=7:v=1:a=0[v];
[3:a]atrim=1.2:7.6,asetpts=PTS-STARTPTS,aresample=48000,volume=17dB,alimiter=limit=0.2:level=0,afade=t=in:d=0.1,afade=t=out:st=4.49:d=0.15[w];
[4:a]aresample=48000,volume=-4dB,adelay=210:all=1[c];
[5:a]aresample=48000,adelay=2292:all=1[sa];
[7:a]atrim=0.17:0.7,asetpts=PTS-STARTPTS,aresample=48000,volume=16dB,alimiter=limit=0.84:level=0,adelay=4691:all=1[g];
[w][c][sa][g]amix=inputs=4:normalize=0:duration=longest,alimiter=limit=0.62:level=0,apad,atrim=0:5.0[a]"
ffmpeg -v error -y -i opening_v1.mp4 -i young_v1.mp4 -i town_v1.mp4 -i $S/wind.mp3 -i $S/cloth.mp3 -i sfx/shut.wav -i $S/heart.mp3 -i $S/grab.mp3 -i old_eyes_long.mp4 -filter_complex "$F" -map "[v]" -map "[a]" -c:v libx264 -crf 21 -pix_fmt yuv420p -c:a aac -b:a 128k -ac 2 -ar 48000 -movflags +faststart opening_v12a.mp4
