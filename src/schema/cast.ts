// Data contract for characters (cast.json). Shared by the browser engine and the Node validator.
import { z } from "zod";

const hex = z.string().regex(/^#[0-9a-fA-F]{6}$/, "expected a #rrggbb colour");
export const HAIR_STYLES = ["sidePart", "bob", "long", "ponytail", "tufts", "bun", "curly", "spikyTop", "bald", "beanie", "rainHat",
  // added 2026-12-03: chunkier, more detailed styles built from many locks
  "swoop", "messy", "mohawk", "afro", "twinTails", "longWavy", "buzz", "slickBack", "braids", "cap", "capBack",
  // added 2026-12-03 (umbrella): two buns on top; a middle part with curtain bangs
  "spaceBuns", "curtains"] as const;

const torso = z.discriminatedUnion("kind", [
  z.object({ kind: z.literal("plain"), color: hex }).strict(),
  z.object({ kind: z.literal("varsity"), color: hex, strip: hex, trim: hex.optional() }).strict(),
  z.object({ kind: z.literal("stripes"), color: hex, color2: hex, bands: z.number().int().min(2).max(12).optional() }).strict(),
  z.object({ kind: z.literal("plaid"), color: hex, color2: hex }).strict(),
  z.object({ kind: z.literal("coat"), color: hex, trim: hex }).strict(),
  // added 2026-12-03 (detailed clothing)
  /** hoodie: kangaroo pocket, drawstrings, ribbed hem; a 3D hood lies behind the neck (hood: "up" covers the hair) */
  z.object({ kind: z.literal("hoodie"), color: hex, strings: hex.optional(), zip: z.boolean().optional(), inner: hex.optional(), hood: z.enum(["down", "up", "none"]).optional() }).strict(),
  /** open zip jacket over a tee: 3D collar, zips, chest pocket; inner = the tee */
  z.object({ kind: z.literal("jacket"), color: hex, inner: hex, trim: hex.optional() }).strict(),
  /** suit jacket with lapels over a shirt and tie */
  z.object({ kind: z.literal("suit"), color: hex, shirt: hex, tie: hex }).strict(),
  /** knitted sweater: cable-knit columns, ribbed collar, hem and cuffs */
  z.object({ kind: z.literal("sweater"), color: hex, color2: hex.optional() }).strict(),
  /** t-shirt with a printed graphic */
  z.object({ kind: z.literal("tee"), color: hex, print: z.enum(["star", "heart", "bolt", "number", "planet", "wave", "none"]).optional(), printColor: hex.optional(), number: z.number().int().min(0).max(99).optional() }).strict(),
  /** denim overalls (bib and straps) over a tee */
  z.object({ kind: z.literal("overalls"), color: hex, denim: hex }).strict(),
  /** puffer / padded jacket: horizontal quilted bands, high collar */
  z.object({ kind: z.literal("puffer"), color: hex, trim: hex.optional() }).strict(),
  /** glossy raincoat (added 2026-12-03): toggle fastenings, big flap pockets, a wide collar and a hood lying behind the neck */
  z.object({ kind: z.literal("raincoat"), color: hex, trim: hex.optional(), toggles: hex.optional() }).strict(),
]);

/** 3D accessories worn on the body (added 2026-12-03). All optional. */
const gear = z.object({
  backpack: hex.optional(),
  /** bag on a strap across the chest, hanging at the left hip */
  satchel: hex.optional(),
  scarf: hex.optional(),
  /** headphones over the ears (on the head) */
  headphones: hex.optional(),
  /** goggles pushed up on the forehead */
  goggles: hex.optional(),
  /** a belt with a buckle at the waist */
  belt: hex.optional(),
  /** facial hair in 3D: full beard, stubble or a moustache */
  beard: z.object({ style: z.enum(["full", "stubble", "moustache", "goatee"]), color: hex }).strict().optional(),
  /** round glasses frames in 3D (in front of the drawn eyes) */
  glasses: hex.optional(),
}).strict();

/** jewelry (added for "kings-taster"): gold and gems that sit on the head and torso. All parts optional. */
const jewelry = z.object({
  /** a crown on top of the head: band colour and gem colour */
  crown: z.object({ color: hex, gem: hex.optional(), points: z.number().int().min(3).max(9).optional() }).strict().optional(),
  /** a chain hanging in a V on the chest with a pendant; heavy = a broad chain of office */
  necklace: z.object({ color: hex, pendant: hex.optional(), heavy: z.boolean().optional() }).strict().optional(),
  /** a medal on a ribbon (the narrator's reward) */
  medal: z.object({ color: hex, ribbon: hex }).strict().optional(),
  /** a gem pinned on the left of the chest */
  brooch: hex.optional(),
  /** small round earrings */
  earrings: hex.optional(),
  /** a band around a cap or hat (worn over the hair) */
  hatBand: z.object({ color: hex, gem: hex.optional() }).strict().optional(),
}).strict();

export const characterDef = z.object({
  skin: hex,
  hair: z.object({ style: z.enum(HAIR_STYLES), color: hex }).strict(),
  outfit: z.object({
    torso,
    sleeves: z.object({ color: hex, length: z.number().min(0).max(1).optional(), cuff: hex.optional() }).strict().optional(),
    legs: z.object({ color: hex, length: z.number().min(0).max(1).optional(), shoes: hex.optional(),
      /** "plain" (default), "jeans" (stitching, pockets, faded knees), "cargo" (3D side pockets), "skirt" (flared 3D skirt) */
      style: z.enum(["plain", "jeans", "cargo", "skirt"]).optional(),
      /** "flat" (painted, default), "sneaker" (3D with a white sole and toe cap), "boot" (3D, chunky), "wellies" (glossy rain boots to mid-shin) */
      shoeStyle: z.enum(["flat", "sneaker", "boot", "wellies"]).optional(),
      sole: hex.optional() }).strict(),
    /** fabric detail on every garment: weave grain, fold shading, seams. Default true */
    detail: z.boolean().optional(),
  }).strict(),
  gear: gear.optional(),
  jewelry: jewelry.optional(),
}).strict();

export const castFile = z.record(z.string().regex(/^[a-z][a-zA-Z0-9_]*$/), characterDef);
export type CharacterDef = z.infer<typeof characterDef>;
export type CastFile = z.infer<typeof castFile>;
