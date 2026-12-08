# Gnomes vs reference: "In This Town, You Get 1,000,000 Steps" (Gneef)

2026-12-08. My video: "When They Arent Being Watched..." (youtube.com/shorts/Ct4quEM3oYU, 1:49), the gnome render
that is out/gnomes.mp4 (projects/gnomes). Reference: youtube.com/shorts/gHBRuoHok6s (1:53).

## 0. What footage was inspected, and what is missing

| Source | Reference | Gnome video |
|---|---|---|
| Footage watched by an AI video model (vidIQ watch_shortform_content): timestamped shots, camera, animation, sound | yes | yes |
| Word-for-word captions with timestamps | yes (YouTube transcript) | yes (script.txt + words.json, the real narration timing) |
| Exact shot list: every cut to the frame, shot size, camera move, faces and gestures | no | yes (projects/gnomes/beats.md, 81 shots) |
| Exact sound list: every effect, music level change | no | yes (projects/gnomes/sounds.json, 103 events) |
| Frames I looked at myself | no | earlier: lab/reports/gnomes.md (stills from the real render, reviewed by a separate agent) |
| Public stats (views, likes, comments) | yes | yes |
| YouTube Studio retention / stayed-to-watch | n/a | **not yet**: the retention report returned no rows (the Short went up today at 15:02 UTC; Studio needs 1-3 days). Stayed-to-watch needs the vidIQ browser extension. |

