S=sfx  # run inside exports/duel/clips
V(){ echo "[$1:v]trim=start_frame=$2:end_frame=$3,setpts=(PTS-STARTPTS)/$4,fps=24,trim=end_frame=$5,setpts=PTS-STARTPTS,format=yuv420p,setsar=1[$6];"; }
F="$(V 0 18 50 1 32 v1)$(V 1 72 88 1 16 v2)$(V 2 12 42 1.42 21 v3)$(V 2 47 80 1.62 20 v4)$(V 0 61 75 1 14 v5)$(V 1 22 32 1 10 v6)$(V 1 36 67 1.1 28 v7)$(V 0 113 121 1 8 v8)
[v1][v2][v3][v4][v5][v6][v7][v8]concat=n=8:v=1:a=0[v];
[3:a]atrim=1.2:7.6,asetpts=PTS-STARTPTS,aresample=48000,volume=17dB,alimiter=limit=0.2:level=0,afade=t=in:d=0.1,afade=t=out:st=5.7:d=0.15[w];
[4:a]aresample=48000,volume=-4dB,adelay=450:all=1[c];
[5:a]aresample=48000,asplit=3[s1][s2][s3];
[s1]volume=-1dB,adelay=3690:all=1[sa];[s2]volume=-7dB,lowpass=f=5000,adelay=3920:all=1[sb];[s3]volume=-12dB,lowpass=f=3000,adelay=4120:all=1[sc];
[6:a]atrim=0.04:0.7,asetpts=PTS-STARTPTS,aresample=48000,asplit=3[h1][h2][h3];
[h1]volume=-3dB,adelay=4330:all=1[ha];[h2]volume=-1dB,adelay=4850:all=1[hb];[h3]volume=0dB,atrim=0:0.5,adelay=5290:all=1[hc];
[7:a]atrim=0.17:0.7,asetpts=PTS-STARTPTS,aresample=48000,volume=16dB,alimiter=limit=0.84:level=0,adelay=5900:all=1[g];
[2:a]atrim=0.5:1.75,asetpts=PTS-STARTPTS,atempo=1.42,aresample=48000,volume=9dB,alimiter=limit=0.5:level=0,afade=t=in:d=0.03,afade=t=out:st=0.8:d=0.08,adelay=2000:all=1[r];
[w][c][sa][sb][sc][ha][hb][hc][g][r]amix=inputs=10:normalize=0:duration=longest,alimiter=limit=0.62:level=0,apad,atrim=0:6.2083[a]"
ffmpeg -v error -y -i opening_v1.mp4 -i young_v1.mp4 -i town_v1.mp4 -i $S/wind.mp3 -i $S/cloth.mp3 -i $S/slam.mp3 -i $S/heart.mp3 -i $S/grab.mp3 -filter_complex "$F" -map "[v]" -map "[a]" -c:v libx264 -crf 21 -pix_fmt yuv420p -c:a aac -b:a 128k -ac 2 -ar 48000 -movflags +faststart opening_v4_fast.mp4
