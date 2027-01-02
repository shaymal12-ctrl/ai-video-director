#!/usr/bin/env python3
"""Stills animatic for "ההבטחה" (The promise): picture, Hebrew captions, VO, SFX, music B.
Run: python3 anim_promise.py   -> exports/le_general_2027/edit_promise/animatic_promise_v1.mp4
"""
import os, subprocess, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageChops

R = '/home/user/ai-video-director/exports/le_general_2027'
F = R + '/frames/promise'; E = R + '/edit_promise'; SEG = E + '/seg'
V = R + '/vo_promise/keepers'; S = R + '/sfx_promise'; M = R + '/music_promise/music_B.mp3'
T07 = R + '/kit/03 Renders/1 The tower outside/07 From the sea (west), golden hour.jpg'
ENDCARD = R + '/edit/endcard.png'; TAG = R + '/edit_noise/caption_tower.png'
HEEBO = '/home/user/ai-video-director/.claude/skills/captions/fonts/Heebo-Medium.ttf'
W, H, FPS = 720, 1280, 24
os.makedirs(SEG, exist_ok=True)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); raise SystemExit(1)

# ---- shots: (name, image, seconds, zoom0, zoom1, phone_pov, transition_into_next)
SH = [
 ('01', F+'/s01.png', 3.0, 1.06, 1.12, 0, None),
 ('02', F+'/s02.jpeg', 3.0, 1.00, 1.04, 0, ('fade', 0.6)),   # time jump dissolve
 ('03', F+'/s03.jpeg', 3.0, 1.00, 1.05, 0, None),
 ('04', F+'/s04.png', 9.0, 1.00, 1.04, 1, None),
 ('05', F+'/s05.png', 2.5, 1.00, 1.04, 1, None),
 ('06', F+'/s06.jpeg', 2.5, 1.00, 1.03, 1, None),
 ('07', F+'/s07.png', 3.0, 1.00, 1.06, 1, None),
 ('08', F+'/s08.jpeg', 5.2, 1.00, 1.03, 1, None),
 ('09', F+'/s09.jpeg', 3.0, 1.00, 1.03, 1, None),
 ('10', F+'/s10.png', 4.8, 1.00, 1.03, 0, None),
 ('11', F+'/s11.jpeg', 3.5, 1.00, 1.06, 0, None),
 ('12', F+'/s12.jpeg', 4.5, 1.00, 1.08, 0, None),
 ('13', F+'/s13.png', 2.5, 1.00, 1.03, 0, ('fade', 0.5)),
 ('14', None, 3.5, 1.00, 1.06, 0, ('fade', 0.5)),
 ('15', ENDCARD, 4.0, 1.00, 1.00, 0, None),
]
# start times (on the final timeline; a dissolve overlaps the next shot into the previous one)
starts = []; t = 0.0
for i, s in enumerate(SH):
    starts.append(t); t += s[2]
TOTAL = t
print('total', TOTAL)

