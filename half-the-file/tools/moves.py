"""Moves for the big moments, where the words themselves turn into the picture. See handbook/09-cinetic-motion.md.
Built on Cinetic Studio 3.1 (tools/cinetic, MIT, by Leonxlnx). Needs: pip install -r tools/cinetic/requirements.txt, ffmpeg, libegl1.

Every function draws one moment on a Skia canvas `c` from the voice time in seconds, so words land where word_times.py says.
Try them all:  python3 tools/demo/demo_moves.py /tmp/moves"""
import math, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{HERE}/cinetic/scripts')
import cv2, numpy as np, skia as sk
import fx, graphic, kinetic, lettering, motion

W, H = 1920, 1080
BONE, INK, RED = 0xE9E1D0, 0x0C0B0A, 0xC42C1E
FONT = f'{HERE}/fonts/RobotoSerif-Condensed800.ttf'
PART = os.environ.get('MOVES_PART', '').split('|') if os.environ.get('MOVES_PART') else None
SMOOTH = sk.SamplingOptions(sk.CubicResampler.CatmullRom())

# ---- curves. x runs 0 to 1 over the given time
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def land(v, start, dur): x = clamp((v - start) / dur); return 1 - (1 - x) ** 4 * (1 + 4 * x)   # arrives fast, settles long. For anything that appears
def glide(v, a, b): x = clamp((v - a) / (b - a)); return x * x * x * (x * (6 * x - 15) + 10)    # rest to rest. For anything already on screen
def rush(v, a, b): return clamp((v - a) / (b - a)) ** 3                                          # leaves faster and faster. Cut on its last frame
def mix(a, b, p): return a + (b - a) * p
def grow(a, b, p): return math.exp(mix(math.log(a), math.log(b), p))                             # every zoom uses this, never mix

# ---- type and pictures
def ink(colour, alpha=1.): return sk.Paint(AntiAlias=True, Color=(int(255 * clamp(alpha)) << 24) | colour)
def line(text, size=170, x=W / 2, y=H / 2, font=FONT): return lettering.shape(font, text, tracking=-.012).place(size, x, y, align=.5, center_ink=True)
def words(run): return [p.path for p in kinetic.Phrase(run).parts]
def move(path, x=0, y=0, scale=1., cx=W / 2, cy=H / 2):
    q = sk.Path(); path.transform(sk.Matrix.MakeAll(scale, 0, cx - cx * scale + x, 0, scale, cy - cy * scale + y, 0, 0, 1), q); return q
def picture(src):
    """A photo path or an RGB array, made to fill the frame."""
    a = cv2.imread(src)[:, :, ::-1] if isinstance(src, str) else src
    s = max(W / a.shape[1], H / a.shape[0]); a = cv2.resize(a, None, fx=s * 1.001, fy=s * 1.001, interpolation=cv2.INTER_LANCZOS4)
    y, x = (a.shape[0] - H) // 2, (a.shape[1] - W) // 2; a = a[y:y + H, x:x + W]
    return sk.Image.fromarray(np.dstack([a, np.full((H, W), 255, 'u1')]).copy(), colorType=sk.kRGBA_8888_ColorType)
def show(c, im, zoom=1., cx=W / 2, cy=H / 2):
    c.save(); c.translate(cx, cy); c.scale(zoom, zoom); c.translate(-cx, -cy); c.drawImage(im, 0, 0, SMOOTH); c.restore()
def label(c, text, v, start, colour=BONE, x=110, y=1000):
    r = lettering.shape(FONT, text).place(30, x, y); k = glide(v, start, start + .25); c.drawPath(move(r.path, 2, 2), ink(0, .5 * k)); c.drawPath(r.path, ink(colour, .92 * k))

# ---- 1. words by exposure: no movement at all. For quotes and the strongest lines
def expose(c, run, times, v, colour=BONE, skip=()):
    for i, (w, t) in enumerate(zip(words(run), times)):
        if v >= t - .02 and i not in skip: c.drawPath(w, ink(colour, glide(v, t - .02, t + .12)))

# ---- 2. the line splits along its middle and the picture is behind it
def crack(c, run, times, v, opens, full, draw_picture, inside=None, gap=96):
    seam = run.anchor()[1] + 6; g = gap * land(v, opens, .75) + rush(v, full - .5, full) * 1400; up, down = seam - g / 2, seam + g / 2
    if g > .5: c.save(); c.clipRect(sk.Rect.MakeLTRB(0, up, W, down), True); draw_picture(c, v); inside and inside(c, v); c.restore()
    for w, t in zip(words(run), times):
        if v < t: continue
        for box, shift in ((sk.Rect.MakeLTRB(0, 0, W, seam), -g / 2), (sk.Rect.MakeLTRB(0, seam, W, H), g / 2)):
            c.save(); c.translate(0, shift); c.clipRect(box, g > .5); c.drawPath(move(w, 0, 14 * (1 - land(v, t, .25))), ink(BONE)); c.restore()

