# pig-pet v7: outside review (ChatGPT, given by zaiyh, 2026-12-07)

Video: `out/pig-pet_v7.mp4` (the final and the template), 80.3 s.
ChatGPT's own editorial view, not a prediction of YouTube performance. The earlier ChatGPT review of v5 scored 76 too
(see `lab/lessons.md`).

**Overall 76 / 100**

| Category | Score |
|---|---|
| Hook / opening | 6 |
| Retention / pacing | 7 |
| Audio | 7 (provisional: it measured levels but could not listen; mean about -11.5 dBFS, peaks 0 dBFS) |
| Scene selection | 8 |
| Storytelling | 7.5 |
| Captions | 8 |
| Editing / transitions | 7.5 |
| Ending / payoff | 7 |

## What it got wrong (check before acting on it)
- It calls the video "Minecraft". It is our blocky Three.js style.
- It heard the opening as "Rich kids get wolves". The script says brave kids get wolves and rich kids get ponies with
  bows. Its suggested hook line ("In this town, rich kids get wolves... but I got THIS. A tiny pink pig!") would need
  that fixed and a new voice-over.
- "The pet / The cake does / In this world" repeated: these are the 3-word caption phrases, not repeated narration.

## Its points
1. **Hook 6.** The premise (everyone gets an impressive pet, I got a small pink pig) comes too late: Waffles first
   shows at 13.5 s (shot 11). Show the pig in the first 2-3 s and sell the contrast at once.
   Suggested opening: 0-2 s "In this town, [brave] kids get wolves..."; 2-4 s "...but I got THIS."; 4-6 s "A tiny pink pig!"
2. **Retention 7.** 80 s is long for a story Short. Targets: 0-5 s premise, 5-15 s character and problem, 15-30 s
   conflict, 30-45 s a surprise, 45-65 s higher stakes, 65-80 s payoff.
   - Leave unanswered questions ("But there was one problem...", "Grandma had one rule.").
   - Cut repeated shots (cake, character close-ups, town shots) that do not move the story.
   - A visual change every 2-4 s (zooms, reactions, close-ups, quick cuts, reveals).
3. **Audio 7.** Narration always clear; music under it; **a distinctive sound on the pig's first appearance**; small
   impacts on surprises; no long stretches without an audio change. The 0 dBFS peaks may clip.
4. **Scenes 8 (strongest).** Varied sets and characters. More close-ups in emotional moments, make the pig more
   prominent, avoid the same character in the same framing again, wides to open new places, tight shots on key moments,
   more reaction shots.
5. **Story 7.5.** Make setup (everyone gets great pets), problem (I got a pig) and payoff (the pig saves the day) plainer,
   and say what the kid wants and what stops them.
6. **Captions 8.** White with dark outline works. Highlight key words in another colour and slightly bigger when spoken
   (PIG, RICH, WOLVES, RULE); keep sync; no awkward breaks; keep off faces.
7. **Editing 7.5.** Faster cuts in exciting moments, hold a little longer when viewers need to understand, zooms on
   reactions, sounds on scene changes, no blurry transitions.
8. **Ending 7.** The ending should answer the opening's promise and stay about the pig; connect back to the opening.

## Its five priorities for v8
1. Strengthen the first 3 s: show the pig at once, state the unusual-pet premise.
2. A new question or development every 5-8 s.
3. Cut repeated scenes (character shots, repeated cake footage).
4. Make big moments bigger: close-ups, reactions, zooms, sounds.
5. Build to a payoff that answers the opening question.

Goal it sets: hook 6 -> 9 and retention 7 -> 9. It asks whether zaiyh would cut the 80 s video to a tighter 50-60 s.

## Done in v8 (2026-12-07, same voice-over)
- Waffles bursts out of the hero's cake on frame 0 instead of a puppy (out of the cake by frame 6, 0.2 s); camera pulled back so he fits, the hero moved right so the pig does not cover his face.
- Pig sting (pig_oink 0 dB + bell_pop -4) on his burst at frame 0 and on his reveal at "small pink pig".
- mix_audio.py ceiling 0.84: v8 peaks -1.1 dBFS (v7: 0), mean -11.6 unchanged.
- Not done (needs a new read): the new opening line and the 50-60 s cut.
- Render: out/pig-pet_v8.mp4, phone copy out/pig-pet_v8_phone.mp4.
