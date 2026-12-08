#!/usr/bin/env python3
"""Finish a master video for posting: loudness to -14 LUFS / -1 dBTP, platform sizes, cover
images, clean file names, and a QC run on every output.

Usage:
  python3 deliver.py MASTER.mp4 --name The_Night [--formats 916,45] [--cover 2.5]
                     [--out exports/<slug>/deliver] [--lufs -14]

Formats:
  916  1080x1920 (Reels, TikTok, YouTube Shorts, Stories) - the default
  45   1080x1350 (Instagram feed), centre crop from 9:16 or fit from 16:9
  11   1080x1080 (square)
  169  1920x1080 (YouTube, X, LinkedIn) - from 9:16 it is a blurred-background fit
Sources smaller than the target are upscaled with lanczos + a light sharpen and flagged: for a
real detail gain use a Kolbo video upscaler first (costs credits, ask).
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
QC = os.path.join(HERE, "..", "video-qc", "qc.py")
SIZES = {"916": (1080, 1920), "45": (1080, 1350), "11": (1080, 1080), "169": (1920, 1080)}


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(" ".join(cmd[:6]) + " ...\n" + r.stderr[-2000:])
    return r


def loudness(path, af_prefix=""):
    af = (af_prefix + "," if af_prefix else "") + "loudnorm=print_format=json"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn", "-af", af, "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S)
    if not m:
        return None
    d = json.loads(m.group(0))
    return float(d["input_i"]), float(d["input_tp"])


def probe(path):
    r = run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path])
    return json.loads(r.stdout)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("master")
    ap.add_argument("--name", required=True, help="clean title for file names, e.g. The_Night")
    ap.add_argument("--formats", default="916")
    ap.add_argument("--cover", type=float, help="time (s) of the cover frame")
    ap.add_argument("--out")
    ap.add_argument("--lufs", type=float, default=-14.0)
    ap.add_argument("--no-qc", action="store_true")
    a = ap.parse_args()

    src = os.path.abspath(a.master)
    out = os.path.abspath(a.out or os.path.join(os.path.dirname(src), "deliver"))
    os.makedirs(out, exist_ok=True)
    name = re.sub(r"[^A-Za-z0-9_\-]+", "_", a.name).strip("_")
    stamp = datetime.date.today().strftime("%Y%m%d")

    info = probe(src)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    has_audio = any(s["codec_type"] == "audio" for s in info["streams"])
    W, H = int(v["width"]), int(v["height"])
    num, den = (v.get("avg_frame_rate") or "30/1").split("/")
    fps = round(float(num) / float(den), 3) if float(den) else 30
    fps = min(fps, 60)

    # ---- audio: one finished AAC track, measured AFTER encoding (AAC adds peak overshoot), then
    # muxed unchanged into every format.
    audio = None
    if has_audio:
        meas = loudness(src)
        if meas:
            audio = os.path.join(out, f".{name}_audio.m4a")
            gain, limit = a.lufs - meas[0], 0.72
            for _ in range(5):
                af = (f"volume={gain:.2f}dB,alimiter=limit={limit:.3f}:level=false:release=60,"
                      "aresample=48000")
                run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", src, "-vn", "-af", af,
                     "-c:a", "aac", "-b:a", "192k", audio])
                i, tp = loudness(audio)
                ok_i, ok_tp = abs(i - a.lufs) <= 0.6, tp <= -1.1
                if ok_i and ok_tp:
                    break
                if not ok_tp:
                    limit *= 10 ** ((-1.4 - tp) / 20)
                if not ok_i:
                    gain += a.lufs - i
            print(f"audio: {meas[0]:.1f} LUFS -> {i:.1f} LUFS, true peak {tp:.1f} dBTP "
                  f"(gain {gain:+.1f} dB, limiter {20 * __import__('math').log10(limit):.1f} dBFS)")

    notes = []
    outputs = []
    for f in [x.strip() for x in a.formats.split(",") if x.strip()]:
        if f not in SIZES:
            sys.exit(f"unknown format {f} (use {', '.join(SIZES)})")
        tw, th = SIZES[f]
        src_ratio, tgt_ratio = W / H, tw / th
        up = ""
        if f == "169" and src_ratio < 1:
            vf = (f"split[sa][sb];[sa]scale={tw}:{th}:force_original_aspect_ratio=increase,crop={tw}:{th},"
                  f"gblur=sigma=40,eq=brightness=-0.08[bg];[sb]scale=-2:{th}:flags=lanczos[fg];"
                  f"[bg][fg]overlay=(W-w)/2:0")
        elif abs(src_ratio - tgt_ratio) < 0.01:
            vf = f"scale={tw}:{th}:flags=lanczos"
        else:  # cover-crop to the target ratio, centred
            vf = f"scale={tw}:{th}:force_original_aspect_ratio=increase:flags=lanczos,crop={tw}:{th}"
            if src_ratio < tgt_ratio:
                notes.append(f"{f}: top/bottom cropped from {W}x{H} - check text and faces")
            else:
                notes.append(f"{f}: sides cropped from {W}x{H} - check text and faces")
        if max(tw / W, th / H) > 1.05 and f != "169":
            up = ",unsharp=5:5:0.4"
            notes.append(f"{f}: upscaled from {W}x{H} with lanczos; consider a Kolbo upscaler for real detail")
        vf = vf + up + ",setsar=1,format=yuv420p"
        dst = os.path.join(out, f"{name}_{f}_{stamp}.mp4")
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", src]
        if audio:
            cmd += ["-i", audio]
        cmd += ["-filter_complex", f"[0:v]{vf}[v]", "-map", "[v]", "-r", str(fps),
                "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", "17",
                "-maxrate", "20M", "-bufsize", "40M", "-movflags", "+faststart"]
        if audio:
            cmd += ["-map", "1:a", "-c:a", "copy", "-shortest"]
        elif has_audio:
            cmd += ["-map", "0:a", "-c:a", "aac", "-b:a", "192k"]
        else:
            cmd += ["-an"]
            notes.append("master has no audio track")
        run(cmd + [dst])
        outputs.append(dst)
        print(f"{f}: {dst}")

    if a.cover is not None:
        for f, (tw, th) in (("916", (1080, 1920)), ("34", (1080, 1440))):
            dst = os.path.join(out, f"{name}_cover_{f}.jpg")
            run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{a.cover:.3f}", "-i", src,
                 "-frames:v", "1", "-vf",
                 f"scale={tw}:{th}:force_original_aspect_ratio=increase:flags=lanczos,crop={tw}:{th}",
                 "-q:v", "2", dst])
            print(f"cover {f}: {dst}")
        notes.append("cover_34 is the profile-grid crop: the title and face must sit in it")

    if not a.no_qc:
        for o in outputs:
            r = subprocess.run([sys.executable, "-I", QC, o], capture_output=True, text=True)
            line = next((l for l in r.stdout.splitlines() if l.startswith("**Overall")), r.stdout[-200:])
            print(f"QC {os.path.basename(o)}: {line}")
    if audio and os.path.exists(audio):
        os.remove(audio)
    for n in notes:
        print("note: " + n)


if __name__ == "__main__":
    main()
