# Monster Lab map design (study + spec)

Source: frames only (no transcripts), 2026-12-19. Sheets in refs/map-study/.
- stb_nocomm_* : "Fortnite steal a brainrot (no commentary)" HJZ_CRQg_2A, the real Steal the Brainrot (STB) island.
- stb_24h_* : "I Spent 24 Hours in Steal The Brainrot" osoP1kv8G3E (139K views), real STB.
- stb_basetour_late : late-game base tour PJytR77rrbw.
- clone_uefnacademy_bases : a UEFN clone (oMA9Xm-NyRI). Only used for how they pool devices off-map.

## What the real map does (observed)
1. **One straight central carpet.** A wide red carpet (about 8 m, roughly 4 player widths) runs the length of the map. Units walk along it *as full models with nameplates*, not as boxes. Grass on both sides.
2. **Bases line both sides**, facing the carpet. Each base has its own narrow carpet lane (about 3 m) from its door to the main carpet, so the path home is always obvious.
3. **Hub at one end of the carpet:** the spawner building ("BRAINROT MACHINE"), a SHOP building, wooden market stalls with red and white striped awnings, a spin wheel, an event pad with a big "EVENT STARTS IN hh:mm:ss" sign, and a COLLECTION (index) stand. These are clustered so that walking out of your base and down the carpet passes all of them.
4. **Base shell:** a modern rounded pod with a light grey and white exterior and big rounded "pill" window cut-outs. The interior is dark with a grey floor, plus an accent runner carpet down the middle. The owner's name is on a sign by the door, and "YOUR BASE" floats over your own base.
5. **Door = laser bars.** When locked, red vertical bars fill the doorway. Just inside the door is a bright green floor decal reading "COLLECT ZONE / CASH MULTI: x1". You spawn there.
6. **Lock = a pad you step on**, inside near the door. Floating text above it shows "Locked: 36 s" as it counts down.
7. **Slots:** units stand on white and grey plinths in rows along both sides of the runner. Each slot has its own small green **Collect pad** in front, with floating "Collect $X" text. Stepping on it banks that slot's money.
8. **Rebirth:** a pedestal or console with a floating "REBIRTH" label, inside the base.
9. **More floors later:** stairs inside the base lead to upper floors with more slots (seen late game), and bases can wear themed skins (a honeycomb one was seen).
10. **Nameplate stack on every unit** (carpet and slot): the mutation word in its colour, the name, the rarity word in its tier colour, $/s in green, and the price in yellow. Owned units also show "Collect $X".
11. **HUD:** cash bottom-left; a player list with rebirths and steals top-right; stacked event countdowns on the right.
12. **Clone tutorials** pool every device in neat rows off the playable map and teleport them in. That matches our pooled approach.

## What we copy (structure) vs keep our own (look)
We copy the readable structure: a central lane, bases on both sides, per-base lanes, a hub at the spawn end, the collect zone inside the door, per-slot collect pads, a lock pad with a countdown, a rebirth pedestal, nameplates, and a second floor via stairs.
Our own look is MONSTER LAB:
- The carpet is a **glowing green slime conveyor** with hazard-stripe edges.
- Bases are **lab bunkers**: concrete with steel trim, round porthole windows, and a numbered lab sign.
- The door is a **cyan containment laser grid**.
- Slots are **specimen plinths** with a glass ring.
- The hub's centrepiece is **The Machine** (the jar dispenser), plus a stall market and a wheel.
No STB names, logos or art.

## Spec (cm, ground z = 1152, belt along +X)
- Player is about 190 tall. Run is about 450 to 600 cm/s, so a 6000 cm carpet takes about 12 s to walk. That matches STB pacing.
- **Carpet:** x 0 to 6400, width 800, centred on y = 0. Slight raise (+10). Hazard edge strips are 40 wide each.
- **Hub** (x −2600 to −200): The Machine (about 1000×1000, 900 tall) sits at x −700, facing +X down the carpet. The stall market and wheel are at y ±1400. The event pad and countdown sign sit beside the carpet entrance, and the Index stand is opposite. The player spawn plaza is behind The Machine.
- **Labs:** 4 per side, centred at x = 900, 2500, 4100, 5700 (1600 pitch).
  - Footprint is 1400 wide (x) by 1600 deep (y). The front face sits at |y| = 1100, so there are 700 of grass between the carpet edge (|y| = 400) and the lab.
  - A lab lane 300 wide runs from the carpet to the door.
  - Door opening: 400 wide × 350 tall, centred on the front face.
  - Floor 1: the collect zone (600×300 green decal) just inside the door; the lock pad (r 90) at the left of the entrance; the rebirth console at the back centre; the runner down the middle.
  - Slots: 8 plinths (2 rows of 4, 300 apart), with the collect pad 120 in front of each toward the runner.
  - Floor 2 (unlocked at rebirth 1): stairs at the back-right, with 8 more slots. It's built in stage 3; the shell is designed with height for it (ceiling at 450, roof at 900).
  - Owner sign above the door. A floating "YOUR LAB" marker comes from the HUD/Verse.
- **Boundary:** a low lab fence ring plus props (barrels, pipes, tanks, trees) out to about ±3200 in y. Lighting is a cool sky with a warm sun; the green carpet glow reads from far away.

## Build method (why the last pass wasn't good enough)
The last pass placed devices only, so there were walls made of barrier fields and nothing a player would read as a building. The new rules:
1. Real geometry from Fortnite's own building and prop assets, chosen by measuring their bounds (not guessing).
2. Every piece is placed by its **measured bounding box**: bottom on the ground (or snapped onto the piece below), edges flush. No floating pieces and no gaps.
3. One script and one data table, idempotent. It deletes its own `ML_*` actors first, so running it twice can never duplicate anything.
4. Verify with off-screen renders from fixed cameras (top, lab front, lab interior, hub, carpet). It also runs an automated check for things that float or overlap.
