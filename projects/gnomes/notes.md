# Gnomes: direction notes (outside review given by zaiyh, 2026-12-07; zaiyh: "change what you need to get it like this")
Script edits made: fair trimmed to pies / mayor's dog / tomatoes; second air horn wakes every gnome in town; "Everything
went quiet" after the snap; Grandma's line comes back as "Grandma was right."; Bram looks at Flossie, then at me, then climbs.

For the storyboard and edit:
- 0-2 s high view of the street, a gnome in every garden; 2-4 s Flossie alone, pink, in our garden (signature sound);
  4-7 s flash-forward: the gnome army filling the fair (do not show what Flossie does).
- Gnome intros are visual gags: lantern glowing, shovel digging, sword raised dramatically; "only one rule" = snap zoom;
  "Never, ever wake a gnome" = close-up of a sleeping gnome, played as a serious warning.
- Fair chaos big and crowded: gnomes running with pies, one chasing the dog, the mayor covered in tomatoes; a wide
  overhead of a hundred gnomes filling the fair (an army).
- Flossie's snap is the biggest moment of the video: sharp crack, she falls, music cuts out, gnome heads turn slowly,
  hold a beat, then the reveal line. Do not rush it.
- Bram: a clear close-up looking at Flossie, then at the hero, before he climbs.
- Last shot: both on one leg beside Flossie (new leg), Bram wobbles and nearly falls, hard cut.

## Voice-over (stage 3, approved by zaiyh 2026-12-07)
ElevenLabs "Adam - Radio Announcer" (pvc s50 sim75 v4), raw 139.3 s at 150 wpm -> speed_up_voice 1.12 / 0.18 ->
108.3 s at 193 wpm, median pause 0.19 s. audio/narration_v1.wav + words_v1.json (raw), audio/narration.wav + words.json
(used). "Bird Legs" (twice, ~0:43-0:47) was interpolated by the aligner. voice_check's noise WARN after the speed-up is
an artefact of the short pauses (pig-pet's approved voice shows the same; raw take -70.8 dBFS).

## Cast (stage 4, approved by zaiyh 2026-12-07, after the hair, clothing and Grandma fixes)
Next: build the engine pieces listed below, then stage 5 (beats and storyboard).
me (hero, narrator, "Bird Legs", a girl): pink tee + denim overalls, pink socks, Flossie's colour; dark brown
twin tails (zaiyh picked them over the first draft's curly auburn hair, 2026-12-07). bram: orange jersey 9,
navy shorts, brown quiff (zaiyh: the spiky top "doesn't look good"; "messy" is used too much). grandma: green floral dress, apron, crown braid, red glasses (kitchen). mayor: cream suit, blue sash
(mayortomato = splattered). bramdad: blue plaid, cap, stubble (hose). dog: small cream dog, blue collar.
Gnomes are small glazed people (actor `scale` ~0.45, gloss 0.45, bald, new gear `gnomeHat` + beard style `gnome`
that keeps the mouth visible; brows hide under the brim, so gnome feelings ride on the mouth):
parksgnome red hat / blue tunic (lantern), ozagnome blue floppy hat / green tunic (shovel), bramgnome orange hat with
a navy brim / purple tunic (sword, matches Bram).
Engine work before the storyboard: Flossie (pink plastic flamingo with a leg that snaps off and is glued back), a gnome
crowd palette for ~100 gnomes, air horn, garden hose with a water jet, shovel and sword props, thrown tomatoes and
splats, the garden lane set and the fairSquare restyle (see Locations).

## Locations (zaiyh, 2026-12-07)
- **New set: garden lane** (engine work, kept for later videos): curved street of cottages with front lawns, low fences,
  flower beds and garden paths; a gnome in every garden; Flossie's garden in the middle, every gnome facing it.
  Carries the hook, gnome intros, the "faces our flamingo" reveal, both air-horn wake-ups and Flossie's fall.
- **Grandma: the kitchen** (not grandmaRoom, which was in three videos).
- **The fair: fairSquare heavily restyled, it must not look like pig-pet / sneezes / lanterns** (zaiyh: "hefty
  changes ... I really don't want everything to be exactly the same for every video"). Plan: no gate tower or town wall
  (a village green and bandstand / mayor's stage close the back), grass and gravel paths instead of cobbles, a big
  tiered fountain in the centre (the hero's stand), new house style and colours, new stalls (pie stall, tomato stall,
  lemonade), hay bales, picnic tables, a summer colour scheme for bunting and string lights unlike the lantern/kite fairs.
