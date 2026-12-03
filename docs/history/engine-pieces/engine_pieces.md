# New engine pieces for "lanterns" (first versions, 2026-12-03)

All are frame-pure like the rest of the engine. Guesses are marked **guess**.

## Set `fairSquare` (src/engine/sets/fairSquare.ts)

Cobbled square with house rows on both sides (the town-street builder), a town wall at the back, and the gate tower
in the middle at `towerZ` -46, facing +Z. The subject stands near the origin. Tower: 14 wide, 30 to the belfry, belfry
7 tall, pyramid roof 11 tall (roof top at about y 49). Hook under the front eave at about (0, 36, -39.6).

| setParams | default | what it does |
|---|---|---|
| `fair` | true | stalls with striped awnings, pies, barrels, crates; 4 strings of red/blue/gold lanterns and bunting at z 18, 6, -8, -22 |
| `glow` | 0.6 | glow of the hanging lanterns (use about 2 at dusk) |
| `hum` | false | the roof trembles slightly (the summer hum) |
| `crackAt` | null | shot-local frame: the roof splits in two, swings open in 9 frames, tiles fall, the honeycomb shows |
| `roofOpen` | false | roof already open (every shot after the crack) |
| `hook` | "empty" | what hangs on the hook: "empty", "smoke", "red", "blue", "gold" (ending: "smoke") |
| `smokeAmount` | 0.4 | smoke from the hook lantern |
| `houses`, `ground` | | partial overrides of the town-street palettes |

Look `DAY_FAIR` (src/engine/looks/index.ts): blue sky with cumulus, haze 0.004, warm key, bloom 0.3, straight from the
lessons. **guess**: not calibrated against a reference frame. At dusk `DUSK_MAGENTA` with `glow: 2.2` works.

Crowd palette `town`: shirts in the three flame colours plus work clothes.

## Effect `bees` (vfx)

Blocky striped bees with flapping wings (opaque meshes, so they cannot white out like embers). Far bees are drawn at
least about 3 px so a distant swarm still reads as a dark cloud.

| param | default | meaning |
|---|---|---|
| `count` | 900 | up to 4000. 1500 reads as "thousands" |
| `size` | 0.28 | studs |
| `centre` | [0, 10, 0] | or keys `[{ f, v: [x, y, z] }]`: move it onto Otto to attack him |
| `radius` | [7, 4, 7] | cloud size; [3.5, 3, 3.5] on one person = buried in bees |
| `buzz` | 1 | number or keys `[{ f, v }]`: 1 calm, 2 to 2.5 angry |
| `from`, `emitAt`, `emitFrames` | none, 45 | pour out of a point one by one. The roof opening: `from: [0, 40, -42]` |
| `sleepAt`, `sleepFrom: [x, z]`, `sleepSpeed` | | from `sleepAt` bees slow down and drop asleep, in a wave from `sleepFrom` at `sleepSpeed` studs per frame (0 = all at once) |
| `sleepRadius` | none | only bees this close to `sleepFrom` sleep ("the bees around me were sleeping") |
| `asleep` | false | all bees already lie on the cobbles around `sleepFrom` within `sleepRadius` |

## Lanterns

Actor prop: `"prop": "lantern", "lantern": { "flame": "red" | "blue" | "gold" | "smoke" | "none", "smoke": 0.35 or keys, "light": 2.5 }`.
It hangs from the right hand, stays upright, swings a little, and moves in front of the arm when the arm is raised
(Otto's `armsUp`). A smoke lantern trails smoke from its vent wherever the actor walks (no `follow` needed).
Smoke amount: 0.3 to 0.4 = the sleepy trail that follows Chimney, 0.6 = thick, 1 = "opened all the way";
use keys for "Puff. Puff. Puff." e.g. `[{f:0,v:0.4},{f:10,v:1},{f:20,v:0.5},{f:30,v:1}]`.
**guess**: the trail uses the pose of the drawn frame, so a fast arm swing does not bend it.

Effect `lantern`: a lantern standing or hanging in the set, `{ type: "lantern", kind, pos, hang, light, scale, smoke }`.

Effect `smoke`: `{ type: "smoke", pos, amount, wind: [x, z] studs/s, rise, size, spread, life, every, ground }`.
`ground: true` rolls low across the cobbles (the finale): e.g. `{ pos: [0, 0, 6], wind: [0, -3.5], amount: 1, every: 2, life: 120 }`.

Flame effect: new `colors: "red" | "blue" | "gold"` and `halo` parameters; the default orange fire is unchanged.

## Not built yet
- Crowd members carrying lanterns (the "three hundred lanterns"): the strings over the square stand in for now.
- Guards' torches, buckets of water, the honey on Otto, the cat.
