# Playtest 4: what to check (2026-12-21)

Everything below is built and checked in the editor (pictures in refs/), but not played. Tick what works and say what doesn't.

The game is on the fast TEST schedule:
- 1st event at 1 min, each event lasts 3 min, then 1 min gap.
- Meteor/lightning strike every 15 s during events.
- Lab Meltdown at 21 min, for 3 min.
- Star monster every 10 s.

## Layout (playtest 3 asks)
- [ ] Labs sit back against the side walls; lab name/lock sign is on the roof, readable from the belt.
- [ ] The lane from the belt to each lab has no gap.
- [ ] Hub shops at the belt start, facing the belt:
  - Right side: Lab Store, Rebirth Shop (new stall with the orb), Lucky Wheel.
  - Left side: Fusion, Waves, Luck Lab.
- [ ] Every shop's prompt is on the model's counter/front, about chest height, and opens its screen.
- [ ] Lab stand buttons and plinth (shelf) buttons are on the models, not on the floor.

## Star lane
- [ ] About every 10 s a star monster comes out of the star gate (behind the dispenser, right side).
- [ ] It walks the yellow star carpet, turns, and joins the main belt facing the way it walks.
- [ ] Its Buy prompt rides on the monster.
- [ ] The star carpet scrolls the same way the monster walks (if it scrolls backwards, tell me).

## Look
- [ ] No white/cream haze over the screen from the moment you spawn (it was the HUD lightning layer stuck on, not fog). Say if anything is now too dark.
- [ ] Hub props look sharp up close (4K textures).

## New (built while you were out)
- [ ] Heist alarm: when someone carries a monster out of your lab, a siren goes off there and the sign flashes THIEF! (needs a 2nd player or a friend).
- [ ] Daily streak: on your first join of the day, a "Day N login streak!" notice and cash on your collect pad. Joining again the same day gives nothing.

- [ ] Daily quests: Settings/Stats page shows "Daily quests: Buy x/10  Steal x/2  Collect x/5"; finishing one pays cash, all 3 give x2 money.
- [ ] Traps (bought at the Item Shop, placed where you stand): anyone but you sets it off, gets slowed and popped up, and drops what they carry. A friend you let in only sets it off while carrying a monster.
- [ ] Codes: kiosk in the hub past the Luck Lab. Turn the 4 dials to 1 0 0 0, press ENTER: +$25k, once only.

## Glass labs + textures (built 2026-12-21, later)
- [ ] Labs are almost all glass with lit pillars: can you see the monsters inside from the hub? Is the glass clear enough?
- [ ] Each lab look (Dragon, Spiral, Blood Moon, Toxic) still fits the building (no rings or pipes floating on the glass).
- [ ] Upstairs (floor 2) is a specimen room: tanks, benches, planters, a small tree. Nothing blocks the stairs.
- [ ] Two planters outside each lab's front windows; nothing in the way of the door or the spawn.
- [ ] Monster name tags inside labs stay under the ceiling (Giant/tall monsters too), not poking into floor 2.
- [ ] Hub props (shops, stalls, fountain, tanks) look sharp up close now (they were showing at 1/4 size before).
- [ ] Monsters: all 38 have sharper textures now (no credits spent). Sharp enough on the belt and up close?
- [ ] These 9 had no texture while walking; they should be in full colour now: Spiralord, Brainstalker, Coatrat, Fangrave, Fungo, Hexhound,
  Howlgrim, Stitchy, Voltjaw.
- [ ] Metal parts are brighter (brass, copper, steel, as Meshy made them; they had been baked too dark). Good, or too bright?
- [ ] Collect quest: only collects worth 20+ s of income count (stepping on/off the pad fast does not). Swap-buys on full shelves count for Buy.
- [ ] Stats page: 4 lines fit the box, last line is "Quests: Buy x/10 Steal x/2 Collect x/5".

