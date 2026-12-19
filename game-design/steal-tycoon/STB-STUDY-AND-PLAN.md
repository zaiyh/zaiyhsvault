# Steal the Brainrot (Fortnite) study + Monster Lab build plan
Studied 2026-12-19 from: gameplay video frames (4 videos, incl. one from 2026-12-18), fortnite.gg island page / paid-item list / update history (3225-0366-8885 by ferins), Epic's in-island transaction docs. Refs saved: refs/stb_rebirth_ui.png, refs/stb_hud.png.

## 1. Their numbers (why this genre is worth it)
- Released Jul 2025, still #5 in Fortnite by minutes played. 8 players per server.
- 38k players at a quiet hour, **407k peak this morning** (their Saturday event). Events cause the huge spikes.
- Day-1 retention 56%, day-7 49% (the genre average is 11% / 4%). Average playtime 118 minutes, 4.3 sessions per player per day.
- They update several times a week, with the big updates on Saturday mornings.

## 2. Everything they have (seen in frames or on their item list)
**Core loop**
- Red-carpet conveyor: brainrots walk along it under a nameplate showing name, rarity (in colour), $/s and price. A "Purchase $X" prompt buys one.
- Base: 2–3 floors with slots (seen "BASE SLOTS 18/27"). A "YOUR BASE" marker floats over yours.
- Collect zone in front of the base with a big "CASH MULTI x15" sign. A cash-remote item collects from anywhere.
- Offline earnings (sold as a paid x10 boost too).
- Steal: carry the brainrot overhead back to your base.
- Lock Base pad: red laser bars across the door. Lock time grows +10 s per rebirth.
- "Friends" pad: lets friends into your base.
- Respawn button (skull) on the hotbar.

**Combat and items (hotbar)**
- Slap glove (knockback plus a short stun; zaiyh confirmed).
- Speed boots, speed coil (with a counter).
- Freeze (snowflake), launch pad, ghost (invisibility), a fire glove.
- The rebirth screen unlocks a new glove at each rebirth.

**Rebirth** (exact screen in refs/stb_rebirth_ui.png)
- Warning: "you will lose all Cash and Brainrot characters".
- Unlocks: income MULTI (e.g. 16x), starting CASH, LOCK BASE +10 s, base Slot +1, and a new item.
- Requirement: a cash amount **plus owning one specific brainrot**, with a progress bar.
- 16+ rebirth levels.

**Luck and rarity**
- Rarities: Common → Rare → Epic → Legendary → Mythic → Brainrot God → Secret → Eternal.
- Mutations (Gold, Diamond, Rainbow, …), traits, and "waves" that apply them.
- Luck stat bought in steps (+1/+5/+10/+100) at a Luck Shop, which also has a spin wheel.

**Machines**
- Eternal Machine: feed in Secrets and see the possible outcomes with odds.
- Machine Skip and Machine Luck (also sold for V-Bucks).

**Events**
- Admin Abuse board with countdowns ("Guaranteed Eternal spawn in 1d 18h").
- Rotating timed events, each with its own countdown on screen: Honey, Chill Hour, Underwater, Rave (disco lighting), Ice & Fire (whole map turns snowy), money rain.
- Event brainrots spawn straight into your base.

**Social and meta**
- Leaderboard: Rebirths, Steals, Luck, Cash.
- Trading. A code keypad next to the spin wheel.
- Christmas Pass: daily and weekly quests, pass shop, login streak.
- Settings: music, VIP tag, sounds, stats.

**Their paid items (66)**
- Luck and odds: Lucky Rot packs at each rarity (random, **Mythic and Secret tiers**), server luck 2x/4x/10x for 15 min, Luck +1.
- Machines: Machine Skip and Machine Luck.
- Progression: Premium Rebirth, x10 Offline Cash, Vault, Recover, Cage, VIP.
- Passes: Premium and Christmas Pass.
- Cosmetics: about 25 base skins (Frozen, Sweater, football countries, …) and themed slaps.

## 3. What Monster Lab already has vs what's missing
| System | Ours today | Gap |
|---|---|---|
| Conveyor, buy, rarity, mutations | yes (slime belt, jar_roll) | nameplates showing $/s and price on belt jars |
| Lab, slots, income, collect pad | yes (8 plinths) | upstairs plinths (slots grow with rebirth); CASH MULTI sign |
| Steal and carry, lock pad with timer | yes (v2) | lock upgrades; red laser visual is already on the map |
| Spawn at own lab, combat, weapon tiers | yes (v2, untested) | knockback feel to be tuned in your playtest |
| Rebirth | multiplier and save only | rebirth button, screen, requirements, rewards |
| Offline earnings | no | add on join: time away × rate (capped) |
| Luck stat, spin wheel, machine | no | Luck Shop, Brew Machine |
| Timed events and countdown boards | no | event engine and Saturday event |
| Leaderboard, quests, codes, settings | no | needed for retention |
| Map border with snow and decoration | no | needed for the January launch |
| Shop and V-Bucks items | no | needs Epic setup (see 5) |

