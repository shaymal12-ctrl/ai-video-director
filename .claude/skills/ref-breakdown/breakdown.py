#!/usr/bin/env python3
"""Break a reference video (an ad, a viral reel, a rival entry) into shots and a beat-table skeleton.

Usage: python3 breakdown.py VIDEO [--out DIR] [--scene 3]

Writes into DIR (default <video>_breakdown/):
  shots.jpg     one frame per shot, numbered, with timecode and length
  hook.jpg      the first 3 seconds, 8 frames per second (how the hook is built)
  contact.jpg   2 frames per second across the whole video
  audio.mp3     the soundtrack, ready to upload to Kolbo transcribe_audio
  beats.md      stats (shot count, average shot length, cuts per 10 s, pacing by quarter) and a
                beat table with one row per shot to fill in: beat, function, camera, sound
"""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "video-qc"))
import qc  # noqa: E402  (reuses the QC detectors and sheet builders)
from PIL import Image  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--out")
    ap.add_argument("--scene", type=float, default=3.0)
    a = ap.parse_args()

    src = os.path.abspath(a.video)
    base = os.path.splitext(os.path.basename(src))[0]
    out = os.path.abspath(a.out or os.path.join(os.path.dirname(src), base + "_breakdown"))
    os.makedirs(out, exist_ok=True)

    info = qc.probe(src)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    has_audio = any(s["codec_type"] == "audio" for s in info["streams"])
    dur = float(info["format"]["duration"])
    W, H = int(v["width"]), int(v["height"])
    num, den = (v.get("avg_frame_rate") or "30/1").split("/")
    fps = float(num) / float(den) if float(den) else 30.0

    cuts = qc.detect_cuts(src, fps, a.scene)
    b = [0.0] + cuts + [dur]
    shots = [(b[i], b[i + 1]) for i in range(len(b) - 1) if b[i + 1] - b[i] > 0.04]

    tmp = tempfile.mkdtemp(prefix="bd_")
    try:
        tw = 300 if H > W else 420
        ims = []
        for i, (s, e) in enumerate(shots, 1):
            p = os.path.join(tmp, f"s{i}.jpg")
            if qc.grab(src, (s + e) / 2, p, tw):
                ims.append(qc.label(Image.open(p).convert("RGB"), f"#{i}", f"{qc.tc(s)}  {e - s:.1f}s"))
        g = qc.grid(ims, 6 if H > W else 4)
        if g:
            g.save(os.path.join(out, "shots.jpg"), quality=85)

        hk = []
        for k in range(min(24, int(dur * 8))):
            t = k / 8 + 1 / 16
            p = os.path.join(tmp, f"h{k}.jpg")
            if qc.grab(src, t, p, 200 if H > W else 320):
                hk.append(qc.label(Image.open(p).convert("RGB"), qc.tc(t)))
        g = qc.grid(hk, 8 if H > W else 6, gap=3)
        if g:
            g.save(os.path.join(out, "hook.jpg"), quality=82)

        n = min(120, int(dur * 2))
        step = dur / max(n, 1)
        cs = []
        for k in range(n):
            t = k * step + step / 2
            p = os.path.join(tmp, f"c{k}.jpg")
            if qc.grab(src, t, p, 180 if H > W else 320):
                cs.append(qc.label(Image.open(p).convert("RGB"), qc.tc(t)))
        g = qc.grid(cs, 10 if H > W else 6, gap=3)
        if g:
            g.save(os.path.join(out, "contact.jpg"), quality=80)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    if has_audio:
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", src, "-vn",
                        "-ac", "1", "-b:a", "128k", os.path.join(out, "audio.mp3")])

    lens = [e - s for s, e in shots]
    avg = sum(lens) / len(lens)
    q = []
    for k in range(4):
        lo, hi = dur * k / 4, dur * (k + 1) / 4
        c = sum(1 for x in cuts if lo <= x < hi)
        q.append(f"Q{k + 1} {qc.tc(lo)}-{qc.tc(hi)}: {c} cuts")
    first_cut = cuts[0] if cuts else dur

    L = [f"# Breakdown: {os.path.basename(src)}", "",
         f"{dur:.1f}s · {W}x{H} · {len(shots)} shots · average shot {avg:.2f}s · "
         f"{len(cuts) / dur * 10:.1f} cuts per 10 s · first cut at {first_cut:.2f}s · "
         f"shortest {min(lens):.2f}s · longest {max(lens):.2f}s", "",
         "Pacing: " + " · ".join(q), "",
         "## Beat table", "",
         "| # | Time | Len | What we see | Beat | Function | Camera / lens / move | Sound / text |",
         "|---|---|---|---|---|---|---|---|"]
    L += [f"| {i} | {qc.tc(s)}-{qc.tc(e)} | {e - s:.1f}s |  |  |  |  |  |" for i, (s, e) in enumerate(shots, 1)]
    L += ["", "## Transcript", "", "(paste from Kolbo transcribe_audio of audio.mp3)", "",
          "## Why it works", "", "- ", "", "## What is weak (where to beat it)", "", "- ", "",
          "## Reusable formula", "", "Beat → beat → beat (one line, no brand names)", "",
          "## How to make it (Kolbo)", "", "- "]
    with open(os.path.join(out, "beats.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("\n".join(L[:5]))
    print(f"\noutputs in {out}")


if __name__ == "__main__":
    main()
