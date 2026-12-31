"""A finished 16 second film from one recording, one photo and one sea recording. Run:  python3 demo.py out_folder
It does everything in order: word times, stills to look at, sound, render."""
import os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)); T = os.path.dirname(D); sys.path.insert(0, T)
O = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'demo_out'); os.makedirs(O, exist_ok=True)
run = lambda *a: subprocess.run([sys.executable, *a], check=True)
run(f'{T}/word_times.py', f'{D}/script.txt', f'{D}/voice.mp3', f'{O}/words.json')
from kit import *

w = Words(f'{O}/words.json'); ship = photo(f'{D}/ship.jpg', (0, .1, 1, .8))

def leaves(v, u, d):
    im = shade(move(ship, u, d, (.5, .6, .98), (.46, .6, .80)))
    return headline(im, v, w, 'Barbados', size=170)

def aboard(v, u, d):
    im = shade(move(ship, u, d, (.40, .5, .50), (.50, .5, .42)))
    headline(im, v, w, 'three hundred and six', show='306', size=330, y=900)
    return headline(im, v, w, 'people on board', x=116, y=1000, size=72)

def due(v, u, d):
    im = shade(move(ship, u, d, (.62, .5, .60), (.56, .5, .50)), 'l')
    return headline(im, v, w, 'nine days', size=210, y=600)

def gone(v, u, d):          # the strongest line gets almost nothing: black and four words
    return headline(dark(), v, w, 'never arrived', x=520, y=600, size=150)

film = Film([(0, leaves), (w.at('with three') - .1, aboard), (w.at('She was longer'), lambda v, u, d: move(ship, u, d, (.2, .5, .45), (.8, .5, .45))),
             (w.at('She was due'), due), (w.at('She never'), gone)], w.end)
film.stills(f'{O}/stills.png')
json.dump({'voice': f'{D}/voice.mp3', 'cues': [{'file': f'{D}/sea.mp3', 'at': -.6, 'end': w.at('She never') - .4, 'level': -41, 'in': .6, 'out': .5}]}, open(f'{O}/cues.json', 'w'))
run(f'{T}/mix.py', f'{O}/cues.json', f'{O}/mix.wav')
film.render(f'{O}/demo.mp4', f'{O}/mix.wav')
