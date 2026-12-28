"""Cafe gag, 2.48 s: June says "Go." BEFORE Hal lowers the phone. The clip has them the wrong way round.
The camera is locked, so June's head is taken from another moment of the same clip. usage: launch_gag.py clip.mp4 out.mp4 [debug.png]"""
import sys, subprocess, cv2, numpy as np
c = cv2.VideoCapture(sys.argv[1]); F = []
while True:
    ok, f = c.read()
    if not ok: break
    F.append(f)
h, w = F[0].shape[:2]; N = 62
# film time -> clip time
hal = lambda t: np.interp(t, [0, .75, 1.25, 1.85, 2.05, 2.48], [.55, 1.30, 2.10, 2.70, 3.08, 3.51])
june = lambda t: np.interp(t, [0, 1.20, 2.48], [1.83, 3.03, 4.0])        # "Go." (clip 2.80) lands on .97
at = lambda t: F[min(int(round(t * 24)), len(F) - 1)]
m = np.zeros((h, w), np.float32)                                         # June's head, down to the collar
cv2.ellipse(m, (int(.717 * w), int(.215 * h)), (int(.093 * w), int(.235 * h)), 0, 0, 360, 1, -1)
m = cv2.GaussianBlur(m, (0, 0), w / 110)[..., None]
p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {w}x{h} -r 25 -i - -c:v libx264 -crf 10 -pix_fmt yuv420p'.split() + [sys.argv[2]], stdin=subprocess.PIPE)
S = []
for i in range(N):
    t = i / 25; o = (at(hal(t)) * (1 - m) + at(june(t)) * m).round().astype(np.uint8); p.stdin.write(o.tobytes())
    if i % 4 == 0: q = cv2.resize(o, (640, 360)); cv2.putText(q, f'{t:.2f}', (8, 28), 0, .9, (0, 0, 255), 2); S.append(q)
p.stdin.close(); p.wait()
if len(sys.argv) > 3: S += [S[-1] * 0] * (-len(S) % 4); cv2.imwrite(sys.argv[3], np.vstack([np.hstack(S[k:k + 4]) for k in range(0, len(S), 4)]))
