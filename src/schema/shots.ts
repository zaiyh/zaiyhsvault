// Data contract for a video's shots (shots.json). An agent authors this file; it never edits engine code.
// Frames inside a shot are local (0 = the shot's first frame). Camera keys may start before 0 so that a whip-in is
// already moving on the first frame.
import { z } from "zod";
import { castFile } from "./cast";

const v3 = z.tuple([z.number(), z.number(), z.number()]);
const camKey = z.object({ f: z.number(), pos: v3, target: v3, ease: z.string().optional() }).strict();
const shake = z.object({
  f0: z.number(), f1: z.number(), ampDeg: z.tuple([z.number(), z.number()]),
  mode: z.enum(["alt", "random"]).optional(), decay: z.number().optional(), bursts: z.number().optional(),
}).strict();

const nk = z.union([z.number(), z.array(z.object({ f: z.number(), v: z.number() }).strict())]).optional();
export const actorSpec = z.object({
  /** key in the cast file */
  character: z.string(),
  pos: z.tuple([z.number(), z.number()]), // x, z on the ground
  yaw: z.number().optional(), // degrees; 0 faces +Z
  /** clips layered in start order: a later clip overrides the channels it animates */
  clips: z.array(z.object({ clip: z.string(), at: z.number() }).strict()).optional(),
  /** face decal swaps: the expression shown from local frame f on */
  faces: z.array(z.object({ f: z.number(), v: z.string() }).strict()).optional(),
  /** travel across the ground: positions at local frames (linear in between). Walk and run clips step in time with the distance covered */
  path: z.array(z.object({ f: z.number(), pos: z.tuple([z.number(), z.number()]) }).strict()).optional(),
  /** local frame ranges in which this character is speaking: the mouth moves */
  talk: z.array(z.tuple([z.number(), z.number()])).optional(),
  /** where the eyes look, as an offset of the pupils (x: + = to the viewer's right, y: + = down; about -0.05..0.05) */
  look: z.tuple([z.number(), z.number()]).optional(),
  /** false = never blink (default: blinks every 2.5 to 4 seconds) */
  blink: z.boolean().optional(),
  /** face animations (added 2026-12-03): overlays tears | stream | sweat | blush | gloom | vein | sparkles, and
   *  eyeRoll | glance | lookAround | shiver | wink | chatter | sleepy; from local frame f (default 0) to `to` (default: the end) */
  faceFx: z.array(z.object({ type: z.enum(["tears", "stream", "sweat", "blush", "gloom", "vein", "sparkles", "eyeRoll", "glance", "lookAround", "shiver", "wink", "chatter", "sleepy"]), f: z.number().optional(), to: z.number().optional() }).strict()).optional(),
  /** how the mouth moves while talking: normal (default) | shout | whisper | smile | nervous */
  talkStyle: z.enum(["normal", "shout", "whisper", "smile", "nervous"]).optional(),
  contactShadow: z.number().min(0).max(1).optional(),
  /** false = this actor casts no shadow at all (and has no contact blob): the dog that lost its shadow. Added 2026-12-04 */
  castShadow: z.boolean().optional(),
  /** mirrors ("mirror"): false = this actor does not show in mirrors; mirrorOnly = seen only in mirrors (a reflection) */
  inMirror: z.boolean().optional(),
  mirrorOnly: z.boolean().optional(),
  /** riding a bicycle (added 2026-12-03, video 4): any bike kind from props/objects.ts (bike, bmx, cruiser). The rider sits on
   *  the saddle with hands on the bars; the bike travels and turns with the actor's path and its wheels roll. Pedalling
   *  follows the distance covered (pedal: false = coasting). lean: how far the rider leans over the bars (degrees, default 22) */
  ride: z.object({ kind: z.string(), color: z.string().optional(), pedal: z.boolean().optional(), lean: z.number().optional() }).strict().optional(),
  /** driving a toy car (added 2026-12-03, video 5): kind kidCar | kidRacer | kidTruck from props/objects.ts. The driver sits in
   *  the seat with both hands on the steering wheel; the car travels and turns with the actor's path and its wheels roll.
   *  scale: the car's size against the driver (1 = fits, 0.45 = a shoebox car; keys [{ f, v }] make it grow on screen).
   *  len stretches it (9 normal, 20 bus-long). legs: hip angle in degrees (90 = straight ahead, 150 = knees up by the ears).
   *  cargo: things piled on it [{ kind, on: "trunk" | "hood", pos: [x, y, z], yaw, tilt, roll, scale, color }] */
  drive: z.object({ kind: z.string(), color: z.string().optional(), color2: z.string().optional(), len: z.number().optional(), lights: z.boolean().optional(),
    scale: z.union([z.number(), z.array(z.object({ f: z.number(), v: z.number() }).strict())]).optional(), legs: z.number().optional(),
    cargo: z.array(z.record(z.string(), z.any())).optional(), bounce: z.number().optional() }).strict().optional(),
  /** fluid motion (added 2026-12-03, video 5): frames of pose smoothing (default 3, 0 = snap) and idle breathing/sway (default on) */
  smooth: z.number().int().min(0).max(8).optional(),
  idle: z.boolean().optional(),
  /** item carried in the right hand */
  prop: z.enum(["spear", "lantern", "umbrella", "item"]).optional(),
  /** with prop "item" (added 2026-12-03): any object kind from props/objects.ts held upright in the right hand (food mostly) */
  item: z.object({ kind: z.string(), scale: z.number().optional(), color: z.string().optional(), color2: z.string().optional() }).strict().optional(),
  propColor: z.string().optional(),
  /** with prop "lantern": which flame it carries, and for a smoke lantern how much smoke (0..1, or keys [{ f, v }]:
   *  0.3 = the thin trail that follows its owner, 1 = opened all the way). It hangs from the right hand and stays upright */
  lantern: z.object({
    flame: z.enum(["red", "blue", "gold", "smoke", "none"]),
    smoke: z.union([z.number(), z.array(z.object({ f: z.number(), v: z.number() }).strict())]).optional(),
    light: z.number().optional(),
  }).strict().optional(),
  /** with prop "umbrella" (added 2026-12-03): canopy radius in studs (0.45 = teacup, 2.2 = normal, 4 = circus tent),
   *  panel colours, shaft length, how open it is and how far it is blown inside out (numbers or keys [{ f, v }]),
   *  and a lean in degrees (wind pushes it over; keys allowed). It is held in the right hand and stays upright */
  umbrella: z.object({
    size: z.number().min(0.2).max(6),
    color: z.string(), color2: z.string().optional(), trim: z.string().optional(),
    shaft: z.number().optional(),
    open: z.union([z.number(), z.array(z.object({ f: z.number(), v: z.number() }).strict())]).optional(),
    flip: z.union([z.number(), z.array(z.object({ f: z.number(), v: z.number() }).strict())]).optional(),
    lean: z.union([z.number(), z.array(z.object({ f: z.number(), v: z.number() }).strict())]).optional(),
  }).strict().optional(),
  /** a living shadow (added 2026-12-04, "shadows"): drawn as a flat, unlit silhouette of this character with two pale
   *  eyes that act out the expression (wide = scared, arcs = happy...). flat: lie on the ground like a cast shadow,
   *  along flatDir (degrees, default: behind the actor), stretch = length multiplier (default 1.6) */
  silhouette: z.object({
    color: z.string().optional(), opacity: z.number().min(0).max(1).optional(), eyes: z.boolean().optional(), eyeColor: z.string().optional(),
    flat: z.boolean().optional(), flatDir: z.number().optional(), stretch: z.number().positive().optional(),
    /** a black eye (bruise ring, eye half shut) on the character's left or right eye */
    blackEye: z.enum(["L", "R"]).optional(),
  }).strict().optional(),
  /** stay attached to another actor (added 2026-12-04): its position `lag` frames ago plus `offset` [right, forward] in
   *  that actor's frame, facing the way it faces unless yaw is given. mimic: copy its gestures too (a shadow copying its
   *  owner), with this actor's own clips layered on top. Ignored while this actor has a path */
  follow: z.object({ actor: z.number().int().min(0), offset: z.tuple([z.number(), z.number()]).optional(), lag: z.number().optional(), mimic: z.boolean().optional(),
    /** a reflection: mirrored across the plane x = at or z = at (offset then added in world x, z); lag < 0 = ahead of its owner */
    mirror: z.object({ axis: z.enum(["x", "z"]), at: z.number() }).strict().optional() }).strict().optional(),
  /** riding a horse (added 2026-12-05, "knights"): sit in the saddle of the horse actor with this index and go where it
   *  goes, facing the way it faces; the rider bobs with its gait. seat: forward offset of the hips from the horse's middle
   *  (studs at size 1, default -0.3, behind the withers); legs: hip angle forward (default 22); spread: legs out over the horse's sides (degrees, default 32). lift adds on top. */
  mount: z.object({ actor: z.number().int().min(0), seat: z.number().optional(), legs: z.number().optional(), spread: z.number().optional() }).strict().optional(),
  /** height of the feet above the ground in studs (keys, linear between them): flying, dangling, falling. Added 2026-12-03 */
  lift: z.array(z.object({ f: z.number(), y: z.number() }).strict()).optional(),
  /** size of the whole character (keys allowed): 1 = normal, 2.4 = a shadow twelve feet tall. Added 2026-12-04 */
  scale: z.union([z.number().positive(), z.array(z.object({ f: z.number(), v: z.number().positive() }).strict())]).optional(),
  /** tip the whole body forward (+) or back (-) at the feet, in degrees (keys allowed), on top of a clip's bodyPitch
   *  (clips pushUp, lieBack and proneLie set it themselves). Added 2026-12-04 */
  pitch: z.union([z.number(), z.array(z.object({ f: z.number(), v: z.number() }).strict())]).optional(),
  /** roll around the character's own facing axis in degrees, pivoting at the feet (180 = upside down: add lift). Keys allowed */
  roll: z.union([z.number(), z.array(z.object({ f: z.number(), v: z.number() }).strict())]).optional(),
  /** skin turning blue (added 2026-12-08, liars-blue), each part 0..1 (keys allowed): nose = a patch on the nose, ears = patches
   *  on both sides of the head, face = the whole head, arms = the skin of arms, hands and legs. color = the blue (#4a7ae0) */
  blue: z.object({ nose: nk, ears: nk, face: nk, arms: nk, color: z.string().optional() }).strict().optional(),
}).strict();