# ---- 3. words rise from behind something real and ride its edge
def ride(c, run, times, v, edge, colour=INK, lift=52, rise=118):
    """edge: 240 heights in pixels, one every 8 px, of the ridge, roof or wave in this frame. Smooth it over about 70 px."""
    X = np.arange(240) * 8.; y = np.asarray(edge, float) - lift; p = np.vstack([[-900, y[0]], np.column_stack([X, y]), [W + 900, y[-1]]])
    mid = float(np.hypot(*np.diff(p[:int(np.searchsorted(X, W / 2)) + 2], axis=0).T).sum())
    hide = sk.Path(); hide.addPoly([sk.Point(-10, -10), sk.Point(W + 10, -10)] + [sk.Point(float(a) + (10 if a > W - 20 else 0), float(b) + 3) for a, b in zip(X[::-1], np.asarray(edge)[::-1])] + [sk.Point(-10, float(edge[0]))], True)
    c.save(); c.clipPath(hide, True)
    for cluster, path in graphic.TypeOnPath(run).pieces(motion.Polyline(p), mid, extend=True):
        t = times[run.text[:cluster.start].count(' ')]
        if v >= t: c.drawPath(move(path, 0, rise * (1 - land(v, t - .02, .42))), ink(colour))
    c.restore()

# ---- 4. a picture plays inside the letters, then one letter opens and we are in it (or run it backwards to land on a name)
class Window:
    def __init__(s, run, letter, occurrence=0): s.run = run; w = lettering.ink_window(run.select(letter, occurrence).path); s.x, s.y = w.center; s.full = w.cover(W + 30, H + 30)
    def draw(s, c, p, draw_picture):
        """p = 0: the word at rest. p = 1: the letter covers the frame."""
        c.save(); c.clipPath(move(s.run.path, (W / 2 - s.x) * p, (H / 2 - s.y) * p, grow(1, s.full, p), s.x, s.y), True); draw_picture(c); c.restore()

# ---- 5. a dot (full stop, the dot of a question mark or an i) swallows the frame
class Dot:
    def __init__(s, run, letter='?', occurrence=0):
        parts = sorted(graphic.outlines(run.select(letter, occurrence).path, resolve=True), key=lambda p: p.computeTightBounds().bottom()); s.path = parts[0] if letter in 'ij' else parts[-1]
        b = s.path.computeTightBounds(); s.x, s.y = b.centerX(), b.centerY(); s.full = 2.3 * math.hypot(max(s.x, W - s.x), max(s.y, H - s.y)) / b.width()
    def draw(s, c, p, colour=INK): c.drawPath(move(s.path, 0, 0, grow(1, s.full, p), s.x, s.y), ink(colour))

# ---- 6. a word is carried off as sand, left edge first
class Sand:
    def __init__(s, path, grains=52000, seed=51):
        b = path.computeTightBounds(); s.path = path; s.x, s.y, s.w, s.h = int(b.left()) - 420, int(b.top()) - 420, 1500, 1000; a = np.zeros((s.h, s.w), 'u1')
        f = sk.Surface.MakeRasterDirect(sk.ImageInfo.MakeA8(s.w, s.h), a, s.w); q = f.getCanvas(); q.translate(-s.x, -s.y); q.drawPath(path, ink(0xFFFFFF)); del f
        a = a.astype('f4') / 255; r = np.random.default_rng(seed); s.p = fx.ink_points(a, grains, seed=seed); n = len(s.p); s.dens = float(a.sum()) / n
        s.lag = (s.p[:, 0] - s.p[:, 0].min()) / np.ptp(s.p[:, 0]) * .30 + r.random(n) * .20; s.speed = .55 + r.random(n) ** 2 * 1.9; s.up = r.normal(0, 1, n)
    def draw(s, c, v, start, colour=BONE):     # lasts 1.1 s
        if v < start: return c.drawPath(s.path, ink(colour))
        if v > start + 1.15: return
        a = np.clip((v - start - s.lag) / .62, 0, 1); e = a * a * (1.2 + a); x = s.p[:, 0] + e * 430 * s.speed; y = s.p[:, 1] - e * (70 + 62 * s.up) + 18 * a * np.sin(s.p[:, 0] / 47 + a * 5)
        k = s.dens * 1.15 * (1 - np.clip((a - .45) / .55, 0, 1)) * (1 - .25 * (a > 0)); ok = (x > 1) & (x < s.w - 2) & (y > 1) & (y < s.h - 2) & (k > 0)
        graphic.cover(c, np.clip(fx.deposit(np.column_stack([x, y])[ok], (s.h, s.w), weight=k[ok]), 0, 1), ink(colour), (s.x, s.y, s.x + s.w, s.y + s.h))

