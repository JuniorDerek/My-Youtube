# 3. The voice

**Google AI Studio, text to speech, one speaker, voice: Algenib** (gravelly). Chosen over Charon because Charon is on so many faceless channels.

## Style box

Current text, for conversational scripts:

```
A calm man telling one friend a strange true story late at night. Natural and relaxed, low voice, unhurried. Dry humour where it fits. He sounds like he's talking, not reading. Never theatrical.
```

Add one line when a part needs it:

- jokes need room: `Take your time. Pause after the jokes.`
- the ending: `Slower and quieter for this part. Thoughtful, like he is working it out as he talks. Take your time near the end.`

Keep it short. Long style texts make the voice drift. (Videos 1 and 2 used: "Calm, serious documentary narrator telling a true mystery late at night. Low, steady, unhurried. Quiet tension, never theatrical.")

## Recording

1. One part at a time, same model, voice and style for all of them.
2. **Part 1 first, alone.** Listen: is he talking or reading? Then do the rest.
3. Name every file with its part number. We once mixed up parts 6 and 7.
4. Listen to each one for wrong or skipped words, names above all.

## Checking (Claude's side)

Claude can't hear. It can measure:

```
python3 tools/check_voice.py part-01.wav part-01.txt
```

- **Speed:** good conversational parts run 157 to 193 words a minute. One at 218 was sent back, and the slower take was better.
- **Length and pauses** must fit the sentences. `word_times.py` complains if they don't.
- **Level** differs between parts. Never ask for a new take because of that, the mix evens it out.

When asking for the next part, name the two or three things to listen for in it: names, one joke, one line that must stay flat.
