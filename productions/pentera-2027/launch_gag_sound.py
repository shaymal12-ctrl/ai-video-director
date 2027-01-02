"""Sound for the 2.48 s cafe gag: room tone, June's "Go." at .95, the same payment ding as the first cafe at 1.90. usage: launch_gag_sound.py clip.mp4 rough_cut_v2.mp4 out.wav"""
import sys, subprocess, numpy as np
R = 48000; N = int(2.48 * R)
def L(f, a, d): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', f'atrim={a}:{a+d},asetpts=PTS-STARTPTS', '-ac', '2', '-ar', str(R), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
def F(x, i, o): a, b = int(i*R), int(o*R); x[:a] *= np.linspace(0, 1, a)[:, None]; x[-b:] *= np.linspace(1, 0, b)[:, None]; return x
o = np.zeros((N, 2), np.float32)
def put(x, t, db): s = int(t*R); x = x[:N-s]; o[s:s+len(x)] += x * 10**(db/20)
r = L(sys.argv[1], 1.2, 1.4); put(F(r.copy(), .08, .2), 0, 5); put(F(r.copy(), .2, .1), 1.2, 5)
put(F(L(sys.argv[1], 2.77, .29), .02, .04), .94, 3)
put(F(L(sys.argv[2], 17.94, .30), .01, .08), 1.88, 2)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(R), '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', sys.argv[3]], input=F(o, .02, .12).tobytes(), check=True)
