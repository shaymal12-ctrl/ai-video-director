#!/usr/bin/env python3
"""Automatic QC for a finished (or draft) video.

Usage:
  python3 qc.py VIDEO [--out DIR] [--fps 2] [--lufs -14] [--min 25 --max 55]
                      [--expect 1080x1920] [--scene 3] [--allow-freeze 0-2]

Writes into DIR (default: <video name>_qc next to the video):
  shots.jpg    one frame per detected shot (middle frame), with shot number and timecode
  contact.jpg  frames every 1/fps seconds across the whole film, with timecode
  safe.jpg     the shot frames again with the Reels/TikTok safe-zone guides drawn on
  report.md    pass / warn / fail table + shot list + issues with timecodes
  report.json  the same data for scripts
"""
import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(path):
    r = run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", path])
    if r.returncode != 0:
        sys.exit(f"ffprobe failed: {r.stderr.strip()}")
    return json.loads(r.stdout)


def tc(t):
    m = int(t // 60)
    return f"{m}:{t - m * 60:05.2f}"


def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


# ---------------------------------------------------------------- detectors

def detect_cuts(path, fps, sensitivity):
    """Brightness-normalised frame difference, so cuts in dark night scenes are found too.

    Each frame is shrunk to 48x86 grey, then normalised to zero mean / unit contrast. A cut is a
    frame whose difference to the previous one is large in absolute terms AND `sensitivity` times
    larger than the typical motion around it (so handheld moves and pans do not count).
    """
    import numpy as np
    w, h = 48, 86
    p = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", path, "-an",
                        "-vf", f"scale={w}:{h},format=gray", "-f", "rawvideo", "-"],
                       capture_output=True)
    buf = np.frombuffer(p.stdout, dtype=np.uint8)
    n = buf.size // (w * h)
    if n < 3:
        return []
    f = buf[: n * w * h].reshape(n, h * w).astype(np.float32)
    f = (f - f.mean(1, keepdims=True)) / (f.std(1, keepdims=True) + 4.0)
    d = np.abs(np.diff(f, axis=0)).mean(1)  # d[i] = change from frame i to i+1
    cuts = []
    win = max(3, int(fps * 0.5))
    for i in range(len(d)):
        lo, hi = max(0, i - win), min(len(d), i + win + 1)
        around = np.concatenate([d[lo:i], d[i + 1:hi]])
        base = float(np.median(around)) if around.size else 0.0
        if d[i] > 0.35 and d[i] > sensitivity * max(base, 0.03):
            t = (i + 1) / fps
            if not cuts or t - cuts[-1] > 0.25:
                cuts.append(t)
    return cuts


def detect_loudness(path):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn",
             "-af", "loudnorm=I=-14:TP=-1:LRA=11:print_format=json", "-f", "null", "-"])
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S)
    if not m:
        return None
    d = json.loads(m.group(0))
    return {"I": float(d["input_i"]), "TP": float(d["input_tp"]), "LRA": float(d["input_lra"])}


def detect_ranges(path, vf=None, af=None, start_key="", end_key=""):
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", path]
    cmd += ["-an", "-vf", vf] if vf else ["-vn", "-af", af]
    cmd += ["-f", "null", "-"]
    err = run(cmd).stderr
    starts = [float(x) for x in re.findall(start_key + r"\s*[:=]\s*(-?[\d.]+)", err)]
    ends = [float(x) for x in re.findall(end_key + r"\s*[:=]\s*(-?[\d.]+)", err)]
    return list(zip(starts, ends + [None] * (len(starts) - len(ends))))


# ---------------------------------------------------------------- images

def grab(path, t, dst, width):
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", f"{max(t, 0):.3f}", "-i", path,
         "-frames:v", "1", "-vf", f"scale={width}:-2", "-y", dst])
    return os.path.exists(dst)


