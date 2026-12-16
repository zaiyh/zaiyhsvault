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
| 3. Beast at 2x and 4x | FAILS on size: in play the 2x and 4x beasts look normal size (the 4x one is shorter than a 4 m block, shots/beast-4x-lap3-2026-12-16.jpg). The editor preview shows them big, so the Scale Modifier is not reaching the spawned NPC. Catch radius scales (code), body does not |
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
- Not too hard: the game must stay replayable for younger players. Tune catch radius, beast speed and revive time on the easy side.
Earlier notes (before his answers):
- Test 3 sizes may need to go higher (8x to 10x+) to get this look; check whether an NPC that big can still path and catch.
- A giant this tall may suit a "stalker that steps over things" more than a fast runner. Catching could be a grab or a foot slam with a big radius.
- A custom long-legged model needs its own mesh and animation (Blender, then import); NPC custom outfits are Experimental and block publishing (see Beast test plan).