# ---- shot 14: crayon outline of render 07 that turns into the real render
def tower_frames():
    im = Image.open(T07).convert('RGB')
    w, h = im.size; tw = int(h * 9 / 16)
    im = im.crop(((w - tw) // 2, 0, (w - tw) // 2 + tw, h)).resize((1080, 1920), Image.LANCZOS)
    g = ImageOps.grayscale(im).filter(ImageFilter.GaussianBlur(1.6))
    edges = g.filter(ImageFilter.FIND_EDGES).point(lambda p: 255 if p > 22 else 0)
    edges = edges.filter(ImageFilter.MaxFilter(3))
    paper = Image.new('RGB', im.size, (240, 230, 210))
    ink = Image.new('RGB', im.size, (40, 70, 140))
    sketch = Image.composite(ink, paper, edges)
    im.save(SEG + '/t07.png'); sketch.save(SEG + '/t07_sketch.png')

# ---- captions
def cap(name, text, y=1480):
    img = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    f = ImageFont.truetype(HEEBO, 50)
    d.text((540, y), text, font=f, fill=(255, 255, 255, 255), anchor='mm', direction='rtl',
           stroke_width=4, stroke_fill=(0, 0, 0, 200))
    img.save(f'{SEG}/cap_{name}.png')

def year(name, text):
    img = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    f = ImageFont.truetype(HEEBO, 44)
    d.text((80, 150), text, font=f, fill=(255, 255, 255, 230), anchor='la',
           stroke_width=3, stroke_fill=(0, 0, 0, 150))
    img.save(f'{SEG}/year_{name}.png')

def rec_overlay():
    img = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.ellipse((70, 128, 100, 158), fill=(235, 40, 40, 255))
    f = ImageFont.truetype(HEEBO, 36)
    d.text((115, 143), 'REC', font=f, fill=(255, 255, 255, 235), anchor='lm', stroke_width=2, stroke_fill=(0, 0, 0, 120))
    for x0, y0, sx, sy in [(60, 100, 1, 1), (1020, 100, -1, 1), (60, 1820, 1, -1), (1020, 1820, -1, -1)]:
        d.line((x0, y0, x0 + 70 * sx, y0), fill=(255, 255, 255, 200), width=4)
        d.line((x0, y0, x0, y0 + 70 * sy), fill=(255, 255, 255, 200), width=4)
    img.save(SEG + '/rec.png')

# ---- VO placement (file, start s, caption parts [(text, rel_start, rel_end)])
st = dict((s[0], starts[i]) for i, s in enumerate(SH))
VO = [
 ('s01_girl', st['01'] + 0.5, [('אמא, שאהיה גדולה,', 0, 2.45), ('אקנה לך בית עם נוף לים.', 2.45, 4.6)]),
 ('s04_bat', st['04'] + 0.3, [('אמא, תארזי תיק!', 0, 1.15), ('הזמנתי לנו לילה ב-Airbnb הכי יפה בבת ים!', 1.15, 5.5)]),
 ('s04_ima', st['04'] + 0.3 + 5.6, [('Airbnb? השתגעת?', 0, 3.7)]),
 ('s08_ima', st['08'] + 0.1, [('המטבח הזה יותר גדול מכל הדירה שלי!', 0, 5.1)]),
 ('s09_ima', st['09'] + 0.6, [('כמה זה עולה ללילה?', 0, 1.9)]),
 ('s10_bat', st['10'] + 0.3, [('זה לא Airbnb, אמא!', 0, 2.7), ('זה הבית שלך!', 2.7, 4.2)]),
]
MUSIC_AT = st['10'] + 0.3 + 2.7   # first piano under "זה הבית שלך"
SFX = [  # file, start, gain dB, trim seconds or None, fade out
 ('01_crayon', 0.0, -4, 3.0), ('01_tv_far', 0.0, -20, 6.0), ('02_tape', st['02'] + 0.6, -4, None),
 ('03_radio_tap', st['03'], -12, None), ('04_dishes', st['04'], -16, None),
 ('05_stairs', st['05'], -6, 2.5), ('06_lobby', st['06'], -6, 2.5), ('07_door', st['07'], -3, None),
 ('08_cabinet', st['08'], -6, None), ('09_balcony', st['09'], -8, None), ('10_key', st['10'] + 0.2, -6, None),
 ('12_paper', st['12'], -6, None), ('13_tape_glass', st['13'] + 0.4, -6, None),
]

def build_segments():
    tower_frames(); rec_overlay(); year('1997', '1997'); year('2027', '2027')
    for i, (n, img, d, z0, z1, pov, tr) in enumerate(SH):
        dd = d + (tr[1] if tr else 0)
        fr = round(dd * FPS)
        out = f'{SEG}/{n}.mp4'
        if n == '14':
            # sketch 1.4 s, dissolve 0.9 s into the render
            # the yellowed drawing, its tower aligned on the real tower (green band = sky garden),
            # holds 1.0 s, then turns into render 07 (T14 = fade | smoothup)
            t14 = os.environ.get('T14', 'fade')
            run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-i', SEG + '/t07_drawing.png', '-loop', '1', '-i', SEG + '/t07.png',
                 '-filter_complex', f"[0]scale={W}:{H},format=yuv420p,fps={FPS},trim=duration={dd}[a];[1]scale={W}:{H},format=yuv420p,fps={FPS},trim=duration={dd}[b];"
                 f"[a][b]xfade=transition={t14}:duration=1.5:offset=1.0,trim=duration={dd}[x];"
                 f"[x]scale=1440:2560,zoompan=z='1+0.05*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS}[z];"
                 f"movie='{TAG}',scale={W}:{H},format=rgba,loop=-1:1,fade=in:st=2.6:d=0.6:alpha=1[c];[z][c]overlay=shortest=1,format=yuv420p",
                 '-frames:v', str(fr), '-c:v', 'libx264', '-crf', '18', out]); continue
        shake = "+5*sin(on/5)+3*sin(on/2.3)" if pov else ""
        shakey = "+4*sin(on/4.1)+2*sin(on/1.9)" if pov else ""
        vf = (f"scale=1440:2560:force_original_aspect_ratio=increase,crop=1440:2560,"
              f"zoompan=z='{z0}+({z1}-{z0})*on/{fr}':x='iw/2-(iw/zoom/2){shake}':y='ih/2-(ih/zoom/2){shakey}':d={fr}:s={W}x{H}:fps={FPS},format=yuv420p")
        run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-i', img, '-vf', vf, '-frames:v', str(fr), '-c:v', 'libx264', '-crf', '18', out])

