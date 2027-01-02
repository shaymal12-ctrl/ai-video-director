"""Lengthen the straight-logo moment: slow only the clean-sky frames, add a small push-in and engine vibration.
usage: launch_clipD_hold.py slow raw.mp4 slow.mp4 -> launch_logo_track.py -> launch_clipD_hold.py move logo.mp4 out.mp4 (silent)"""
import cv2, numpy as np, subprocess, sys
c = cv2.VideoCapture(sys.argv[2]); F = []
while True:
    ok, f = c.read()
    if not ok: break
    F.append(f)
H, W = F[0].shape[:2]; K = W/1280      # works on the 720 clip and on the 1080 upscale
a, b, k = 81, 85, 4
idx = list(range(a))+[a+i/k for i in range((b-a)*k)]+list(range(b, len(F)))
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-c:v', 'libx264', '-crf', '10', '-pix_fmt', 'yuv420p', sys.argv[3]], stdin=subprocess.PIPE)
move = sys.argv[1] == 'move'
if move: idx = list(range(len(F)))
n0 = 76; N = len(idx)
for n, i in enumerate(idx):
    j = int(i); w = i-j; f = F[j] if w == 0 else cv2.addWeighted(F[j], 1-w, F[j+1], w, 0)
    if move and n > n0:
        e = (n-n0)/(N-n0); e = e*e*(3-2*e); z = 1+.05*e; q = min(1, (n-n0)/6)
        dx, dy = q*(.8*np.sin(n*2.1)+.6*np.sin(n*3.7)), q*(.9*np.sin(n*2.6+1)+.5*np.sin(n*4.3))
        M = np.float32([[z, 0, K*(560*(1-z)+dx)], [0, z, K*(360*(1-z)+dy)]])
        f = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); print(N, N/24)
