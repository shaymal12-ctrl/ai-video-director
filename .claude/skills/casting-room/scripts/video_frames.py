"""Save the sharpest frames of a video, spread over its length, plus one overview picture.
python video_frames.py clip.mp4 --out frames [--count 12]
Needs Pillow and ffmpeg.
"""
import argparse, pathlib, shutil, subprocess, sys, tempfile

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageStat
except ImportError:
    sys.exit("Pillow is missing. Run: pip install pillow")


def sharpness(path):
    im = Image.open(path).convert("L")
    im.thumbnail((640, 640))
    w, h = im.size
    edges = im.filter(ImageFilter.FIND_EDGES).crop((w // 6, 2, w - w // 6, h - 2))
    return ImageStat.Stat(edges).var[0]


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    a = argparse.ArgumentParser()
    a.add_argument("video")
    a.add_argument("--out", default="frames")
    a.add_argument("--count", type=int, default=12)
    o = a.parse_args()
    if not pathlib.Path(o.video).is_file():
        sys.exit("Not found: " + o.video)
    if o.count < 1:
        sys.exit("--count must be 1 or more")
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        sys.exit("ffmpeg is missing. Install it, or take screenshots of the video by hand.")
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "format=duration:stream=codec_type", "-of", "csv=p=0", o.video],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
    lines = probe.stdout.split()
    if probe.returncode or "video" not in lines:
        sys.exit("This file has no readable video.")
    try:
        length = float(lines[-1])
    except ValueError:
        sys.exit("Can't read the length of this video.")
    out = pathlib.Path(o.out)
    out.mkdir(parents=True, exist_ok=True)
    fps = min(24.0, max(o.count * 5, 1) / length)
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", o.video, "-vf", f"fps={fps:.5f}", "-q:v", "2", str(pathlib.Path(tmp, "%05d.jpg"))],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        frames = sorted(pathlib.Path(tmp).glob("*.jpg"))
        if not frames:
            sys.exit("ffmpeg could not read the video: " + r.stderr.strip()[-300:])
        n = min(o.count, len(frames))
        picked = []
        for i in range(n):
            part = range(i * len(frames) // n, (i + 1) * len(frames) // n)
            best = max(part, key=lambda k: sharpness(frames[k]))
            t = min(best / fps, length)
            dst = out / f"{i + 1:02d}_{t:05.1f}s.jpg"
            shutil.copy(frames[best], dst)
            picked.append((dst, t))
    cols = min(4, n)
    thumbs = []
    for p, t in picked:
        im = Image.open(p).convert("RGB")
        im.thumbnail((480, 480))
        thumbs.append((im, t))
    w, h = max(i.width for i, _ in thumbs), max(i.height for i, _ in thumbs) + 26
    sheet = Image.new("RGB", (cols * w, -(-n // cols) * h), "#17181a")
    d = ImageDraw.Draw(sheet)
    for k, (im, t) in enumerate(thumbs):
        x, y = k % cols * w, k // cols * h
        sheet.paste(im, (x, y + 26))
        d.text((x + 6, y + 6), f"{k + 1}   {t:.1f}s", fill="#f3f1ec")
    sheet.save(out / "overview.jpg", quality=88)
    print(f"{n} frames from {length:.1f} s -> {out} (overview.jpg)")


if __name__ == "__main__":
    main()
