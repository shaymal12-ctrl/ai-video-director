"""Roll call clip: (1) control room behind the Permissions operator instead of the grey sheet backdrop,
(2) Theo keeps his lips closed while Hal speaks, (3) tighter timing. Free.
usage: python3 -I launch_clipB_fix.py in.mp4 out.mp4 workdir"""
import cv2, numpy as np, subprocess, sys
src, out, W = sys.argv[1:4]; c = cv2.VideoCapture(src); F = []
while True:
    ok, f = c.read()
    if not ok: break
    F.append(f)
FPS, P0, P1, T1 = 24, 38, 69, 91      # Permissions 38-68, Theo 69-90, room 91-
h, w = F[0].shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); X, Y = xx/w, yy/h
# new background: the soft room behind Theo, mirrored
room = F[71][40:376, 0:598][:, ::-1]; room = cv2.GaussianBlur(cv2.resize(room, (w, h), interpolation=cv2.INTER_CUBIC), (0, 0), 7).astype(np.float32)
A = np.stack([np.ones_like(X), X, Y, X*Y, X*X, Y*Y, X**3], -1)
def matte(f):
    f = f.astype(np.float32); sat = f.max(2)-f.min(2)
    # the backdrop: left strip is brighter, so fit only x>150 and treat the strip separately
    k = np.zeros((h, w), bool); k[:230, 150:540] = 1; k[230:560, 150:300] = 1; k[:420, 1070:] = 1; k[230:480, 300:520] = 1; k[420:560, 1200:] = 1
    k &= sat < 22; bg = np.zeros_like(f)
    for ch in range(3): bg[..., ch] = A@np.linalg.lstsq(A[k], f[..., ch][k], rcond=None)[0]
    d = np.abs(cv2.GaussianBlur(f, (0, 0), .7)-bg).max(2); d[:, :150] = 0
    s = (d > 24).astype(np.uint8); s = cv2.morphologyEx(s, cv2.MORPH_CLOSE, np.ones((7, 7)))
    n, l, st, _ = cv2.connectedComponentsWithStats(s); s = (l == 1+st[1:, 4].argmax()).astype(np.uint8)
    pad = cv2.copyMakeBorder(s, 1, 0, 1, 1, cv2.BORDER_CONSTANT, value=0); inv = 1-pad; ff = inv.copy(); cv2.floodFill(ff, None, (0, 0), 2)
    s = ((ff != 2)[1:, 1:-1]).astype(np.uint8)
    gap = ((d < 20) & (sat < 22)).astype(np.uint8); gap[:, 665:] = 0; gap[:, :570] = 0; gap[:120] = 0; gap[470:] = 0
    gap = cv2.morphologyEx(gap, cv2.MORPH_OPEN, np.ones((3, 3))); s = s*(1-gap)
    core = cv2.erode(s, np.ones((13, 13))); near = cv2.dilate(s, np.ones((9, 9)))
    a = np.clip((d-16)/34, 0, 1); a = np.where(core > 0, 1, a)*near; a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), .7)[..., None]
    fg = np.clip((f-(1-a)*bg)/np.maximum(a, .15), 0, 255); fg = np.where(a > .97, f, fg)
    inn = cv2.erode(s, np.ones((11, 11))).astype(np.float32)[..., None]
    fill = cv2.GaussianBlur(fg.astype(np.float32)*inn, (0, 0), 6)/np.maximum(cv2.GaussianBlur(inn, (0, 0), 6)[..., None], .02)
    lum = lambda q: q.mean(2, keepdims=True)
    rim = (1-inn)*(lum(fg) > lum(fill)+12)*(cv2.GaussianBlur(inn, (0, 0), 6)[..., None] > .03)
    rim = cv2.GaussianBlur(rim.astype(np.float32), (0, 0), .8)[..., None]
    fg = fg*(1-.8*rim)+fill*.8*rim
    return fg, a
N = {}
for i in range(P0, P1):
    fg, a = matte(F[i]); fg = np.clip(fg*np.float32([1.05, 1.03, 1.03])+3, 0, 255)
    N[i] = np.clip(fg*a+room*(1-a), 0, 255).astype(np.uint8)
get = lambda i: N.get(i, F[i])
# picture order (frame numbers) 
login = list(range(0, 9))+list(range(17, 35)); perm = list(range(40, 68)); theo = [84, 83, 82, 81, 80, 80, 81, 82, 83, 84]+list(range(85, 91)); wide = list(range(91, len(F)-1))
seq = login+perm+theo+wide
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', '24', '-i', '-', '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', W+'/b_sil.mp4'], stdin=subprocess.PIPE)
for i in seq: p.stdin.write(get(i).tobytes())
p.stdin.close(); p.wait()
t1, t2, t3 = len(login)/24, len(login+perm)/24, len(login+perm+theo)/24; L = len(seq)/24
# sound: every line is moved on its own over a continuous room tone
go1 = (17-2-8)/24                                       # frames removed inside Login
seg = [(0.0, 0.66, 0.0), (0.98, 1.50, .98-17/24+9/24), (1.66, 2.86, t1+1.66-40/24), (3.04, 3.46, t2-.10), (3.52, 3.76, t2+10/24+3.52-85/24), (3.79, 6.0, t3+3.79-91/24)]
SR = 48000
au = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32).reshape(-1, 2)
mix = np.zeros((int(L*SR), 2), np.float32); cover = np.zeros(len(mix), np.float32)
for a, b, at in seg:
    x = au[int(a*SR):int(b*SR)].copy(); n = int(.03*SR); e = np.ones(len(x), np.float32); e[:n] = np.linspace(0, 1, n); e[-n:] = np.linspace(1, 0, n)
    o = max(0, int(at*SR)); m = min(len(x), len(mix)-o); mix[o:o+m] += (x*e[:, None])[:m]; cover[o:o+m] = np.maximum(cover[o:o+m], e[:m])
rt = au[int(5.0*SR):int(5.5*SR)]; k = np.concatenate([rt, rt[::-1]]); k = np.tile(k, (len(mix)//len(k)+1, 1))[:len(mix)]
mix += k*(1-cover)[:, None]                 # room tone only fills the gaps
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', '-i', W+'/b_sil.mp4', '-map', '1:v', '-map', '0:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], input=np.clip(mix, -1, 1).tobytes(), check=True)
print('cuts', round(t1, 2), round(t2, 2), round(t3, 2), 'length', round(L, 2))
cv2.imwrite(W+'/pm_a.png', np.vstack([np.hstack([N[41], N[50]]), np.hstack([N[57], N[64]])]))
