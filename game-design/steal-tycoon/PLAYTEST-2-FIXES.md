# Monster Lab – fixes from your 2nd test video (2026-12-20, 15:21 long)

Taken from your voiceover plus every frame (1 per second). The time is where it shows up in your video.
**[done, untested]** = I changed it before you asked for this list. It's not committed, and I can undo any of them.

## A. Screens and HUD
1. **[done, untested] Monster card picture (2:17).** 14 of the 38 monsters had no picture, which is why the box was black.
   I made the 14 missing pictures and added them to the card. The black box goes away for every monster.
2. **[done, untested] $/s on the tag doesn't change after a level-up (2:49–3:04).**
   The tag over the monster now shows the levelled money per second. It updates on every level-up, after a rejoin, and after a free mutation.
3. **[done, untested] Bottom-right weapon box ("THE KNEECAPPER") (10:38).** I had un-hidden it last round, so I'm hiding it again.
   Side effect: the 5 hotbar items (Weapon, Speed...) won't show either. They never appeared anyway.
   Weapon upgrade and speed boost need another way in (see question Q1).
4. **[done, untested] Left HUD text overlaps and gets cut off (10:38, 7:36).** You can see "x2 2:2PAD $455" and "LUCK 0 (Tier 1) BLOOD MO" cut at the edge.
   I'll re-lay those lines so each one fits, with the boost timer and event name on their own lines.
5. **[done, untested] Grey box under the top-right scoreboard, and LAB / REBIRTHS / STEALS overlapping (7:36).** I'll fix the spacing and remove the empty box.
6. **[done, untested] $/s "up there" must show upgraded money (12:19).** I'll check that the HUD $/s includes levels and boosts and refreshes right after a level-up.
7. **[done, untested] Settings say SOON (1:29).** I'll make Music, Sound Effects and Show Monster Tags work.
   The STATS text spills out of its box, so I'll fit it inside neatly.

## B. Game rules
8. **[done, untested] Rebirth luck too high (1:10).** Rebirth 1 needed 150 luck. It now needs 10, then +10 per rebirth (10, 20, 30...).
   Tell me if you want bigger steps.
9. **[done, untested] Lucky Spin timing (4:58–5:06).** The first spin is free when you join, the 2nd comes 15 min later, then one every 30 min.
10. **[done, untested] "Steal only" monsters can't be got (11:09–11:19).** Secret can now be bought for $15M, and ??? for $500M.
    I still need to update the tag text and the "can't be bought" message to match.

## C. Things placed wrong (I'll place each one by hand at a real spot, then send you pictures before you test)
11. **[done, untested] REBIRTH / COLLECTION / SETTINGS letters poke through the upstairs floor (1:39–1:45).** I'll put them low on their stands under the 2nd floor, smaller.
12. **[done, untested] Lab name sign over the door (2:04–2:11, "make it nice").** I'll make it a clean sign right above the door, sized to fit.
13. **[done, untested] Lock plate (7:39–7:47).** I'll move it to the front of the lab with a "LOCK" label right above it, and remove the old marker.
14. **[done, untested] Monsters too close on the plinths (6:18–6:27).** I'll space the plinths out more.
15. **[done, untested] Hub layout (3:34–3:45, 4:37–5:23, 8:39–9:43).**
    - Lab Store to where you stood, facing the way you showed.
    - The upgrade machines in one line.
    - The slime fountain out of the way.
    - Remove the small random tree, and turn the bench the right way.
    - Fix the flooring patch.
    - Remove the dark cylinder sitting on the floor (8:57).
    - Remove the circle near the wheel (14:39).
    - The FUSION MACHINE / MUTATION WAVES / LUCK LAB labels float in the sky (7:36). I'll put them on their machines.
16. **[done, untested] Shop can't be opened (5:23).** I'll check that the Lab Store button works and sits at the counter.
17. **[walls actually raised 2026-12-20, untested] Map edge (9:01–9:12).** I'll move the hub pieces back toward the wall and make the outer wall 2x taller (it was still 4.5 m until 2026-12-20; now 15 m).
    The option you mentioned instead is making the map bigger.

## D. Looks
18. **[done, untested] Models look low-detail: trees, potion stall, fountain, wheel, Pyrowyrm and more (3:13–3:30, 4:40–4:47, 14:03).**
    I cut every model down to 25,000 triangles. I'll re-import them from the original Meshy files with much more detail kept.
    That costs no Meshy credits.
19. **[done, untested] Variants don't show on the monsters (3:45–4:30, 5:31–5:50, 6:34–7:05, 8:13–8:16, 12:36–12:59).**
    Molten, Frozen, Toxic, Diamond, Crimson, Shadow and Candy only change the name text.
    Each variant needs its own look on the monster: a skin (material) plus an effect, like molten glow with embers or frost and ice crystals.
    This is the biggest job on the list.
20. **[done, untested] Legendary aura has no effects (11:26–11:46).** It should get effects like Mythic's lightning.
21. **[done, untested] Blood Moon / Crimson event (7:10–7:22).** The labs should change during it.
    The event also lasted the whole rest of your test (5:40 to the end), so I'll check its timer.
22. **[done, untested] Grass doesn't look good (6:09).** I'll give it a better grass material.

## E. New feature you asked for
23. **[done, untested] Shop after 3 rebirths (13:20–13:37).** Buy monsters there and have them sent straight to your lab.

## Questions before I start
- **Q1:** With the bottom-right box hidden, how should players use Weapon upgrade and Speed boost?
  My pick: two small buttons on the HUD.
  You also said the weapon upgrade stand inside the lab is "pretty stupid", maybe remove it (7:49). Remove it, yes or no?
- **Q2:** Some of what you said at 7:30 ("nothing on the conveyor… left conveyor"), 10:06 and 13:37 ("put some in the box") didn't come through clearly. What did you mean?
- **Q3:** Order. I'd go A+B first (quick, about 1.5 h), then C (placement, about 2 h), then D18 (models, about 1.5 h), then D19–22 (variant looks, about 4–6 h), then E.

## Notes from the last pass (2026-12-20, before playtest 3)
- 18: 13 hub props rebuilt at 200k triangles with Nanite on (tree, stalls, fountain, wheel, fuse, planter, portal, lamp, bench, tank, star gate, kiosk); Pyrowyrm rebuilt at 50k.
- 22: ground is now Fortnite's own terrain grass (MI_Hermes_SMTerrain_Grass_ONLY). Lighting: new base sky (ML2_BaseSky, priority 1000) turns sun 10 -> 6.5 and skylight -> 0.8; event skies (priority 5000) still win during events. Editor can't preview it, so check it in game.
- 23: Rebirth Shop stand in the hub plaza corner (mirror of the fountain). Opens at 3 rebirths; sells Mythic Mothrax $2.5M, Secret Voltjaw $15M, Extraordinary Pyrowyrm $25M for cash; the monster appears on a free plinth in your lab. The old V-Bucks demo shop is gone.
- Lab kiosks pulled in to -160/0/+160: the old +/-330 spots clipped into each look's hero props.
- Limits: monster tags can't hide per player (shared billboards); Frozen, Shadow, Candy and Crimson have a skin but no particles; events stay 12 min by design.