## Still waiting on you
- Walking monsters "lose colours" / some "lie down" on the belt: which monster, and a screenshot.
- Combat: one hit only (no charged R2), knockback + stun like STB (PLAYTEST-1 #2, #5).
- When the testing is done: say so, and I put the real event timings back (PUBLISH-CHECKLIST).

## Sky and light (2026-12-21)
- [ ] Warm late-afternoon look outside events: golden sun, long shadows, a gradient sky (orange low, purple, deep blue high), light warm haze far away. Not washed white. Say if it's too dark, too orange or too foggy. Events still switch to their own skies.

## Layout fixes 2026-12-21 (after playtest 4)
- [ ] Each lab is ONE glass lab (no old round-window lab); during Toxic Storm / Blood Moon only the trim colour changes.
- [ ] Luck (star) portal stands beside the main machine facing down the belt; star monsters come out of it and walk the
      curved yellow lane onto the main belt.
- [ ] The whole Lucky Wheel (stand, wheel, spin button, sign) is between the first two labs; spinning works.
- [ ] Rebirth Shop in the back-left corner of your lab; its button opens the Rebirth Shop. No Rebirth Shop in the hub.
- [ ] The old Rebirth kiosk and old sign boards are gone from the hub.

## Evening fixes 2026-12-21
- [ ] No bat in your hands, no NEW WEAPON card on the Rebirth screen. Bar order: SLAP, SHOP, SPEED, PASSES, HOME, TURRET, CLOAK.

## Effects and screens (built 2026-12-21 night)
- [ ] 2 players: grab a monster from the other lab. A red beam stands over the thief and the ground around them glows red; everyone sees it.
- [ ] The beam starts above the monster's name tag and doesn't block the thief's own view.
- [ ] It goes away when the thief is slapped, gets home, is eliminated or leaves.
- [ ] Common monsters have no aura; Uncommon, Rare and Epic faint; Legendary and up strong. Extraordinary is orange, Legendary gold.
- [ ] Monster card: the rarity pill has the right colour, SELL is orange, EXIT grey. LEVEL UP is the button you see first.
- [ ] Rebirth Shop, Wave Shop, Lucky Spin: Close/Exit/Back are grey. Wave bottles are green, blue and purple.

## Stun turret (new 2026-12-22, zaps need 2 players)
- [ ] The bottom bar has a TURRET slot. Scroll to it (two steps back from SLAP): it lights up and says STUN TURRET.
- [ ] Fire with it picked while outside your lab: "Stand inside your lab to place your turret", no cash taken.
- [ ] Fire inside your lab with $100K: it drops near you, $100K is gone, "STUN TURRET ON!". It never lands in a shelf, stand or collect pad.
- [ ] It looks sharp, its head swings side to side, and you can read the countdown on top from the door.
- [ ] Fire again while it runs: "Your turret is still on (..s)", no cash taken.
- [ ] It does not zap you.
- [ ] 2 players: they walk in and get zapped: lightning, zap sound, freeze about 1 second. Then no zap for 3 seconds.
- [ ] 2 players: they grab a monster and get zapped: it drops and walks back to its shelf.
- [ ] 2 players: standing outside the lab, even right at the wall, they never get zapped.
- [ ] After 60 seconds the turret and countdown are gone, and you can buy another.
- [ ] Too strong, too weak, or wrong price? Every number is a setting.

## Ghost Cloak (new 2026-12-22, being hidden from others needs 2 players)
- [ ] The bottom bar has a seventh slot, CLOAK. Scroll to it (one step back from SLAP): it lights up and says GHOST CLOAK.
- [ ] Fire with less than $50K: "The Ghost Cloak costs $50K a use", no cash taken.
- [ ] Fire with $50K: a puff of pale smoke and a ghostly whoosh, $50K is gone, you disappear, and the words over the bar count down INVISIBLE 10s, 9s...
- [ ] The slimy paw and anything in your hands disappear too. Scroll while invisible: nothing pops back into your hand.
- [ ] You move a little faster. SPEED says "No speed boost while invisible".
- [ ] After 10 seconds: smoke, you're visible, the paw is back, normal speed.
- [ ] Fire again right away: "Ghost Cloak ready in 45s", no cash taken.
- [ ] Use it, then slap: you turn visible and the slap still happens.
- [ ] Use it, then take a hit: you turn visible, and you are NOT knocked out by one small hit.
- [ ] 2 players: they can't see you at all: no body, nothing floating in the air, no paw, no name. Can they hear your footsteps?
- [ ] 2 players: grab their monster while invisible: you turn visible at once, with the red light and the monster over your head.
- [ ] 2 players: a locked door still stops you, and their turret still zaps you.
- [ ] Too strong, too weak, or wrong price? Every number is a setting.

## Slap glove (new, needs 2 players for the hit)
- [ ] The slimy paw floats at your right side at chest height, fingers pointing right, not on your hand.
- [ ] It stays with you while you walk, sprint, jump and turn (no lag, no floating away). Also after HOME and after an elimination.
- [ ] Fire: the paw pulls back, shoots out about 2 m in front, whips across and springs back. Loose, not stiff? Far enough? Try PC, controller and phone.
- [ ] Scroll to SHOP: the paw disappears. Scroll back to SLAP: it returns.
- [ ] Slap another player close in front: they fly back, freeze about half a second, you hear the smack and see yellow-green goo.
- [ ] Slap a thief carrying a monster: the monster drops and walks home.
- [ ] One player inside a lab, one outside right behind the wall: the slap does NOT hit. Through the open door it does. (New 2026-12-22.)
- [ ] 2 players, laser door LOCKED, one on each side: the slap does NOT go through, either way. (New 2026-12-22.)
- [ ] Look at the Fuse Machine, Star Gate and stalls up close: clean edges, no torn pipes, and the game still runs smoothly. (New 2026-12-22.)
- [ ] The slapped player can't be knocked again for 3 seconds (still drops monsters).
- [ ] With a stolen monster over your head you can't slap ("Can't slap while carrying a monster").
- [ ] Clicking buttons in the shop screens does not swing the paw.
- [ ] Rebirth: "+ STRONGER SLAP", and the next slap pushes further.

- [ ] Scroll to a slot and press Fire with empty hands: does it still open? (The slap uses the same Fire button; try a phone too.)
- [ ] Fortnite's own item box at the bottom right is gone.
- [ ] Lab Store, Luck shop and Lucky Wheel: walk up, the prompt appears, it opens.
- [ ] Trap button beside your door and the 5 keypad buttons face you.
- [ ] Far end of the belt: it reaches the wall and monsters disappear behind the curtain.
- [ ] You start on your lab's lane facing the belt and the MONSTER LAB sign (also after HOME and after an elimination).
- [ ] Belt is deep teal, not white; monsters on it are easy to read. Grass calmer.
- [ ] Walls are dark violet with the lab skyline behind them; nothing floats or pokes through.
- [ ] Inside the lab: warm light at the stands, not green.
- [ ] During an event: no thick haze (the second fog layer, 0.03, is now 0).
- [ ] PC/controller: does Fire open the picked bar slot with empty hands? Mobile gets its own buttons (Epic's docs).

## Bug hunt fixes (2026-12-21 night)
- [ ] Settings: MUSIC off stops the music, SFX off stops monster cries, sirens, the slap, the zap and the cloak. On brings them back. (Neither did anything before.)
- [ ] Sounds fade with distance now (before, every sound played at full volume everywhere): a monster cry is loud beside you and gone about 50 m away (roughly 4 labs).
      Too quiet anywhere?
- [ ] Click BUY or CLOSE in any screen with TURRET or CLOAK picked: nothing gets placed or used, no cash taken.
- [ ] After an event the timer counts down from 1:00, not stuck on 0:00.
- [ ] 2 players, your shelves full: stealing a better monster replaces your weakest and tells you what it sold for. A weaker one can't be grabbed.
- [ ] 2 players: make a thief drop a monster right after the grab. Its name tag comes back with the right level.
- [ ] Leave and rejoin: STEALS on the leaderboard is still there.
- [ ] Monsters up close: sharp, no blue or brown specks, no patchy glow. If they look blurry, say which one and send a picture (editor pictures can't show this).
- [ ] Brainstalker: you can see the brain in its head, not a flat pink ball.
- [ ] Full server, if you can get one: every monster is visible on every shelf (sparkle effects may be fewer).

## Cleaner monster textures (new 2026-12-22, never played)
- [ ] Cogwraith, Mothrax, Plasmaray, Fangrave, Spiralord, ReactorRex, Pogoblin: no stray coloured bits, and they still walk and glow normally.

## 9 new monsters (new 2026-12-22, never played)
Epic: Chompvine, Shockfin, Scalpede. Mythic: Vialwidow, Shardhulk, Dreadlure. Secret: Plaguebeak, Rustreaper, Cryotitan.
- [ ] They come down the belt, and the name, rarity and price over their heads look right.
- [ ] Buy a few: they walk home (legs moving, not sliding or vanishing) and stand on the plinth facing out.
- [ ] Each has its own cry near you, not too loud.
- [ ] Open one's card: its own picture shows, plus the right name and price.
- [ ] Monster Book: 48 monsters over 2 pages, and your old finds are still there.
- [ ] Still smooth with several on the belt and in the labs? They have more detail than most older ones.
- [ ] **Valerie** (Secret vampire, white hair, sweater and overalls, small wings): deep blood-red aura, not black like the other Secrets and not
      mixed up with the lighter red of Mythic. Walks home with her hair hanging still. Her bat squeak sounds right. Her card shows her.

## The 31-item list (built 2026-12-22, never played)
Alone:
- [ ] Every machine's button is in front of it, and opens from the front.
- [ ] Lucky Wheel: the camera pulls in, the wheel spins smoothly, slows, and stops on the prize you get. Leaving puts the camera back.
- [ ] Star Conveyor: the galaxy in the star turns; monsters come out much faster than before.
- [ ] Item Shop: buy a hand, the speed boost, the turret, a cloak, a trap. Hand looks right and the slap looks smooth.
- [ ] Place a trap outside; it refuses inside someone else's lab.
- [ ] Lock is in the middle of the back wall; one press locks downstairs and upstairs. Outside stairs work.
- [ ] Buying a monster plays its own sound. Monsters face forward in the lab.
- [ ] Main belt is mostly Common, Uncommon, Rare.
- [ ] No x2 after buying. MONEY RUSH shows up on its own (first one about 5-13 min in).
- [ ] Events (first at 1 min): giant wave, geysers, sound; sky changes colour. Is it too much, or does it lag?
- [ ] Buy a Mutation Wave: wave, its own sky and belt colour.
- [ ] Monster Book: every monster has a picture on every tab.
With a second player:
- [ ] In their lab you can only steal (other prompts may still show; tell me if they do anything).
- [ ] Slap, trap, turret and cloak on another player.

## Rain, titles, less lag (new 2026-12-22 night, never played)
- [ ] Every event and bought wave has its own rain: blood, acid, fire, sparks, heavy rain, slime, snow (Frozen), ash (Shadow). It follows you, and it's dry inside labs.
- [ ] Rain, fire and wind sounds play with it and stop after. SFX off mutes them.
- [ ] Any coloured straight lines across the map? There should be none (tell me if you see one).
- [ ] Blood Moon, Demon Night and Shadow wave: grass is readable, not black.
- [ ] Titles on Secret, Extraordinary and ???: DESTROYER (orange), DEMON (red), ANGEL (light blue), OMNIPOTENT (gold) under the name. While testing, every event sends one down the belt.
- [ ] A titled monster costs more and earns more; the title is still there after buying, fusing, stealing and rejoining.
- [ ] Name signs turn to face you, on the belt and in the labs.
- [ ] The belt ride looks smooth. If it stutters or a monster jumps, tell me.
- [ ] Less lag than last time, most of all when an event starts?

## Saving, offline cash, bug fixes (new 2026-12-22 late, never played)
Important: a session started from UEFN forgets your save when you close the session. That's Epic's test mode, not our game. Inside one session, ending the game and starting it again should keep it.
- [ ] Buy a few monsters, end the game (keep the session open), wait 2-3 minutes, start the game again. Your cash, monsters, levels, hand, traps and book should be back.
- [ ] On that rejoin: "WELCOME BACK! Away 3m: +$X offline cash on your pad", and the blue PAD line says "(offline cash $X)" until you step on the pad.
- [ ] Turn music off in Settings, rejoin: it stays off.
- [ ] Rebirth: once your slap tier beats your hand, slaps hit harder. The rebirth screen only promises STRONGER SLAP when that's true.
- [ ] Fusion machine: the odds box on the left now lists mutations and titles too. Readable?
- [ ] Lab Store > Luck: the odds list is readable and fits its box.
- [ ] Open any screen, then use the hotbar or another button: no second screen opens on top.
- [ ] Long messages (daily streak, "Bought X! Sold Y") break into two lines instead of running off.
- [ ] Nothing is missing from the map.

## Monster Book (new 2026-12-23, never played)
- [ ] Press NEXT until the left side says "Titles 5 / 5": tabs DESTROYER, DEMON, ANGEL, OMNIPOTENT. Each shows only the 15 monsters that can have a title (one page of cards, no second page).
- [ ] Getting a monster with a title fills its card there. A full title page gives +10% money like the others.
- [ ] Monsters page 2 (the > arrow): the black "MISSING" shapes now match the monster named on the card. Before, they showed the monsters of page 1.
- [ ] Settings: "Book x/1116" counts everything (it could show more found than exist before).

## Map design and store (new 2026-12-23, never played)
- [ ] From the start of the belt: the giant Spiral Man stands behind the far wall and sways slowly. Visible from everywhere, also during events?
- [ ] Four big green tanks along the far wall.
- [ ] A tree in every gap between labs, and you can still get to the outside stairs without bumping into it.
- [ ] Paving under all six shops: you walk onto it smoothly and every shop button still works from there.
- [ ] A trap placed on the paving or a crosswalk lies on top, not half under it.
- [ ] Lab Store: only LUCK, LABS, PASSES and WAVES. The Lucky Wheel still gives its free spin.
- [ ] No extra lag at the far end of the map.

## Walking home (new 2026-12-23, never played; picture: refs/walk_routes_2026-12-23.jpg)
- [ ] A monster you buy leaps off the belt over the rail, walks beside the belt, then down the crosswalk to your lab. It never goes through a shop.
- [ ] Inside the lab its feet are on the floor, not sunk into it.
- [ ] Two players: hit a thief behind a shop, or on the other side of the belt. The monster walks round the shop, leaps over the belt and goes home.
- [ ] The walk doesn't feel too slow (about 5-6 seconds longer on average than before; it earns nothing until it's home).
- [ ] Two players: a thief who steps on a trap sees "TRAPPED! You dropped the monster".
- [ ] Settings: turn music off, leave right away, come back (link code, not an editor session): it's still off.

## DEEP FREEZE, the winter event (new 2026-12-23, never played; picture: refs/deep_freeze_2026-12-23.jpg)
It is the first event on the test schedule, about 1 minute after the start, for 3 minutes.
- [ ] Snow covers the ground, roofs, trees, shops and walls the moment it starts, and is all gone when it ends.
- [ ] Snow falls outside and not inside the labs, and the belt looks frozen.
- [ ] Is it too bright anywhere? Can you still read the signs, tags and buttons?
- [ ] You walk through the snow without bumping into it. Do your feet sink too deep near the walls?
- [ ] More FROZEN monsters than normal come down the belt.
- [ ] No lag when it starts or while it runs.
- [ ] A Frostbite wave bought at the Mutation Waves machine gives snowfall but no snow on the ground.
- [ ] YETLING (the winter-only monster, picture: refs/yetling_2026-12-23.jpg) comes down the belt right as the event starts. In a 3-minute test event expect about 1 or 2 more.
- [ ] He stands and walks right: feet on the floor, facing forward, both arms swinging.
- [ ] Buy him: his picture is on the monster card, and he has his own cry.
- [ ] Monster Book, second sub-page or later: his card is there and unlocks when you get him. Pages can still be completed without him.
- [ ] After the event he never comes on the belt, from Fusion, a wheel or a Mystery Jar.

## Six scary monsters (new 2026-12-23, never played; pictures: refs/scary_five_2026-12-23.jpg, refs/blinkless_2026-12-23.jpg)
- [ ] They come down the belt: Gutterling (Common), Crickneck (Uncommon), Lockergeist (Rare). Gravelynx is Legendary and Hollowsuit is Secret, so those take longer.
- [ ] Are they scary enough, or too scary? Do any still look goofy?
- [ ] Gutterling slithers. Crickneck crawls on hands and feet. Lockergeist waddles on its two arms and the metal box does not bend. Gravelynx prowls. Hollowsuit shuffles with limp arms. Blinkless (Mythic) walks on its hands while the lamp swings.
- [ ] The glow shows: green throat, red crack, white eye in the locker, blue bones, the grin in the helmet, the seven eyes in the lamp.
- [ ] Gutterling, Crickneck and Gravelynx are long and low (about knee high on Common). Too small next to the others?
- [ ] Each has its own cry, its picture on the monster card and its own cards in the Monster Book.
- [ ] Special versions (Frozen, Molten and so on) look right on them.

## Spiral Man boss (new 2026-12-23, never played; pictures: refs/boss_event_2026-12-23.jpg, moves: refs/boss_moves_2026-12-23.mp4)
He is the second event on the test schedule, about 5 minutes after the start (after DEEP FREEZE).
- [ ] The sky turns into a universe, and back to normal after the fight.
- [ ] The statue behind the wall is gone while he leaps over the wall and lands at the end of the belt. Is the leap smooth?
- [ ] The health bar at the top goes down when you slap his feet. 3 minutes: too easy, too hard?
- [ ] "JUMP OVER THE SHOCKWAVE!": jumping in time saves you; standing still knocks you back.
- [ ] Mini universes drop around him. Walking into one gives cash. Do they land where you can reach them?
- [ ] Beating him: he falls, you get cash, and a Secret or better comes down the belt.
- [ ] Not beating him in time: he leaps back over the wall and the statue is there again.
- [ ] Can you see him from the start of the belt? (At the very far end he may be too far away to show.)
- [ ] No bad lag during the fight.

## Friends (new 2026-12-23, never played; needs a second player in your Fortnite party)
- [ ] When a party friend joins: "+10% money while they're here", and your money per second goes up. It goes back when they leave.
- [ ] Settings > LET FRIENDS IN on: the friend walks through your locked door. Off: the door stops them.
- [ ] The lab locks while a friend is inside with your monster: the lasers stop them. Once they drop it they can walk out.

## Mystery Jar (new 2026-12-23, never played; picture: refs/mystery_jar_in_level_2026-12-23.jpg)
About one every 100 s, from the star gate. The cheapest (Rare) costs $7.5K.
- [ ] A winged jar with question-mark eyes comes out of the star gate. Its tag shows the odds ("88% Rare, 12% rarer") and the price.
- [ ] Buy it: it hops home and stands on a plinth, and its tag counts down from 1 minute.
- [ ] At 0 it shakes with a rattle, names flick past, it bursts, and a monster stands there. Does the burst look and sound good?
- [ ] The monster earns money, can be levelled up and is in the Monster Book.
- [ ] Pressing the jar before that says when it opens.
- [ ] Is 1 minute right? Is one jar every 100 s too many or too few? Is 3x the price fair?
- [ ] Two players: a jar can be stolen before it opens, and the countdown starts over in the thief's lab. While it shakes the thief sees "Too late, it's opening!".
- [ ] Settings > sound effects off also mutes the jar and the boss.
