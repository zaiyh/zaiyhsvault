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
1. **Light and sky (45 min). TRIED and REVERTED 2026-12-21. The yellow wash zaiyh saw was a stuck HUD layer, not this sky, so the sky itself was never judged fairly. Ask him before trying again:** uefn/sky_golden_hour.py on ML2_BaseSky (fixed time 17:15, warm sun 1.0/0.80/0.58 at 7.5, cool sky light, gradient sky, fog 0.012 max 0.2). The editor capture doesn't render Day Sequence devices, so only a session shows it. Undo: MODE='old'. Flat noon light, pale sky. Move to warm late-afternoon sun, a rich gradient sky, light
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
- BUILT 2026-12-21 evening (zaiyh: "do what you can before I test"); every script has MODE='old' or a one-line undo:
  2 skyline_walls.py (violet walls + 14 ML2_Sky_* pieces outside them, blender/skyline_mesh.py), 3+4 belt_grass_colours.py (belt gloss
  0.1 mirrored the sky and went white: Rough 0.6 on all 7 belt materials), 5 title_sign_spawns.py (blender/title_sign_mesh.py; lab
  spawns moved from 90 cm in front of their wall to the lane, facing belt + sign), 6 lab_warm_light.py (stand rings warm; the loud
  floor emblem was only the 4 hidden theme kits overlapping in the editor). Pictures: refs/look_before_after_2026-12-21.jpg,
  refs/lab_interior_warm_2026-12-21.jpg. Editor pictures only: the light in a session differs.
- 7 BUILT 2026-12-21 night: uefn/aura_ladder.py (Common no aura, Uncommon/Rare/Epic faint, Extraordinary orange because it matched
  Legendary's gold), verse/thief_glow.verse + uefn/build_thief_beam.py (red beam + red light on a thief), slap goo yellow-lime.
- 8 BUILT 2026-12-21 night: Exit/Close/Back grey, SELL orange, rarity pill in the rarity's colour on the monster card, Rebirth Shop
  labels match the auras. Prices: cash green, V-Bucks blue, income gold. Wave bottles green/blue/purple (ui/make_wave_icons.py).
  HUD cash left as it is: it reads fine over the grass with the haze gone.
- Not built: 1 (sky, needs his yes).
