# HANDOFF — Monster Lab: Steal the Jars (UEFN) — written 2026-12-19

Start here in a new chat. Vault: github zaiyh/zaiyhsvault, folder game-design/steal-tycoon. Last commit before this file: 7cd04bd.

## Standing rules (zaiyh)
- NEVER touch the Fortnite game client (no keys/clicks/focus; ban risk). zaiyh does every in-game test. UEFN editor, its MCP, builds and logs are fine.
- Never claim something works until zaiyh has played it.
- Ask before uploading or publishing anything. Never handle his secrets (accounts, payments, API keys, passwords; never print the Meshy key).
- Save every change: commit and push the vault, plus a Graphify `remember` note (repository_id "zaiyh/zaiyhsvault"). PushNotification when something is ready for him.
- "Perfect, no half-assed work." Study references from pictures and video frames, not transcripts.
- Keep usage low: no Workflow, no subagents, short outputs, few pictures. Straight answers, flag weak ideas. Give ETAs in EST clock time.
- No Experimental UEFN features. Ideas must fit what Fortnite players play.
- **FEATURE FREEZE since 2026-12-24** (zaiyh: "Yes freeze we have to save stuff for updates"). Until the game is published: only bug fixes, testing and publish steps.
  A new idea goes into "Saved for updates" in FEATURE-IDEAS-2026-12-22.md, it is not built. Next: his playtest with PLAYTEST-6-CHECKLIST.md. Only zaiyh lifts the freeze.

## 2026-12-25, 1:40 PM: PLAYTEST 6 FIRST HALF (rows 1-17 played): FUSION RESULT + RESTART LAB (never played)
- zaiyh: "I fused 3 monsters and I never got a new one back... they never said it." He fused 3 Rares and did NOT look at his lab after.
  The session log has no "ML spawn FAILED" and the code places the new monster on the weakest one's plinth like a loaded monster, so the
  likely cause is that nothing told him: the result line sat on the fusion screen and the notice was behind it. NOT PROVEN.
- Change: a fusion now closes the screen, shows "FUSION: you made X! It is on a plinth in your lab" for 6 s, plays the monster's cry, and
  prints "ML fuse: 3 Rare -> X on plinth N, model ok/MISSING" to the log. If he reports it again, read that line first.
- RESTART LAB (zaiyh asked, his second freeze exception): Settings screen has a red RESTART button; first press asks "ARE YOU SURE? You
  will have nothing" and the button turns to "YES, WIPE IT"; second press wipes. Any other button takes the question back.
  ResetLab wipes: monsters, levels, cash back to $500 (his words), collect pad, rebirths, slap tier, luck, x2 boost, best rarity,
  cash-bought items (hands, speed, turret, cloaks, traps). KEPT (his choice "Lab only"): V-Bucks purchases and credits (VIP, looks, paid
  levels, fusions, queued waves), Monster Book + bonuses, used codes, login calendar, quests, wheel timers, steals, settings switches.
- HypeHUD: design "Settings" got the RowReset row (ResetBtn, ResetText, ResetInfo); panel is 126 px taller and starts 60 px higher.
  The app's own export cannot reach UEFN (Store app, its folders are private): run scratch hh_push.py on the app's exports/Settings folder.
- UEFN was closed; I started it and opened the project myself (project picker needs a real double-click).

## 2026-12-25, 12:20 PM: 7-DAY LOGIN CALENDAR, REWARDS (saved, 5,212 valid / 0 invalid, never played; the calendar SCREEN is still to build)
- zaiyh asked for it himself, so it is his one exception to the feature freeze. The freeze stays on for everything else.
- His choices (asked 12-25): rewards now and the calendar screen after playtest 6, still before publishing; a missed day starts over at day 1;
  days 4-6 = bigger cash, 1-hour x2, Epic jar; the day-7 jar's Secret chance is 1 in 10.
- Built in DailyStreak (it replaced the cash-only daily streak, same saved fields LoginDay/Streak): day 1 cash, 2 x2 money 30 min, 3 Rare
  jar, 4 bigger cash, 5 x2 money 1 hour, 6 Epic jar, 7 "Day 7 Legendary Jar". After day 7 a new week starts at day 1. Message 10 s after
  joining: "DAY 3 OF 7: ... Tomorrow: ...". Cash days pay (StreakCash 2000 + 5 min of income) x the day number onto the collect pad.
- The day-7 jar is a new jar id, CalJarSpecies 901 (jar_roll.verse): a Legendary jar that 1 time in 10 opens like a Secret jar, its sign says
  "1 in 10: SECRET". Saved in the lab like any jar. NEVER change 901 or 900 once published.
- My picks, reversible: cash amounts; a jar with no free plinth opens at once, its monster takes the weakest one's plinth if it earns 1.2x
  more (old one paid back like a sale), else it is sold for cash. The screen's CLAIM button can fix that later (claim when a plinth is free).
- Test: on the test schedule (MeltdownTestAt >= 0) every rejoin counts as the next day, so leave and rejoin 6 times to see all seven.
  Off by itself when the timers go back to normal before publishing.
- NEXT after playtest 6: the calendar screen (7 boxes, today lit, claimed ones ticked). Pull reference frames first, own icons, one screen.

## 2026-12-25, 11:20 AM: BUG HUNT BEFORE PLAYTEST 6 (saved, 5,206 valid / 0 invalid, fixes never played)
- zaiyh: "Go bug hunting. Do an in-depth search on where these bugs could be hiding." Checked: last night's game log, every @editable link on the
  game device, every per-lab device's position (labs 1-8), Island Settings, and the code solo tests can't reach (stealing, locks, slap, turret,
  cloak, traps, friends, leaving and rejoining, saving, boss, events, belt, wheel, codes, store, prop budget, loops without a wait).
- Fixed, Island Settings (uefn/island_settings_8_players.py): Max Players 16 -> 8. There are 8 labs; a 9th player got no lab, no HUD and no
  money (StartPlayer only printed "no free lab"). Join in Progress: SPAWN DURING NEW ROUND -> SPAWN IMMEDIATELY. The game is one endless
  round, so a late joiner could have been left watching. Both reversible with the same script (swap the values).
- Fixed, code: WalkPath cleared Slot.Walking only if the monster's model existed. If the model failed to appear (prop limit on a full
  server) the monster stayed "walking" forever: no income, can't be sold, struck or stolen. OwnTheme now calls RestoreLook: a paid lab look
  showed only if the store answered within 3 s of joining (LookWhenReady).
- Passed: no Verse runtime errors in the log; all device lists full and in the right lab; every loop has a wait; every spawned prop has a
  Dispose path; every screen closes and frees its flag when its player leaves; SavePlayer does nothing for a player who has left.
- Known, not changed (zaiyh to decide, none blocks the playtest):
  - At 8 players the prop budget is 64 monsters + 24 traps + 11 belt = 99 of 100, trait/mutation effects off. Boss (2), a strike (1) and an
    opening jar (1) are not reserved, so with nearly all 24 traps out one model can fail to appear. Smallest fix if it ever shows: lower the 99 in BeltRoom and FxRoom to 95 (3 fewer belt monsters at 8 players).
  - A leave can lose up to 10 s of cash (SaveLoop every 10 s; buys, sells, steals, spins and codes save at once).
  - Three files load late the first time they show (UI_PhoneButtons, MI_Sky_NoGalaxy, MI_Sky_Blood): a one-off small hitch.
  - Short() stops at T: above 1,000T the number is written out long. The Saturday event time is fixed in UTC, so it moves an hour with daylight saving.
  - "New lab look unlocked!" may show on every join for a player who owns a look (only if a rejoin gives a new player object; not certain).
  - Epic's save limit is cited as 128 KB per player per weak_map (forum posts quoting the docs, not read on Epic's own page). Ours tops out near 15 KB by my estimate.

## 2026-12-24, 10:50 PM: QUICK TEST BY ZAIYH + PRACTICE MELTDOWN FIX (saved, 5,206 valid / 0 invalid, fix never played)
- zaiyh played about 2.5 minutes (Videos/2026-12-24 22-23-56.mp4): "So far it looks a lot better." No Verse runtime errors in the log. Memory 199.7 of 300 MiB (Windows).
- Seen working: prices over the monsters, buying one, DEEP FREEZE with snow and Yetling, the code pad opening, the Lab Store screen, collecting from the pad, levelling a monster up, the Saturday board's text in its strip.
- Fixed: the practice meltdown counted from when the server woke up (about 12 min before the game began), so it would have come at about minute 9, not 21. GameStart in monster_lab_game.verse. The real Saturday event uses the
  real clock and was never wrong.
- Not a bug: a ??? about a minute in. The test schedule drops one titled top monster per event (RunEvent), off when MeltdownTestAt is -1.
- Small, not changed: the message in the middle of the screen can sit on top of a monster's price when you stand close, and big price labels run behind the logo. zaiyh to say if it bothers them.

## 2026-12-24, 7:50 PM: MORE CODES + BUG HUNT (saved, 5,206 valid / 0 invalid, never played)
- Code pad now knows 4 codes, each once per player: 1000 = $25K, 1313 = +5 luck, 7777 = the wheel's wait is skipped (kept for later if a free spin is already waiting),
  3333 = 1 free fusion. List: CodeList in monster_lab_game.verse. Run uefn/codes_check.py after changing it: all luck codes together must stay under the first rebirth (10 luck).
  Never reuse an old number. The help line on the pad is shorter now (it stuck out past the left edge).
- Bug hunt: read every code change since playtest 5. Fixed: the Saturday board stayed on "STARTS IN 0:00" for about 10 s after the test meltdown; if LAB MELTDOWN cut into the boss
  fight, the boss's cleanup could hide the meltdown's sky.
- On the test schedule a real Saturday meltdown also lasts 3 min, so its ??? comes 90 s in.

## 2026-12-24, 7:50 PM: SATURDAY BOARD AND THE GUARANTEED ??? (saved, 5,204 valid / 0 invalid, never played)
- LAB MELTDOWN (the weekly event, Saturdays 3:00-3:30 PM EST = 20:00 UTC, built 12-20) now also drops one guaranteed ??? halfway, at 3:15 PM EST in every server, with a
  warning 1 minute before and the event sound. It costs the normal ??? price ($500M and up). A server opened after 3:15 gets none. Code: BigAt, BigStep in RunEvent.
- New board beside the Lucky Wheel (3875, 1250), like the update board next to the wheel in zaiyh's reference (12-19 video, 5:10). Same picture and live countdown on both sides:
  "STARTS IN  1d 19h", then "??? IN  14:00", then "ON NOW  12:00". Picture: refs/saturday_board_2026-12-24.jpg.
- Files: uefn/make_saturday_board.py (picture), blender/saturday_board.py (model, 952 triangles), uefn/saturday_board.py (import, place, wire; run after a Verse build),
  uefn/saturday_check.py (countdown maths). BoardSigns on the game device = ML2_BoardSign0/1.
- On the test schedule the board counts down to the test meltdown (21 min after the start); that one lasts 3 min, so its ??? comes 90 s in.
- To check in game: the board text fits its dark strip, both sides count, the 1-minute warning shows, a ??? walks the belt.

