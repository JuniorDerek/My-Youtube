#!/usr/bin/env python3
"""Find the lines in a script that sound like AI, and estimate its length.

    python3 check_script.py script.md

Reads the text under "## Part" or "### Part" headings (or the whole file if there are none).
It only points at lines. Read each one out loud and decide: a rule broken once on purpose is fine.
Exit code 1 means there is something to look at.
"""
import re, sys

WPM = 175   # real average of our recordings
PHRASES = [
    r"here's (the thing|the part|where i land|the detail|what)", r"but here's", r"let that sink in", r"think about that", r"imagine (this|that|reading|being)",
    r"little did", r"the truth is", r"what (happened|came) next (would|will|changed)", r"nothing could have prepared", r"buckle up", r"dive (in|deep)", r"delve",
    r"a tapestry", r"a testament to", r"shrouded in", r"chilling", r"haunting", r"to this day", r"or so (they|we|everyone) thought", r"one thing is (certain|clear)",
    r"stay(s)? with (me|you)", r"in this video", r"without further ado", r"make sure to", r"there was just one problem", r"but that('s| is) not (all|the)", r"and yet\.",
    r"remember (that|this)", r"everything changed", r"the question (is|remains)", r"sometimes,? (a|the|we|people)",
]

def parts(t):
    h = list(re.finditer(r'^#{2,3} (Part \d+[^\n]*)\n', t, re.M))
    if not h: return [('Script', t)]
    out = []
    for i, m in enumerate(h):
        b = t[m.end():h[i+1].start() if i + 1 < len(h) else len(t)]
        out.append((m.group(1), re.split(r'^(#{1,3} |---)', b, maxsplit=1, flags=re.M)[0].replace('```text', '').replace('```', '')))
    return out

def look(body):
    F = []; paras = [p.strip() for p in body.split('\n') if p.strip()]
    for p in paras:
        S = [s for s in re.split(r'(?<=[.?!])["”’\']?\s+', p) if s]
        n = [len(s.split()) for s in S]
        for r in PHRASES:
            for m in re.finditer(r'\b' + r + r'\b', p.replace('’', "'"), re.I): F.append(('stock phrase', p[max(0, m.start()-15):m.end()+35]))
        for i in range(len(S) - 1):
            if re.match(r"(not|no) ", S[i], re.I) and re.match(r"(not|no|a|an|just) ", S[i+1], re.I) and n[i] < 8 and n[i+1] < 8: F.append(('"Not X. Not Y." pattern', S[i] + ' ' + S[i+1]))
        for i in range(len(S) - 2):
            if max(n[i:i+3]) <= 4: F.append(('three clipped sentences in a row', ' '.join(S[i:i+3]))); break
        if len(S) == 1 and n[0] <= 7 and '"' not in p and '“' not in p: F.append(('one-line dramatic paragraph', p))
        for m in re.finditer(r"\b(isn't|wasn't|it's not|not just)\b[^.?!]{3,60}[.,;] (it's|it was|but) ", p.replace('’', "'"), re.I): F.append(('"It wasn\'t X, it was Y"', m.group(0)))
    if re.search('[—–]', body): F.append(('dash', 'use a comma or a full stop, the voice reads dashes badly'))
    if len(re.findall(r"\b\w+(?:n't|'ve|'d|'ll|'re|'s|'m)\b", body.replace('’', "'"))) < len(body.split()) / 90: F.append(('few contractions', "write how people talk: didn't, he'd, I've"))
    if not re.search(r"\b(I|I'm|I'd|I've|me|my)\b", body): F.append(('no narrator', 'nobody seems to be telling this: add a real reaction, doubt or opinion'))
    if paras and (paras[-1].endswith('?') or len(paras[-1].split()) <= 7): F.append(('part may end on a cliffhanger', paras[-1][-80:]))
    return F

if __name__ == '__main__':
    if len(sys.argv) != 2: sys.exit(__doc__)
    tot = hits = ends = 0; P = parts(open(sys.argv[1], encoding='utf8').read())
    for name, body in P:
        n = len(body.split()); tot += n; F = look(body); hits += len(F)
        print(f'\n{name}: {n} words, about {n / WPM * 60:.0f} s')
        for k, s in F: print(f'   {k}: {s}')
        if re.search(r'\d', body): print('   note: has digits. Write numbers as spoken before pasting into the voice tool.')
    print(f'\nTotal {tot} words, about {tot / WPM:.1f} minutes. {hits} lines to look at.')
    sys.exit(1 if hits else 0)
