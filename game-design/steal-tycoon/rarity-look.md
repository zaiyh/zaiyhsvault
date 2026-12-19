# How rarity reads: study of Fortnite "Steal the Brainrot" (2026-12-19)
Source: gameplay frames from two YouTube videos (4b-5rZgLExg, diZ9kaESn0M), 10 frames. Sheet: refs/stb_rarity_frames.jpg.

## What they do (seen in frames)
1. **Floating nameplate over every unit.** This is the main rarity signal. Lines, top to bottom:
   - mutation (in its own colour, e.g. "Ice & Fire", "Gold");
   - name (white);
   - **rarity word in a tier colour** (Secret = black with a white outline; Brainrot God = red/rainbow);
   - income per second (green);
   - price (yellow).
2. **Mutations recolour the whole model.** Gold = solid gold model; Ice & Fire = icy translucent body plus fire and ice particles; Rainbow.
3. **Neon pads under owned units** at the base, plus a "Collect" label.
4. **UI cards** (machines, inventory) carry a rarity tag in the corner in the tier colour.
5. **HUD countdowns**: "Guaranteed Legendary in 05:17" and "Guaranteed Brainrot God in ...". Spawn timing makes rare tiers into events.
6. Size: no clear scale-up by rarity; size varies per character.
7. Gap: I did not get a clean frame of the spawn carpet with low and high tiers side by side.

## What we apply
- **Legendary = glowing body** (M_MonsterGlow, done). Our models carry it themselves, so a Legendary reads as special even without the nameplate. Commons and Uncommons stay on M_MonsterTex with no glow.
- **Nameplate per monster**: rarity word in a tier colour (Common grey, Uncommon green, Legendary gold), name, income/s, price. (Engine build stage.)
- **Tier aura**: NS_FX_Aura in the tier colour on Legendaries (gold), none on Commons.
- **HUD "Guaranteed Legendary in mm:ss" timer** plus a spawn announcement. (Engine build stage.)
- **Mutations** (Gold, etc.) as a later layer: the material already takes per-instance params.
- Size: zaiyh wants to see them in-game before scaling. Keep 230 tall for now.