## 2026-12-24, 6:25 PM: RARITY REWARDS IN THE MONSTER BOOK (saved, 5,199 valid / 0 invalid, never played)
- zaiyh: "Go ahead and continue" (my pick from the list: collection rewards). Pages already paid +10% money each; now every rarity on the Normal page pays too:
  Common, Uncommon, Rare +5%, Epic, Legendary +10%, Mythic, Secret +15%, Extraordinary +20%, ??? +25% (`RarityBonus`, first try). All nine = +110%.
- The Book is sorted by rarity like Steal a Brainrot's (Yetling sits with the Legendaries), every card has its rarity's edge and name tab, and the Normal page lists the
  nine goals ("5/7 +5%", "DONE"). Bottom right: the total book bonus.
- "Forever" is now true: a finished page or rarity is saved in `Found` (3000000 + page, 4000000 + rarity), so adding monsters later takes nothing away, the Toxic Lab included.
  Never reuse those numbers. The bonus counts in offline cash too (`BookMult`).
- Pace if you can afford everything (simulated, no luck, no events): Common about 3 min, Rare 5, Epic 9, Legendary 25, Mythic over an hour, ??? over a day.
- Files: `uefn/make_book_frames.py` (draws the edges), `uefn/import_book_frames.py`, `uefn/book_pages_check.py` (run after changing pools, pages or goals), HypeHUD `Collection`.
- Picture: `refs/book_rarity_rewards_2026-12-24.jpg`.

## 2026-12-24, 12:40 PM: MACHINES CHECKED FOR HIDDEN TRIANGLES (saved, 5,188 valid / 0 invalid, never played)
- zaiyh: "Check the machines". Star gate, item shop, mutation waves, rebirth shop, fusion, lucky wheel: nothing to gain, they are Meshy models with one skin (0 to 2% hidden). Left alone.
- Keypad stand: 23,744 -> 14,781 triangles, same look (`refs/keypad_slim_2026-12-24.jpg`). Undo: in `uefn/import_crisp.py` take '../crisp_slim/' out, run it.
- Lab Store: 29% is buried, but the slim one lost some of the light its jars throw on the counter (bounced light, higher graphics settings). Swapped twice, every time the same, so the ORIGINAL store is back.
- RULE for slimming anything that glows: swap original and slim twice in UEFN and compare the photos (same model twice = the noise). Hide the lab skins first (four sit in one spot, which one shows in the editor is random). The lab glass passed this test too.
- `drop_hidden.py` now works on any prop made of blocks. Measured, not done, before the light test: shelves (64) 27%, belt pieces (14) 29%, collect pads (80) 20%, lab skins 22 to 30%: at most about 70,000 triangles together.

## 2026-12-24, 10:35 AM: SLIM LAB GLASS + FLICKERING FLOOR FIXED (saved, 5,188 valid / 0 invalid, never played)
- zaiyh: "yes, slim down the lab glass". SM_LabPodGlass: 73,798 -> 53,747 triangles up close, 36,898 -> 26,874 on Low (8 labs: about 80,000 fewer on Low, 27%). Same look: `refs/lab_glass_slim_2026-12-24.jpg`.
- Flat surfaces had nothing to give (342 triangles). What went are faces nobody can see, buried in walls and frames: `blender/drop_hidden.py` (find, aim, cut, pix; the header says how). Millions of camera rays put back every face that showed; 56 pictures of old and new differ by about 23 pixels of 2 million, no new pinholes.
- Bug found on the way: the lab's shell has its own ground floor (157 m2) and upstairs doorstep in exactly the same plane as the real floor, so jagged wall panels showed through the tiles in a PLAIN lab. `cut` drops those copies. Left alone: the ends of the outside steps share a plane with the rail beam (0.5 m2 in slivers).
- Undo: labpod_stairs instead of labpod_slim in `uefn/import_labpod_glass.py`, run it.

## 2026-12-24, 10 AM: MEASURED WHILE HE PLAYED + MINI UNIVERSE PAY (saved, 5,188 valid / 0 invalid, new code never played)
- zaiyh: mini universes "drop too much": $500 to $10,000, usually around $2,000, $10,000 rarer. `MiniPay` in boss_fight.verse: 60% $1,500-2,500, 15% $500-1,400, 15% $2,600-5,900, 5% $6,000-9,900, 5% exactly $10,000 (middle about $2,100, average about $2,900). Same for everyone; it was 15 s of your income with no limit. The cash for beating him still grows with income.
- Measured on his PC (Performance mode, Low, one player, the 87d1105e code): 201 MiB of the 300 MiB publishing memory; frame about 2.1 ms (budget 16.7); draw calls at most 959 of 2,500; triangles usually about 270,000, up to 1.2 million from the far end of the map, single moments 1.72 of 2 million. Those are Epic's DESKTOP budgets: phone budgets not seen yet. "ML belt: effects smooth off" never came up.
- Server: 33.4 ms an update, late three times in 10 minutes (98, 113, 231 ms). NOT the Monster Card (opening one added under 8 ms) and not opening the book (8 s earlier). Best suspect, not proven: every NEW monster in the book recounted all 26 pages, up to three times. Now only its own page is counted (`LogOn`): same answers in 108,000 test finds. `LevelsCost` (card and selling prices) went from about 5,000 steps to 110, same prices.
- Not measured: 8 players, a phone, which function is slow. For that he launches with Launch Options > Use Verse VM on, and Platform > Mobile Preview (not certain both work together).
- How: unreal-mcp SpatialProfilerToolset.ProfilerToolset: ListClients > AcquireSource (StopSampling first) > SetEnabledMetrics > StartSampling > GetMetricStats. Late time = sumValue - numValues x median. The server never showed up in InsightsToolset ListTargets. A 2 minute timing capture is 880 MB and nothing here can read it: don't make one.

