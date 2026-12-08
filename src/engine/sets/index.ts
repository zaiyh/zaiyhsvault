// Set library: a set builds static scenery into a scene from a params object (defaults merged with per-shot overrides).
import type * as THREE from "three";
import plazaDefaults from "../../../params/plaza_defaults.json";
import { Registry } from "../core/registry";
import { buildTabletPlaza, type TabletPlazaParams } from "./tabletPlaza";
import aerialDefaults from "../../../params/aerial_defaults.json";
import { buildAerialKingdoms, type AerialParams } from "./aerialKingdoms";
import { buildTownStreet, FIRE_STREET, WATER_STREET, type TownStreetParams } from "./townStreet";
import { vfx, type Vfx } from "../vfx";
import { buildCourtyard, FIRE_COURTYARD, WATER_COURTYARD, type CourtyardParams } from "./courtyard";
import { buildVolcano, VOLCANO_DEFAULTS, type VolcanoParams } from "./volcano";
import { buildKitchen, KITCHEN_DEFAULTS, type KitchenParams } from "./kitchen";
import { fairSquare, type FairSquareParams } from "./fairSquare";
import { buildOldTown, type OldTownParams } from "./oldTown";
import { buildNightField, NIGHT_FIELD_DEFAULTS, type NightFieldParams } from "./nightField";

/** a set may return effects it placed itself (e.g. flames on its fire bowls); the shot updates them every frame */
export type SetBuilder = (scene: THREE.Scene, params: Record<string, unknown>, seed: number) => void | Vfx[];
export const sets = new Registry<SetBuilder>("set");

sets.add("tabletPlaza", (scene, p) => buildTabletPlaza(scene, { ...(plazaDefaults as unknown as TabletPlazaParams), ...p }));
sets.add("nightField", (scene, p) => {
  const q = p as Partial<NightFieldParams>;
  buildNightField(scene, { ground: { ...NIGHT_FIELD_DEFAULTS.ground, ...q.ground }, houses: { ...NIGHT_FIELD_DEFAULTS.houses, ...q.houses }, canal: q.canal });
});
sets.add("aerialKingdoms", (scene, p) => buildAerialKingdoms(scene, { ...(aerialDefaults as unknown as AerialParams), ...p }));

const street = (base: TownStreetParams): SetBuilder => (scene, p, seed) => {
  const q = p as Partial<TownStreetParams> & { flames?: boolean };
  const params: TownStreetParams = {
    seed: q.seed ?? base.seed, ground: { ...base.ground, ...q.ground }, houses: { ...base.houses, ...q.houses },
    kerb: q.kerb === null ? null : base.kerb ? { ...base.kerb, ...q.kerb } : q.kerb ?? null,
    bowls: q.bowls === null ? null : base.bowls ? { ...base.bowls, ...q.bowls } : q.bowls ?? null,
  };
  const { bowlSpots } = buildTownStreet(scene, params);
  if (q.flames === false) return;
  return bowlSpots.map((pos, i) => {
    const f = vfx.get("flame")({ pos, size: 1.5 * (params.bowls?.scale ?? 1), light: i < 3 ? 9 : 0 }, seed + i * 17); // only the nearest bowls carry a light
    scene.add(f.object);
    return f;
  });
};
sets.add("fireStreet", street(FIRE_STREET));
sets.add("waterStreet", street(WATER_STREET));
sets.add("kitchen", (scene, p) => {
  const q = p as Partial<KitchenParams>;
  buildKitchen(scene, { ...KITCHEN_DEFAULTS, ...q, window: { ...KITCHEN_DEFAULTS.window, ...q.window }, floorStone: { ...KITCHEN_DEFAULTS.floorStone, ...q.floorStone }, table: q.table === null ? null : { ...KITCHEN_DEFAULTS.table!, ...q.table } });
});
sets.add("fireCourtyard", (scene, p, seed) => buildCourtyard(scene, { ...FIRE_COURTYARD, ...(p as Partial<CourtyardParams>) }, seed));
sets.add("waterCourtyard", (scene, p, seed) => buildCourtyard(scene, { ...WATER_COURTYARD, ...(p as Partial<CourtyardParams>) }, seed));
sets.add("volcano", (scene, p, seed) => {
  const q = p as Partial<VolcanoParams>;
  return buildVolcano(scene, { ...VOLCANO_DEFAULTS, ...q, houses: q.houses === null ? null : { ...VOLCANO_DEFAULTS.houses!, ...q.houses } }, seed);
});
sets.add("fairSquare", (scene, p) => fairSquare(scene, p as Partial<FairSquareParams>)); // fixed seed: the same square in every shot

// Background pack 2026-12-03 (new projects only): classroom, bedroom, livingRoom, library, forestPath, beach, cityStreet, park.
import { MODERN_SETS, type ModernParams } from "./modern";
for (const [name, build] of Object.entries(MODERN_SETS)) sets.add(name, (scene, p, seed) => build(scene, { seed, ...(p as ModernParams) }));

// added 2026-12-04 (shadows): a densely dressed small-town street (see oldTown.ts); setParams { night, porch, wet, hill, church }
sets.add("oldTown", (scene, p, seed) => buildOldTown(scene, { seed: 31, ...(p as OldTownParams) }));

// added 2026-12-05 (sheriff): a Wild West main street (see westTown.ts); setParams { night, nearRow, mesas, trough, clouds }
import { buildWestTown, type WestTownParams } from "./westTown";
sets.add("westTown", (scene, p) => buildWestTown(scene, { seed: 41, ...(p as WestTownParams) }));

// added 2026-12-05 (pirate): a three-masted ship on an open, moving sea (see pirateShip.ts); setParams { hero, ships, sails, wheel, sea, flag, flagArt, splashes }
import { buildPirateShip, type PirateShipParams } from "./pirateShip";
sets.add("pirateShip", (scene, p) => buildPirateShip(scene, { seed: 61, ...(p as PirateShipParams) }));

// added 2026-12-07 (gnomes): a curving lane of cottage gardens with a gnome in each, and the summer fair on a village green
// (see gnomeTown.ts); gardenLane setParams { gnomes, noGnome, night }, summerFair setParams { tomatoes }
import { buildGardenLane, buildSummerFair, type GardenLaneParams, type SummerFairParams } from "./gnomeTown";
sets.add("gardenLane", (scene, p) => buildGardenLane(scene, p as GardenLaneParams));
sets.add("summerFair", (scene, p) => buildSummerFair(scene, p as SummerFairParams));

// added 2026-12-05 (knights): a medieval jousting field (see tournament.ts); setParams { pen, snacks, flowers, mudSplash }
import { buildTournament, type TournamentParams } from "./tournament";
sets.add("tournament", (scene, p) => buildTournament(scene, { seed: 71, ...(p as TournamentParams) }));

// added 2026-12-08 (sunrise): Choir Hill, the rooftops and the hill-town lane (see sunriseTown.ts); pair with the "sun"
// effect (vfx/sun.ts) and the PREDAWN / DAWN_PINK / SUNRISE_GOLD looks.
//   choirHill setParams { night, risers, crowd }, rooftops { hatch: closed | open | locked, night, frost }, hillLane { night, frost, bottles }
import { buildChoirHill, buildRooftops, buildHillLane, type ChoirHillParams, type RooftopsParams, type HillLaneParams } from "./sunriseTown";
sets.add("choirHill", (scene, p) => buildChoirHill(scene, p as ChoirHillParams));
sets.add("rooftops", (scene, p) => buildRooftops(scene, p as RooftopsParams));
sets.add("hillLane", (scene, p) => buildHillLane(scene, p as HillLaneParams));
