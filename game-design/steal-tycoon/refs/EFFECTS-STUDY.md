# Effects study: Steal a Brainrot (Roblox) and Steal the Brainrot (Fortnite), 2026-12-18
**How:** pictures and video frames only, no transcripts.
- Wiki pictures: every mutation and every trait on the same monster.
- Gameplay frames: the videos played in the browser and seeked to set times, with the frames drawn into grids.
  - Fortnite: Hexsona ×2 (JFAq3tbAt5A, lNXhd5lbAig).
  - Roblox: ufkHgcjM5Vw, 64i82Ol_S0Q.

The frames are in `fx/`. They are for study only and are never copied.

## What they do, in 6 layers
1. **Mutation = a whole-body material swap** (`fx/stb_mutations_wiki.jpg`):
   - Plain colour swaps: Gold, Diamond, Rainbow, Bloodrot, Candy, Lava, Galaxy.
   - The higher ones add a **pattern**:
     - Radioactive: hazard stripes
     - Cursed: black cracks
     - Divine: glowing symbols
     - Hacker: binary code
     - Eclipse: dark body with glowing gold spots and an orb
     - Phantom: black body with cyan edges
     - Crystal: see-through
   - In-game, mutated monsters also glow neon along their feet or edges and sit on a glowing disc of their colour. Example: Galaxy is a dark purple body with pink neon feet (`fx/rb_sab_galaxy_closeup_sky_trails.jpg`).
2. **Trait = one small effect or prop added on top** (`fx/stb_traits_wiki.jpg`). The trait icon also floats above the name label.
   - Particle traits: Fire burst, Lightning sparks, Disco white flash, Bubblegum pink bubbles, Galactic purple swirl, Explosive fireball, Paint splats on the floor, Sleepy floating Z's, Rose petals.
   - Prop traits: Halo, witch hat, sunglasses, UFO with a green beam, bees, a burger or skeleton pet floating nearby.
   - So half the "effects" are just small floating props.
3. **The label stack over each monster:**
   1. mutation name in its colour
   2. trait icons
   3. name
   4. rarity in its colour
   5. $/s
   6. price
4. **Spawn moments for rare monsters:**
   - Golden light beams strike the belt from the sky.
   - Rainbow sparkle bursts.
   - In Fortnite, a Secret spawn sets off a giant cyan crystal eruption around it and a white flash. Every admin spawn is announced in big yellow text ("Admin: Secret ... SPAWNED").
5. **World and event effects (screen-wide):**
   - The whole screen goes grey, purple or white for events.
   - Lightning strikes.
   - Lasers sweep the sky.
   - Rainbow-trail cats and shooting stars fly across the sky.
   - Glowing orbs float along the belt.
   - Bases get neon outline skins.
6. **The style rule:** every effect is **big, bright, saturated, chunky and short**. A burst is 2-3× the monster's size, with heavy glow. Nothing is subtle. That's why they still read on a bright daytime map, and why Fortnite's subtle stock effects disappeared in our test.

## Our version for MONSTER LAB: original, lab-themed, same layers
**Mutations** (material + pattern + edge glow, plus at most one small particle). Done so far: Gold, Crystal, Shadow.

| Ours | Look | Pattern / particle |
|---|---|---|
| Toxic | acid green | hazard stripes + rising green bubbles |
| Molten | black crust | glowing orange cracks + ember sparks |
| Cosmic | deep blue | scrolling star field + twinkles |
| Prism | hue scrolls across the body | small rainbow sparkles |
| Frozen | icy blue | frost edge + falling snow bits |
| Ghost | see-through pale | wisps trailing upward |
| Glitch | pixel blocks | scanlines + jittering pixel cubes |

**Traits** (one each, lab-themed, our own):
- Sparking: electric arcs jump around the body
- Bubbling: beaker bubbles rise and pop
- Spores: glowing motes drift
- Dripping: slime drips fall and splat
- Smoking: puffs from the head
- Burning: flame jets
- Orbiting eyeballs: 3 small eyes circle the monster
- Stitched halo: a ring of stitches floats above
- Jar pet: a tiny jar with a creature inside floats beside it
- Zzz: sleepy
- Lab goggles prop

**Tier presence**, always on:
- Ground disc in the tier colour, already working (`M_FX_Ring`).
- Edge glow on the monster's own material from Rare up.
- A constant sparkle from Legendary up.
- An aura from Mythic up.

**Spawn moments:**

