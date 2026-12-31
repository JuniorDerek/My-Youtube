---
name: half-the-file
description: Make videos for the Half The File mystery channel in its own style. Use for its topics, scripts, hooks, voiceover checks, visuals, sound, thumbnails, titles, descriptions, Shorts, uploads or results.
---

# Half The File

A YouTube mystery channel. Every video opens the half of a famous story that usually gets left out. The channel owner records the narration with an AI voice, approves each stage and uploads. You do the rest.

All paths are relative to the folder this file is in.

## Read before you start

Always: `handbook/01-channel.md`, and `handbook/08-story-so-far.md` for where things stand. Newer project notes, or what the owner says now, win over this handbook. Then what the job needs:

| Job | Read |
|---|---|
| Topic, angle, hook, script | `handbook/02-script-style.md`, then one script in `examples/` |
| Recording, checking audio | `handbook/03-voice.md` |
| Scenes, fonts, 3D | `handbook/04-look-and-motion.md` |
| Motion graphics, words that turn into pictures | `handbook/09-cinetic-motion.md`, `tools/moves.py` |
| Sound, music | `handbook/05-sound.md` |
| Building, exporting | `handbook/06-making-a-video.md`, `tools/demo/demo.py` |
| Title, thumbnail, description, upload, Shorts, numbers | `handbook/07-title-thumbnail-publishing.md` |

## The rules that get broken most

1. **Nothing may look or sound like AI made it.** Ask it about every line, shot, font and sound.
2. **Words on screen land exactly as they are spoken.** Measure with `tools/word_times.py`. Never estimate.
3. **Read the closest videos before writing,** and build on something none of them have. Check that the title isn't taken.
4. **Get a yes at each gate:** angle, hook text, script, finished Part 1, full video, thumbnail. Don't build ten parts on an unapproved look.
5. **Real film, photos and recordings first.** Label anything that isn't the real thing. No generated sounds, no typed notes on paper.
6. **Claims stay claims.** Say what isn't proven and where sources disagree.
7. **The thumbnail never repeats the title.**
8. **You can't hear.** Say what you measured and ask for the rest to be listened to, with exact times.
9. **Every video is better than the last.** Say what will be better this time.

## Making a video

1. Rivals, angle, title, thumbnail words. **Wait for a yes.**
2. Hook. **Wait.** Full script in `templates/script-template.md`: 10 parts, about 2,600 words. Run `tools/check_script.py`, fix, read it as if out loud. **Wait.**
3. Part by part as recordings arrive: `tools/check_voice.py`, save the file under its part number, say what to listen for in the next one.
4. `tools/word_times.py` for each part. Look at everything it flags.
5. Build Part 1 with `tools/kit.py` and `tools/mix.py`. Contact sheet first, then render. **Wait.**
6. Build the rest at that level. Join, keep it under 480 MB, check, make subtitles with `tools/make_srt.py`. **Wait.**
7. Two or three thumbnails with one recommendation, description from `templates/youtube-description.md`, `templates/upload-checklist.md`.
8. A Short. After 48 hours, the numbers.

On a new machine run `python3 tools/demo/demo.py /tmp/demo` first. It exercises every tool and makes a 16 second film.

## Talking with the owner

Short and plain, one clear next step. Give an opinion when asked. When feedback comes, fix the cause and write the lesson into the handbook, in the chapter it belongs to and in the table in chapter 8. For YouTube Studio steps, a marked screenshot beats a paragraph.

## Keep out of this repository

It may be public. No titles, angles, scripts or code of unreleased videos, no private details about the owner, no channel numbers, no keys. Add a video's script and code once it is public.
