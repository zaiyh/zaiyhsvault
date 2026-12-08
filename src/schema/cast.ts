// Data contract for characters (cast.json). Shared by the browser engine and the Node validator.
import { z } from "zod";

const hex = z.string().regex(/^#[0-9a-fA-F]{6}$/, "expected a #rrggbb colour");
export const HAIR_STYLES = ["sidePart", "bob", "long", "ponytail", "tufts", "bun", "curly", "spikyTop", "bald", "beanie", "rainHat",
  // added 2026-12-03: chunkier, more detailed styles built from many locks
  "swoop", "messy", "mohawk", "afro", "twinTails", "longWavy", "buzz", "slickBack", "braids", "cap", "capBack",
  // added 2026-12-03 (umbrella): two buns on top; a middle part with curtain bangs
  "spaceBuns", "curtains",
  // added 2026-12-03 (style pack 2): 13 more, for men and women
  "pixie", "wolfCut", "locs", "manBun", "quiff", "cornrows", "sideBraid", "halfUp", "bigCurls", "crownBraid", "flatTop", "sleekLong", "afroPuffs",
  // added 2026-12-04 (shadows): a felt hat with a brim bent down on one side (colour = the hat)
  "bentBrimHat",
  // added 2026-12-03 (video 5): short spiky top with long layers down the back; a high ponytail with a scrunchie and a swoop fringe
  "mullet", "highPony",
  // added 2026-12-08: flowing hair built from many smooth tapered locks (src/engine/avatar/flowStyles.ts), modelled on licensed marketplace hair
  "fluffyBoy", "animeMessy", "wolfLong", "summerWaves", "wavyBangs", "wispyBun", "curlyPigtails",
  // hats over flowing hair (2026-12-08): a baseball cap; a beanie with cat ears (`hat` colours them)
  "y2kCap", "catEarHat"] as const;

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
  // ---------------------------------------------------------------- outfit pack 2 (2026-12-03)
  /** satin bomber jacket: ribbed collar, cuffs and hem in `trim`, zip, sleeve pocket, round patch on the chest */
  z.object({ kind: z.literal("bomber"), color: hex, trim: hex.optional(), patch: hex.optional(), inner: hex.optional() }).strict(),
  /** denim trucker jacket: yoke seams, two buttoned flap pockets, copper stitching, a 3D fleece collar in `collar` */
  z.object({ kind: z.literal("denim"), color: hex, collar: hex.optional(), inner: hex.optional() }).strict(),
  /** a dress: fitted bodice with a sash, a long flared 3D skirt to the shins; pattern dots / flowers / gingham / plain */
  z.object({ kind: z.literal("dress"), color: hex, color2: hex.optional(), sash: hex.optional(), pattern: z.enum(["plain", "dots", "flowers", "gingham"]).optional() }).strict(),
  /** school blazer with piping, a crest on the breast pocket, shirt and striped tie */
  z.object({ kind: z.literal("blazer"), color: hex, shirt: hex, tie: hex, tie2: hex.optional(), crest: hex.optional(), trim: hex.optional() }).strict(),
  /** sports jersey: V-neck, side panels and a big number */
  z.object({ kind: z.literal("jersey"), color: hex, color2: hex, number: z.number().int().min(0).max(99).optional() }).strict(),
  /** long lab coat (3D tails to the knees), shirt underneath, pens in the pocket, ID badge */
  z.object({ kind: z.literal("labCoat"), color: hex, inner: hex, badge: hex.optional() }).strict(),
  /** adventurer's tunic: laced neck, wide belt with pouch, trimmed 3D skirt flaps over the hips */
  z.object({ kind: z.literal("tunic"), color: hex, trim: hex, belt: hex.optional() }).strict(),
  /** waistcoat over a shirt with a bow tie and a pocket-watch chain (sleeves = the shirt) */
  z.object({ kind: z.literal("waistcoat"), color: hex, shirt: hex, bow: hex, chain: hex.optional() }).strict(),
  /** track jacket: zip, high collar, two stripes down each sleeve */
  z.object({ kind: z.literal("tracksuit"), color: hex, stripe: hex }).strict(),
  /** double-breasted chef's coat with a 3D neckerchief */
  z.object({ kind: z.literal("chef"), color: hex, buttons: hex.optional(), scarf: hex.optional() }).strict(),
  // ---------------------------------------------------------------- added 2026-12-03 (video 4, bikes)
  /** knitted cardigan over a shirt: V-neck, button band, two patch pockets, 3D shawl collar, elbow patches in `patches` */
  z.object({ kind: z.literal("cardigan"), color: hex, inner: hex, buttons: hex.optional(), patches: hex.optional() }).strict(),
  /** cycling windbreaker: half zip, a bold chest band in `band`, reflective piping, a 3D stand-up collar */
  z.object({ kind: z.literal("windbreaker"), color: hex, band: hex, piping: hex.optional() }).strict(),
  // ---------------------------------------------------------------- added 2026-12-03 (video 5, cars)
  /** racing jacket: two racing stripes over the shoulders in `stripe`, contrast shoulder yoke in `color2`, an offset zip,
   *  a chequered-flag chest patch and a sponsor-style badge, sleeve stripes, a 3D ribbed band collar */
  z.object({ kind: z.literal("racerJacket"), color: hex, color2: hex, stripe: hex, badge: hex.optional() }).strict(),
  // ---------------------------------------------------------------- added 2026-12-05 ("pirate")
  /** 1700s frock coat worn open over a waistcoat (inner) and a lace jabot: braided edges in `trim`, two rows of brass
   *  buttons, big 3D turned-back cuffs (`cuffs`), lapels and tails to the knee with pocket flaps. Captains and officers */
  z.object({ kind: z.literal("frockCoat"), color: hex, trim: hex, inner: hex, buttons: hex.optional(), cuffs: hex.optional(),
    /** worn open on a bare chest: inner = the skin, no waistcoat or jabot */ bare: z.boolean().optional(),
    /** a big X-shaped scar across the bare chest */ scar: z.boolean().optional() }).strict(),
  /** a loose sailor's shirt with a laced V-neck and billowing folds; vest = an open vest over it; sash = a cloth sash
   *  tied at the left hip with hanging ends */
  z.object({ kind: z.literal("pirateShirt"), color: hex, vest: hex.optional(), sash: hex.optional() }).strict(),
  // ---------------------------------------------------------------- added 2026-12-05 ("final-circle")
  /** a skeleton bodysuit: ribcage, sternum, collarbones, spine and pelvis printed in `bone`, arm bones down the sleeves
   *  (pair with legs style "bones"); hood "up" = a hood of the suit over the head (covers the hair) */
  z.object({ kind: z.literal("skeleton"), color: hex, bone: hex, hood: z.enum(["up", "none"]).optional() }).strict(),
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
  beard: z.object({ style: z.enum(["full", "stubble", "moustache", "goatee",
    /** a garden gnome's beard (2026-12-07): hangs from the jaw to a point on the chest, mouth left clear for expressions */
    "gnome"]), color: hex }).strict().optional(),
  /** round glasses frames in 3D (in front of the drawn eyes) */
  glasses: hex.optional(),
  // added 2026-12-03 (outfit pack 2)
  /** a cape hanging from the shoulders to the knees, clasped at the neck; lining = inside colour */
  cape: z.object({ color: hex, lining: hex.optional(), clasp: hex.optional() }).strict().optional(),
  /** an apron over the front, tied at the waist, with a pocket */
  apron: hex.optional(),
  /** an ID card on a lanyard */
  lanyard: hex.optional(),
  /** a sweatband / hairband around the head */
  headband: hex.optional(),
  /** a wristwatch on the left wrist */
  watch: hex.optional(),
  // added 2026-12-03 (video 4, bikes)
  /** a cycling helmet over the hair: vented shell, a stripe down the middle, visor peak and chin strap */
  helmet: z.object({ color: hex, stripe: hex.optional(), visor: hex.optional() }).strict().optional(),
  /** a doctor's stethoscope round the neck (added 2026-12-03, video 5): tubing colour */
  stethoscope: hex.optional(),
  /** a ceremonial sash over the right shoulder with a gold rosette (added 2026-12-03, video 5) */
  sash: z.object({ color: hex, rosette: hex.optional() }).strict().optional(),
  // added 2026-12-05 ("sheriff")
  /** a cowboy hat over the hair: dented crown, brim curled up at the sides, a band */
  cowboyHat: z.object({ color: hex, band: hex.optional(), brim: z.number().min(0.8).max(1.6).optional() }).strict().optional(),
  /** a round bowler hat (banker, preacher) */
  bowler: hex.optional(),
  /** a prairie bonnet framing the face, tied under the chin with a ribbon */
  bonnet: z.object({ color: hex, ribbon: hex.optional() }).strict().optional(),
  /** a low gun belt with a holster on the right hip (both = one on each hip); gun = grip colour */
  holster: z.object({ color: hex, gun: hex.optional(), both: z.boolean().optional() }).strict().optional(),
  // added 2026-12-05 ("pirate")
  /** a three-cornered hat, point to the front: upturned walls, braid along the edges, an optional skull badge and feather */
  tricorn: z.object({ color: hex, trim: hex.optional(), skull: z.boolean().optional(), feather: hex.optional() }).strict().optional(),
  /** a wide-brimmed woven straw hat with a ribbon band */
  strawHat: z.object({ color: hex, band: hex.optional() }).strict().optional(),
  /** a navy officer's bicorne worn side to side: two half-moon flaps, gold edging and a cockade */
  bicorne: z.object({ color: hex, trim: hex.optional(), cockade: hex.optional() }).strict().optional(),
  /** a head scarf tied at the back with two hanging ends; dots = a polka-dot print */
  bandana: z.object({ color: hex, dots: hex.optional() }).strict().optional(),
  /** a patch over the left eye on a strap across the forehead */
  eyepatch: hex.optional(),
  /** swimming goggles worn over the eyes (see-through lenses, so the eyes still read) */
  swimGoggles: z.object({ color: hex, lens: hex.optional() }).strict().optional(),
  /** an inflatable flamingo swim ring round the hips, its neck and head rising at the front */
  floatRing: z.object({ color: hex, beak: hex.optional() }).strict().optional(),
  /** a parrot perched on the left shoulder */
  parrot: z.object({ color: hex, wing: hex.optional(), tail: hex.optional() }).strict().optional(),
  /** an iron hook in place of the left hand, with a leather cuff */
  hook: z.boolean().optional(),
  /** gold shoulder boards with a hanging fringe (navy officers) */
  epaulettes: hex.optional(),
  /** two sheathed swords through the belt at the left hip (sheath colour, hilt colour) */
  swords: z.object({ color: hex, hilt: hex.optional() }).strict().optional(),
  /** a wide cloth sash wound round the waist, knotted at the right hip with a long hanging end */
  waistSash: hex.optional(),
  // added 2026-12-05 ("knights")
  /** a suit of plate armour (knightGear.ts): breastplate and backplate, gorget, tassets, pauldrons, couters, vambraces and
   *  gauntlets, cuisses, poleyns and greaves. trim = brass edging. legs: false = no leg armour (the hero's bare legs).
   *  oversize: true = three sizes too big (huge pauldrons and gauntlets, the breastplate sagging to the thighs, dented).
   *  surcoat = a cloth tabard over it with a heraldic pattern in color2 */
  armour: z.object({ color: hex, trim: hex.optional(), legs: z.boolean().optional(), oversize: z.boolean().optional(),
    surcoat: z.object({ color: hex, color2: hex.optional(), pattern: z.enum(["plain", "quarters", "chevron", "cross", "bend", "pale"]).optional() }).strict().optional(),
  }).strict().optional(),
  /** a knight's helm over the whole head: open face with a hinged visor (open: raised; closed: down, with an eye slit and
   *  breathing holes), a comb on top and an optional plume. oversize: three sizes too big, sitting low and crooked */
  knightHelmet: z.object({ color: hex, visor: z.enum(["open", "closed", "none"]).optional(), plume: hex.optional(), plume2: hex.optional(),
    trim: hex.optional(), oversize: z.boolean().optional() }).strict().optional(),
  /** a herald's flat velvet cap with a feather (color = cap, feather) */
  heraldCap: z.object({ color: hex, feather: hex.optional() }).strict().optional(),
  /** a cone party hat on top of the hair (added 2026-12-06, "pig-pet"): stripe bands, a pompom, an elastic under the chin;
   *  tilt = sideways lean in radians (default 0.18) */
  bandHat: z.object({ color: hex, trim: hex.optional(), plume: hex.optional(), peak: hex.optional() }).strict().optional(),
  partyHat: z.object({ color: hex, stripe: hex.optional(), pompom: hex.optional(), tilt: z.number().min(-0.6).max(0.6).optional() }).strict().optional(),
  /** a tall felt garden-gnome hat (added 2026-12-07, "gnomes"): a cone pulled down to the brows with a rolled brim, its tip
   *  flopping forward by `flop` radians per upper segment (default 0.3); height 1 = about 1.9 studs. Wear with hair "bald" */
  /** a chorister's pleated ruff collar round the neck (added 2026-12-08, "sunrise"; wear with a plain "dress" as the robe) */
  ruff: hex.optional(),
  /** foam earplugs poking out of both ears (added 2026-12-08, "sunrise") */
  earplugs: hex.optional(),
  gnomeHat: z.object({ color: hex, brim: hex.optional(), flop: z.number().min(-0.2).max(0.8).optional(), height: z.number().min(0.6).max(1.6).optional() }).strict().optional(),
}).strict();

