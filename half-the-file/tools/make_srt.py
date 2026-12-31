#!/usr/bin/env python3
"""Make a subtitle file from word times.

    python3 make_srt.py out.srt part-01.json:0.6 part-02.json:85.4 ...

The number after each part is the second in the finished film where that recording starts.
"""
import json, re, sys

def stamp(t):
    ms = int(round(t * 1000)); return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'

def lines(parts):
    out = []
    for f, off in parts:
        cur = []; W = json.load(open(f))
        for i, (w, t, *_) in enumerate(W):
            cur.append((w, t + off)); nxt = W[i+1][1] + off if i + 1 < len(W) else None
            if nxt is None or re.search(r'[.?!]["”’\']?$', w) or sum(len(a) + 1 for a, _ in cur) > 62 or (re.search(r'[,;:]$', w) and len(cur) > 6):
                out.append([cur[0][1], min(cur[-1][1] + .9, nxt or 1e9), ' '.join(a for a, _ in cur)]); cur = []
    for a, b in zip(out, out[1:]): a[1] = min(a[1], b[0])
    return out

if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit(__doc__)
    P = [(a.rsplit(':', 1)[0], float(a.rsplit(':', 1)[1])) for a in sys.argv[2:]]
    def wrap(s):
        if len(s) <= 42: return s
        k = min((abs(i - len(s) / 2), i) for i, c in enumerate(s) if c == ' ')[1]; return s[:k] + '\n' + s[k+1:]
    L = lines(P); open(sys.argv[1], 'w', encoding='utf8').write('\n'.join(f'{i}\n{stamp(a)} --> {stamp(b)}\n{wrap(s)}\n' for i, (a, b, s) in enumerate(L, 1)))
    print(len(L), 'subtitles')
