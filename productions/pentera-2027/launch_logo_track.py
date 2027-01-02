"""Lay the original logo along the rocket's orange body, frame by frame (perspective-correct).
usage: python3 -I launch_logo_track.py in.mp4 logo.png out.mp4 [upscaled.mp4]   (tracks on in.mp4, paints on the upscaled frames)
Per frame: orange mask -> axis -> straight-line fit of both edges -> logo quad fixed to the TOP of the orange body."""
import cv2, numpy as np, subprocess, sys
src, logo, out = sys.argv[1:4]
FILL, GAP = .70, .55                      # logo height / body width; gap to the white cone, in body widths
c = cv2.VideoCapture(src); fps = c.get(5); F = []
while True:
    ok, f = c.read()
    if not ok: break
    F.append(f)
L = cv2.imread(logo, cv2.IMREAD_UNCHANGED); ys, xs = np.where(L[..., 3] > 8)
L = L[ys.min():ys.max()+1, xs.min():xs.max()+1].astype(np.float32); lh, lw = L.shape[:2]
par, masks, prev = [], [], -90.
for f in F:
    h = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); m = cv2.inRange(h, (4, 120, 90), (22, 255, 255))
    m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9))), cv2.MORPH_CLOSE, np.ones((15, 15)))
    # the body is the orange blob with the best contact with the picture of the last frame: pick the largest long one
    cs = [k for k in cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0] if cv2.contourArea(k) > 4000]
    def rate(k):
        a, b = sorted(cv2.minAreaRect(k)[1]); return cv2.contourArea(k)*min(b/a, 5)*(cv2.contourArea(k)/(a*b))**2
    k = max(cs, key=rate); mm = np.zeros(m.shape, np.uint8); cv2.drawContours(mm, [k], -1, 255, -1); masks.append(mm)
    pt = np.argwhere(mm)[:, ::-1].astype(np.float32)[::3]
    q = cv2.boxPoints(cv2.minAreaRect(k)); e = [q[1]-q[0], q[2]-q[1]]; e = max(e, key=np.linalg.norm)
    a = np.degrees(np.arctan2(e[1], e[0]))
    a = min((a+180*n for n in (-2, -1, 0, 1, 2)), key=lambda z: abs(z-prev))
    for _ in range(3):                    # refine: axis = middle line between both edges
        r = np.radians(a); u = np.array([np.cos(r), np.sin(r)]); v = np.array([-u[1], u[0]])
        s, t = pt@u, pt@v; top = np.percentile(s, 99.7); W = np.percentile(t, 95)-np.percentile(t, 5)
        B = []
        for x in np.arange(top-4.6*W, top-.35*W, 5):
            z = t[(s > x) & (s < x+5)]
            if len(z) > 8: B.append((x+2.5, z.min(), z.max()))
        B = np.array(B); lo = np.polyfit(B[:, 0]-top, B[:, 1], 1); hi = np.polyfit(B[:, 0]-top, B[:, 2], 1)
        for _ in range(2):
            g = (abs(np.polyval(lo, B[:, 0]-top)-B[:, 1]) < 5) & (abs(np.polyval(hi, B[:, 0]-top)-B[:, 2]) < 5)
            if g.sum() > 10: lo = np.polyfit(B[g, 0]-top, B[g, 1], 1); hi = np.polyfit(B[g, 0]-top, B[g, 2], 1)
        a += np.degrees(np.arctan((lo[0]+hi[0])/2))
    prev = a; o = u*top+v*(lo[1]+hi[1])/2
    par.append([o[0], o[1], a, hi[1]-lo[1], hi[0]-lo[0]])
par = np.array(par); S = par.copy()
for j in range(5):
    n = 5; S[:, j] = np.convolve(np.pad(np.array([np.median(np.pad(par[:, j], 1, mode='edge')[i:i+3]) for i in range(len(par))]), n//2, mode='reflect', reflect_type='odd'), np.array([1, 2, 3, 2, 1])/9, 'valid')
for t in range(0, len(F), 8): print(f"{t/fps:.2f}", S[t].round(2).tolist())
print("max raw-smooth gap px", abs(par-S)[:, :2].max(0).round(1), "deg", abs(par-S)[:, 2].max().round(2))
h, w = F[0].shape[:2]
if len(sys.argv) > 4:
    c = cv2.VideoCapture(sys.argv[4]); F = []
    while True:
        ok, f = c.read()
        if not ok: break
        F.append(f)
    assert len(F) == len(S), (len(F), len(S)); z = F[0].shape[1]/w; h, w = F[0].shape[:2]; S[:, [0, 1, 3]] *= z
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', str(fps), '-i', '-', '-i', src, '-map', '0:v', '-map', '1:a?', '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', '-c:a', 'copy', out], stdin=subprocess.PIPE)
for f, (ox, oy, a, wd, tp) in zip(F, S):
    r = np.radians(a); u = np.array([np.cos(r), np.sin(r)]); v = np.array([-u[1], u[0]]); o = np.array([ox, oy])
    s1 = -GAP*wd; hh = lambda s: FILL*(wd+tp*s)
    ln = lw/lh*FILL*wd; ln = lw/lh*hh(s1-ln/2); s0 = s1-ln
    Q = np.float32([o+u*s0-v*hh(s0)/2, o+u*s1-v*hh(s1)/2, o+u*s1+v*hh(s1)/2, o+u*s0+v*hh(s0)/2])
    k = lh/hh(s0); l = cv2.GaussianBlur(L, (0, 0), k*.42) if k > 1.2 else L
    A = cv2.getPerspectiveTransform(np.float32([[0, 0], [lw, 0], [lw, lh], [0, lh]]), Q)
    g = cv2.warpPerspective(l, A, (w, h), flags=cv2.INTER_LINEAR); al = g[..., 3:]/255*.96
    f = np.clip(f*(1-al)+g[..., :3]*al, 0, 255).astype(np.uint8); p.stdin.write(f.tobytes())
p.stdin.close(); p.wait()
