"""Fill the blank room screens. usage: launch_room_screens.py clips_dir panels_dir rvm.onnx shot out.mp4 [test]
Quads in 1280x720 units (scaled to the clip). Each screen: panel, TL TR BR BL, blur px, edge px.
UP_DIR=dir (env): cut-outs are still measured on the 720 clip, but painted on the upscaled clip of the same name."""
import os, cv2, numpy as np, subprocess, sys, onnxruntime as ort
D, P, RVM, shot, out = sys.argv[1:6]; test = len(sys.argv) > 6
W0 = 'wall'
S = {
 'login': ('clipB_v1_fix', 0, 1.125, [('bars', (167,496, 545,476, 545,806, 197,806), 3.2, 9), ('live', (955,478, 1400,460, 1400,806, 955,806), 3.2, 9)]),
 'perm': ('clipB_v1_fix', 1.125, 2.29, [(W0, (-320,-130, 1500,-130, 1500,446, -320,446), 9, 26)]),
 'pay': ('clipB_v1_fix', 2.29, 2.96, [(W0, (-120,-175, 1093,-175, 1093,253, -120,250), 4, 12), ('pays', (-90,413, 348,405, 362,695, -90,722), 1.6, 5), ('live', (379,401, 790,390, 800,690, 395,690), 1.6, 5),
    ('perm', (86,312, 215,312, 215,402, 92,402), 4, 9), ('traj', (-50,311, 73,311, 78,402, -50,402), 4, 9), ('bars', (606,287, 696,287, 696,354, 606,354), 4, 9)]),
 'wide': ('clipB_v1_fix', 2.96, 3.96, [(W0, (164.5,22.5, 822.5,24.5, 822.5,233.5, 164.5,233), .7, 3, 14.5), ('ooo', (278,459.5, 539,463, 526.5,622, 254,617.5), .7, 3),
    ('pays', (283,290.5, 390,291.5, 390,346, 283,347), .5, 3), ('live', (170,292, 280,292, 280,347, 170,350), .5, 3),
    ('bars', (690,292, 822,293.5, 822,354.5, 688.5,349.5), .5, 3), ('live', (827,293.8, 960.5,297.5, 957,360, 824,355), .5, 3), ('perm', (967.5,297.7, 1105,300, 1102,367, 965,361), .5, 3), ('traj', (1139.5,302, 1274,304.5, 1272,376.5, 1138,371), .5, 3),
    ('traj', (380,270.5, 430.5,270.5, 430.5,307, 380,306), .6, 3), ('perm', (663,285, 740,285, 740,324, 663,322), .6, 3), ('traj', (607,263.5, 686,263.5, 686,295, 607,293), .6, 3), ('live', (691,263.5, 771,263.5, 771,292, 691,290), .6, 3),
    ('bars', (843,265, 954,265, 954,281, 843,281), .6, 3), ('perm', (871,283, 953,283, 953,294, 871,293), .6, 3), ('live', (956,283, 1060,283, 1060,298, 956,297), .6, 3), ('pays', (1085,290, 1187,290, 1187,303, 1085,301), .6, 3),
    ('live', (574,255, 602,255, 602,277, 574,277), .6, 3), ('live', (447,256, 466,256, 466,278, 447,278), .6, 3), ('pays', (206,271, 217,271, 217,290, 206,290), .6, 3)]),
 'theo': ('clipC_v1', 3.0, 5.0, [(W0, (-120,-180, 595.5,-180, 595.5,283, -120,283), 3, 10), ('pays', (987,536, 1420,513, 1420,806, 971,806), 4, 12), ('perm', (125,383, 291,386, 291,511, 125,507), 2.2, 7), ('traj', (297,379, 359,378, 359,467, 297,469), 2.5, 7),
    ('bars', (452,374, 640,374, 640,470, 449,456), 2.2, 7), ('live', (889,423, 1138,426, 1136,560, 886,560), 2.2, 7), ('live', (-120,411, 54,411, 44,581, -120,586), 2.2, 7)]),
 'hal': ('clipF_v2', .5, 2.5, [('live', (-5,414, 272,414, 271,504, -5,505), 1.5, 5), ('pays', (-160,664, 64,664, 64,770, -160,770), 2, 6), ('live', (1047,643, 1420,640, 1420,850, 1047,850), 2, 6)]),
 'joy': ('clipF_v2', 2.5, 5.0, [('live', (-60,382, 132,385, 129,473, -60,479), 1, 4), ('traj', (720,291.5, 860,292.5, 860,339, 720,339), 1, 4), ('bars', (1180,403, 1345,409, 1345,503, 1180,498), 1, 4)]),
 'window': ('end_title', 0, 2.2, [('kkk', (773/1.5,714.5/1.5, 1002/1.5,722/1.5, 992.5/1.5,865/1.5, 750/1.5,854/1.5), .7, 4)]),
}
name, a, b, scr = S[shot]
# never paint here: (shot, screen index) -> polygon;  extra close-up matting passes per shot
HOLD = {('pay', 4): [(-5,335), (40,348), (90,398), (90,420), (-5,420)], ('theo', 5): [(930,560), (944,528), (962,511), (1285,494), (1285,725), (930,725)]}
CROP = {'wide': [(130,20,650,400), (420,60,620,330), (150,230,340,440), (690,200,800,310), (600,215,1280,420)], 'theo': [(60,190,480,520), (400,220,640,500)], 'perm': [(300,60,700,460), (900,240,1280,640)], 'login': [(0,120,520,720)], 'joy': [(0,250,640,610)]}
c = cv2.VideoCapture(f'{D}/{name}.mp4'); fps = c.get(5); F = []; i = 0
while True:
    ok, f = c.read()
    if not ok: break
    if a-1e-3 <= i/fps < b-1e-3: F.append(f)
    i += 1