## 2026-12-24: SPEED CHECK OF THE CODE (saved, 5,184 valid / 0 invalid, never played, not measured in a running game)
- zaiyh: "Start speed check". Nothing should look different. The numbers below are counted from the code, not measured.
- Belt effects (glow, sparks, bubbles): each sent 10 move orders a second, about 70 a second in total with up to 7 players (a full 8-player server has no prop room for effects). Now one per stretch, the same ride as their monster (`GlideFx`). It checks itself after a second: "ML belt: effects smooth off" in the log = it went back to the old way.
- HUD: 56 lines a second per player, nearly all unchanged. Now only lines that changed are sent (`Fresh`, `HudSaid`; `MakeHud` resets it). A new HUD line must use `Fresh` with its own number, or be set directly.
- Player positions are read once per server step for all name tags, traps and turrets (`Spots`; it was up to 1,280 reads a second). Call `Spots()` outside an `if` test first: Verse undoes what a failed test wrote.
- Slap glove: checks that it is still attached 4 times a second, not every step (last test: 0 cm off).
- Doors: a grab or drop sent 112 orders to all 16 doors. Now only locked doors get them (`RefreshDoor`); `LockLab` fills the list as it locks.
- Saving: one player per server step instead of all 8 at once, still every 10 seconds.
- Looked at and left alone: the map has no lamps of its own, 351 signs (291 are monster tags and titles in fixed colors, Verse can't recolor a sign), turret aiming, money loop, boss fight.
- His 4:15 PM play ran at about 380 frames a second on his PC. The 112 "saved moves" warnings in that log are 0.25 s network waits at that speed and match none of our loops.
- NEXT LAUNCH, measure it for real while he plays (Verse runs on the server; slow code = late reactions, not low fps). unreal-mcp: InsightsToolset.InsightsTargetToolset.ListTargets (ask twice), then TimingProfilerToolset.CanCapture / StartCapture on the SERVER, he plays 2-3 minutes with an event on, StopCapture. SpatialProfilerToolset.ProfilerToolset gives frame time and memory against each budget. Reading only: never send input to the game.

## 2026-12-24 morning: PHONE CHECK (saved, 5,170 valid / 0 invalid, never played, never seen on a real phone)
- Fortnite's touch buttons covered our cash, door and events text, item bar and TOP LABS table (positions measured from the iPhone picture in Epic's docs). Touch players now get their own layout: cash, luck, door and top 3 labs top left, events beside the logo, item bar bottom middle. `FitHud` in monster_lab_game.verse switches it with `GetPlayerInput[P].PreferredInputMethod = input_method.Touch` (HUD fields PcOn / PhoneOn). PC and console keep the old HUD; none of its parts moved.
- `uefn/phone_buttons.py`: the three item bar touch buttons now show a fist (use) and arrows (pick) instead of three identical hands. `UI/Phone/UI_PhoneButtons` on ML2_HUDController hides backpack, reload, second ability, map, map ping and autofire for touch players. Mobile Icon only takes Epic's own 367 icons.
- Menus (these show on PC too): small buttons and text made bigger on Rebirth, Waves, Fusion, Book, Lab Store and Lucky Spin. Goal: buttons 59+ px, text 24+ px on the 1080 screen (Epic: 44 pt buttons, 18 pt text; the conversion to px is mine). Exceptions: Book monster names 22 px (longer names get cut at 24) and the PC-only bar hint.
- Real bugs found by drawing every screen inside UEFN (`ExportWidgetPreviewToPNG`; HypeHUD's own picture hides them because its font is narrower): Rebirth Shop cards were in front of the confirm box; Lab Looks names cut off; keypad title and ENTER too wide; Settings stats, Lab Store odds and Item Shop second lines out of their boxes. Line spacing is set in `uefn/fix_ui_root.py` (TIGHT), so it survives every HypeHUD push.
- That preview shifts long centered text to the left and shows hidden layers. Playtest 5's video shows both are fine in the game.
- NOT KNOWN: where Fortnite puts the fist and arrow buttons on a phone (then set Mobile Offset X/Y), and whether our HUD avoids the notch. Needs a Mobile Preview picture from zaiyh: Launch Session dropdown > Platform > Mobile Preview.
- Optional later: item slots you can tap directly (Custom Button + HotbarMapping). Pictures: refs/phone/.

## 2026-12-23 evening: OPTIMIZING, same look (saved, 5,168 valid / 0 invalid, never played)
- zaiyh: keep the quality exactly the same, but it must run on every platform or it can't be published. Limits: 300 MiB publishing memory (hard stop), 400 MB download.
- Measured on his 4:15 PM upload: 50.5 MiB memory, 368.7 MB download. That was BEFORE always_sharp.py, which keeps the pictures loaded in full: the next memory number should be near 180 MiB (estimate, about 194 without the cuts below). Read the real one after his next Launch: unreal-mcp ValkyrieFortniteToolset.MemoryCalculationToolset (ListResults, GetSummary); download: run uefn/size_report.py twice.
- Cut, all in `uefn/trim_invisible.py`: hands, slap paw, lane floor and metal pictures to 1024 (they had 9+ picture pixels per cm even at half size; a 1080p screen shows 3.8 at 3 m, 1440p 5.1), hand bits to 256, and the six machines' second (Nanite) copy of their triangles. Run it again after re-importing any of those. Saves about 15 MiB of loaded memory and about 15 MB of download.
- Menu icons: 106 square ones from uncompressed to BC7, about 16 MiB saved. In `uefn/fix_ui_root.py`, which runs after every HypeHUD push anyway. Gradient strips stay raw (compression can band them).
- Leftovers deleted earlier today were 29.8 MB of that upload. Next download about 324 MB (estimate).
- Checked and left alone: machines, monsters, grass and snow need their full 2048 (1-5 px per cm), no glow picture is blank, no monster LODs (on Low he sees the last LOD up close).
- NOT checked: a real phone, Switch or console. Before/after pictures: refs/optimize/.

## 2026-12-23, 5:30 PM: PLAYTEST 5 FIXES (saved, 5,168 valid / 0 invalid, never played)
- He played and sent a 15-minute video. Everything he said, what was done, and what to check next: PLAYTEST-5-RESULTS.md. Pictures: refs/playtest5/. Row 14 answered: "I meant it needs to drop more" = the star machine. StarEvery 5, belt spots 13 -> 21 (uefn/belt_spots.py), JarChance halved so jars keep their pace.
- Low settings load every picture at about 64-128 px (MipBias 16) and he sees each model's last LOD even up close. So: `uefn/full_detail.py` after EVERY model import, `uefn/always_sharp.py` after new pictures (ON = False undoes it).
- Event light tints the whole map: never color it. Mood goes on the painted sky (uefn/event_sky_dome.py), light stays the normal day's (uefn/sky_events_calm.py).
- Music: Verse Play / Stop per player only work on an Audio Player set to INSTIGATOR ONLY (uefn/music_per_player.py). The sound effects' Settings switch uses Register / Unregister on NON-REGISTERED devices, that is a different method.
- Never leave photo settings or temporary actors in the editor between commands: he can press Launch any time and it saves them.
- Belt seams and five upside-down bump maps fixed (uefn/belt_seam_bumps.py). Our own bump pictures have green pointing up: import them with flip_green_channel on.

## 2026-12-23, 3 PM: SIX SCARY MONSTERS (saved, 5,142 valid / 0 invalid, never played)
- zaiyh: "not a fan of these monsters at all... enough goofy looking monsters... unique, like actually scary monsters", then "Yes continue". Picture: refs/scary_five_2026-12-23.jpg. Batch 4 was dropped.
- Monsters 49-53: Gutterling (Common), Crickneck (Uncommon), Lockergeist (Rare), Gravelynx (Legendary), Hollowsuit (Secret). In the normal pools, so belt, Fusion, wheels and Mystery Jars all give them.
  The rarity odds did not change. 55 monsters now, with Blinkless. Each has 24 special versions, a walk, its own cry (mixed from older cries), a card picture and book pictures.
- Meshy lost the scary details, so they were put back by hand: blender/texel_map.py (where each texture pixel sits on the model) + blender/paint_details.py (crack, throat, X-ray bones and eyes, grin) + blender/add_eye.py (Lockergeist's eye).
- Walks: blender/worm_rig.py is new (slither, for monsters with no legs). leg_rig.py got `solid` = parts that must never bend (the locker, ribs). Gravelynx's body was turned in line behind its face (spine).
- Book photos: the white mask material had silently stopped being made (the editor refuses the name of a deleted material), so dark monsters got see-through patches. book_shoot.py makes a new name each run and reports "not white"; monsters 48-54 were redone, 0-47 were never affected.
- Order for a next one: batch_new9.sh (last word is bear, slime or bat, not idle) -> rebake_sharp.py -> bake_check.py -> texel_map.py -> paint_details.py -> leg_rig.py or worm_rig.py on a fresh rebake.
- Blinkless, monster 54, Mythic, zaiyh: "Yes, build Blinkless" (35 Meshy credits, 60 left). Picture: refs/blinkless_2026-12-23.jpg. A beast of black cables whose head is a surgery lamp with seven eyes.
  Its bulbs came back grey, so paint_details.py paints the seven eyes and tones the white metal down (or the housing outshines them). GlowStrength 6, the others are 2.5-4.
  Its body was straightened behind the shoulders only: turning the shoulders too put the lamp over one hand.
- Size: about 18 MB more in the next upload, so roughly 350 of 400 MB (estimate, 3 MB per monster, not measured).
- Unknown: whether scary monsters change the island's age rating (nothing found on Epic's rating page). Answer the rating questions honestly when publishing.

## 2026-12-23, 10 AM: YETLING, the winter event's limited monster (saved, 4,722 valid / 0 invalid, never played)
- zaiyh: "Do what you think is right" (which of the four, and the Meshy credits). My pick: A, the yeti cub. 35 Meshy credits. Name and rarity (Legendary) are mine too. Picture: refs/yetling_2026-12-23.jpg.
- Only comes during DEEP FREEZE: one as the event starts, then half of the event's Legendaries (GuestShare 0.5): about 1-2 more in a 3-minute test event, 5-8 in a 12-minute one (calculated).
  The rarity odds don't change, so the odds the store shows stay true.
- Limited monsters = EventOnly in jar_roll.verse: in no Pool, so never from the normal belt, Fusion, wheels or Mystery Jars. On every book page, but no page or reward needs them (PageSize).
  A next limited monster: add it to EventOnly and set Guest on its event in Events. uefn/book_pages_check.py checks it is in no pool.
- Monster 48. The book has 3 sub-pages now (49 monsters). Walk made for free in Blender (leg_rig.py 'Yetling'; its twist step turns the body to the face, so run it only on a fresh rebake).
  import_monsters.py was run with GLOW = 3 for him.
- FIXED the same day: UEFN imports textures with LODBias 1 (half size in game), and 82 textures had it (the 10 newest monsters, machines, hands, snow, grass, lab panels). zaiyh: "Fix it".
  All are full size now, 4,722 valid / 0 invalid. import_monsters.py sets 0 by itself; run uefn/sharp_textures.py after any other texture import.
- Size: last upload 253.4 MB (measured). Next upload about 330 of 400 MB (estimate from real per-file sizes; the sharper textures are about 70 MB of it), so nothing had to be removed.
  A new monster adds about 3 MB. If we ever run out, zaiyh said to remove what we have to: list the choices for him first.

## 2026-12-23, 9 AM: DEEP FREEZE, the winter event (saved, 4,651 valid / 0 invalid, never played)
- zaiyh: "start the winter event". Picture: refs/deep_freeze_2026-12-23.jpg. The limited monster is Yetling (above). Four pictures made with his yes (760 ElevenLabs credits): refs/concepts/winter_monster_sheet_2026-12-23.jpg (A yeti cub, B lab snowman, C snow globe, D gingerbread). Full-size pictures: ElevenLabs flow b1ItbhFfr2tfuBKv148O, generations A QPTjwk60kyCYALm2NV1Z, B YLERvnUNCGbWi2oEzVFh, C GqNctQyxIDDKIUGrDs9u, D 1Z0DI7kiUpIBhTnLc04U.
- New event before SPIRAL MAN in Events: luck +100, mutations 4x as likely, FROZEN featured, its own sunrise sky (ML2_EventSky7), the frozen belt and the snowfall we already had.
- Snow on the whole map: SM_SnowCover, one mesh (about 59,000 triangles, no collision), placed once as ML2_SnowCover and only shown during this event, not during the Frostbite wave.
  Players sink in up to 20-49 cm in the drifts along the walls, 4 cm elsewhere. Paths, pads and the belt stay clear.
- The snow is shaped to where things stand NOW. If a shop, tree, lab or wall moves: uefn/build_winter.py PART measure, blender/snow_cover.py, PART assets.
- Test schedule: DEEP FREEZE comes first (1 minute in), then SPIRAL MAN (about 5 minutes in). Real rotation is now 6 events.
- Files: blender/snow_cover.py, uefn/tex/make_snow_tex.py, uefn/build_winter.py (PART measure / assets / place / sky / wire).

## 2026-12-23, 8 AM: Mystery Jar (saved, 4,645 valid / 0 invalid, never played)
- zaiyh: "Start off with the mystery jar" (STB's Lucky Block, but our own jar monster). Pictures: refs/mystery_jar_2026-12-23.jpg, refs/mystery_jar_in_level_2026-12-23.jpg.
- About 1 in 10 Star Side spawns is a jar (JarChance 0.1, so about every 100 s), in 6 kinds: Rare 30%, Epic 30, Legendary 22, Mythic 12, Secret 5, Extraordinary 1.
  Costs 3x that rarity's price, game cash only. Walks home, waits 60 s on the plinth (JarSecs) earning nothing, shakes, bursts, and the monster stands there.
  88% the jar's own rarity, 12% one better (and again for each step). Can be stolen until it starts shaking; the countdown starts over in the thief's lab.
- The odds are fixed and must NEVER use Luck: Luck is sold for V-Bucks, and Epic forbids paid luck on a random prize. The odds stand on the jar's tag.
- uefn/odds_check.py: spending on jars usually pays back 0.63x what normal monsters would, on average 1.0x (Extraordinary) to 1.9x (Epic).
- Code: jar_roll.verse (JarSpecies 900 is saved: never change it; OpenRoll), JarLoop/OpenJar in monster_lab_game.verse. A jar is left out of income, the book,
  level up, sell, fusion, free mutations and event strikes.
- Files: blender/mystery_jar.py, sfx/jar_sounds.py (no credits), uefn/build_mystery_jar.py (PART assets / place / wire).
- Also fixed: Settings > sound effects off didn't mute the boss roar and the mini universe sound.

## 2026-12-23, 7 AM: fixes found by reading the boss and friends code (saved, 4,606 valid / 0 invalid, never played)
- Dropped monsters walked through shops, trees and the belt's rail (3,270 and 9,740 of 19,480 routes). New WayTo in monster_lab_game.verse: round the shops,
  down a crosswalk, one leap over the belt. uefn/walk_path_check.py runs the same maths over the whole map (0 bad now); a shop, tree or tank that moves changes both.
- A friend let in could carry your monster out through your locked door. RefreshDoor now uses Welcome, and RefreshDoors runs when a carry starts or ends.
- Your traps caught friends you let in (the turret didn't). TrapLoop skips them now, unless they carry a monster.
- FriendOf looks the player up in the party's member list (GetMemberMap) instead of comparing two party objects.

## 2026-12-23 later: Spiral Man boss event, universe sky, friends (saved, 4,602 valid / 0 invalid, never played)
- zaiyh: "let's do a spiral boss event", "the whole sky should look like a universe", spot "C" (climbs over the end wall, fights at the end of the belt),
  "give him some new animations", "he's droppin mini universes", friends switch, +10% per friend. NO new-player guide (he said no).
- Fight: verse/boss_fight.verse (new). Settings on the game device: BossSpot, BossSize 16, BossSeconds 180, BossSlaps 90 (slaps one player needs), BossPush 16.
  12 s loop: warning 3.8 s, slam + shockwave 5.1 s (out to 24 m, jump over it), cloak spin 9.25 s; 3-5 mini universes each time, 12 s to grab, $500 to $10,000 each (`MiniPay`, 2026-12-24).
  Win: 2 min of income, more for more damage, top slapper x2, and a Secret (1 in 4 Extraordinary) on the belt. Lose: he leaps back, 30 s of income.
- TEST schedule: he is the FIRST event (1 min in). With MeltdownTestAt -1 (real schedule) he takes his normal turn, 6th in the row.
- Three moves on his own skeleton: blender/boss_anims.py (Enter, Fight, Fall). A prop plays ONE animation, so each move set is its own prop (PB_Boss_*).
  Smoother mesh for the fight: blender/boss_mesh.py (90,000 triangles, only one of him), in his own folder Spiralord_Boss
  with his own skeleton: UEFN drops the root bone "Armature" from Blender files, so on the walk skeleton the mesh fails validation ("incompatible Skeleton").
  Always start from meshy/SHARP/spiralord: meshy/game has older UVs and scrambles his skin.
- uefn/build_boss.py (PART assets / place / wire). Skin M_BossSkin needs used_with_skeletal_mesh = True or he turns grey. The statue behind the wall is now a prop
  (PB_BossStatue) the game hides during the fight. After re-running place_map_design.py, run place and wire again.
- If a placed statue or prop doesn't show in the editor though every flag says visible: rebuild it with PART place. That fixed it once; cause not found.
- Universe sky: uefn/build_universe.py (dome ML2_Universe + ML2_EventSky6). Hidden in the editor on purpose.
- Friends = people in your Fortnite party (GetLocalParty); Verse can't read the friends list or open the invite menu. LET FRIENDS IN (Settings, off at the start)
  lets them through a locked door; FriendBonus 0.1 = +10% money each while they're here (there is no XP in the game). Not added to offline cash.

## 2026-12-23 morning: read through all code not played yet (saved, 4,540 valid / 0 invalid, never played)
- Read every Verse line changed since his last session (Dec 22 7:35 PM EST). Fixed:
  - Bought monsters walked straight through the shops (61% of belt spots and labs, more for wide monsters). StartWalk now goes beside the belt
    (WalkLane 560), then down the crosswalk. Check: uefn/walk_path_check.py (0 through a shop). A shop that moves must be changed there too.
  - They waded through the belt's 63 cm rail: now one leap over it (WalkPath, first step).
  - Lab floors are 30 cm above the door's origin, so feet were sunk inside labs: LabFloor in StartWalk.
  - Belt rides: if the smooth animation fails its check, it's stopped before MoveTo takes over (Stop puts a prop back at its start).
  - "TRAPPED! You dropped the monster" was replaced at once by "Dropped it!"; sound switches save right away.
- (The limit noted here, dropped monsters cutting through shops, was fixed later the same day: WayTo.)

## 2026-12-23 early: Book titles, sharper signs, map design built, paid spin removed (saved, 4,537 valid / 0 invalid, never played)
- Book: 4 title pages (TabLook, LookSpecies, BookLists; code 2000000 + Species*100 + Title). MISSING shapes = the card's own picture tinted black. Run
  uefn/book_pages_check.py after adding monsters, mutations, traits or titles. HypeHUD's preview doesn't show image tints; UEFN does.
- Big signs' text at 5 (the maximum): uefn/sign_sharpness.py. Monster tags stay at 3 for speed.
- Map design A-D BUILT after zaiyh's yes: uefn/place_map_design.py (17 actors ML2_Design_*, folder MonsterLab/Map/Design; idempotent). Giant Spiral Man behind the
  end wall (idle animation at 0.15 speed, no shadow, always loaded), 4 tanks at the end wall, 6 trees, 6 paving pads (blender/shop_pad.py, top 5 cm above the grass).
  Every gap between labs has the outside stairs on one side: trees stand 140 to the other side. TrapFloors has the paving height (1157) and picks the nearest floor.
- V-Bucks wheel spin REMOVED (zaiyh: "we don't need a vbucks spin"): item, offer, save field, SPINS tab, icon. Free timed spins stay. Store tab 2 is unused on purpose.

## 2026-12-22 late: saving, offline cash, bug hunt, cleanup (saved, 4,558 valid / 0 invalid, never played)
- Offline cash (OfflineEarnings, OfflineNote): OfflineShare 0.5 of normal income for up to OfflineMaxHours 12 (were 0.25 / 6), set in Verse AND on the device. It waits on the
  collect pad, the pad line says "(offline cash $X)" until collected, a 6 s welcome-back notice, VIP doubles it (SetVip). Copied from Steal a Brainrot on Roblox (frames: green
  pads with "(Offline Cash: $X)"). Its 50% comes from guide sites only, and nothing showed how the Fortnite version does it.
- Saving: every field was already saved on each purchase, steal, collect and level-up plus every 10 s. New: MusicOff / SfxOff; LoadPlayer waits up to 2 s for a late save so a blank
  one can't overwrite it; Joined stops one player getting two labs. Test sessions started from UEFN lose saves when the session is closed; a link-code playtest keeps them.
- Screens: every Open* checks NoScreen[P]; every screen race has UntilGone(P). Notify folds lines over 46 letters, ?Secs sets how long it shows.
- Slap = the stronger of the hand and the rebirth tier (TierPush / TierStun). Fusion odds text: FusionOddsText() + the fixed copy in FuseInfo; change both when the odds change.
- Removed as dead: weapon-tier shop code and its HUD popup, per_player_test.verse, 29 parked actors (4 weapon granters, old sign boards, old hub shop parts), 99 unused assets
  (2K machine textures, old Grinbat, old lab, old rings), 7 old build scripts. Full copy from before: out/monsterlab-backup-2026-12-22 (not in git; delete after a good playtest).
- Size: last upload 253.4 of 400 MB (measured, size_report.py). Next estimate 285-300 MB: the 4K machines, hands and galaxy are new. Unused files never shipped, so the cleanup
  frees 327 MB of disk, not download.
- Wave bolts wait at z -6000 now: they are 60 m tall and stuck out of the belt in editor pictures.

## 2026-12-22 night: rain, titles, lag, lighting (saved, 0 invalid, never played)
- Rain: blender/rain.py -> uefn/build_rain.py (assets | place | devices | wire). One mesh; the material keeps the drops around each player's camera and dry in labs. wave_show.verse RainMat/RainNoise pick by look.
- Titles: jar_roll.verse Titles (from Secret up: 40% get one; income x1.5/2/3/5, cost x1.4/1.8/2.5/4). uefn/build_titles.py = 30 signs ML2_Title*. Save code = Title*1000000000 + the old code.
  Signs show 3 lines at most at this size, and two signs in one plane flicker black: the title sits on the tag's empty 2nd line, 5 cm in front (TitleAt).
- Signs don't turn by themselves: FaceRot/FaceTags/RideTag turn tags to the nearest player.
- Lag: effects on standing monsters send nothing (was 10 moves a second each); belt 13 slots, 11 on a full server (BeltRoom); Glide = keyframed belt ride with a self-check
  (log "ML belt: smooth off" = it fell back to MoveTo); ML2_Preload (uefn/build_preload.py) loads all 47 switchable materials with the level; 186 flat pieces cast no shadow.
- Event skies: more, paler fill light (sky_events_bright.py, build_wave_show.py).
- Test schedule only: each event sends one titled monster (MeltdownTestAt >= 0). Setting MeltdownTestAt to -1 before publishing turns it off.
- The V-Bucks wheel spin is gone since 2026-12-23 (Epic forbids selling spins).

## State now (all untested in game: zaiyh's playtest 2 is next)
See PLAYTEST-1-FIXES.md for the full checklist and what each item became.
- Island settings: no building, no mantling or wall-climbing, infinite durability. The HUD Controller hides the minimap and other clutter.
- Weapons: zaiyh chose to KEEP the Kneecapper; its charged hit stays. UEFN has no Melee Designer, so custom melee weapons aren't possible.
- Lab glass is clear (M_LabGlassClear on SM_LabPod slot 5).
- The lock pad is in the middle back of each lab, 1.6x bigger, with a billboard "STEP HERE TO LOCK YOUR DOOR". The rebirth plinth moved to the front-left corner.
- Monsters replace jars:
  - 15 animated monster props, Props/Monsters/PB_Mon_<Name>, built by uefn/build_monster_props.py.
  - Verse SpawnProp places them on plinths and the belt. The old jar prop is flattened into a rarity-colour ring under each monster.
  - Rarity pools and names are in jar_roll.verse. The save code is (Species+1)*10000 + Rarity*100 + Mutation.
  - MonsterAssets is wired by uefn/engine_wire.py.
- New HUD in monster_lab_game.verse (MakeHud/UpdateHud): bottom-centre cash panel, coloured chips at the top, big notices, and a TOP LABS board ranked by cash. Rows show LAB 1-8 because Verse has no player-name API.
- Weapon tier prices: 100K / 10M / 250M.

## Playtest 3 fixes 2026-12-21 (untested in game)
zaiyh's answers: labs "all the way back" = OUT TO THE SIDE WALLS; "shops to the front" = hub shops to the belt start;
star belt = like STB's clover lane (his video 5:30-5:45): starts at the back right of the dispenser, runs forward, turns into the main belt, yellow star theme.
- Labs: all 632 lab pieces moved |y| +1040 (uefn/move_labs_to_wall.py); pod backs at |y| 4076, wall at 4090.
- Lab name/status sign (ML2_L#_Sign): from inside the door top to the roof front edge, z 2600, |y| 2290, scale 2.2, yaw 0 (was yaw +-90 = facing sideways).
- Hub shops (uefn/hub_shops_to_belt.py): right side y +1150..1300 facing the belt: Lab Store x 2000, Rebirth Shop x 2900, Lucky Wheel x 3800 (disc on its stand);
  left side: Fusion x 2000, Mutation Waves x 2900, Luck Lab (gear stall + Luck0) x 3800. Every button at 1 m on its model's front face; signs yaw 0 above.
- Buttons off the floor: 24 lab stand buttons z 1252, 64 plinth buttons z 1290; belt buy buttons ride 40 cm above the monster's centre (Verse BtnUp).
- Star lane v2 (2026-12-21 playtest 4, zaiyh's yes): gate ML2_StarGate at (-300,1750) yaw -90 beside MLM_TheMachine, facing down the
  belt; SM_StarGate + MI_StarGate overrides saved on the actor (in game it had been the SM_Aura placeholder); lane = rounded curve
  (blender/star_lane_mesh.py GX=-300, uefn/luck_gate_beside_machine.py). Whole wheel (stand, disc, Spin0, SpinSign) at x 2900
  between lab 0 and lab 1 (uefn/wheel_to_gap.py); hub Rebirth Shop kiosk parked at x 3800 until zaiyh picks its in-lab spot.
- Star lane v1: SM_StarLane (blender/star_lane_mesh.py, star_lane_tex.py, uefn/import_star_lane.py), MI_StarCarpet scrolling yellow stars, gate ML2_StarGate
  (-2520,1750) yaw 90 scale 0.7 with SM_StarGate restored (was showing the SM_Aura placeholder). Verse: Star monsters walk gate -> corner -> merge (StarMergeAt 932) -> end, turning per leg.
- WHITE HAZE, REAL CAUSE (found 2026-12-21 evening, zaiyh still saw it after the fog cuts): the HUD's full-screen lightning layer "Flash" (#FFF4D8 at 69%) was on from the start, because MakeHud never set FlashOn = false and a HypeHUD bool that Verse never sets shows its layer. Proof: refs/haze_cause_2026-12-21.jpg (darkest pixel in his video 173,168,141 = the layer over black). Fixed in MakeHud. RULE: every hidden HUD layer bound to a bool gets set at creation. It was never fog, so the fog cut below and the golden-hour revert were made for the wrong reason.
- Earlier fog cut: event skies fog density /4, max opacity 0.3 (was 0.55-0.7, and the test schedule keeps events on ~75% of the time); base sky sun flare off, light fog override.
- Wheel disc + star gate: SM_Aura world-grid placeholder root hidden.
- Models sharper: 13 hub props re-textured by Meshy Retexture at 4K on the same model + UVs (meshy/meshy_retex.py, uefn/import_retex4k.py; 130 credits),
  styled by each model's own original front thumbnail. Rebirth Shop kiosk replaced by a real stall ML2_RebirthShop (meshy/meshy_text.py, 30 credits;
  uefn/place_rebirth_shop.py); old kiosk + screen parked at z -5000. Luck Lab gear stall turned to face the belt (yaw 0). Meshy balance after: ~725.

- Lab lanes: the 1040 cm gap the wall move left between Lane0 (by the belt) and Lane1 is filled with 5 copies of Lane0 per lab
  (MLM_L#_LaneFill0-4, uefn/fill_lab_lanes.py; lane pivots sit on a tile edge). Map Memory: 45 MB of 300 MB (textures stream).
- Next playtest list: PLAYTEST-4-CHECKLIST.md.
- Heist alarm: Alarm(L, C) in monster_lab_game.verse. While a monster is carried out of a lab (max 12 s), the lab sign flashes
  "!! THIEF !!" / "STOP THEM!" and ML2_AudioAlarm (Alarm_Steal, ElevenLabs SFX, spatial 2500/5000) plays at the sign every 2.5 s.
  lab.Thieves keeps SignLoop off the sign meanwhile. uefn/build_alarm.py.
- Daily login streak: DailyStreak() on join. First join of a UTC day pays StreakCash(2000) x day (max 7) + StreakMinutes(5) of
  income onto the collect pad; a missed day resets to 1. Saved as lab_save.LoginDay/Streak.
- Daily quests: buy 10 belt monsters / steal 2 / collect your pad 5 times (QuestGoals). Each pays QuestCash 5000 + 3 min of
  income; all 3 = +10 min x2 money. Reset per UTC day, saved (QuestDay/QuestProg). Progress line on the Stats page.
- Lab traps: ML2_L#_TrapBtn inside each door ($25k, TrapMax 3). PB_Trap (blender/trap_mesh.py) spawns 260 cm inside the door
  (3 spots, 170 cm apart, z = lab floor = door base + 30). A non-owner stepping on one: ML2_TrapStun (speed 0.5, 3 s, upward pop
  900) + DropCarry; trap used up. Traps saved per player and re-armed on join, cleared when the owner leaves.
- Code keypad: the old small kiosk (ML2_StandShopHub, x2 scale, yaw 0) at (5100,-1250) in the hub; ML2_CodeDial0-3 turn a digit,
  ML2_CodeEnter checks it. Codes/CodeCash editable (default code 1000 = $25k), once per player (lab_save.Redeemed).
- All built by uefn/build_traps_codes.py (idempotent). Untested in game.

## Bug hunt 2026-12-21 (untested in game)
- Traps fired on ANY non-owner, so an empty-handed thief used them up walking in. Now only a thief carrying a monster
  from that lab sets one off (TrapLoop).
- Full-shelf swap buys on the belt now count for the Buy quest. Collect quest: a collect counts only when it holds
  QuestCollectSecs (20) s of income, so stepping on/off the pad 5x does not finish it.
- Read and found sound: join/leave/saves (10 s save loop), steal/drop/home, sell/level-up/fuse vs a monster being stolen,
  belt/shop/luck/tier buys (cash checked first), spin wheel, strikes and waves (skip busy/walking monsters).

## Glass labs + sharp textures 2026-12-21 (untested in game)
- zaiyh: "the lab should be almost all windows with pillars so people can kind of see in", plus more decorations.
- blender/lab_pod.py --glass -> SM_LabPodGlass: full-height panes in bays between pillars on both floors (door bay and rounded
  corners stay solid), a pillar with a light strip at every bay edge, no side pipes. uefn/import_labpod_glass.py swaps all 8
  MLM_L#_Pod (per-lab colour overrides carried by slot name). Undo: MODE='old' in that script (SM_LabPod is still there).
- blender/lab_looks.py --glass -> the 4 look kits re-cut for the new panes (uefn/import_looks_glass.py over the same assets).
- Glass clearer (uefn/glass_clearer.py): M_LabGlassClear opacity 0.18 -> 0.10, darker tint, roughness 0.18. Some sky glare stays.
- Decor (uefn/decorate_glass_labs.py, MLD_L#_*, 14 per lab): floor 2 becomes a specimen room (3 tanks + 2 benches on the back
  wall, 4 benches on the side walls, 2 planters in the front corners, a small mutant tree), plus 2 planters outside the front windows.
- Old inside sign boards ML2_L#_SignPanel/SignFrame (left behind when the sign went to the roof) poked through floor 2: parked at z -5000.
- Texture audit: 30 textures (all 14 of the 4K hub props + Pyrowyrm) had LODBias 1-2, so the game showed the 4K props at 1024.
  uefn/sharp_textures.py sets LODBias 0 on every texture. Monsters are 2048 (Meshy's own output size); see "Sharper monsters" at the end.

## Small fixes 2026-12-21 (untested in game)
- Stats box (WBP_Settings StatsText, 650x136 px, 26 px font) holds 4 lines: stats repacked to 4 lines, quest line shortened
  ("Quests:  Buy 3/10  Steal 0/2  Collect 1/5"). Done in Verse, no HypeHUD export needed.
- One siren per lab: ML2_AudioAlarm0-7 (copies of ML2_AudioAlarm) wired to StealAlarms; uefn/build_lab_sirens.py.
- Checked: no device in the level has editor event bindings (832 checked), so the copied Spin buttons (trap buttons) fire nothing by themselves.

## Texture glitch pass 2026-12-21 (untested in game)
- Border wall: engine cubes stretched one texture over 10 m x 3.5 m faces and 15.7 m pillars. Now real-size meshes from
  blender/border_meshes.py (UVs in metres) imported by uefn/import_border.py; build_border.py places them (102 pieces, was 561).
- Dispenser (2.4x scale) got MI_Machine_* (Tile x2.4, uefn/machine_materials.py): the smeared brushed metal on its base is gone.
- Hub grass ML2_BorderFloorHub sat at the same height as ML2_BorderFloor (z-fight): sunk 3 cm.
- Stray ML2_L5_LockHint billboard overlapped lab 5's Collection sign: stored under the map (z -5000), reversible.
- Scans: 0 exact duplicates, 0 coplanar floors; only default material is the sunk slab under the ground.

## Autopilot pass 2026-12-20 night (untested in game)
- Outer wall 15 m (stacked 4 m sections so the tiles don't stretch), corner pillars no longer doubled (they z-fought).
- 24 lab stand bodies (Rebirth/Collection/Settings) were outside the labs' back walls (|y| 3880, pushed out by the
  playtest-2 lab move); moved back to their buttons/screens at |y| 2880.
- Hub: Fusion button sat on the Luck button (30 cm apart): moved to the fusion machine front with its label on top;
  Mutation Waves button was behind the portal: moved to its front; LAB STORE button + sign moved from the dispenser
  to the store stall counter (ML2_LabStoreStall). Reversible: old spots Fuse btn (-2330,-1750), Wave btn (-1100,-1800),
  Shop0 (-2640,0), ShopSign0 (-2570,-100,1392).
- Stray 5x5 m grey "Cube" slab poked 2 cm through the ground at the belt start: sunk under ground (ML2_OldSlab_UnderGround).
- Game device on a FAST TEST event schedule for playtest 3 (see PUBLISH-CHECKLIST for the real values).

## Events v2 (2026-12-20), built, untested in game
zaiyh asked for events that work like STB's (our own names/monsters/look) + the belt changing colour. Built:
- Rotation: BLOOD MOON, TOXIC STORM, DEMON NIGHT, METEOR SHOWER, LAB LIGHTNING (12 min each, 10 min gap, first at 6 min).
- Belt colour: belt = 13 PB_BeltSeg props (ML2_BeltSeg0-12, replaced the static MLM_Belt0-12); Verse SetBelt sets slot 4
  (the slime, MI_Lab_Slime) to MI_Belt_<Event>. Picture: refs/belt_events_2026-12-20.jpg.
- Strikes: METEOR SHOWER / LAB LIGHTNING drop a PB_Meteor / flash a PB_Bolt on a lab roof (StrikeRoofZ 2350) every
  StrikeEvery (45 s) and give one trait-less monster Starry (7) / Electrified (5). Meshes: blender/strike_meshes.py.
- Weekly LAB MELTDOWN: Saturdays 20:00-20:30 UTC (3:00-3:30 pm EST; MeltdownAt/MeltdownSeconds), cuts into any event:
  pink belt, sky 5, screen flash (HUD FlashOn), one guaranteed Mythic (3 in 4) or Secret on the belt, income x2.
  To test it now: set MeltdownTestAt on the game device to e.g. 120 (starts 2 min in); set it back to -1 before publishing.
- HUD: EVENTS list on the right (EventsText: current event, next event, meltdown countdown). Sky sign ML2_SkySign over
  the hub counts down (SkyText). New skies ML2_EventSky3-5 (meteor night, storm, meltdown). Scripts: uefn/build_events.py,
  uefn/place_events.py. HypeHUD push needed hh_push.py run by hand (the app's own export failed on the WitoUI path).

## Playtest 2 notes (2026-12-19), built, untested in game
1. Jars gone. PB_Jar now shows SM_Aura (blender/aura_mesh.py + uefn/build_aura.py): a rarity-coloured glow pad with streaks fading up (Fortnite loot style), MI_Aura_<Rarity>. A creative prop takes its mesh from the class default `static_mesh` (CDO), not from the component template. Every PB_Mon_* prop also had a hidden jar Cylinder, now cleared.
2. Floating tags: 64 shelf + 10 belt billboards (uefn/place_tags.py, ShelfTags/BeltTags): name + income, plus COST on the belt. They follow walks and carries. Billboard text can't be seen in editor renders; check it in game.
3. Base HUD hidden per player (HideBaseHud): health, shields, minimap, XP, and more. Sprint bar and interaction prompts are kept.
4. (removed, never re-add) Weapon upgrade station at every lab beside its spawn: the sign shows the next tier and its price.
5. Kneecapper: Class Designer slot 1, sprint 1.2x (ML2_ClassDesigner/ML2_ClassSelector, SlowSprint), plus HitCooldown 0.8 s per victim. UEFN can't change the charge boost or swing speed.
6. Grass: M_GrassGround (uefn/make_grass_tex.py + build_grass.py) on all 16 BuilderGridPlanes, (the grass tufts were removed: they failed validation).
7. Music: Radio device ML2_Music, "SPOOKY GOOD TUTORIAL LOOP", volume 0.35, heard everywhere.
8. Border: uefn/build_border.py, a lab-style wall 15 m tall (zaiyh 2026-12-20: higher than 9 m) hugging the play area: 3 m behind the hub spawns (x -3700), |y| 2300 beside the dispenser, stepping out at x -300 to the labs' back walls (|y| 4150), and x 13900 at the belt end. Floor: 2 grass plates (ML2_BorderFloor + ML2_BorderFloorHub) replace the 16 grid plates. MLM_TheMachine (the dispenser) scaled 1.5 -> 2.4.
9. Next: UI study vs Steal the Brainrot, then a plan for zaiyh's OK before building.

## NEW REQUESTS: built 2026-12-19, untested in game (zaiyh's playtest 2 checks them)
- Lift: the monster rises off the plinth, arcs over the thief's head, then rides there facing forward with a small bob (FollowCarrier).
- Walk home: bought, dropped and delivered monsters land on the floor and walk at WalkSpeed 250 cm/s. Route: the lab door they're in, then the owner's door, the centre aisle, sideways to the plinth, and a hop up (StartWalk/WalkPath). While walking they can't be stolen and earn nothing (slot.Walking).
- Walk anims: a PB_Mon_<Name>_Walk prop per monster, swapped in after landing and back to idle before the hop (SwapShelfMon; WalkAssets wired).
  - Meshy auto-rig + its free walk (5 credits each, 35 spent incl. Wraplet/Hexhound/Brainstalker tries): Stitchy, Coatrat, Voltjaw, Fungo.
  - Blender 4-leg trot (blender/quad_walk.py): Hexhound, Brainstalker. Meshy rigged them as humans; the API has no 4-legged option.
  - Blender 1-bone loops (blender/walk_anims.py): hop (Gloop, Gogtoad), pogo (Pogoblin), crawl (Lampgrub), glide (Kraklaw), waddle (Bootcrab, Wraplet), fly (Grinbat, Mothrax).
  - Pipeline: blender/game_to_glb.py -> meshy/meshy_rig.py -> uefn/import_walks.py -> uefn/build_walk_props.py.
- Possible next: a hands-up carry pose on the thief through fort_character.GetPlayAnimationController (not Experimental). It needs an anim on the Fortnite skeleton.

## NEW REQUESTS from zaiyh (original notes)
1. **Stealing must look like LIFTING the monster.** Right now, pressing steal snaps the monster above the thief's head (FollowCarrier MoveTo every 0.1 s).
   - Want: a visible lift, the monster raised up and carried.
   - Options to test:
     - (a) A short MoveTo arc from the plinth up over the head (~0.4 s) before following.
     - (b) Better: a carry/hold-overhead animation on the monster, or Fortnite's own carry if a prop can be attached. Research what UEFN allows: no Experimental features.
2. **No teleporting when a monster comes back.** When a stolen monster is dropped (thief hit) or a bought monster goes to its plinth, it must WALK there slowly, not teleport or glide.
   - Code involved: GlideHome (0.8 s MoveTo), PlaceJar (TeleportTo the start point, then glide), DropCarry, HomeEntered.
   - Make it walk at a walking speed along the floor (path: belt -> lab door -> plinth, or carrier -> plinth), facing where it walks.
3. **Monsters need walk animations.** Each PB_Mon_ prop has ONE looping anim (SK_<Name>Meshy_Anim). A creative_prop can't switch animations from Verse.
   - Options to research, then pick with zaiyh:
     - (a) Re-rig/animate via Meshy (the meshy skill) to get a WALK loop, and use the walk anim on the prop for the whole trip.
     - (b) Two prop variants per monster (PB_Mon_<Name>_Idle and _Walk): spawn the walk variant while moving, swap to idle on arrival (Dispose + SpawnProp; the prop limit is 100 per device, so watch counts).
     - (c) An NPC/character approach only if it's not Experimental.
   - zaiyh: "we might have to change those monsters with animations that can walk, because no one's going to want to sit here and watch just jars that teleport." Changing which monsters are used is allowed.
   - Check each anim first: what are the current _Anim clips (idle? walk?). Render a few frames to see.

## Then
- Wait for zaiyh's playtest 2 notes. Likely issues to look at: monster facing/height on plinths (facing was worked out from a single test render: models face +Y at yaw 0), HUD size and placement.
- After that: lab customization plan (end of PLAYTEST-1-FIXES.md), rebirth (STB-style, see STB-STUDY-AND-PLAN.md), and the rest of that plan's dated checklist.
- Older leftovers: delete MI_Mut_Gold/Lava and old FX only with his yes. Don't delete the Beast Train copy. Graphify notes need his acceptance in the review UI.

## How to drive UEFN (helpers live in the session scratchpad; recreate if gone)
- Run Python inside UEFN: `PYTHONIOENCODING=utf-8 MAXC=N <vault>/.venv/Scripts/python.exe mcp.py py file.py` (`P()` prints). Editor scripts can't read scratchpad files.
- Other helpers:
  - mc.py: call(tool, args) and place(asset, name, x, y, z, yaw, (sx, sy, sz)).
  - build.py: compiles Verse and prints errors.
  - val2.py: validates the level.
  - shots.py: offscreen renders.
  - savelvl.py: saves the level.
- Opening the project: ValkyrieProjectManager.open_project(project object whose name contains 'MonsterLab'). It takes about 10 min. The level is /501b7e32-197f-4918-85fb-e556f28c8ee5/MonsterLab.
- Live Verse folder: C:/Users/isaia/Documents/Fortnite Projects/MonsterLab/Content/StealTycoon/. Edit the vault copy in verse/, copy it to the live folder, then compile.
- Verse gotchas:
  - Helpers called inside `if (...)` need <transacts>.
  - Use FromVector3 for SetLinearVelocity.
  - Item Granter lists can only be filled by screen control (see NEXT-SESSION.md).

## Playtest 3 fixes (2026-12-19, commits 990c00a, 399c888)
- Music (ML2_AudioMusic, Music_Lab, loops), a cry per monster (ML2_AudioCry*, MonsterCries), rare-spawn alert (RareAlert) + notice to all. build_audio.py.
- Tags in rarity colour: pooled billboards ML2_TagC* (build_colortags.py); Secret + empty pool -> white ML2_Tag*.
- (removed, never re-add) Upgrade station inside each lab, front corner; hub BuyTier buttons hidden.
- Lock: plate + new press-E ML2_LockBtn* (LockButtons); Verse prints "ML lock: ..." to the client log - check FortniteGame.log after his test.
- Open: walking monsters "lose colours" + some "lying down" on belt - not visible in editor; waiting on which monsters/screenshot.
- Melee weapons: deferred by zaiyh. Melee Designer is Creative 1.0 only (not placeable in UEFN); custom weapons = guns only.

## UI (HypeHUD, 2026-12-19), built, untested in game
- HypeHUD design "MonsterLabHUD" -> UEFN /<proj>/HypeHUD/MonsterLabHUD/WBP_MonsterLabHUD (+ MLBuyButton/MLExitButton WBPs, 14 shared textures). Previews in ui/.
- Layout: bottom-left tier pill + big green cash + $/s + PAD; top-centre MONSTER LAB logo + door chip (red when locked, timer) + rebirths; top-right TOP LABS as a small see-through 4x2 strip (your chip gold; zaiyh asked: horizontal, less obvious); centre notice banner (Notify, 3 s); weapon upgrade popup (TIER n, price, BUY/EXIT).
- Verse: MakeHud adds the widget (InputMode None); UpdateHud sets fields every second; SetRow per row; the upgrade station now opens the popup (ShowUpgrade re-adds the widget with InputMode All, CloseUpgrade back to None); MenuLoop awaits BuyBtnClick/ExitBtnClick. The old canvas HUD, palette and Chip helpers are gone.
- To change the look: edit the HypeHUD design and re-export (same WBP, field names stay). Free plan: 2 UEFN sends/day; re-sending the same design that day is free.
- GOTCHA: HypeHUD is a Store (MSIX) app, so its files are in %LOCALAPPDATA%\Packages\WiToArTe.HypeHUD-UIEditor_adf5qyt4pdnq6\LocalCache\Roaming\WitoUI, but UEFN looks in %APPDATA%\WitoUI ("No module named hypehud_import"). Fix: a junction %APPDATA%\WitoUI -> that package folder (made 2026-12-19, from UEFN Python since this app's own AppData is virtualized too), then clear sys.path_importer_cache in UEFN once.
- 2026-12-19: cash shrunk to 80 px (zaiyh). The free daily sends ran out (the failed first send counted), so this change was made straight in WBP_MonsterLabHUD with Python (Cash font 60 pt = 80 px x 0.75; the *_Scroll canvas slots moved). The HypeHUD design has the same change, so the next export matches. Each HypeHUD text is TextBlock > <Name>_Box (SizeBox) > <Name>_Scroll (ScrollBox, the CanvasPanelSlot), padded around the text.
- 2026-12-19 v2 (zaiyh: "compare with STB on Fortnite"): smaller 2-line logo, no pills, TOP LABS table (LAB / REBIRTHS / STEALS / CASH, fields RowN Lab/Reb/Steals/Cash + On/Me), door as right-side timer text, small TIER-n + cash bottom-left. Preview ui/hud_v2_stb_style.png. SENT 2026-12-19 after zaiyh got HypeHUD Premium (EUR 9.50/mo, no daily send limit). Live Verse updated, BuildAll clean, saved. Steals counter is not saved yet.

## Monster Shop demo (2026-12-19)
- HypeHUD design "MonsterShop" (dmxuzk27t1rsc60) -> UEFN `HypeHUD/MonsterShop/WBP_MonsterShop` + 4 button WBPs (MLShopBuy/Close/Confirm/Back).
  Fields: MainOn, ConfirmOn (bool), StatusText (message); events BuyBtnClick, CloseBtnClick, ConfirmBtnClick, BackBtnClick.
- One card: Mythic HEXHOUND, "150 V-BUCKS", plus 2 "STARTER PACK COMING SOON" slots. Flow: BUY -> CONFIRM PURCHASE -> CONFIRM (monster walks to a free plinth) / BACK; CLOSE ends.
- SIMULATED: a red "DEMO: SIMULATED PURCHASE, NO V-BUCKS CHARGED" pill on the shop + "DEMO: nothing is charged" on the confirm. No cash or V-Bucks change hands.
- Verse (monster_lab_game.verse): ShopButtons/ShopSigns @editables, OpenShop/ShopLoop/DemoBuy, `ShopMythic` = jar_roll{Rarity 5, Species 7}. Widget added with ui_input_mode.All (mouse/touch), removed on close.
- Level: ML2_ShopSt0 (pad) + ML2_Shop0 (button) + ML2_ShopSign0 at hub (-2850,-1850), beside the spawns (first try at -2600,0 was inside MLM_TheMachine).
- Real V-Bucks later: `/UnrealEngine.com/Marketplace` (entitlement_offer, MakePriceVBucks, BuyOffer) is not @experimental in the digest,
  but needs Epic's in-island transactions setup + a published island; nothing wired yet.
- Untested in game. Known: Back key is mapped on both CLOSE and BACK (only one is ever visible); controller focus starts on BUY,
  the confirm screen may need a d-pad press to focus CONFIRM.

## Bottom item bar, option 1 (2026-12-19, untested in game)
- Custom items (Scene Graph, Beta). Prefabs `StealTycoon/Items/Item_Bar{Shop,Weapon,Speed,Passes,Home}`: monster_bar_item (Slot 0-4),
  icon_component (T_Bar_<Name> from HypeHUD design MonsterHotbarIcons), description_component (name/description EMPTY: message
  fields can't be set from Python, set them in the prefab editor), BasicShapes_plane mesh.
- verse/bar_items.verse: monster_bar_item, GiveBarItems (AddItem into fort_inventory_weapon_hotbar_component), StillHeld.
- monster_lab_game: BarItems map; OnSpawned re-gives the items if gone; ListenBar adds RangedWeaponMapping + WeaponPrimary
  TriggerActivationEvent -> UseBarItem: 0 OpenShop, 1-3 "coming soon" notices, 4 HOME teleports to the player's lab spawner.
- Risks: (1) forum bug, 44.00: runtime-made custom items show a plain torch in PUBLISHED islands -> needs a private publish test;
  (2) WeaponPrimary firing while holding a non-weapon item is unproven; (3) Project Settings > Beta Access "Custom Items and Inventory"
  not found in MonsterLab.uefnproject, zaiyh to confirm it's ticked.

- 2026-12-21: HypeHUD push that works: export with push=false, then hh_push.py on the package folder in the Store app's
  LocalCache (...\Packages\WiToArTe.HypeHUD-UIEditor_adf5qyt4pdnq6\LocalCache\Roaming\WitoUI\data\exports\<Design>). push=true fails.
- Any new button device: set InteractionRadius 1.5 (default 0 = the player must aim at the thin plate), hide the plate when
  there is a model, and turn it to the player otherwise (uefn/button_reach.py).

## Slap glove (first weapon; built 2026-12-21)
- First session (18:02): the glove attaches (log "ML slap: glove attached, gap 0.000000 cm") and Fire swings it. zaiyh: "too stiff and barely extends". New slap: poses in SlapKeys (slap_glove.verse), wind-up, 2 m reach at 1.85x size, whip across, spring back, 0.78 s; the hit lands at SlapHitAt 0.22 s. Preview: blender/slap_preview.py. New version NOT played yet; the hit on a second player is untested.
- zaiyh: a hit makes the thief drop the monster; the glove floats beside the player like the one at 1:24-1:31 of his STB video
  (refs/stb_glove_floating.jpg); slimy monster paw, any of the 4 concepts, "good texture, high resolution, not goofy".
- Code: verse/slap_glove.verse (the paw), char_place.verse (axis helper), monster_lab_game.verse Slap / Knock / WearGlove.
  Anchor entity = child of fort_character.GetEntity[], paw = child of the anchor. No Epic example of this, so Run() checks it every tick and
  moves the anchor by hand if it doesn't follow. After a session grep the log for "ML slap:" to see which one happened.
- Bar: BarSel -1 = SLAP (first slot, out by default). Fire = slap: closest player within SlapReach 300 cm and 60 degrees of straight ahead.
- Claude's calls, easy to change: no slapping while carrying a monster; a slapped player can't be knocked again for SlapGrace 3 s;
  0.8 s between slaps; knockback/stun levels 1-4 (TierPush, TierStun) rise with rebirths.
- Model: meshy/raw/slap_paw (35 credits, texture_resolution 4k costs the same as 2k) -> blender/meshy_static.py (0.59 m high, 30000 tris, yaw 90)
  -> blender/paw_fix.py (Meshy gave the thumb a second claw; this removes it) -> uefn/import_slap_paw.py. Check: blender/prop_closeups.py.
- Sound: uefn/sfx/Slap_Hit.mp3 -> uefn/build_slap_sound.py (ML2_AudioSlap, wired to SlapSound). Icon: ui/make_slap_icon.py.
- Not used: held_item_template (Beta since 42.30, so "custom weapons = guns only" above is outdated). A forum report says held items vanish
  while sprinting; the thread is tagged both Fixed and ByDesign.

## Ghost Cloak (2026-12-22, compiled, untested in game)
- zaiyh asked for it by name and said yes to: $50K per use, 10 s invisible, 45 s wait after it ends, 1.25x speed. Steal a Brainrot's Invisibility Cloak
  (fan wiki): $300K once at 4 rebirths, 2x speed, no time limit, no gear while carrying.
- Bar item 5 CLOAK -> UseCloak / RunCloak / EndCloak in monster_lab_game.verse ("ghost cloak" section). Settings: CloakCost, CloakSecs, CloakWait. If
  CloakSecs goes above 10, raise ML2_CloakSpeed's Effect Duration too.
- Ends early on a grab, a slap, hitting someone, or any hit taken: EndCloak sits in StartCarry, Slap, OnHit and at the top of DropCarry.
- Hidden: body = fort_character.Hide(); paw = GloveOut; held weapon = PutAway (bar_items.verse), because Hide() leaves held items in the air (Epic forum
  bug 2720161); name tag = ML2_GhostSelector -> class 2 (ML2_GhostClass: copy of class 1 with Always Show Name Plates = Always Hide).
  After a session grep the log for "ML cloak:" (1 item put away = good, 0 = the weapon floats).
- Smoke: GhostPuff in slap_glove.verse (NS_Trait_Demon in pale violet). Sound: uefn/make_ghost_sfx.py, made from scratch, not listened to.
- Rebuild: blender/ghost_cloak_icon.py -> ui/make_slap_icon.py; compile, then uefn/build_ghost_cloak.py. Picture: refs/ghost_cloak_2026-12-22.jpg.

## Stun turret (2026-12-22, compiled, untested in game)
- zaiyh asked for it ("Build it"). Bar item 4 TURRET -> PlaceTurret in monster_lab_game.verse ("stun turret" section); model and bolt entities in
  verse/stun_turret.verse. Settings on the game device: TurretCost 100000 (Claude's guess), TurretSecs 60, ZapFreeze 1, ZapSafe 3.
- It zaps anyone in the lab except the owner, through the slap's own DropCarry and Stun. Not saved if the owner leaves.
- Landing zone: x within 260 of the door, 320-1150 deep. 2,016 spots over all 8 labs traced clear of shelves, stands and collect pads.
- Simulated 3,000 robberies: first zap about 0.03 s after stepping in, 1.8 zaps each, none outside. So it is strong; watch the balance.
- Countdown: ML2_TurretTimer0-7 (copies of shelf tags, 1.5 size). A billboard draws its text about 115 cm x its scale above itself.
- Rebuild: blender/stun_turret.py <out> (6,288 + 22,200 tris, one 2048 texture) -> uefn/build_stun_turret.py with PART = 'assets', then 'devices'
  (compile the Verse first). Sound uefn/sfx/Turret_Zap.wav (freesound electric crackle, AtevonHes, CC0, plus a synth sweep; not listened to).
  Icon: ui/make_slap_icon.py. Picture: refs/stun_turret_2026-12-22.jpg.
- Pass Blender a full path: a relative <out> once wrote the pictures to C:/blender and mixed two texture layouts.

## Effects + screens, look plan 7 and 8 (2026-12-21 night, untested in game)
- Thief: `ThiefGlow` (verse/thief_glow.verse), started in StartCarry, ends on C.Stop or when the character is gone. SM_ThiefBeam + MI_Aura_Thief
  come from uefn/build_thief_beam.py. The light is a Scene Graph sphere_light_component, 60 cd, 7 m, no shadows.
- Auras: uefn/aura_ladder.py (MODE='old' undoes it). Rarity colours in the UI follow the auras.
- Monster card has 9 new bools Rar0..Rar8 (one pill per rarity), all set in the card's fill code; a bool never set shows its layer.
- Look plan is done except the sky, which needs zaiyh's yes.

## Sharper monsters (2026-12-21 night, untested in game)
- Cause: blender/meshy_to_game.py packs the UVs loosely (about a quarter of the texture used) and bakes metal too dark (DIFFUSE of a metallic material).
- Fix: blender/rebake_sharp.py <monster> packs tight and bakes again from meshy/raw, still 2048, into meshy/sharp/<monster>/. Only the UVs inside the
  FBX files change; bones, weights and animations stay. New monster = meshy_to_game.py, then rebake_sharp.py, then uefn/import_sharp.py (set ONLY).
- First version bled colours in game (blue/brown specks in fur, patchy glow): smart_project leaves thousands of tiny UV pieces, and the smaller copies the
  game shows mix neighbours together. blender/uv_charts.py merges them into a few hundred big pieces (Voltjaw 2,306 -> 293). A piece that folds, stretches
  or overlaps goes back to its small ones ("back" % in the CHARTS line). Judge it in the UEFN editor from the same camera, not by numbers: no measure caught it.
- Monsters with odd sources are listed in SPECIAL in rebake_sharp.py (Coatrat uses raw coatrat2; Syringler, Moldmunch, ReactorRex search further).
- 9 walk meshes (SK_<Cap>Walk) were saved with WorldGridMaterial, so those monsters walked grey. Fixed in import_sharp.py and at the source in import_walks.py.
- SIZE: read it in UEFN Python: s = get_editor_subsystem(ValkyrieProjectSize); s.fetch_project_size_stats(False) and s.fetch_project_limits() (async: read
  .value in a second call). Uploaded 2026-12-21 17:11 EST: 355.4 MB download. Limits from the same call: 400 MB download, 4 GB upload, 300 MB memory.
  Biggest parts then: props 158 MB, monster textures 148 MB. To stay under, monster bump maps are capped at 1024 (max_texture_size; the source stays
  2048): no visible difference with the camera almost touching Vatgator.
- All 38 are done (2026-12-21 21:45 EST), each looked at in the editor: refs/monsters_sharp_2026-12-21.jpg. The 12 variants sit on top unchanged.
- EDITOR PICTURES LIE ABOUT SHARPNESS: a scene capture gets small streamed copies of every texture. For pictures run uefn/full_res_pictures.py with
  `FULL = True` in front, take them, run it with `FULL = False`. Never save the project in between (38 always-loaded monsters cost phones memory).
  How sharp the game shows them is NOT confirmed (his last video is 720p). never_stream is NOT a way out: UEFN's own check refuses it
  ("Texture needs to support streaming"), so nothing could be uploaded with it on.
- Brainstalker's head was a flat pink ball: the "height glow" (4.0, 0.6, 2.2) drowned the brain. Now 0.2, 0.03, 0.11 with GlowStrength 1.5
  (make_glow_material.py). It still glows and pulses.
- Idea, not done (his call): most variants (Cosmic, Molten, Gold...) hide the monster's face. Keeping the eyes visible would tell monsters apart.
- Thumbnail retaken sharp: publish/thumbnail_v2_1920x1080.jpg (the old one is untouched). Spiralord's face shows, the subtitle moved down, no cut-out holes.

## Download size, measured (2026-12-22, saved and validated, untested in game)
- uefn/size_report.py gives the real size of every file in the last upload. 2026-12-21 17:11 upload: 353 MB = monster textures 148, prop models 54,
  prop and look textures ~100, the rest small.
- UEFN ships textures at 2048 at most, whatever the source is: the 4K prop maps were the same size as the 2K ones (1.4-2.8 MB). So 4096 sources only help
  when baking, and a cap of 2048 saves nothing. A cap of 1024 does (memory in the editor drops 75 -> 19 MB for 14 maps).
- Unused files cost nothing: 90 leftovers (old Grinbat, old lab) were 0.08 MB of the upload. Left in place.
- zaiyh's Fortnite runs in Performance mode (es31, Nanite off), like many players. There the FALLBACK mesh shows. The hub props had 200k Nanite
  triangles nobody in that mode sees, and only 3-22k in the fallback: torn pipes on the Fuse Machine, crooked Star Gate edges. uefn/prop_detail.py:
  Nanite 50k, fallback 8-30k, bump maps 1024. Before/after: refs/props_before_after_2026-12-22.jpg. The editor's scene capture shows the fallback too.
- Estimate now: about 245-270 MB of 400 (monster bump maps ~65 MB less since that upload, props ~40 MB less). Only the next upload confirms it. The 9 new monsters add about 27-32 MB (estimate), so about 275-300 MB.
- 2026-12-22: the 8 lab-look bump maps are 1024 too (~15 MB less, estimate; before/after picture showed no difference). Left: SM_LabPodGlass (3.6 MB).
- UEFN froze 2026-12-22 00:54 EST (GPU timeout after hours idle, cause unknown). Restart: Start Menu shortcut, then open_project(p, True); without True the
  project opens on an empty Untitled map and LevelEditorSubsystem.load_level('/501b7e32-.../MonsterLab') is needed.

## Bug hunt 2 (2026-12-21 night, compiled, untested in game)
Read all the Verse and every device setting. Fixed in monster_lab_game.verse unless a file is named:
- Fortnite allows 100 spawned props per device (200 per island; Fortnite.digest.verse). Monsters, traps and trait effects share it, so a full server could
  leave monsters invisible. Effects now only get what a full set of monsters and traps leaves over (FxRoom, FxLive). A failed spawn prints "ML spawn FAILED".
  With 8 full labs only about 1 effect is left; with 4 labs about 45.
- Settings MUSIC and SFX could not mute anything: all 50 audio devices were heard by EVERYONE and MusicPlayer pointed at a deleted device. Now
  NON-REGISTERED PLAYERS ONLY + the right link (uefn/fix_audio_mute.py; the three build scripts too). SFX also covers the sirens and the slap.
- Stealing with full shelves got the thief stuck. Now the same rule as the belt: a better monster replaces your weakest (it sells back), else the grab is
  refused. If the shelves fill up on the way, the monster runs home. SpotFor. Reversible.
- A monster dropped right after the grab had no name tag, and stolen ones showed level-1 income.
- A bought mutation wave could be replayed by leaving within 10 s of joining. Saved at once now. Same for a wheel prize lost by leaving mid-spin (SpinPrize).
- "NEXT EVENT 0:00" for 5 s after each event. Star monsters and the Meltdown monster now wait for a free belt slot instead of being skipped.
- Traps only charge when the trap really appeared. Steals are saved. Money over a trillion shows as T.
- Checked and fine: trap spots (picture), strike height against the glass labs, no doubled props, no grey materials, all device links filled.
- 2026-12-22: lab walls stop the slap now (WallBetween in monster_lab_game.verse; compiled, untested in game). It matched line traces against the real
  walls in 2,929 of 2,940 random slaps; the misses are door-frame edges. A slap still goes through a locked laser door.

## Bug hunt 3 (2026-12-22, compiled, untested in game)
- Sound distances: Audio Player distances are in METERS, the build scripts wrote cm (800-5000), so every cry, siren, slap, zap and cloak sound played at
  full volume across the whole map. 50 devices divided by 100 (uefn/fix_audio_distance.py; the build scripts too): cries 15 m full, silent at 50; slap,
  zap, cloak 8/25; sirens 25/50. A robbed owner far away gets the text message, not the siren.
- The SFX switch missed the Ghost Cloak sound (my miss when I built it).
- Bar items are ignored while a screen is open or while stunned (OnUseItem). Before, only the slap was: a click on a menu button could have bought a
  $100K turret if the menu let the click through, and HOME was a way out of a zap.

## 9 new monsters, batch 3 (2026-12-22, compiled, untested in game)
- Epic 38-40 Chompvine, Shockfin, Scalpede; Mythic 41-43 Vialwidow, Shardhulk, Dreadlure; Secret 44-46 Plaguebeak, Rustreaper, Cryotitan.
  Each has idle, walk, 12 variants (idle + walk), 22 book pictures, a card picture and a cry. 47 monsters now. Picture: refs/batch3_in_uefn_2026-12-22.jpg.
- Steps for the next monster: meshy/meshy_gen.py -> blender/batch_new9.sh -> rebake_sharp.py -> bake_check.py (backwards bump map must be under ~2%) ->
  glowmask.py new9 -> walk: rig_human.sh (two legs, 5 credits) or leg_rig.py (many legs, free) -> uefn/import_monsters.py, import_walks.py,
  build_monster_props.py, build_walk_props.py, build_variants.py -> book_pics.py + book_pics_table.py -> jar_roll.verse -> card picture (HypeHUD + FillCard
  + fix_ui_root.py) -> cry as WAV -> wire_batch3.py.
- Grey patches (Plaguebeak, 21.7%): thin layers poke through each other when simplified. SKIN=0.008 in front of batch_new9.sh melts them into one skin: 0.2%.
- Leg-rig walks were invisible: an animation imported on its own loses the root bone's x100. import_walks.py puts it back (match_root_scale). All 47 checked.
  Always photograph the _Walk prop too; its measured size looked right while nothing was visible.
- Older monsters over 2% on bake_check (Fangrave, Moldmunch, Syringler): handled 2026-12-22, see "Texture faults, all 48".
- A slap is stopped by a LOCKED laser door both ways (WallBetween).

## Valerie, Secret 47 (2026-12-22, compiled, untested in game)
- zaiyh picked version 3 of refs/concepts/valerie_v2_sheet_2026-12-22.jpg. 48 monsters now (the Monster Book's 2 pages are now full; a 49th opens a
  third page by itself). Pictures: refs/concepts/valerie_3d_2026-12-22.jpg, refs/valerie_in_uefn_2026-12-22.jpg. 40 Meshy credits.
- Own aura: MI_Aura_Valerie (uefn/valerie_aura.py), picked by AuraMaterial() in monster_lab_game.verse. No extra props.
- blender/valerie_fix.py: fangs (painted on the raw texture before baking); weights (hair to head and back, wings to spine, torso by height, eye glow, smudge).
  Order: fangs -> batch_new9.sh -> rebake_sharp.py valerie valerie 0.002 -> rig_human.sh (5 credits) -> weights. After any new re-bake run weights again on
  meshy/game/valerie/Valerie_Meshy_Walk_rig.fbx copied to meshy/sharp/valerie/Valerie_Meshy_Walk.fbx; it also copies the new texture layout over.
- Texture scraps (white bits on a black wing) = two parts of the model sharing one texture spot. blender/uv_overlap.py measures it. Two causes, both fixed for
  every future re-bake: rebake_sharp.py matched faces by their old texture spot (now by order), and uv_charts.py kept pieces that cover themselves
  (now split; 2.2% -> 0.00%).

## Texture faults, all 48 (2026-12-22, imported, untested in game)
- Measured all 48 (uv_overlap.py + bake_check.py), 12 were worth a try. Re-baked and imported: Cogwraith, Fangrave, Mothrax, Plasmaray, Pogoblin, ReactorRex,
  Spiralord. Kept their old bake because the new one was no better: Moldmunch, Syringler, Hazbrute, Howlgrim, Shockfin. Picture: refs/texture_fixes_2026-12-22.jpg.
- rebake_sharp.py takes several search distances (`-- cogwraith cogwraith 0.002,0.004,0.007,0.01,0.02,0.04`), keeps the cleanest, and prints SCRAPS
  (% of the surface with the wrong colour) for the old and new bake. Fine patterns (fur, lightning) never reach 0: compare old with new only.
- Backwards bump spots: no search distance removes them on thin layers. blender/flat_backwards.py makes just those spots flat. Run it LAST, after bake_check.py
  (which reads 0% afterwards by design). Done on the 12 above plus Coatrat, Rustreaper, Wraplet. UEFN drops the blue channel, so in game they were a wrong tilt.
- Known limit: re-baking Shockfin a second time stops with "faces in another order" (Blender drops 2 empty faces). Start again from the committed files.
- A photo taken seconds after an import shows smeared textures: they are still loading. Take it again before judging.

## The 31-item list (2026-12-22, all built, saved, 4,631 valid / 0 invalid, untested in game)
List + zaiyh's words: ASKS-2026-12-22.md. First half = commit 72c5341, second half = the commit after it.
- Machines (x 2900 / 6100 / 9300): wheel +1250, Lab Store -1250; Fusion +1250, Luck Lab -1250; Mutation Waves +1250, Item Shop -1250.
- Item Shop: Slime hand free, Frozen $100K, Void $2.5M, Demon $50M, Spiral $500M; Speed Boost $25K once; Stun Turret $250K once (60 s on, then
  2 min recharge); Ghost Cloak $50K per use; Slime Trap $25K per use. Slap strength comes from the hand, not the weapon tier.
- x2: gone for buying and for monster levels; a random MONEY RUSH instead (first about 5-13 min in, then every ~19-35 min).
- Wave show (verse/wave_show.verse, uefn/build_wave_show.py): giant wave down the map, 8 geysers, rocks, bolts, orbs, rumble/thunder/impact
  sounds (sfx/wave_sounds.py). 14 props wait at z -1450; the class moves them with the prop animation controller, MoveTo if that fails (log "ML wave:").
  Waves you buy get their own sky (ML2_WaveSky0-2, priority 4000; event skies are 5000) and belts 7/8.
- Wheel (uefn/place_wheel_cam.py, sfx/wheel_sound.py): ML2_WheelCam takes over when the wheel screen opens; keyframed spin, exact final turn (log "ML wheel:").
- Special versions: 576 materials keep the monster's own picture (uefn/mutations_keep.py, variant_skins.py). They had all used the Grinbat's.
- Book: all 1,056 pictures re-shot. uefn/book_shoot.py (one color shot per version, one mask per half) -> blender/book_cut.py (cuts, paints the 9 traits)
  -> uefn/import_book_pics.py -> uefn/fix_blue_textures.py. book_pics.py (Blender stand-ins) is no longer used.
- Lab textures 2048 (blender/lab_textures.py, uefn/import_lab_textures.py). In the editor four lab looks overlap at the same spot; the game shows only the chosen one.
- Size: not re-measured. Estimate 300-330 of 400 MB; the true number needs an upload (size_report.py reads the last upload).
- Before saving the level: full-size textures off, THUMB_ actors gone, sky preview back to game priorities.
- Before publishing: FirstEvent 360, EventSeconds 720, EventGap 600, StrikeEvery 45, MeltdownTestAt -1, MeltdownSeconds 1800.