/** what makes one character's face look like theirs (added 2026-12-03, faces pack). All optional. */
const face = z.object({
  /** eyelashes on open and closed eyes */
  lashes: z.boolean().optional(),
  /** freckles across the nose and cheeks, in this colour */
  freckles: hex.optional(),
  /** coloured irises */
  iris: hex.optional(),
  /** resting eyebrows, shown when an expression has none of its own */
  brows: z.enum(["none", "soft", "thick", "bushy"]).optional(),
  /** nose drawing: curve (default), dot, button, none */
  nose: z.enum(["curve", "dot", "button", "none"]).optional(),
  /** a beauty mark under the right of the mouth */
  mole: z.boolean().optional(),
  /** false = no soft blush on the cheeks */
  blush: z.boolean().optional(),
  /** a painted skull face (added 2026-12-05, "final-circle"): dark eye sockets, a nose hole and a stitched jaw line in this colour */
  skull: hex.optional(),
  // face proportions (added 2026-12-06, "pig-pet": zaiyh, "everyone should not have the same exact face")
  /** eye size, 1 = default (0.75..1.3) */
  eyeSize: z.number().min(0.75).max(1.3).optional(),
  /** eyes further apart (+) or closer (-), in face widths (-0.06..0.06) */
  eyeGap: z.number().min(-0.06).max(0.06).optional(),
  /** eyes lower (+) or higher (-) (-0.05..0.05) */
  eyeY: z.number().min(-0.05).max(0.05).optional(),
  /** round (default), tall (oval upright) or wide (oval sideways) */
  eyeShape: z.enum(["round", "tall", "wide"]).optional(),
  /** a heavy upper lid on the resting open eyes (cool, tired or smug look); shock still opens them wide */
  lid: z.boolean().optional(),
  /** mouth width, 1 = default (0.7..1.4) */
  mouthWidth: z.number().min(0.7).max(1.4).optional(),
  /** mouth lower (+) or higher (-) (-0.04..0.04) */
  mouthY: z.number().min(-0.04).max(0.04).optional(),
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
  /** a five-point sheriff's star pinned on the left of the chest (added 2026-12-05, "sheriff") */
  star: hex.optional(),
  /** juice splattered over the chest, with drips (added 2026-12-05, "sheriff": Bart "shot" with grape juice) */
  splat: hex.optional(),
}).strict();

