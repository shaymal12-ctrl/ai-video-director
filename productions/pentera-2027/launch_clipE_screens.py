"""Cafe clip: content on the phone and the card reader, both switch on the 'ding'.
usage: python3 -I launch_clipE_screens.py in.mp4 dir_with_pngs out.mp4 ding_s [upscaled.mp4]
Masks and tracking always come from in.mp4; with upscaled.mp4 the picture and the screens are drawn at its size."""
import cv2, numpy as np, subprocess, sys
src, W, out, ding = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
c = cv2.VideoCapture(src); fps = c.get(5); F = []
while True:
    ok, f = c.read()
    if not ok: break
    F.append(f)
S = {n: cv2.imread(f'{W}/{n}.png').astype(np.float32) for n in ('ph0', 'ph', 'rd0', 'rd')}
UP = None
if len(sys.argv) > 5:
    c = cv2.VideoCapture(sys.argv[5]); UP = []
    while True:
        ok, f = c.read()
        if not ok: break
        UP.append(f)
    assert len(UP) == len(F), (len(UP), len(F))
OH, OW = (UP or F)[0].shape[:2]; Z = OW/F[0].shape[1]
def fit(a):
    if Z == 1: return a
    a = cv2.GaussianBlur(cv2.resize(a, (OW, OH), interpolation=cv2.INTER_CUBIC), (0, 0), 3.2)      # round off the 720 pixel steps, then sharpen the edge again
    return np.clip((a-.5)*2.6+.5, 0, 1)[..., None]
def grey(f):
    h = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); return ((h[..., 1] < 40) & (h[..., 2] > 150)).astype(np.uint8)*255
def comp(f, pt, rad=70):
    n, l, st, ce = cv2.connectedComponentsWithStats(cv2.morphologyEx(grey(f), cv2.MORPH_OPEN, np.ones((3, 3))))
    b = [i for i in range(1, n) if 60 < st[i, 4] < 16000 and np.hypot(*(ce[i]-pt)) < rad]
    if not b: return None, None
    i = max(b, key=lambda i: st[i, 4]); return (l == i).astype(np.uint8), ce[i]
def quad(m):
    k = cv2.convexHull(max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)); e = 1.
    while len(cv2.approxPolyDP(k, e, True)) > 4: e += .3
    q = cv2.approxPolyDP(k, e, True)[:, 0].astype(np.float32)
    return q if len(q) == 4 else None
def order(q, kind):
    if kind == 'rd': d = q[:, 0]-q[:, 1]; return np.float32([q[q.sum(1).argmin()], q[d.argmax()], q[q.sum(1).argmax()], q[d.argmin()]])
    o = q[q[:, 1].argsort()]; t = o[:2][o[:2, 0].argsort()]; u = o[2:][o[2:, 0].argsort()]; return np.float32([t[0], t[1], u[1], u[0]])
# reader: fixed on the counter, quad measured on the free frames at the end and at 2.2-2.5 s
RQ = []
for i in list(range(50, 58))+list(range(86, len(F)-1)):
    m, _ = comp(F[i], np.array([765, 475])); q = quad(m) if m is not None else None
    if q is not None: RQ.append(order(q, 'rd'))
RQ = np.array(RQ); print('reader quads', len(RQ), 'spread px', (RQ.max(0)-RQ.min(0)).max().round(1)); RQ = np.median(RQ, 0)
# phone
PQ, PM, pt, last = {}, {}, np.array([660., 415.]), None
for i, f in enumerate(F):
    if i > 61: break                          # behind the shoulder from here on
    if last is not None:                      # only look near the last phone position (keeps window glare out)
        near = np.zeros(f.shape[:2], np.uint8); v = PQ[i-1]-PQ[i-2] if i > 1 else 0
        cv2.fillConvexPoly(near, np.int32(PQ[i-1]+v), 1); near = cv2.dilate(near, np.ones((25, 25)))
        f = f*near[..., None]
    m, ce = comp(f, pt, 90)
    if m is None: print('phone gone at', round(i/fps, 2)); break
    ref = 8200 if last is not None else 0; q = quad(m)
    full = q is not None and m.sum() > ref
    if full: last = order(q, 'ph'); PQ[i] = last
    else:                                     # partly behind the shoulder: keep the shape, follow the far right corner
        y, x = np.where(m); k = (x-y*.3).argmax(); far = np.float32([x[k], y[k]]); PQ[i] = last+(far-last[1])
    lim = np.zeros(m.shape, np.uint8); cv2.fillConvexPoly(lim, np.int32(np.round(PQ[i])), 1)
    if i > 53: m = m*cv2.dilate(lim, np.ones((7, 7)))   # never paint outside the phone
    PM[i] = m; pt = ce
    if i % 6 == 0 or not full: print(f'{i/fps:.2f}', int(m.sum()), full, PQ[i].round().tolist())