def picture():
    ins = []; pre = ''
    for i, s in enumerate(SH):
        ins += ['-i', f'{SEG}/{s[0]}.mp4']; pre += f'[{i}]fps={FPS},settb=1/{FPS},setpts=N/{FPS}/TB[i{i}];'
    chain = '[i0]'; acc = SH[0][2] + (SH[0][6][1] if SH[0][6] else 0); lab = 'i0'
    for i in range(1, len(SH)):
        tr = SH[i - 1][6]
        nxt = f'c{i}'
        if tr:
            off = acc - tr[1]
            pre += f'[{lab}][i{i}]xfade=transition={tr[0]}:duration={tr[1]}:offset={off:.3f},settb=1/{FPS}[{nxt}];'
            acc = off + SH[i][2] + (SH[i][6][1] if SH[i][6] else 0)
        else:
            pre += f'[{lab}][i{i}]concat=n=2:v=1,settb=1/{FPS}[{nxt}];'
            acc += SH[i][2] + (SH[i][6][1] if SH[i][6] else 0)
        lab = nxt
    # overlays: REC on POV shots, years, captions
    ov = [('rec', st['04'], st['10'])]
    ov += [('year_1997', 0.3, st['02'] + 2.6), ('year_2027', st['03'] + 0.3, st['03'] + 2.9)]
    caps = []
    for f, at, parts in VO:
        for k, (txt, a, b) in enumerate(parts):
            nm = f'{f}_{k}'; cap(nm, txt); caps.append((f'cap_{nm}', at + a, at + b + 0.2))
    ov += caps
    idx = len(SH); oin = []
    for nm, a, b in ov:
        p = f'{SEG}/{nm}.png' if nm.startswith(('cap_', 'year_')) else f'{SEG}/{nm}.png'
        oin += ['-loop', '1', '-i', p]
        pre += f'[{idx}]scale={W}:{H},format=rgba[o{idx}];[{lab}][o{idx}]overlay=enable=\'between(t,{a:.2f},{b:.2f})\':shortest=1[p{idx}];'
        lab = f'p{idx}'; idx += 1
    pre += f'[{lab}]trim=duration={TOTAL},format=yuv420p[v]'
    run(['ffmpeg', '-y', '-loglevel', 'error'] + ins + oin + ['-filter_complex', pre, '-map', '[v]', '-c:v', 'libx264', '-crf', '18', E + '/picture.mp4'])

def mix():
    ins = []; fl = ''; labs = []; i = 0
    for f, at, _ in VO:
        ins += ['-i', f'{V}/{f}.mp3']; ms = int(at * 1000)
        fl += f'[{i}]aresample=48000,volume=2dB,adelay={ms}|{ms}[a{i}];'; labs.append(f'a{i}'); i += 1
    for f, at, g, tr in SFX:
        ins += ['-i', f'{S}/{f}.mp3']; ms = int(at * 1000)
        trim = f'atrim=0:{tr},afade=t=out:st={tr-0.3}:d=0.3,' if tr else ''
        fl += f'[{i}]aresample=48000,{trim}volume={g}dB,adelay={ms}|{ms}[a{i}];'; labs.append(f'a{i}'); i += 1
    ins += ['-i', M]; ms = int(MUSIC_AT * 1000)
    fl += f'[{i}]aresample=48000,volume=-3dB,adelay={ms}|{ms},afade=t=out:st={TOTAL-1.5}:d=1.5[a{i}];'; labs.append(f'a{i}')
    fl += ''.join(f'[{l}]' for l in labs) + f'amix=inputs={len(labs)}:normalize=0:duration=longest,atrim=0:{TOTAL}[m]'
    run(['ffmpeg', '-y', '-loglevel', 'error'] + ins + ['-filter_complex', fl, '-map', '[m]', '-ac', '2', '-ar', '48000', E + '/mix_raw.wav'])
    o = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', E + '/mix_raw.wav', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1]); print('raw I', I)
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', E + '/mix_raw.wav', '-af', f'volume={-14 - I}dB,alimiter=limit=0.84:level=false', E + '/mix.wav'])

if __name__ == '__main__':
    build_segments(); picture(); mix()
    out = E + '/animatic_promise_v1.mp4'
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', E + '/picture.mp4', '-i', E + '/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out])
    print(out)
