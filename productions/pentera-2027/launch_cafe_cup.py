"""Cafe clip (1080): white cup -> logo orange with a black lid. The hand stays in front of the cup.
usage: python3 -I launch_cafe_cup.py in.mp4 out.mp4 [debug.png]     frames 0-66 only (the film uses 18-66)."""
import cv2, numpy as np, subprocess, sys
src, out = sys.argv[1:3]; X0, Y0, CW, CH = 1160, 380, 760, 640; LAST = 66
c = cv2.VideoCapture(src); fps = c.get(5); F = []
while True:
    ok, f = c.read()
    if not ok: break
    F.append(f)
crop = lambda i: F[i][Y0:Y0+CH, X0:X0+CW].astype(np.float32)
gray = lambda a: a@np.array([.114, .587, .299], np.float32)
lr = lambda a: np.log((a[..., 2]+4)/(a[..., 0]+4))
plate = np.median([crop(i) for i in range(4, 40, 3)], 0).astype(np.float32)
S = 4; off = np.array([170, 150])
low = [(728,264),(690,273),(620,281),(530,286),(430,286),(330,281),(230,270),(160,255),(124,241)]
lid = [(155,75),(180,60),(230,46),(300,38),(390,36),(480,42),(560,53),(630,70),(680,88),(705,108),(712,150),(716,178),(738,182),(752,195),(753,210),(750,222),(760,235),(765,250),(755,258)]+low+[(98,232),(90,218),(92,205),(103,188),(100,170),(102,152),(115,138),(140,128),(148,105)]
body = low[::-1]+[(628,935),(615,950),(580,965),(520,978),(450,985),(410,987),(330,983),(260,965),(212,940),(187,862)]
def poly(p, grow=0):
    m = np.zeros((CH*S, CW*S), np.uint8); cv2.fillPoly(m, [np.int32(((np.float32(p)/3+off)*S).round())], 1)
    if grow: m = (cv2.dilate if grow > 0 else cv2.erode)(m, np.ones((abs(grow)*2*S+1,)*2))
    return m
def refine(m0, sure):                              # snap the outer edge to the picture inside a 4 px band
    big = cv2.resize(plate, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC).clip(0, 255).astype(np.uint8)
    y, x = np.where(m0); a, b, l, r = y.min()-60, y.max()+60, x.min()-60, x.max()+60; k = np.ones((2*3*S+1,)*2)
    g = np.full(m0.shape, cv2.GC_BGD, np.uint8); g[cv2.dilate(m0, k) > 0] = cv2.GC_PR_BGD; g[m0 > 0] = cv2.GC_PR_FGD; g[cv2.erode(m0, k) > 0] = cv2.GC_FGD; g[cv2.dilate(m0, np.ones((16*S+1,)*2)) == 0] = cv2.GC_BGD
    q = g[a:b, l:r].copy(); cv2.grabCut(big[a:b, l:r], q, None, np.zeros((1, 65)), np.zeros((1, 65)), 3, cv2.GC_INIT_WITH_MASK)
    o = np.zeros_like(m0); o[a:b, l:r] = (q == 1) | (q == 3); return cv2.medianBlur(o, 4*S+1)
allp = poly(lid) | poly(body); fg = allp
hand_low = np.zeros_like(fg); hand_low[int((855/3+off[1])*S):, :int((440/3+off[0])*S)] = 1            # fingers cover this corner in the plate: keep the drawn shape there
ref = refine(allp, None); print('edge refinement changed', round(float((ref != fg).sum())/S/S), 'px of', int(fg.sum()/S/S)); fg = np.where(hand_low, fg, ref).astype(np.uint8)
# the sides of a paper cup are straight: fit a line to the measured edge of every row
ys = np.arange(255*S, 400*S, 3); cols = [np.where(ref[y])[0] for y in ys]
def line(v):
    k = np.polyfit(ys, v, 1)
    for _ in range(6): e = np.abs(np.polyval(k, ys)-v); ok = e <= max(1.5, np.median(e)*1.8); k = np.polyfit(ys[ok], v[ok], 1)
    return k
