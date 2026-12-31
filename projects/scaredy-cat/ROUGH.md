# Scaredy-Cat: how the rough stills are made (from the chat that made s1-s40, 2026-12-31)

# Rough cut part 2 (s19-s40): for whoever does s41 on

1. **Every `function S.sN()` needs a literal `begin("SET")` on its own line.** `scenes.film()` reads it with a regex; without it sync.py crashes and no check runs.
   Shared staging takes the folder: `local p = party(begin("HOME"))`.
2. **Checkered props:** props with only `_parts` files (ca_cake, red_bike) fail in `push_props.py`; push them with `push_glb.py <parts.glb> <parts.json> <name> TownKit`.
   Pushed so far: all HOME `lr_*`, ca_cake, red_bike, real_bush, real_oak_far, real_pine_far. HOME, SCHOOL, GOLD, ZOO rebuilt. Counting "empty meshes" misses TownKit props: look at a still.
   The place was NOT saved: a Studio restart undoes all of this.
3. **Ground heights:** school yard .06; bridge bank .8 from z 121; sleepers 0 up to z 117; HOME telly at z 9.4 (hide it with `away`), room ends about z 13.
4. **Wide = person under 30% of the height** or shot_mix fails it. Two people closer than about 2.4 studs fail overlap_check.
5. **Cape:** `Wr.cape(rig, colour, length)`; `cp(t, { lay = function(x, v) return worldPos end })` lays the cloth by hand (the blanket in s13).
6. **Checks on part of the film:** `record.py ... --from A --to B --check-only` (s1 0, s19 793, s40 ends 1778). Whole shots only. Moon Animator's window hidden first.
7. SCHOOL brick: school_ref.luau's recolour line sat behind a comment and never ran; it does now (grey-beige, was dark red).
