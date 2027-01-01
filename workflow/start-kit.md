# Start kit: read once when a new video begins

What Scaredy-Cat (finished 2027-01-01) taught, sorted by the step where it is needed. zaiyh on it: "it's an improvement for the better, but we're not there or close yet."
The rules are in `RULES.md` and `MASTER.md`; this page only adds what cost us time. Full story and times: `projects/scaredy-cat/notes.md`.

## Start
1. `projects/<video>/` as in `stages/00-session.md` step 5. Write its name in `.claude/live_video.txt`, or the hooks keep showing the old video.
2. zaiyh brings the idea. None given: ask for it, with the length as a second question (about 1:30 is the last standing answer; 2:30 was a test on Scaredy-Cat, result not known until it is uploaded).
3. Copy the tools (below) when the shot cards are done, not before.

## Do differently this time
| Step | Do | Why |
|---|---|---|
| 1 Script | two or three versions, then zaiyh reads | 24 versions and many test readers settled nothing; zaiyh: "I think we are on a wild goose chase" |
| 2 Cards | props, side light and one effect with a cause are on the card before the rough cut | they came in three rounds after the draft |
| 2 Cards | the story prop carries its key word, big, on the chest, where every waist shot shows it, and it changes owner or word at the turn (`library/props/cape_badge`, the word is an argument of its script) | the cape's name could be read for 3 s of 167 s; zaiyh on the redone shots: "I think it looks nice" |
| 4 Sets | day shots: a darker, calmer wall behind the head, one lit thing in the frame, one thing near the lens, checked at every waist shot too. Pick a wall that still looks like day, and shutters that differ from it | same yes; the test house was so blue it looked like evening |
| 3 Rough cut | vary lens height and side here; a model of every animal and story prop is looked at close | about 47 shots got new angles on finished stills |
| 4 First clip | **one finished, filmed shot per place beside a reference, before that place is used again** (my proposal, not tried, zaiyh has not decided on it) | every fault of a place was copied into all its shots |
| 4 First clip | everybody on footprints from the first acted shot | five versions of the clip; "the character sliding around" |
| 4 Sets | one still for every direction a lens looks, held against the wide list (`set-building` step 8). Daylight is planned like night: side sun, one bright patch, darker edges | the school was "pretty flat"; the sunny shots stayed our weakest |
| 5 Draft | a crowd: the 8 nearest people each do their own thing | "there's no animation or anything going on" |
| 5 Sound | one song that never stops, no birdsong or background beds, only sounds of things seen | zaiyh on both videos, 2027-01-01 |
| 4 Sets | every place fully dressed before it is filmed (Three Knocks) | zaiyh: "super undetailed in that room", "add a bunch more props"; the whole film was filmed again |
| 5 Sound | `mix_audio.py --steady-bed` from the first mix; a quiet sound is made louder, the song is never lowered (Three Knocks) | zaiyh: "it cuts off the music and turns it down" |
| 5 Notes | an unclear word from zaiyh is measured or asked before anything is changed | "loop" meant the silence at 2:01; I changed the opening |
| 6 Final | phone copy: picture 1230k, sound libfdk_aac 256k (160k failed `sound_match`) | |

## Tools to copy
From `projects/scaredy-cat/studio/` to `projects/<video>/studio/`, then replace `scaredy-cat` with the video's name in the .py files:
```
V=<video>; S=projects/scaredy-cat/studio; D=projects/$V/studio; mkdir -p $D
cp $S/{acting,Faces,Strong,World,Wear,setkit}.luau $S/shots_head.lua.txt $S/{scenes,build_world,sync,take,poses,feet,contact,rough_stills,draft}.py $D/
sed -i "s/scaredy-cat/$V/g" $D/*.py
```
**Then change by hand:** `scenes.py` SCENES (your scene files) · `build_world.py` FILE and `World.luau` W.AT (your sets and where they stand) · `sync.py` the list of `_ref.luau` files in `stamp` · `draft.py` TAKES and the daylight set names · the Studio place must have the video's name.
`Wear.luau` holds this video's cape, mittens and frost: keep `touch`, `bonk`, `press`, drop the rest. `World.luau` has its railway.

| Want | Run (from the vault, `.venv\Scripts\python.exe` first) |
|---|---|
| stills of any second | `studio/take.py <name> s5:.3 s5:1.2` (seconds into the shot, not a share of it) |
| did an edit break a shot | `studio/poses.py`, after every edit of a scene file, about a minute |
| do feet slide, do bodies cut in | `studio/feet.py s5`, `studio/contact.py <tag> s5` (feet: about .3 stud at most) |
| check, then record | `studio/sync.py scripts/roblox/record.py projects/<video>/studio/Shots.lua <out> --from A --to B --check-only` |
| which shots are missing; build the draft | `studio/draft.py`, then `--build` |
Moving people: `plant`, `tread`, `walk`, `sprint`, `flow`, `trail` in `acting.luau`; how: the `animation` skill. Ready effects and dressing: `breeze`, `tears`, `flock`, `papers`, `litter`, `bunting`, `balloon` in the same file.
Three Knocks has its own versions of some of these (`projects/three-knocks/ROUGH.md`): wet hair, breath, crawling, kneeling, thrown boxes.

## Traps that will come back
**Recording**
- `--from` and `--to` are frame numbers, and `--to` is left out of the recording. Never `record.py` alone: always through `sync.py`.
- A short range can read 0%/s or "slow": film a shot with its neighbours. A crowd of 30 is filmed in parts of about 18 frames.
- One chat at a time in Studio. Moon Animator's window must be hidden (`sync.py` does it).
- A slide or arc only counts when the point looked at travels too. The word "pull" on a card means a pull-back.

**Sets and props**
- A shot that changes the SIZE of a set's own part shrinks it again on every build: clone it, hide the original. Stills look fine, the recording does not.
- Hidden parts at one spot flicker in the check: park them 9 studs apart.
- After `build_world.py`: one still in that set, then `zfight_fix.py`, or the flicker fixes are gone.
- After a Studio restart pushed meshes can come back empty: one still per set before any work.
- People standing in front of a big thing make it small. A big mitten or prop between lens and face hides the person.

**Light**
- A lamp or moon near skin or pale cloth burns it white; near a blue or frozen person it does so sooner. Move the lamp aside before dimming it.
- A warm grade must leave blues alone, or the sky turns green.
- Shade on the ground right before someone's shoes makes them look as if they float.

**Season and sense:** the story's month decides leaves, clothes and light (July, so nothing brown).