## 4. What sets us apart (pick all or some)
1. **Placeable traps in your own lab** (oil slick, freeze, launch). They only have carry items; we make defence part of the base.
2. **Weapon tiers you buy with cash** (bat → sledge → sword → scythe), each knocking people farther. They just swap slap skins.
3. **Lock upgrades with cash** (your idea), on top of +10 s per rebirth. More choices about what to spend on.
4. **Heist alarm:** when your lab is robbed, an alarm sounds and the thief glows and is marked on the map for 10 s, so you can chase them. More drama, and good for clips.
5. **Growing specimens:** monsters in jars grow over time (small → big model, more income), so old monsters are worth defending. Gives a reason to come back besides offline cash.
6. **Winter launch theme:** a "Frostbite Lab" snow map for January, with a seasonal event every Saturday.

## 5. The 100 V-Bucks random mythic: allowed, with conditions
- Epic allows paid random items, but the item must be flagged **PaidRandomItem = true**, the odds must be shown **before purchase**, and the island must call **RestrictPaidRandomItems** (blocked in Belgium, the Netherlands, UK under-18s, Australia, Brazil, Singapore and Qatar; parents can block it too). The price must be a multiple of 50, so **100 is fine**.
- **Blocker for you to check:** selling for V-Bucks needs your Epic creator account enrolled in the Island Creator Program. One site says you must be 18 or older; I couldn't confirm that on Epic's own pages. Only you can check your account. Until then we build the shop and test it in private.
- Revenue: 100% to the creator until early 2027 (sources disagree whether that ends Dec 31 or Jan 31), then 50%.

## 6. Build checklist (today Sat Dec 19 → playable private build Dec 30 → submit to Epic about Jan 1)
Each step ends with a playtest by you. Times are build time on my side.

### Phase A: Core feel (Dec 19–21)
- [x] Engine v2: lock pad, own-lab spawns, combat, tiers (done Dec 19)
- [ ] YOU: fill the 4 item granters, then playtest v2 (combat feel, lock, steal)
- [ ] Tune knockback and stun from your notes; teleport fallback if needed (2 h)
- [ ] **Rebirth:** button at the rebirth plinth and a rebirth screen. Requirement = cash plus one specific monster. Rewards = income multiplier, starting cash, lock +10 s, +1 plinth, weapon unlock. 10 levels to start (4 h)
- [ ] Belt nameplates (name, rarity colour, $/s, price) and a CASH MULTI sign at the collect pad (2 h)

### Phase B: Economy depth (Dec 22–24)
- [ ] Upstairs plinths: 8 → up to 16, unlocked by rebirth (3 h)
- [ ] Offline earnings, capped at 8 h (1 h)
- [ ] Lock-timer upgrades in a cash shop (1 h)
- [ ] Luck stat with a Luck Shop (+1/+5/+10) (2 h)
- [ ] Brew Machine: combine 3 of one rarity for a chance at the next rarity, odds on screen (5 h)
- [ ] Placeable traps: 3 types, max 3 per lab, only inside your own lab (5 h)

### Phase C: World (Dec 24–27)
- [ ] Border wall around the lab area and a snow ground pass (4 h)
- [ ] Heavy decoration in Blender: pine trees, snow piles, lamp posts, fences, crates, a frozen fountain, Christmas/New Year lights (8 h)
- [ ] Snowfall particles and a winter sky, checked in performance mode (2 h)
- [ ] Hub buildings: Shop, Luck Shop with spin wheel, Event board, Leaderboard wall (4 h)

### Phase D: UI and retention (Dec 27–29)
- [ ] UI pass: HUD (cash, rate, luck, lock, tier), rebirth screen, shop screen, settings (6 h)
- [ ] Leaderboard: Rebirths, Steals, Cash (2 h)
- [ ] Event engine: countdown board and timed events (Snowstorm = more spawns, Money Rain, Frost mutation wave), plus a Saturday "Lab Meltdown" event (5 h)
- [ ] Daily quests and login streak (4 h)
- [ ] Code keypad (1 h)
- [ ] Heist alarm and thief marker (2 h)