Not possible here: downloading either video to pull frames myself (this cloud session's network blocks YouTube). So
everything about the reference's pictures comes from the AI watcher's log, checked against its transcript. That log
is good but not perfect. Its log of my gnome video had mistakes I could catch against the production files: it called
the music "orchestral/accordion" (it is the Undertale track), said "36 cuts across 49 seconds" (it is 81 shots in
109 s), missed the music dropping out on the first air horn (0:45.1), and said Bram "tumbles out of frame" at the end
(the plan is an almost-fall, recover, cut). **Treat reference details like shot counts and exact camera moves as
close estimates; treat its words (transcript) and my video's timings (beats.md, sounds.json) as exact.**

## 1. Verified numbers vs predictions

Verified (public stats, read 2026-12-08):

| | Reference | Gnome video |
|---|---|---|
| Published | 2026-10-16 (~53 days ago) | 2026-12-08 15:02 UTC (a few hours ago) |
| Views | 36,814,076 | 631-731 (two reads minutes apart) |
| Likes | 678,348 (1.8 % of views) | 30-31 (about 4.2-4.8 %) |
| Comments | 4,806 | 0 |
| Length | 1:53 | 1:49 |
| Channel | Gneef | RIstudios, 45 subscribers |

The like rate is not a win yet: early viewers of a small channel are often subscribers and friends, and the sample is
tiny. **Zero comments is the honest signal:** nothing in the video asks the viewer to argue, guess or answer.

Everything below about where attention rises and falls is a **visual pacing estimate**, not measured retention.

## 2. The same story skeleton, told two ways

The biggest finding: the two videos already share a structure. Same beats, same order:

| Beat | Reference | Gnome |
|---|---|---|
| Strange town rule | 0:00 "only 1 million steps in your life" | 0:21.7 "Never, ever wake a gnome in the daytime" |
| What breaking it costs | 0:07 legs turn to stone (shown: old man with stone legs) | never shown before it happens; told at 0:09 "a hundred angry gnomes" |
| World proves the rule with gags | 0:09-0:17 wagons, zip-line grannies, pogo mailman ("a bounce only counts as one") | 0:15-0:20 three gnome intros (lantern, shovel, sword): characters, not rule gags |
| Hero's odd skill | 0:36-0:44 handstands ("the only thing I can still do for fun") | 0:30-0:33 one leg for an hour |
| Mocked for it | 0:33 "Wheelbarrow Boy" | 0:33 "Bird Legs" |
| Crisis | 0:44 stroller rolls toward the river | 0:45 air horn, gnomes wake |
| Hero chooses to pay the cost | 1:02 "Nobody wanted to waste their steps, so I ran" | 1:22 "I climbed onto the fountain" (no cost said) |
| Countdown | 1:04-1:16 "300 ... 250 ... 1, zero" on his chest | 1:24-1:28 "One gnome yawned. Then ten." |
| Clever twist | 1:20 "The counter only counts steps your **feet** take" (a loophole the viewer can check) | 1:14 "Gnomes don't sleep because they're lazy; they sleep because somebody is standing watch" (a lore reveal the viewer has to accept) |
| Town copies the hero | 1:45 everyone walks on their hands | 1:43 "two of us stand watch on one leg" |

So the job is not "change the format". It is to fix the five places where the reference turns the same beat into
something you can **see**: the rule in the first line, the cost shown early, a visible counter, a costly choice, and
a twist the viewer could have worked out.

## 3. Opening hooks (first 1-3 s)

**Reference, 0:00-0:03.** Line: "In this town, everyone is only allowed to take 1 million steps in their entire life."
Picture: a street of people each with a glowing number on the chest (999,785; 1,000,000; 734,912), then at 0:04 a man
walking while his number ticks down 581,315 to 581,311 with a tick sound on each step.
- What grabs: a rule that is impossible and personal ("you only get so many steps"), plus a number on every chest that
  the viewer starts reading. The viewer does the maths in their head; that is attention.
- Emotion: curiosity, then a little dread at 0:07 (stone legs).
- Main idea on screen: frame 1. Dead time: none. The camera is static; the counters do the work.

**Gnome, 0:00-0:05** (beats 1-5). Line: "Every house in my town has a garden gnome that guards it at night. Mine has a
plastic flamingo." Picture: high wide of the lane with push-in and shake (0:00), sleeping-gnome close-up (0:01.2),
night flash as the gnomes wake stern (0:02.1), Flossie (0:03.4), her face with the squeak (0:04.1). Then the
flash-forward to the fair and "a hundred angry gnomes" with the sword gnome (0:05.3-0:11).
- What grabs: a pretty, busy frame and a funny contrast (gnome vs flamingo). The flash-forward at 0:05-0:11 is the
  real hook and it is good.
- Weakness: the first sentence describes, it does not promise. "Every house has a gnome" is true of real towns; there
  is no rule, no danger and no question until 0:05. The actual rule arrives at 0:21.7, 20 s after the reference
  states its own.
- Dead time: no empty frames, but 0:00-0:05 is setup a swiper can skip without losing anything.
- Camera: push-in plus shake on shot 1, push-in on every shot after. Nothing stands out because everything moves.

**Which stops the swipe:** the reference. Its first sentence is the whole premise; yours is the scenery.

**Redesigned gnome opening** (same story, same assets):
- 0:00 Low shot down the lane, every gnome asleep with a small Zzz bubble; Flossie in the middle on one leg, **already
  wobbling**. VO: "In my town, a hundred garden gnomes stay asleep..."
- 0:01.5 Hard cut: close-up of Flossie's leg tipping; one Zzz bubble pops and the nearest gnome's eye cracks open
  (sound: soft "tink" plus the snore stopping). VO: "...only while this plastic flamingo stays on one leg."
- 0:03 Flash-forward: the low-angle army charging the camera (already built). VO: "And one day, she fell."
- The squeak plays on her first wobble, so her signature sound is tied to danger from frame 1.

## 4. Retention and pacing (pacing estimates, not measured)

**Cut rhythm.** Gnome: 81 shots, mean 1.34 s, 44 cuts a minute, close to even from start to end (range 0.57-2.17 s).
Reference (watcher's count): about 31 shot changes, about 3.6 s on average, with most single shots in the setup and
a burst of short cuts in the countdown (1:02-1:17, under 1.2 s).
The reference **changes its speed**: long shots where a gag needs to read (pogo bounce, wheelbarrow), short cuts only
when the clock is running. Your video is fast everywhere, so the climax has no faster gear to shift into. Fast
cutting does not hurt you on its own (mean shot length is the one category you scored well in, 78); the cost is that
the climax cannot feel faster than the rest.

**Where attention probably drops in the gnome video:**
| Time | Why |
|---|---|
| 0:00-0:05 | Description, no question yet (see above). |
| 0:15-0:20 | Three gnome intros in a row with the same shape (whip in, gnome, pull back, whoosh). Fun props, but the story does not move; the reference spends this slot on gags that prove the rule. |
| 0:37-0:41 | New location (kitchen), slower camera, a line ("Somebody has to stand watch") the viewer can't use yet. Needed later, but costs momentum now. |
| 0:48-0:57 | Pies, dog, lullaby, tomatoes, hose: five gags in 9 s with the same sentence pattern ("They ..."). The watcher called it "slightly overcrowded". Each gag is the same size, so it does not escalate. |
| 1:08-1:21 | 13 s with no music (wind only, -10 dB) and abstract lines ("Gnomes don't sleep all day because they're lazy"). The silence after Crack! is your best moment; the explanation after it is where it can sag. |
| 1:34-1:40 | After the climax: snoring, mayor in tomatoes. Soft, but short. |

**Where it climbs:** 0:05-0:11 flash-forward; 0:29-0:31 Flossie on one leg, match cut to the girl on one leg; 0:45
first horn with the music cut; 1:05-1:12 Crack!, music out, heads turn (strongest); 1:32-1:34 Wobble x3; 1:46 Bram's
final wobble (good button, hard cut).

**Weakest:** 1:14-1:21, the lore explanation. **Strongest:** 1:05-1:12, the fall and the silence.

**Reference:** strongest 1:15-1:32 (zero, stone legs, the loophole, the flip, the music swell); weakest about
0:30-0:36 (wheelbarrow montage, plain walk cycles). Its "Running is for emergencies only" at 0:17 is a promise the
climax pays off 45 s later. Your equivalent promise ("Never wake a gnome") is just as strong, but it comes at 0:21
and nothing on screen keeps it in view.

**Ending.** Reference: a thematic loop, not a literal one (the same street, now upside down). Gnome: a strong visual
callback (the garden, Flossie, now two kids on one leg) and a joke button, but the last line ("Bram's still the
wobbliest") does not lead back into the first, so there is no replay pull.

## 5. Camera and cinematography

| | Reference | Gnome |
|---|---|---|
| Default shot | Static, eye level, medium | Close-up (44 of the 81 shots), push-in on 79 of them |
| Moves | Tracking only when someone moves (wagon, pogo, stroller); push-in on the "NO RUNNING" sign; zoom onto the counter at "300 steps left"; shake only in the sprint; drop to floor level at the stone moment | Push-in 4-53 % on 79 of 81 shots; shake on 18 shots; whip-in on 9; heavy whip blur (the frame review found full smears at "the mayor sang", "her name is", "Bram got a new") |
| Close-ups used for | Information: the number on the chest | Faces and props, often too tight to read in the fair (zaiyh's note on render 1) |
| Saves energy for | The climax | Spread evenly |

The reference's camera rule is simple: **the camera moves when something in the story moves.** The counter close-up
is the most important shot in the video and it is just a zoom onto a number. In the gnome video every shot pushes in,
so the push-in means nothing; the shakes on "has a garden gnome" (0:01) and "Bram calls me Bird Legs" (0:33) carry
the same weight as the shake on Crack! (1:05).

What to do in your engine:
- Make "static" the default (push-in 0-5 %). Allow a real push (20 %+) only on: the rule line, the first eye opening,
  Crack!, the realization, and the climax.
- Shake: at most 4 times in the whole video (first horn, second horn, Crack!, final wobble).
- Whips: only into a reveal (the army, Flossie on the ground). Check one mid-whip frame for each.
- Use tracking where the story moves: a low tracking shot with the gnome running into the garden (1:03), tracking
  alongside the girl climbing the fountain (1:22).
- Give the stakes their own close-up the way the reference does with the counter: a Zzz bubble or an "AWAKE" number
  (see section 9).

## 6. Character behavior and animation

**Reference (from the watcher, with the counter making most moves readable):** idle breathing and small eye tracking at
0:00; a grin and head bob at 0:01; the mother gasps and **grabs his wrist** at 0:25 (a physical action, not just a
face); bystanders **freeze** at 0:56; at 1:17 the legs turn to stone and he **falls forward onto his hands**, then
flips and walks inverted; at the river he grabs the handle **with one hand**; Rosie laughs upside down; the mother
hugs so hard "I almost fell over". The animation itself is plain (default walk cycles, simple faces); what works is
that **each big beat is one clear physical action** you can read with the sound off.

**Gnome:** more expressive faces than the reference (81 shots with face changes such as asleep → determined → stern,
hollowShock → holdingTears) and good gestures (swordRaise, dig, blowHorn, throwOver, sprayHose, yawnStretch,
oneLegShake, wobble). The problems are about staging, not acting:
- Gnome faces ride only on the mouth (the hat hides the brows, per notes.md), and many gnome shots are close-ups at
  night, which the frame review found near murky. The gnome anger is hard to read at phone size.
- The hero's key emotion beats are faces in close-up (0:30 proud, 0:36 embarrassed, 1:13 holdingTears, 1:20
  determined). The reference shows its hero's feelings through **actions with his body** (jumping out of the
  wheelbarrow, falling onto his hands).
- Anticipation is missing before the two biggest actions: the gnome bump on Flossie (1:03-1:05) goes straight to the
  crack; the climb (1:22) goes straight from determined face to climbing.

How to make emotion read without words:
- Flossie: a 3-frame lean before she tips, then the crack, then a bounce on the grass (follow-through).
- The girl before she climbs: looks at the crowd that laughed at her, **one breath** (shoulders up, down), then climbs.
  That is the reference's "Nobody wanted to waste their steps, so I ran" in body language.
- Leg shake: grow it in three steps (small → visible → whole body), each with a matching sound.
- Gnomes falling asleep: a chain reaction (one head nods, the next, the next) along a row, wide enough to count.
- Bram: the look-Flossie, look-her beat (1:28-1:30) is the best acting moment you planned. Give it a held two-shot
  (1.5 s, no camera move) instead of two separate close-ups.

## 7. Emotions and storytelling

Reference: curiosity (0:00-0:17) → fun and freedom (0:19-0:25) → shock (0:25 "300 steps left") → loneliness (0:30-0:36)
→ a private joy (0:36-0:44, handstands) → fear (0:44-1:02) → a brave choice with a known price (1:02) → dread
(countdown) → loss (1:17 stone) → aha (1:20) → triumph (1:24-1:36) → warmth (hug) → laugh (town on its hands).
**It sets up an emotion, raises it, and pays it with the thing it set up:** the lonely handstands become the rescue.

Gnome: curiosity (0:00-0:11) → whimsy (0:11-0:20) → caution (0:21) → pride and embarrassment (0:30-0:37) → warmth
(Grandma) → chaos and comedy (0:41-1:02) → shock (1:05) → silence and grief (1:08-1:13) → understanding (1:13-1:21)
→ resolve (1:22) → strain (1:24-1:28) → friendship (1:28-1:31) → comedy (wobbles) → warmth and a joke (end).
Good arc, with real emotional contrast between characters (Bram mocks at 0:33, joins her at 1:30). Three gaps:
1. **The hero causes nothing until 1:22.** Bram blows the horn, the gnomes do the chaos, a gnome breaks Flossie. In
   the reference the hero's choice is the turning point. Give her a decision before the climax (she sees the army
   heading for the empty spot and runs toward it).
2. **The cost is not on screen.** Standing on one leg costs her nothing we can see. Make it cost her pride: the kids
   who chanted "Bird Legs" are watching. That ties the mockery (0:33) straight to the climax, as "Wheelbarrow Boy"
   ties to the reference's sprint.
3. **The twist asks for belief instead of giving an "aha".** The reference's loophole can be checked ("it only counts
   steps your **feet** take"). Yours can be planted the same way: show at 0:26 that every gnome faces Flossie, and
   show **once, early,** that a gnome's eye opens when she wobbles (the opening above). Then "The gnomes weren't
   guarding the town. They were watching Flossie" becomes an aha the viewer almost got first.

## 8. Editing, sound and visual effects (working together)

The reference ties **picture, sound and stakes to one device**: the counter. Every tick is a sound; at the climax the
numbers are the dialogue ("300 ... 250 ... 200"), the beeping speeds up, the chest blinks red, the camera shakes, then
**zero** and a stone thud. One idea carries the edit, the sound and the VFX at once. Music is a light synth bed under
the whole thing, with a heroic swell on the loophole. Captions show keywords.

Gnome: the sound work is careful (103 events), and the music cuts are your best edit choices: the bed drops out on the
first horn (0:45.1) and fully on Crack! (1:05.0), comes back soft on "Grandma was right" (1:19.3) and full on the
climb (1:22.0). The squeak used only three times (intro, a -16 dB callback at 1:14.9, the new leg) is a smart motif.
What does not add up:
- **Many separate effects, no single device.** Risers (0:00, 0:03.5, 0:19.7, 0:45.6, 1:04.2), whooshes on every whip,
  pops on reveals: each is fine, but they all say "something happened" with the same weight.
- **The silence is long and abstract.** 1:05-1:19 is about 14 s of wind at -10 dB under explanation lines.
- **The best sound idea is missing: the snore.** Snores appear only at 1:34-1:37. If a soft snore chorus runs under
  every daytime street shot from 0:00, then the snore stopping on Crack! **means** "they are all awake", and the snore
  coming back at 1:34 is the payoff. That is your version of the counter's tick: the stakes become something you hear.
- Effects too small for a phone (frame review: tiny tomato splats, horn blast barely visible); whip blur too heavy.
- Captions: 3-word phrases (zaiyh's choice) sat over chins in the last three shots.
- Lighting: your lit 3D world is far richer than the reference's default Roblox look; keep that. Night close-ups need
  more fill.

## 9. Technique table

| Reference technique | What it does | Gnome video now | Change |
|---|---|---|---|
| Rule in the first sentence (0:00) | Premise and question in 3 s | Rule at 0:21.7; first line is description | First line: "In my town, a hundred garden gnomes stay asleep only while this plastic flamingo stays on one leg." |
| Visible meter on every character (chest counter) | Stakes you can read at a glance; makes the climax a countdown | No visible meter | A Zzz bubble over every sleeping gnome (or a small "AWAKE: 0" counter in the corner of street wides). It pops on wobbles, all pop on Crack!, refill one by one in the climax. |
| Sound tied to the meter (tick per step, beeping countdown, thud on zero) | The ear follows the stakes | Separate risers and whooshes | Snore chorus under street shots; stops dead on Crack!; returns as gnomes drop off; a heartbeat under the leg shake. |
| Show the cost early (0:07 stone legs) | Dread is planted before the crisis | The cost (gnome chaos) is told at 0:09, shown at 0:48 | In the hook, one gnome eye snaps open when Flossie wobbles. |
| Rule-proving gag montage (0:09-0:17: wagons, zip-lines, pogo) | Builds the world and the joke at once | Gnome intros (lantern, shovel, sword) | Replace or follow with 3 rule gags, 1.5-2 s each, one static shot each: the mailman tiptoes past in socks, the ice-cream truck plays its song on a triangle, a birthday party whispers "surprise". |
| Hero's skill shown with feeling (0:36-0:44, "the only thing I can still do for fun") | The payoff later feels earned | "I can do it for a whole hour" (a boast) | Add a reason she does it: she does it next to Flossie every day "so Flossie isn't the only one". |
| Hero's costly choice (1:02 "Nobody wanted to waste their steps, so I ran") | Turns the hero from witness into the cause | 1:22 "I climbed onto the fountain" | Before the climb: wide of the crowd who called her Bird Legs; she looks, breathes, climbs. VO: "Everyone who called me Bird Legs was watching." |
| Countdown climax with numbers (1:04-1:16) | The longest, tightest stretch; dread then release | "One gnome yawned. Then ten." (4 s) | Counter visibly dropping: AWAKE 100 → 74 → 31 → 9 → 0, each step a faster cut and a bigger leg shake, then hold on 0. |
| Camera moves only when something moves | Motion means something | Push-in on 79 of 81 shots, 18 shakes, 9 whips | Static by default; push on 5 beats; shake 4 times; track only real movement. |
| Loophole twist the viewer can check | Satisfying aha | Lore line | Plant "they face Flossie" (0:26) and "an eye opens when she wobbles" (0:01); then the line "They weren't guarding the town. They were watching Flossie." |
| Town adopts the hero's trait (1:45) | Warm and funny ending, the hero's oddness wins | Two kids on one leg | Last shot: the whole lane on one leg at noon, the kids who mocked her too; Bram wobbles last. |

## 10. Improved gnome Short: example timeline (about 1:49)

Same cast, sets and story. The new lines are only examples: zaiyh approves the script.

| Time | Picture and camera | Action and acting | VO (example) | Sound |
|---|---|---|---|---|
| 0:00-0:01.5 | Low wide down the lane, static | Every gnome asleep with a Zzz bubble; Flossie wobbles | "In my town, a hundred garden gnomes stay asleep..." | Snore chorus; squeak on the wobble |
| 0:01.5-0:03 | Close-up Flossie's leg, then nearest gnome; quick push | Leg tips; one Zzz pops; one eye cracks open | "...only while this plastic flamingo stays on one leg." | Snore cuts for one beat, "tink" |
| 0:03-0:06 | Flash-forward: low angle, army charging the lens (one whip) | Gritted-angry gnomes, sword raised | "And one day, she fell." | Riser, sword shing, hard cut to the lane |
| 0:06-0:14 | 3 static rule gags, ~2.5 s each, medium shots | Mailman tiptoes in socks; ice-cream truck plays a triangle; party guests whisper "surprise" | "So nobody makes noise. The mailman..." | Tiny sounds for each gag, snore under all |
| 0:14-0:20 | One night shot, slow crane past lantern / shovel / sword gnomes awake | Gnomes on patrol, all facing Flossie | "At midnight they wake up and guard. And every gnome on our street faces our flamingo." | Lantern creak, quiet night bed |
| 0:20-0:24 | Close-up sleeping gnome, static (the warning) | Gnome sleeps; one twitch | "There's only one rule. Never wake a gnome in the daytime." | Music drops to half, snore up |
| 0:24-0:29 | Flossie, then match cut to the girl on one leg beside her | Girl lifts leg in the same pose | "Her name is Flossie. She stands on one leg, and so do I. Every day, so she isn't the only one." | Squeak (motif 1) |
| 0:29-0:35 | Two-shot Bram pointing, then wide of kids laughing | Bram's laugh; girl's shoulders drop, she puts her leg down | "Bram calls me Bird Legs. Now everyone does." | Kids laugh |
| 0:35-0:39 | Grandma **in the garden** beside Flossie (no new set), static medium | Grandma straightens Flossie gently | "Grandma always says: somebody has to stand watch." | Music soft |
| 0:39-0:46 | Fair wide, Bram with the air horn (close-up), static | Bram's grin, big squeeze | "Then came the Summer Fair. Bram got a new air horn. At noon, he blew it." | Music cut on the horn; horn blast ring visible |
| 0:46-0:49 | Street wide: Zzz bubbles pop one after another; eye snap close-up (shake 1) | Gnomes open eyes, gritted | "Every gnome on our street woke up." | Snore stops dead; riser |
| 0:49-0:58 | Escalating chaos, each gag bigger, alternating wide / low close-up | Pies stolen → dog chased → tomatoes on the mayor (big splat) → hose stolen, Bram's dad soaked | "They stole pies. Chased the mayor's dog. Threw tomatoes at the mayor. Then they took the hose." | Each gag one clear sound, rising pitch |
| 0:58-1:02 | Bram blows again (shake 2); overhead reveal of the green full of gnomes | Bram's panic, horn squeeze | "So Bram blew it again. It woke every gnome in town." | Horn x3 echo; music back, hard |
| 1:02-1:05 | Low tracking shot with one gnome running into the garden | Gnome bumps Flossie; Flossie leans 3 frames | "Then one ran into our garden." | Footsteps, a held breath |
| 1:05-1:07 | Flossie falls; close-up on the snapped leg (shake 3, the only one here) | Bounce on the grass, leg rolls | "Crack!" | Plastic snap; **music and everything out** |
| 1:07-1:12 | Static wide; heads turn slowly to the empty spot | Gnomes' mouths fall open | "Everything went quiet. Every gnome turned to look at the empty spot." | Silence, one leaf rustle |
| 1:12-1:17 | Slow push on the girl; quick flash of the 0:01 eye opening | Realization: eyes widen | "That's when I got it. They weren't guarding the town. They were watching Flossie." | Squeak at -16 dB (motif 2) |
| 1:17-1:21 | Wide of the crowd of kids who mocked her, then her face | She looks, breathes in, shoulders up | "And everyone who called me Bird Legs was watching." | Music back very soft |
| 1:21-1:24 | Tracking shot beside her climbing the fountain; low angle as she lifts her leg | Climbs; lifts leg, arms out | "Somebody has to stand watch." | Music swell starts |
| 1:24-1:32 | Countdown: "AWAKE 100 → 74 → 31 → 9" corner counter; cuts get shorter (1.2 → 0.8 s); leg shake grows | Gnomes yawn and drop in chains; her leg shakes harder; Bram looks at Flossie, at her (held two-shot) | "One gnome yawned. Then ten. My leg started to shake. Bram looked at Flossie. Then at me." | Snore comes back in layers; heartbeat under the shake |
| 1:32-1:36 | Two-shot on the fountain, static; three wobbles, each bigger | Bram climbs, lifts his leg; Wobble x3 | "He climbed up next to me. Wobble. Wobble. Wobble." | Slide whistle rising each time |
| 1:36-1:40 | Golden hour wide: "AWAKE 0" | All gnomes snoring; mayor in tomatoes | "One hour later, every gnome was snoring." | Full snore chorus, music warm |
| 1:40-1:47 | Garden, golden hour: Flossie with a glued leg; pull back to the whole lane on one leg | Kids who mocked her now on one leg too | "Now Flossie has a new leg. And every day at noon, the whole street stands watch." | Squeak (motif 3) |
| 1:47-1:49 | Medium on Bram, static, then cut (shake 4) | Bram nearly falls, recovers for a split second | "Bram's still the wobbliest." | Slide whistle; cut on the wobble, which matches Flossie's wobble at 0:00 for the loop |

Totals for this plan: about 45 shots (mean about 2.4 s; fast stretches only at 0:49-1:02 and 1:24-1:32), 4 shakes,
2 whips, pushes on 5 beats. If that shot count is too far from the lab's target, keep more cuts inside the fair chaos
and the countdown, not in the setup.

## 11. Final verdict

1. **The reference does best:** one visible device (the chest counter) carries the premise, the stakes, the sound and
   the climax, and its first sentence is the whole premise.
2. **The gnome video does best:** a far richer lit 3D world and more expressive faces; the Crack! with the music cut
   and the slow head turns is a real cinematic beat; the squeak motif and the escalating wobbles are good, specific
   craft.
3. **The biggest difference:** the reference makes its stakes visible and audible every second; the gnome video tells
   its stakes and fills every second with camera motion instead.
4. **The three changes that matter most:**
   1. Rule and stakes in the first sentence, with a visible meter (Zzz bubbles or an AWAKE counter) and a sound that
      follows it (the snore chorus).
   2. Spend camera motion on purpose: static by default, push on 5 beats, shake 4 times, whips only into reveals.
   3. Make the climax the hero's costly choice plus a visible countdown, set up by the mockery and an early "eye opens
      when she wobbles" plant.
5. **Borrow:** rule in line one; a visible, audible meter; gags that prove the rule; a skill planted with a feeling; a
   countdown climax; the town copying the hero at the end. **Avoid copying:** the step counter itself, the
   wheelbarrow, the handstand loophole and the baby-in-danger crisis (you already share its skeleton closely; copy the
   techniques, not more of the plot); the long, plain 3-4 s shots in its backstory; its default flat lighting.
6. **Test on the next upload:**
   - The hook line: a rule-first opening vs the current descriptive one (measure stayed-to-watch for the two Shorts).
   - Camera restraint: one video with static-by-default against this one's push-in-everywhere.
   - A visible meter on screen: does the retention curve stay flatter through the setup (0:10-0:40)?
   - A comment prompt built into the story (for example: "What would your town's rule be?" as the last caption).
   - After 2-3 days, pull this video's retention curve (vidiq_channel_analytics, audience_retention, video==Ct4quEM3oYU)
     and stayed-to-watch (needs the vidIQ browser extension), and check the estimates in section 4 against the real
     drops at 0:05, 0:15-0:20, 0:48-0:57 and 1:08-1:21.
