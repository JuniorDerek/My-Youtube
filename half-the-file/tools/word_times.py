#!/usr/bin/env python3
"""Find the second every word is spoken, so pictures and captions can land on it.

    python3 word_times.py part-01.txt part-01.wav part-01.json

part-01.txt  the exact narration for that part, plain words, numbers written out as spoken
part-01.wav  the recording of that part
part-01.json result: [[word, start_second, uncertainty], ...]

Needs ffmpeg with the "flite" filter, gcc, numpy. No internet, no speech model.
How it works: 1) real pauses in the voice are matched to sentence lengths; 2) each sentence is
spoken by two robot voices, and dynamic time warping finds where each word falls in the real voice.
Check anything the tool prints under LOOK AT THESE by eye before building on it.
"""
import ctypes, hashlib, json, os, re, subprocess, sys, tempfile
from multiprocessing import Pool
import numpy as np

SR, HOP, M = 16000, 160, 26
HERE = os.path.dirname(os.path.abspath(__file__))
VOICES = ('rms', 'awb')


def ffread(args):
    r = subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error'] + args + ['-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True)
    if r.returncode or not r.stdout:
        sys.exit('ffmpeg failed: ' + r.stderr.decode()[-400:])
    return np.frombuffer(r.stdout, 'i2') / 32768.


def library():
    src = os.path.join(HERE, 'dtw.c')
    so = os.path.join(tempfile.gettempdir(), 'htf_dtw_%s.so' % hashlib.md5(open(src, 'rb').read()).hexdigest()[:8])
    if not os.path.exists(so):
        tmp = so + str(os.getpid())
        subprocess.run(['gcc', '-O3', '-shared', '-fPIC', '-o', tmp, src, '-lm'], check=True)
        os.replace(tmp, so)
    L = ctypes.CDLL(so); L.dtw.restype = ctypes.c_double
    return L


_mel = lambda f: 1127 * np.log(1 + f / 700)
_F, _c = np.linspace(0, 8000, 257), np.linspace(_mel(80), _mel(7000), M + 2)
FB = np.array([np.clip(np.minimum((_mel(_F) - _c[i]) / (_c[i+1] - _c[i]), (_c[i+2] - _mel(_F)) / (_c[i+2] - _c[i+1])), 0, None) for i in range(M)])
DCT = np.array([[np.cos(np.pi * k * (j + .5) / M) for j in range(M)] for k in range(1, 14)])


