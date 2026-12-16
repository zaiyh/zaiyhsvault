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
| 2. Beast chases and catches | not written |
| 3. Beast at 2x and 4x | not written |
| 7. Caught, 30 s revive, back at next stop | not written |
| 4. Teleport everyone | passes for 1 player (moved 1 of 1, 4 teleports). Recheck with 2 |
| 5. Seeds saved | counting works (up to 5). Restarting the edit session reset them to new player. Must recheck on a private version |
| 6. Memory and private version | not run |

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