# ---- 7. the empty place a word left opens into a picture and pushes the rest of the line away
def gap(c, before, hole, v, opens, full, draw_picture, height=230):
    """before: the words still standing. hole: bounds of the missing word."""
    k = glide(v, opens, opens + .28); o = glide(v, full - .54, full); cy = hole.centerY(); l = mix(hole.left() - 30 * k, 0, o); r = mix(hole.left() + (hole.width() + 30) * k, W, o)
    tall = mix(20 + (height - 20) * k, H, o); top = mix(cy - tall / 2, 0, o); push = min(0, l - max(p.computeTightBounds().right() for p in before) - 30)
    for p in before: c.drawPath(move(p, push), ink(BONE))
    if k > 0: c.save(); c.clipRect(sk.Rect.MakeLTRB(l, top, r, top + tall), True); draw_picture(c, (l + r) / 2, top + tall / 2, o); c.restore()

# ---- rendering
class Moves:
    """scenes: [(start second, function(canvas, voice time))]. fast: [(from, to)] stretches that need motion blur."""
    def __init__(s, scenes, end, fast=(), start=None, fps=60): s.scenes, s.end, s.fast, s.fps = scenes, end, fast, fps; s.start = scenes[0][0] if start is None else start; s.n = int(round((end - s.start) * fps))
    def frame(s, v):
        i = max(k for k, (t, _) in enumerate(s.scenes) if t <= v + 1e-6); lo = s.scenes[i][0]; hi = s.scenes[i + 1][0] if i + 1 < len(s.scenes) else s.end + 1
        n = 16 if any(a <= v < b for a, b in s.fast) else 1; total = np.zeros((H, W, 3), 'f4'); f = sk.Surface.MakeRaster(sk.ImageInfo.Make(W, H, sk.kRGBA_8888_ColorType, sk.kPremul_AlphaType)); c = f.getCanvas()
        for j in range(n):          # half a frame of exposure, never across a cut
            c.save(); c.clear(0xFF000000 | INK); s.scenes[i][1](c, clamp(v + ((j + .5) / n - .5) * .5 / s.fps if n > 1 else v, lo + 1e-6, hi - 1e-6)); c.restore(); total += f.makeImageSnapshot().toarray(colorType=sk.kRGBA_8888_ColorType)[:, :, :3]
        a = total / (255 * n); l = a.mean(2, keepdims=True); g = cv2.resize(np.random.default_rng(int(v * 24)).normal(0, 1, (720, 1280)).astype('f4'), (W, H))[..., None]
        return (np.clip(a + g * (.010 + .030 * np.sqrt(np.clip(l * (1 - l), 0, 1))), 0, 1) * 255 + .5).astype('u1')
    def stills(s, path, times):
        if PART: return
        o = [cv2.resize(s.frame(t), (640, 360), interpolation=cv2.INTER_AREA) for t in times]; [cv2.putText(q, f'{t:.2f}', (8, 22), 0, .6, (255, 70, 70), 2) for q, t in zip(o, times)]
        while len(o) % 4: o.append(o[0] * 0)
        cv2.imwrite(path, np.vstack([np.hstack(o[i:i + 4]) for i in range(0, len(o), 4)])[:, :, ::-1])
    def _part(s, a, b, path):
        cv2.setNumThreads(1)
        p = subprocess.Popen(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(s.fps), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-threads', '1', path], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(s.frame(s.start + i / s.fps).tobytes())
        p.stdin.close(); assert p.wait() == 0
    def render(s, out, sound=None, cores=None):
        """Runs your script again once per part, each in its own process, so call it last. (Forking after Skia has drawn hangs.)"""
        if PART: s._part(int(PART[0]), int(PART[1]), PART[2]); sys.stdout.flush(); os._exit(0)
        n = cores or os.cpu_count(); m = n * 2; jobs = [(s.n * k // m, s.n * (k + 1) // m, os.path.abspath(f'{out}.{k:02d}.mp4')) for k in range(m)]
        def one(job): subprocess.run([sys.executable, *sys.argv], env=dict(os.environ, MOVES_PART='|'.join(map(str, job))), check=True, stdout=subprocess.DEVNULL)
        with ThreadPoolExecutor(n) as ex: list(ex.map(one, jobs))
        parts = [j[2] for j in jobs]; open(f'{out}.txt', 'w').writelines(f"file '{p}'\n" for p in parts)
        subprocess.run(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{out}.txt', *(['-i', sound, '-c:a', 'aac', '-b:a', '256k', '-ar', '48000'] if sound else []), '-c:v', 'copy', '-t', str(s.n / s.fps), '-movflags', '+faststart', out], check=True)
        [os.remove(p) for p in parts + [f'{out}.txt']]
