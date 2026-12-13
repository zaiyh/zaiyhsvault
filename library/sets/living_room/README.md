# Living room at night (SetLiving)

The first set built the Old Souls way (2026-12-13, lab/old-souls-deep-look.md). Reuse it for any home scene.

Build: run `build.luau` in Studio (execute_luau or the command bar). It rebuilds `workspace.SetLiving` at x 10400,
floor top y 0, open to +Z (film-set style). 350 parts, 16 lights.

How it follows the measured Old Souls look:
- **Smooth parts everywhere**; the only texture is the big wood floor.
- **One palette:** warm gold (peach walls, mustard sofa, wood, cream), small red and teal accents, one cold accent
  (the TV glow).
- **Practicals in frame:** floor lamp (the key, with shadows), table lamp, ceiling pendant, candle, sill lantern, two
  runs of string lights, the TV, and a night street outside whose lit windows are the "little lights" his frames are
  full of.
- **Trim lines** (wainscot, chair rail, baseboard, crown, window and door frames) so it reads as a real room.
- **Story signs:** wall sign, clock (time), calendar (month + day), three captioned photos. Change `SIGNS` at the top.

Spots (relative to x 10400, z 0):
- Sofa middle seat: (-2, -8.2), seat top y 2.0. Sit with `Act.play(r, "sitDown", 3, { seat = 2.0, back = 1.8 })`
  standing 1.8 x scale in front of the seat.
- Open floor: left of the coffee table (-6.2, -1.6); window corner (11.2, -8.6); the hall door (-13, -10).
- Keep clear of: coffee table (-5..1, -4.9..-1.9), side table (4..6.4, -10..-7.6), armchair around (9.5, -4.5).

Lighting (test driver set `living`): mood `home`, exposure -1.0, warm face key 0.8 (`SETS.living` in
library/test/set_shots.lua). A shot backlit by the window needs its own key (`S[#S].fill = 2.2`, `exp = 0.4`).
Lesson: a dark outfit with dark skin goes to silhouette against the window; cast readable outfits.
