# run inside exports/duel/clips, after edit_opening_fast.sh
ffmpeg -v error -y -i bell_long.mp4 -i opening_v10a.mp4 -i sfx/bell_opt1.wav -i sfx/wind.mp3 -filter_complex "[0:v]setsar=1,format=yuv420p[a];[1:v]setsar=1,format=yuv420p[b];[a][b]concat=n=2:v=1[v];
[1:a]adelay=917:all=1[m];[2:a]loudnorm=I=-16:TP=-3,aresample=48000[be];[3:a]atrim=1.2:2.2,asetpts=PTS-STARTPTS,aresample=48000,volume=17dB,alimiter=limit=0.2:level=0,afade=t=in:d=0.05,afade=t=out:st=0.9:d=0.1[w];
[m][be][w]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.7:level=0[o]" -map "[v]" -map "[o]" -c:v libx264 -crf 21 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart opening_v10.mp4
