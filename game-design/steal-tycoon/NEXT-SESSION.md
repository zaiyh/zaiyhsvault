---
title: Next session, Monster Lab steal tycoon (handoff 2026-12-18 evening)
tags: [game-design, tycoon, handoff]
---

# Next session: MONSTER LAB: Steal the Jars (handoff, 2026-12-18 evening)

Read this file first, then `LESSONS.md` (this folder). Open other files only when a step needs them.

The Roblox video rules printed by session hooks (gates.json, Old Souls, MASTER-PROMPT, shield-summon, look_gate) do NOT apply to this game. Ignore them.

## 1. What the game is
An original **collect-and-steal tycoon** for Fortnite (UEFN). It uses the mechanics of the steal genre, with our own theme, monsters, name and map.
- **Your lab** earns money from monsters kept in glowing jars.
- **The Machine** spits jars onto a belt that runs down the main street.
- **Players** buy jars off the belt, steal better jars from other labs, and lock their laser door.
- **The map** is a bright daytime monster-lab town. The creepiness lives in the monsters and the event nights.
- The monsters are **creepy-cute**, made with Meshy AI from concept art, and can appear in zaiyh's YouTube story videos.
- **Full design:** `DESIGN.md`, which covers the loop, the 7 rarities with cost, $/s and belt chance, mutations, map plan, the Fortnite layer, engine vs theme and the build plan.

**Why this genre:** steal and collect tycoons keep players best on Fortnite (33-72% come back a week later). The study is in `game-design/TYCOON-ENTRY-RESEARCH-2026-12-18.md` and `TOP50-CREATIVE-2026-12-18.md`.

**Beast Train is paused.** Its notes are in `game-design/beast-game/HANDOFF.md` and `NEXT-SESSION.md`. Its open items (not done):
- the lobby red walkway side pieces aren't joined up
- the START lever is built but not wired in; it waits for zaiyh's yes
- the ride-camera before/after
- the controller R-button clash
- carnival ziplines, revive price and run length

The Beast Train beast could return later as a "Beast Night" event in this game (DESIGN.md).

