# 9. Cinetic motion

Motion graphics where **the words do something**. A line splits and the film is behind it. A word blows away and leaves a hole. The hole becomes the next picture.

Learned from [Cinetic](https://github.com/Leonxlnx/cinetic) by Leonxlnx (MIT licence), every version from 0.1 to 3.1, then tested on our own footage. *Status: a 27 second test for video 4 was sent on 31 December 2026. **No verdict yet.** Until there is one, use it only in samples.*

Try it: `pip install -r tools/cinetic/requirements.txt`, then `python3 tools/demo/demo_moves.py /tmp/moves`. You get 15 silent seconds with all seven moves below.

## The idea in one test

Take the words out of the shot. **Does something still happen?** Now take the picture out. **Does the line lose its meaning?** If either answer is no, the words are only a caption, and a plain headline from `tools/kit.py` is better.

Bad: "He was never seen again" fades in over a photo.
Good: "He was never seen again" stands alone, "seen" is carried off like sand, and the empty space is where the search begins.

## Ten rules

1. **Give the word a job.** It opens, splits, covers, carries, disappears or turns into something. Pick the job from what the sentence means.
2. **One thing to read at a time.** One to five words. The picture can move while they're read, but not another line.
3. **Carry something through every cut:** a word, a shape, an edge, a direction, a colour. If nothing carries, cut hard. Never cross-fade.
4. **Arrive fast, settle long.** `land()` for things that appear, `glide()` for things already there, `rush()` for things leaving into a cut. Nothing moves at one flat speed.
5. **Zoom by ratio, not by amount.** Use `grow()`. A plain zoom crawls at one end and jumps at the other.
6. **Real motion blur on fast moves.** Sixteen pictures averaged inside one frame. List the fast stretches in `fast=`, and leave it off elsewhere, because it costs sixteen times more.
7. **No move more than twice in a video,** and never two in a row that feel the same.
8. **Something alive in the first frame.** Not black, not a title card.
9. **Show the idea, then leave.** Once the viewer gets it, the next frame should be new.
10. **Rest on purpose.** The strongest line gets no move at all, only `expose()`.

## The moves

All in `tools/moves.py`. Times are seconds in the recording.

| Move | What you see | Use it when the line says | Takes |
|---|---|---|---|
| `expose` | words appear like film being exposed, no movement | a quote, a verdict, the strongest line | 0.14 s a word |
| `crack` | the line splits along its middle, the real film is inside the crack, then fills the frame | something came out, gave way, was opened | opens 0.75 s, fills 0.5 s |
| `ride` | words rise from behind a real ridge, roof or wave and follow its edge | a place, a journey, something hidden behind | 0.42 s a word |
| `Window` | film plays inside big letters, then one letter opens and we go through it | a name we're about to meet for real | 0.6 s through |
| `Window` backwards | the picture shrinks into a name | the last beat of a part | 1 s |
| `Dot` | the dot of a ? or a full stop grows until it covers everything | a question nobody answers | 0.7 s |
| `Sand` | a word is carried off as grains, left edge first | gone, lost, erased, denied | 1.1 s |
| `gap` | the hole a word left opens into a picture and pushes the line away | here is what they wouldn't say | 0.3 s open, 0.54 s fill |

They chain. `Sand` then `gap` then `Window` backwards is one thought: the word goes, the truth is in the hole, the truth has a name.

```python
from kit import Words                      # word times
from moves import *
w = Words('part-01.json'); ship = picture('ship.jpg')
L = line('there was no signal', 190); W4 = words(L); sand = Sand(W4[3])
T = w.times('there was no signal'); gone = T[3] + .6

def lost(c, v):                            # c: canvas, v: voice time
    expose(c, L, T, v, skip=(3,) if v >= gone else ())
    if v >= gone: sand.draw(c, v, gone)

film = Moves([(T[0] - .3, lost)], end=gone + 1.4, fast=[], fps=24)
film.stills('stills.png', [T[0], T[3] + .1, gone + .4])   # look first
film.render('lost.mp4', 'mix.wav')                        # keep render last in the script
```

To ride the edge of real film, find that edge in every frame (sky is brighter than land, so take the first dark row in each column), then smooth it over time and across. If it isn't smoothed, the words shake.

Need a move that isn't here? Open `tools/cinetic/assets/studies.html` in a browser, or read `tools/cinetic/references/motion-design.md` and `effects.md`. Theirs also has: a gap opened inside a line (Slot), changing part of a sentence while the rest stays (Rewrite), one shape becoming another (Morph), a bending ribbon, ink that flows, newspaper dots, and waves of letters.

## Planning a passage

Write this before any code. If line 3 is empty, don't use a move there.

1. The sentence, and the second each word is spoken.
2. What the viewer should feel.
3. The one word that can do something, and what it does.
4. What carries into the next shot.
5. What is real in the picture, and its label.

At most **one passage of 15 to 30 seconds in each part**, for its biggest moment. The rest stays real film, photos and plain headlines. Used everywhere it turns into an advert, which is what Cinetic was made for.

## Where our rules win

| Cinetic says | We do |
|---|---|
| sans fonts only, medium weight | Roboto Serif Condensed. It's our film title |
| the line may make room before a word is spoken | nothing moves before the word that causes it |
| music and an effect on most contacts | real recordings only, few of them, silence under the strongest line |
| designed objects and interfaces | real film, photos and documents first |
| screens and claims for a product | labels on all film, and claims stay claims |

## Checking it

1. **Stills** just before and after every key word.
2. **Every cut, frame by frame.** Most faults last one frame: a black flash, a jump in size, a word cut in half.
   `ffmpeg -ss 8.9 -i film.mp4 -vf "scale=400:-1,tile=8x1" -frames:v 1 cut.png`
3. **Muted.** The point should still be clear.
4. **Weak seconds:** `python3 tools/cinetic/scripts/tempo.py film.mp4` lists the quietest stretches. Keep the rests you chose, fix the others.
5. **At phone size.** Letters with film inside need big type and a picture with contrast.
6. Loudness and peaks. Then ask the owner to listen, with exact times.

## What went wrong in our first test

- **Cleaning old film by blending neighbouring frames left ghosts** on anything that moved. Only do it on a locked-off shot.
- **Film inside letters needs a wide word.** Test the widest line first: ours ran off the frame.
- **The dot moved when it started to grow.** Grow it from its own centre.
- **A render hung** because it split into several processes after drawing had begun. `render()` now starts fresh ones.
- Cinetic's `kinetic.title` refuses heavy fonts. `moves.line()` goes around that.

## Every version, and what to take from it

| Version | What it is | Take from it |
|---|---|---|
| 0.1 to 0.5 | first experiments | one timeline drives picture and sound. Measure the finished file |
| 1.0, 1.1 | written craft rules and 273 techniques | a calmer pace, and thoughts broken into pieces of 1 to 4 words |
| 1.5 | 724 techniques in 14 groups, 34 example scenes | a list to search when stuck: `techniques.json` |
| 2.0 | a full kit on Remotion (React) with 192 ready pieces | the director's method: story in five lines, what each cut carries, a 20 point score, polish twice |
| 3.0 | rebuilt in Python with Skia | effects on real pictures: spreading ink, focus, light, a cut that changes sharpness |
| 3.1 | what we use | words take part in the action: film in letters, type on a path, gaps, rewriting, timing to a voice |

**Why 3.1 and not 2.0:** it draws straight onto our real film in Python, like the rest of our tools. 2.0 is for clean product screens. It's worth it for a chart, a map or an interface. To use it:

```
git clone https://github.com/Leonxlnx/cinetic && cd cinetic && git checkout 07e41b240ad41e3831732b2257e491882b6c4ef3
node skills/cinetic/kit/scripts/new-film.mjs ~/my-film --name "My film"      # Node 22, installs Remotion
cd ~/my-film
node scripts/frames.mjs library --category type                             # search its moves
node scripts/frames.mjs still --frame 30
node scripts/frames.mjs render
```

In a cloud session, first `export CINETIC_BROWSER=/opt/pw-browsers/chromium`. Remotion is free for one person or a small team, and larger companies need a licence. For an older version, `git checkout v1.5.1`.
