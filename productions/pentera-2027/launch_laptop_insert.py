"""Laptop inserts from still 08 with crisp UI. Free.
usage: python3 -I launch_laptop_insert.py still.png ui_dir out_fix.mp4 out_ok.mp4"""
import cv2, numpy as np, subprocess, sys
still, U, o1, o2 = sys.argv[1:5]; K = 4; im = cv2.imread(still)
big = cv2.resize(im, None, fx=K, fy=K, interpolation=cv2.INTER_LANCZOS4)
Q = np.float32([[705.8, 430.6], [1068.6, 431.2], [1077.2, 631.6], [701.4, 631.2]])*K
def scr(name):
    u = cv2.imread(f'{U}/{name}.png'); h, w = u.shape[:2]
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), Q); S = big.shape[1::-1]
    a = cv2.warpPerspective(np.full((h, w), 255, np.uint8), M, S, flags=cv2.INTER_AREA)
    a = (cv2.GaussianBlur(a, (0, 0), 1.5)/255.)[..., None]
    return (big*(1-a)+cv2.warpPerspective(u, M, S, flags=cv2.INTER_AREA)*a).astype(np.uint8)
def make(out, n, states, w0, w1):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1920x1080', '-r', '25', '-i', '-', '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    C = {s: scr(s) for _, s in states}
    for i in range(n):
        s = [s for f, s in states if i >= f][-1]; w = (w0+(w1-w0)*i/n)*K; k = 1920/w; cx, cy = 890*K, 541*K
        M = np.float32([[k, 0, 960-k*cx], [0, k, 540-k*cy]])
        p.stdin.write(cv2.warpAffine(C[s], M, (1920, 1080), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR).tobytes())
    p.stdin.close(); p.wait()
make(o1, 50, [(0, 'ttt'), (5, 'ktt'), (13, 'kkt'), (24, 'kkf')], 560, 520)     # 2.0 s
make(o2, 15, [(0, 'kkf'), (4, 'kkk')], 500, 492)                                # 0.6 s