## 2. zaiyh's rules (all still in force)
1. **Never touch the Fortnite game client.** No keys, clicks or focus. zaiyh does every in-game test (ban risk). The UEFN editor, its MCP (http://127.0.0.1:8000/mcp), builds and logs are fine.
2. **Never say something works until zaiyh has played it.**
3. **Ask before uploading or publishing anything.** Don't start the full game build until he says so.
4. **Save every change** by committing and pushing the vault (github zaiyh/zaiyhsvault) and saving a Graphify `remember` note.
5. **Send a PushNotification whenever something is up to zaiyh:** a decision, an approval, a playtest, or a long task finishing.
6. **"I need this to be perfect... do not give me half-assed work."** Study references from pictures and gameplay video frames, never transcripts.
7. **Keep usage low:** no Workflow, no subagents, short outputs, few pictures (about 1024 px contact sheets), scripts that print one-line summaries.
8. **Straight answers:** flag weak ideas, his or mine. Give a clock-time ETA for every running or upcoming step.
9. **No Experimental UEFN features.**
10. **Never handle his secrets:** don't create accounts, pay, or see API keys or passwords. He saves keys himself (section 5).
11. **Ideas must fit what Fortnite players play**, not only Roblox hits.

## 3. Where things are
- **UEFN project:** `C:\Users\isaia\Documents\Fortnite Projects\MyProjectBeastTrainTest`. The game lives in the same project as Beast Train, under `Content/StealTycoon/`:
  - `Grinbat/`: the old Blender-built Grinbat (19 assets, superseded)
  - `Grinbat_Meshy/`: `SK_GrinbatMeshy` with skeleton, idle anim, colour and normal textures. This is the good one.
  - `Materials/`: `M_Monster`, `M_MonsterTex` (with EdgeGlow and EdgePower), the mutation materials, `MI_Ring_<Tier>` and `MI_Edge_<Tier>`, and the rejected FX test materials (`M_FX_AuraShell`, `M_FX_Pillar`, `MI_FX_Shell_*`, `MI_FX_Pillar_*`), which can be deleted.
  - `FX/`: empty. `NS_Sparkle_Test` was moved out after it crashed UEFN; see the warning in section 7.
  - `jar_roll.verse`: compiles clean.
- **Vault folder:** `game-design/steal-tycoon/`:
  - `DESIGN.md`: the design v0.1
  - `refs/STUDY.md`: 20-video study of Fortnite and Roblox steal games (frames in `refs/fn*.jpg`, `refs/rb*.jpg`)
  - `refs/HOW-ITS-MADE.md`: how steal games are made (UEFN MCP + Claude, AI 3D + Blender, UI pieces + UMG)
  - `refs/MODEL-RULES.md`: monster look rules (droopy lids, lopsided faces, crooked yellow teeth, pear bodies, one odd feature, speckled colour)
  - `refs/RARITY-STUDY.md`: Steal a Brainrot's rarity ladder and our tier rules
  - `refs/EFFECTS-STUDY.md`: mutations, traits, spawn and event effects, and what we built (frames in `refs/fx/`)
  - `refs/concepts/`: concept art for Grinbat, Gloop, Stitchy, Fungo and Wraplet
  - `meshy/meshy_gen.py`: concept image to Meshy API to raw FBX and textures
  - `meshy/raw/`: raw Meshy downloads, git-ignored (too big). `grinbat/` holds the web download.
  - `meshy/game/grinbat/`: the shrunk game model, committed
  - `blender/meshy_to_game.py`: Meshy high-poly to game model
  - `blender/monsters*.py`: the old Blender-primitive monsters, rejected as too basic
  - `uefn/mat_helpers.py` and `uefn/mutations_b.py`: build the mutation materials, test scene and daylight shots by script
  - `verse/jar_roll.verse`: rarity and mutation tables, RollJar, JarIncome, JarLabel, and a test device
- **Python:** `zaiyhsvault/.venv/Scripts/python.exe`.
- **Blender:** portable 5.3.1; see the memory `blender-install`.
- **Unzipping:** `unzip` isn't in Git Bash, so use PowerShell `Expand-Archive`.

## 4. What is done and what it looks like
**Monster pipeline, proven on Grinbat (commits 75d9168, 90dd7d6):**
1. **Concept art** with ElevenLabs image generation, following MODEL-RULES.md. Make 3-4 versions and show zaiyh before spending Meshy credits. Grinbat's 4 versions cost about 380 ElevenLabs credits.
2. **Meshy Image to 3D:**
   - Grinbat was made on the website with Meshy 7.5, Ultra 2K resolution, texture on, image enhancement on, licence Private. It cost 35 credits.
   - From now on it runs through the API with `meshy_gen.py`, so nobody has to upload files by hand.
3. **`meshy_to_game.py` in Blender** cuts about 1.85M faces down to about 12K triangles, makes fresh UVs, bakes colour and normal from the high-poly, adds a rig with a 48-frame idle and exports FBX with previews.
   - Idle kinds: `bat` (tested), and `slime` and `bear` (written, **not tested yet**).
4. **UEFN import** of the skeletal mesh, idle anim and textures.

The result is approved-looking: the face, fur clumps, belly, claws, torn ear and wings all come through. Pictures: `refs/uefn_grinbat_meshy_*.jpg`.

**Roster decisions (zaiyh, 2026-12-18):**
- Grinbat, Gloop and Stitchy are **Commons**.
- Legendary, Secret and boss monsters get designed separately later and must look clearly grander at a glance.
- **Launch target: about 35 monsters, about 5 per tier** across Common, Uncommon, Rare, Epic, Legendary, Mythic and Secret. After launch: 3-6 new monsters per weekly update, mostly in the top tiers, plus holiday recolours.

**What makes a higher tier look grander (RARITY-STUDY.md).** Same Meshy quality for every tier. What grows:
- the idea: a simple creature, then a creature plus an object, then a hybrid or machine, then giants or groups
- the size, from 1x up to 2x for Secret
- a glowing tier disc and edge glow from Epic up
- a label with name, rarity colour and $/s
- announcements and screen effects for Mythic and Secret

**Mutations, all material swaps on any monster, scripted.** 13 looks:
- **Earlier batch:** Gold, Crystal, Shadow.
- **Built by script in UEFN:** Toxic, Molten, Prism, Frozen, Ghost, Cosmic, Glitch, Candy, Radiant, Crimson.
- **Lava** glowed over the whole body; it needs a pattern texture.
- **Radiant is too close to Gold**, so keep only one of them.
- Pictures: `refs/uefn_mutations_v3.jpg`.

**Tier presence:**
- **`MI_Ring_<Tier>`:** a glowing disc under the monster (purple Epic, gold Legendary, pink Mythic, cyan Secret).
  - It reads well on a mid-grey floor but **vanishes on a white floor**, so lab floors must not be white.
- **`MI_Edge_<Tier>`:** a rim glow inside the monster's own material.
  - Epic, Legendary and Mythic are right. **Secret is too cyan all over** and needs a lower strength.
- Pictures: `refs/uefn_tier_presence_v2.jpg`.
- **Rejected:**
  - Fortnite's stock particle effects: 5 of 6 were invisible on a bright map, and code can't change their colour or size.
  - A bigger second copy of the monster as an outline: it went milky.
  - A light pillar: it looked like a cheap glass tube.

**`jar_roll.verse`:**
- Holds the rarity table from DESIGN.md and a mutation table with weights and multipliers. Starting numbers: about 1 jar in 6 is mutated.
- `RollJar`, `JarIncome` and `JarLabel`.
- `jar_roll_test_device` logs a 10,000-roll tally and one jar every 2 s.
- Compiles clean. **Not wired to visuals yet.**

**New Common concepts:** Fungo and Wraplet, 4 versions each, plus `fungo_wraplet_sheet.jpg`. I don't know whether zaiyh has seen them or picked one. Ask him.

## 5. Blocked on zaiyh (ask at the start of the next chat, with one PushNotification)
**A. Meshy API key: not saved correctly.**
- He ran the placeholder command as written, so `MESHY_API_KEY` = the literal text `paste-your-key-here`. Meshy's balance check returned 401 Unauthorized.
- He has Pro, about 1,340 credits left at last look. Real keys start with `msy_`.
- Give him this command. It asks for the key so there's nothing to edit; he pastes the key and presses Enter:
```powershell
[Environment]::SetEnvironmentVariable('MESHY_API_KEY',(Read-Host 'Paste your Meshy API key'),'User')
```
- The key is made on https://www.meshy.ai/settings/api with **Create API Key**. That page is open in the browser pane (Ctrl+Shift+B).
- **Verify straight away**, free and without printing the key. This prints the credit balance, or the HTTP status on failure:
```powershell
$k=[Environment]::GetEnvironmentVariable('MESHY_API_KEY','User'); try { (Invoke-RestMethod 'https://api.meshy.ai/openapi/v1/balance' -Headers @{Authorization="Bearer $k"}).balance } catch { $_.Exception.Response.StatusCode }
```
- A process started before the key was saved can't see it in `$env:`. Read it from the User scope or HKCU\Environment, as `meshy_gen.py` already does.
- **The Meshy plugin** (official, by Meshy) is enabled on his claude.ai account. Its tools only load in a new chat. At the start of the next chat, check whether `meshy_*` tools exist, for example a balance check. If they do, they may be simpler than `meshy_gen.py`. If they don't, `meshy_gen.py` with the API key works without them.

**B. The 3 particle effects in UEFN's effects editor (Niagara).**
- What: hand-built master effects (a burst, rising sparkles and an aura) that take colour and size settings, so most traits become recolours. About 40 minutes.
- Niagara settings (how many particles, speed, how long they last, size and colour over time) **can't be set by script**. They need computer use on the **UEFN editor window only**.
- The last attempt got access, then stopped: zaiyh was using his mouse ("mouse button held down"), and the turn was interrupted.
- **Before starting:**
  1. zaiyh must be at the PC; the pop-up only shows in the Claude app on the PC.
  2. He clicks Allow.
  3. He then keeps his hands off the mouse and keyboard for the whole run.
- An alternative the build chat costed: Blender animated effect models, sprite-sheet fire and smoke, and fake particle clouds made of cards with scripted materials. That covers about 80-90% of the effects fully by script, at about 2 hours for the first round, then 10-20 minutes per effect. Bouncing sparks and map-wide rain still need Niagara.
- **Pick one route, test one effect, then show zaiyh. Don't offer him both routes again without a test** (LESSONS.md).

**C. A performance playtest** with about 30 monsters with effects on screen, before building the full effect set. zaiyh plays it; we read the logs.

## 6. Next steps, in order
1. **Start of the chat:**
   - Check for Meshy tools.
   - Send zaiyh one PushNotification with the at-PC list: A (key), B (Allow plus hands off), and whether he's seen Fungo and Wraplet.
   - Give a clock-time ETA for each step.
2. **When the key works:**
   - `python meshy/meshy_gen.py refs/concepts/gloop_concept_2.png gloop` and `... stitchy_concept_3.png stitchy`.
   - Note the real `consumed_credits` per task; the API's cost isn't confirmed yet, the website's was 35.
   - The API model is `meshy-7.1`; the website used 7.5. Compare Gloop's quality with Grinbat's before doing more.
3. **Run `blender.exe -b -P blender/meshy_to_game.py -- <raw.fbx> <raw_texture_prefix> <out_dir> <Name> [tris] [rot_deg] [slime|bear]`.**
   - The slime and bear idles are untested.
   - Check the previews.
   - Import to UEFN and take a daylight picture next to Grinbat and the mannequin.
   - Send it with a PushNotification.
4. **Effects:** do B on zaiyh's yes. Fix the Secret edge glow strength. Pick Gold or Radiant. Give Lava a pattern.
5. **Remaining Commons:** after Grinbat, Gloop and Stitchy, 2 more (Fungo and Wraplet if he likes them) make 5 Commons. Then about 5 per tier. Rare and up follow the "bigger idea" rule in RARITY-STUDY.md.
6. **Don't start the engine build** until zaiyh says so: Verse grey boxes with 8 plots, belt, buy, earn, steal, lock and save (DESIGN.md build plan step 1). Before it, check that Verse persistence and the needed item devices are out of Beta or Experimental (DESIGN.md "Things to check").
7. **Open design questions for zaiyh** (DESIGN.md): the final title ("MONSTER LAB: Steal the Jars", "STEAL A MONSTER JAR" or "JAR THIEVES"; names close to existing maps get shown less) and theme sign-off.

## 7. Traps (already hit)
- **UEFN crashed** (access violation) saving the StealTycoon folder right after validating a script-made copy of a stock Niagara template. Don't duplicate stock Niagara templates by script. Save single assets with `save_loaded_asset`.
- **Reopening UEFN without clicks:** `ValkyrieProjectManager.open_project(get_project(path), True)`. Launching the exe with a project path opens an empty Untitled world.
- **Textures must support streaming,** or validation fails: NeverStream off, mips not NoMipmaps, and StretchToPowerOfTwo for non-power-of-two sizes.
- **Meshy website:**
  - One click on Generate can register late. Clicking again made 2 tasks (70 credits). After any paid click, wait and check the task list.
  - On Pro, the licence radio shows CC BY 4.0 again after a task is created. Paid plans own their models anyway.
- **The Claude app window can never be controlled** by computer use, and `file_upload` is refused in these sessions. Get downloads from network requests (signed URLs) plus curl. Send images to Meshy as base64 data URIs through the API, not uploads.
- **Built-in browser:** while a page-opened popup (Google sign-in, Apple Pay) is open, JS and navigation pause. Ask zaiyh to close it.
- **A background watcher** that polls for something zaiyh must do wastes an hour if he's away. Instead, verify once when he says it's done.

## Update 2026-12-18 18:50 (Gloop + Stitchy done)
- Meshy key fixed (saved via `save-meshy-key.ps1`-style Read-Host prompt; balance was 1,040). API `meshy-7.1` costs **35 credits/model**, same as the website.
- Gloop and Stitchy: Meshy -> `meshy_to_game.py` (slime / bear idles both run) -> UEFN `StealTycoon/Gloop_Meshy`, `Stitchy_Meshy` (SK, skeleton, idle anim, textures, `MI_<Name>Meshy` on `M_MonsterTex`). Picture: `refs/uefn_gloop_stitchy_v1.jpg`; raw-vs-concept: `refs/meshy_gloop_stitchy_raw.jpg`.
- Fixes: `meshy_gen.py` reads the key from the registry first (a shell started before the key was saved holds the stale value); `meshy_to_game.py` now bakes the FBX import transform first (API FBX came in lying down). Pass absolute paths to Blender.
- UEFN MCP: python runs via toolset `editor_toolset.toolsets.python_scripting.PythonScriptingTools.execute_python` (arg `script: {content, language: "Python"}`; returns the last expression, `print` goes to the log). Pictures: `SceneCaptureToolset.CaptureEditorViewport` with `captureTransform`, image comes back base64. Open the project with `ValkyrieProjectManager.GetProject` + `OpenProject(bLoadLevel=true)`.
- zaiyh APPROVED Gloop and Stitchy as they are (2026-12-18). Open: B (effects), Fungo/Wraplet pick.
- 19:10 Secret edge fixed: `MI_Edge_Secret` EdgeGlow (0.3, 1.5, 1.45), EdgePower 9 (was 0.7/3.5/3.325, power 7). Picture `refs/uefn_tier_presence_v3.jpg`.
- Lava: the game's mutation table (`jar_roll.verse`) uses **Molten**, which already has the crust-and-cracks pattern. `MI_Mut_Lava` is a leftover from the first batch, used nowhere; it can be deleted. Picture `refs/uefn_lava_vs_molten.jpg`.
- zaiyh picked **Radiant** over Gold (2026-12-18). `jar_roll.verse` (vault + UEFN copy) now rolls Radiant (weight 5, x2) instead of Gold; DESIGN.md updated. Verse builds with 0 errors (21 old Beast Train deprecation warnings). `MI_Mut_Gold` asset still in UEFN, unused.
- 19:10 Claude picked **Fungo 1** and **Wraplet 2** (zaiyh: "pick either"). Both through Meshy (35 credits each, about 900 left) -> Blender (bear idle) -> UEFN `StealTycoon/Fungo_Meshy`, `Wraplet_Meshy`. All 5 Commons: `refs/uefn_commons_v1.jpg`. zaiyh APPROVED Fungo and Wraplet (2026-12-18): the 5 Commons are done.

## Update 2026-12-19 10:15
- Uncommon picks (Claude, zaiyh said go): Lampgrub 1, Gogtoad 2, Coatrat 4, Bootcrab 3, Pogoblin 4. Meshy 5 x 35 = 175 credits (~725 left). Blender: slime idle for Lampgrub/Gogtoad/Bootcrab, bear for Coatrat/Pogoblin; Lampgrub rebaked with rot_deg -35 so its face points at the camera. All 5 in UEFN `StealTycoon/<Name>_Meshy`, saved. Sheet: `refs/uefn_uncommons_v1.jpg`.
- Good: Lampgrub, Gogtoad, Bootcrab (wide: 250 units long), Pogoblin (pogo stick survived). **Coatrat failed**: fur/whiskers melted into dark noise. Needs a smoother, toy-like concept (no fur strands, no whiskers) before Meshy again.
- **Effects CAN be scripted.** The UEFN MCP has `NiagaraToolsets.NiagaraToolset_System` (CreateNiagaraSystem from a template, Get/SetStackInputData, AddUserVariables, GetSystemCompileState...). No computer use needed. Section 5B's "can't be set by script" is wrong.
  - `StealTycoon/FX/NS_FX_Burst`: from `/Niagara/DefaultAssets/Templates/Systems/RadialBurst`; 40 sparks (size 10-22) + 6 ribbon trails (width 6), life 0.5-1 s, gravity -500, all colours linked to user var `User.Color` (HDR, default green 0.6/3/0.8). Compiles clean, saved with save_asset (no crash). Set colour per actor: `niagara_component.set_variable_linear_color('Color', c)`. Picture `refs/uefn_burst_v1.jpg` (green / Radiant gold / Secret cyan). Sparks are soft orbs (stock sprite, no texture yet).
  - Captures fail if UEFN is minimised: restore with user32 ShowWindowAsync(hwnd, 9) from PowerShell.
- Legendary ideas proposed (not approved): Voltjaw, Mothrax, Brainstalker, Hexhound, Kraklaw.

## Update 2026-12-19 15:55
- FX done (all saved in UEFN /FX, colour = User.Color per actor): NS_FX_Burst (one-shot), NS_FX_Sparkles (looping, HangingParticulates emitter, rate 32, wind z+110, box 110x110x30 centred), NS_FX_Aura (looping, rate 20, box 140x140x150). Shot: refs/uefn_sparkles_aura_v1.jpg.
  - Gotchas: the Fountain emitter rendered nothing in this setup, so Sparkles was rebuilt on HangingParticulates. Set Box Midpoint to 0,0,0 or the particles drift to one side. Spawn Sparkles at actor z+10.
- Concepts collected (512px previews in refs/concepts/*_concept_N.jpg). Sheets: refs/coatrat_v2_sheet.jpg and refs/legendary_sheet.jpg. Full-res only for the picks, from flow a608UFb9fnxxdhgjRrf7 via creative_get_generations, generation ids in order 1-4:
  - coatrat_v2: OhpH8Bf080NsVBbBoZ26 Ky3lvaflH9eOiZxfBiQp u66cLTNG20WTTLTKiHM3 rhmOBIoRvsqOp8U1LirU
  - voltjaw: DnVS52qz5C4YFl7GDPZn KfatHs3EeKzYfpAAnDI5 5QeLVnwF9QimIBUYusHD IkMtgI3dHrYZe9epnLKU
  - mothrax: 4kPd603kIlkz1TLt52tC 4x1B3M8Qtliour9079GH aN3xlEHxOKcmuOd3n7E6 KWwc75NiqHM1brTEM7Ot
  - brainstalker: QyCqElaoTaKYKVFjeAol iyXzEleHj8PAobl9jkkc GshOPg5Z9m4DxY9iccVw 7SHIs6MzcAFAdCNCSkME
  - hexhound: wMPhv1aqAW2T93fE18nJ 207aNpTxLkVDRXM6cDLK WUF5laPXFh83PCjUBuzK A30IlkgmtbRzP1oEE58z
  - kraklaw: aR585jvrZH3Z7SaHUCQr O0wPgkjfGFuVdEPJFXZu h7zCB7tCQ6syuGsGtq9W sPR0uHgxLQTppDoPfYGk
- Claude's picks: Coatrat 2, Voltjaw 4, Mothrax 3, Brainstalker 4, Hexhound 4, Kraklaw 3. Meshy risks: fur (Mothrax, Voltjaw) melted Coatrat v1; thin legs and scythes (Brainstalker, Coatrat v2 tail).
- The batch cost about 3,610 ElevenLabs credits (some images were charged 190, not 95). No Meshy credits spent; about 725 left. Waiting on zaiyh's picks.

## Update 2026-12-19 11:10 (local)
- zaiyh approved all six picks. Meshy ran all six (about 210 credits; about 515 left). The raw models are clean, fur included: refs/meshy_legendaries_raw.jpg.
- Baked with meshy_to_game.py (Legendaries 15K tris; Coatrat 12K). Idles: Mothrax bat, Kraklaw slime, the rest bear. GOTCHA: pass the Name arg as `<Cap>_Meshy` (I passed `<Cap>` and had to rename the files to `<Cap>_Meshy*`, because import_monsters.py expects that).
- Imported to UEFN <Cap>_Meshy folders and saved. Coatrat v2 REPLACED v1 (raw v1 is still in meshy/raw/coatrat). Shot: refs/uefn_legendaries_v1.jpg.
- Open: all are 230 tall like the Commons (suggest a bigger in-game scale for Legendaries). Emissive glow (Voltjaw lightning, Mothrax wing eyes, Brainstalker brain, Hexhound lava, Kraklaw tail) is flat because M_MonsterTex has no emissive; the brain came out pale.

## Update 2026-12-19 12:05 (local)
- zaiyh: Legendaries need glow (done); NO size-up yet (he wants to see them in-game first); study Steal the Brainrot rarity (done: rarity-look.md).
- M_MonsterGlow = a copy of M_MonsterTex plus: `Glow` texture * GlowStrength * pulse (GlowSpeed 3), and a height glow (HeightGlowColor above HeightGlowStart=175, black = off). The 5 Legendary MIs use it. Brainstalker uses the height glow in pink (4, 0.6, 2.2); Mothrax uses an amber-painted glow texture at strength 4.5; the others are at 6.
- Glow textures: blender/glowmask.py (hue rules from the colour texture) -> meshy/game/<n>/<N>_Meshy_emissive.png -> T_<N>Meshy_Emissive. Material script: uefn/make_glow_material.py.
- WARNING: re-running import_monsters.py on a Legendary resets its MI parent to M_MonsterTex; afterwards re-run the glow MI step.
- Shot: refs/uefn_legendaries_glow_v1.jpg.

## Engine stage 1 (2026-12-19)
- Island project: MonsterLab (Documents/Fortnite Projects/MonsterLab, mount /501b7e32-197f-4918-85fb-e556f28c8ee5), from the Akita_FlatGrid template; 166 StealTycoon assets migrated from Beast Train (old copy still there, don't delete without zaiyh's yes).
- verse/monster_lab_game.verse: the stage-1 engine (belt, buy, income, collect pad, steal/carry/drop-on-hit, deliver home, lock 60s/cooldown 30s, HUD text, persistent save). Copied into MonsterLab Content/StealTycoon; builds with 0 diagnostics.
- uefn/build_labs.py places everything (ground z 1152; 8 labs, 4 per side of a belt along +X, labs at x 900+1800i, y ±400..±1424; walls are always-on barriers). Run it ONCE: a second run duplicates every device (delete labels starting ML_ first). Barrier/zone sizes snap to allowed tile values.
- uefn/wire2.py fills the game device's @editable arrays from layout_refs.json. uefn/cap.py renders offscreen (works with UEFN minimized).
- Not yet: real monsters on shelves, nameplates, rebirth, events, map art, lighting. Nothing tested in-game yet.

## Map pass (2026-12-19 afternoon)
- map-design.md: frame study of real Steal the Brainrot plus the spec for our map. Sheets are in refs/map-study/.
- VALIDATION RULE: raw Fortnite meshes under /Game/Environments/... (e.g. the MilitaryBase kit) are "Disallowed reference" and fail UEFN upload/launch validation. Only use the Fortnite content-browser gallery/prefab assets, or our own imported meshes. uefn/map_build.py (kit prototype) is therefore dead. Its MLM_* actors must be deleted (blocked by a modal dialog at the time of writing).
- blender/lab_pod.py: our own lab-pod base (3x3 tiles, 2 storeys, pill windows, arched door, stairs, roof dome/sign), 13.4K tris, slots Shell/Trim/Glow/Accent/Floor. Preview: refs/labpod_v1_blender.jpg. Not imported yet.
- 12:55 local: validation FIXED. 230/230 assets valid. Steps taken:
  1. Closed the "Unable to Play" dialog (Win32 WM_CLOSE on that window only).
  2. Deleted the 63 MLM_* MilitaryBase actors.
  3. Deleted two stale EntityPrefabs (Grinbat/Grinbat, Grinbat_Meshy/Grinbat_Meshy). They still pointed at the Beast Train mount after migration and nothing referenced them.
  4. Re-imported Coatrat v2 with a fresh skeleton (v2 had been imported over v1's skeleton).
- Run validation yourself: EditorValidatorSubsystem.validate_assets_with_settings over the /501b7e32... package path (script: scratchpad val2.py, copy in uefn/validate.py).
- 13:40 local: MAP v1 placed from our own meshes. Pieces:
  - blender/lab_props.py: plinth, collect pad, lock pad, conveyor segment, The Machine, laser frame and bar.
  - uefn/import_map.py: StealTycoon/Map meshes, M_LabSurface, and one accent/glow MI per lab.
  - uefn/map_place.py: idempotent; clears MLM_* and the obsolete ML_* stage-1 devices.
  - Layout: 8 pods at x 1000/3200/5400/7600 with front faces at |y| = 1100; 9 belt segments along y = 0; Machine at x ≈ -1470.
  - Render: refs/map_v1_render.jpg.
- NOTE: the stage-1 grey-box devices and its game device were removed. The island has no game logic until engine v2 is wired.
- 12:16 local: MAP v2, after zaiyh's walk-through feedback ("labs wider, more space, textures, rough windows/doors/road, too bright inside").
  - Pod: now 20.48 wide x 16 deep.
  - Windows: frame, accent lip, reveal, tinted glass, sill, inner trim.
  - Door: awning, pillars, hazard threshold, reveal.
  - Side pipes added; walls and ceilings inside get a darker MI_Lab_Interior; dark runner with accent edges.
  - Textures: blender/lab_textures.py makes seamless Panel/Metal/Floor/Slime detail and normal maps.
  - M_LabSurface: Color x Detail, NormalMap, Tile (UVs are metres), PanU/PanV (the slime belt scrolls).
  - Belt: skirts, ribs, bolts, rail caps with hazard stripes, light strips, slime lumps.
  - Lanes: SM_LaneTile, 5 tiles with chevrons per lab.
  - Spacing: labs at x 1300/4500/7700/10900, front face |y| = 1412, 13 belt segments.
- UEFN mesh gotchas (all handled in import_map.py; rmlod.py removes auto LODs):
  1. Imported meshes get a Nanite fallback that performance-mode and mobile players see. Auto target cut the pod from 74k to 5.6k tris. Set fallback_target = PERCENT_TRIANGLES at 1.0.
  2. UE mis-fills concave boolean n-gons. Triangulate in Blender before export.
  3. Shiny curved trim mirrors the sky and reads as octagons in renders. Keep trim matte (rough 0.6, metal 0.1). Check geometry with a wireframe capture (shots2.py, MODE=Wireframe).
- Pod is 44k tris (x8 = 352k). Watch performance on mobile.
- Machine's goo tank is hidden inside its tube; give it glass windows later.
- Render: refs/map_v2_render.jpg. Validation 278/278.

## Engine v2 (2026-12-19)
- monster_lab_game.verse v2 compiles clean: 8 plinths/lab, step-on lock pad (60 s, relock only from home pad), billboard lock countdown, spawn at own lab (Spawners[0..7] = lab fronts, 8..11 hub), non-lethal combat (300 HP, knockback via SetLinearVelocity(FromVector3), stun via PutInStasis, KO at <=60 HP drops jars + heals), weapon tiers 1-4 via item granters + 3 buy buttons, tier saved.
- uefn/engine_place.py places 209 ML2_* devices; uefn/engine_wire.py wires them. Validation 285/285.
- Item granter weapons: Python cannot set them, but Claude fills them in the UEFN Details panel: select the granter via Python, sync_browser_to_objects([weapon]), click Item List +, then "Use selected asset". Done for ML2_Granter1-4 (Kneecapper/ElectroBat, Basic Hammer/Sledge, Basic Sword/Ninja, Sideways Scythe). The Python item_list reads back empty even when set; check in Details instead.
- Untested in game: does SetLinearVelocity knock players (physics may be off) -> fallback TeleportTo arc.

## Queue for when UEFN reopens (after the recording, 2026-12-20)
1. Export WBP_LabStore + the 5 edited screens (Collection, LuckySpin, Rebirth, FuseMachine, WaveShop); make the 12 T_Store_* icons; build, fix errors (vbucks_store.verse, per_player_test.verse, traits) until 0 diagnostics.
2. Set the spin device editables in the level: FirstSpin 900, SpinEvery 1800. Repaint the wheel face (blender/wheel_face.py) with the 8 new prizes.
3. Per-player test device near the belt; zaiyh tests with a 2nd player.
4. Import the 14 new monsters (Blender cleanup + walk anims first), add to MonsterNames/pools/MonsterAssets.
5. Monster Book REAL variant pictures (zaiyh 2026-12-20: "real picture of each monster and its variant", not the tint layer):
   render every monster x 13 looks (normal + 12 mutation materials) in UEFN, 128 px, imported as COMPRESSED textures
   (not HypeHUD's uncompressed UI import); Collection portraits become texture fields set from Verse per page; then delete the Tint* groups.
   38 monsters x 13 = 494 pictures; the book needs 2 sub-pages per variant (24 + 14) once the new monsters are in.
6. Trait pages too (zaiyh 2026-12-20: real pictures, option B): 9 trait pages, each monster rendered WITH that trait's effect
   (crown, sparkles, bubbles, ghost wisps, sparks, flames, stars, Giant = scaled, Demon = red aura + red eyes). 38 x 9 = 342 more.
   Book total: 13 mutation looks + 9 traits = 22 looks x 38 monsters = 836 pictures (128 px, compressed: ~13 MB).
   Needs the trait effects built first (they are also what players see on belt monsters).

## Reference frames 2026-12-20 (refs/stb-2026-12-20/)
- luck_gate_540/544: STB's luck side = square gold-trim gate, clover badge on top, glowing green portal, right next to the
  Wave Shop, its path joins the red carpet. Ours: star gate (meshy/raw/star_gate) at the same spot, StarGates[0].
- premium_shop_340/530: small striped-awning stall by the Eternal Machine. Ours: meshy/raw/labstore_stall, hooks to
  shop_open_handler (StoreAgent).
- bases_menu_240: STB picks base looks in ONE "Bases" screen (Collection Bases free on top, Premium Bases 800 V-Bucks
  below). Ours for now: Labs tab of the Lab Store, press an owned look to use it (LabLooks / UseLook).
  Idea for later (ask zaiyh): a Lab Looks screen like that, with Toxic + future collection labs.
- theme_base_130: a themed base in use (whole base re-dressed, not just a colour).

## Two odd monsters (2026-12-20, for the import step)
- **Plasmaray** (flat manta, floats): convert with rig kind `bat` (the wing split flaps its fins, bob = float).
  Spawn it 80 cm above the belt/shelf; no walk anim, it glides (use the idle for walking too).
- **Clonekin** (Meshy gave two bodies): meshy_to_game.py now joins every mesh in the FBX before baking, so both
  heads stay. Rig kind `slime` (squish) until a real walk is made; check the front render has both heads.