def raw(x):
    x = np.append(x[0], x[1:] - .95 * x[:-1])
    if len(x) < 400: x = np.pad(x, (0, 400 - len(x)))
    n = max(1, (len(x) - 400) // HOP + 1)
    X = np.lib.stride_tricks.sliding_window_view(x, 400)[::HOP][:n] * np.hamming(400)
    P = np.log(np.abs(np.fft.rfft(X, 512)) ** 2 @ FB.T + 1e-6)
    return np.c_[P @ DCT.T, P.mean(1)]


def norm(C):
    C = (C - C.mean(0)) / (C.std(0) + 1e-6); C[:, -1] *= 1.5
    return np.c_[C, 1.5 * (np.gradient(C, axis=0) if len(C) > 1 else C * 0)]


def dtw(A, B, open_end=0, pen=.6):
    A, B = np.ascontiguousarray(A, 'f4'), np.ascontiguousarray(B, 'f4')
    o = np.zeros(len(A), 'i4'); fp = ctypes.POINTER(ctypes.c_float)
    LIB.dtw(A.ctypes.data_as(fp), len(A), B.ctypes.data_as(fp), len(B), A.shape[1], open_end, ctypes.c_double(pen), o.ctypes.data_as(ctypes.POINTER(ctypes.c_int)))
    return o


def say(text, voice):
    with tempfile.NamedTemporaryFile('w', suffix='.txt') as f:
        f.write(text); f.flush()
        x = ffread(['-f', 'lavfi', '-i', f'flite=textfile={f.name}:voice={voice}'])
    e = np.where(abs(x) > .01)[0]
    return x[max(0, e[0] - 160):e[-1] + 160]


def align_sentence(job):
    vo, off, text = job
    toks = text.split(); W = [spoken(t) for t in toks]; n = len(vo) // 160
    if n < 5: return [(t, round(off, 2), 9.) for t in toks]
    e = np.sqrt((vo[:n*160].reshape(-1, 160) ** 2).mean(1)); loud = np.convolve(e, np.ones(5) / 5, 'same') > .006
    C = raw(vo); loud = loud[:len(C)]; idx = np.where(loud)[0]
    if len(idx) < 5: idx = np.arange(len(C))
    V = norm(C[idx].copy()); res = []
    for v in VOICES:
        B = raw(say(' '.join(W), v)); fb = norm(B.copy()); wb = [0]
        for k in range(1, len(W)):
            wb.append(int(dtw(norm(raw(say(' '.join(W[:k]), v))), fb, 1)[-1]))
        keep = np.where(B[:, -1] > B[:, -1].max() - 9)[0]; mp = np.searchsorted(keep, np.arange(len(B)))
        p = dtw(norm(B[keep]), V)
        res.append([off + idx[p[min(mp[min(b, len(B) - 1)], len(keep) - 1)]] * .01 for b in wb])
    r = np.maximum.accumulate(np.median(res, 0))
    return [(t, round(float(a), 2), round(float(b), 2)) for t, a, b in zip(toks, r, np.ptp(res, 0) / 2)]


def snap(words, P):
    """a word after a comma or colon starts where the real breath ends"""
    W = [list(w) for w in words]
    for i in range(1, len(W)):
        if re.search(r'[,;:]["”’\']?$', W[i-1][0]):
            c = [b for a, b in P if abs(b - W[i][1]) < .8 and a > W[i-1][1]]
            if c:
                t = min(c, key=lambda b: abs(b - W[i][1])); W[i][1] = round(max(t - .02, W[i-1][1]), 2)
                for k in range(i + 1, len(W)):
                    if W[k][1] < W[k-1][1] + .08: W[k][1] = round(W[k-1][1] + .12, 2)
                    else: break
    return W


def spoken(w):
    return re.sub(r"[^A-Za-z0-9]", '', w) or 'and'


def syllables(w):
    w = re.sub(r'[^a-z]', '', w.lower())
    return max(1, len(re.findall(r'[aeiouy]+', re.sub(r'e$', '', w)))) if w else 0


def sentences(text):
    return [q.strip() for para in text.split('\n') if para.strip() for q in re.split(r'(?<=[.?!])["”’\']?\s+', para.strip()) if q.strip()]


def pauses(vo, shortest=14):
    e = np.sqrt((vo[:len(vo)//160*160].reshape(-1, 160) ** 2).mean(1)); q = e < np.percentile(e, 95) * .05; P = []; i = 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            if j - i >= shortest: P.append((i / 100, j / 100))
            i = j
        else: i += 1
    return P


def sentence_starts(vo, S):
    """match real pauses to sentence lengths (dynamic programming)"""
    T = len(vo) / SR; P = pauses(vo); start, end = 0., T
    if P and P[-1][1] > T - .05: end = P[-1][0]; P = P[:-1]
    if P and P[0][0] < .05: start = P[0][1]; P = P[1:]
    L = np.array([sum(syllables(w) for w in s.split()) for s in S], float); speed = (end - start - sum(b - a for a, b in P)) / L.sum()
    talk = lambda a, b: b - a - sum(max(0, min(b, d) - max(a, c)) for c, d in P)
    B = [(start, start)] + P; m, K = len(B), len(S)
    if m < K: sys.exit(f'Only {m - 1} pauses for {K} sentences. Does the text match this recording?')
    D = np.full((K + 1, m + 1), 1e9); W = np.zeros((K + 1, m + 1), int); D[0, 0] = 0
    for k in range(1, K + 1):
        for j in range(k, m + 1):
            if (j == m) != (k == K): continue
            b = end if j == m else B[j][0]; gap = 0 if j == m else min(.8, B[j][1] - B[j][0])
            for i in range(max(k - 1, j - 25), j):
                if D[k-1, i] > 1e8: continue
                ex = L[k-1] * speed; c = D[k-1, i] + ((talk(B[i][1], b) - ex) / (.25 + .16 * ex)) ** 2 - 3 * gap
                if c < D[k, j]: D[k, j] = c; W[k, j] = i
    j, out = m, []
    for k in range(K, 0, -1):
        i = W[k, j]; a, b = B[i][1], end if j == m else B[j][0]
        out.append((max(0, a - .03), b, talk(a, b) / (L[k-1] * speed))); j = i
    return out[::-1]


LIB = library()

if __name__ == '__main__':
    if len(sys.argv) != 4: sys.exit(__doc__)
    text = open(sys.argv[1], encoding='utf8').read().replace('’', "'")
    if re.search(r'\d', text): print('WARNING: digits in the text. Write numbers the way they are spoken (nineteen eighteen).')
    vo = ffread(['-i', sys.argv[2]]); S = sentences(text); X = sentence_starts(vo, S)
    with Pool() as p:
        R = p.map(align_sentence, [(vo[int(a*SR):int((b+.05)*SR)], a, s) for s, (a, b, _) in zip(S, X)], 1)
    P = pauses(vo, 9); R = [snap(r, P) for r in R]
    json.dump([list(w) for r in R for w in r], open(sys.argv[3], 'w'))
    bad = []
    for s, r, (a, b, q) in zip(S, R, X):
        print(f'{a:7.2f}  ' + ' '.join(f'{w}@{t:.2f}' for w, t, _ in r))
        if not .72 < q < 1.38 and len(s.split()) > 2: bad.append(f'{a:7.2f}  sentence is {q:.2f}x the expected length: {s[:60]}')
        bad += [f'{t:7.2f}  "{w}" uncertain by {u:.2f} s' for w, t, u in r if u > .35]
    print('\nLOOK AT THESE' if bad else '\nNothing looks off.'); print('\n'.join(bad))
