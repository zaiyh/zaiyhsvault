---
title: Beast train handoff
tags: [game-design, beast-game]
---

# Beast train: handoff (2026-12-16)

Start here to continue. Game design only: the Roblox Studio video rules do not apply. Back to [[Vault/Game Design|Game Design]].

## The goal right now
zaiyh wants proof the game CAN be built in Fortnite before anything real is made. He approved a rough grey-block test ("Download what you need to download, then start the test"). He has not approved building the full game. The test is throwaway.

## The game
- Co-op. Players ride a train chased by a giant beast. Each stop is a different small world: grab seeds, get back before the doors close. The beast is bigger at each stop. Seeds are kept between games.
- **While riding:** the giant outside is scripted and can't catch anyone.
- **At stops:** he is a real computer-controlled enemy who can catch you.
- **Late stops, if a giant can't walk properly:** he reaches in and smashes marked spots, with a warning first.
- **Caught (zaiyh decided 2026-12-16):** a caught player can be revived by a teammate within about 30 seconds. If no one revives them, they are out until the next stop or checkpoint, then come back. Not decided yet: whether a caught player drops their seeds.
- Original beast, name, worlds and art. No Hulk name, look or stand-in. No final name yet.

## Done
- UEFN 44.00 is installed (Fortnite lives in `D:\Fortnite`). zaiyh accepted Epic's terms himself.
- Project: `C:\Users\isaia\Documents\Fortnite Projects\MyProjectBeastTrainTest` (Blank template).
- `Content/train_test_device.verse` compiled: "Built successfully". Copy: `game-design/beast-game/test/train_test_device.verse`.
- 2026-12-16 11:04: device placed in the level (saved) and the session launched. First played run, 1 player, nobody at the keys. Log lines (UnrealEditorFortnite.log, `LogVerseFramework: : BT|...`; the Fortnite client log has none):
  - `BT|TELEPORT lap=1/2 to=TRAIN moved=1 of=1` and `to=STOP moved=1 of=1`
  - `BT|RIDE lap=1/2 biggest_drift_cm=0.000000` (an idle player stood on the code-built floor without falling or sliding)
  - `BT|SEEDS new player`, then `now=1`, `now=2`
- Nobody has looked at the scenery moving yet: the Fortnite window needs its own computer-use grant (`fortniteclient-win64-shipping.exe`), and that card was not answered. Fortnite also steals focus from the editor, so the editor can't be clicked without that grant.

## Next steps
1. DONE: device in the level, session launched.
2. DONE 2026-12-16: ended the session (session menu ⋮ > End Session) and launched again. Run 1 reached `SEEDS now=5`; run 2 printed `SEEDS new player`. Saved seeds do NOT survive a restart of a UEFN edit session. Next: check on a private version (uploads to Epic: ask zaiyh first).
   - Fortnite is now windowed: `%LOCALAPPDATA%\FortniteGame\Saved\Config\WindowsClient\GameUserSettings.ini` `FullscreenMode=2` (backup `GameUserSettings.ini.bak-fullscreen`). Fortnite reset the resolution to 1920 but kept windowed.
   - Don't kill the Fortnite process during a session: the editor then fails with "Failed to Generate Exchange Token" and the session must be ended and launched again.
3. Read the log lines that start with `BT|`: `TELEPORT` (moved should equal of), `RIDE` (biggest_drift_cm near 0 only if the player stands still), `SEEDS`. If they aren't in `UnrealEditorFortnite.log`, check UEFN's Output Log and the Fortnite client log.
4. Look at it too: is the scenery smooth, does the train feel like it moves, any shaking? zaiyh judges the feel.
5. Seeds: leave, rejoin, and check `SEEDS loaded=` is not 0. Playtest settings may reset saved data, so confirm on a private version.
6. Two players on the train. zaiyh can probably find someone to play (2026-12-16); waiting on a time.
7. Write the beast test (below), at 1x, 2x and 4x size.
8. Memory calculation under 300 MiB, then a private version code on a second device. Making a private version uploads the project to Epic: ask zaiyh first. Never publish publicly without his yes.
9. Fill in the results table. The pass rules are in [[game-design/beast-game/can-it-be-built|Can it be built?]].

| Test | Result |
|---|---|
| 1. Still train, moving scenery, 2 players | partly: 1 idle player stood on the floor, 0 cm drift over 7 laps. Scenery seen moving past the train in frames 6 s apart, and it keeps looping (test/shots/ride-2026-12-16.jpg). Smoothness/feel: zaiyh to judge live. 2 players not run |
| 2. Beast chases and catches | passes for 1 idle player (played 2026-12-16 after a UEFN restart): caught at 1x after 12.0 s, 2x after 11.4 s, 4x after 10.3 s; avg 1.3 m/s; 0 stuck. Running player and 2 players not run |
| 3. Beast at 2x and 4x | NPC sizes blocked by Epic bug; replaced by the Blender giant at 4x, which spawns, walks and catches (see "Blender giant") |
| 7. Caught, 30 s revive, back at next stop, drops half their seeds | not written |
| 4. Teleport everyone | passes for 1 player (moved 1 of 1, 4 teleports). Recheck with 2 |
| 5. Seeds saved | counting works (up to 5). Restarting the edit session reset them to new player. Must recheck on a private version |
| 6. Memory and private version | not run |

## Beast does not move (FIXED 2026-12-16: restarting UEFN)
Fix: after UEFN was closed and reopened, the navmesh showed green (shots/navmesh-green-2026-12-16.jpg) and every walk worked. Cause unknown; the session had been running for hours with many pushes. If NavigateTo says `invalid` again, restart UEFN first.
Old notes:
Setup in the level: 3 NPC Spawners (BT Beast, 2x, 4x), each with Enabled at Game Start OFF. The device calls Enable() then SpawnAt() each stop, and Disable() after. Island Settings: Debug + Navigation ON. One Guard Spawner placed, switched OFF.
What was ruled out, by playing:
- SpawnAt on a switched-off spawner returns nothing. Fixed: Enable() first. Beast now spawns at the stop in 0.1-0.2 s.
- Teleporting the beast (Epic bug FORT-914617): it is no longer teleported, still `invalid`.
- No floor: the 4 Grid Planes cover +-128 m, Use Auto Navmesh Flags on.
- Navigation Modifier added to all three definitions (Always Generate Navigation on, 50 m radius): still `invalid`.
- A Guard Spawner on the island (Epic: navmesh only builds with a creature, wildlife or guard spawner): still `invalid`.
- No green navmesh shown in play with Island Settings Debug + Navigation on.
- Project Settings > Experimental Access has no navigation toggle (only animal meshes and sense components), so that is not it. Nothing was ticked there: any tick makes the project unpublishable.
Next to try, in order:
1. Read the probe lines `BT|PROBE point_nav` (walk 3 m to a fixed point) and `BT|PROBE old_nav` (old `navigatable` API): already in beast_behavior.verse, not yet played because UEFN logged out.
2. Type the definition as Guard instead of Custom to see if a stock NPC walks here.

## Beast test plan
- NPC Character Definition: type Custom, Cosmetic Modifier > Character Look > Custom Character, our own Blueprint with a Skeletal Mesh, plus an Anim Preset.
- A script based on `npc_behavior`: loop, find the nearest player, then `GetEntity[]` > `GetComponent[npc_actions_component]` > `NavigateTo(MakeNavigationTarget(Player), ...)`.
- `MovementSpeedMultiplier` is limited to 0.5 to 2.
- For code-made cubes, check `CanAffectNavigation`, or the beast may not path around them.
- Can't be published (Experimental): custom outfits on NPCs, Scene Graph Animation, Scene Graph Navigation.