### Phase E: Shop and launch (Dec 29–Jan 2)
- [ ] YOU: confirm your Island Creator Program status
- [ ] Shop items: random Mythic jar for 100 V-Bucks (odds shown, flagged), VIP, 2x luck for 15 min, a few lab skins (4 h)
- [ ] Full validation and a mobile/console performance check (2 h)
- [ ] YOU: full private playtest with friends (8 players, to test stealing and lock pressure)
- [ ] Thumbnail, description, tags (2 h)
- [ ] YOU: approve, then submit to Epic (review takes about 1–5 days; in-island transactions add review)

**Realistic total:** about 85 hours of my build time plus your playtests, which fits 1.5 weeks if you test each phase within a day. The tight part is Phase C decoration. If we slip, cut the growing specimens (we already left them out of the list) and push the daily quests to the first update.

## 7. After launch (first updates)
Weekly Saturday event, trading, a pass with quests, base skins, growing specimens, more rebirth levels.

## 8. Why the copies failed (fortnite.gg data, 2026-12-19)
| Island | Released | Last update | Versions | Max players | Players now | All-time peak | Avg playtime | Day-1 | Day-7 |
|---|---|---|---|---|---|---|---|---|---|
| Steal the Brainrot (original) | Jul 2025 | today | 667 | 8 | 38,151 | 1,087,974 | 118 min | 56% | 49% |
| Steal an Egg | Sep 2026 | Dec 18 | 116 | 7 | 7,608 | 73,770 | 57 min | 40% | 32% |
| Steal the Dino | Jul 2025 | Dec 17 | 174 | 8 | 941 | 6,802 | 47 min | 54% | – |
| Steal a PC (1 week old) | Dec 13 | Dec 19 | 5 | 6 | 748 | 4,807 | 40 min | 24% | – |
| Steal a Grinch (1 day old) | Dec 18 | Dec 19 | 2 | 5 | 269 | 432 | 24 min | – | – |
| Steal an Egg [Brainrots] | Nov 2026 | Dec 11 | 8 | 4 | 123 | 519 | 28 min | 19% | 4% |
| Super Steal the Brainrot | Aug 2025 | Jan 2026 | 12 | 8 | 3 | 733 | 23 min | 17% | 1% |
| Steal a Brainrot Fortnite | Sep 2025 | Dec 2025 | 6 | 8 | 8 | 899 | 13 min | 9% | 1% |
| Steal Brainrots [Tycoon] | Dec 2025 | Mar 2026 | 24 | 8 | 5 | 226 | 17 min | 10% | 2% |
About 20 more "Steal the Brainrot" clones sit at 0–3 players.

**What the failures share**
1. **Same theme as the #5 game.** Every "Brainrot" clone is under 1K players at its all-time peak. A player who wants brainrots plays the original. The copies that worked changed the theme (eggs, dinos, PCs).
2. **They stopped updating.** 6–24 versions, then dead for 9–12 months. The winners have 116–667 versions, updated several times a week. Their descriptions claim "Weekly Updates!" and they didn't deliver.
3. **Players quit in the first session.** Average playtime was 13–28 min (winners 47–118), and only 9–19% came back the next day (winners 40–56%). Their descriptions list the same features as the original (offline cash, rebirth, events, secrets), so the problem is how it feels to play, not the feature list.
4. **Small lobbies.** Some run 4–5 players. Stealing needs a full server of targets; all the winners run 7–8.
5. **No scheduled reason to come back.** Steal the Dino promotes a Saturday admin event, a hunting night mode, fusion and trading. The dead clones promote nothing with a date on it.

**What the winners added (one new twist each)**
- Steal an Egg: **hatching** (eggs open into a random pet, size and mutation) and **treadmill speed training** (getting faster makes stealing and escaping easier). Also launched as a collab between three creator studios with promotion behind it.
- Steal the Dino: dinosaur theme, Saturday admin event, night hunting mode, fusion machine, trading, 174 updates.

**What this means for Monster Lab**
- Our theme (monster jars and a lab) is already our own. Keep "Brainrot" out of the title.
- Our twist candidates: traps you place, weapon tiers and the heist alarm. Pick one to lead the thumbnail and description.
- **Updates are the real product:** plan 2 updates a week for the first month, plus a Saturday event from launch day.
- **First 10 minutes:** a new player should buy a monster, earn, steal once and see a rare one within 10 minutes. Target: average playtime 45+ min and day-1 retention 30%+ in the first week; anything under 20% means fix the start before adding features.
- Launch with 8 players, never fewer.
