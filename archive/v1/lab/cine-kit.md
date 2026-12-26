# Cinematic kit (added 2026-12-03)

Built after studying zaiyh's seven example shorts (Midnight Radio Tower, Behind The Wallpaper, Every Kid He Takes Home,
Everyone Can Fly, Running Turns You Into Gold, Shirt Colour Strength, Your Shadow). What the strongest of them do that
our King's Taster video did not (it scored 64.7, weak on arc 39, detail 43, camera 54):

1. **Contrast from practical lights.** Dark rooms lit by lamps, candles, string lights and windows; cool blue night
   around warm pools of light. Ours was evenly lit, so it looked flat.
2. **Busy sets.** Shelves full of jars and books, crates, barrels, sacks, pots, posters, cables, stained walls.
3. **Bold camera.** Low angles looking up, tilted (Dutch) frames, face-filling close-ups with a blurred background,
   over-the-shoulder with a blurred foreground shoulder, "through binoculars/scope" views, slow hand-held sway.
4. **Atmosphere.** Haze that makes the background fall away, light beams, dust in the air, low mist outdoors.
5. **A colour journey.** Day blue -> golden hour -> blue night with warm lights (matches the measured "arc" target:
   brighter and cooler early, darker and warmer late).

Learn the techniques only. Never copy the examples' characters, stories or sets.

## Looks
| Look | Use | Needs |
|---|---|---|
| `INTERIOR_CANDLE` | dark rooms at night: halls, taverns, bedrooms, cellars | 3-6 warm `point` practicals (chandeliers, sconces, candles) + a face key for close-ups |
| `INTERIOR_SUNBEAM` | a room by day lit through windows | a `spot` with `gobo: "window"` or `"blinds"` through the window + a `shaft` effect |
| `NIGHT_MOODY` | blue night outdoors | warm practicals (string lights, lit windows, lanterns) + a cool `rim` |
| `GOLDEN_HOUR` | sunset, the turning point of a story | none; long shadows come from the low key |

All four are deliberately dark on their own. They have a filmic curve (ACES/AgX), vignette, split toning (teal
shadows, warm highlights) and light film grain. The old calibrated looks are unchanged.

## Shot fields
```jsonc
"lights": [
  { "kind": "point", "pos": [x, y, z], "color": "#ffa458", "intensity": 32, "flicker": 0.35 },          // candle/lamp; falls off with distance squared
  { "kind": "spot", "pos": [...], "target": [...], "intensity": 140, "angle": 10, "penumbra": 0.8 },   // a face key or ceiling lamp
  { "kind": "spot", "pos": [outside the window], "target": [floor], "intensity": 2600, "angle": 12, "gobo": "window" }, // "blinds" | "window" | "leaves"
  { "kind": "rim", "from": [0.3, 0.55, -1], "target": [0, 4, -4], "color": "#ffc080", "intensity": 1.6 } // outline from behind
],
"cine": {
  "dof": { "target": 0, "aperture": 0.0022 },   // keep actor 0's head sharp (or a point [x,y,z]); 0.0015 gentle .. 0.003 strong
  "mask": "binoculars",                          // "scope" | "peephole" | "none"
  "vignette": 0.6, "grain": 0.03, "contrast": 1.1, "saturation": 1.1, "exposure": 1.0, "bloom": 0.5
},
"camera": { ..., "handheld": { "ampDeg": 0.35 } }   // slow breathing sway; 0.2 calm .. 0.8 tense. "roll": -8 = Dutch tilt
```
Intensity guide (falloff is physical): a chandelier 4-5 studs above a face ~30; a sconce ~10-15; a lantern point near
a face ~10; a face key spot from ~9 studs ~140; a window spot from 25 studs outside ~2600.

## Effects (`vfx`)
- `shaft` `{ from, to, radiusTop, radius, color, opacity }` visible beam. Opacity 0.3-0.5. Pair with a spot light.
- `motes` `{ area: [x0,y0,z0,x1,y1,z1], count, color, size, glow }` dust in the air, put it inside the beam.
- `mist` `{ area: [x0,z0,x1,z1], layers, height, color, opacity }` low drifting haze. Outdoors only (indoors it washes the room out). 0.3 opacity.
- `stringLights` `{ points: [[x,y,z],...], sag, colors, glow, lights, lightIntensity, twinkle }`.
- `stains` `{ items: [{ pos, face: "z+"|"z-"|"x+"|"x-"|"y", size: [w,h], color, opacity, drip }] }` grime on walls/floors.
- `dress` `{ items: [{ kind, pos, yaw, scale, seed, ... }] }` set dressing. Kinds: `shelf` (filled with jars, books,
  bottles, pots), `counter` (top with clutter), `crate`, `crates`, `barrel`, `sack`, `pot`, `candles`, `plant`,
  `poster`, `rug`, `scatter` (papers/straw), `firewood`, `sconce`, `pendant`, `pipes`, `bench`.
  Put dressing where the camera looks: behind and beside the subjects, not at the room's far edges.

## Rules that came out of the tests
- **Faces stay readable.** In a dark look every close-up needs light on the speaker's face: a face-key `spot`, or a
  warm `point` near the face (their lantern, a candle). Check the face is not a dark blob.
- **Keep skin and outfit colours recognisable.** Warm light shifts colours; compare against the cast sheet.
- **Don't over-fog.** Fog/mist that hides the set kills the detail score. Indoors fog density <= 0.01, no mist.
- **Every interior shot gets 3+ dressing pieces in frame** and at least one practical light visible in frame.
- **Camera menu per scene:** an establishing wide, a low angle on the powerful character, a close-up with `dof`,
  an over-the-shoulder with `dof` on the far character, one special (binoculars, top-down, tilted, through a window).
- Keep the standing rule: no characters touching or clipping; comfortable gaps unless the script needs a touch.

Test projects: `projects/lookdev` (castle hall) and `projects/lookdev_night` (night square) hold the before/after shots.

# Wardrobe (added 2026-12-03, zaiyh: "always work on adding more detail to the clothing and making new hairstyles")
Every garment now gets fabric grain, soft folds and stitched seams automatically (`"detail": false` in an outfit turns it off).
- **Torso kinds:** `hoodie` {strings, zip, inner, hood: "down"|"up"|"none"}, `jacket` {inner, trim}, `suit` {shirt, tie},
  `sweater` {color2 = patterned chest band}, `tee` {print: star|heart|bolt|number|planet|wave|none, printColor, number},
  `overalls` {denim}, `puffer` {trim}; plus the old plain, varsity, stripes, plaid, coat.
- **Legs:** `style`: plain | jeans | cargo | skirt; `shoeStyle`: flat | sneaker | boot; `sole` colour.
- **Hair:** swoop, messy, mohawk, afro, twinTails, longWavy, buzz, slickBack, braids, cap, capBack (cap colour = hair colour).
- **`gear` (3D accessories):** backpack, satchel, scarf, headphones, goggles, belt, glasses, beard {style: full|stubble|moustache|goatee, color}.
Example: `{"skin":"#f0c8a0","hair":{"style":"swoop","color":"#e07a2a"},"outfit":{"torso":{"kind":"hoodie","color":"#3a6ad8"},"legs":{"color":"#2a3a5a","style":"jeans","shoeStyle":"sneaker","shoes":"#e8e4dc"}},"gear":{"headphones":"#2a2a2e"}}`
Standing goal: keep adding garments and hairstyles each video. Give every main character at least two of: a detailed garment
kind, 3D shoes, a gear item, a new hairstyle. Test sheet: projects/wardrobe (show/ = portraits in GOLDEN_HOUR).
