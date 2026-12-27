"""Keep the upscaler's detail, take the low-frequency colour from the source clip.
usage: up_color_match.py src.mp4 upscaled.mp4 out.mp4   (same fps and frame count; no audio)"""
import sys, subprocess, cv2, numpy as np
src, up, out = sys.argv[1:4]
a, b = cv2.VideoCapture(src), cv2.VideoCapture(up)
W, H = int(b.get(3)), int(b.get(4)); fps = a.get(5)
n1, n2 = int(a.get(7)), int(b.get(7))
assert n1 == n2, f'frame count differs: {n1} vs {n2}'
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', f'{fps}', '-i', '-',
                      '-c:v', 'libx264', '-crf', '10', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
def low(im):
    s = cv2.resize(im, (W // 8, H // 8), interpolation=cv2.INTER_AREA).astype(np.float32)
    return cv2.GaussianBlur(s, (0, 0), 6)
rng = np.random.default_rng(1)
while True:
    o, x = a.read(); q, y = b.read()
    if not (o and q): break
    d = cv2.resize(low(x) - low(y), (W, H), interpolation=cv2.INTER_CUBIC)
    f = y.astype(np.float32) + d + rng.uniform(-.5, .5, (H, W, 1)).astype(np.float32)   # dither against banding
    p.stdin.write(np.clip(np.round(f), 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); sys.exit(p.wait())
