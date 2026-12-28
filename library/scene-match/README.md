# Scene match

Rebuilds a scene in Roblox Studio from code and Blender models, and compares it with a reference frame by frame. How and why: the `scene-match` skill.
First test, 2026-12-28: `lab/reports/scene-match-test-2026-12-28.md`.

From the vault folder, with the place open in Studio and its window visible (`<placeId>` is in the place's web address):

    .venv\Scripts\python.exe library/scene-match/match.py --place <placeId> build stills faces off
    .venv\Scripts\python.exe library/scene-match/match.py --place <placeId> record video
    .venv\Scripts\python.exe library/scene-match/solve_camera.py points.json

Build and pictures take about 40 s, the 4 s recording about 3 min. Results go to `out/scene-match/<scene>/` (not committed: they hold reference frames).

| File | What it is |
|---|---|
| `match.py` | the one tool: props, build, stills, faces, record, video, off |
| `solve_camera.py` | finds the reference's camera from known sizes; `--test` checks it |
| `props.py` | the 22 models in Blender: crib, card holder, bundle, stand, toys, shelf, dresser, bed, patient, cabinet, vitals monitor, nightstand, flowers, hair bun and more |
| `example/rig.luau` | the baby rig, the orb and the burst pieces |
| `example/room.luau` | loads the models, faces, both rooms and their lights |
| `example/anim.luau` | acting, cameras, effects, colour, `look(on)`, `play()` |
| `example/clips.luau` | saves the acting as normal Roblox clips and checks them |
| `example/shots.json` | shots, lengths, where each starts in the reference, which stills to compare |

**New scene:** copy `example/` to `projects/<video>/studio/match/`, keep the module and folder names, change rooms, people and shots to OUR story, then
add `--scene projects/<video>/studio/match`. A `props.py` in that folder is used instead of this one.

**`example/` is practice.** It copies the layout of two rooms from the reference creator. Never use that scene in a video.

In Studio's Command Bar, to watch it: `require(game.ServerStorage.OldSoulsAnims:Clone()).play()`
