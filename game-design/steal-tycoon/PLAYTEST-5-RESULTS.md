# Playtest 5 results (zaiyh's video 2026-12-23 16:18, 15:36 long, with voice)

Source: `C:\Users\isaia\Videos\2026-12-23 16-18-56.mp4`, watched in full and transcribed on this PC (faster-whisper, two
passes; quiet recording, so a few words are uncertain). Times are in the video. Status is updated as things are built. **Everything below is built and validated (5168 checked, 0 invalid), none of it played yet.**

## Why everything looks low resolution (measured)
His Fortnite runs **Performance mode, Textures LOW, anti-aliasing off, Nanite off** (GameUserSettings.ini). On Low the client sets
`r.Streaming.Boost 0.3`, `r.Streaming.MipBias 16`, pool 600 MB (FortniteGame.log): textures load at about a third of the detail
the screen needs. The shop and machine files already hold four 2K sheets each; the detail just never loads. Many players use
Low, so the game has to look sharp there too.
Second cause: up close he saw each model's last, quarter-detail copy. Fixes: `uefn/always_sharp.py` (152 pictures always fully loaded,
about 335 MB) and `uefn/full_detail.py` (run it after EVERY model import). Unknown: how weak devices take the 335 MB, so check
UEFN's Memory Calculation before publishing.

## What he said
| # | Time | What zaiyh said / showed | Status |
|---|---|---|---|
| 1 | 0:11 | Lab Store: "yet again, this Lab Store, no, it looks horrible." | Rebuilt in Blender (blender/crisp_props.py) |
| 2 | 0:21 | "My FPS is a little low." | No game cause found. His Fortnite log: about 250-350 FPS, 0 hitches while playing. The video shows a connection icon and 0-19% packet loss, so it is probably connection lag (not certain) |
| 3 | 0:34, 2:29, 7:26, 13:48 | Messages are cut off ("The Rebirth Shop opens at..."). "The biggest thing is the text." | Two-line box, and messages stay long enough to read; fusion and wave text shortened |
| 4 | 1:06 | Star machine: "looks good but it's very low quality." | Always-sharp pictures, full detail up close |
| 5 | 1:13 | Star carpet in the snow: "that's no good" (white snow squares lie over the carpet). | Snow cut away around the carpet |
| 6 | 1:26, 7:22, 9:18 | Trees: "need to go", "they don't look good". Planters: too low resolution; "remove them and build something". | All removed (33 files, 265 MB; copy in the 12-22 backup) |
| 7 | 1:33, 7:26 | Code stand: replace with a real keypad. Click once, a screen opens, type the code there. "Make it yourself in Blender." | Keypad stand built in Blender: one press opens a number pad |
| 8 | 1:44, 2:09, 11:09 | Luck Lab and Item Shop: likes them, not enough detail. "If you can't get them to look good, just build them." | Kept: they were shown at a quarter of their detail. Now full detail and sharp pictures |
| 9 | 2:29 | The big green tanks: "super low quality", "I thought we were done with the goofy looking models." | Removed |
| 10 | 2:34, 7:41, 10:29 | Spiral Man: "my biggest thing right now is to get Spiral Lord looking better, more details." | New body from the full original (90,000 triangles), gold painted on, new galaxy picture |
| 11 | 2:40, 10:20 | Nothing inside the labs: no benches, tanks, trees, planters. "It should just be the monsters." | Labs emptied; two pads, plinths and monsters only. Each lab look keeps 4 corner pieces |
| 12 | 3:04, 3:16 | Mutation Waves: best-looking machine, still low resolution. Same for the Fusion Machine. | Same fix as 8 |
| 13 | 3:24 | Fusion: "I don't see how I can feed it anything." (Seen: the odds text runs out of its box.) | Opens on the best tier you can fuse, shows how many you have; free fusions take Rare and up; text shortened |
| 14 | 3:53 | "The luck machine needs to come out a bit more; I should move everything back there." | He explained: "I meant it needs to drop more." Star machine: a monster every 5 s (was 10). The belt had 13 spots and was full, now 21 |
| 15 | 4:27 | Lucky Spin opened while he was on the belt; the wheel is "super undetailed". | Not a bug: the video shows the wheel's button prompt just before it opens. Wheel sharpened |
| 16 | 5:04 | Boss textures: "an eyesore, something like this would make someone leave." | Same fix as 10 |
| 17 | 6:02 | Boss should sometimes drop a spiral monster, around Rare to Mythic, not Legendary; a chance, not a guarantee. Likes the mini universes. | 35% chance per fighter: Rare 60, Epic 25, Mythic 15, never Legendary |
| 18 | 6:41 | Rename Spiral Man to **Spiral Lord**. | Renamed |
| 19 | 8:01 | Waves you pay for should be different and a bit better than the free ones. | Paid waves: double wave, geysers on both sides, 2 Legendaries guaranteed |
| 20 | 8:34 | Remove the planters at the lab doors. Blood Lab trees can stay: "just keep them more organized." | Planters gone; lab looks keep 4 pieces, one per corner |
| 21 | 8:50, 12:39 | Some monsters show no price. "Make sure every character has a price." | Price shares the last line of the sign, so it can't drop off |
| 22 | 9:03, 14:44 | Two monsters stuck inside each other on the belt. | Monsters now join the belt at least 1.3 s (5.7 m) apart |
| 23 | 9:42 | Monsters in the lab face the wrong way: they should look at the middle, "like a showcase". Asked before. | All face the lab's middle aisle |
| 24 | 10:02 | Upstairs door has red bars while it is OPEN, so it looks locked; more bars overlap when locked. | No bars on the upstairs door while open |
| 25 | 11:44 | White haze over the screen when a wave comes: "a big thing". | The white flash was a full-screen picture on the HUD: removed from the HUD and the code |
| 26 | 12:10 | Effects on monsters (Toxic Fangrave) lose detail. | Thinner glow, fewer and finer cracks, slime in patches: armor and face stay visible |
| 27 | 13:51, 14:13 | No music. Wants a soundtrack without copyright problems. | The lab track existed but was silent. Likely cause: the code started it per player, which Epic only allows on another device setting. Setting fixed. The track is ours (ElevenLabs, 2026-12-19); a new one costs credits, ask first |
| 28 | 14:35-15:00 | Events change the screen too much (Toxic: "unbearable"). Change the mood and sky, keep the lab lighting right. | Ground and labs keep normal daylight; the mood is on a painted sky |
| 29 | 15:07 | Add another collect pad upstairs (he stood on the mat at the upstairs door). | Added just inside the upstairs door |

