# Monster Lab: V-Bucks plan v2 (matched to zaiyh's STB video, 2026-12-20)

Nothing here is built yet. It waits for zaiyh's OK on the open questions at the end.


## Changes from zaiyh, 2026-12-20 (these win over the tables below)
- Fusion Machine: each fusion costs 200 V-Bucks (`fuse_use`, paid random item) or a free fusion from the Lucky Wheel. The Fusion Luck Boost item is gone.
- Mutation waves are V-Bucks only, three fixed waves: Toxic 150, Frostbite 200 (Frozen mutation), Void 400 (Shadow mutation). A bought wave starts now or right after the running one. Exact chance (now -> during the wave) is on each card.
- Rebirth: a small, quiet "or 300 V-Bucks" button on the Rebirth screen (hidden for players Epic says we can't prompt). It rebirths without the Luck requirement; Luck still resets.
- Lucky Wheel: first free spin after 15 min, then every 30 min. Prizes and exact odds: x2 money 5 min 30%, cash bag 16%, x2 money 10 min 20%, +5 Luck 15%, free rebirth 2%, free fusion 6%, free mutation 6% (each of 12 mutations equally likely), x2 money 30 min 5%.
- Guidelines kept: every paid random item (luck, spin, fusion, waves) shows exact odds before Epic's purchase window, is refused where RestrictPaidRandomItems says so, and no screen pushes a purchase at players RestrictDirectPromptsToPurchase covers.

## Where the store goes
- **Lab Store stall in the middle of the hub**, at the spot where STB has its shop. That is next to our jar shop (ShopSt0, around x -2600, y 0). Same rule as everywhere else: one button opens one screen.
- **Hotbar item "Lab Store"**: opens the same screen from anywhere.
- The store has tabs on the left, like STB's Premium Shop: Luck, Labs, Spins, Passes, Waves.

## Offers (everything that sells for V-Bucks in your video, plus your Spiral Lab and spin price)
| Where in the video | Our item | V-Bucks | Type | Random? |
|---|---|---|---|---|
| Luck Shop 4:52 | +1 / +5 / +10 / +100 Luck (cash price stays too) | 50 / 200 / 350 / 3,500 | one-use | **yes: odds shown** |
| Bases menu 2:36 | **Spiral Lab** theme, more premium labs later | **800** each | permanent | no (cosmetic) |
| Spin wheel 5:04 | Lucky Wheel spin (free spin every 15 min stays) | **100** | one-use | **yes: odds shown** |
| Rebirth 2:28 | Premium Rebirth: keep your luck | 300 | one-use | no |
| Level-up 6:00 | Monster level +1 (button on the monster card) | 50 | one-use | no |
| Premium Shop 3:38 | VIP Pass: +100% cash, VIP tag, +10 s lock | 500 | permanent | no |
| Premium Shop 3:38 | Mutation Wave now (3x chance) | 150-400 | one-use | **yes: odds shown** |
| Fusion 4:02 | Fusion Luck Boost x2 | 500 | one-use | **yes: odds shown** |

- **Collection labs stay free.** For example, the Toxic Lab unlocks when you finish all the Toxic monsters, like STB's Collection Bases. Premium labs are the 800 V-Bucks row, like STB's Premium Bases.
- A lab theme swaps the colours and materials of your lab building, sign and pads. Only the look changes; it gives no bonus. That keeps it a cosmetic item.

## Exact odds (shown in the store before anyone buys)
**Lucky Wheel spin** (the weights already in our code add up to 100):
| Prize | Chance |
|---|---|
| x2 money 5 min | 35% |
| x2 money 10 min | 25% |
| +5 Luck | 15% |
| Cash bag | 12% |
| JACKPOT x2 money 30 min | 8% |
| +15 Luck | 5% |

**Luck, Waves and Fusion boost:** the store shows a table of each rarity's chance per jar **now** and **after you buy**, worked out live from the real roll code (jar_roll.verse), so the numbers are always exact.

## Rules I'll build in, so it passes Epic's checks
1. Each random item is flagged `PaidRandomItem` and shows the % table on its page before purchase.
2. `RestrictPaidRandomItems`: players in Belgium, the Netherlands, Australia, Singapore and Qatar, plus under-18s in the UK and Brazil, and kids whose parents turned paid random items off, see those items greyed out with "Not available in your region". Everything else still works for them.
3. `RestrictDirectPromptsToPurchase`: no V-Bucks pop-ups or "x2 available!" signs for those players. The store opens only when you press it.
4. No "Buy Now!" or "Grab it!". Buttons show just the price ("800 V-Bucks"), and the store is called "Lab Store", never "Item Shop".
5. `ConsequentialToGameplay` is on for luck, VIP, rebirth, level and waves (Epic requires this label), and off for lab themes.
6. Every item has its own icon from our art. Text says the items only work in Monster Lab.
7. Purchases are applied only through Epic's "entitlements changed" event, which is the safe way. Permanent items are re-applied every time you join.
8. No bundles for now, which avoids Brazil's bundle rule.

## Needed from zaiyh before publishing (I can't do these)
- Be 18+ and enrolled in the Fortnite Developer Program (create.fortnite.com/enroll).
- Tick "Digital Purchases" on the age-rating questionnaire when publishing.
- Test in a UEFN session: purchases are free there, nothing is charged, and items reset after the session.

## Build steps (after zaiyh's OK, after the recording)
1. `vbucks_store.verse`: items, offers, the purchase handler and region checks.
2. HypeHUD WBP_LabStore: tabs plus an odds table, matched to the STB Premium Shop and Luck Shop frames.
3. A Meshy model for the Lab Store stall (~35 credits), placed in the middle; plus the hotbar item.
4. The lab theme system plus the Spiral Lab theme. The Toxic collection lab uses the same system.
5. Build, validate (0 invalid), then zaiyh tests.

Sources: dev.epicgames.com IIT overview, creating items and offers, restrictions, best practices; UEFN digest Marketplace module.