export const characterDef = z.object({
  skin: hex,
  /** tips: a second colour the locks fade into at their ends (flowing styles only, e.g. black with blue tips) */
  /** hat: the colour of the cap or beanie for y2kCap and catEarHat */
  hair: z.object({ style: z.enum(HAIR_STYLES), color: hex, tips: hex.optional(), hat: hex.optional() }).strict(),
  outfit: z.object({
    torso,
    sleeves: z.object({ color: hex, length: z.number().min(0).max(1).optional(), cuff: hex.optional() }).strict().optional(),
    legs: z.object({ color: hex, length: z.number().min(0).max(1).optional(), shoes: hex.optional(),
      /** "plain" (default), "jeans" (stitching, pockets, faded knees), "cargo" (3D side pockets), "skirt" (flared 3D skirt) */
      style: z.enum(["plain", "jeans", "cargo", "skirt", "track", "pleated", "check", "shorts", "bones"]).optional(),
      /** stripe colour for "track" legs; check colour for "check"; bone colour for "bones" (thigh and shin bones) */
      stripe: hex.optional(),
      /** knee socks (show between shorts/skirts and shoes) */
      socks: hex.optional(),
      /** "flat" (painted, default), "sneaker" (3D with a white sole and toe cap), "boot" (3D, chunky), "wellies" (glossy rain boots to mid-shin) */
      shoeStyle: z.enum(["flat", "sneaker", "boot", "wellies", "hightop", "sandal", "loafer", "clog"]).optional(),
      /** a fluffy fur band round the hem of shorts (added 2026-12-05, "pirate") */
      fur: hex.optional(),
      sole: hex.optional() }).strict(),
    /** fabric detail on every garment: weave grain, fold shading, seams. Default true */
    detail: z.boolean().optional(),
  }).strict(),
  gear: gear.optional(),
  jewelry: jewelry.optional(),
  face: face.optional(),
  /** 0..1: a shinier skin and outfit with some metal in it (added 2026-12-05, "final-circle": the gold player). Default 0 = matte */
  gloss: z.number().min(0).max(1).optional(),
}).strict();

