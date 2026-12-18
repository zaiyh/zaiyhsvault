---
title: Steal tycoon design v0.1
tags: [game-design, tycoon]
---

# MONSTER LAB: Steal the Jars (working title), design v0.1, 2026-12-18

A first draft for zaiyh to judge. Nothing is built.

We take the steal-tycoon genre's mechanics and give it our own theme, monsters, name, map and art. It's not a remake of any one map (rule 1.6/1.7, our originality rule).

## The pitch in one line
Your lab makes money from monsters kept in glowing jars. Buy jars off the factory belt, steal better ones from other players' labs, and lock your door before they steal yours.

## Why this genre (from the research)
- Steal and collect tycoons keep players best on Fortnite: 33-72% come back a week later, and sessions run 54-214 minutes. Sources: TYCOON-ENTRY-RESEARCH, TOP50.
- Stealing gives the Fortnite action without guns being the core: grab, sprint, get hit, drop the jar, chase.
- The risk is the genre itself: it's full of copies. Ours has to be better made and better themed, and it has to update every few days.

## Theme: a monster lab
- The map is a **bright, colourful monster lab town**. Changed 2026-12-18 after the video study: every winning steal game is bright and flat, so the creepiness lives in the monsters and the event nights. Monster style: creepy (zaiyh, 2026-12-18).
- **The Machine** sits at one end of the main street. Every few seconds it spits a jar onto the **belt**, which runs down the street.
- Each player owns a **lab**: a small two-floor building facing the belt, with shelves (pedestals) for jars.
- **The monsters are our own.** Each one is a small character in a jar with a name, a face and an idle animation, for example:
  - Common: Grinbat, Gloop, Stitchy (zaiyh, 2026-12-18; Meshy-made, refs/concepts/)
  - Legendary, Secret and boss monsters get designed separately later (zaiyh, 2026-12-18), and must look clearly grander than commons at a glance: bigger, glowing or special materials, a particle effect.
  - Old placeholder names: Blinky (Common), Sir Fang and Mothra-Lite (Rare), The Night Mother (Mythic)
  - Launch target: about 35 monsters, 5 per tier, then 3-6 new monsters per weekly update, mostly in the top tiers (STB's roster is top-heavy: 12 Common vs 200+ Secret). How each tier looks different: refs/RARITY-STUDY.md
  - Each has a sound when you grab its jar.
  - These monsters can show up in zaiyh's story videos, which is our free advertising and something copy maps can't do.

## Core loop (first 5 minutes matter most: Discover penalizes quitting under 5 min)
1. **Spawn** in front of your lab with $100. Within 30 seconds you buy your first jar off the belt: walk up and hold E. The jar then walks itself to your lab.
2. **Earn.** Each jar on a shelf pays $/second. The money stacks at your lab's **collect pad**, which you step on to bank it. Walking back to collect brings players back to their base, which puts them where they can defend it.
3. **Upgrade.** Better jars come down the belt, and you replace weaker ones. Selling a jar returns 50%.
4. **Steal.** Walk into another lab and grab a jar. While carrying it you are slower and can't use items. Get it back to your lab and it's yours.
   - If the owner or anyone else hits you, you drop it and it flies back to its shelf.
   - The first steal should happen within about 3 minutes, with an on-screen hint pointing at a rich lab.
5. **Lock.** Each lab has a **laser door** button. It locks for 60 s, then needs a 30 s cooldown. Rebirths make the lock last longer.
6. **Rebirth** at a cash goal. It resets your cash and jars but gives a lasting cash multiplier, one more shelf and a longer lock. Expect the first rebirth after about 45-60 min of play. This is the main reason players come back.
7. **Events** every 15 min, announced on a big screen on the street. Examples:
   - Gold Rush: the belt spawns rare jars.
   - Blackout: lab doors can't lock for 60 s.
   - Later update: **The Beast Night**. The Beast Train beast walks the street and steals from every lab, and everyone must defend together. This reuses the beast we already built.

## Rarities and economy (starting numbers, tuned in playtests)
Payback = cost / income per second. It grows with rarity so the climb never ends.

| Rarity | Belt chance | Cost | $/s | Payback |
|---|---|---|---|---|
| Common | 55% | $25 | $1 | 25 s |
| Uncommon | 25% | $250 | $6 | 42 s |
| Rare | 12% | $2.5K | $40 | 63 s |
| Epic | 5% | $25K | $250 | 100 s |
| Legendary | 2.5% | $250K | $1.5K | 167 s |
| Mythic | 0.45% | $2.5M | $9K | 278 s |
| Secret | 0.05% | can't be bought, only stolen or dropped by events | $60K | - |

**Mutations** (Radiant x2, Shadow x3, Rainbow x10) can appear on any jar. A Rainbow Common is worth stealing, which keeps low-level players interesting to raid.

## Map (floor plan first, hand-placed, no code-generated layout)
```
            [ THE MACHINE ]        <- jar spawner, big screen above
                  |
  LAB 1  [===]  belt  [===]  LAB 2
  LAB 3  [===]   |    [===]  LAB 4
  LAB 5  [===]   |    [===]  LAB 6
  LAB 7  [===]   |    [===]  LAB 8
                  |
            [ SELL / SHOP ]        <- sell jars, buy items, leaderboard
```
- 8 players with 8 labs, each lab's door facing the belt.
- Labs have 2 floors: shelves downstairs, and higher shelves upstairs unlocked by rebirths. Upstairs is harder to steal from, so that's where your best jars go.
- The street has cover (crates, lamp posts, a market stall) so chases have corners to cut.
- Before building, I'll study pictures of real factory streets and labs, per [[beast-maps-from-pictures]] and [[real-room-layouts]].

## Fortnite layer (what makes it feel like Fortnite, not Roblox)
- **Items in the shop, bought with cash:** a slap bat to knock jars out of thieves' hands, a speed boost, a grappler to reach upstairs windows, and a shockwave to clear your lab.
- **These are Fortnite's own items and movement:** sprint, slide and mantle. No guns at launch. If testing shows players want them, a stun pistol could be a later update.
- **Saved progress:** cash, jars, rebirths and stats save between sessions through Verse persistence. A leaderboard sits on the street.

## Engine vs theme (so game 2 and 3 cost far less)
- **Engine, written once in Verse:**
  - belt spawner from a rarity table
  - buy, carry, steal, drop
  - shelves and income
  - collect pad
  - lock door
  - rebirth
  - events
  - save data
  - leaderboard
- **Theme pack, swapped per game:** the models, the names and rarity table, sounds, VFX and the map.

## Build plan (no Experimental features; zaiyh does all in-game tests)
1. **Engine in Verse with grey boxes:** 8 plots, belt, 6 placeholder jars, buy, earn, steal, lock, save. zaiyh playtests it privately.
2. **Monsters and jars in Blender, then imported:** 12 monsters at launch with idle animations.
3. **Map, hand-built:** the street, 8 labs and the Machine.
4. **Rebirth, events, shop items, leaderboard.**
5. **Private playtest with friends, then tune the numbers.**
6. **Thumbnail and title, then zaiyh publishes.** I never publish.
7. **Launch timed with a YouTube video, then an update every 2-4 days.**

## Open questions for zaiyh
1. Is the theme right (monster lab and jars), or does another theme fit you better?
2. What's the title? Options: "MONSTER LAB: Steal the Jars", "STEAL A MONSTER JAR", "JAR THIEVES". Titles close to existing maps get shown less.
3. Should the monsters be cute, creepy, or cute-creepy (my pick)?

## Things to check before building (not checked yet)
- That Verse persistence and the item devices we need are out of Beta or Experimental.
- Whether Verse can read real time, for offline earnings.
- Epic's in-island purchase rules, if we sell anything.
