#!/usr/bin/env python3
"""Mix the voice with real recorded sounds and real music.

    python3 mix.py cues.json out.wav

cues.json:
{"voice": "part-01.wav", "pre": 0.6, "tail": 1.0,
 "cues": [
  {"file": "sea.wav", "at": 0, "end": 12, "level": -42, "in": 0.5, "out": 0.5, "from": 3, "hi": 4000},
  {"file": "clang.wav", "at": 30.1, "peak": -15},
  {"file": "strings.wav", "at": 40, "end": 55, "level": -28, "music": true}]}

at / end = seconds in the recording. level = loudness of a bed in dB (rms). peak = a single sound, played once.
from = where to start inside the sound file. lo / hi = filters in Hz. Music steps back under the voice.
The voice is levelled to -19.3 dB rms, the finished mix to about -15 LUFS with a soft limiter.

HOUSE RULE: every file must be a real recording. No tones, booms, whooshes or music made by code.
"""
import json, os, re, subprocess, sys, tempfile, wave
import numpy as np

R = 48000
db = lambda g: 10 ** (g / 20)
rms = lambda x: np.sqrt((x ** 2).mean() + 1e-12)


def rd(path, a=0., d=None, lo=None, hi=None):
    af = [f'highpass=f={lo}'] * bool(lo) + [f'lowpass=f={hi}'] * bool(hi)
    cmd = ['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(a), '-i', path] + (['-t', str(d)] if d else []) + (['-af', ','.join(af)] if af else [])
    r = subprocess.run(cmd + ['-ar', str(R), '-ac', '2', '-f', 'f32le', '-'], capture_output=True)
    if r.returncode or not r.stdout: sys.exit(f'cannot read {path}: {r.stderr.decode()[-300:]}')
    return np.frombuffer(r.stdout, 'f4').reshape(-1, 2).astype(float)


def main(cfg, out):
    C = json.load(open(cfg)); base = os.path.dirname(os.path.abspath(cfg)); P = lambda f: f if os.path.isabs(f) else os.path.join(base, f)
    pre = C.get('pre', .6); vo = rd(P(C['voice']), lo=55); talk = np.abs(vo).max(1) > .02; vo *= db(-19.3) / rms(vo[talk])
    n = int((pre + len(vo) / R + C.get('tail', 1.)) * R); voice, fx, mu = (np.zeros((n, 2)) for _ in range(3)); i = int(pre * R); voice[i:i+len(vo)] = vo
    for q in C['cues']:
        d = q['end'] - q['at'] if 'end' in q else None; x = rd(P(q['file']), q.get('from', 0), d, q.get('lo'), q.get('hi'))
        if d and len(x) < d * R - R * .1: print(f"NOTE: {q['file']} is shorter than its cue ({len(x)/R:.1f} s of {d:.1f} s)")
        x = x * (db(q['peak']) / (np.abs(x).max() + 1e-9) if 'peak' in q else db(q['level']) / rms(x))
        m = len(x); t = np.arange(m) / R; a, b = q.get('in', .02), q.get('out', .05); x *= (np.clip(t / a, 0, 1) * np.clip((m / R - t) / b, 0, 1))[:, None]
        s = int((q['at'] + pre) * R); c = max(0, -s); s = max(0, s); m = min(m - c, n - s)
        if m > 0: (mu if q.get('music') else fx)[s:s+m] += x[c:c+m]
    e = np.sqrt(np.convolve((voice ** 2).mean(1)[::480], np.ones(20) / 20, 'same')); duck = np.interp(np.arange(n), np.arange(len(e)) * 480, np.clip(e / .09, 0, 1)); mu *= (1 - .38 * duck)[:, None]
    bed = fx + mu; y = voice + bed; on = duck > .5; gap = 20 * np.log10(rms(voice[on]) / rms(bed[on])) if C['cues'] else 99
    print(f'voice sits {gap:.0f} dB above everything else while speaking' + ('  <-- TOO CLOSE, keep it above 9' if gap < 9 else ''))
    with tempfile.TemporaryDirectory() as t:
        w = wave.open(t + '/m.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes()); w.close()
        meter = lambda f: subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
        l = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', meter(t + '/m.wav'))[-1])
        subprocess.run(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-i', t + '/m.wav', '-af', f'volume={-15 - l}dB,alimiter=limit=0.84:attack=5:release=80:level=false', '-ar', str(R), '-c:a', 'pcm_s16le', out], check=True)
    z = meter(out); print(out, 'loudness', re.findall(r'I:\s+(-?[\d.]+) LUFS', z)[-1], 'LUFS, peak', re.findall(r'Peak:\s+(-?[\d.]+)', z)[-1], 'dBFS')


if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    main(*sys.argv[1:])
