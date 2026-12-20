# Monster Lab: V-Bucks plan (draft for zaiyh, 2026-12-19)

Nothing here is built yet. This plan waits for zaiyh's OK on the offers, prices and the 3 questions at the end.

## What Epic allows (checked 2026-12-19)
- **Who can sell:** you must be 18+, enrolled in the Fortnite Developer Program (create.fortnite.com/enroll), and answer "Digital Purchases" in the IARC questionnaire when publishing.
- **Prices:** 50 to 5,000 V-Bucks, in multiples of 50. All sales are final. Items work only on our island. Players can't gift them.
- **Revenue share:** 100% of the V-Bucks value from **Jan 9 2026 to Jan 31 2027**, then 50%. That is roughly 74% of the store price now, and roughly 37% later.
- **Labelling:** anything that gives a real advantage must be flagged `ConsequentialToGameplay` (a label, not a ban).
- **Paid random items:** anything random you pay for counts as a paid random item. That includes a luck boost, a paid wheel spin, and a paid mutation wave, since each makes rare drops more likely. Each one must:
  - show exact % odds before purchase;
  - be blocked for players where `RestrictPaidRandomItems` says so (Belgium, Netherlands, Australia, Singapore, Qatar, and under-18s in the UK and Brazil);
  - be something parents can turn off.
- **Sales language:**
  - No "Buy Now!", "Grab it!" or "Unlock!" style text. "Available now" is fine.
  - No pop-up prompts for players where `RestrictDirectPromptsToPurchase` applies (much of the EU, plus minors).
  - The store must open only when the player chooses to open it. That matches our one-button-one-screen rule.
- **Testing:** in UEFN sessions (Live Edit or private playtest), no V-Bucks are charged and items vanish when the session ends. The Esc menu has Debug Commands: Open Storefront, Grant All, Remove, Print Owned.

## API we'd use (from UEFN's installed digest, `/UnrealEngine.com/Marketplace`)
`entitlement` (MaxCount, Consumable, PaidRandomItem, PaidArea, ConsequentialToGameplay, Name, Description, Icon), `entitlement_offer` (Price = MakePriceVBucks(N), EntitlementType), `bundle_offer`, `BuyOffer`, `ShowOffersDialog` (Epic's own purchase window), `GetPurchasedEntitlements`, `GetEntitlementsChangedEvent` (the only correct place to apply a purchase), `ConsumeEntitlement`, `RestrictPaidRandomItems`, `RestrictDirectPromptsToPurchase`.
Every item needs a square icon texture (power of two), which we make from our own art.

## Proposed offers: phase 1 (nothing random, so no odds UI needed)
| # | Item | Type | What it does | V-Bucks |
|---|------|------|--------------|---------|
| 1 | **2x Money** | one-time (forever) | All lab income x2, stacks with rebirth and book bonuses | 400 |
| 2 | **VIP Lab Pass** | one-time | +50% income, VIP tag over your name, gold lab sign | 600 |
| 3 | **Auto-Collect** | one-time | Lab money flows straight to you, no walking to the pad | 300 |
| 4 | **Extra Shelves** | one-time | +5 shelf slots in your lab | 350 |
| 5 | **Cash Crate** (S/M/L) | consumable | 15 / 60 / 240 minutes of your current income, minimum $10K | 100 / 300 / 900 |
| 6 | **Money Boost 30 min** | consumable | x2 income for 30 min; time adds up if you buy more | 150 |
| 7 | **Rebirth Token** | consumable | Rebirth without losing your luck level (the "premium rebirth" idea) | 250 |
| 8 | **Starter Bundle** | bundle | Cash Crate M + Money Boost + 1 Epic monster (fixed species) | 400 |

Phase 1 needs:
- 1 new Verse file (`vbucks_shop.verse`) with entitlements, offers and the purchase handler;
- one in-world **SHOP stall** button that opens one shop screen (HypeHUD, from the STB shop frames), which then calls Epic's `ShowOffersDialog` / `BuyOffer`;
- the durable perks re-applied on every join from `GetPurchasedEntitlements`;
- 8 icons.

Estimate: one working session, then zaiyh tests in a UEFN session (free, nothing charged).

## Phase 2 (random, needs an odds screen and region blocks)
- **Luck Boost 15 min** (x2 luck), **Mutation Wave now** (skip the cash price), **Lucky Wheel spins** (3 / 10 packs).
- These are STB's biggest sellers, but each must show the full % table on the offer and be hidden where restricted. That's more UI and more moderation risk, so I recommend launching phase 1 first.

## What I'd NOT sell (my straight opinion)
- **Steal shield / base lock for V-Bucks:** this blocks other players and makes the game feel pay-to-win. It's not clearly banned, but it is the kind of thing that hurts retention and draws complaints.
- **A guaranteed ???-tier monster:** this kills the chase. The book's rarest pages should stay earned.

## Questions for zaiyh
1. Are these offers and prices OK, or do you want changes?
2. Phase 2 (paid luck, waves and spins with odds shown): now or later?
3. Do you want the shop stall in the hub (next to the Lucky Wheel), or the item in the hotbar?

Sources:
- https://dev.epicgames.com/documentation/fortnite/in-island-transactions-overview-in-fortnite
- https://dev.epicgames.com/documentation/fortnite/creating-items-and-offers-in-fortnite
- https://dev.epicgames.com/documentation/fortnite/in-island-transactions-restrictions-in-fortnite
- https://dev.epicgames.com/documentation/fortnite/in-island-transactions-best-practices-and-debugging-in-fortnite
- Local: UnrealEngine.digest.verse, Marketplace module
