"""Half The File starter kit: draw shots that are locked to the spoken words, and render them.

See demo/demo.py for a complete working example. Needs Pillow, numpy, ffmpeg.

The timing rule is built in: headline() is given the words the voice says, looks up when they are
said, and refuses to draw if they are not spoken inside that shot. Nothing can show early or late.

v = seconds in the recording. The film starts PRE seconds before the recording.
"""
import json, math, os, re, subprocess, sys, tempfile
from multiprocessing import get_context
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

W, H, FPS, PRE = 1920, 1080, 24, .6
BONE, RED, BLACK, INK, PAPER = (233, 225, 208), (196, 44, 30), (12, 11, 10), (40, 33, 28), (214, 204, 178)
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
_f = {}


def font(name, size, weight=None):
    """LeagueGothic (posters, Shorts), Caslon / CaslonI (quotes, labels), Courier (documents), Film (new film titles)"""
    k = (name, size, weight)
    if k not in _f:
        f = ImageFont.truetype(f"{FONTS}/{'RobotoSerif-Condensed800' if name == 'Film' else name}.ttf", size)
        if name in ('Caslon', 'CaslonI'): f.set_variation_by_axes([weight or 400])
        if name == 'LeagueGothic': f.set_variation_by_axes([100])
        _f[k] = f
    return _f[k]


def ease(x):
    x = max(0., min(1., x)); return x * x * (3 - 2 * x)


# ---------- words ----------
class Words:
    def __init__(self, path):
        self.w = [(re.sub(r'[^a-z0-9]', '', a.lower()), t) for a, t, *_ in json.load(open(path))]
        self.end = self.w[-1][1] + .9

    def times(self, phrase, nth=0, after=-1):
        """start second of each word of a phrase, exactly as it stands in the script"""
        p = [re.sub(r'[^a-z0-9]', '', x.lower()) for x in phrase.split()]
        h = [i for i in range(len(self.w) - len(p) + 1) if [a for a, _ in self.w[i:i+len(p)]] == p and self.w[i][1] >= after]
        if len(h) <= nth: raise ValueError(f'"{phrase}" is not spoken in this part')
        return [self.w[h[nth] + k][1] for k in range(len(p))]

    def at(self, phrase, nth=0, after=-1): return self.times(phrase, nth, after)[0]


# ---------- pictures ----------
def tone(grey, lo=(10, 10, 11), mid=(98, 92, 83), hi=(232, 222, 202)):
    """old-photo colour: warm bone highlights, near black shadows"""
    return Image.merge('RGB', [grey.point([int(np.interp(v, [0, 118, 255], [lo[c], mid[c], hi[c]])) for v in range(256)]) for c in range(3)])


def photo(path, box=(0, 0, 1, 1), colour=False):
    """box = the part to use, as shares of the picture. Crop caption strips and borders off here."""
    m = Image.open(path).convert('RGB' if colour else 'L'); w, h = m.size
    return ImageOps.autocontrast(m.crop((int(box[0]*w), int(box[1]*h), int(box[2]*w), int(box[3]*h))), 1)


def camera(im, cx, cy, share):
    """a frame of the picture: centre cx,cy (0 to 1) and share of its width in view"""
    w = min(im.width * share, im.height * W / H); h = w * H / W
    x = min(max(cx * im.width, w / 2), im.width - w / 2); y = min(max(cy * im.height, h / 2), im.height - h / 2)
    f = im.transform((W, H), Image.AFFINE, (w / W, 0, x - w / 2, 0, h / H, y - h / 2), Image.BICUBIC)
    return f if f.mode == 'RGB' else tone(f)


def move(im, u, d, a, b):
    """slow camera move from a to b, each (cx, cy, share). u = seconds into the shot, d = its length"""
    k = u / max(d, .01); return camera(im, *[a[i] + (b[i] - a[i]) * k for i in range(3)])


