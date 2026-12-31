# Cinetic Studio 3.1

Copied from [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic), `skills/cinetic-studio`, commit `07e41b240ad41e3831732b2257e491882b6c4ef3` (26 December 2026). MIT licence, see `LICENSE.txt`. The work is theirs. Keep the licence file with any copy.

Two changes here:

- `scripts/lettering.py`: our serif title font is allowed. Script fonts are still refused.
- Their `SKILL.md` is called `GUIDE.md`, so Claude opens our skill and not two. Links inside it still work.

Read `handbook/09-cinetic-motion.md` first. Where `GUIDE.md` disagrees with our handbook, ours wins. `assets/studies.html`, opened in a browser, shows their moves live.

```
pip install -r tools/cinetic/requirements.txt     # also ffmpeg, and on Linux: apt-get install libegl1 libgl1
python3 tools/demo/demo_moves.py /tmp/moves
```
