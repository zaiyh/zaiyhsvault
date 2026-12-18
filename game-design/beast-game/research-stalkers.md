# Stalker research: Mr. X (RE2 remake) and Nemesis (RE3), for the Beast (2026-12-18)

## What the developers said
**Mr. X** (RE2 remake director Kazunori Kadoi, PC Gamer, 2019):
- **Real footsteps:** his footsteps are real. If you hear him, he really is close; the sound is never faked to scare you.
  The steps are a mix of many recorded impacts, made to sound heavier than any real person.
- **Lost you = searches like a person:** he walks random routes, checking each area and moving from one to the next.
  Any nearby sound, or a glimpse of you at a distance, sends him straight toward you.
- **Senses sharpen over time:** if he hasn't found you for a while, his senses get sharper, so he finds you more
  easily. This is the hidden rubber band.
- **Gunfire is the loudest cue.** Key moments (picking up an important item) force an encounter on purpose.
- **Not tied to rooms:** in the 1999 game he was mostly scripted and stayed in one area. In the remake he hunts you
  across the whole station, rooms apart. Writers also credit the police station's layout (loops, corridors, doors)
  as much as his AI.
- **Safe rooms:** he can't enter save rooms. Tension comes from swinging between danger and relief.

**Nemesis** (RE3 1999 producer Shinji Mikami; RE3 remake producer Peter Fabiano):
- **The aim is paranoia.** Mikami: after the first fight he disappears, and you live in constant dread of the next
  attack. In 1999 his appearances were mostly scripted but felt random.
- **Fight or flight:** you choose to run or fight. Downing him gives a reward (weapon parts), but he always comes back.
- **Faster than Mr. X:** the remake's Nemesis is built on Mr. X's AI but is faster. He leaps long distances to land
  next to you, grabs with tentacles and uses weapons. He is harder to outrun than plodding Mr. X.
- **Music:** a pounding track plays while he's on you. Reviewers note too much scripting made the remake more
  predictable, and so less scary.

## Our Beast already does
Moods (wander, investigate, chase, search, lured); real footstep sounds from his real position; hearing loud moves
(sprint, jump, slide); sight that is blocked by walls; a heartbeat that speeds up as he gets closer; search near
hiding spots; sniffing out campers (CampSeconds); bottle lures; anger from greed; blackouts during long chases; the
train as the safe room; "NO SEEDS, NO TRAIN" frenzy.

## Worth adding (ranked: biggest scare per hour of work)
1. **Senses sharpen while he can't find anyone** (Mr. X's hidden rule). Hearing and sight range grow about 10% every
   20 s since he last saw anyone, up to +50%, and reset on a chase. This stops long safe hides without feeling like
   cheating. About 1 h.
2. **Search room by room.** When he loses you, walk a route through the nearest 3–4 rooms (the houses list in each
   stop's json) like a person clearing a building, not random points. About 2 h.
3. **Forced beats** (Mr. X's key items, Nemesis's set pieces). The first seed picked up sends him to investigate
   that room. The seed that fills the hopper gives a roar, and he heads for the train door, so the final dash is a
   chase. About 1 h.
4. **Door slams and distant roars** that come from his real position, so players can track him by ear (real
   footsteps, never fake). About 1 h with the sounds we have.
5. **Nemesis leap.** If he is far behind in a chase and loses sight for 3 s or more, he leaps (big jump animation +
   landing shake) to a waypoint near the player but out of sight, so players can't simply outrun him. Must be rare
   (one per chase) or it feels unfair. About 3 h.
6. **Fight or flight.** A rare item (flare or firecracker) stuns him for 5 s; stunning him drops a bonus seed.
   Fits the planned shop. About 3 h.
Keep out: making him appear by script only. Reviews of the RE3 remake say that made Nemesis predictable.

## Sources
- PC Gamer, Kadoi interview: https://www.pcgamer.com/resident-evil-2s-director-talks-mr-xs-ai-scary-footsteps-and-the-dmx-mod/
- Den of Geek, Fabiano interview + Mikami quote: https://www.denofgeek.com/games/resident-evil-3-nemesis-changes-gameplay/
- Game Informer, Nemesis design: https://gameinformer.com/2020/03/05/how-resident-evil-3-made-nemesis-scarier-than-mr-x
- GamingBolt, Nemesis vs Mr. X: https://gamingbolt.com/nemesis-vs-mr-x-in-remakes-whos-the-better-stalker
- NPR review of the RE3 remake: https://www.npr.org/2020/04/09/830199371/remade-resident-evil-3-looks-great-plays-well-its-just-not-quite-as-scary
