# How Steal a Brainrot makes rarities look different, and what we do (2026-12-18)
Sources:
- Steal a Brainrot wiki: rarity pages and pictures, read through its API; Mutations page.
- Our own video study: STUDY.md and the fn/rb grids.
- Study sheet: `stb_rarity_ladder_study.jpg`, 8 per tier, one row per tier. It is for study only and is never copied.

## What they do
1. **The model quality does NOT rise with rarity.** Common to OG are all the same chunky, voxel-like style at the same detail. A Secret isn't "better modelled" than a Common.
2. **What actually rises is the idea:**
   - **Common:** one simple animal or object, sometimes in a hat or suit. A mouse in a suit, a pig, a raccoon.
   - **Rare and Epic:** an animal plus one object or costume (an owl that's an avocado, a ninja coffee cup).
   - **Legendary and Mythic:** hybrids and machines. A rhino that's a toaster, a camel that's a fridge, a rhino helicopter, a gorilla in a watermelon. The silhouettes are bigger and busier.
   - **Brainrot God:** the famous memes, and big statue-like or vehicle characters.
   - **Secret and OG:** often **groups** ("Los ..." sets and "La Grande Combinasion" are several characters in one) or **giants** (a dragon, a giant jellyfish, a T-rex). They are the biggest, widest silhouettes in the game.
3. **Fame:** the most famous memes sit at the top tiers. Part of the desire is "that's THE famous one." We have no memes, so our top monsters must earn it through design, and through appearing in zaiyh's story videos.
4. **Presentation around the model:**
   - Every monster has a floating label with its name, its rarity in the tier's colour, and $/s.
   - Brainrot God names are said out loud when they spawn.
   - Secrets are rare server events (server luck, admin abuse).
   - A collection index shows silhouettes of the ones you don't have yet.
5. **Mutations and traits are where the late game looks spectacular:**
   - 16 mutations: Gold, Diamond, Rainbow, Bloodrot, Candy, Lava, Galaxy, Yin Yang, Radioactive, Cursed, Divine, Cyber, Phantom, Crystal, Eclipse, Hacker.
   - A mutation is a material swap on any monster plus an income multiplier (Gold x1.25 up to Rainbow and Divine x10).
   - Traits (Fire, Nyan, ...) add particle effects and more income.
   - In high-luck footage (fn07), rich bases are covered in rainbow sparkles, fire and lightning.
   - Collecting 75% of a mutation unlocks a base skin.
6. **The count is top-heavy:** 12 Common, 12 Rare, 20 Epic, 26 Legendary, 41 Mythic, 100 God, 200+ Secret. That built up over about 18 months. Updates mostly add top-tier monsters, because that's where long-term players spend their time.

## What we do in MONSTER LAB: the rarity ladder
Same rule as theirs: **the quality stays the same and the concept grows.** Every tier is made with the same Meshy pipeline. On top of that:

| Tier | Concept | Size | Glow / VFX | Presentation |
|---|---|---|---|---|
| Common | one small creepy creature, one odd feature (Grinbat, Gloop, Stitchy) | 1.0x | none | grey label |
| Uncommon | creature + one prop or costume | 1.0x | none | green label |
| Rare | creature fused with a lab object (jar, lamp, TV, beaker) | 1.1x | glowing eyes | blue label |
| Epic | bigger hybrid, extra limbs, wings or tentacles | 1.2x | glowing veins or parts | purple label |
| Legendary | signature creature with a strong silhouette | 1.35x | glowing parts + a small constant particle (spores, sparks) | gold label + its own grab sound |
| Mythic | monster on a mount or machine, or one with moving props | 1.5x | aura particle | rainbow label + big-screen announcement |
| Secret (boss) | a giant or a group of 3+ monsters | 1.8-2x | full VFX and its own idle | glitch label, announcer voice, screen flash, server-wide message |

Plus the **mutation layer** on any tier: material swaps (Gold, Crystal, Shadow, and later Lava, Galaxy, Rainbow) with an income multiplier, and later traits (particle add-ons).

## What we can already do (tested 2026-12-18)
- `uefn_mutation_demo.jpg` is the same Meshy Grinbat with Normal, Gold, Crystal and Shadow materials:
  - one master material, `StealTycoon/Materials/M_MonsterMutation`
  - one material instance per mutation (`MI_Mut_*`)
  - no new model needed
- **Lava did not work** with a quick tweak: it glowed everywhere. Lava, Galaxy and Rainbow need a pattern texture (cracks, stars, hue scroll). That's a to-do.

## Still to check before building the rare tiers
- Niagara particle effects on our monsters in UEFN: auras, sparks, and how much they cost the frame rate with many on screen.
- A glow mask per monster. Meshy 7.1 gives no emission map, so we paint the eye and vein masks ourselves.
- The tier sizes: put them side by side next to the mannequin and on a lab shelf.

## Particle / effect test in UEFN (2026-12-18), picture `uefn_tier_fx_test.jpg`
- **The render tool can't show particles:** RenderLevelPOVs renders without letting time pass, so Niagara always comes out empty. Test effects with the viewport `HighResShot` instead, after setting the viewport camera from Python. The test exposure also needs `apply_physical_camera_exposure` off.
- **Fortnite's ready-made effects don't work for us in daylight.** I tried chest aura, fireflies, SunBurst aura, stinky, glowy smoke and cosmos glow. Five were invisible next to a monster on a bright map; SunBurst only gave a tiny spark. They're made for night scenes or other uses, and their colour and size can't be changed from a script.
- **Niagara's starter templates** (`/Niagara/DefaultAssets/Templates`) won't spawn as level actors. Building our own particle effects (rising sparkles, orbiting stars) means making them by hand in the Niagara editor's UI, which can't be scripted from Python.
- **Material effects, which I can fully script:**
  - **Ground ring** (`M_FX_Ring` + `MI_FX_Ring_*`, an additive plane): **works.** It reads clearly in daylight, costs almost nothing, and the colour is set per tier.
  - **Glow shell** (a 6% bigger copy of the monster with additive edge glow): **rejected.** It turns the whole body milky, even with a sharp edge setting.
    - Fix: put the edge glow inside the monster's own material, the way the Shadow mutation's purple rim does.
  - **Light pillar** (an additive cylinder): **rejected** as an always-on effect. It looks like a glass tube and hides the monster. At most a 1-second flash when a monster spawns.
- **Size, mutation material and ring together** already make clear tiers: see the Legendary and Secret tiles in the picture.
- **Not measured: frame-rate cost.** That needs an in-game playtest with about 30 monsters plus their effects on screen, run by zaiyh.

## Their tier 2 vs our Uncommon (study 2026-12-18 evening)
Steal a Brainrot has **no Uncommon**: its ladder is Common, Rare, Epic. Their **Rare** (13 monsters, wiki API pictures, sheet `stb_rare_tier_study.jpg`, study only) is the tier our Uncommon replaces.

What their Rares look like:
1. **One formula, repeated:** an animal head on an object body with legs (teapot, tyre, cactus, cupcake, avocado), or an animal in a costume (pinstripe suit, elf outfit). About 8 of 13 are "a thing with human legs".
2. **Same body plan:** nearly all stand tall and upright on two legs. No crawlers, no squat or wide shapes, nothing in the air.
3. **Blank faces:** small dot eyes, a flat line mouth, one expression. The face isn't what sells them; the meme name is.
4. **Food and plants dominate** the costumes (avocado, cactus, pineapple, cupcake), and the colours cluster in browns, oranges and greens.
5. **The prop is a skin, not an action.** Nobody is doing anything with their object.

Our rules for Uncommon (so the tier doesn't all look the same):
- **Each of the 5 gets a different body plan:** crawler, squat-wide, tall-thin, low-and-peeking, airborne.
- **The prop changes the pose:** hugging it, peering through it, tripping in it, hiding in it, riding it. It tells a tiny story.
- **Each has its own emotion**, using our face rules (droopy lid, lopsided, gappy teeth).
- **Each has its own main colour**, also distinct from the 5 Commons.
- **No "object body with legs" and no food costumes:** that's their signature. Lab objects (jars, beakers, lamps, TVs) stay reserved for our Rare tier.
