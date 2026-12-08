#!/usr/bin/env python3
"""Burn styled captions (Hebrew RTL or English) into a video.

Input (one of):
  --srt FILE        ordinary SRT, one cue per caption (Kolbo transcribe_audio .srt, or hand-written)
  --words FILE      word-by-word SRT (Kolbo's word SRT): words are regrouped into short captions,
                    and style "pop" highlights the word being spoken
  --lines FILE      hand-made lines "start | end | text" (seconds or m:ss.xx), one per line

Usage:
  python3 captions.py VIDEO --words words.srt --style pop --out VIDEO_captions.mp4
  python3 captions.py VIDEO --srt subs.srt --style clean --font inter

Styles:
  clean  white text, dark outline + soft shadow (default, works for any brand)
  pop    2-4 words at a time, the spoken word in the highlight colour, slight scale-up
  box    white text on a semi-transparent dark box (for busy backgrounds)

Writes VIDEO_captions.mp4 (video re-encoded, audio copied), the .ass file and a clean .srt for
platform upload. Text sits above the Reels/TikTok bottom UI zone (about 64% of the height).
"""
import argparse
import os
import re
import shutil
import tempfile
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
HEB = re.compile(r"[֐-׿]")
RLM = "\u200f"
LRM = "\u200e"


def ts(s):
    s = s.strip().replace(",", ".")
    parts = s.split(":")
    v = 0.0
    for p in parts:
        v = v * 60 + float(p)
    return v


def read_srt(path):
    txt = open(path, encoding="utf-8-sig").read()
    cues = []
    for block in re.split(r"\n\s*\n", txt.strip()):
        lines = [l for l in block.splitlines() if l.strip()]
        for i, l in enumerate(lines):
            if "-->" in l:
                a, b = l.split("-->")
                text = " ".join(lines[i + 1:]).strip()
                text = re.sub(r"<[^>]+>", "", text)
                if text:
                    cues.append([ts(a), ts(b.split()[0]), text])
                break
    return cues


def read_lines(path):
    cues = []
    for l in open(path, encoding="utf-8"):
        if l.strip() and not l.startswith("#"):
            a, b, t = [x.strip() for x in l.split("|", 2)]
            cues.append([ts(a), ts(b), t])
    return cues


def group_words(words, max_words, max_chars, max_dur):
    """words: [[start, end, word]] -> captions [[start, end, [words...]]]"""
    caps, cur = [], []
    for w in words:
        if cur:
            text = " ".join(x[2] for x in cur + [w])
            gap = w[0] - cur[-1][1]
            if (len(cur) >= max_words or len(text) > max_chars or w[1] - cur[0][0] > max_dur
                    or gap > 0.6 or re.search(r"[.!?…,:;]$", cur[-1][2])):
                caps.append(cur)
                cur = []
        cur.append(w)
    if cur:
        caps.append(cur)
    return caps


