"""Every move in moves.py in 15 silent seconds, on USS Cyclops.  python3 demo_moves.py out_folder"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(D))
from moves import *
O = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'moves_out'); os.makedirs(O, exist_ok=True)
ship = picture(cv2.imread(f'{D}/ship.jpg')[90:-90, :, ::-1])

# 1. the line cracks open on the ship.  In a real film every time below comes from Words().at('...')
A = line('She was longer than'); small = line('a football field', 74)
def one(c, v): crack(c, A, [.1, .25, .4, .7], v, 1.1, 2.6, lambda c, v: show(c, ship, 1.15 - .02 * v), lambda c, v: v < 2.45 and expose(c, small, [1.15, 1.25, 1.5], v, INK))
# 2. words ride a swell (a drawn one here, use the edge of something real)
B = line('three hundred and six people', 120)
def two(c, v):
    X = np.arange(240) * 8.; edge = 560 + 70 * np.sin(X / 330 - v * 1.1) + 22 * np.sin(X / 140 + v * .8); c.clear(0xFF000000 | BONE)
    sea = sk.Path(); sea.addPoly([sk.Point(float(a), float(b)) for a, b in zip(X, edge)] + [sk.Point(W, float(edge[-1])), sk.Point(W, H), sk.Point(0, H)], True); c.drawPath(sea, ink(INK)); ride(c, B, [3.4, 3.6, 3.9, 4.0, 4.3], v, edge)
# 3. the dot of the question mark swallows the frame
Q = line('where did she go?', 190); dot = Dot(Q)
def three(c, v): c.clear(0xFF000000 | BONE); expose(c, Q, [5.6, 5.8, 6.0, 6.2], v, INK); k = rush(v, 6.9, 7.6); k and dot.draw(c, k)
# 4. the ship inside the letters, then through the L
N = line('CYCLOPS', 430); win = Window(N, 'L')
def four(c, v): win.draw(c, rush(v, 8.5, 9.1), lambda c: show(c, ship, 1.12 - .02 * (v - 7.6)))
# 5. the word is blown away, 6. the space it left becomes the picture, 7. the picture becomes the name
S = line('there was no signal', 190); sw = words(S); sand = Sand(sw[3])
def five(c, v): expose(c, S, [9.9, 10.1, 10.3, 10.5], v, skip=(3,) if v >= 11.0 else ()); v >= 11.0 and sand.draw(c, v, 11.0)
def six(c, v): gap(c, sw[:3], sw[3].computeTightBounds(), v, 12.2, 13.1, lambda c, x, y, o: (c.translate(x - W / 2, y - H / 2), show(c, ship, mix(.62, 1.1, o))))
end = Window(line('Cyclops', 520), 'l')
def seven(c, v): end.draw(c, 1 - land(v, 13.6, 1.), lambda c: (show(c, ship, 1.1), c.drawColor((int(90 * land(v, 13.6, 1.)) << 24) | BONE)))

film = Moves([(0, one), (3.2, two), (5.4, three), (7.6, four), (9.7, five), (12.15, six), (13.6, seven)], 15.4,
             fast=[(2.05, 2.7), (3.4, 4.5), (6.9, 7.6), (8.5, 9.15), (12.5, 13.15), (13.6, 14.2)], fps=30)
film.stills(f'{O}/stills.png', [.9, 1.8, 2.4, 3.1, 3.7, 4.9, 6.7, 7.4, 7.9, 8.9, 9.6, 10.9, 11.4, 12.7, 13.8, 15.2])
if 'stills' not in sys.argv: film.render(f'{O}/moves.mp4'); print('made', f'{O}/moves.mp4')