def read(path):
    c = cv2.VideoCapture(path); G = []; i = 0
    while True:
        ok, f = c.read()
        if not ok: return G
        if a-1e-3 <= i/fps < b-1e-3: G.append(f)
        i += 1
U = read(f"{os.environ['UP_DIR']}/{name}.mp4") if os.environ.get('UP_DIR') else F
if len(U) < len(F): print('upscaled clip is shorter:', len(U), len(F)); F = F[:len(U)]
OH, OW = U[0].shape[:2]; Z = OW/F[0].shape[1]
big = lambda x: x if Z == 1 else cv2.resize(x, None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC)
H, W = F[0].shape[:2]; k = W/1280; print(shot, len(F), W, H, 'first', round(a*fps))
so = ort.SessionOptions(); so.intra_op_num_threads = 2; net = ort.InferenceSession(RVM, so, providers=['CPUExecutionProvider'])
def matte(box):
    x0, y0, x1, y1 = [int(v*k) for v in box]; rec = [np.zeros((1, 1, 1, 1), np.float32)]*4; o = []
    z = min(1., 1280/(x1-x0)) if box == (0, 0, 1280, 720) else 832/max(x1-x0, y1-y0); sz = (round((x1-x0)*z/16)*16, round((y1-y0)*z/16)*16)
    for f in [F[0]]*3+F:                                  # three warm-up frames for the recurrent matting
        x = cv2.resize(f[y0:y1, x0:x1], sz, interpolation=cv2.INTER_CUBIC)[..., ::-1].astype(np.float32).transpose(2, 0, 1)[None]/255
        _, p, *rec = net.run(None, {'src': x.copy(), **{f'r{j+1}i': r for j, r in enumerate(rec)}, 'downsample_ratio': np.float32([.4 if sz[0] > 1000 else .6])})
        m = np.zeros((H, W), np.float32); m[y0:y1, x0:x1] = cv2.resize(p[0, 0], (x1-x0, y1-y0)); o.append(m)
    return o[3:]
