"""Opening shot from the launch-pad still (engines off, logo on the body): slow push-in, the steam drifts. usage: launch_open_pad.py pad.png out.mp4 seconds"""
import sys, subprocess, cv2, numpy as np
im = cv2.imread(sys.argv[1]).astype(np.float32); h, w = im.shape[:2]; n = int(round(float(sys.argv[3]) * 25)); k = w / 1672
Y, X = np.mgrid[:h, :w].astype(np.float32); x, y = X / k, Y / k
hsv = cv2.cvtColor(im.astype(np.uint8), cv2.COLOR_BGR2HSV)
box = np.clip((x - 350) / 90, 0, 1) * np.clip((1100 - x) / 90, 0, 1) * np.clip((y - 735) / 50, 0, 1) * np.clip((886 - y) / 14, 0, 1)
hard = cv2.dilate((hsv[..., 2] < 120).astype(np.uint8), np.ones((int(9 * k),) * 2)).astype(np.float32)           # engines and tower stay still
hard[(((x > 640) & (x < 735)) | ((x > 828) & (x < 922))) & (y < 838)] = 1                                          # the two white boosters too
M = cv2.GaussianBlur(box * (1 - hard), (0, 0), 7 * k) * (1 - cv2.GaussianBlur(hard, (0, 0), 3 * k))
rng = np.random.default_rng(3)
def noise(s): z = cv2.resize(rng.normal(size=(int(h / s / k) + 2, int(w / s / k) + 2)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); return z
nx, ny = noise(70), noise(70); side = np.tanh((x - 781) / 90)
p = subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -c:v libx264 -crf 10 -pix_fmt yuv420p'.split() + [sys.argv[2]], stdin=subprocess.PIPE)
def steam(d):                               # d = drift in px of the still; steam rolls outwards and up
    dx = (side * 1.0 + nx * .35) * d * M * k; dy = (-.55 + ny * .35) * d * M * k
    return cv2.remap(im, X - dx, Y - dy, cv2.INTER_LINEAR)
for i in range(n):
    a = i / 25 / .9; f = 0                 # two overlapping drifts, so the steam never stretches
    for q in (0, .5): u = (a + q) % 1; f = f + steam((u - .5) * 34) * (1 - abs(2 * u - 1))
    z = 1.0 + .08 * i / 36; s = 1920 / w * z; cx, cy = .47 * w, .3 * h
    A = np.float32([[s, 0, 1920 * .47 - s * cx], [0, s, 1080 * .3 - s * cy]])
    p.stdin.write(np.clip(cv2.warpAffine(f, A, (1920, 1080), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR), 0, 255).round().astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
