"""Sound mix for Go for Launch. usage: launch_mix.py cut.mp4 snd_dir vo_dir voice(chris|brian) music(dawn|pomp) out.mp4
SFX=dir (env): ElevenLabs effects (drum, steam, ok, warn, rocket1, rocket2, thump) instead of the Kolbo library ones.
PA=dir (env): "June, we have a problem." version, with pa.mp3 (announcer) and fix.mp3 (shorter narrator line) from that folder.
CLEAR=1 (with PA): open.mp3 "This is your app update." and cafe.mp3 "And this is you... buying coffee." (the ding falls in the pause); music starts on the logo.
GAG=clip.mp4,start (with CLEAR): the 28.12 cut with the cafe gag after the outro. Engines and launch 0.4 s shorter, joy 0.72 s, no "Next update" line, gag 27.52-30.00.
GAGWAV=file.wav: finished sound for the gag, instead of the sound of the clip."""
import os, subprocess, sys, numpy as np
cut, S, V, voice, music, out = sys.argv[1:]
R = 48000; N = 30 * R
def load(f, af=None):
    c = ['ffmpeg', '-v', 'error', '-i', f] + (['-af', af] if af else []) + ['-ac', '2', '-ar', str(R), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
g = lambda db: 10 ** (db / 20)
def fade(x, i=.01, o=.05):
    x = x.copy(); a, b = int(i * R), int(o * R)
    x[:a] *= np.linspace(0, 1, a)[:, None]; x[-b:] *= np.linspace(1, 0, b)[:, None]; return x
def put(bus, x, t, db=0):
    s = int(t * R); x = x[:max(0, N - s)]; bus[s:s + len(x)] += x * g(db)
GAG = os.environ.get('GAG')
def tm(t): return t if not GAG or t < 2.3 else t-.4 if t < 16.9 else t-.8 if t < 21.9 else t-2.48      # time in the old cut -> time in the gag cut
def speech(x, max_gap=.26):                      # trim silence, shorten long pauses
    e = np.array([np.abs(x[i:i + 480]).max() for i in range(0, len(x), 480)]) > .012
    keep, run, first = [], 0, False
    last = np.nonzero(e)[0][-1]
    for i, on in enumerate(e[:last + 6]):
        run = 0 if on else run + 1; first |= bool(on)
        if first and (on or run <= max_gap * 100 or i > last): keep.append(x[i * 480:(i + 1) * 480])
    return fade(np.concatenate(keep), .004, .03)

nat = load(cut)[:N]; nat = np.pad(nat, ((0, N - len(nat)), (0, 0)))
if GAG:
    c = lambda a, b: nat[int(round(a*R)):int(round(b*R))]; gf, gs = GAG.split(','); j = c(21.16, 21.88).copy(); j[-int(.04*R):] *= np.linspace(1, 0, int(.04*R))[:, None]
    gg = load(os.environ['GAGWAV'])[:int(2.48*R)] if os.environ.get('GAGWAV') else load(gf, f'atrim=start={gs}:duration=2.48,asetpts=PTS-STARTPTS')
    old = nat; nat = np.concatenate([c(0, 2.24), c(2.64, 16.88), c(17.28, 21.16), j, c(23.56, 30), np.pad(gg, ((0, int(2.48*R)-len(gg)), (0, 0)))])
else: old = nat
story = int(tm(25.56) * R)
room = old[int(6.7 * R):int(8.9 * R)]            # room tone under the silent laptop shots
for a, b in ((9.08, 11.08), (12.92, 13.52)): put(nat, fade(room[:int((b - a) * R)], .05, .05), tm(a))

sfx = np.zeros((N, 2), np.float32)
if os.environ.get('SFX'):
    E = os.environ['SFX']; x = {k: load(f'{E}/{k}.mp3') for k in ('drum', 'steam', 'ok', 'warn', 'rocket1', 'rocket2', 'thump')}
    on = lambda y: y[max(0, np.nonzero(np.abs(y).max(1) > .06 * np.abs(y).max())[0][0] - 96):]     # start on the attack
    pk = lambda y, d: y / np.abs(y).max() * g(d)
    put(sfx, fade(pk(on(x['drum']), -3), .001, .4), 0)
    put(sfx, fade(pk(x['steam'], -17)[:int((1.44 if GAG else 1.84) * R)], .15, .05), .8)
    for t in (9.28, 9.58, 13.0): put(sfx, fade(pk(on(x['ok']), -13), .001, .1), tm(t))
    put(sfx, fade(pk(on(x['warn']), -15), .001, .15), tm(10.08))
    put(sfx, fade(pk(on(x['rocket1']), -7)[:int((2.2 if GAG else 2.6) * R)], .002, .012), tm(14.68))                       # ignition
    put(sfx, fade(pk(x['rocket2'], -15)[:int((1.8 if GAG else 2.2) * R)], .5, .012), tm(15.08))                            # body of the roar; both stop dead at the cafe cut, 17.28
else:
    drum, chime, warn, rocket = (load(f'{S}/{k}.mp3') for k in ('drum', 'chime', 'warn', 'rocket'))
    put(sfx, drum, 0, 3)
    for t in (9.28, 9.58, 13.0): put(sfx, fade(chime[:int(1.2 * R)], .002, .4), t, -1)
    put(sfx, fade(warn[:int(.45 * R)], .01, .2), 10.08, -14)
    put(sfx, fade(rocket[:int(2.75 * R)], .05, .15), 14.68, -9)

vo = np.zeros((N, 2), np.float32); spans = []
PA = os.environ.get('PA')
lines = [(f'{V}/{voice}_{i}.mp3', t, sp) for i, t, sp in ((0, .9, 1), (1, 6.52, 1), (2, 10.02, 1), (3, 12.12, 1), (4, 23.6, 1.08))]
if PA:
    lines[2:4] = [(f'{PA}/fix.mp3', 11.5, 1.07)]
    x = speech(load(f'{PA}/pa.mp3', 'highpass=f=350,highpass=f=350,lowpass=f=3600,acompressor=threshold=-20dB:ratio=4:attack=3:release=80,aecho=0.9:0.5:28|61:0.22|0.12'))
    x *= .10 / np.sqrt((x[np.abs(x).max(1) > .02] ** 2).mean()); t = tm(10.16); put(vo, x, t); spans.append((t, t + len(x) / R))
CLEAR = PA and os.environ.get('CLEAR')
if CLEAR: lines[0] = (f'{PA}/open.mp3', 1.05, 1); lines.append((f'{PA}/cafe.mp3', 17.5, 1))
for f, t, sp in lines:
    x = speech(load(f, f'atempo={sp}'), .5 if 'cafe' in f else .26); x *= .11 / np.sqrt((x[np.abs(x).max(1) > .02] ** 2).mean())
    t = tm(t); put(vo, x, t); spans.append((t, t + len(x) / R))
print('narration', [(round(a, 2), round(b, 2)) for a, b in spans])

mus = np.zeros((N, 2), np.float32); m = load(f'{S}/{music}.mp3')
m *= .12 / np.sqrt((m ** 2).mean())
hit, joy, end = {'dawn': (18.28, 35.06, 138.27), 'pomp': (36.4, 43.98, 51.19)}[music]
seg = lambda a, d, i=.01, o=.1: fade(m[int(a * R):int((a + d) * R)], i, o)
put(mus, seg(hit - tm(14.68), tm(17.3), .04, .12), 0) if CLEAR else put(mus, seg(hit - 13.88, 16.5, .3, .12), .8)     # the big hit lands on the ignition, 14.68
put(mus, seg(joy, .70 if GAG else .78, .01, .06), tm(21.16))          # burst of joy, cut dead by the freeze
put(mus, seg(end, 2.0, .01, .5), tm(23.56))

# duck music under narration and dialogue
talk = spans + [(tm(2.8), tm(6.3)), (tm(14.25), tm(14.5))]
t = np.arange(N) / R; env = np.zeros(N)
for a, b in talk: env = np.maximum(env, np.clip(np.minimum((t - a + .12) / .12, (b + .25 - t) / .25), 0, 1))
mus *= (10 ** ((-3 - 8 * env) / 20))[:, None]
nat[:story] *= g(3)
mix = nat + sfx + vo + mus
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', cut, '-f', 'f32le', '-ar', str(R), '-ac', '2', '-i', '-', '-map', '0:v', '-map', '1:a',
  '-c:v', 'copy', '-af', 'loudnorm=I=-16:TP=-2:LRA=14,aresample=48000', '-c:a', 'aac', '-b:a', '256k', '-t', '30', out], input=mix.astype(np.float32).tobytes(), check=True)