kl, kr = line(np.array([c_[0] for c_ in cols])), line(np.array([c_[-1] for c_ in cols]))
yy, xx = np.mgrid[:CH*S, :CW*S]; fl = np.interp(np.arange(CW*S), (np.float32(low)[::-1][:, 0]/3+off[0])*S, (np.float32(low)[::-1][:, 1]/3+off[1])*S)
below = yy > fl[None]+2*S; fg = np.where(below, ((xx >= np.polyval(kl, yy)-S*.4) & (xx <= np.polyval(kr, yy)+S*.4) & (cv2.dilate(allp, np.ones((8*S+1,)*2)) > 0) & ((yy < 440*S) | (cv2.dilate(allp, np.ones((4*S+1,)*2)) > 0))).astype(np.uint8), cv2.dilate(fg, np.ones((S+3,)*2)))
up = np.zeros_like(fg); lb = np.float32(low)[::-1]; xs = np.arange(CW*S); yb = np.interp(xs, (lb[:, 0]/3+off[0])*S, (lb[:, 1]/3+off[1])*S, left=(258/3+off[1])*S, right=(262/3+off[1])*S)
up = (np.arange(CH*S)[:, None] < yb[None]).astype(np.uint8)
down = lambda m: cv2.GaussianBlur(cv2.resize(m.astype(np.float32), (CW, CH), interpolation=cv2.INTER_AREA), (0, 0), .7)
AL, AB = down(fg*up), down(fg*(1-up))
# clean shading of the cup (fingers in the corner filled from the side)
L = gray(plate); hole = np.zeros((CH, CW), np.uint8); hole[425:, :330] = 1
fillc = plate.copy()
for y in range(425, CH):                           # the corner under the fingers: repeat the clean row above, shifted along the slanted side
    d = int(round((y-424)*kl[0])); row = np.roll(plate[424], d, 0); fillc[y, :330] = row[:330]
fillc = np.where(cv2.GaussianBlur(hole.astype(np.float32), (0, 0), 3)[..., None] > .01, cv2.GaussianBlur(fillc, (0, 0), 3), fillc); L = cv2.GaussianBlur(gray(fillc), (0, 0), .8)
ref_b = np.percentile(L[AB > .95], 85); q = L[AL > .95]; lo, hi = np.percentile(q, [2, 99]); O = np.array([0, 100, 254], np.float32)
sb = np.clip(L/ref_b, 0, 1.12)[..., None]; new_b = 255*np.clip((O/255)**2.2*sb**2.2*.97+.012*sb, 0, 1)**(1/2.2)
t = np.clip((L-lo)/(hi-lo), 0, 1.1); new_l = (16+74*t**2.2)[..., None]*np.array([1, 1, 1.05], np.float32)
# top line of the hand, marked by eye on the original frames: the sunlit skin has almost the colour of the cup. x limit: finger gaps start there
HT = {44: [(200,362),(232,357),(242,361),(255,374),(270,379),(283,386),(300,395),(312,405),(320,415)],
 46: [(180,342),(210,348),(235,344),(250,341),(262,347),(275,353),(288,362),(293,378),(300,383),(310,395),(320,415)],
 47: [(180,340),(200,333),(230,332),(245,333),(255,325),(266,323),(280,332),(300,342),(313,353),(316,368),(325,373),(335,383),(340,400)],
 48: [(200,325),(230,317),(250,316),(270,311),(283,309),(300,317),(325,324),(342,335)],
 49: [(200,305),(225,297),(250,296),(275,294),(300,290),(315,298),(340,306),(360,318)],
 50: [(200,293),(225,284),(250,284),(280,281),(300,278),(320,275),(340,281),(365,289),(380,298)],
 52: [(180,283),(200,278),(220,270),(240,262),(260,257),(280,256),(300,258),(320,257),(340,255),(350,253),(365,256),(385,260),(400,266)],
 54: [(180,272),(205,266),(225,259),(245,254),(265,246),(280,243),(295,243),(320,245),(335,247),(342,243),(360,240),(375,239),(400,243)],
 56: [(180,270),(205,265),(225,259),(240,254),(260,244),(280,238),(300,236),(312,238),(330,239),(350,235),(375,231),(400,233)],
 58: [(180,265),(205,263),(220,260),(240,257),(260,248),(280,241),(300,237),(315,237),(340,235),(360,231),(385,228),(410,228)],
 60: [(190,268),(225,264),(240,259),(260,250),(280,243),(295,241),(305,239),(320,237),(345,234),(365,230),(385,227),(410,228)],
 62: [(220,250),(228,258),(237,264),(245,259),(260,252),(275,246),(290,242),(302,243),(310,239),(330,236),(350,232),(370,226),(390,223),(410,223)],
 64: [(225,250),(232,256),(241,260),(255,254),(270,248),(285,241),(300,239),(310,237),(325,234),(345,230),(365,225),(385,221),(410,222)],
 65: [(225,238),(231,246),(238,252),(250,246),(265,240),(280,235),(295,229),(305,231),(312,228),(330,223),(350,220),(375,216),(400,216)],
 66: [(220,213),(228,224),(236,234),(250,230),(265,225),(280,219),(295,212),(305,211),(315,207),(335,202),(360,198),(385,195),(410,198)]}
XL = {44: 330, 46: 255, 47: 262, 48: 240, 49: 270, 50: 285, 52: 308, 54: 316, 56: 320, 58: 330, 60: 335, 62: 340, 66: 345}
def handline(i):
    i = max(i, 44); ks = sorted(HT); a = max(k for k in ks if k <= i); b = min(k for k in ks if k >= i); u = (i-a)/max(b-a, 1); x = np.arange(CW)
    g = lambda k: np.interp(x, *np.float32(HT[k]).T); return g(a)*(1-u)+g(b)*u+80, float(np.interp(i, sorted(XL), [XL[k] for k in sorted(XL)]))
