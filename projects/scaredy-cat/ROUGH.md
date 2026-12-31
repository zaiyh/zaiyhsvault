# Scaredy-Cat: how the rough stills are made (from the chat that made s1-s40, 2026-12-31)

# Rough cut part 2 (s19-s40): for whoever does s41 on

1. **Every `function S.sN()` needs a literal `begin("SET")` on its own line.** `scenes.film()` reads it with a regex; without it sync.py crashes and no check runs.
   Shared staging takes the folder: `local p = party(begin("HOME"))`.
2. **Checkered props:** props with only `_parts` files (ca_cake, red_bike) fail in `push_props.py`; push them with `push_glb.py <parts.glb> <parts.json> <name> TownKit`.
   Pushed so far: all HOME `lr_*`, ca_cake, red_bike, real_bush, real_oak_far, real_pine_far. HOME, SCHOOL, GOLD, ZOO rebuilt. Counting "empty meshes" misses TownKit props: look at a still.
   The place is saved, but meshes made in the session can come back empty after a restart: look at one still per set first.
3. **Ground heights:** school yard .06; bridge bank .8 from z 121; sleepers 0 up to z 117; HOME telly at z 9.4 (hide it with `away`), room ends about z 13.
4. **Wide = person under 30% of the height** or shot_mix fails it. Two people closer than about 2.4 studs fail overlap_check.
5. **Cape:** `Wr.cape(rig, colour, length)`; `cp(t, { lay = function(x, v) return worldPos end })` lays the cloth by hand (the blanket in s13).
6. **Checks on part of the film:** `record.py ... --from A --to B --check-only` (s1 0, s19 793, s40 ends 1778). Whole shots only. Moon Animator's window hidden first.
7. SCHOOL brick: school_ref.luau's recolour line sat behind a comment and never ran; it does now (grey-beige, was dark red).

# Rough cut part 3 (s41-s62) and the light fix for s1-s40

8. **Where:** `rough.luau` under "PART 3"; s53 stays in `past.luau`. s63-s84 belong to `rough3.luau` (another chat).
9. **New set LANE** = the street at night (`build_world.py LANE`, from the vault root: from `studio/` it cannot find `push`). STREET and LANE share one file and one street sign, "MILL LANE" (a made-up name: nothing in the script gives one).
10. **Light lives in the set file:** GOLD and SCHOOL now have the sun at the lens side (latitude 88 and 66: a high latitude puts the noon sun toward +z). `begin()` puts the whole set light back, so a shot may change `game.Lighting` for itself (`bright(.3)`, s40's own low sun).
11. **NIGHT has a train standing ready with its lamp on (z -24).** Its beam burns anyone on the bridge white. Shots without the train call `notrain(f)`.
12. **A mesh counts as its box in overlap_check.** The bed's frame was one mesh, so everybody in it "failed". `"_split": true` in the prop's `_rbx.json` pushes it as loose pieces; done for lr_bed. Push props again before building a set after a restart.
13. **Camera check:** a slide, arc, rise or drop only counts when the aim point travels with the lens (measured side or up of about 3 or more). Moving the lens round a fixed aim measures as turn.
14. **SurfaceGui and thin plates:** a sign must stand on the lens side of its pole or the pole crosses the letters.
15. **After a restart:** push `lr_bed, lr_window_small, lr_curtain` into TownKit, then build BEDROOM HERS PAST NIGHT GOLD SCHOOL STREET LANE.
