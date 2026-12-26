set -e
R=/home/user/ai-video-director/exports/le_general_2027; E=$R/edit_noise; S=$R/sfx_noise; M=$R/music_noise
MUS=${1:-A}
ffmpeg -y -loglevel error \
 -i $S/01_city_loud_t1.mp3 -i $S/02_glass_door_seal_t1.mp3 -i $S/03_lobby_hum_t1.mp3 -i $S/04_phone_buzz_switch_t1.mp3 \
 -i $S/05_door_lock_click_t1.mp3 -i $S/06_woman_exhale_t1.mp3 -i $S/07_apartment_tone_t1.mp3 -i $S/08_heels_off_t1.mp3 \
 -i $S/09_barefoot_oak_t1.mp3 -i $S/10_clip_earbuds_t1.mp3 -i $S/11_slide_door_t1.mp3 -i $S/12_balcony_wind_sea_t1.mp3 \
 -i $S/13_breath_in_t1.mp3 -i $S/01_city_loud_t2.mp3 -i $M/music_$MUS.mp3 -i $S/07_apartment_tone_t1.mp3 \
 -filter_complex "\
[0]atrim=0:5.6,volume=0dB,afade=t=out:st=5.45:d=0.12[a0];\
[1]volume=-3dB,adelay=4900|4900[a1];\
[2]atrim=0:4,volume=12dB,afade=t=in:st=0:d=0.1,afade=t=out:st=3.4:d=0.6,adelay=5550|5550[a2];\
[3]asplit=4[b1][b2][b3][b4];[b1]atrim=0.26:0.97,asetpts=PTS-STARTPTS,volume=-14dB,adelay=6100|6100[a3];[b2]atrim=0.26:0.97,asetpts=PTS-STARTPTS,volume=-14dB,adelay=6900|6900[a3b];[b3]atrim=0.26:0.97,asetpts=PTS-STARTPTS,volume=-14dB,adelay=7700|7700[a3c];[b4]atrim=1.85:2.2,asetpts=PTS-STARTPTS,volume=-8dB,adelay=8400|8400[a3d];\
[4]volume=-2dB,adelay=9050|9050[a4];\
[5]volume=6dB,adelay=10200|10200[a5];\
[6]volume=24dB,afade=t=in:st=0:d=0.5,adelay=9000|9000[a6];\
[15]volume=24dB,adelay=19000|19000,afade=t=out:st=27.5:d=1.5[a15];\
[7]volume=14dB,adelay=13300|13300[a7];\
[9]volume=12dB,adelay=17300|17300[a9];\
[8]asplit[x8][y8];[x8]volume=10dB,adelay=14700|14700[a8];[y8]volume=8dB,adelay=21600|21600[a8b];\
[10]volume=2dB,adelay=26300|26300[a10];\
[13]atrim=0:0.7,volume=-6dB,afade=t=in:st=0:d=0.6,afade=t=out:st=0.6:d=0.1,adelay=27000|27000[a13];\
[11]volume=14dB,afade=t=in:st=0:d=0.8,adelay=27600|27600,afade=t=out:st=44:d=2[a11];\
[12]volume=30dB,adelay=37400|37400[a12];\
[14]volume=-2dB,adelay=32000|32000,afade=t=out:st=44.5:d=1.5[a14];\
[a0][a1][a2][a3][a3b][a3c][a3d][a4][a5][a6][a15][a7][a8][a9][a8b][a10][a13][a11][a12][a14]amix=inputs=20:normalize=0:duration=longest,atrim=0:46[mix]" \
 -map "[mix]" -ar 48000 -ac 2 $E/mix_raw_$MUS.wav
python3 - "$E/mix_raw_$MUS.wav" <<'P'
import subprocess,sys,re
f=sys.argv[1]
o=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",f,"-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr
I=float(re.findall(r"I:\s+(-?[\d.]+) LUFS",o)[-1]); print("I",I)
open(f+".gain","w").write(str(-14-I))
P
G=$(cat $E/mix_raw_$MUS.wav.gain)
ffmpeg -y -loglevel error -i $E/mix_raw_$MUS.wav -af "volume=${G}dB,alimiter=limit=0.84:level=false" -ar 48000 $E/mix_$MUS.wav
ffmpeg -y -loglevel error -i $E/picture.mp4 -i $E/mix_$MUS.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest $E/animatic_noise_v1_music$MUS.mp4
ffmpeg -hide_banner -nostats -i $E/animatic_noise_v1_music$MUS.mp4 -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1
