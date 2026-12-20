# Monster Lab build plan (from STB study, zaiyh 2026-12-19 20:40 EST)

Direction (zaiyh): **fast progression from the first minute, built for SOLO play**. Plenty to progress through, but it moves fast.
Mid-game **events (10–15 min)** change the scenery and bring rarer monsters. **x2 money boosts** (spin, level milestones) so you don't log off.
Sources: STB-VIDEO-BREAKDOWN.md, STB-CHECKLIST.md. Rule for every step: Verse build 0 errors → full validation 0 invalid →
zaiyh tests in game (I never touch the Fortnite client) → commit + push.
Times are EST and assume I work straight through. A step that needs zaiyh's test waits for him; I start the next one meanwhile.

| # | Step | What exactly | How | ETA (done by) |
|---|---|---|---|---|
| 0 | **Item bar fix** | Give the 5 bar items to the agent's Inventory Root (not the character). Set Island Settings → Custom Inventory Configuration so the hotbar subinventory exists. | Verse + island setting | Sat 21:30 → **zaiyh test** |
| 1 | **Fast-progression balance** | Re-tune rarity weights, prices, income, collect rate so the first 10 min give several good monsters solo. A sim script prints cash/monsters at 1/5/10/30/60 min. | Verse tables + sim | Sat 23:00 |
| 2 | **Luck level + Luck Lab stall** | Saved `Luck` per player. Each rarity has a weight curve and `MinLuck`. Stall in the hub with +1/+5/+10/+100 buttons (price climbs). Luck and tier on the HUD. | Verse, buttons, HypeHUD field | Sun 01:30 |
| 3 | **x2 money boosts** | Timed boosts (x2 cash 10/15/30 min) stacking in time, timer on the HUD. Sources: free spin every 15 min of play, milestone rewards (every 10 monster levels / first Epic / first Legendary), event finish. | Verse + HypeHUD timer | Sun 03:30 |
| 4 | **Events (10–15 min)** | Every ~30 min a random event: lighting/fog/sky change, event-only rare monsters on the belt, x2 luck, a sky sign + countdown, "EVENT STARTS IN" before. 2 events to start (e.g. Blood Moon, Toxic Storm). | Verse + Day Sequence/post-process devices + belt table | Sun 07:00 |
| — | zaiyh playtest of 0–4 | One session to test bar, pace, luck, boosts, an event. | zaiyh | when he's up |
| 5 | **Rebirth** | Rebirth stand + HypeHUD screen (warning, unlock icons, luck bar 150). Resets luck, keeps cash and monsters. Gives cash multi, +10 s lock, +1 slot, slap tier. Floor 2 at rebirth 3. | Verse + HypeHUD | Sun 10:00 |
| 6 | **Monster level-up / sell card** | E at a shelf → card: level, income, Level Up x1/x10/x100, Sell. Level saved per shelf. Freezes you while open. | Verse + HypeHUD + save convert | Sun 13:00 |
| 7 | **Collection book** | Book on the bar opens a screen: tabs per mutation, card grid (black = missing), goals (+0.5x cash, base skin). Full shelves → auto log + sell (the orb idea). | Verse + HypeHUD | Sun 17:30 |
| 8 | **New tiers + gold + more monsters** | Extraordinary and ??? above Mythic, a Gold mutation, more belt slots and shorter gaps. New monsters via Meshy (35 credits each, **ask zaiyh first**). | Verse tables, Meshy | Sun 19:30 (code; models after his OK) |
| 9 | **Slap + gear by rebirth** | Weapon tiers become slap gloves; gear stall screen ("Needs N rebirths" / EQUIP); speed shoes, ghost, trap; gear decides the bar's gear slot. | Verse + custom items + HypeHUD | Sun 23:30 |
| — | zaiyh playtest of 5–9 | | zaiyh | |
| 10 | **Hub map rebuild** | Hub plaza along the belt, laid out by hand from pictures: Luck Lab, gear stall, premium counter, wave portal, event stage, update board, Top 10 board, then dense dressing. Bases get floor 2 with stairs + its own lock. | Blender + Meshy + UEFN | Tue 20:00 (biggest job, ~1.5 days) |
| 11 | **Base stands, stats, settings, offline, Top 10** | Rebirth/Friends/Settings stands, name + income plate over each lab, Stats screen, offline earnings (if Verse has a real clock), leaderboard device. | Verse + devices + HypeHUD | Wed 06:00 |
| 12 | **Waves + fuse machine** | Wave portal (next rolls = chosen mutation x3 for a while); fuse 3–5 monsters for a chance at the next rarity. | Verse + HypeHUD | Wed 13:00 |

Total: about 4 days of my time, plus zaiyh's test sessions. The first playable chunk (0–4) is ready Sunday morning.
Not in this plan (later or zaiyh's call): V-Bucks items (need the published island), trading, code kiosk, sprites/pets.
