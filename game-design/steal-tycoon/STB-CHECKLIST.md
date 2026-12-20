# Monster Lab: what to add (from zaiyh's STB playtest, 2026-12-19)

Status: DRAFT. Waiting for zaiyh to re-read and say "start". Nothing below is started.
Rule: take the idea from Steal the Brainrot (STB), never its names, numbers or look.

## Focus now (zaiyh: "HUD, map design, attack feature")
1. **Item bar (hotbar)**: switch with mouse scroll or right click on PC, L1/R1 on controller; use with click or R2.
   Slots: SHOP, WEAPON/ATTACK, SPEED, PASSES, HOME (respawn). This is Fortnite's real hotbar holding only our items (option 1).
   Blocker: the character has no inventory to put items into. Find the setting first.
2. **Pop-up screens**: click a bar item and a full screen opens that you scroll through (HypeHUD). "Pause" = your character
   can't move while most screens are open (some screens let you move; zaiyh will show which).
3. **Attack / slap**: a custom hand item that knocks players back (reuses our knockback code). Better hands come with rebirth.
4. **Map**: much more detail, like STB's world. Easier to get around the base. More space between bases (later).

## Monsters and luck
5. **Luck stat** (our own name, e.g. "Lab Luck"): higher luck = better odds on the conveyor. Some monsters only show up
   above a luck level. Study how STB's luck works from wiki pictures and gameplay frames, then make our own version.
6. **Each player's conveyor is their own**: everyone sees different monsters at the same time.
7. **Two new rarities above Mythic**: Extraordinary, then "???" (super rare).
8. **Gold monsters** (a variant, like STB's gold ones): worth more, with a glow.
9. **More monsters on the conveyor**, and more often.
10. **Early game feels good**: zaiyh got decent monsters within 10 minutes in STB without stealing one; in ours he got nothing.
    Tune the odds and income so the first 10 minutes pay off.
11. **Effects grow with rarity and luck**: rarer monsters get bigger auras and effects.

## Progression
12a. **New floor after ~3 rebirths**: unlocks a second floor with its own conveyors up top, carrying newer monsters.
12. **Rebirth**: resets you, and gives an extra slot, better hands (stronger slap), a bit more run speed and more money per second.
13. **Base upgrades**: unlock bigger bases.
14. **Monster collection ("vault")**: buy monsters and send them to a collection. They can't be used, but they count.
    Unlocking a bigger base needs a set collected (e.g. the gold base needs every diamond-tier monster).
15. **Speed shop in the middle of the map**: buy speed there; what you bought then shows up in your own base.

## UI and buttons
16. **Book on your side**: a book the character carries on its hip (zaiyh will send a picture).
17. **Buttons**: invite friends, settings, respawn, and keep our lock button.
18. **Traps**: items you can buy and place.
19. **Simple UI overall**: bar plus pop-up screens.

## Find out
20. **Offline mode**: STB keeps earning while you're offline, but less. Find how much less, then copy the idea.
21. **STB's pickaxe**: what it does (mining? PvP? the collection buying?). zaiyh will check.
22. **More rarity tiers before launch** (zaiyh: later, but before the game drops).

## Waiting on zaiyh
- A full gameplay video of STB (everything in the game).
- The video of how STB's UI and buttons work.
- A picture of the side book.

## My flags (straight answers)
- 1 is blocked until I find why the character has no inventory. If the setting doesn't exist, I'll tell you before falling back to a HypeHUD bar.
- 7-11 change the economy together: odds, prices and income need one balance pass, not one at a time.

## From zaiyh's STB video (studied frame by frame every 4 s, 2026-12-19)
What their game actually does. Our version takes the idea, with our own names, numbers and look.

**HUD (always on screen)**
- Bottom left: luck number with a clover (202), "TIER-8" (luck tier), cash ($52 Qa).
- Bottom centre: 8-slot item bar. Slap glove, collection book, magnifier, pickaxe, purple orb, speed shoe,
  tennis turret, skull "RESPAWN". Fortnite's own hints on the left: I open inventory, use, Q premium shop, next item.
- Top right: small scoreboard with Rebirths, Steals, Luck, Cash, Luck Tier and base slots.
- Right side: event timers (Christmas event, Chill Hour, Rave event, Void event).
- Chat-line notices: "Secret Brainrot Spawned!", "added to your Collection! Sold for $X", "You locked your base for 140 s".

**Luck (the core loop)**
- Luck is a level you BUY with cash at a Luck Shop: +1 / +5 / +10 / +100 luck, price climbs with each buy.
- Luck level gives a luck tier (Tier 8 at 202).
- Rebirth NEEDS a luck level (150/150 shown). It resets luck to 0 but keeps cash and monsters.
  A paid premium rebirth keeps your luck.
- Rebirth unlocks: cash multiplier, +10 s base lock, +1 slot, a new slap and items.

**Base**
- Collect zone pad showing "CASH MULTI x16"; each monster podium shows Collect $ and LVL.
- Stands in the base: Rebirth, Friends (allow friends in; trading off), Lock Base, plus another button.
- Lock gives a big "Locked: 140s" countdown and red bars across the door.
- Click a monster: LEVEL UP x1 / x10 / x100 (cost grows), income per second, base value / max value, SELL.

**Collection book (item 14 confirmed)**
- 41 pages, filtered by variant: Default, Gold, Diamond, Rainbow, Gingerbread, Dreamy, Aqua, Neon, Darkness,
  Heaven, Gothic, Rave, Void, Magical, Chocolate, Jungle, Bee, Spooky, Muertos, Summer, Galaxy, Zombie, Ice&Fire, Football.
- Each variant has a goal: "Get 188 Gold to unlock +0.5x cash and the Gold base". Missing ones show as black shapes.
- Buttons: Show missing, Missing callout, Bases menu (bases unlocked by collection, plus premium bases), Sprites.
- Sprite collection: small pets with their own rarity and a boost.

**Gear shop (slaps and tools), 14 pages, many locked behind rebirths (9, 12, 13, 21)**
- Slaps that push harder or add effects (gold, diamond, crystal, crimson, fire, toxic, void "confuses", freeze "frozen").
- Tools: speed+jump shoes, Ghost (invisible and faster), Bouncer pad, X-ray (see through walls),
  SlotChanger (protect monsters), Tennis Turret (shoots players).

**Map (one big themed hub, not just bases)**
- Middle area with a red carpet path, a Shop, Premium Shop, Luck Shop, Wave Shop, spin wheel,
  "Eternal Machine" (fuse: put in Secret-or-better monsters for a chance at a better one, odds shown),
  "Admin Machine" with event timer, a "What's new" update board, Discord board with a community goal bar,
  a Top 10 board, and lots of props (trees, snowmen, gifts, crystals, rocks).
- Seasonal dressing (Christmas) and timed events.

**Premium shop (V-Bucks)**: VIP pass (+100% cash, VIP tag, +10 s lock), buy top monsters, gear, "waves" (3x chance), premium rebirth.

**Stats panel**: playtime, rebirths, cash, steals, money/s, base income/s, collected X / total.

**Not seen in the video**: the conveyor itself, offline earnings, the second floor. If those matter, a clip of each helps.

## My read: what matters most for "addicting"
1. Luck you buy with cash, so every minute of money visibly raises your odds. This is the loop.
2. Rebirth gated by luck, so luck pays off twice.
3. Collection book with goals per variant, which drives you to keep rolling.
4. Level-up on each monster (x1/x10/x100), so there's always something to spend on.
Lock, slaps and events are flavour on top of these.