## Useful facts
- Exact code reference for this version: `C:\Users\isaia\AppData\Local\UnrealEditorFortnite\Saved\VerseProject\MyProjectBeastTrainTest\Digests\BuiltIn\` (Fortnite, UnrealEngine and Verse `.digest.verse`). Search it instead of guessing.
- Editor log: `C:\Users\isaia\AppData\Local\UnrealEditorFortnite\Saved\Logs\UnrealEditorFortnite.log`.
- New Verse files go in the project's `Content` folder, then press Compile Verse.
- Code can build shapes with `/UnrealEngine.com/BasicShapes` cubes. `/Verse.org/SpatialMath` uses Forward, Left and Up, not X, Y and Z.
- UEFN has a Python box at the bottom that runs `"path/to/script.py"`. Our script could not place the Verse device with `spawn_actor_from_class`, so drag it in.
- The project also has `Saved/bt/` with two leftover helper scripts. Safe to ignore.

## Blender giant (works, 2026-12-16)
The beast is now a Blender giant walked by Verse, with no NPC. zaiyh's call: build in Blender whatever is easier there.
- `blender/giant.py` builds the greybox giant (skull body, 4 legs of thigh + shin; about 7.8 m tall, 4x a player) as 3 FBX parts in `blender/out/`, plus `preview.png`. Run it with `blender.exe -b -P giant.py -- <out_dir>`.
- `blender/import_giant.py` imports them into UEFN (paste its path in the Python box). The project content root is `/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e`, not `/MyProjectBeastTrainTest`. Verse sees them as `Giant.SM_Giant_Body` etc. (mesh_component).
- `test/walker_giant.verse` builds the parts as Scene Graph entities and walks them: turns toward the nearest player within 60 m, moves at `GiantSpeed`, and swings the legs procedurally. Static meshes and Scene Graph transforms are production features, so it can be published.
- `train_test_device` has `UseGiant` (on). The old NPC path is kept as `RunNpcBeast`.
- Played: the giant spawns 15 m from the players, walks at 1.2 m/s and caught the idle player after 12.7 s at 3.4 m (catch radius 3.5 m). Frame: `test/shots/giant-greybox-ingame-2026-12-16.jpg`.
- Known: it walks through blocks (the legs pass through them), the colours import washed out, and the feet slide a little. Not tested yet: a running player, 2 players, and speeding up on sprint or noise.

### Giant model spec from zaiyh's references (2026-12-16)
Sources: `refs/beast-01-skull-walker-highway.jpg` (the look) and `refs/beast-video-01-screenrecording.mp4` (frames in `refs/frames-video-01/`; a Roblox "giant spider escape" short, used for the movement only). The model must be our own original creature in this style, not a copy of that game's spider.
- Body: a hunched, ribby torso held high, about 4x player height (zaiyh's size cap for now).
- Head: a skull with big dark eye sockets, a long open jaw and long fangs. In the video the head is long and narrow and drops down to the player's level to look at them.
- Limbs: six long, thin, many-jointed limbs (4 legs plus 2 front "arms" ending in claws), with knees arching high above the body.
- Surface: ropey, stringy tendon strands running along the limbs, pale blue-grey bone, with a slightly wet sheen. It needs real textures (colour, bumpy surface detail, roughness), not the washed-out FBX default material.
- Mood (zaiyh, 2026-12-16): dark nighttime. Moonlit, cold, with low mist, not the grey daytime fog of the video.
- Movement: slow and deliberate, with long high-stepping strides. Near the player it lowers its body and head to peer at them, then rises and stalks off into the fog. The parts stay rigid (custom animation blocks publishing), so the creature is posed by Verse.

## Caught rule: drop half the seeds, hold, revive (played solo, 2026-12-16)
`train_test_device.verse`:
- `DropHalfSeeds`: when caught you drop half your seeds, rounded down, so you keep the bigger half. 1 seed: drop 0; 2: drop 1; 5: drop 2.
- You are then moved to the hold spot (25 m to the side of the stop), and `WaitForRevive` runs for up to 30 s. A teammate who comes within 3 m frees you next to them (`BT|REVIVED`).
- If no one comes, you stay at the hold spot until the train leaves, and the lap start moves everyone onto the train, so you rejoin at the next stop.
- A stop lasts 25 s, so in practice the revive window is the rest of that stop.

Played solo, 3 stops idle:
- Stop 1: `DROP seeds_before=1 dropped=0 now=1`.
- Stops 2 and 3: `seeds_before=2 dropped=1 now=1`.
- Each time `HELD`, then moved on at the next lap. PASS.
- With the spawn back behind the players (-3000), a normal lap catches an idle player at 9.6 s.
- **Revive is NOT tested yet**: it needs a second player (the console friend).
- zaiyh decided (2026-12-16):
  - A revived player CAN be caught again.
  - If all players are caught at the same time, the game ends.
  - Solo: 2 lives at each stop.
  - Built and played (solo) 2026-12-16:
    - Solo, caught once: `BT|LIFE lost lives_left=1`. You drop half your seeds and are put 20 m ahead of the stop start (a head start); 4 s of grace.
    - Lives reset each stop.
    - Solo, caught twice in one stop (walked back into the beast): `BT|GAMEOVER reason=solo_out_of_lives`. The End Game device ends the round and players return to the pre-game lobby (`test/shots/solo-gameover-lobby.jpg`). PASS.
    - Multiplayer: a caught player is held (Held map). When no un-held player is left, `GAMEOVER reason=all_caught`. A revived player is un-held and can be caught again. **Needs 2 players to test.**
    - Level: an End Game Device is placed and linked to the train test device's `EndGame` slot.
  - Gotcha: a Push Changes after placing a new device hung on "Loading Island" for 9 minutes. Fix: options menu (the dots next to Refresh Session) > Exit Session, then Launch Session (about 40 s).

## Beast model v2 (in game, 2026-12-16)
- Built by `blender/giant2.py` (run: `blender -b -P giant2.py -- <out>`; add `--fast` for a 30 s test). Output goes to `blender/out2/`, which is not in git: the script rebuilds it with the same result (fixed seeds). It makes 6 parts:
  - **Torso**: hunched 28° up, with ribs, spine spikes and back tendons.
  - **Head**: tall skull with sunken sockets, brow, cheekbones, a hanging open jaw and uneven long fangs. Its second material slot is the dark sockets and throat.
  - **Thigh, Shin, UpperArm, Forearm**: ropey limbs, a bone core wrapped in twisting tendon strands, ending in claws or long fingers.
  - Size: about 34k triangles in total. Textures (colour with baked occlusion, roughness, normal) are baked from a procedural bone material at 2048 px for the torso and head and 1024 px for the limbs. `attach.json` gives the joint points.
- Import: `blender/import_beast.py` (a copy of `Saved/bt/import_beast.py`), run from UEFN's Python box. It imports textures and meshes into `Beast/`, builds `M_Beast_Master` (Colour, Roughness and Normal texture parameters), one `MI_Beast_<Part>` per part and `M_Beast_Dark`, and assigns them. Imported sizes match: the shin is 7.0 m and the thigh 3.4 m.
- Walker: `walker_giant.verse` (same class names; `train_test_device` needed only a rename of the local `Beast` to `NpcAgent`, because of the new `Beast` module).
  - Six limbs. Each knee angle is solved every frame so every foot stays on the ground, and knees arch above the body.
  - Diagonal gait, 420 cm per step cycle, turning at 45°/s.
  - Within 6 m it lowers its body 1.4 m and tips the skull down up to 38° to peer; walking away, it rises again.
- Played: it spawns, walks, reaches and catches an idle player (9.6 s from 14 m). Screenshots: `test/shots/beast2-ingame-*.jpg`.
- Spawn is back to `V(-3000, StopLeft, 0)`, behind the players (the look tests used 500, in front).
- Open:
  1. Night mood: DONE (2026-12-16), with a Day Sequence device (Fortnite > Devices > Environment). It is a production device and works with the island's default "Day Night Cycle - Chapter 5" time-of-day manager, so there was no one-way switch. Settings:
     - Day / Night Cycle = Fixed Time 23 hr; Trigger Volume off, so it covers the whole island.
     - Fog on: Density 0.04, Height Falloff 0.3, Max Opacity 0.8.
     - Skylight on: Intensity 0.25.
     - Sky and sun left at the night defaults.
     - Result: a dark starry sky with cold blue light; the beast reads as a looming silhouette (`test/shots/beast2-night-*.jpg`).
  2. The blue and purple lines and the green grid floor were the island debug drawing. Island Settings: Debug and Navigation are now OFF (they were only needed for the old NPC navmesh tests).
  3. The peer only half shows, because the catch (3.5 m) comes about 2 s after the peer starts (6 m). Decide whether a catch should wait for the full peer.

## Sprint and noise speed-up (played 2026-12-16)
The giant walks at 1.2 m/s. A "loud" player within 40 m makes it hurry at 4 m/s: sprinting (`SprintedEvent`) or a jump in the last 3 s (`JumpedEvent`). Jumping stands in for noise, because Fortnite has no player noise event. It chases the loud player first. Log lines are `BT|LOUD`, `BT|GIANT hurry=on/off` and `BT|CHASE` (once a second).
- Noise (stand still, then jump): hurry came on 0.1 s after the jump. Caught 1.7 s later (from 10 m). PASS.
- Sprint away (W): hurry on at once. The player still pulled away from 14.6 m to 27.6 m in 10 s. Hurry turned off when the sprint stopped. PASS: sprinting draws it, but you can outrun it.
- Shift+W: a faster sprint, gaining about 3.7 m/s. Hurry turned off at 40 m (out of hearing). PASS.
- Crouch (Ctrl) then W: still reported as sprinting, so it hurried and caught the player after 7.6 s. INCONCLUSIVE.
- Decided (zaiyh, 2026-12-16): keep the sprint flag. Sprinting is loud in Fortnite, so sprinting and jumping (and later other noises) make the giant hurry. This holds even with sprint-by-default on.

## Beast size bug (open, 2026-12-16)
The definition's Scale Modifier shows big in the editor but the NPC spawns at 1x in play. This is Epic bug FORT-1143931 (forum, Aug 2026, "To Do", no fix). A related bug, FORT-1154906, says scaled custom NPCs can lose their behaviour.
Tried and failed:
- Spawner's own "Additional NPC Character Modifiers" + Scale Modifier: the field is locked and UEFN errors "Can't find the Character Definition of CharacterModifier_Scale_C_0". Removed again.
- Verse `Body.SetGlobalTransform` with Scale 2/4: the transform reads 2.0/4.0 and stays, but only the collision capsule grows. The visible body stays 1x and floats ~2 m up (shots/beast-4x-code-scale-floats-2026-12-16.jpg). Reverted.
Ways left (need zaiyh's choice):
1. Build the giant model at its real size in Blender and use it as the NPC's look, so no scale is needed. This is also needed for his long-legged giant references. Check first whether a custom NPC mesh is still Experimental (blocks publishing).
2. Wait for Epic to fix FORT-1143931; keep testing at 1x meanwhile.
3. Fake size: the 1x NPC drives an invisible chase, and a big prop/mesh follows it each frame. Hacky; likely jitters.

## References zaiyh may send
Survive The Hulk clips (for feel only), creature and texture pictures, train style, ideas for three worlds, roar or chase music moods. None are needed for the test.

### Beast look references (zaiyh, 2026-12-16), in `refs/`
Five pictures: skull walker over a highway, skull-faced spider over a crowd, cable-and-hair giant over a house, legs hanging from clouds, hairy spider giant over a city.
What they share:
- Huge: the body towers far above people, often 10x to 50x a player's height, not 2x to 4x.
- Very long, thin, many-jointed limbs (4 to 8), with a small body or head held high.
- A skull or eyeless face with an open, toothy mouth.
- Grey, bone or wet-dark skin; some wear hair, roots or cables hanging down.
- Fog, dust and storm skies; it looms more than it runs.
Decided by zaiyh (2026-12-16):
- The beast is a slow giant. It moves fast when a player does something loud: a big noise or sprinting.
- Test sizes stay 1x, 2x, 4x for now. No 8x or 10x: "I don't want it to be too big".
- A caught player drops half their seeds.
- He will find a reference island where a custom NPC chases players.
- The proper giant model follows `refs/beast-01-skull-walker-highway.jpg` (zaiyh, 2026-12-16). He is sending more reference pictures and video first: do not start the model until they arrive.
- Not too hard: the game must stay replayable for younger players. Tune catch radius, beast speed and revive time on the easy side.
Earlier notes (before his answers):
- Test 3 sizes may need to go higher (8x to 10x+) to get this look; check whether an NPC that big can still path and catch.
- A giant this tall may suit a "stalker that steps over things" more than a fast runner. Catching could be a grab or a foot slam with a big radius.
- A custom long-legged model needs its own mesh and animation (Blender, then import); NPC custom outfits are Experimental and block publishing (see Beast test plan).

## Game modes + caught music (zaiyh 2026-12-16)
zaiyh's modes: **Easy** 3 stops. **Medium** 6 stops, beast a little faster. **Hard** 12 stops, beast faster, only 1 life.
**Endless** comes later (zaiyh: "we'll do that afterwards").

Built in `train_test_device.verse` (`PickMode`):
- Players pick by stepping on one of 3 Trigger pads by the spawn (EasyPad / MediumPad / HardPad, at x -300 / 0 / 300, y 450).
  Buttons were tried first and dropped: Fortnite buttons need the aim right on them, too fiddly for young kids.
- Nobody picks within 60 s -> Easy. The first pad stepped on wins; all pads switch off after.
- Speeds (cm/s, normal / loud): Easy 120 / 400, Medium 150 / 450, Hard 170 / 480 (a sprinting player is ~650, so sprinting away still works).
- Solo lives per stop: Easy/Medium 2, Hard 1. A team still ends on everyone caught.
- After the last stop: `BT|WIN stops=N`, then the End Game device ends the round.
- Log line: `BT|MODE picked=0 (nobody, Easy) / 1 Easy / 2 Medium / 3 Hard`.
- Open: the pads have no words on them yet. The map pass must add a sign over each one (Billboard device or a prop sign).

Caught music: Audio Player device -> `MX_SurvivalHorror_DBNO_Victim_PickedUp_Cue` (Fortnite survival-horror pack, 6 s).
Heard by the caught player only, not spatialized, no distance fade. Linked to the `CaughtMusic` slot; `CaughtMusic.Play(P)` runs on every catch.

Played 2026-12-16:
- Easy (no pick, 60 s auto): 3 stops, caught + life lost each stop, `BT|WIN stops=3`. PASS.
- Medium (stepped on its pad): `BT|MODE picked=2 stops=6 speed=150 fast=450`. Caught at 7.7 s (Easy: 9.6 s).
  Standing still after losing a life, the beast walked back and caught me again 13 s later: `GAMEOVER solo_out_of_lives` in stop 1.
  On Easy (120 cm/s) it never got back within the 25 s stop. Question for zaiyh: keep (you must run after a catch) or respawn further away.
- Hard (pad): 1 life, first catch -> `GAMEOVER solo_out_of_lives`. Full run, running at every stop: 12 stops, 0 catches, `BT|WIN stops=12`. PASS.
- Easy (pad): `BT|PAD Easy` -> 3 stops; standing still the whole run, caught once per stop, still `BT|WIN stops=3`. PASS.
- Medium (pad), full run: 6 stops, caught once at stop 3 then ran away, `BT|WIN stops=6`. PASS.
- Pads fire on entering their edge (~1 m from centre). Once, standing on Easy's centre after arriving from the side, it did not fire.
- Caught music: Play() runs on every catch, but I can't hear the game. Not confirmed until zaiyh hears it.

Gotcha: when UEFN shows a "Save Content" dialog (it appears after a new device is placed), Compile and Push wait silently behind it.
Python `set_actor_location` changes are not on disk until that dialog is saved.

## Fix list from the 3-mode test (for zaiyh, 2026-12-16)
1. No win or lose screen: both end straight in the lobby, so you can't tell a win from a loss.
2. Pads have no labels, and from one spawn Hard is nearest, from the other Easy is nearest.
3. Easy can be won standing still (beast never gets back within a stop). Maybe too easy even for kids.
4. Medium/Hard: standing still after a lost life -> caught again ~13 s later.
5. Holding W counts as loud (Fortnite runs = sprint), so any running makes the beast fast. No quiet way to move except walking slowly.
6. Caught music: not heard yet (I can't hear the game).
7. Test aids to remove before publishing: BT|PICKPOS (1/s during the pick) and BT|PAD logs.
8. Seeds carry over between rounds (Hard started with 2). Check this is wanted.

## Achievements (zaiyh 2026-12-16, later)
zaiyh wants achievements for the game modes. Not designed yet; do after the mode fixes.

## Lobby v1 + fixes (2026-12-16, work in progress)
- Done and played: mode pads + START pad (pick, change your mind, then START), floating labels over each pad (billboards; text widget faces actor yaw - 90),
  hearing by measured speed (crouch-walk ~250 quiet; Easy hears > 500 = sprint; Medium/Hard hear > 330 = running), sprint flag ignored (it stays on while crouching),
  beast + player reset after a lost life, loss screen right away, run bar, "beast hears you" warning, catch toast, 12 saved achievements, lobby -> run -> results -> lobby loop.
- Played: Easy loss (standing still), Medium (quiet crouch, loud sprint, catch + reset, loss screen), Easy win (log only: win screen not seen on screen yet).
- Not yet: win screen seen, Hard with new code, Quiet Feet after the 1 s teleport-deaf fix, pads only fire within ~1 m (make them bigger).
- zaiyh rejected the HUD lobby board ("just shows them on the left"): wants a WALK-IN lobby. Asked about "Force GUI".
- Lobby reference (zaiyh 2026-12-16): `refs/lobby-01-the-pit-walkin.jpg` (Fortnite island "The Pit"). Walk-in hall, huge title sign over the
  floor, glowing in-world screens on the walls (stats/leaderboard), booths around the edge. Use the layout idea only, our own look.

## UEFN MCP is on (2026-12-16) - use it instead of clicking the editor
- Project Settings > Beta Access > Enable Project Python Scripts = ticked by me (zaiyh said do the MCP). Server: Editor Preferences > Agentic Workflows > Model Context Protocol,
  auto-start on, http://127.0.0.1:8000/mcp. `.mcp.json` is in the studio folder and the vault (new chats load it; this chat used `test/mcp.py` / `test/ue.py`).
- Can: place/move/delete actors, device options and event bindings, Verse read/write/build + diagnostics, start/push/stop session, read Verse output, render level views, import meshes.
- Coordinates are engine XYZ (x fwd, y right, z up), not LUF.
- Asset search lists things that are not placeable: always check `Exists` first (77 of 107 Grand Station pieces exist, the curved arches do not). Grid is 512 cm.
- Lobby plan: walk-in night train station from Fortnite's own Grand Station set (RRails_Comp): 3 mode doors, START = train door at the platform, trophy wall, stats screen, 4 players. No HUD panel.
- `ref-dreambot/` = 39 written guides copied from UEFN-dream-bot-team. No scripts, no hooks. Nothing from that repo is installed.
- Dream-bot and Epic skill plugin reviews: `research-lobby-tools.md`.
- train_test_device.verse has the 1 s "deaf after teleport" fix; compiled and pushed, Quiet Feet not yet seen unlocking.

## Station lobby, step 2 of 7 (2026-12-16): empty room built, waiting for zaiyh's yes
- Order zaiyh was given: 1 pick pieces (done) 2 empty room 3 decorate 4 make it work 5 I playtest 6 he plays 7 train + one stop (only on his OK).
- `test/station.py` builds it (186 pieces, labels STN_*, folder Station/) at x -11264..-7200, y +-2048. Hall -> 3 arches (EASY/MEDIUM/HARD) -> platform -> train = START.
- It builds the new version first, then removes the old: a Fortnite piece nothing uses disappears from UEFN until the project is reloaded (ReloadProject over MCP; StopSession first).
- Semantic search with pathRegexes hangs the editor: filter results yourself.
- The old test lobby pads at the origin still run the game; the station is not wired yet.
- Speeds measured 21:49: crouch-walk 245, regular run (W) 547, tactical sprint (Shift+W) 775 cm/s. The earlier "holding W = sprint" note was WRONG.
  zaiyh: Easy hears only mega sprint + jumping -> SprintCm = 660 (compiled, not played yet). Medium/Hard hear running (RunCm 330).
- zaiyh wants a push notification whenever something is up to him.

## Step 3 of 7 (2026-12-16): station decorated, waiting for zaiyh's yes on the pictures
- RULE (zaiyh 2026-12-16): he does ALL testing inside Fortnite so his account isn't banned. Never send keys/clicks to the Fortnite client. I build, push, read logs, and give him a numbered test list + push notification.
- `test/decorate.py` places 80-odd pieces (labels STD_*, folder Station/Decor/): BEAST TRAIN title, EASY/MEDIUM/HARD, hanging jaw, 8 pillars, carpet, ropes, braziers, door boards, 12 trophy frames, 3 stats boards, benches, luggage, desks, clock, vending machine, plants, platform fog. `decor.json` = asset paths.
- Some pieces can only be placed once per project load; `ue.t` waits out autosave ("slow task"). Wrap new tools the same way.
- Time limit per stop (zaiyh): Easy 1:30, Medium 1:15, Hard 1:00 (my numbers), countdown in the top bar, "TRAIN LEAVES IN 10 SECONDS!". Played on Easy stop 1: clock and warning show.
- Easy hearing played: run ~545 quiet, mega sprint ~780 loud.
- Fixed, compiled, NOT played: the beast froze when every player was over 60 m away (Best started at 6000).
- Open question to zaiyh: what happens if you are not on the train at 0:00?
- Step 4 to do: door triggers pick the mode, train door = countdown + start, text on boards/frames (Verse billboards; shared by all players, so per-player stats need a HUD pop-up near the wall), 4 spawn pads + max players 4, remove the HUD panel and old pads.

## Step 4 (2026-12-16 22:56 UTC): station wired, session launched, zaiyh testing
- zaiyh approved the decorated lobby. Doors and train use player POSITIONS in Verse (no trigger pads; the 4 old pads were deleted): crossing Forward -8704 picks EASY (Left > 512) / MEDIUM / HARD (Left < -512);
  standing at the train (Forward -7890..-7540) runs a 5 s countdown, cancelled when nobody is there. Logs: BT|DOOR, BT|BOARD.
- HUD panel only shows beside the side walls (|Left| > 1300). 4 spawn pads in the hall (hidden in game), max players 4, results return to LobbySpot.
- Session launched with no disallowed assets. Nothing of step 4 has been played yet.

## zaiyh's first playtest of the station (2026-12-16) - HE SAID DON'T START YET, more feedback coming
Works: each door says the right mode; countdown starts at the train.
To fix (his words, sorted):
1. Signs: more detailed; some text is cut off; the "walk through a door" sign at the train is inside a pillar.
2. Trophy wall (left): "looks horrible", redo it.
3. Medium heard regular running. He now wants: not regular running, only sprinting, jumping and SLIDING (new). Ask: Hard too?
4. Couldn't see the monster behind him.
5. Train ride shows the whole map: cut it off. His idea: the train goes into a tunnel with just the monster chasing you.
Asked before the playtest, in progress (paused): jump scare every time the beast catches you; missing the train = jump scare + lose a life + out for that round.
  Scare frames: blender/scare.py + scare_post.py -> blender/out_scare/T_Scare_1..4.png (draft, not in the game).
Stray folder from a wrong path, not deleted (safety check): C:\out_scare (4 PNGs, safe to delete by hand).

### Playtest feedback, part 2 (zaiyh 2026-12-16; not started, waiting for his go)
- Caught music: heard it. Add music/sting for when the beast SPOTS you.
- Nothing too ugly. Likes that the game shows when the beast can find you (keep the warning).
- Needs real UI: "there's no UI".
- In-game purchases: "jump scare all", more lives, a game restart, "stuff like that".
- Jump scares (again). Beast needs a better walking animation. Slide counts as noise.
- Models: posts at the side of the walkway look cut off, "they should be connected instead of nothing over there" (platform support arches end in mid-air).
- Seeds you physically pick up. Start detailing the maps.
- More replayability, "something funny". His message ended mid-sentence ("So"). Overall: "a good step up", "doing not too bad".

### Decisions (zaiyh 2026-12-16, after the playtest)
- NO mode hears regular running (Hard too): only mega sprint, jump, slide. Hard: the beast moves VERY fast instead.
  Proposed Hard speeds: 300 walking, 650 when it hears you (run 547, mega sprint 775). Not confirmed by him.
- Train ride = a CUTSCENE: dark tunnel, the beast running behind the train after the players, camera looking back at it.
- Plan given to him: round 1 hearing/signs/platform roof/trophy wall; round 2 jump scares/spotted music/tunnel cutscene/beast walk;
  round 3 UI/pick-up seeds/detailed stop; round 4 funny changes/shop. Still waiting for his "go" (he said don't start yet).

### Beast brain + sound (zaiyh 2026-12-16) - replaces "the beast always walks at you"
- Sounds: a scream, plus scary monster sounds while he walks around (footsteps, breathing, growls).
- Music: scary suspense music during normal play -> high-energy chase music when he finds you -> back to suspense when he loses you.
- Stand completely still and he can't find you (while he isn't chasing). Once he has spotted you, he knows where you are.
- To end a chase: outrun him, or hide behind something until he can't see or hear you.
- States to build: WANDER (doesn't know where players are) -> INVESTIGATE the spot of a noise -> CHASE (sight or noise) -> SEARCH last seen spot -> WANDER.
  Needs line-of-sight checks and real cover at the stops.
- Risk raised with him: standing still for the whole stop would win. Proposed: the train needs seeds picked up at each stop before it can leave. Not confirmed.

### ROUND 1 STARTED on his "start" (2026-12-16)
- Confirmed by zaiyh: the train CANNOT leave until it has its seeds (round 2).
- New (round 3, with pick-up seeds): items to find: bottles you throw, they shatter and the beast runs to the sound; something that cloaks you.

## FREE REIN (zaiyh 2026-12-16): "create a mass workflow right now and just keep doing everything. Don't stop."
He tests when he's back and says what to fix. No approval needed between rounds. Still: never publish/upload, never touch the Fortnite client.
- Lobby lighting (lights.py: K=0.6, intensity 2.0) is APPROVED: "Keep it the way you just sent". Don't change it.
- START GAME: button with a sign and an arrow above it, no automatic start, so players can read (done: SM_Start + buttons.py).
- Make ALL the maps. Build the train, inside and outside. Jump scare (may look up references).
- Bottles: found on the ground, thrown, the beast runs to the noise so you can escape. Start with: Easy 2, Medium 1, Hard 0 (find one).
- Target: 12 stop maps (Easy uses 3, Medium 6, Hard 12), one per 5120 cm tile.

## Round 2 code (2026-12-16 evening): compiles, NOT played
- Game file is built: Saved/bt/game.verse.in + lobby_parts.json + sound.verse.in -> `python build_game.py` -> Content/train_test_device.verse (cubes stand in for seed/bottle/tunnel until the Train meshes exist).
- Beast moods: wander -> investigate (noise) -> chase (sight) -> search -> wander; lured 7 s by a bottle. Standing still = unseen unless he is already chasing you. Cover boxes block sight, he walks around anything over 2.5 m.
- Seeds needed: Easy 3, Medium 4, Hard 5 (+1 per extra player). Put into the hopper by the train door. No seeds at 0:00 = train stays, he knows where you are ("frenzy"). Everyone aboard with the seeds in = leaves early.
- Bottles at the start: Easy 2, Medium 1, Hard 0. Throw = fire button (GetPlayerInput WeaponPrimary).
- Missed the train: jump scare, solo starts the next stop with one life fewer (none left = over), co-op sits out the next stop.
- Ride: RideCamera device (tag ride_camera_tag, AddToPlayersOnStart MUST stay False). Tunnel at x 1000..11000, y 0.
- Sounds: 15 own synthesised WAVs (sound/make_sounds.py) on Audio Player devices SND_BT_*, tagged snd_*_tag (tagsounds.py).
- Workflow "beast-train-maps" builds 12 stops (stops/*.json), train meshes, sounds. After it: gen_stops.py, trains.py, build_game.py, save, push.

## Round 3: 12 stop maps + train in the level (2026-12-17), NOT played
- Train: the failed run HAD finished it (blender/train_mesh.py -> out_train, imported to /Train by Saved/bt/imp_train.py). Car, engine, tunnel, track, seed, hopper, bottle, sack all in. Checked one render.
- Maps: one generic builder `Saved/bt/build_stop.py <name>` + one JSON spec per stop in `Saved/bt/stops/spec/` (copies in `test/maps/`). Pieces are catalogue names or "?search words" (semantic search, first placeable hit).
  It clears the old build FIRST (some Fortnite pieces have a per-island count limit), lays ground, border (backs every gap the check finds), houses, single pieces, scatter, lights, then picks 16 seeds / 10 bottles on open ground and runs finish().
  `bash run_maps.sh a b c` builds in a row (~8 min a map), summaries in stops/all.log. `palcheck.py <name>` lists oversized pieces.
- Cemetery and main_street are the older hand-written builders (stops/cemetery.py, main_street.py), fixed to pass.
- ALL 12 PASS finish(): farm, gas_station, camp, main_street, snow_yard, mine, cemetery, scrapyard, carnival, hospital, mansion, nest (16-20 seeds, 9-11 bottles, 15-23 cover, 107-257 pieces). Tiles: see each spec's "tile".
- stoplib fix: finish() no longer counts unused size probes as pieces.
- gen_stops (12 stops) -> trains.py (86 pieces: car + engine + hopper + 4 track at every stop, ride train; raised to z 6 to sit on the new ground) -> build_game: 0 errors, real meshes for tunnel/seed/bottle.
- Saved with `save_maps.py`: 1998 actors (MAP*, TRS_*), 0 failed. Each save shows a harmless "Unable to check out from revision control" dialog that closes itself.
- Session launch (session.py) NOT done yet:
  1. First try: validation failed because the game device's saved file still pointed at 5 deleted actors (old @editable billboards EasyLabel/MediumLabel/HardLabel/StartLabel and the EndGame device from round 1 code). Re-saving the device fixed it (0 stale references).
  2. Second try: validation passed, then "Failed to find a server through matchmaking" (Epic side / client).
  3. Third try: "The Play command is not currently available."
  So zaiyh launches it himself: Launch Session in UEFN. Then `python session.py logs` reads the BT| lines.
- Known / check in the playtest:
  - Editor renders of some maps (gas_station, scrapyard, mine, snow_yard, hospital) show big plank-like shapes and "ceilings" that nothing in the map explains and traces don't hit. Best guess: stale World Partition HLOD proxies from earlier builds. If they show in game, rebuild HLODs (Build > World Partition HLODs) or tell me.
  - Deleted old map actors: SaveActor can't save a deletion. Press Save All (Ctrl+Shift+S) in UEFN once so they don't come back.
  - Maps are greybox-plus quality from Fortnite pieces: lived-in props, but no interiors except barn/cabins. Main street, cemetery and mansion are the most detailed.
- Test list for zaiyh (after Launch Session):
  1. START button starts the game (no auto start).
  2. Starting bottles: Easy 2, Medium 1, Hard 0.
  3. Seeds: walk over to pick up, hopper by the car door takes them; train leaves early when all aboard with enough seeds.
  4. Bottle throw (fire button) shatters and lures the beast for ~7 s.
  5. Jump scare when caught and when you miss the train.
  6. Ride cutscene: tunnel, beast chasing, camera looking back.
  7. Sounds and music: suspense, chase music when spotted, back to suspense; beast footsteps and growls.
  8. HUD: countdown, seeds, bottles.
  9. Maps: each stop looks right in game (no giant planks or floating ceilings), you can't walk out, train door is clear.

### 2026-12-17 afternoon: why Launch Session said "disconnected"
- Fortnite v44.10 shipped that morning; the editor was still v44.00, so sessions could not connect ("UEFN services unavailable" toast; EOS PlayerLease 36002 every 3 min). Fix: close the editor, let the launcher update Fortnite AND Unreal Editor for Fortnite (two separate updates), reopen.
- Launch the editor from a shell with: `Start-Process "com.epicgames.launcher://apps/fn%3A1e8bda5cfbb641b9a9aea8bd62285f73%3AFortnite_Studio?action=launch&silent=true"` (the editor exe alone exits: it needs the launcher's one-time login).
- The editor's start screen (project list) ignored computer-use clicks; zaiyh double-clicks the project himself.
- Horror research + ranked upgrade list: `HORROR-RESEARCH.md`.

### 2026-12-17: horror upgrades written, NOT compiled yet (editor stuck on its start screen)
zaiyh picked from HORROR-RESEARCH.md: heartbeat, slow reveal, greed choice, random stops, random pickups.
- Random stops and random pickups were already in the game (PickStops shuffles the line; RunStop shuffles seed/bottle spots).
- New in `Saved/bt/game.verse.in` (copy `test/maps/game.verse.in`) + `Content/walker_giant.verse` (`Hidden`):
  - Heartbeat(G): BT_Heart (4 s, 5 beats) per player, every 8 s under 28 m, 4 s under 16 m, 2 s under 8 m.
  - Shown(G): stop 1 the beast is parked 60 m underground unless a player is within 9 m; stop 2 within 22 m or chasing; stop 3+ always.
  - Greed: seeds past Need -> GreedBonus: +1 bottle per 2 extra (max 3) to the bringer, whistle + growl, beast pace x(1 + 0.07 per extra), max x1.35.
- Next: open the project, `python build_game.py` (must be 0 errors), save, Launch Session, playtest. Backups: game.verse.in.bak, walker_giant.verse.bak.

### 2026-12-17: lockers + tables to hide in (written, NOT compiled; editor still on its start screen)
- Models: blender/train_mesh.py `locker()` / `table()` -> out_train/SM_Locker.fbx, SM_Table.fbx (preview out_train/r_hide.png).
- Spots: Saved/bt/gen_stops.py picks 6 per stop (Hospital 4) into bt_stops.verse `Hides` (F, L, door dir F, L, kind).
- Code: game.verse.in (EnterHide/LeaveHide/Quiet/QuietClick/MadeNoise/Prowl, CatchPlayer split out of Catch), bt_hud.verse (SetHint, SetQuiet, BTQuietGreen).
- When the project is open: `python imp_train.py SM_Locker SM_Table`, then `python build_game.py` TWICE (the first build refreshes the digest so the meshes replace the cube stand-ins), must be 0 errors.
- Test in play: does E (Interact mapping) fire, does the BT|HIDE log say inside=on (teleport into the mesh) or off (stands invisible in front), does the rattle sound ("step" for now) read as a rattle.
- Backups: Saved/bt/*.bak, *.bak2.

### 2026-12-17 evening: compiled, 0 errors (project open again)
- Seeds, bottles, lockers and tables use Fortnite's own interact prompt (basic_interactable_component on the spawned entity): "Pick up seed", "Hide in the locker", "Hide under the table". Walk-over pickup removed; the hopper is still automatic.
- Hiding: you look out from INSIDE through a hide camera (6 fixed-point cameras HideCamera0-5, tag hide_camera_tag, placed by Saved/bt/hidecams.py; game moves one to the locker's top vent at 1.75 m or under the table at 16 cm, the tablecloth's front is lifted so you see out). Your body waits invisible + frozen 40 m above the spot. E gets you out (the Interact mapping is only added while hiding).
- Imported SM_Locker / SM_Table (imp_train.py). build_game.py: errors 0. Cameras saved.
- To check in play (logs): BT|HIDECAMS found=6, BT|HIDE in=.. camera=on parked=on, BT|QUIET ok/fail, BT|HIDE found, BT|GREED, heartbeat heard, stop 1 beast hidden until close.

### 2026-12-17 night: lobby fixes from zaiyh's first 44.10 play
- No START prompt: SM_Start was imported with an auto collision hull around the whole sign, enclosing the button device. Now CTF_UseComplexAsSimple (simple collision removed). Logs showed the 3 buttons were found and subscribed, and the doors work (BT|DOOR picked).
- Blurry signs and trophy wall: textures had LODBias 1-2 (the trophy wall was showing at 1024 px). sharp.py sets LODBias 0 on every game texture; station and HUD art go in TEXTUREGROUP_UI, never streamed.
- Stop maps visible from the lobby: station.py now uses solid walls instead of arched windows, plus a wall behind the tracks (Backdrop). 225 STN_ pieces placed and saved.

### 2026-12-17 night: maps 3x, barriers, fog (zaiyh ran off his map into others)
- Grid moved: COLS (-2000, 14000, 30000), ROWS (-28000, -10000, 10000, 28000); the y=0 row stays free for the ride tunnel.
- Play area per map: x -1250..7650, y +-7400, about 10x the old area. Walls at x 7850 and y +-7600, a tree line outside them.
- Barrier: one Barrier device per map, HOLLOW BOX, 20 x 30 x 40 tiles (1 tile = 512 cm, centred, sizes come in whole steps up to 20, then 30, 40...), Always on, invisible.
- build_stop.py scales the old specs (KX 2.7, KY 3.6), adds 3 more buildings per spec house, 2 more of every landmark, 14 tree clumps, scatter x7, lights x2.
- stoplib.ground_all() drops every prop onto what is under it; 0 floating on all 12 maps (it can't see a mesh whose bounds hang below its wheels: check close-ups in play).
- main_street and cemetery are now specs (stops/spec/*.json), the old hand scripts are retired.
- Hides: 30 per map (one inside each building first); 39-44% of every map is within 8 m of one. Plus 100-180 cover pieces per map.
- BeastStart 4500 (he starts 56 m from the train).
- Fog: Day Sequence device, FogDensity 0.25, Secondary 0.25, MaxOpacity 1.0, dark blue-black colour (fog.py). Not visible in editor renders: judge in play.
- Save: LevelToolset.SaveCurrentLevel saves everything in one call (it times out the 60 s client but finishes); per-actor SaveActor is ~24/min.
- Compiled: 0 errors. Not played yet.
- Next: own sharp ground textures (waiting on zaiyh: CC0 download from Poly Haven or Blender procedural).

## 2026-12-17 evening: suspense maps, indoor buildings, stations, smarter beast, first person
- Research (Lethal Company, RE Spencer Mansion, DOORS, UEFN horror build-along): MAP-DESIGN.md "How other horror games build their maps".
- Every stop has a small station (platform + arched roof + benches + lamps). Outdoor maps have a maze of the map's own wall
  piece (11 m cells, doorway at one end of each wall); median sightline 9-14 m (carnival 14.9 m, slightly open).
- Indoor maps THE MANSION / THE HOSPITAL / INSANE WARD (one building each, Poly Haven CC0 textures, kit from
  blender/indoor_kit.py, layout from test/maps/indoor_layout.py): foyer with a decoy closet + bricked door, 8 m main hall with
  baffles, jogging cross corridors with partitions, wing corridors (loops), ~80 rooms, a 20 m hall, a mini maze, fire exits.
  Median sightline 6.2 m. Not yet 2 floors (needs floor-aware catching).
- Beast follows a route graph (Nav/Links in bt_stops.verse) through doors; Route() in game.verse.in.
- Seeds richer deeper in (risk by depth). Ground = photo textures (blender/ground_src, CC0), tinted to night colours.
- game.verse.in: all maps random order, no repeats, last run's maps last (nest = Hard finale); first person on by default,
  lobby button ViewButton toggles; flashlight from FlashGranter (zaiyh must drag the Flashlight item onto it once);
  footsteps heard 12 m through walls; campers (25 s still) get visited; blackouts in long chases (stop_light_tag lights).
- Not played yet. Watch in the log: BT|VIEW fpcams/flash/lights counts, BT|ORDER, BT|CAMP, BT|BLACKOUT.
- Possible clash: left click throws a bottle and may also be the flashlight's button.

## 2026-12-17 night: first playtest fixes
- Validation failed: NeverStream on the 36 photo textures (UEFN requires streaming). Turned off.
- 2026-12-18 Launch Session failed again: linen_nor, velvet_nor and stained_nor in /Furniture said "Texture needs to
  support streaming". They had come in from the FBX .fbm folders at odd sizes (1024x1026, 1024x985), so UEFN set NoMipmaps.
  Fixed by Saved/bt/fixstream.py (PowerOfTwoMode=StretchToPowerOfTwo, MipGenSettings=FromTextureGroup, NeverStream=False).
  import_furn.py now always runs fix_tex_pow2.py afterwards, which puts the 1024x1024 blender/furniture_tex versions back
  with those settings, so a re-import can't bring the error back.
- Players stayed in the lobby: the stop Barrier devices measured 304 m wide (not ~100 m), overlapped every stop and the
  lobby. All removed; test/maps/walls.py places 21 m invisible walls (hidden ward wall pieces) round every stop and the lobby.
- New ground + indoor kit meshes had no player collision: UCX boxes added in Blender, reimported (test/maps/recollide.py).
- Building turned off (IslandSettings AllowBuilding = None).

- Round 2: train showroom (old test pieces in the ride row) deleted; ride tunnel 25 pieces; dirt ground under it; mantling/vaulting/hurdling off; ground_check.py found 0 floating props on 1076 map props.
- Beast check vs real collision (beast_check2/beast_fix): 139 problems -> 1 (23 links through tall walls the beast could not see, 116 route points on/inside objects; nest node 21 still inside something). Fixes in stops/*_probe.json, read by gen_stops.nav.
- Look pass (4 player-height views per map): His Nest had Easter eggs, purple bushes, a lush banyan -> swapped 68 for skeletons, thorn brambles, dead Hades trees. 2 spare probe props left 60 m up on MAP01 removed. Spec nest.json still searches "giant egg"/"thorny bush": change before any rebuild.
- Night 2026-12-17: indoor maps re-dressed (furniture 70-80 -> 150-160, props 90 -> 230, more corridor clutter, new aliases); no seeds/bottles in the bricked room; game.verse.in: Rescue() puts anyone off the stop map back at the landing (BT|RESCUE), NextSpot no longer homes on hiding players. Compiles 0 errors.
- Wall details (walldecor.py <map>): ~390 theme pieces per indoor map hung flush by wall traces. Mansion portraits/sconces(light)/curtains/mirrors/cobwebs; hospital medicine cabinets/extinguishers/sinks/vents/pipes/electrical boxes/warning signs/wall lamps; ward chains/barred windows/sinks/pipes/signs/cobwebs. Rerun after any rebuild of those maps.
- Room layouts (rooms.py, 2026-12-17): every indoor room gets a type (mansion bedroom/parlor/dining/study/music/storage; hospital patient/waiting/office/operating; ward cell/dorm/dayroom/treatment) laid out by real-room rules (headboard on solid wall + nightstands, sofa facing fireplace with coffee table 45 cm, beds in a row with IV/monitor/curtain). Fronts measured per piece (room_cal.json, room_assets.py). Indoor maps no longer scatter outdoor props. Order after a rebuild: build_stop <map>, beast_fix <maps>, gen_stops, walldecor <map>, ground_check, build_game, save.
- Blender furniture (blender/furniture_kit.py, 2026-12-17): 12 Victorian mansion pieces (bed, nightstand, wardrobe, chesterfield sofa, wingback armchair, coffee table, marble fireplace, bookshelf with books, dining table + chairs, pedestal desk, grandfather clock). CC0 Poly Haven textures in blender/furniture_src, recoloured by furniture_tex.py into furniture_tex (Blender tints do not survive FBX). Export: blender -b -P furniture_kit.py -- <abs out_furn> [preview]; import: Saved/bt/import_furn.py -> /Furniture; check: cal_furn.py. Blender +Y front = UEFN -Y (rooms.py FRONT_BL).
- Hospital + ward furniture from Blender too (2026-12-17): 20 pieces (hbed, iv, monitor, curtain, gurney, optable, bench, reception, filecab, odesk, ochair, shelves, wheelchair, pbed, bunk, restraintchair, toilet, sink, foldtable, mattress). Kept from the Fortnite library: dresser, trunk, covered, sideboard, piano, rug, floorlamp, lobbychair, vending, plant, cafbench. Ward trimmed to 1583 pieces (dorm 4 beds/wall, treatment 1 file cabinet, no dorm sink). room_cal "front" overrides the facing (curtain is a divider along X).
- Night 2026-12-18 item 1: last library pieces built in Blender (dresser with mirror, steamer trunk, dust-sheeted sofa, sideboard, upright piano + stool, rug, lobby chair, vending machine, potted plant, cafeteria table+benches). Floor lamp kept as the Fortnite light (it is a real light source; a mesh would darken rooms). Rug now uses the Blender rug. Pieces: mansion 1528, hospital 1565, ward 1582 (all under 1600). 0 errors.
- Night item 2: hospital walls = waist-high green tile (120 cm) + steel-look rail + stained, dripping cream paint above (blender/hospital_wall_tex.py makes the textures from the CC0 sources; indoor_kit.py `-- <out> hospital` builds only hospital). Import trap: re-importing an FBX over an existing mesh left new slots on WorldGridMaterial, and importing it beside the mesh fails because the FBX also makes an EntityPrefab named like its object. Fix (test/maps/imp_hwall2.py): import once into its own folder /IndoorMats, then SetMaterial on the real wall/door.
- Night item 3: FIRST PERSON sign (blue board "FIRST PERSON / PRESS TO SWITCH VIEW", arrow down) over the lobby view button. blender/view_sign.py (art with python, mesh with blender), placed by test/maps/view_sign_place.py (1.2 m above the button, yaw 180).
- Night item 4: His Nest node 103 sat deep inside a big object (8 directions x 2-8 m all blocked): beast_fix.py now tries 10/12/15 m rings at 22 deg steps too -> nest 0 stuck. New seed_reach.py: every seed must stand on open floor and see a linked route node within 8 m at chest height; bad ones go to stops/<map>_seeddrop.json, which gen_stops.py leaves out. Found Mansion seed 21 (3270,-1534) and Hospital seed 14 (143,2758) boxed in -> dropped (22-23 spots left; the game picks a few). Ward + Nest all fine. Rerun seed_reach.py after any map rebuild.
- Night item 5: 2-floor support is in the code and compiles (0 errors), but NO map uses it yet (test/maps/floors_patch.py, applied once):
  - stop_data has NavZ:[]float = array{} (route node heights, cm). Empty = flat map; every new branch is gated on it, so all 12 maps play exactly as before.
  - Beast (walker_giant.verse `Climb`): when the stop has heights, his Up follows his target's Up in step with the distance walked, so he climbs stair waypoints smoothly.
  - NavAt returns the node height; NearNode prefers nodes on your floor (4 cm per cm of height); Route never walks straight to another floor, only over the route graph; a waypoint counts as visible only on the same floor (within 3.5 m of height).
  - Sight: he can't see you on another floor (Clear = false). Hearing still works through floors (a loud noise upstairs makes him take the stairs: scary and fair).
### PLAN for zaiyh: building the first 2-floor map (not started)
  1. Layout: same 400 cm cell grid per floor; floor 2 at +700 cm (storeys are 7 m, beast is 6.5 m). One wide stair (300 cm, beast-size) per floor, plus one small player-only stair or ladder he can't use = escape route.
  2. Build: indoor_layout gets a `floors` list; build_stop builds floor 2 walls/floor tiles at z 700 with a stairwell hole; furniture via rooms.py per floor.
  3. Route graph: nav() makes nodes per floor with z; stair nodes every 300 cm of height up the stair and linked in a chain; gen_stops writes NavZ. beast_fix/beast_check2 trace from node z + 250.
  4. Game: seeds/bottles/hides get a z too (tuples gain a 3rd value) and the player landing stays on floor 1. Pickups and lockers on floor 2 need their z in RunStop.
  5. Tests: beast follows you upstairs, loses you when you go up the small stair, hears a bottle through the floor.
  Estimate: about 1 day of build + 1 playtest. Pick which map gets it first (Mansion fits best: bedrooms upstairs).
### Night item 6: plans only, choices for zaiyh (nothing built)
**Cloak item** (pick one):
  A. Smoke cloak (Recommended): found like bottles, 1 per stop. 8 s where he can't see you (Visible = false for you) but still hears you; a hiss + grey particle puff gives you away if you're within 3 m. Code size: small (one more pickup kind, a CloakUntil time per runner checked in Decide).
  B. Hide-anywhere sheet: you crouch and become a "covered furniture" prop for as long as you don't move; he sniffs it if he walks within 2 m.
  C. Mirror: he loses you for 5 s and walks to a fake copy of you placed 10 m away.
**Funny replayability** (pick one):
  A. "Snack run" (Recommended): every run one random player is secretly "the snack", whom he smells from 2x further. Revealed at the end with a big SNACK banner. Friends blame each other; changes every run.
  B. Silly mutators chosen by a lobby slot machine: tiny beast, huge beast, beast in a party hat that honks every step, everyone has squeaky shoes, bottles are rubber chickens.
  C. Beast learns: he remembers the hiding place you used most last run and checks it first, with a taunt line on screen.
**Shop** (Epic in-island transactions, checked tonight): items must be digital gameplay items (durable = buy once, consumable = used up), no outfits/emotes/standard cosmetics; prices 50 to 5,000 V-Bucks in steps of 50; names max 50 characters, descriptions 500; no resale/trading; creators get 100% of the V-Bucks value until 2027-01-31, then 50%. Read the In-Island Transactions Restrictions doc before building (Epic's own list of what can't be sold).
  - Jump-scare-all (consumable, ~100 V-Bucks): a scream + flash on every other player's screen, 1 per run, not during the last 30 s. Fun, no advantage.
  - Extra life (consumable, ~200): one revive when caught. Gives an advantage: consider limiting to Easy/Medium, or make it earnable too so the game isn't pay-to-win.
  - Restart (consumable, ~100): restart the current stop for your whole team; needs a team vote so one buyer can't reset everyone.
  - Decision needed: which to sell, prices, and whether each can also be earned in play. Building needs the island published with transactions turned on, so it waits for your OK (no publishing tonight).
  Sources: fortnite.com/news/tools-for-in-island-transactions-now-available-to-fortnite-developers, dev.epicgames.com/documentation/fortnite/in-island-transactions-overview-in-fortnite
- 2026-12-18 "Unable to play: Validation failed": 8 furniture textures were not power-of-2 (Poly Haven rough_linen 1k is 1024x1026, velour_velvet 1024x985). furniture_tex.py now resizes everything to 1024x1024; test/maps/fix_tex_pow2.py re-imported them over the UEFN assets (normal maps TC_Normalmap, rough TC_Masks). Rule: check every new texture is a power of 2 before import (the UEFN log line "UEFNValidation: Error" names the asset).

## Lag audit for console and mobile (2026-12-18, zaiyh asked while out)
Measured first. Memory: 127 MB of the 300 MB publishing budget. Files: 14,839 of 20,480. Our 84 Blender meshes all have
3 LODs. Exact duplicate actors: 0. Fixed:
- **Real-time shadows:** 497 shadow-casting lights inside Fortnite's lit props (hotel lights, sconces, string lights,
  candles, street lamps) were turned off with test/maps/perf_fix.py. This was the biggest GPU cost on console and mobile.
  The room renders look the same (perf_compare_hospital.jpg: top is before, bottom after).
  **Rerun perf_fix.py after every build_stop.py**, because a rebuilt map brings shadowed props back.
- **Stop lights:** the 318 light devices were all on in every stop. Now only the lights of the stop in play are on
  (LightStop in game.verse.in). The others turn off at start, and the blackout flickers only the current stop.
- **Beast pathfinding:** Route + Around (about 1,100 wall boxes on the indoor maps) ran every frame. They now run 10
  times a second, plus right away when he reaches a leg.
- **Stray test pieces:** 133 PALGS_* props, a leftover palette grid about 30 m up west of the maps, were removed
  (test/maps/remove_strays.py).
Checked and left alone:
- Frenzy running past 0 s (left_s=-51 in the log) is by design: no seeds means no train.
- Train car mesh is 60k tris, but it has LODs and only 13 are placed.
Open for zaiyh:
- **Carnival:** 3 ferris wheels with 6 working ziplines. Players can ride them away from the beast. Keep them or swap
  them for static wheels?
- Remaining compile warnings are the 21 known deprecations.

## Lag pass 2 (2026-12-18)
- **Beast's wall checks (server CPU):** sight, route and corner checks now test only the walls within 44 m of the
  beast (refreshed when he moves 10 m) when both ends are within 34 m. That is about 40–50% of each map's walls
  (Mansion 187 of 472). Proof: test/maps/local_walls_check.py, 234,000 random checks on all 13 maps, 0 different
  answers. Thrown bottles only test walls within 30 m of the thrower.
- **Doubled lamps on indoor maps:** a lamp within 4 m of another (same floor) keeps its glowing mesh, but its light
  is hidden (test/maps/cull_lights.py). 35 lights were hidden across Hospital, Mansion and Ward; the renders look the
  same (perf2_compare_mansion.jpg).
- **Rebuild order now:** build_stop.py, then perf_fix.py, then cull_lights.py.
- **Not done (needs zaiyh's eye):** the Hospital still has about 140 prop lights + 49 devices and the Ward about
  70 + 63. Hiding more (for example every second hotel ceiling light) would make the rooms darker. Measure it first in
  a playtest with UEFN's Spatial Profiler (frame time per location).

## Indoor mini beast (2026-12-18, NOT PLAYED YET)
- zaiyh: he shrinks inside buildings. `blender/mini_beast.py` reuses giant2.py's builders, adds detail (teeth rows,
  gums, jointed fingers/toes with horn claws, veins, stitched scars, skin pores, red eye glints) and shrinks every part
  by 0.38828 about its own pivot. The mini beast is 2.8 m tall; the big one is 7.2 m.
- 132k triangles for the whole posed beast (big beast: 67k); UEFN made 3 LODs per part. Head, torso and hands have
  2048 textures, the rest 1024. Pictures: blender/MiniBeast_views.jpg and MiniBeast_size.jpg. Zip for zaiyh:
  blender/out_mini/MiniBeast_models.zip (not committed, 24 MB).
- Import: `blender/import_mini_beast.py`, run through the editor's execute_python. It reuses M_Beast_Master and
  M_Beast_Dark and adds M_MiniBeast_Eye (emissive red).
- Game: stop_data.BeastSize (gen_stops INDOOR = mansion, hospital, ward). walker_giant `Size` scales every length,
  stride and bob, and Size < 1 uses the SM_MiniBeast meshes. Indoors: catch reach 2.3 m instead of 3.3 m, no leap,
  and a step sound every other step. Walk and chase speeds are unchanged.
- Stray empty folder `C:\out_mini_fast` (a Blender relative-path slip): delete it by hand.

## 2026-12-18 evening: ready to launch (NOT PLAYED)
- Every level and asset change is saved (dirty maps 0, content 0). The Verse compiles with 0 errors and 21 warnings.
- **FlashGranter now holds the Flashlight.** It's in `WID_Ranged_Flashlight` (/Game/Athena/Items/Weapons/Creative/Ranged).
  How it was set: ObjectToolset.SetProperties on `<granter>.PickupItemList` with
  `{"itemListData":[{"itemDefinition":"<path>","itemQuantity":1}]}`, then read back. SetClassicDeviceOption can't do it.
- **Validation:** AssetToolset.ValidateAssets on all 447 project assets gives 2 errors, both on Beast/M_Beast_Master
  (a TextureSampleParameter2D sampler type doesn't match its default texture). That error has existed since at least
  13:03. The Launch Session check (ValkyrieValidator_*) has never flagged it: its last failure was only the 3 furniture
  textures, which now pass. Fix the samplers if a launch ever names M_Beast_Master.

## 2026-12-18 evening: zaiyh's playtest fixes (compiles 0/21, saved, NOT PLAYED)
zaiyh: "The teleport code never worked I was just able to climb over". The stop started (in every mode, not just Night
Train), but he stayed in the lobby, BT|RESCUE fired every tick, and the beast walked into the lobby and caught him.
- **Teleport:** TeleportTo through the /Verse.org overload (new in FN 44.00) returned success without moving anyone.
  Place() now goes through Tp(), which calls test/maps/bt_teleport.verse (the /UnrealEngine.com overload, in its own
  file because that SpatialMath clashes with /Verse.org's). CheckPlaced() then checks 0.4 s later. If the player didn't
  move, it sets the body's scene-graph transform and prints `BT|TELEPORT stuck ...` and `BT|TELEPORT body_moved=yes/NO`.
  **First thing to read after the next playtest.**
- **Lobby sealed:** station.py enclose() adds 104 STN_Encl_ pieces: solid brick (no windows) at both platform ends, full
  height, a wall behind the train, fillers at the door wall, and a ceiling over the platform. The hall already had a roof.
- **Climbing off:** island settings Wall Scramble and Wall Kick are now off. Mantling, vaulting and hurdling were already
  off: Wall Scramble is what let him climb walls.
- **Ride moved:** RideAt went from forward 6000 to -40000, 300 m behind the lobby. Its 25 x 10 m tunnel used to end 9 m from
  the platform and ran between the maps. The RideCamera device moved with it (UE x -39550).
- **HUD:** Fortnite's health, shields and their numbers are hidden; our hearts stay. Fortnite's own sprint bar can't be
  moved from Verse or the settings, so it stays bottom-left.

## 2026-12-18 late: second playtest round (compiles 0/21, validate 0 errors on 447, saved, NOT PLAYED)
- **Teleport works** in zaiyh's 17:10 session: the move failed every time (`TELEPORT stuck`), and the body-transform
  backup moved him each time (`body_moved=yes`). Keep CheckPlaced.
- **Beast had no textures:** every SM_Beast_*/SM_MiniBeast_* slot (and every SM_Board_*) pointed at WorldGridMaterial.
  All 29 slots now point at their MI_ (boards: MI_Board_<map>). Use `StaticMesh.set_material(i, m)`, because setting
  static_materials on the array copy doesn't stick. M_Beast_Master also failed to compile (its param defaults were
  DefaultTexture with Normal/Masks samplers): its defaults are now the torso textures, and validation is 0 errors.
- **Hopping beast:** all 60 leaps came in frenzy, every ~0.9 s, from 0 to 400 m, though the one-line condition forbids
  that. The condition is now split into nested ifs, and Leap() itself refuses (logs `BT|LEAP refused`) under 10 m, over
  30 m, in frenzy, out of chase, or within 25 s of the last leap. The walk cycle follows the real distance moved (Gait += Move).
- **Vaulting** still happened with every island climb switch off: HookCharacter now disables fort_mantle_component and
  fort_hurdle_component on the character every 2 s (`BT|NOCLIMB parts_off=N of 2`).
- **Bottles:** AddPlayer ran twice (OnBegin + PlayerAddedEvent), so every press threw 2. Runner.Hooked guards it.
  Throw is now WeaponSecondary (right click / LT / L2) with a 1 s cooldown. Fire is only the hiding click bar, so the
  flashlight is no longer tied to throwing.
- **How to play:** R (Reload; tap X/Square on pad) toggles a HOW TO PLAY panel. Under the counts: "[R] HOW TO PLAY" and
  "x2 [RIGHT CLICK] THROW", with key names from PreferredInputMethod. The first stop toast names the throw key. The lobby
  "SURVIVE" poster is now HOW TO PLAY (signs_art.py, reimported with reimport_tex.py).
- **Ride:** the tunnel now spawns SM_Train_Track under every section. RideGround dirt slabs moved to x -25600..-59200, and
  the editor ride car (TRS_ride_85/86) moved -46000 with them.

## 2026-12-18 afternoon: junkyard rebuilt, trains at every stop, START lever (NOT PLAYED)
- **No train behind the stations:** the stop trains (TRS_ folder stop00..stop12) were still at the pre-3x grid. trains.py now
  reads the 13 Centres from Content/bt_stops.verse and puts a car, engine, hopper and 4 track pieces behind each platform.
- **Junkyard (zaiyh: "no design ... horrible textures"):** 9 new Blender models in furniture_kit.py (crushcar, carstack,
  carstack2, wreck, scrapheap, tirepile, fence, crusher, junkcrane) with photo textures from furniture_tex.py (car paint
  fading to rust in 5 colours, galvanized tin with rust runs, tyre rubber). scrapyard.json is now a salvage yard: aisles of
  stacked crushed cars are the maze walls (maze accepts a list of pieces; stacks are jittered so they never line up), the
  tin fence is the border, a crusher + crane yard south, a second crane and scrap heap north, office trailer and dog by
  the gate, heaps/tyres/wrecks in the yards. No trees inside (spec "clumps": 0), no duplicated landmarks ("dup": false),
  no green "asphalt"/mud patches. build_stop.py: a pal entry starting with "/" is an asset path. Checks pass (13.8 m sightline).
- **Two kit bugs that hit EVERY Blender model, fixed:** (1) the FBX import wires *_rough into the Phong material's
  ShininessMap, which is the opposite of roughness, so rust and rubber were glossy. fix_tex_pow2.py now imports an
  inverted copy (blender/furniture_tex_gloss/). (2) Lathe pieces (tyres, turned legs, pots) were inside out, so UEFN culled
  their fronts. build() now recalculates normals. All 42 furniture models plus the junk kit were re-exported and re-imported.
- **Station boards:** board_render.py renders each map straight down in 28 tiles (fov 10 from 137 m) and stitches them to
  stops/<map>_top.png. board_maps.py pastes that in as a printed survey map (cream tones), with the train, hopper and labels on top.
- **START lever** (furniture_kit.py lever / leverbase / leverbase_fp / leverarm, out_lever/): an iron railway lever, a notched
  arc and a brass plate. The arm is a separate mesh so it can swing. Sent to zaiyh. NOT wired in until he says yes.
