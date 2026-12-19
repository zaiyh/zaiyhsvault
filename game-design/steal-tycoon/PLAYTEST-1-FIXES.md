# Playtest 1 — zaiyh's notes (2026-12-19), as a checklist
Rule: don't change anything that isn't on this list without asking.

## Weapons and combat
- [x] 1. **The Kneecapper broke.** Weapons must NEVER break. — DONE: Island Settings "Infinite Durability" ON (test it)
- [ ] 2. **Remove the hold/right-click (R2) charged hit.** A weapon has ONE normal hit only.
- [x] 3. If the Kneecapper's charge hit or breaking can't be turned off, swap to a weapon with no special attacks that can't break. — Kept the Kneecapper (zaiyh, 2026-12-19); it can no longer break
- [ ] 4. If no Fortnite weapon works, we make our own weapons (model, import, script in UEFN). Find out what's possible and report back.
- [ ] 5. Knockback: right now it barely sends people back. Target is like Steal the Brainrot: not far, plus a stun. Knockback must come from our own code, not the weapon's special move. If our code can't push players, that's another reason for our own weapons.

## Movement and island settings
- [x] 6. No building at all. — DONE: Allow Building = None
- [x] 7. No mounting at all. (I read this as **mantling**, climbing up ledges. Confirm, or tell me if you meant vehicles or mounts.) — DONE: mantling + wall scramble OFF (Locomotion preset now Custom)
- [x] 8. Remove the minimap in the top right. — DONE: HUD Controller hides minimap, build menu, storm timer, player count, resources

## Monsters and jars
- [x] 9. You must SEE the monster before you buy it (so you don't buy duplicates). A glowing coloured jar with no monster doesn't work. — DONE (untested in game): the real animated monster stands on the plinth and rides the belt
- [x] 10. Either a see-through jar with the monster visible inside, or no jar and just the monster on display. — DONE: no jar; a glowing disc in the rarity colour under each monster, and rarer monsters are bigger
- [x] 11. A jar placed on a plinth showed **no monster at all**. Fix it. — DONE: jar visuals replaced by monster props (15 monsters, 2-3 per rarity)

## Lab
- [x] 12. Windows must be see-through. You should see into the lab. — DONE: clear glass material on every lab
- [x] 13. **Door lock is missing:** you couldn't find where to lock the door. Add a visible lock button/pad in the **middle back** of the lab, clearly marked. — DONE: lock pad moved to middle back, 1.6x bigger, sign "STEP HERE TO LOCK YOUR DOOR"; rebirth plinth moved to the front-left corner
- [ ] 14. More customization: buy more floors, customize the lab. (Plan it, then build after the fixes.)

## UI (for a younger audience, more eye-catching)
- [x] 15. The bottom-right HUD looks good: make it **bigger and centred at the bottom**. — DONE (untested): big cash panel bottom-centre (cash, income/s, pad money)
- [x] 16. Make the top UI more eye-grabbing; it's a bit bland now. — DONE: coloured chips at the top: DOOR OPEN (green) / LOCKED 42s (red), WEAPON TIER (orange), REBIRTHS (purple)
- [x] 17. Add more UI around the screen. — DONE: big yellow pop-up messages in the upper middle
- [x] 18. **Lobby list:** ranks all 8 players 1–8 by money (most money = #1), colourful and detailed, appealing to kids. — DONE: TOP LABS board on the right, #1 gold, #2 silver, #3 bronze, "<< YOU" on your row. Fortnite code cannot read player names, so rows say LAB 1-8
- [x] 19. Overall: more UI and detail; make kids want to play it and watch it. — first pass done; judge it in game

## Kept from before
- Weapon prices 100K / 10M / 250M stay unless you say otherwise.
- Rebirth, events and the rest of STB-STUDY-AND-PLAN.md come after this list.

## Findings (2026-12-19)
- Melee Designer (custom melee weapons) is NOT available in UEFN (Epic forum: "UEFN doesn't support Melee Designer"). No way to build our own melee weapon from scratch.
- Kneecapper (ElectroBat) and Scythe have a charged secondary attack. Basic Sword and Basic Hammer have one primary hit; right-click is a BLOCK, not an attack. The pickaxe is one hit and never breaks.
- Monsters: 15 animated monsters already in the project (Bootcrab, Brainstalker, Coatrat, Fungo, Gloop, Gogtoad, Grinbat, Hexhound, Kraklaw, Lampgrub, Mothrax, Pogoblin, Stitchy, Voltjaw, Wraplet). Jars only change colour; no monster inside.

## Lab customization plan (item 14, build after playtest 2)
1. **Floor 2 upgrade** ($ price ~ the tier-2 weapon level): a stair + second plinth ring inside the pod, +8 plinths. Floor 3 later for rebirth players. Same Verse slot system, ShelvesPerLab becomes per-floor.
2. **Lab colour picker**: 6 paint buttons by the lock pad (free) swap the pod's Accent/Glow material (MI_ per colour), saved per player.
3. **Decorations shop** (cash): 3-4 props (neon sign with your lab number, lava lamp, trophy for #1 on the board), placed on fixed spots.
4. Later, with V-Bucks rules from STB-STUDY-AND-PLAN.md: premium lab skins.