/** a dog (added 2026-12-04, "shadows"): fur colour, a second colour for ears, chest, snout and paws, a collar, floppy or
 *  pricked ears, and a size (1 = a medium dog about 2.7 studs tall at the ears, beside a 5-stud person) */
export const dogDef = z.object({
  species: z.literal("dog"),
  fur: hex, fur2: hex.optional(), collar: hex.optional(),
  ears: z.enum(["flop", "perk"]).optional(),
  size: z.number().min(0.4).max(2.5).optional(),
}).strict();

/** a horse (added 2026-12-05, "sheriff"): coat, mane/tail colour, muzzle colour, a white blaze and socks, tack, size
 *  (1 = about 7.6 studs to the ears, beside a 5.3-stud person) */
export const horseDef = z.object({
  species: z.literal("horse"),
  coat: hex, mane: hex.optional(), muzzle: hex.optional(), blaze: hex.optional(), socks: hex.optional(),
  bridle: hex.optional(), saddle: z.object({ color: hex, blanket: hex.optional() }).strict().optional(),
  size: z.number().min(0.4).max(2).optional(),
  /** a tournament caparison (added 2026-12-05, "knights"): a cloth drape over the body to the knees with a heraldic
   *  pattern, a neck cover and a steel face plate (chanfron, in `chanfron`) */
  caparison: z.object({ color: hex, color2: hex.optional(), pattern: z.enum(["plain", "quarters", "chevron", "cross", "bend", "pale"]).optional(),
    chanfron: hex.optional() }).strict().optional(),
  /** a round tubby pony body (shorter legs, fatter barrel, a shaggy mane and fringe) */
  pony: z.boolean().optional(),
}).strict();

