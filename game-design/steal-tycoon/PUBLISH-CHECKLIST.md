# Monster Lab: publish checklist (2026-12-20)

The V-Bucks rules themselves live in VBUCKS-PLAN.md ("Rules I'll build in"). This is the order to get from now to a
published island. Steps marked (zaiyh) are his alone: account, money, playtests, the publish button.

## 1. Build (me, after the recording)
- [x] Export the edited screens from HypeHUD (LabStore, Collection, LuckySpin, Rebirth, FuseMachine, WaveShop): all current in UEFN (re-export = 0 changes, 2026-12-20).
- [x] 16 store icons made: ui/store_icons/T_Store_*.png (256 px, transparent). Import to Content/StealTycoon/UI/Icons (UI texture group).
- [x] Export the new LabLooks screen too (opened from the Monster Book LAB LOOKS button).
- [x] 14 new monsters imported (idle + walk props, MonsterAssets/WalkAssets 24-37), NewMonstersLive = true.
- [x] Star gate (PB_StarGate by the belt start, StarMergeAt 250) + Lab Store stall on the hub path (store button moved to its counter).
- [x] Trait effects: PB_Trait_* (7 particle NS_Trait_* + crown) wired in TraitFx, scaled per monster by MonsterHeights. Giant = 1.6x size only.
- [x] Lab looks: PB_Look_{Spiral,BloodMoon,DragonForge,Toxic} (blender/lab_looks.py kit + 8 Meshy props) placed in all 8 labs, wired in LookKits (lab*4+look-1). All hidden at start.
- [x] Book pictures (836, commit d64b5f6): blender/book_pics.py, import to Content/StealTycoon/Book (compressed), book_pics_table.py.
- [x] FirstSpin 900, SpinEvery 1800 (already set). New wheel face imported. Demon Night sky = ML2_EventSky2 (EventSkies[2]).
- [x] Verse build: 0 errors. Full project validation: 0 invalid (1040/1040, 2026-12-20 14:20).
- [x] Weapon item removed 2026-12-21. Speed item = ML2_SpeedBoost (1.6x, 8 s, 25 s cooldown, not while carrying).
- [ ] Before publishing: restore the real event timings on the game device (set to a fast TEST schedule 2026-12-20 for playtest 3): FirstEvent 360, EventSeconds 720, EventGap 600, StrikeEvery 45, MeltdownTestAt -1, MeltdownSeconds 1800.
- [x] Before publishing: delete TEST_PerPlayer (deleted 2026-12-20, BUG-AUDIT #24).

## 2. Test in a UEFN session (zaiyh plays; I read the logs)
Purchases are free in a session and reset after it.
- [ ] Each store row buys and applies once: luck +1/+5/+10/+100, 3 labs, VIP, rebirth now, level, fusion, 3 waves.
- [ ] Random rows need two presses; the odds panel shows before the second press.
- [ ] Leave and rejoin: VIP and lab looks come back; bought fusions/levels are kept (lab_save).
- [ ] Lucky Wheel: first spin on join, the next after 15 min, then every 30 min; all 8 prizes land (free rebirth, fusion, mutation too).
- [ ] Monster Book: 26 pages (the 4 title pages list only Secret and up), pictures show, trait monsters fill their trait page.
- [ ] Star Side: traited monsters only, walk the path and merge onto the belt; much rarer than the belt.
- [ ] Events: belt changes colour per event; meteors/lightning hit roofs and give Starry/Electrified; EVENTS list + sky sign count down; meltdown (MeltdownTestAt 120) flashes, pink belt, Mythic/Secret on the belt, income x2.
- [ ] Bottom bar: SLAP, SHOP, SPEED, PASSES, HOME, TURRET, CLOAK all work; SPEED shows the cooldown and refuses while carrying.
- [x] Per-player test device: dropped, the belt is shared (removed 2026-12-22).

## 3. Content checks (me, before zaiyh publishes)
- [x] No trademarked or copied names, art or icons (Hulk -> Hazbrute done). Nothing says "Steal the Brainrot". (Checked 2026-12-20; only "Mothrax" is near Mothra: zaiyh to decide.)
- [x] No "Buy now", countdown pressure or pop-up offers; the store only opens from the stall or the hotbar item (checked: StoreAgent + UseBarItem slots 0/3 only).
- [x] Status line: "All sales are final. Items only work in Monster Lab." on the store screen.
- [x] Remove or keep unreachable: the old demo Monster Shop code (simulated purchase) must never be reachable. (OpenShop has no caller; the stall button opens the Lab Store, text now "Open Lab Store".)
- [x] Per-player test device removed from the level (checked 2026-12-24: the game device is the only Verse device left).

## 4. Publish (zaiyh)
- [x] Lucky Wheel spin taken out of the V-Bucks store (2026-12-23, zaiyh's yes).
- [x] Enrolled in the Fortnite Developer Program (zaiyh, 2026-12-24).
- [ ] V-Bucks items: accept the updated Fortnite Developer Terms in the Creator Portal if it asks, and check in-island transactions are on for this island.
- [ ] Age-rating questionnaire: tick "Digital Purchases" (and paid random items).
- [x] Five pictures Epic needs since 2026-10-22: made from B, zaiyh's pick (publish/final, 2026-12-24).
- [ ] Phone look without a phone: Launch Session dropdown > Platform > Mobile Preview, 5 minutes, before publishing. Rule 1.14: islands must be playable on every platform Fortnite supports, above 30 FPS.
- [ ] Optional: three gameplay screenshots from a play recording.
- [ ] Island page: title, description, tags. Ready in publish/PUBLISH-PACK.md.
- [ ] Publish a private version first, test purchases there with 2 accounts, then go public.