PEO = matte((0, 0, 1280, 720))
for bx in CROP.get(shot, []): PEO = [np.maximum(p, q) for p, q in zip(PEO, matte(bx))]
R = []; taken = np.zeros((H, W), np.uint8)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
for si, s in enumerate(scr):
    pn, q, bl, ed = s[:4]; bow = s[4] if len(s) > 4 else 0; q = np.float32(q).reshape(4, 2)*k
    im = cv2.imread(f'{P}/{pn}.png'); h, w = im.shape[:2]
    wpx = np.linalg.norm(q[1]-q[0]); im = cv2.GaussianBlur(im, (0, 0), max(.3, .42*w/wpx)) if wpx < w else im
    M = cv2.getPerspectiveTransform(q, np.float32([[0, 0], [w, 0], [w, h], [0, h]]))
    z = M[2, 0]*xx+M[2, 1]*yy+M[2, 2]; u = (M[0, 0]*xx+M[0, 1]*yy+M[0, 2])/z; v = (M[1, 0]*xx+M[1, 1]*yy+M[1, 2])/z
    if bow: sag = bow*k*(1-(2*u/w-1)**2)/(q[3, 1]-q[0, 1]); v = (v/h-sag)/(1-sag)*h
    u, v = np.float32(u), np.float32(v); u2, v2 = u, v
    if Z != 1:                                             # the same mapping on the output grid
        X, Y = (np.mgrid[0:OH, 0:OW][::-1].astype(np.float32)+.5)/Z-.5; z = M[2, 0]*X+M[2, 1]*Y+M[2, 2]
        u2, v2 = (M[0, 0]*X+M[0, 1]*Y+M[0, 2])/z, (M[1, 0]*X+M[1, 1]*Y+M[1, 2])/z
        if bow: sag = bow*k*(1-(2*u2/w-1)**2)/(q[3, 1]-q[0, 1]); v2 = (v2/h-sag)/(1-sag)*h
        im = cv2.imread(f'{P}/{pn}.png'); im = cv2.GaussianBlur(im, (0, 0), max(.3, .42*w/wpx/Z)) if wpx*Z < w else im
        u2, v2 = np.float32(u2), np.float32(v2)
    C = cv2.remap(im, u2, v2, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    C = cv2.GaussianBlur(C, (0, 0), bl*k*Z)*.92+np.float32([16, 13, 11])
    m = ((u > -2*w/wpx) & (u < w+2*w/wpx) & (v > -2*w/wpx) & (v < h+2*w/wpx)).astype(np.uint8)
    if (shot, si) in HOLD: cv2.fillPoly(m, [np.int32(np.array(HOLD[shot, si])*k)], 0)
    m[taken > 0] = 0; taken |= cv2.dilate(m, np.ones((9, 9)))      # nearer screens are listed first
    ys, xs = np.where(m); box = (max(0, ys.min()-40)//2*2, min(H, ys.max()+40)//2*2, max(0, xs.min()-40)//2*2, min(W, xs.max()+40)//2*2)
    # screen colour: typical bright pixel of this screen, over the shot
    px = np.concatenate([f[(m > 0) & (e < .05)] for f, e in list(zip(F, PEO))[::max(1, len(F)//6)]]).astype(np.float32)
    lum = px.mean(1); hi = px[lum > np.percentile(lum, 35)]; md = np.median(hi, 0); good = hi[np.abs(hi-md).max(1) < 14]; sc = good.mean(0) if len(good) > 50 else md
    R.append((C, m, box, sc, ed*k)); print(pn, sc.round().tolist())
N = len(F); pick = [0, N//2, N-1] if test else range(N)
if not test:
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{OW}x{OH}', '-r', str(fps), '-i', '-', '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
rng = np.random.default_rng(1)
for n in pick:
    f = F[n].astype(np.float32); o = U[n].astype(np.float32)
    for C, m, (y0, y1, x0, x1), sc, ed in R:
        fr = f[y0:y1, x0:x1]; pe = PEO[n][y0:y1, x0:x1]; mm = m[y0:y1, x0:x1]; g = cv2.GaussianBlur(fr, (0, 0), .8); g2 = cv2.GaussianBlur(fr, (0, 0), 1.6)
        # screen colour follows slow shading across the panel
        d = np.maximum(np.abs(g-sc).max(2), 2.2*np.abs((g2[..., 0]-g2[..., 2])-(sc[0]-sc[2]))); d3 = np.maximum(np.abs(g2-sc).max(2), 3*np.abs((g2[..., 0]-g2[..., 2])-(sc[0]-sc[2])))
        sure = cv2.morphologyEx((d3 < 10).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5))) if shot == 'wide' else 0*mm
        if sure.any(): _, lb, st, _ = cv2.connectedComponentsWithStats(sure); sure = ((lb > 0) & (st[lb, 4] > 300)).astype(np.uint8)
        pe = np.where(sure > 0, 0, pe); bg = ((d < 20) & (pe < .4)).astype(np.uint8); bg = cv2.morphologyEx(bg, cv2.MORPH_OPEN, np.ones((3, 3)))
        bgm = bg*mm; wt = cv2.GaussianBlur(bgm.astype(np.float32), (0, 0), 14*k)+1e-3
        loc = (cv2.GaussianBlur(fr*bgm[..., None], (0, 0), 14*k)+1e-3*sc)/wt[..., None]
        fgsure = (cv2.distanceTransform(1-bg, cv2.DIST_L2, 5) > ed*1.6).astype(np.uint8)
        if fgsure.any():
            _, lab = cv2.distanceTransformWithLabels(1-fgsure, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
            idx = np.zeros(lab.max()+1, int); fy, fx = np.where(fgsure); idx[lab[fy, fx]] = np.arange(len(fy)); near = cv2.GaussianBlur(fr, (0, 0), 1.2)[fy, fx][idx[lab]]; near = cv2.GaussianBlur(near, (0, 0), ed*.6)
        else: near = np.zeros_like(fr)
        df = loc-near; al = ((fr-near)*df).sum(2)/np.maximum((df**2).sum(2), 900)
        w = np.clip(np.abs(df).max(2)/45, 0, 1)                    # screen-coloured clothes: trust the people matte
        al = w*np.clip(al, 0, 1)+(1-w)*(1-pe); al[bg > 0] = 1; al[(fgsure > 0) & (w > .9)] = 0
        al = np.minimum(al, 1-np.clip((pe-.5)*2, 0, 1)); al = cv2.GaussianBlur(al, (0, 0), .6)*cv2.GaussianBlur(mm.astype(np.float32), (0, 0), .7)
        al, loc, near = big(np.float32(al)).clip(0, 1)[..., None], big(np.float32(loc)), big(np.float32(near))
        y0, y1, x0, x1 = (round(v*Z) for v in (y0, y1, x0, x1)); dst = o[y0:y1, x0:x1]
        res = np.clip(dst-al*loc, 0, 255); lim = (1-al)*(near+10)+2*(al > .02)      # no pale ring left from the old white screen
        o[y0:y1, x0:x1] = np.where(al > .01, np.minimum(res, np.maximum(lim, 0)), dst)+al*C[y0:y1, x0:x1]
    o = np.clip(o+rng.normal(0, .9, (OH, OW, 1)), 0, 255).astype(np.uint8)
    if test: cv2.imwrite(f'{out}_{n:03d}.png', o)
    else: pr.stdin.write(o.tobytes())
if not test: pr.stdin.close(); pr.wait()