/** a pig (added 2026-12-05, "knights"): pink or spotted, a flat snout, floppy ears, a curly tail; mud = muddy legs and
 *  splashes in that colour; size 1 = about 2.4 studs tall, 3 long */
export const pigDef = z.object({
  species: z.literal("pig"),
  skin: hex, spots: hex.optional(), mud: hex.optional(),
  size: z.number().min(0.4).max(2.5).optional(),
}).strict();

/** a rooster (added 2026-12-08, "sunrise"): body feathers, neck/head hackles (default a lighter feathers), a dark glossy
 *  sickle tail, a red comb and wattles; size 1 = about 2.3 studs to the comb */
export const roosterDef = z.object({
  species: z.literal("rooster"),
  feathers: hex, neck: hex.optional(), tail: hex.optional(), comb: hex.optional(),
  size: z.number().min(0.4).max(2.5).optional(),
}).strict();

export const castFile = z.record(z.string().regex(/^[a-z][a-zA-Z0-9_]*$/), z.union([characterDef, dogDef, horseDef, pigDef, roosterDef]));
export type CharacterDef = z.infer<typeof characterDef>;
export type DogDef = z.infer<typeof dogDef>;
export type HorseDef = z.infer<typeof horseDef>;
export type PigDef = z.infer<typeof pigDef>;
export type RoosterDef = z.infer<typeof roosterDef>;
export type FigureDef = CharacterDef | DogDef | HorseDef | PigDef | RoosterDef;
export const isDog = (d: FigureDef): d is DogDef => (d as DogDef).species === "dog";
export const isHorse = (d: FigureDef): d is HorseDef => (d as HorseDef).species === "horse";
/** an animal (dog or horse): no clothes, hair or human face */
export const isPig = (d: FigureDef): d is PigDef => (d as PigDef).species === "pig";
export const isRooster = (d: FigureDef): d is RoosterDef => (d as RoosterDef).species === "rooster";
export const isAnimal = (d: FigureDef): d is DogDef | HorseDef | PigDef | RoosterDef => isDog(d) || isHorse(d) || isPig(d) || isRooster(d);
export type CastFile = z.infer<typeof castFile>;
