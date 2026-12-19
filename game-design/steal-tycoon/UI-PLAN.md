# Monster Lab UI plan (step 5a, 2026-12-19), waiting for zaiyh's OK
Studied from STB gameplay frames: refs/fn01_kyle_HUD_fullres.jpg, fn02_hexsona_LEVELUP_panel_fullres.jpg, fn04_avxry_models_billboards_fullres.jpg, stb_hud.png.

## Why STB's UI looks "built separately"
1. **It's all custom art, none of Fortnite's look.** Rounded panels with gradients (blue to purple), gold or white borders, bevels and drop shadows. They are image files placed in UEFN's own widget editor (UMG), not made in another app.
2. **Every text has a thick dark outline and a shadow.** The font is chunky and rounded. Money is always bright green, rarity text is in its rarity colour, and timers are white.
3. **Icons, not words.** There's a clover for luck, a money bag, and custom hotbar icons. Buttons are big, coloured and have an icon (green-gold SELL, red EXIT).
4. **Fixed corners, with nothing else on screen.**
   - Bottom-left: luck pill, tier, and HUGE green cash.
   - Top-center: the logo.
   - Top-right: the server leaderboard (Player, Rebirths, Steals, Luck, Cash), with your row in yellow.
   - Right edge: event timers ("HONEY EVENT starts in…").
   - Bottom-center: the hotbar.
5. **Popups take the middle of the screen** when you open a monster: a picture card, name, $/s, a level-up row with 1x/10x/100x prices, then SELL / EXIT.

## The engine question ("Forged")
- **Fortnite only runs UI made inside UEFN.** No outside app can add game UI. STB's look comes from UEFN's UI Widget Editor plus custom images.
- **"Forge" in UEFN is an editor tools panel, not game UI.** UEFN has a "Forge" toolset, but it's for editor tools. If you meant another app, tell me its name; you don't need to buy anything.
- **How I build it:**
  1. A UEFN Widget Blueprint driven by Verse fields. It's a released feature, not Experimental; I'll confirm that in the editor before building.
  2. All panel, button and icon art I make as PNGs and import.

## What I'll build (5b), in order
1. **HUD widget** (replaces my current Verse canvas HUD):
   - bottom-left: big outlined green cash, $/s under it, and a pill with the weapon tier icon;
   - top-center: a "MONSTER LAB" logo;
   - top-right: a leaderboard with Player / Steals / Cash, your row highlighted. *Needs 1 more hour; say if you want it now or later.*
   - Sprint bar kept; nothing else of Fortnite's shown.
2. **Art kit:**
   - a panel 9-slice (dark-teal-to-purple gradient, gold border, Monster Lab colours, not a copy of STB's blue);
   - green and red buttons;
   - icons: cash, $/s, weapon, lock, steal;
   - outlined Burbank-style text.
3. **Popups** in the same style:
   - "Not enough cash";
   - "Monster stolen!" / "You stole X!" (big centre banner, 2 s);
   - the weapon upgrade (tier card + price + BUY / EXIT, replacing the bare button text).
4. **Overhead tags stay billboards.** I'll keep the rarity glow as the colour cue. *Billboard text colour is one colour per device, so rarity-coloured name text would need a widget, which UEFN can't attach above a prop.*

## Not in this pass (say if you want them)
- Rebirth screen and event timers: those systems don't exist yet.
- The hotbar: Fortnite draws it, so I can't restyle it. STB's custom hotbar icons are item icons, which come later with custom items.

## ETA
5b takes about 3 h after your OK, plus 1 h if you want the leaderboard now. I'll send a screenshot mockup of the HUD before wiring it in.
