# sky-drill: "Nobody Goes Above Ground"

## Stage 3: voice-over (2026-12-11) APPROVED
- Raw read: ElevenLabs "Adam - Dominant, Firm" (eleven v4), kept as `audio/narration_eleven_raw.wav` + `words_v1.json`
  (157 s, 151 wpm, clean: peak -0.6 dBFS, no clipping; aligner missed only "Grown-ups" Ã—2, interpolated).
- Studio default applied: `slow_section.py ... 348 395 1.6 0.272 1.28 0.51` (body 1.6x, reveal "The king looked up" to
  the end at 1.28x with longer pauses) -> `audio/narration.wav` + `words.json`. No pitch change (zaiyh 2026-12-11:
  same as royals; a first +4 version was rejected).
- Result: 90.3 s, 265 wpm overall, reveal 204 wpm, median pause 0.17 s, voice_check "no problems found".
- Next: zaiyh listens; on approval, stage 4 (cast sheets) in a new chat: "next video: sky-drill, continue from stage 4".
- Matched to the Old Souls narrator (zaiyh): `VOICE_PITCH_ST=5 slow_section.py ... 348 395 1.6 0.272 1.28 0.51` ->
  `audio/narration.wav` + `words.json`: 90.3 s, 265 wpm, reveal 204 wpm, pitch 185 Hz, voice_check clean.
  Tried and rejected: +4 in a second pass; natural pitch; +6/+5 with rubberband in a second pass ("doubled"), a high
  cut ("muffled"). **STAGE 3 APPROVED by zaiyh (2026-12-11: "I like this new sound").** Next: stage 4 in a new chat.

## Stage 4: cast (2026-12-11, in progress)
- cast.json: the real cast (Riko, Big Bro, the chief, the king, two soldiers, a digger, a farmer, a kid), in real clothing
  templates made from assets/roblox/clothing/sky-drill/outfits.json. r6.py gained gear.neckDrill (Riko's drill on a cord),
  goggles over Roblox hair (Big Bro), and a per-character "scale" (Riko 0.82, Big Bro 1.12, kid 0.72).
  Limit: the z offsets for sitting, lying on the floor and kneeling still use full size.
- Riko's hair: zaiyh picked catalog 94285694574202 ("simonhair"). Pulled from Studio's cache because zaiyh was away and
  Studio won't export it by script: library/Riko/Riko_simonhair.obj (see assets/roblox/hair/README.md). It is Simon's hair (zaiyh), with the goggles on top (zaiyh: "don't forget the goggles"). The goggles are painted in
  its texture (red frame, yellow lenses), not separate geometry, so the hair uses its own texture
  (Riko_simonhair.png, decoded from Studio's KTX2 cache) with NO "color": a tint would turn the goggles navy too.
  zaiyh: the goggles must sit ABOVE the hair. In Studio they sat low in the fringe and were part of the hair mesh,
  so scripts/roblox/split_by_texture.py cuts them out by texture colour (warm = red/yellow) into
  Riko_simonhair_goggles.obj, lifted 0.5, tilted back 25 degrees and scaled x1.22. The rest is Riko_simonhair_hair.obj.
  cast.json wears both.
- Big Bro's hair: zaiyh picked catalog 120172615382498 (Kamina's blue spiky hair). zaiyh holds licences for all props and
  clothing used, and this replaces the "don't copy Kamina" brief for the hair only. library/BigBro/BigBro_kaminahair.obj
  plus its texture, pulled the same way as Riko's. 45% of the texture is cut-out strand cards, so its cast entry has
  "alpha": true (new in r6.roblox_hair). The worn position comes from Head.HairAttachment * Handle.HairAttachment^-1:
  in Edit mode the AccessoryWeld hadn't moved the handle (it sat 500 studs away).
