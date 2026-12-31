#!/usr/bin/env python3
"""Check one narration recording before building on it.

    python3 check_voice.py part-01.wav part-01.txt

Measures speed, level, clipping and long gaps. It cannot hear a wrong word: a person still has to listen.
"""
import re, subprocess, sys
import numpy as np

def main(wav, txt):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', wav, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'f4')
    log = subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', '-i', wav, '-af', 'ebur128,silencedetect=n=-38dB:d=1.6', '-f', 'null', '-'], capture_output=True, text=True).stderr
    words = len(open(txt, encoding='utf8').read().split()); d = len(x) / 16000; wpm = words / d * 60
    lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', log)[-1]); peak = float(abs(x).max())
    gaps = [(float(a) - float(b), float(b)) for a, b in re.findall(r'silence_end: ([\d.]+) \| silence_duration: ([\d.]+)', log)]
    print(f'{d:.1f} s, {words} words, {wpm:.0f} words a minute, {lufs:.1f} LUFS, peak {peak:.2f}')
    ok = True
    def flag(m):
        nonlocal ok; ok = False; print('  CHECK:', m)
    if wpm > 200: flag('too fast. Our conversational parts run 157 to 193. Make it again with "Take your time" in the style box.')
    if wpm > 193 and wpm <= 200: flag('a little fast. Listen for a rushed ending.')
    if wpm < 130: flag('slow. Listen for a repeated line or long gaps (a quiet ending can be fine).')
    if (abs(x) > .999).sum() > 20: flag('clipping')
    if not -26 < lufs < -13: flag('unusual level (parts between -17 and -23 are normal and get evened out in the mix)')
    for a, l in gaps:
        if .3 < a < d - l - .3: flag(f'{l:.1f} s of silence at {a:.1f} s')
    print('Fits.' if ok else 'Listen before accepting.')

if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    main(*sys.argv[1:])
