# 6. Making a video, start to finish

| Step | Who | Waits for a yes? |
|---|---|---|
| 1. Topic, rivals, angle, title | Claude | **yes** |
| 2. Hook text | Claude | **yes** |
| 3. Full script | Claude | **yes** |
| 4. Record Part 1, check, record the rest | channel owner | |
| 5. Word times for every part | Claude | |
| 6. Build Part 1 as a finished sample | Claude | **yes** |
| 7. Build the other parts at that level | Claude | |
| 8. Join, export, check, send | Claude | **yes** |
| 9. Thumbnails, description, subtitles | Claude | **yes** (thumbnail) |
| 10. Upload, end screen, schedule | channel owner | |
| 11. Short | Claude | **yes** |
| 12. Numbers after 48 hours | both | |

## Building a part

```
python3 tools/check_voice.py  part-01.wav part-01.txt
python3 tools/word_times.py   part-01.txt part-01.wav part-01.json
```

Then write the shots. `tools/demo/demo.py` is a complete small film to copy from:

```python
from kit import *
w = Words('part-01.json')
ship = photo('ship.jpg', box=(0, .1, 1, .8))          # crop borders and caption strips

def aboard(v, u, d):                                   # v: voice time, u: seconds into the shot, d: shot length
    im = shade(move(ship, u, d, (.40, .5, .50), (.50, .5, .42)))
    return headline(im, v, w, 'three hundred and six', show='306', size=330)

film = Film([(0, opening), (w.at('with three') - .1, aboard)], w.end)
film.stills('stills.png')                              # look at this first
film.render('part-01.mp4', 'mix.wav')
```

Run the demo once on a new machine. If it makes a 16 second film, everything needed is there:

```
pip install numpy pillow && python3 tools/demo/demo.py /tmp/demo
```

It also needs `ffmpeg` built with the `flite` filter, and `gcc`.

## Joining and exporting

- 1920x1080, 24 frames a second, H.264, AAC 48 kHz. Short: 1080x1920.
- Every part is rendered the same way, so join with ffmpeg's concat and `-c copy`.
- Keep the whole file **under 480 MB**. The project folder refuses files over about 500 MB.
- Check the finished file: length, no frozen or black stretches, loudness, stills around key words.
- Subtitles: `python3 tools/make_srt.py subs.srt part-01.json:0.6 part-02.json:85.4 …` where the number is the second in the film where that recording starts.

## Pictures and film we can use

| Source | Notes |
|---|---|
| archive.org | period film, blueprints, books. Check each item's licence |
| ibiblio.org Navy photo mirror | works when history.navy.mil doesn't answer. Small (740 px), crop the caption strip |
| Wikimedia Commons | read the licence page of every picture. Download slowly, it limits you |
| Library of Congress, NYPL, Wellcome Collection | Wellcome is often CC BY: credit is required |
| CIA, NASA, military film | works of the US government are generally public domain |
| Natural Earth | map shapes |

**Never** British Pathé (watermarked, claimed), news footage, or anything with another channel's mark. Write source and licence into a `SOURCES.txt` as you download, not afterwards.

## Working in a cloud session

- Scratch files disappear. Copy recordings, code and finished parts to the project folder as soon as they exist.
- Render in chunks, one process per core. A 10 minute video took about 20 minutes on 4 cores.
- Some sites are blocked until they're allowed. Say which one and why.
- vidIQ credits are for research only, and only when the channel owner says so. Building videos costs none.

## The older code

`engine/` holds the real code of videos 1 and 2 and their Shorts: maps, the bending ship, the torn page, thumbnails. Use it to borrow scenes from, and use `tools/` to build new ones. See `engine/README.md`.