export const shotSpec = z.object({
  id: z.string(),
  frames: z.number().int().positive(),
  set: z.string(),
  setParams: z.record(z.unknown()).optional(),
  look: z.string(),
  actors: z.array(actorSpec),
  camera: z.object({ fov: z.number().min(10).max(100).optional(), keys: z.array(camKey).min(1), shake: z.array(shake).optional(), roll: z.number().optional(),
    /** slow, smooth hand-held drift (degrees of sway, speed 1 = a gentle breath; 0.3 to 0.8 deg reads as filmed by hand) */
    sway: z.object({ ampDeg: z.number(), period: z.number().optional(), phase: z.number().optional() }).strict().optional(),
    handheld: z.object({ ampDeg: z.number(), speed: z.number().optional() }).strict().optional() }).strict(),
  /** practical lights placed in the set: lamps, candles, windows, rim lights. Moody looks rely on them for contrast */
  lights: z.array(z.object({
    /** point = bulb / candle / lantern glow; spot = a cone (window shaft, ceiling lamp, stage light); rim = a light from
     *  behind the subjects that outlines them against a dark background (direction it comes FROM, no shadow) */
    kind: z.enum(["point", "spot", "rim"]),
    pos: v3.optional(), target: v3.optional(), from: v3.optional(),
    color: z.string().optional(), intensity: z.number().optional(),
    /** point/spot reach in studs (0 = infinite) */
    distance: z.number().optional(),
    /** spot cone half-angle in degrees, softness 0..1 */
    angle: z.number().optional(), penumbra: z.number().optional(),
    shadow: z.boolean().optional(),
    /** 0..1: candle/fire flicker of the intensity */
    flicker: z.number().optional(),
    /** spot only: a projected pattern - "blinds" (venetian-blind stripes), "window" (four panes), "leaves" (dappled) */
    gobo: z.enum(["blinds", "window", "leaves"]).optional(),
  }).strict()).optional(),
  /** cinematic finish for this shot (all optional; merged over the look's post settings) */
  cine: z.object({
    /** depth of field: keep `target` sharp (a point, or the index of an actor whose head is used) and blur the rest */
    dof: z.object({ target: z.union([v3, z.number().int()]), aperture: z.number().optional(), maxblur: z.number().optional(),
      /** rack focus (added 2026-12-03, video 5): from local frame f the focus pulls to another target over 8 frames */
      pulls: z.array(z.object({ f: z.number(), target: z.union([v3, z.number().int()]) }).strict()).optional() }).strict().optional(),
    vignette: z.number().optional(), grain: z.number().optional(),
    mask: z.enum(["binoculars", "scope", "peephole", "none"]).optional(),
    contrast: z.number().optional(), saturation: z.number().optional(), exposure: z.number().optional(),
    bloom: z.number().optional(),
  }).strict().optional(),
  /** where the sun's shadow box sits and how wide it is (studs). Default: around the first actor, 14 studs */
  shadow: z.object({ focus: v3, extent: z.number().positive() }).strict().optional(),
  /** effects: { type: "embers" | "flame" | "fireballs" | "rain" | "steam" | "water", ...parameters } */
  vfx: z.array(z.object({ type: z.string() }).passthrough()).optional(),
  crowds: z.array(z.object({
    palette: z.enum(["fire", "water", "town", "west", "medieval", "gnome"]), /** member size (gnomes 0.45) */ scale: z.number().positive().optional(), count: z.number().int().min(1).max(2000), area: z.tuple([z.number(), z.number(), z.number(), z.number()]),
    facing: z.number().optional(), cheer: z.number().min(0).max(1).optional(), spears: z.number().min(0).max(1).optional(), seed: z.number().optional(),
    mood: z.string().optional(), walk: z.number().min(0).max(1).optional(), walkDir: z.number().optional(), bothWays: z.boolean().optional(), speed: z.number().optional(), run: z.boolean().optional(),
    /** raise the whole crowd (studs): 0.6 stands them on the westTown boardwalks */ lift: z.number().optional(),
  }).strict()).optional(),
  /** per-shot overrides of the look preset (merged per top-level key: sky, fog, lights, post) */
  lookOverrides: z.record(z.unknown()).optional(),
  /** "auto" (default) blurs frames where the camera turns or travels fast; "off"; or explicit local frame ranges */
  motionBlur: z.union([z.literal("auto"), z.literal("off"), z.array(z.tuple([z.number(), z.number()]))]).optional(),
  /** local frame shown on the shot's first frame (default 0). Storyboards use it to show one chosen frame per shot */
  startAt: z.number().optional(),
}).strict();

export const shotsFile = z.object({ fps: z.literal(30), width: z.number().int(), height: z.number().int(), shots: z.array(shotSpec).min(1),
  /** the characters of this video (same format as cast.json); optional */
  cast: castFile.optional() }).strict();
export type ShotSpec = z.infer<typeof shotSpec>;
export type ShotsFile = z.infer<typeof shotsFile>;
