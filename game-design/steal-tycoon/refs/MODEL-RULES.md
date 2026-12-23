# Monster model rules (from the reference study, 2026-12-18)

zaiyh, 2026-12-18: "Don't just rebuild off brain." Every monster is built from these rules, which come from reference models, not from my head.

## References
- **Steal the Brainrot** (`fn04_avxry_models_billboards_fullres.jpg`, `rb03_caylus_models_fullres.jpg`):
  - Chunky silhouettes that read from far away.
  - Big simple faces on the front.
  - Flat bright colours plus painted detail such as sprinkles, drips and patterns.
  - Floating name, rarity and money labels.
- **The most-liked cute-creepy models on Sketchfab** (`sf_cute_creepy_grid16.jpg`, `sf_cute_creepy_top4.jpg`): "Cute monsters", "Cute scared monsters", "Animated Game-Ready Scary Bat", "Cute Monsters Gangs", "Cute ghost". Searched with api.sketchfab.com sorted by likes.

## The rules
**OLD STYLE, do not use for new monsters (zaiyh 2026-12-23: "enough goofy looking monsters").** Rules 1 to 3 made the shared googly face. New monsters follow "Batch 5 plan" in ../MONSTERS-NEXT.md: one scary idea, hidden or missing face, wrong proportions, one glow colour.

1. **Big bulging eyes.** Head and eyes take up about 40-60% of the height. Every eye gets a catchlight.
2. **Droopy upper lids** on at least one eye. A half-closed lid over a big eye is what makes cute turn creepy.
3. **Lopsided faces.** Eyes are different sizes, one ear is torn or bent, the mouth sits crooked. Never perfectly symmetric.
4. **Teeth:** few (3-6), big, uneven, yellowish (#F2E6B8), with gaps. Add a dark gum and a pink tongue. Never neat rows of white spikes.
5. **Body shape:** pear or egg, with stubby arms and feet. Head can be bigger than the body.
6. **One odd extra feature:** an eye on a stalk, a real eye behind a torn seam, a folded ear, an arm hanging by a thread.
7. **Paint:** lit from the top, darker at the feet, speckles on the body. Belly or inner parts in a lighter tone.
8. **Readable in game:** the face points at the camera and its colours stand out from the body. Read it at in-game distance.
9. **Game-ready:**
   - 3-10K triangles
   - one skeleton (body, plus wings or other limbs)
   - a 48-frame looping idle
   - FBX with vertex colours ("Col"). In UEFN the material multiplies base colour by a VertexColor node.

## Results
- `style_test_v1.png`: built from my head; smooth blobs, symmetric, neat teeth.
- `style_test_v3.png`: built from these rules.
- `style_test_v3_idle.jpg`: idle loop, rest pose and peak.
- Builder script: `blender/monsters.py`. Earlier version: `blender/monsters_v2.py`.

## UEFN import test (2026-12-18)
- Grinbat FBX imported with `SkeletalMeshToolset.ImportFile` into `<project>/StealTycoon/Grinbat/` and saved. This was the Beast Train project, because that's what is open in the editor. It produced:
  - SK_Grinbat
  - its skeleton
  - SK_Grinbat_Anim (the idle loop)
  - 14 materials, one per colour slot
- Size: 2.8 m tall with a 5 m wingspan at scale 1. Scale 0.75 is about 2.1 m, a bit taller than the Fortnite mannequin. Picture: `uefn_grinbat_v3.png`.
- **Works:** shape, eyes, teeth, tongue, colours and skeleton.
- **Missing:** the speckle/shading paint (vertex colour 'Col') is ignored, because the imported materials don't read vertex colour. Fix: one master material, BaseColor x VertexColor, with an instance per slot.
- The wings read as flat paper: thicken them and bevel the edges.
- The editor test used temporary lights, because Beast Train's level is a night map. Real look tests need a bright daytime test level.

## UEFN fix (2026-12-18, round 2): what made Grinbat look bad in Fortnite, and the fixes
1. **The paint was lost.** The UEFN import keeps vertex colours (`has_vertex_colors` is true), but they render flat white, so the speckles and shading vanished. I didn't find the cause.
   - **Fix:** `bake_paint()` in monsters.py does a fresh smart-UV atlas, then a Cycles DIFFUSE colour bake (base colour x paint) into `<Name>_paint.png` at 1024 px.
   - In UEFN, `M_Monster` reads the BaseColor from a `Paint` texture parameter. This is how textured Fortnite models normally work.
2. **The material must be flagged `used_with_skeletal_mesh = True`**, or the in-game model shows the grey default material.
3. **Material slot changes:** use `SkeletalMeshToolset.SetMaterial` per slot. Setting `mesh.materials` from Python does not stick.
4. **Renders taken right after a material change show grey** stand-in materials while shaders compile. Wait 45-60 s before rendering.
5. **Night map auto-exposure washes colours out.** For look tests use a temporary DirectionalLight (intensity 3) plus an unbound PostProcessVolume with manual exposure, bias 0. Delete them after.
6. **Detail:**
   - Main bodies use 40x20 sphere segments and eyes 28x14; small parts 18x9. Keeps each monster under 10K tris.
   - Wings are solidified to 0.13 and bevelled, with finger bones and knuckles.
   - `M_Monster` adds a soft Fresnel rim light (Rim 0.5).
- Before/after: `uefn_grinbat_before_after.jpg`.

## Meshy pipeline (2026-12-18): concept -> Meshy -> game model -> UEFN
1. Concept image: ElevenLabs gpt-image-2.5-sunburst, one character, full body, front 3/4, plain grey background (refs/concepts/).
2. Meshy (zaiyh's Pro account): Image to 3D, Meshy 7.5, Ultra 2K, texture on, licence Private. Download the FBX into meshy/raw/<name>/ (gitignored, about 70 MB, 1.85M faces).
3. `blender/meshy_to_game.py <raw.fbx> <raw_texture_prefix> <out_dir> <Name> [tris] [rot]` takes about 30 s. It:
   - decimates to 12K triangles
   - smart-UVs the result
   - bakes colour and a tangent normal map from the high-poly (selected-to-active, cage 0.01, 2048 px)
   - rigs a body bone plus two wing bones (wing weights only where |x| > 0.34 H at wing height, so the ears and feet stay still)
   - adds a 48-frame bob plus flap idle
   - exports to meshy/game/<name>/ (committed)
4. UEFN:
   - import with SkeletalMeshToolset.ImportFile (materials off)
   - colour texture as sRGB; normal texture as TC_NORMALMAP, sRGB off, **flip_green_channel=True** (Blender bakes OpenGL normals)
   - material: `Materials/M_MonsterTex` (Color and Normal texture parameters, Roughness 0.6, Fresnel rim 0.35, used_with_skeletal_mesh), assigned with SetMaterial
5. Test renders right after an import show a low-res texture mip (blurry eyes). Set never_stream on for the render, then off again.
- Result: `uefn_grinbat_meshy_vs_blender.jpg`, `uefn_grinbat_meshy_closeup.jpg`. At 12K triangles the silhouette, face, fur painting, torn ear and wings all survived. The 3D fur clumps are flattened into painted fur, which is visible at the edges in close-ups.
