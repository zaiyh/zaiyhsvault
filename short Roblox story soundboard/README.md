# Short Roblox story soundboard

zaiyh's music and sounds for the blocky story shorts, kept together so any video can reuse them.

| File | Length | What it is | Used in |
|---|---|---|---|
| `knights_background.wav` | 1:12 | The knights video's background track as it plays in the video (zaiyh's calm cover of Undertale's "Fallen Down", cut to length, 1.2 s fade-in, dips at 42-44 s, 51-53 s and 55-59 s); instrumental only, no voice or effects | knights (mixed about 7 dB under the voice) |
| (not copied here) `../../undertale-fallen_down_but_more_comforting.wav` | 4:11 | the full original of the "Fallen Down" cover above, in the `roblox short soundtrack` folder | final-circle (from the start, cut to 1:06, about 7 dB under the voice) |
| `pirate_theme.wav` | 0:07 | zaiyh's pirate theme | pirate (under the last two lines, from "That night" to the end) |

To use one as a video's background, pass it to the mixer:

```
python scripts/mix_audio.py projects/<name>/audio/narration.wav projects/<name>/words.json public/audio/<name>.wav --music "short Roblox story soundboard/<file>.wav" --sounds projects/<name>/sounds.json --sfx-dir sfx
```

Whether a track can be used in a published video is zaiyh's to check (the Undertale music belongs to its composer).