_y, _x = np.mgrid[0:H//4, 0:W//4]
def shade(im, side='b', k=.75):
    """darken one side (b, l, r) so words stay readable on a photo"""
    g = {'b': np.clip((_y / (H/4) - .45) / .55, 0, 1), 'r': np.clip((_x / (W/4) - .38) / .3, 0, 1), 'l': np.clip(1 - _x / (W/4) / .6, 0, 1)}[side]
    im.paste(BLACK, (0, 0), Image.fromarray((g * 255 * k).astype('u1')).resize((W, H), Image.BICUBIC)); return im


def dark(): return Image.new('RGB', (W, H), (13, 12, 11))


# ---------- words on screen ----------
_shot = [None]
def _spoken_here(t, phrase):
    if _shot[0] and not _shot[0][0] - .06 <= t < _shot[0][1]:
        raise ValueError(f'"{phrase}" is spoken at {t:.2f} s, outside this shot ({_shot[0][0]:.2f} to {_shot[0][1]:.2f})')


def headline(im, v, words, say, show=None, x=110, y=930, size=170, col=BONE, style='film', after=-1, until=None):
    """show words as they are spoken. say = the spoken words. show = what to print, if different ("306").
    With no show, each word lands on its own time. style: 'film' (current) or 'poster' (videos 2 and 3)"""
    T = words.times(say, after=after); _spoken_here(T[0], say); _spoken_here(T[-1], say)
    items = [(show, T[0])] if show else list(zip(say.split(), T))
    out = 1 if until is None else 1 - ease((v - until + .22) / .22)
    f = font('Film' if style == 'film' else 'LeagueGothic', size); m = Image.new('L', (W, H)); X = x
    for w, t in items:
        w = w if style == 'film' else w.upper(); k = ease((v - t + .05) / .16) * out
        if k > 0:
            l = Image.new('L', (W, H)); ImageDraw.Draw(l).text((X, y), w, font=f, fill=int(255 * k), anchor='ls'); m = ImageChops.lighter(m, l)
        X += f.getlength(w + ' ')
        if X > W and v >= t: raise ValueError(f'headline runs off the frame: {say}')
    if not m.getbbox(): return im
    small = m.resize((W//4, H//4)); shadow = small.filter(ImageFilter.GaussianBlur(9)).point(lambda q: int(q * .55)).resize((W, H), Image.BICUBIC)
    im.paste((0, 0, 0), (0, 0), shadow)
    if style == 'film':   # soft edge and a little red halation, like type exposed on film. No movement.
        m = m.filter(ImageFilter.GaussianBlur(.9)); g = small.filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BICUBIC)
        im.paste(col, (0, 0), m); im.paste(ImageChops.screen(im, Image.merge('RGB', [g.point(lambda q, k=k: int(q * k)) for k in (.20, .085, .035)])))
    else: im.paste(col, (0, 0), m)
    return im


def label(im, text):
    """the honest label: what this really is. Use on every photo or film of another ship, person or year"""
    f = font('CaslonI', 32); m = Image.new('L', (W, H)); ImageDraw.Draw(m).text((W - 60, H - 46), text, font=f, fill=255, anchor='rs')
    im.paste((0, 0, 0), (0, 0), m.filter(ImageFilter.GaussianBlur(6)).point(lambda q: min(190, q * 3))); im.paste((224, 215, 196), (0, 0), m); return im


# ---------- finish and render ----------
_r = np.hypot((_x - W/8) / (W/8), (_y - H/8) / (H/8))
_VIG = Image.merge('RGB', [Image.fromarray((255 * (1 - .55 * np.clip(_r - .45, 0, 1) ** 1.5)).astype('u1')).resize((W, H), Image.BICUBIC)] * 3)
def finish(im, i):
    """vignette, grain that changes every frame, a hair of gate weave and flicker"""
    g = Image.fromarray((128 + np.random.default_rng(i % 12).standard_normal((H//2, W//2)) * 13).clip(0, 255).astype('u1')).resize((W, H), Image.BILINEAR)
    im = ImageChops.overlay(ImageChops.multiply(im, _VIG), Image.merge('RGB', [g] * 3))
    dx, dy = round(1.2 * math.sin(i * .9)), round(1.6 * math.sin(i * 1.7))
    im = ImageChops.offset(im.resize((W + 12, H + 8), Image.BILINEAR), dx, dy).crop((6, 4, W + 6, H + 4))
    return ImageEnhance.Brightness(im).enhance(1 + .018 * math.sin(i * 2.3))


class Film:
    """shots = [(start_second, draw)], draw(v, u, d) returns an Image. v = recording time, u = time in shot, d = shot length"""
    def __init__(self, shots, end): self.shots, self.end = shots, end; self.n = round((end + PRE) * FPS)

    def frame(self, i):
        v = i / FPS - PRE
        for k, (t, f) in enumerate(self.shots):
            b = self.shots[k+1][0] if k + 1 < len(self.shots) else self.end
            if v < b or k + 1 == len(self.shots):
                t = -PRE if k == 0 else t; _shot[0] = (t, b); return finish(f(v, max(0, v - t), b - t), i)

    def times(self, per=2):
        out = []
        for k, (t, _) in enumerate(self.shots):
            b = self.shots[k+1][0] if k + 1 < len(self.shots) else self.end; t = max(t, 0)
            out += [t + (b - t) * (j + 1) / per - .1 for j in range(per)]
        return out

    def stills(self, path, cols=4):
        """one contact sheet of every shot. ALWAYS look at this before rendering"""
        T = self.times(); o = Image.new('RGB', (480 * cols, 270 * math.ceil(len(T) / cols)))
        for k, v in enumerate(T):
            m = self.frame(int((v + PRE) * FPS)).resize((480, 270), Image.LANCZOS); ImageDraw.Draw(m).text((5, 4), f'{v:.1f}', fill=(255, 255, 0)); o.paste(m, (k % cols * 480, k // cols * 270))
        o.save(path); print(path, len(T), 'stills')

    def render(self, path, audio=None, workers=None):
        """audio must start PRE seconds before the voice (tools/mix.py does this)"""
        self.stills_ok(); workers = workers or os.cpu_count(); m = max(workers, self.n // 96); d = tempfile.mkdtemp(prefix='htf_')
        global _film; _film = self
        with get_context('fork').Pool(workers) as p: p.starmap(_chunk, [(d, k, self.n * k // m, self.n * (k + 1) // m) for k in range(m)], 1)
        open(f'{d}/l.txt', 'w').write(''.join(f"file '{k:04d}.mp4'\n" for k in range(m)))
        cmd = ['ffmpeg', '-nostdin', '-y', '-loglevel', 'error', '-f', 'concat', '-i', f'{d}/l.txt'] + (['-i', audio, '-c:a', 'aac', '-b:a', '320k', '-shortest'] if audio else [])
        subprocess.run(cmd + ['-c:v', 'copy', '-movflags', '+faststart', path], check=True)
        for f in os.listdir(d): os.remove(f'{d}/{f}')
        os.rmdir(d); print(path, f'{self.n / FPS:.1f} s')

    def stills_ok(self):
        for v in self.times(): self.frame(int((v + PRE) * FPS))   # raises here, not half way through a long render


def _chunk(d, k, a, b):
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '21', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-threads', '1', f'{d}/{k:04d}.mp4'], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(_film.frame(i).tobytes())
    p.stdin.close()
    if p.wait(): raise RuntimeError(f'chunk {k} failed')
