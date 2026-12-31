# The code of the published videos

For borrowing scenes from. New videos are built with `tools/`, which does the timing, rendering and mixing in a cleaner way.

| Folder | What's in it |
|---|---|
| `video-1-flight-19/` | animated maps, planes, compass, clock, radio wave, thumbnails. Old look (Inter font) |
| `video-1-short/` | vertical Short with 3D planes |
| `video-2-uss-cyclops/` | sepia photos and film, blueprint that bends and breaks, engraved chart, torn page end screen, thumbnails |
| `video-2-short/` | vertical Short |
| `three-d/` | `pbr.py` photographed materials, `fire2d.py` fire, `avenger.py` 3D plane, `sea_and_sky.py` backgrounds |

**Two warnings**

- The sound scripts here (`snd*.py`, `*snd.py`) still generate booms and drones. We don't do that any more. See handbook chapter 5.
- The scripts have fixed working paths (`/tmp/v`, `/tmp/c2`, `/tmp/sh`). For video 2, `bash setup_video2.sh` recreates the folder from the project files and says what is still missing. Then `python3 pt3.py s` draws stills of part 3.

Where to find a scene: the bending ship is `hull()` in `video-2-uss-cyclops/hook2.py`, breaking is `ship2()` in `kit2.py`, the chart is `chart()` and `map2()`, the thumbnail bend is `bend()` in `thumb2.py`.

The large files (videos, recordings, blueprints, film, map data) are not in this repository. See `../LARGE-FILES.md`.