ks = sorted(PQ); A = np.array([PQ[k] for k in ks]); B = np.pad(A, ((1, 1), (0, 0), (0, 0)), mode='edge'); A = (B[:-2]+2*B[1:-1]+B[2:])/4
PQ = dict(zip(ks, A)); H, WW = F[0].shape[:2]; K = 2
def put(b, s, q, al, lum):
    h, w = s.shape[:2]; c0 = q.mean(0); q = c0+(q-c0)*1.012
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(q*K*Z))
    g = cv2.warpPerspective(cv2.GaussianBlur(s, (0, 0), 2.2/Z), M, (OW*K, OH*K), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    g = cv2.resize(g, (OW, OH), interpolation=cv2.INTER_AREA)
    al = fit(al); return b*(1-al)+(g*.90*lum+12)*al
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{OW}x{OH}', '-r', str(fps), '-i', '-', '-i', src, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-c:a', 'copy', out], stdin=subprocess.PIPE)
poly = np.zeros((H, WW), np.uint8); cv2.fillConvexPoly(poly, np.int32(np.round(RQ.mean(0)+(RQ-RQ.mean(0))*1.03)), 1)
RQ_FULL = poly.copy(); RQ_IN = cv2.erode(poly, np.ones((25, 25)))
for i, f in enumerate(F):
    b = (UP[i] if UP else f).astype(np.float32); u = float(i >= round(ding*fps))
    ref = np.median(F[92][RQ_IN > 0], 0)
    gg = (np.abs(f.astype(np.float32)-ref).max(2) < 26).astype(np.uint8) if i > 60 else grey(f)//255
    g = cv2.morphologyEx(gg*poly, cv2.MORPH_OPEN, np.ones((3, 3))); pm = PM.get(i)
    if pm is not None: g = g*(1-cv2.dilate(pm, np.ones((5, 5))))
    n, l, st, _ = cv2.connectedComponentsWithStats(g)
    for j in range(1, n):
        if st[j, 4] < (120 if i <= 60 else 500): g[l == j] = 0
    if 66 < i < 84:                           # the sleeve passes: keep only the smooth, solid part of the screen
        fl = cv2.GaussianBlur(f, (0, 0), 1).astype(np.float32); d = np.abs(fl-ref).max(2)
        gm = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32); sd = np.sqrt(np.maximum(cv2.blur(gm*gm, (5, 5))-cv2.blur(gm, (5, 5))**2, 0))
        core = cv2.morphologyEx(((d < 13) & (sd < 2.6)).astype(np.uint8)*RQ_FULL, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
        n, l, st, _ = cv2.connectedComponentsWithStats(core)
        for j in range(1, n):
            if st[j, 4] < 110: core[l == j] = 0
        ok_ = poly*((d < 17) | (cv2.erode(poly, np.ones((9, 9))) == 0)*(d < 60)).astype(np.uint8); g = core
        for _ in range(40 if 74 < i < 77 else 6): g = cv2.dilate(g, np.ones((3, 3)))*ok_
    if i == 74:                               # one frame by hand: straight sleeve edge
        g = np.zeros_like(g); cv2.fillPoly(g, [np.int32([[640, 385], [741, 408], [736, 436], [726, 462], [712, 484], [694, 508], [682, 540], [640, 540]])], 1); g = g*poly
    g = cv2.morphologyEx(g, cv2.MORPH_CLOSE, np.ones((5, 5)))
    al = cv2.GaussianBlur(cv2.dilate(g, np.ones((3, 3))).astype(np.float32), (0, 0), .8)[..., None]
    b = put(b, S['rd0']*(1-u)+S['rd']*u, RQ, al, 1.)
    if pm is not None:
        al = cv2.GaussianBlur(cv2.dilate(cv2.morphologyEx(pm, cv2.MORPH_CLOSE, np.ones((5, 5))), np.ones((3, 3))).astype(np.float32), (0, 0), .8)[..., None]
        b = put(b, S['ph0']*(1-u)+S['ph']*u, PQ[i], al, 1.)
    p.stdin.write(np.clip(b, 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