| Tier | Spawn effect |
|---|---|
| Epic | a puff |
| Legendary | a gold beam from the sky + sparkles |
| Mythic | a lightning strike + shockwave ring |
| Secret | the sky tints green, a slime geyser erupts, a banner shows its name and the announcer calls it out |

**Events:**
- Blood Moon: red tint
- Toxic Rain: green tint and falling drops
- Bats cross the sky
- Jar meteor shower

## How to build them
- Particles need the **Niagara editor**, built by hand through UEFN's window (screen control, never the Fortnite client). Python can't set a module's colour or spawn rate.
- Build **2-3 master effects with parameters for colour and size**: burst, rising motes and aura. Then most variants become a colour change, not a new effect.
- Materials (mutation patterns, ground discs, edge glow) are fully scripted from Python, as already done.
- Check every effect in daylight next to a monster, using a viewport `HighResShot`. The render tool shows no particles.
- Cost check: one playtest by zaiyh with about 30 monsters carrying effects on screen, before building them all.

## Mutation materials built in UEFN (2026-12-18), picture `uefn_mutations_v2.jpg`
`StealTycoon/Materials/M_Mut_<Name>`, all built from Python, with Color/Normal texture parameters so any monster can use them:
- **Good:**
  - Toxic: acid green with glowing stripes that crawl
  - Molten: dark crust with glowing orange cracks that pulse
  - Prism: rainbow bands that scroll up the body
  - Frozen: ice with frosted patches
  - Ghost: see-through with drifting wisps
- **Needs another pass:**
  - Cosmic: stars show now, but the body is still too pale lilac
  - Glitch: comes out as fine speckles instead of chunky pixel blocks
- **Gotchas:**
  - `PreSkinnedPosition`, which makes a pattern stick to the body while it animates, only exists in the vertex shader. Pass it through a `VertexInterpolator`, otherwise the material fails and shows grey.
  - The `Frac` node didn't compile when connected from Python: use x - floor(x).
  - Compile errors show up in `%LOCALAPPDATA%/UnrealEditorFortnite/Saved/Logs/UnrealEditorFortnite.log`.

## Batch 2 (2026-12-18, evening): pictures `uefn_mutations_v3.jpg`, `uefn_tier_presence_v2.jpg`
- The materials are now rebuilt by script: `uefn/mat_helpers.py` (node helpers + test scene + daylight shots) and `uefn/mutations_b.py`.
- **Mutations, all good in daylight:**
  - Cosmic: purple with twinkling stars (fixed)
  - Glitch: jumping cyan and pink bands plus scanlines (fixed)
  - Candy: pink and blue swirl stripes (new)
  - Radiant: gold with sparkles (new; close to Gold, so keep only one of the two)
  - Crimson: dark red with pulsing veins (new)
- **13 mutation looks in total:** Gold, Crystal, Shadow, Toxic, Molten, Prism, Frozen, Ghost, Cosmic, Glitch, Candy, Radiant, Crimson.
- **Tier presence:**
  - `MI_Ring_Epic/Legendary/Mythic/Secret`: a glowing disc underneath in purple, gold, pink or cyan, bigger and brighter by tier. Reads well on a mid-grey floor; on a white floor it disappears, so the lab floors must not be white.
  - Edge glow: `M_MonsterTex` gained EdgeGlow (colour, black by default) and EdgePower (7). `MI_Edge_<Tier>` set the colour.
  - Epic, Legendary and Mythic look right. Secret is still too cyan all over and needs a lower strength.
- **Verse:** `verse/jar_roll.verse` holds the rarity table (from DESIGN.md), a mutation table with weights and multipliers (starting numbers, about 1 jar in 6 mutated), RollJar, JarIncome and JarLabel, plus `jar_roll_test_device`, which logs a 10,000-roll tally and one jar every 2 s. It compiles clean in UEFN as `/…/StealTycoon/jar_roll.verse`. Not wired to visuals yet.
- **Crash:** UEFN crashed (access violation) while saving the StealTycoon folder, right after validating `FX/NS_Sparkle_Test`, the copy of a stock Niagara template. The file is moved out of the project (scratchpad quarantine). Don't duplicate stock Niagara templates by script; save single assets with `save_loaded_asset`.
- **Reopening a project with no clicks:** `ValkyrieProjectManager.open_project(get_project(path), True)` (an editor subsystem). Launching the exe with a project path only opens an empty Untitled world.