## He liked
The mini universes, the boss fight, the universe sky, Spiral Lord in the background, the new pads, the water jets, the Toxic
event's idea, the normal daylight look ("you did a lot better"), the Speed / Turret / Cloak / Trap items, the DESTROYER / DEMON
titles, Lockergeist ("that's a good looking monster"), the Blood Lab trees, the lab doors.

## Check next time in game
1. Music starts about 2 seconds after you join; Settings > Music turns it off and on.
2. Lucky Wheel, Luck Lab, Item Shop, Waves, Fusion, star machine: sharp up close on your Low settings?
3. Spiral Lord close up during the fight; beat him a few times for a drop (35%).
4. Every event: colored sky, normal light in the labs, no white haze when a wave passes.
5. Toxic / Crimson / Molten monsters: can you still see the monster?
6. Keypad stand: one press, type 4 digits.
7. Labs: only monsters, all facing the middle, a price on each belt monster, none stuck inside another.
8. Upstairs: no bars while open, collect pad inside the door.
9. Buy or test a paid wave: 2 Legendaries of its kind.
10. Star machine: a monster about every 5 seconds, and the normal belt still full? Too many Legendaries is one number (StarEvery).

## Extra fixes, 2026-12-23 evening ("And fix more")
- Belt slime: the pattern broke at every joint, now it runs through (uefn/belt_seam_bumps.py).
- Bump maps of the slime, wall panels, floor, metal and stun turret were lit upside down (dents looked like bumps). Fixed.
- A wave bought while an event's wave was running lost its show: it now waits its turn.
- The "is on the belt" alert: at most one per 45 s for Legendaries, always for Mythic and up and for a paid wave's Legendaries.
- Limit to know: in a full 8-player server the belt has only 11 spots (Fortnite allows 100 spawned props per device), so more star monsters means fewer normal ones there.