# movement of the cup, measured on the lid
t0 = gray(plate)[165:255, 185:440].astype(np.uint8); M = {}
for i in range(LAST+1):
    if i <= 61: M[i] = np.float32([[1, 0, 0], [0, 1, 0]]); continue
    r = cv2.matchTemplate(gray(crop(i)).astype(np.uint8), t0, cv2.TM_CCOEFF_NORMED); _, v, _, p = cv2.minMaxLoc(r); dx, dy = p[0]-185, p[1]-165
    A = np.float32([[1, 0, dx], [0, 1, dy]]); w = np.zeros((CH, CW), np.uint8); w[155:270, 180:445] = 255
    g0, g1 = gray(plate), gray(crop(i))
    try: v, A = cv2.findTransformECC(g0, g1, A, cv2.MOTION_EUCLIDEAN, (3, 80, 1e-5), w, 5)
    except cv2.error: pass
    M[i] = A; print(i, 'cup shift', A[:, 2].round(1).tolist(), 'match', round(v, 3))
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1920x1080', '-r', str(fps), '-i', '-', '-i', src, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '13', '-pix_fmt', 'yuv420p', '-c:a', 'copy', out], stdin=subprocess.PIPE)
dbg = []
for i, f in enumerate(F):
    if i <= LAST:
        a = crop(i); wp = lambda z: cv2.warpAffine(z, M[i], (CW, CH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        al, ab, nb, nl, pc, sh = (wp(z) for z in (AL, AB, new_b, new_l, fillc, L)) if i > 61 else (AL, AB, new_b, new_l, fillc, L)
        if i > 62:                                 # motion blur of the lift
            v = M[i][:, 2]-M[i-1][:, 2]; n = int(max(abs(v).max()*.55, 1))
            if n > 1:
                k = np.zeros((n*2+1,)*2, np.float32); cv2.line(k, tuple(int(round(n-v[j]*.275)) for j in (0, 1)), tuple(int(round(n+v[j]*.275)) for j in (0, 1)), 1.); k /= k.sum()
                al, ab, nb, nl = (cv2.filter2D(z, -1, k) for z in (al, ab, nb, nl))
        A3 = cv2.GaussianBlur(a, (0, 0), .7); dl = lr(A3)-np.minimum(lr(cv2.GaussianBlur(pc, (0, 0), 1.5)), .36); shc = sh.copy(); shc[430:] = np.maximum(sh, cv2.dilate(sh*(ab > .95), np.ones((15, 15))))[430:]*(ab[430:] > .95)+sh[430:]*(ab[430:] <= .95)      # ignore the dark contact line under the cup
        dg = np.log((gray(A3)+6)/(shc+6))
        hand = np.maximum(np.clip((dl-.07)/.17, 0, 1), np.clip((np.abs(dg)-.16)/.2, 0, 1))
        hy, xl = handline(i); d = np.arange(CH)[:, None]-hy[None]; w = 3. if 46 <= i <= 51 or i > 64 else 1.5
        hand = np.where(d < -4*w/1.5, 0, hand)      # above the hand it is always cup
        gap = (np.arange(CW)[None] > xl) & (d > 12); hand = np.where(gap, np.maximum(np.clip((dl-.24)/.12, 0, 1), np.clip((-dg-.08)/.14, 0, 1)), hand)      # between the fingers: skin is darker than the cup
        core = cv2.morphologyEx((hand > .5).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3))); hand = hand*cv2.dilate(core, np.ones((7, 7)))      # drop single noisy pixels
        side = np.clip((xl-np.arange(CW))/8, 0, 1)[None]; line_ = np.clip(d/(2*w)+.5, 0, 1); hand = hand*(1-side)+line_*side
        if i >= 62: k2 = np.arange(CW)[None] > 318; hand = np.where(k2 & (d > 6) & (np.arange(CH)[:, None] < 458), 1, hand)      # fingers closed around the cup
        rat = np.clip(gray(a)/np.maximum(sh, 1), .7, 1.15)[..., None]; rat = 1+(rat-1)*(1-hand[..., None])
        vis = (1-hand)[..., None]; bb = ab[..., None]*vis; ll = al[..., None]*(vis if i > 200 else 1)
        o = a+bb*(nb*rat-a)                         # soft edges keep their share of finger colour
        o = o+ll*(nl*rat-o); f[Y0:Y0+CH, X0:X0+CW] = o.clip(0, 255).astype(np.uint8)
        if i in (24, 47, 48, 49, 50, 51, 52, 54, 55, 57, 62, 65): dbg.append(f[Y0+80:Y0+560, X0+90:X0+550].copy())
    p.stdin.write(f.tobytes())
p.stdin.close(); p.wait()
if len(sys.argv) > 3: cv2.imwrite(sys.argv[3], np.vstack([np.hstack(dbg[j:j+4]) for j in (0, 4, 8)]))
