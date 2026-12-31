# 4. Look and motion

## The timing rule (most important)

**Words and pictures land exactly when the voice says them.** Not before, not after.

- Video 1 had scenes up to 5 seconds early, because times were guessed. Video 3's first hook had a date that appeared after it was spoken. Both were noticed straight away.
- A headline builds word by word, each on its own spoken moment.
- A caption never gives away a fact that hasn't been said.
- Never guess times. Run `tools/word_times.py`, and tie every headline to spoken words. `tools/kit.py` refuses to draw a headline whose words aren't spoken inside that shot.

## How the look grew

| Video | Look | Verdict |
|---|---|---|
| 1. Flight 19 | dark animated maps, drawn planes, amber, Inter font | loved then, but the font now reads as "AI made". Don't go back |
| 2. USS Cyclops | real photos and period film in warm sepia, the ship's real 1909 plans animated, League Gothic headlines, Caslon quotes, grain | approved: "stick to this way" |
| 3 | the same, plus the subject in full colour in a sepia world, and built scenes with depth (rooms, lamps, objects on a table) | "the best video we have made" |
| 4 (in progress) | real film from the actual place, cut with 3D scenes in photographed materials, new film-title type | first opening: loved the real film, wanted better 3D and a better font. **The remade 18 second sample has no verdict yet** |

## Current rules

**Real first.** Real film and real photos are what gets praised every time. Look for footage of the actual place or thing before drawing anything.

**Label honestly.** Any picture of another ship, person or year says so on screen, small, bottom right: "Film of another ship, 1919". Drawn or built scenes say "Illustration" or "Recreation". Never pass a photo off as the lost plane or the lost man. People with no portrait become silhouettes, and the description says they aren't likenesses.

**No typed notes or paper lists.** They look "generic and AI". A page is allowed only if it's a real document. Turn the idea into a place: an object under a lamp in a dark room, a door opening, something on the wall.

**Every shot moves,** slowly: a push, a drift, a light. Never a zoom for no reason. Change the picture about every 3 to 6 seconds.

**Colour:** warm bone `(233,225,208)`, near black `(12,11,10)`, red `(196,44,30)` for one thing at a time. Keep full colour for the thing the story is about.

**Finish:** vignette, grain that changes every frame, a hair of film weave. `finish()` in the kit does all three.

**The strongest line gets the least.** Black, a few words, nearly no sound.

## Type

| Use | Font |
|---|---|
| Film titles, new style (*pending verdict*) | Roboto Serif Condensed, extra bold, mostly lower case. Each word fades in on its spoken moment like film being exposed. No slide, no bounce |
| Headlines in videos 2 and 3, Shorts, thumbnails | League Gothic, capitals |
| Quotes, labels | Libre Caslon, italic for labels |
| Real documents only | Courier Prime |

Never: Inter, centred word-by-word captions in the long videos, typewriter effects, glowing text.

## 3D

Blender from Python (`pip install bpy`), Cycles on the processor. Free, slow, worth it for the biggest moments.

- **Photographed materials** ([Poly Haven](https://polyhaven.com), CC0) and a real light picture (HDRI), never plain colours. `engine/three-d/pbr.py` lays them on.
- **Lived-in objects:** a cup, a chair pushed back, a clock. Empty rooms look like software.
- **People are the hard part.** Built from separate blocks they look like dolls. Make one fused body, give it a neck, slim legs, a textured coat, real strands of hair, and keep faces dark or turned away.
- **Cost:** 3 to 15 seconds a frame for simple scenes, about 40 seconds per core with photographed materials. Render at 960x540, every second frame on slow shots, and mix with real film.
- Blender's own fire simulator fails in this build. Use `engine/three-d/fire2d.py`.
- A 3D plane and a matching sea and sky are in `engine/three-d/`.

## Motion graphics

For the biggest moment of a part, the words can turn into the picture. Chapter 9 teaches it, and `tools/moves.py` does it (*pending verdict*).

## Before anyone sees it

1. Contact sheet of every shot (`film.stills()`), and look at it.
2. Stills just before and just after each key word.
3. Ask of every shot: would someone say "AI made this"? If yes, rebuild it.
4. Check dark scenes at phone size.