def ass_time(t):
    t = max(t, 0)
    h = int(t // 3600)
    m = int(t % 3600 // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def ass_color(hexstr, alpha=0):
    h = hexstr.lstrip("#")
    r, g, b = h[0:2], h[2:4], h[4:6]
    return f"&H{alpha:02X}{b}{g}{r}".upper()


def esc(t):
    return t.replace("\\", "\\\\").replace("{", "(").replace("}", ")").replace("\n", "\\N")


def probe_size(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height", "-of", "csv=p=0", video], capture_output=True, text=True)
    w, h = r.stdout.strip().split(",")[:2]
    return int(w), int(h)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--srt")
    g.add_argument("--words")
    g.add_argument("--lines")
    ap.add_argument("--style", choices=["clean", "pop", "box"], default="clean")
    ap.add_argument("--font", choices=["auto", "heebo", "inter"], default="auto",
                    help="auto = Heebo for Hebrew, Inter for Latin (Inter is the Guardio kit font)")
    ap.add_argument("--size", type=float, default=0.034, help="font size as a share of video height")
    ap.add_argument("--color", default="#FFFFFF")
    ap.add_argument("--highlight", default="#FFD400", help="pop style: colour of the spoken word")
    ap.add_argument("--y", type=float, default=0.64, help="baseline position as a share of height (0 top, 1 bottom)")
    ap.add_argument("--max-words", type=int, default=4)
    ap.add_argument("--max-chars", type=int, default=26)
    ap.add_argument("--max-dur", type=float, default=2.2)
    ap.add_argument("--out")
    ap.add_argument("--ass-only", action="store_true", help="write .ass/.srt but do not render")
    a = ap.parse_args()

    W, H = probe_size(a.video)
    base = os.path.splitext(a.video)[0]
    out = a.out or base + "_captions.mp4"

    if a.words:
        words = read_srt(a.words)
        caps = group_words(words, a.max_words, a.max_chars, a.max_dur)
        captions = [[c[0][0], c[-1][1], " ".join(w[2] for w in c), c] for c in caps]
    else:
        cues = read_srt(a.srt) if a.srt else read_lines(a.lines)
        captions = [[s, e, t, None] for s, e, t in cues]
    if not captions:
        sys.exit("no captions found in the input")

    all_text = " ".join(c[2] for c in captions)
    hebrew = bool(HEB.search(all_text))
    family = {"heebo": "Heebo ExtraBold", "inter": "Inter ExtraBold"}.get(
        a.font, "Heebo ExtraBold" if hebrew else "Inter ExtraBold")

    fs = round(H * a.size)
    outline = max(2, round(fs * 0.09))
    shadow = max(1, round(fs * 0.05))
    margin_v = round(H * (1 - a.y))
    margin_lr = round(W * 0.10)
    primary = ass_color(a.color)
    if a.style == "box":
        border_style, outline_c, back_c, outline_w, shadow_w = 3, ass_color("#000000", 0x60), ass_color("#000000", 0x60), round(fs * 0.25), 0
    else:
        border_style, outline_c, back_c, outline_w, shadow_w = 1, ass_color("#000000", 0x10), ass_color("#000000", 0x70), outline, shadow

    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{family},{fs},{primary},{primary},{outline_c},{back_c},0,0,0,0,100,100,0,0,{border_style},{outline_w},{shadow_w},2,{margin_lr},{margin_lr},{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    pop_states = []
    for s, e, text, wl in captions:
        if a.style == "pop" and wl:
            # libass scrambles RTL word order when colour tags split a line, so the pop style is
            # drawn with PIL (raqm bidi) as transparent frames and overlaid by ffmpeg.
            for i, w in enumerate(wl):
                we = wl[i + 1][0] if i + 1 < len(wl) else e
                pop_states.append((w[0], we, [x[2] for x in wl], i))
        else:
            t = esc(text)
            if hebrew:
                t = RLM + t + RLM
            ev.append(f"Dialogue: 0,{ass_time(s)},{ass_time(e)},Cap,,0,0,0,,{{\\fad(80,80)}}{t}")

    ass_path = base + "_captions.ass"
    with open(ass_path, "w", encoding="utf-8") as f:
        f.write(head + "\n".join(ev) + "\n")

    srt_path = base + "_captions.srt"
    with open(srt_path, "w", encoding="utf-8") as f:
        for i, (s, e, text, _) in enumerate(captions, 1):
            def st(t):
                return f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(round((t % 1) * 1000)) % 1000:03d}"
            f.write(f"{i}\n{st(s)} --> {st(e)}\n{text}\n\n")

    print(f"{len(captions)} captions · font {family} {fs}px · {'Hebrew RTL' if hebrew else 'Latin'}")
    print(ass_path)
    print(srt_path)
    if a.ass_only:
        return

    def fq(p):  # escape for the ffmpeg filter graph
        return p.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")

    vf = f"ass='{fq(os.path.abspath(ass_path))}':fontsdir='{fq(FONTS)}'"
    tmp = tempfile.mkdtemp(prefix="caps_")
    try:
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", a.video]
        if pop_states:
            font_file = os.path.join(FONTS, family.replace(" ", "-") + ".ttf")
            lst = render_pop(pop_states, W, H, font_file, fs, a, hebrew, tmp)
            cmd += ["-f", "concat", "-safe", "0", "-i", lst,
                    "-filter_complex", f"[0:v]{vf}[b];[1:v]format=rgba[o];[b][o]overlay=0:0:eof_action=pass:format=auto[v]",
                    "-map", "[v]", "-map", "0:a?"]
        else:
            cmd += ["-vf", vf]
        cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                "-c:a", "copy", "-movflags", "+faststart", out]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            sys.exit(r.stderr)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(out)


def render_pop(states, W, H, font_file, fs, a, hebrew, tmp):
    """Draw one transparent full-frame PNG per spoken word; return an ffmpeg concat list."""
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
    size = round(fs * 1.12)
    f = ImageFont.truetype(font_file, size)
    direction = "rtl" if hebrew else "ltr"
    stroke = max(2, round(size * 0.08))
    base_y = round(H * a.y) - size  # text top; baseline near a.y
    white = a.color
    hl = a.highlight

    def width(t):
        return f.getlength(t, direction=direction) if t else 0.0

    blank = os.path.join(tmp, "blank.png")
    Image.new("RGBA", (W, H), (0, 0, 0, 0)).save(blank)
    entries = []
    t_cursor = 0.0
    for n, (s, e, words, i) in enumerate(states):
        if s > t_cursor + 0.01:
            entries.append((blank, s - t_cursor))
        line = " ".join(words)
        total = width(line)
        x0 = (W - total) / 2
        before = width(" ".join(words[:i]) + (" " if i else ""))
        wlen = width(words[i])
        # active word box in visual coordinates
        if hebrew:
            wx1 = x0 + total - before
            wx0 = wx1 - wlen
        else:
            wx0 = x0 + before
            wx1 = wx0 + wlen

        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((x0 + stroke, base_y + stroke * 1.5), line, font=f, fill=(0, 0, 0, 150),
                                direction=direction, stroke_width=stroke, stroke_fill=(0, 0, 0, 150))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(stroke)))
        ImageDraw.Draw(img).text((x0, base_y), line, font=f, fill=white, direction=direction,
                                 stroke_width=stroke, stroke_fill=(0, 0, 0, 235))
        top = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(top).text((x0, base_y), line, font=f, fill=hl, direction=direction,
                                 stroke_width=stroke, stroke_fill=(0, 0, 0, 235))
        mask = Image.new("L", (W, H), 0)
        ImageDraw.Draw(mask).rectangle([wx0 - stroke, 0, wx1 + stroke, H], fill=255)
        img.paste(top, (0, 0), mask)
        p = os.path.join(tmp, f"w{n:04d}.png")
        img.save(p, optimize=False, compress_level=1)
        entries.append((p, e - s))
        t_cursor = e
    entries.append((blank, 1.0))
    lst = os.path.join(tmp, "list.txt")
    with open(lst, "w") as fh:
        for p, d in entries:
            fh.write(f"file '{p}'\nduration {max(d, 0.04):.3f}\n")
        fh.write(f"file '{entries[-1][0]}'\n")
    return lst


if __name__ == "__main__":
    main()
