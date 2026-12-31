# 5. Sound

On 31 December 2026 the note was that all the videos share a "usual Claude sound". It came from effects and music made by code: drones, booms, whooshes, ticks. These rules replace the old way. **The first sample made with them has no verdict yet.**

1. **Only real recordings.** Nothing made by code. Videos 1 to 3 mixed real recordings with generated booms and drones. Don't copy that part of their code.
2. **Few effects.** No boom or whoosh on a headline. One real sound that belongs in the picture is enough: a clock in a room, wind outside, one strike of metal.
3. **Old film gets the sound of a projector** and nothing else.
4. **Real music, played by people.** Public domain orchestra recordings. Music comes in with the story and leaves again. It isn't wallpaper.
5. **Near silence under the strongest lines.**
6. **The voice always wins.** Music steps back while he speaks.

## Mixing

```
python3 tools/mix.py cues.json mix.wav
```

- Voice at -19.3 dB rms, beds from -50 (night air) to -34 (clock, projector), music -28 to -27, single hits peaking around -15.
- Voice at least 9 dB above everything else while speaking. The tool warns you.
- Finished film about -15 LUFS, peaks under -1 dB.

Claude can't hear the result. Say so, and ask for headphones and exact times: "is anything too loud at 0:30?"

## Where the sounds come from

| What | Where | Licence |
|---|---|---|
| Effects and rooms | "The Designer's Choice UCS Collection" by Nicholas A. Judy, archive.org | CC0 |
| Sea | archive.org item `aporee_21454_24936` (Kostrena, Croatia) | public domain |
| Orchestra | Musopen recordings on archive.org (`musopen-lossless-dvd`), for example Grieg's "Aase's Death" | public domain |

Credit them in the description anyway. Avoid radio recordings that might contain a broadcast.