def label(img, text, sub=None):
    d = ImageDraw.Draw(img)
    f = font(max(14, img.width // 11))
    pad = 4
    bbox = d.textbbox((0, 0), text, font=f)
    d.rectangle([0, 0, bbox[2] + pad * 2, bbox[3] + pad * 2], fill=(0, 0, 0))
    d.text((pad, pad), text, fill=(255, 230, 0), font=f)
    if sub:
        fs = font(max(12, img.width // 14))
        b2 = d.textbbox((0, 0), sub, font=fs)
        y = img.height - b2[3] - pad * 2
        d.rectangle([0, y, b2[2] + pad * 2, img.height], fill=(0, 0, 0))
        d.text((pad, y + pad), sub, fill=(255, 255, 255), font=fs)
    return img


def safe_guides(img):
    """Approximate Reels/TikTok UI zones for 9:16: top 14%, bottom 30%, right 14%, left 6%."""
    w, h = img.size
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    red = (255, 40, 40, 45)
    top, bottom, left, right = int(h * 0.14), int(h * 0.70), int(w * 0.06), int(w * 0.86)
    d.rectangle([0, 0, w, top], fill=red)
    d.rectangle([0, bottom, w, h], fill=red)
    d.rectangle([right, top, w, bottom], fill=red)
    d.rectangle([0, top, left, bottom], fill=red)
    d.rectangle([left, top, right, bottom], outline=(255, 230, 0, 230), width=2)
    return Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")


def grid(images, cols, bg=(20, 20, 20), gap=6):
    if not images:
        return None
    w, h = images[0].size
    rows = math.ceil(len(images) / cols)
    sheet = Image.new("RGB", (cols * w + (cols + 1) * gap, rows * h + (rows + 1) * gap), bg)
    for i, im in enumerate(images):
        r, c = divmod(i, cols)
        sheet.paste(im.resize((w, h)), (gap + c * (w + gap), gap + r * (h + gap)))
    return sheet


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--out")
    ap.add_argument("--fps", type=float, default=2.0, help="contact-sheet frames per second")
    ap.add_argument("--lufs", type=float, default=-14.0)
    ap.add_argument("--min", type=float, help="minimum length in seconds (brief)")
    ap.add_argument("--max", type=float, help="maximum length in seconds (brief)")
    ap.add_argument("--expect", default=None, help="expected WxH, e.g. 1080x1920")
    ap.add_argument("--scene", type=float, default=3.0, help="cut sensitivity: how many times bigger than nearby motion a jump must be (default 3; lower = more cuts)")
    ap.add_argument("--allow-freeze", default="", help="intended freeze ranges, e.g. 0-2,10-11")
    a = ap.parse_args()

    src = os.path.abspath(a.video)
    base = os.path.splitext(os.path.basename(src))[0]
    out = os.path.abspath(a.out or os.path.join(os.path.dirname(src), base + "_qc"))
    os.makedirs(out, exist_ok=True)

    info = probe(src)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    au = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    if not v:
        sys.exit("no video stream")
    dur = float(info["format"]["duration"])
    W, H = int(v["width"]), int(v["height"])
    num, den = (v.get("avg_frame_rate") or "0/1").split("/")
    fps = float(num) / float(den) if float(den) else 0
    size_mb = int(info["format"]["size"]) / 1e6

    cuts = detect_cuts(src, fps or 30, a.scene)
    bounds = [0.0] + cuts + [dur]
    shots = [(bounds[i], bounds[i + 1]) for i in range(len(bounds) - 1) if bounds[i + 1] - bounds[i] > 0.04]

    loud = detect_loudness(src) if au else None
    blacks = detect_ranges(src, vf="blackdetect=d=0.2:pix_th=0.10", start_key="black_start", end_key="black_end")
    freezes = detect_ranges(src, vf="freezedetect=n=0.003:d=0.8", start_key="freeze_start", end_key="freeze_end")
    silences = detect_ranges(src, af="silencedetect=n=-50dB:d=1.0", start_key="silence_start", end_key="silence_end") if au else []

    allowed = []
    for part in filter(None, a.allow_freeze.split(",")):
        s, e = part.split("-")
        allowed.append((float(s), float(e)))

    # ---------- checks
    checks = []

    def add(name, status, detail):
        checks.append({"check": name, "status": status, "detail": detail})

    ratio = W / H
    if a.expect:
        ew, eh = map(int, a.expect.lower().split("x"))
        add("Resolution", "PASS" if (W, H) == (ew, eh) else "FAIL", f"{W}x{H} (expected {ew}x{eh})")
    else:
        ok = (W, H) in {(1080, 1920), (1920, 1080), (1080, 1350), (1080, 1080), (2160, 3840), (3840, 2160)}
        add("Resolution", "PASS" if ok else "WARN",
            f"{W}x{H}" + ("" if ok else " - deliver 1080x1920 (9:16), 1080x1350 (4:5), 1080x1080 or 1920x1080"))
    add("Frame rate", "PASS" if 23.9 <= fps <= 60.1 else "WARN", f"{fps:.2f} fps")
    add("Video codec", "PASS" if v["codec_name"] == "h264" else "WARN", v["codec_name"] + (" / " + v.get("pix_fmt", "")))
    if a.min or a.max:
        ok = (a.min is None or dur >= a.min) and (a.max is None or dur <= a.max)
        add("Length", "PASS" if ok else "FAIL", f"{dur:.2f}s (brief {a.min or 0}-{a.max or '∞'}s)")
    else:
        add("Length", "INFO", f"{dur:.2f}s")
    if not au:
        add("Audio", "FAIL", "no audio stream")
    else:
        add("Audio codec", "PASS" if au["codec_name"] == "aac" else "WARN",
            f"{au['codec_name']} {au.get('sample_rate', '?')} Hz, {au.get('channels', '?')} ch")
        if loud:
            diff = loud["I"] - a.lufs
            add("Loudness", "PASS" if abs(diff) <= 1 else ("WARN" if abs(diff) <= 2 else "FAIL"),
                f"{loud['I']:.1f} LUFS (target {a.lufs:.0f} ±1)")
            add("True peak", "PASS" if loud["TP"] <= -0.9 else "FAIL", f"{loud['TP']:.1f} dBTP (max -1)")
    add("File size", "PASS" if size_mb < 250 else "WARN", f"{size_mb:.1f} MB")

    issues = []
    for s, e in blacks:
        e = e if e is not None else dur
        at_end = e >= dur - 0.1
        if not at_end and s > 0.05:
            issues.append(("WARN", s, e, "black frames mid-film (unless an intended dip to black)"))
        elif s <= 0.05:
            issues.append(("WARN", s, e, "film opens on black - the hook must be visible in frame 1"))
    for s, e in freezes:
        e = e if e is not None else dur
        if any(s >= x - 0.2 and e <= y + 0.2 for x, y in allowed):
            continue
        issues.append(("WARN", s, e, f"frozen picture {e - s:.1f}s (render stall, or intended still?)"))
    for s, e in silences:
        e = e if e is not None else dur
        issues.append(("WARN", s, e, f"silence {e - s:.1f}s"))
    for i, (s, e) in enumerate(shots, 1):
        if e - s < 0.35:
            issues.append(("WARN", s, e, f"shot {i} is only {e - s:.2f}s - flash frame or bad trim?"))
    if shots and shots[0][1] > 3.0:
        issues.append(("INFO", 0, shots[0][1], "first cut after 3s - make sure the hook moves inside the shot"))
    add("Black / freeze / silence", "PASS" if not [x for x in issues if x[0] == "WARN"] else "WARN",
        f"{len([x for x in issues if x[0] == 'WARN'])} warnings")

    # ---------- images
    tmp = tempfile.mkdtemp(prefix="qc_")
    try:
        thumb_w = 270 if H > W else 400
        shot_imgs = []
        for i, (s, e) in enumerate(shots, 1):
            p = os.path.join(tmp, f"s{i}.jpg")
            if grab(src, (s + e) / 2, p, thumb_w):
                shot_imgs.append(label(Image.open(p).convert("RGB"), f"#{i}", f"{tc(s)}  {e - s:.1f}s"))
        cols = 6 if H > W else 4
        g = grid(shot_imgs, cols)
        if g:
            g.save(os.path.join(out, "shots.jpg"), quality=85)
            gs = grid([label(safe_guides(im), f"#{i}") for i, im in enumerate(shot_imgs, 1)], cols)
            gs.save(os.path.join(out, "safe.jpg"), quality=85)

        step = 1.0 / a.fps
        n = int(dur / step)
        if n > 120:  # keep the sheet readable
            step = dur / 120
            n = 120
        cimgs = []
        for k in range(n):
            t = k * step + step / 2
            p = os.path.join(tmp, f"c{k}.jpg")
            if grab(src, t, p, 180 if H > W else 320):
                cimgs.append(label(Image.open(p).convert("RGB"), tc(t)))
        g = grid(cimgs, 10 if H > W else 6, gap=3)
        if g:
            g.save(os.path.join(out, "contact.jpg"), quality=80)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    # ---------- report
    worst = "PASS"
    for c in checks:
        if c["status"] == "FAIL":
            worst = "FAIL"
        elif c["status"] == "WARN" and worst != "FAIL":
            worst = "WARN"

    data = {"file": src, "duration": dur, "width": W, "height": H, "fps": fps, "size_mb": size_mb,
            "loudness": loud, "overall": worst, "checks": checks,
            "shots": [{"n": i, "start": s, "end": e, "len": e - s} for i, (s, e) in enumerate(shots, 1)],
            "issues": [{"level": l, "start": s, "end": e, "note": n} for l, s, e, n in issues]}
    with open(os.path.join(out, "report.json"), "w") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    L = [f"# QC: {os.path.basename(src)}", "",
         f"**Overall: {worst}**  ·  {dur:.2f}s  ·  {W}x{H}  ·  {fps:.2f} fps  ·  {len(shots)} shots  ·  {size_mb:.1f} MB", "",
         "| Check | Result | Detail |", "|---|---|---|"]
    L += [f"| {c['check']} | {c['status']} | {c['detail']} |" for c in checks]
    L += ["", "## Issues (timecodes)", ""]
    L += [f"- {l} {tc(s)}-{tc(e)}: {n}" for l, s, e, n in issues] or ["- none"]
    L += ["", "## Shot list", "", "| # | In | Out | Length |", "|---|---|---|---|"]
    L += [f"| {i} | {tc(s)} | {tc(e)} | {e - s:.2f}s |" for i, (s, e) in enumerate(shots, 1)]
    L += ["", "## Still to check by eye (shots.jpg / contact.jpg / safe.jpg)", "",
          "- Faces stay the same person in every shot (compare with the bible's DNA refs)",
          "- Hands: five fingers, natural grip; no extra limbs",
          "- Continuity rules from the bible (costume, props, seat belt, door, left/right)",
          "- No invented text, gibberish signs or foreign logos; brand logo untouched",
          "- On-screen text and captions sit outside the red safe-zone areas (safe.jpg)",
          "- Hook readable in frame 1; ending card holds ≤1.5s"]
    with open(os.path.join(out, "report.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    print("\n".join(L[:len(checks) + 5]))
    print(f"\nIssues: {len(issues)}  ·  outputs in {out}")


if __name__ == "__main__":
    main()
