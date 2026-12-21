# Monster Lab: look plan, "attractive at first glance" (2026-12-21)

Goal (zaiyh): players judge the game by looks in the first seconds. Gameplay keeps them; the look gets them in.
Method (Pixar colour and light): the eye goes to whatever differs most from its surroundings in brightness,
saturation or warmth. So the monsters must be the brightest, most saturated thing on screen, and the world around them
calmer. Each fix below gets a real in-engine before/after picture for zaiyh before it stays.

## What the numbers say now (editor captures, 2026-12-21)
| View | Measure | Problem |
|---|---|---|
| Belt shot | belt V 0.90, 83% of its pixels near white; monsters V 0.58 | the belt is the brightest thing, so the eye goes to the belt, not the monsters |
| Hub street | 66% of the frame is green at saturation 0.71 | grass is as loud as the monsters, and many monsters are green too (Gloop, Pyrowyrm) |
| Player spawn | first view = grey wall, saturation 0.13 | the first frame a player sees is the dullest thing in the game |
| Every wide shot | the top third is the 15 m grey tiled wall | reads as an unfinished map |
| Lab interior | loudest thing = the red/white floor emblem; windows blown white | monsters on the shelves compete with the floor |

A quick paint-over test (dimming the belt in Photoshop style) made it grey and dull: dimming alone isn't the fix. It
needs a colour change (below). The test picture wasn't kept.

## Fixes, biggest first impression first
1. **Light and sky (45 min). TRIED and REVERTED 2026-12-21 (zaiyh's playtest: the whole view washed yellow, monsters unreadable):** uefn/sky_golden_hour.py on ML2_BaseSky (fixed time 17:15, warm sun 1.0/0.80/0.58 at 7.5, cool sky light, gradient sky, fog 0.012 max 0.2). The editor capture doesn't render Day Sequence devices, so only a session shows it. Undo: MODE='old'. Flat noon light, pale sky. Move to warm late-afternoon sun, a rich gradient sky, light
   fog for depth, warm key light / cool shadows. Biggest single change for "looks good".
2. **Hide the grey walls (2-3 h).** Put a backdrop in front of the 15 m walls: lab towers, pipes, tanks, a distant
   skyline silhouette. Fog helps blend it into the sky.
3. **Belt colour (30 min).** From white-hot to a deep coloured glow (dark teal or purple, bright edges only), so the
   monsters riding it are brighter than the belt. Target belt V around 0.6, monsters above it.
4. **Grass and ground (30 min).** Calmer, slightly cooler and darker grass, or lab-tile paths, so green monsters stand
   out. Target background saturation under 0.45, monsters 0.6 and up.
5. **Spawn view (30 min).** Face the spawn toward the belt, the labs and the dispenser, with a big lit MONSTER LAB arch
   in the first frame.
6. **Lab interiors (1 h).** Dim the floor emblem, put warm light pools where the monsters stand, fix the white windows.
7. **VFX (1 h).**
   - Rarity ladder: common monsters get no aura, the top tiers get the brightest. Contrast is what makes a rare one pop.
   - A thief carrying a monster gets a red glow, the one moving target everyone should follow.
   - No green particles on green ground.
8. **UI (1 h, HypeHUD re-export).**
   - One loud button per screen (for example, Spin bright and Back grey, not red).
   - Cash on a dark plate or in gold so it reads over the green world.
   - One rarity palette used everywhere: tags, auras, book frames, store.

## Before starting
- Pull frames from 2-3 top Fortnite tycoon islands (pictures, not transcripts) and measure them the same way, so the
  targets come from games players already pick.
- Nothing above is applied yet. It needs zaiyh's OK, since it changes the approved look.
