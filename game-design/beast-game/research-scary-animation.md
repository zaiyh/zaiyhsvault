# Making the beast's movement scary, not goofy (research 2026-12-18)

zaiyh: "how animation can help the fear factor, we don't want him looking goofy".
Our beast is posed by code (walker_giant.verse Pose), not by animation clips, so every point below is a change to
that code. **Nothing here is built yet. Each one is a choice for zaiyh.**

## What the research says
1. **Goofy = too smooth, too regular, too bouncy.** Roblox and indie horror developers agree: a monster whose run
   looks "normal" reads as silly. Unnatural, broken or pained movement reads as scary.
2. **Almost right is worse than wrong.** Movement that is nearly natural but off (wrong pauses, joints at odd
   angles, a head that moves before the body) is more unsettling than a clean cartoon walk. The Still Wakes the Deep
   creature's movement came from a glitch, and the team kept it because it unnerved everyone.
3. **Uneven rhythm.** Sudden bursts after stillness, pauses in the wrong places, no steady tempo.
4. **Readable threat.** Players watch how fast he turns, whether he reacts to sound, and whether he pauses before an
   attack. Clear wind-ups make a catch feel fair. Hidden rules make fear turn into frustration.
5. **Real animal behaviour** (stalking, freezing, threat displays) gives believable intent.
6. **Less is more.** He is scarier when not fully seen. Keep him in the dark and show him in glimpses.
7. **Sound sells the movement.** Steps and growls should match each footfall and change with speed.

## Beast Train: what he does now, and what would make him scarier
| Now (walker_giant.verse) | Risk | Proposed change |
|---|---|---|
| Body bob = steady bouncing sine, 14–40 cm | the most cartoony thing he does | heavy drop on each footfall, slow rise, no bounce; smaller when stalking |
| Head sways with smooth sine waves while idle | looks like a toy | **held poses + sudden snaps:** hold still 1–3 s, then snap 20–40° in 0.1 s; snap toward any noise before the body turns |
| All legs follow one sine, diagonal pairs together | mechanical, a "walking table" | small random timing per leg; one leg drags/limps a little; feet stay planted (no sliding) |
| Run eases up over about 1 s | the chase start is soft | **freeze then explode:** 0.4 s total stillness (no breathing) when he spots you, scream, then full speed at once |
| Catch = in reach and you're caught | no wind-up | 0.3 s rear-back with the arms raised before the grab (readable, fairer, scarier) |
| Peer: lowers body and tips skull | good, keep it | add a slow head roll to 60–90° while peering (the "tilted skull" look) |
| Mini beast walks the big one's walk, smaller | could look skittery | lower body and faster, shorter steps when chasing, like a spider; very slow stalk |
| Turns at a steady rate | robotic | head turns first, body follows late |

Cheapest high-impact picks: (1) stop the bouncy bob, (2) held head poses with snaps, (3) freeze-then-explode when he
spots you, (4) a grab wind-up. All are code-only in Pose/Step/Decide, about 1–2 h with a playtest each.

## Sources
- GameDev.net, Why animation and cinematics matter in horror games: https://gamedev.net/tutorials/game-design/why-animation-and-cinematics-matter-in-horror-games-r6171
- GameDev.net, Designing the perfect monster for a survival horror game: https://gamedev.net/blogs/entry/2274434-designing-the-perfect-monster-for-a-survival-horror-game
- Roblox DevForum, "Does this animation look scary or goofy?": https://devforum.roblox.com/t/does-this-animation-look-scary-or-goofy/2638059
- GamesRadar, Still Wakes the Deep creature movement from a glitch: https://gamesradar.com/games/horror/still-wakes-the-deeps-creature-movements-were-created-by-a-technical-glitch-and-they-were-so-good-it-immediately-unnerved-everyone
- MoCap Online, Horror game animations: https://mocaponline.com/blogs/mocap-news/horror-game-animations
- Game Developer, Designing the uncanny: https://www.gamedeveloper.com/design/designing-the-uncanny
- RMCAD, Animating non-human characters: https://www.rmcad.edu/blog/animating-non-human-characters-challenges-and-techniques/
- Theseus thesis, Designing unnerving animations for enemy characters in a 3D horror game: https://www.theseus.fi/handle/10024/859522

## Built (2026-12-18, zaiyh: "do all 4"; compiles 0 errors, NOT PLAYED YET)
1. **Heavy footfalls:** the body sinks over the first 15% of each step, then rises slowly. The bounce is gone (Bob in Pose).
2. **Held head glances + snaps:** he holds a glance for 1–3 s (0.3–0.6 s chasing), then snaps at 450°/s. While
   investigating, searching or chasing he aims at the goal (LookAt). A mood change snaps the head at once (Glance).
   Peering tips the skull up to 55° sideways. The body turns at 45–120°/s, so the head always leads.
3. **Freeze, then explode:** on spotting you he stands dead still for 0.45 s (no step, no breath), then screams and is
   at full run at once (G.Run = 1). The chase music still starts on the spot.
4. **Grab wind-up:** within catch reach + 80 cm he rears back for 0.3 s (chest up 18°, arms raised 35°, slowed to 35%
   speed) with a growl. The catch lands only if you are still within reach + 90 cm. Log: BT|GRAB missed when you escape.
Pictures: blender/MiniBeast_new_moves.jpg (blender/pose_preview.py poses the mesh with the same maths as the game).
Also fixed: the "no leaps indoors" comment had swallowed part of the leap condition (the 4 s wait and the 18–36 m range).
