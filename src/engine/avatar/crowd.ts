import { crowdHairGeometry } from "./flowStyles";
import { BODY_W } from "./body";
// Instanced crowds: hundreds of simplified avatars (two legs, torso, two arms, head with a drawn face, hair cap) in a
// few draw calls. Members stand, cheer, walk or run; walkers really travel across the ground and wrap around inside
// the crowd's rectangle. Every member has a face (grouped by skin and expression) and blinks.
// Everything is a function of (frame, seed).
import * as THREE from "three";
import { hash01, rng } from "../core/rng";
import { headGeometry } from "./build";
import { headTexture } from "./outfits";
import type { FaceFeatures } from "./faces";

export const PALETTES: Record<string, { shirts: string[]; legs: string[]; flag: string }> = {
  fire: { shirts: ["#b3262a", "#f2d31c", "#1c1a1a", "#7a1218", "#8e1622", "#efe9e2", "#c0502a"], legs: ["#2b2726", "#5a3a22", "#3a3d44", "#7a3d22"], flag: "#c8201c" },
  // the lantern town: shirts in the three flame colours (bakers red, fishers blue, guards gold) and plain work clothes
  town: { shirts: ["#b8322a", "#2f6fb8", "#e0a826", "#efe6d6", "#6a8a4a", "#8a5a3a", "#c8463a", "#3a86c8"], legs: ["#2b2726", "#4a3a2a", "#3a4a5a", "#6a5a48"], flag: "#e0a826" },
  // the Wild West town (sheriff): linen, denim, brick, olive and tan work clothes; most wear hats (see HATS below)
  west: { shirts: ["#c8b89a", "#8a3a2a", "#4a6a8a", "#e8dcc8", "#6a7a4a", "#a8783a", "#5a4a6a", "#b8584a", "#7a8a9a"], legs: ["#4a3a2a", "#3a3a42", "#6a5a48", "#2a2622", "#5a6a7a"], flag: "#b8282a" },
  // the tournament crowd (knights): dyed tunics and dresses in heraldic colours and undyed linen
  medieval: { shirts: ["#2a4aa8", "#b8202a", "#e0b030", "#2f8a5a", "#e8dcc0", "#7a2a9a", "#a8503a", "#6a7a3a", "#c8b89a", "#1c6a8a"], legs: ["#4a3a2a", "#3a3a42", "#6a5a48", "#5a2a2a", "#2a3a2a"], flag: "#2a4aa8" },
  water: { shirts: ["#35b890", "#178a86", "#7ad0e0", "#f2f2f2", "#6a3f9c", "#a8c9a8", "#2a6aa8"], legs: ["#2b2726", "#0a359c", "#577586", "#6c6768"], flag: "#1f7a70" },
  // garden gnomes (2026-12-07): glazed tunics; every member gets a pointed hat and a white beard and is bald (see GNOME below).
  // Kept clear of the named gnomes' exact pairs (red hat/blue tunic, blue hat/green tunic, orange hat/purple tunic).
  gnome: { shirts: ["#2a5ad8", "#3a9a4a", "#8a2a8a", "#d8a020", "#c8302a", "#2a8a8a", "#6a4ab8", "#5a8a2a"], legs: ["#3a8a3a", "#6a4a2a", "#2a2a5a", "#4a2a16", "#8a5a2a"], flag: "#d8261e" },
};
const SKINS = ["#e8c6a2", "#d7a07c", "#c98f66", "#8a5a3a", "#f0d2b4", "#4a2c22"];
/** gnome colours: rosy glazed skins, hats (red most often), beards */
const GNOME_SKINS = ["#f2c6a4", "#e8b48e", "#f0c09a", "#e8a888", "#f6d0b0"];
const GNOME_HATS = ["#d8261e", "#d8261e", "#c8201a", "#2a4ab8", "#3a8a3a", "#f28a1a", "#8a2a8a", "#e83a5a"];
const GNOME_BEARDS = ["#f6f4f0", "#f2efe8", "#e8e4dc", "#d8d4cc", "#f8f8f4"];
/** hat colours for the "west" crowd: felt browns, sand, black and cream */
const HATS = ["#7a5a3a", "#c8a878", "#2e2828", "#a8784a", "#5a4a3a", "#e8dcc0", "#8a6a4a"];
const HAIRS = ["#17120f", "#3a2418", "#7a3a22", "#c9a878", "#e3cf7a", "#c4201a", "#6a6e74"];
/** the faces a crowd wears, by mood */
export const MOODS: Record<string, string[]> = {
  // wider sets (2026-12-03, zaiyh: "most background characters have the same expressions at the same time"):
  // every member now picks its own faces from these, changes them on its own clock and looks its own way
  calm: ["happyArcs", "neutralTalk", "dotSmile", "blank", "bigHappy", "smug", "mouthSmall", "eyesClosedTalk", "deadpan", "grin", "catSmile", "thinking", "suspicious", "sleepy", "proud"],
  worried: ["worried", "blank", "nervous", "neutralTalk", "mouthSmall", "hollowShock", "deadpan", "awkward", "holdingTears", "suspicious", "surprised"],
  panic: ["scream", "worried", "hollowShock", "nervous", "blank", "grittedAngry", "mouthSmall", "shocked", "crying", "squeeze"],
  cheer: ["bigHappy", "laugh", "happyArcs", "dotSmile", "smug", "eyesClosedTalk", "grin", "starstruck", "wink", "proud", "catSmile"],
  stunned: ["blank", "hollowShock", "worried", "mouthSmall", "deadpan", "nervous", "shocked", "surprised", "dizzy"],
  // gnomes (2026-12-07): brows hide under the hat brim, so these carry the feeling on the mouth
  asleep: ["asleep", "sleepy", "eyesClosedTalk", "asleep"],
  angry: ["grittedAngry", "angryFrown", "fuming", "angryTalk", "squeeze", "determined", "mischief"],
  yawn: ["yawn", "sleepy", "asleep", "yawn", "eyesClosedTalk"],
  // sunrise (2026-12-08): the whole town singing at once, badly and loudly (open mouths)
  sing: ["eyesClosedTalk", "scream", "bigHappy", "squeeze", "laugh", "excited", "triumphant", "eyesClosedTalk", "scream"],
};

// ---- shirt detail. Patterns are drawn in light grey on near-white, so each member's instance colour tints them:
// one texture serves every shirt colour. Styles: tee, button shirt, stripes, plaid, waistcoat, belted tunic.
const SHIRT_STYLES = 6;
const shirtTex = new Map<string, THREE.Texture>();
const shirtCanvas = (key: string, draw: (g: CanvasRenderingContext2D, S: number) => void) => {
  let t = shirtTex.get(key);
  if (t) return t;
  const S = 256, c = document.createElement("canvas");
  c.width = c.height = S;
  const g = c.getContext("2d")!, r = rng(key.length * 97 + key.charCodeAt(0));
  g.fillStyle = "#eeeeee"; g.fillRect(0, 0, S, S);
  // woven cloth: faint speckle and thread lines so no shirt reads as flat paint
  for (let i = 0; i < 1400; i++) { const v = 200 + Math.floor(r() * 55); g.fillStyle = `rgba(${v},${v},${v},0.35)`; g.fillRect(r() * S, r() * S, 2, 2); }
  g.fillStyle = "rgba(0,0,0,0.04)"; for (let y = 0; y < S; y += 4) g.fillRect(0, y, S, 1);
  draw(g, S);
  t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  shirtTex.set(key, t);
  return t;
};
const shade = (a: number) => `rgba(0,0,0,${a})`, glint = (a: number) => `rgba(255,255,255,${a})`;
const hemLine = (g: CanvasRenderingContext2D, S: number) => { g.fillStyle = shade(0.22); g.fillRect(0, S * 0.93, S, S * 0.025); };
const stripesOn = (g: CanvasRenderingContext2D, S: number) => { g.fillStyle = shade(0.3); for (let i = 0; i < 6; i++) g.fillRect(0, (i / 6) * S + S * 0.04, S, S / 14); };
const plaidOn = (g: CanvasRenderingContext2D, S: number) => {
  g.fillStyle = shade(0.26); for (let i = 0; i < 4; i++) { g.fillRect((i / 4) * S + S * 0.06, 0, S / 9, S); g.fillRect(0, (i / 4) * S + S * 0.06, S, S / 9); }
  g.fillStyle = glint(0.35); for (let i = 0; i < 4; i++) { g.fillRect((i / 4) * S + S * 0.2, 0, S / 60, S); g.fillRect(0, (i / 4) * S + S * 0.2, S, S / 60); }
};
const buttons = (g: CanvasRenderingContext2D, S: number, x: number, ys: number[]) => {
  for (const y of ys) { g.fillStyle = shade(0.45); g.beginPath(); g.arc(x * S, y * S, S * 0.022, 0, Math.PI * 2); g.fill();
    g.fillStyle = glint(0.5); g.beginPath(); g.arc(x * S - 1, y * S - 1, S * 0.008, 0, Math.PI * 2); g.fill(); }
};
const collar = (g: CanvasRenderingContext2D, S: number) => { // two pointed collar flaps, lighter, with a shadow under them
  g.fillStyle = shade(0.25);
  for (const sx of [-1, 1]) { g.beginPath(); g.moveTo(0.5 * S, 0.16 * S); g.lineTo((0.5 + sx * 0.2) * S, 0); g.lineTo((0.5 + sx * 0.26) * S, 0.02 * S); g.lineTo((0.5 + sx * 0.12) * S, 0.2 * S); g.closePath(); g.fill(); }
  g.fillStyle = glint(0.75);
  for (const sx of [-1, 1]) { g.beginPath(); g.moveTo(0.5 * S, 0.14 * S); g.lineTo((0.5 + sx * 0.2) * S, 0); g.lineTo((0.5 + sx * 0.04) * S, 0); g.closePath(); g.fill(); }
};
const crewNeck = (g: CanvasRenderingContext2D, S: number) => {
  // a ribbed neck band hugging the top edge (a thin arc read as a smile, so this is a filled band)
  g.fillStyle = shade(0.3); g.beginPath(); g.ellipse(0.5 * S, 0, 0.2 * S, 0.075 * S, 0, 0, Math.PI); g.fill();
  g.fillStyle = shade(0.5); g.beginPath(); g.ellipse(0.5 * S, 0, 0.15 * S, 0.045 * S, 0, 0, Math.PI); g.fill();
};
const pocket = (g: CanvasRenderingContext2D, S: number, x: number, y: number) => {
  g.strokeStyle = shade(0.3); g.lineWidth = S * 0.012; g.strokeRect(x * S, y * S, 0.17 * S, 0.15 * S);
  g.fillStyle = shade(0.12); g.fillRect(x * S, y * S, 0.17 * S, 0.035 * S);
};
const shirtFront = (style: number) => shirtCanvas("front" + style, (g, S) => {
  if (style === 2) stripesOn(g, S);
  if (style === 3) plaidOn(g, S);
  if (style === 0) { crewNeck(g, S); g.fillStyle = shade(0.07); g.fillRect(0.3 * S, 0.35 * S, 0.06 * S, 0.5 * S); g.fillRect(0.66 * S, 0.4 * S, 0.05 * S, 0.45 * S); } // soft folds
  if (style === 1 || style === 3) { collar(g, S); g.fillStyle = shade(0.2); g.fillRect(0.49 * S, 0.16 * S, 0.02 * S, 0.84 * S); buttons(g, S, 0.535, [0.3, 0.48, 0.66, 0.84]); pocket(g, S, 0.18, 0.3); }
  if (style === 2) crewNeck(g, S);
  if (style === 4) { // waistcoat: darker front panels over the shirt, V opening, buttons, a watch-pocket
    collar(g, S);
    g.fillStyle = shade(0.42);
    for (const sx of [-1, 1]) { g.beginPath(); g.moveTo((0.5 + sx * 0.04) * S, 0.42 * S); g.lineTo((0.5 + sx * 0.3) * S, 0.0); g.lineTo((0.5 + sx * 0.5) * S, 0); g.lineTo((0.5 + sx * 0.5) * S, S); g.lineTo((0.5 + sx * 0.04) * S, S); g.closePath(); g.fill(); }
    buttons(g, S, 0.56, [0.52, 0.66, 0.8]); g.fillStyle = shade(0.3); g.fillRect(0.16 * S, 0.55 * S, 0.14 * S, 0.02 * S); g.fillRect(0.7 * S, 0.55 * S, 0.14 * S, 0.02 * S);
  }
  if (style === 5) { // belted tunic with a laced neck
    g.fillStyle = shade(0.3); g.beginPath(); g.moveTo(0.4 * S, 0); g.lineTo(0.5 * S, 0.28 * S); g.lineTo(0.6 * S, 0); g.closePath(); g.fill();
    g.strokeStyle = glint(0.7); g.lineWidth = S * 0.01; for (const y of [0.06, 0.13, 0.2]) { g.beginPath(); g.moveTo(0.44 * S, y * S); g.lineTo(0.56 * S, (y + 0.05) * S); g.moveTo(0.56 * S, y * S); g.lineTo(0.44 * S, (y + 0.05) * S); g.stroke(); }
    g.fillStyle = "rgba(40,28,20,0.85)"; g.fillRect(0, 0.62 * S, S, 0.1 * S);
    g.fillStyle = "rgba(200,170,90,0.95)"; g.fillRect(0.44 * S, 0.6 * S, 0.12 * S, 0.14 * S); g.fillStyle = "rgba(40,28,20,0.9)"; g.fillRect(0.47 * S, 0.63 * S, 0.06 * S, 0.08 * S);
  }
  hemLine(g, S);
});
const shirtSide = (style: number) => shirtCanvas("side" + style, (g, S) => {
  if (style === 2) stripesOn(g, S);
  if (style === 3) plaidOn(g, S);
  if (style === 5) { g.fillStyle = "rgba(40,28,20,0.85)"; g.fillRect(0, 0.62 * S, S, 0.1 * S); }
  if (style === 4) { g.fillStyle = shade(0.42); g.fillRect(0, 0, S, S); }
  g.fillStyle = shade(0.12); g.fillRect(0.48 * S, 0, 0.03 * S, S); // side seam
  hemLine(g, S);
});
const shirtTop = () => shirtCanvas("top", (g, S) => { g.fillStyle = shade(0.25); g.beginPath(); g.ellipse(0.5 * S, 0.5 * S, 0.22 * S, 0.3 * S, 0, 0, Math.PI * 2); g.fill(); });
/** sleeves: a darker cuff band and a seam line; the hand end (bottom face) stays plain */
const sleeveTex = () => shirtCanvas("sleeve", (g, S) => {
  g.fillStyle = shade(0.25); g.fillRect(0, 0.86 * S, S, 0.06 * S);
  g.fillStyle = shade(0.1); g.fillRect(0.48 * S, 0, 0.03 * S, 0.86 * S);
  g.fillStyle = glint(0.25); g.fillRect(0, 0.84 * S, S, 0.015 * S);
});

export type CrowdSpec = {
  palette: "fire" | "water" | "town" | "west" | "medieval" | "gnome";
  lift?: number;
  /** size of every member (1 = a person; gnomes 0.45). Footprints, speed and stride shrink with it */
  scale?: number;
  count: number;
  /** ground rectangle [x0, z0, x1, z1] */
  area: [number, number, number, number];
  /** degrees; 0 faces +Z */
  facing?: number;
  /** fraction that cheer (arms-up loop), and fraction carrying spears */
  cheer?: number;
  spears?: number;
  seed?: number;
  /** which faces the members wear (default calm; cheer > 0.4 defaults to cheer) */
  mood?: string;
  /** fraction that walk (0..1); they travel along walkDir (degrees, default = facing), half of them the other way if bothWays */
  walk?: number;
  walkDir?: number;
  bothWays?: boolean;
  /** studs per frame (walk 0.2, run 0.42) and running pose */
  speed?: number;
  run?: boolean;
};

export const buildCrowd = (spec: CrowdSpec) => {
  const n = spec.count, seed = spec.seed ?? 1, r = rng(seed), pal = PALETTES[spec.palette];
  const g = new THREE.Group();
  const m = (roughness = 0.85) => new THREE.MeshStandardMaterial({ roughness });
  const mk = (geo: THREE.BufferGeometry, count = n) => {
    const im = new THREE.InstancedMesh(geo, m(), count);
    im.castShadow = true; im.receiveShadow = true; im.frustumCulled = false;
    g.add(im);
    return im;
  };
  const leg = () => new THREE.BoxGeometry(0.975 * BODY_W, 2, BODY_W).translate(0, -1, 0); // pivot at the hip (skinnier bodies, BODY_W)
  const legL = mk(leg()), legR = mk(leg());
  // one torso mesh per shirt style (each with its own printed pattern); members are dealt into them below
  const torsos = Array.from({ length: SHIRT_STYLES }, (_, st) => {
    const front = new THREE.MeshStandardMaterial({ roughness: 0.85, map: shirtFront(st) }), side = new THREE.MeshStandardMaterial({ roughness: 0.85, map: shirtSide(st) });
    const top = new THREE.MeshStandardMaterial({ roughness: 0.85, map: shirtTop() });
    const im = new THREE.InstancedMesh(new THREE.BoxGeometry(2 * BODY_W, 2, BODY_W), [side, side, top, top, front, side], n);
    im.castShadow = true; im.receiveShadow = true; im.frustumCulled = false; im.count = 0;
    g.add(im);
    return im;
  });
  const armL = mk(new THREE.BoxGeometry(BODY_W, 2, BODY_W).translate(0.5 * BODY_W, -1, 0)), armR = mk(new THREE.BoxGeometry(BODY_W, 2, BODY_W).translate(-0.5 * BODY_W, -1, 0));
  { const sl = new THREE.MeshStandardMaterial({ roughness: 0.85, map: sleeveTex() }), plain = new THREE.MeshStandardMaterial({ roughness: 0.85 });
    for (const a of [armL, armR]) (a as THREE.Mesh).material = [sl, sl, plain, plain, sl, sl]; }
  // flowing hair (2026-12-08): a low-detail fluffy cut; vertex colours carry the shading, the instance colour tints it
  const hair = mk(crowdHairGeometry());
  (hair.material as THREE.MeshStandardMaterial).vertexColors = true; (hair.material as THREE.MeshStandardMaterial).roughness = 0.55;
  const [x0, z0, x1, z1] = spec.area, W = Math.max(0.01, x1 - x0), D = Math.max(0.01, z1 - z0);
  const faces = MOODS[spec.mood ?? ((spec.cheer ?? 0) > 0.4 ? "cheer" : "calm")] ?? MOODS.calm;
  const baseYaw = ((spec.facing ?? 0) * Math.PI) / 180, walkYaw = ((spec.walkDir ?? spec.facing ?? 0) * Math.PI) / 180;
  const SC = spec.scale ?? 1, gnome = spec.palette === "gnome", SKIN = gnome ? GNOME_SKINS : SKINS;
  const speed = (spec.speed ?? (spec.run ? 0.42 : 0.2)) * (spec.speed ? 1 : SC), stride = (spec.run ? 6.5 : 4.6) * SC;
  // Placement: nobody may overlap anybody else, arms included (a raised arm must not go through a neighbour's head).
  // Each member claims a footprint rectangle in its own frame: 4 studs wide (torso + both arms), 1.36 deep. A walker
  // claims its whole lane (it travels the length of the area and back), so one walker per lane; walkers that find no
  // free lane stand instead. Members that do not fit after many tries are left out (and a warning says how many).
  type Rect = { cx: number; cz: number; hx: number; hz: number; yaw: number };
  const axes = (q: Rect) => [[Math.cos(q.yaw), -Math.sin(q.yaw)], [Math.sin(q.yaw), Math.cos(q.yaw)]];
  const overlap = (a: Rect, b: Rect) => {
    const dx = b.cx - a.cx, dz = b.cz - a.cz, A = axes(a), B = axes(b);
    for (const [ux, uz] of [...A, ...B]) {
      const proj = (q: Rect, Q: number[][]) => q.hx * Math.abs(Q[0][0] * ux + Q[0][1] * uz) + q.hz * Math.abs(Q[1][0] * ux + Q[1][1] * uz);
      if (Math.abs(dx * ux + dz * uz) >= proj(a, A) + proj(b, B)) return false;
    }
    return true;
  };
  const taken: Rect[] = [];
  const fits = (q: Rect) => !taken.some((t) => overlap(q, t));
  const placed: any[] = [];
  let dropped = 0;
  for (let i = 0; i < n; i++) {
    let walking = r() < (spec.walk ?? 0);
    const back = !!spec.bothWays && r() < 0.5, travel = walkYaw + (back ? Math.PI : 0);
    const yaw = baseYaw + (r() - 0.5) * 0.5, cheerRoll = r(), spear = r() < (spec.spears ?? 0), phase = r() * 12, rate = 0.8 + r() * 0.45;
    const skin = Math.floor(r() * (gnome ? GNOME_SKINS : SKINS).length), face = Math.floor(r() * faces.length);
    let x = 0, z = 0, ok = false;
    const alongX = Math.abs(Math.sin(travel)) > Math.abs(Math.cos(travel));
    if (walking) {
      for (let t = 0; t < 40 && !ok; t++) {
        x = x0 + r() * W; z = z0 + r() * D;
        const lane: Rect = alongX ? { cx: x0 + W / 2, cz: z, hx: W / 2 + 1.2 * SC, hz: 2.05 * SC, yaw: 0 } : { cx: x, cz: z0 + D / 2, hx: 2.05 * SC, hz: D / 2 + 1.2 * SC, yaw: 0 };
        if (fits(lane)) { taken.push(lane); ok = true; }
      }
      if (!ok) walking = false;
    }
    if (!ok) {
      const hx = (spear ? 2.4 : 2.0) * SC;
      for (let t = 0; t < 80 && !ok; t++) {
        x = x0 + r() * W; z = z0 + r() * D;
        const q: Rect = { cx: x, cz: z, hx, hz: 0.68 * SC, yaw };
        if (fits(q)) { taken.push(q); ok = true; }
      }
    }
    if (!ok) { dropped++; continue; }
    placed.push({
      x, z, yaw, walking, travel, cheer: !walking && cheerRoll < (spec.cheer ?? 0.15), spear, phase, rate, i: placed.length,
      skin, face, slot: 0, style: Math.floor(hash01(i * 7 + 3, seed) * SHIRT_STYLES), tslot: 0,
    });
  }
  if (dropped) console.warn(`[crowd] ${dropped} of ${n} members did not fit in area [${spec.area.join(", ")}] without touching a neighbour; ${placed.length} placed. Use a bigger area or a smaller count.`);
  const who = placed as { x: number; z: number; yaw: number; walking: boolean; travel: number; cheer: boolean; spear: boolean; phase: number; rate: number; i: number; skin: number; face: number; slot: number; style: number; tslot: number }[];
  for (const im of [legL, legR, armL, armR, hair]) im.count = who.length;
  // hats for the west crowd: about 3 in 4 wear a cowboy hat (brim + squared crown); the rest show their hair
  const hatted = who.map((w) => spec.palette === "west" && hash01(w.i * 13 + 5, seed) < 0.75);
  const brimG = new THREE.CylinderGeometry(1.2, 1.24, 0.09, 20).scale(1, 1, 1.08), crownG = new THREE.CylinderGeometry(0.66, 0.98, 0.72, 4).rotateY(Math.PI / 4).translate(0, 0.38, 0);
  const hatBrim = spec.palette === "west" ? mk(brimG) : null, hatCrown = spec.palette === "west" ? mk(crownG) : null;
  if (hatBrim && hatCrown) { hatBrim.count = hatCrown.count = who.length; who.forEach((w, i) => { const hc = HATS[Math.floor(hash01(w.i * 17 + 1, seed) * HATS.length)]; hatBrim.setColorAt(i, new THREE.Color(hc)); hatCrown.setColorAt(i, new THREE.Color(hc).multiplyScalar(0.92)); }); }
  const ZERO = new THREE.Matrix4().makeScale(0, 0, 0);
  // Western detail (2026-12-05, zaiyh: the church crowd needs more detail): boots, a belt with a buckle, a vest over the
  // shirt, a neckerchief, a moustache, a hat band; about 3 in 10 are women in a long skirt and a bonnet instead of a hat.
  const west = spec.palette === "west";
  const H = (w: { i: number }, k: number) => hash01(w.i * 29 + k, seed);
  const woman = who.map((w) => west && H(w, 1) < 0.3);
  const vest = who.map((w, i) => west && !woman[i] && H(w, 2) < 0.45), kerchief = who.map((w, i) => west && H(w, 3) < 0.35);
  const tache = who.map((w, i) => west && !woman[i] && H(w, 4) < 0.4);
  if (west) for (let i = 0; i < who.length; i++) if (woman[i]) hatted[i] = false;
  const bonnetOn = who.map((w, i) => woman[i] && H(w, 5) < 0.8);
  const wm = (geo: THREE.BufferGeometry, roughness = 0.85) => { const im = west ? mk(geo) : null; if (im) { (im.material as THREE.MeshStandardMaterial).roughness = roughness; im.count = who.length; } return im; };
  const bootG = () => new THREE.BoxGeometry(1.06, 0.62, 1.18).translate(0, -1.69, 0.07);
  const bootL = wm(bootG(), 0.7), bootR = wm(bootG(), 0.7);
  const beltM = wm(new THREE.BoxGeometry(2.06, 0.22, 1.06)), buckle = wm(new THREE.BoxGeometry(0.34, 0.24, 0.06), 0.35);
  const vestL = wm(new THREE.BoxGeometry(0.62, 1.72, 0.06)), vestR = wm(new THREE.BoxGeometry(0.62, 1.72, 0.06)), vestBack = wm(new THREE.BoxGeometry(2.02, 1.72, 0.06));
  const kerch = wm(new THREE.ConeGeometry(0.42, 0.5, 3).rotateX(Math.PI).rotateY(Math.PI / 6).scale(1, 1, 0.25));
  const kerchBand = wm(new THREE.BoxGeometry(1.5, 0.2, 1.06));
  const tacheM = wm(new THREE.BoxGeometry(0.5, 0.1, 0.12), 0.95);
  const hatBand = wm(new THREE.CylinderGeometry(1.0, 1.02, 0.16, 4).rotateY(Math.PI / 4).scale(1, 1, 1.06), 0.6);
  const skirt = wm(new THREE.CylinderGeometry(1.02, 1.18, 1.9, 14, 1, true).translate(0, -0.95, 0), 0.9);
  if (skirt) (skirt.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide;
  const bonShell = wm(new THREE.SphereGeometry(0.82, 16, 10, Math.PI * 0.75, Math.PI * 1.5, 0, Math.PI * 0.72).scale(1, 1.08, 1.1), 0.9);
  if (bonShell) (bonShell.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide;
  const bonRim = wm(new THREE.TorusGeometry(0.8, 0.14, 6, 18, Math.PI * 1.25).rotateZ(-Math.PI * 0.125).scale(1.08, 1.12, 1), 0.9);
  if (west) {
    const BOOTS = ["#3a2418", "#5a3a22", "#1e1a18", "#6a4a2e"], BELTS = ["#2a1a10", "#3a2a1e", "#4a3424"], VESTS = ["#3a2a22", "#5a4a3a", "#2a2a34", "#6a5038", "#4a3a5a", "#7a6a5a"];
    const KER = ["#b8282a", "#2a4a8a", "#c88a2a", "#3a6a4a"], SKIRTS = ["#6a4a6a", "#4a5a7a", "#7a4a3a", "#5a6a4a", "#8a6a5a"], BON = ["#f2e8d8", "#e8d8b8", "#d8c8e0", "#c8d8e8"];
    const pick = (a: string[], w: { i: number }, k: number) => a[Math.floor(H(w, k) * a.length)];
    const col = new THREE.Color();
    who.forEach((w, i) => {
      const boot = pick(BOOTS, w, 11); bootL!.setColorAt(i, col.set(boot)); bootR!.setColorAt(i, col.set(boot));
      beltM!.setColorAt(i, col.set(pick(BELTS, w, 12))); buckle!.setColorAt(i, col.set("#c8a850"));
      const v = pick(VESTS, w, 13); vestL!.setColorAt(i, col.set(v)); vestR!.setColorAt(i, col.set(v)); vestBack!.setColorAt(i, col.set(v));
      const kc = pick(KER, w, 14); kerch!.setColorAt(i, col.set(kc)); kerchBand!.setColorAt(i, col.set(kc));
      tacheM!.setColorAt(i, col.set(HAIRS[Math.floor(H(w, 15) * 3)]));
      hatBand!.setColorAt(i, col.set(pick(BELTS, w, 16)));
      skirt!.setColorAt(i, col.set(pick(SKIRTS, w, 17)));
      const bc = pick(BON, w, 18); bonShell!.setColorAt(i, col.set(bc)); bonRim!.setColorAt(i, col.set(bc));
    });
  }
  // gnomes: a pointed hat with a band (a few flop over at the tip), a white beard below the mouth, bald; glazed (shiny)
  const gm = (geo: THREE.BufferGeometry) => { const im = gnome ? mk(geo) : null; if (im) { (im.material as THREE.MeshStandardMaterial).roughness = 0.35; im.count = who.length; } return im; };
  const gHat = gm(new THREE.ConeGeometry(0.82, 2.0, 16).translate(0, 1.0, 0)), gBand = gm(new THREE.CylinderGeometry(0.84, 0.86, 0.22, 16));
  const gBeard = gm(new THREE.BoxGeometry(1.12, 0.86, 0.32)), gTip = gm(new THREE.ConeGeometry(0.56, 0.8, 4).rotateX(Math.PI).rotateY(Math.PI / 4).scale(1, 1, 0.5));
  const gNose = gm(new THREE.SphereGeometry(0.2, 10, 8));
  if (gnome) {
    const col = new THREE.Color(), pick = (a: string[], w: { i: number }, k: number) => a[Math.floor(H(w, k) * a.length)];
    who.forEach((w, i) => { const hc = pick(GNOME_HATS, w, 21), bc = pick(GNOME_BEARDS, w, 22);
      gHat!.setColorAt(i, col.set(hc)); gBand!.setColorAt(i, col.set(hc).multiplyScalar(0.7)); gBeard!.setColorAt(i, col.set(bc)); gTip!.setColorAt(i, col.set(bc));
      gNose!.setColorAt(i, col.set(GNOME_SKINS[w.skin]).multiplyScalar(0.92)); });
    for (const t of torsos) (t.material as THREE.MeshStandardMaterial[]).forEach((m) => { m.roughness = 0.4; });
    for (const im of [legL, legR, armL, armR]) { const ms = Array.isArray(im.material) ? im.material : [im.material]; for (const m of ms) (m as THREE.MeshStandardMaterial).roughness = 0.4; }
  }
  const c = new THREE.Color();
  who.forEach((w, i) => {
    const shirt = pal.shirts[Math.floor(r() * pal.shirts.length)], legc = pal.legs[Math.floor(r() * pal.legs.length)];
    const tm = torsos[w.style];
    w.tslot = tm.count++;
    tm.setColorAt(w.tslot, c.set(shirt)); armL.setColorAt(i, c.set(shirt)); armR.setColorAt(i, c.set(shirt));
    legL.setColorAt(i, c.set(legc)); legR.setColorAt(i, c.set(legc));
    hair.setColorAt(i, c.set(HAIRS[Math.floor(r() * HAIRS.length)]));
  });
  // heads: one mesh per member (shared geometry, textures cached by skin + face), so that every member has its own
  // expression sequence, blink timing and gaze; nobody changes face in step with a neighbour
  const HG = headGeometry();
  const LOOKS: [number, number][] = [[0, 0], [-0.035, 0], [0.035, 0], [0, 0.02]];
  // face variants (2026-12-06, pig-pet, zaiyh: "everyone should not have the same exact face"); a few, so textures stay cached
  const FEATS: FaceFeatures[] = [{}, { eyeSize: 0.82, eyeGap: 0.03, brows: "thick", nose: "dot" }, { eyeShape: "tall", eyeSize: 1.1, lashes: true, mouthWidth: 0.85 },
    { lid: true, eyeY: 0.02, brows: "soft", mouthWidth: 1.2 }, { eyeShape: "wide", eyeGap: -0.02, nose: "button", mouthY: -0.02 }, { eyeSize: 0.9, freckles: "#b8704a", brows: "bushy", eyeY: -0.02 }];
  const heads = who.map((w) => {
    const h = (k: number) => hash01(w.i * 31 + k, seed);
    const feat = FEATS[Math.floor(h(9) * FEATS.length)];
    const seq = [w.face, Math.floor(h(1) * faces.length), Math.floor(h(2) * faces.length)];   // three faces, in turn
    const hold = 50 + Math.floor(h(3) * 70);                                                    // 1.7 to 4 s each
    const mat = new THREE.MeshStandardMaterial({ roughness: gnome ? 0.35 : 0.7, map: headTexture(SKIN[w.skin], faces[w.face], { feat }) });
    const m = new THREE.Mesh(HG, mat); m.castShadow = true; m.frustumCulled = false; g.add(m);
    return { m, mat, feat, seq, hold, off: Math.floor(h(4) * hold), bp: 75 + Math.floor(h(5) * 50), bo: Math.floor(h(6) * 120),
             look: LOOKS[Math.floor(h(7) * LOOKS.length)], lookHold: 40 + Math.floor(h(8) * 60) };
  });
  // spears: pole + square flag, standing beside the carrier
  const carriers = who.filter((w) => w.spear && !w.walking);
  if (carriers.length) {
    const poles = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.09, 0.09, 8.5, 6).translate(0, 4.25, 0), new THREE.MeshStandardMaterial({ color: "#6a4a32", roughness: 0.8 }), carriers.length);
    const flags = new THREE.InstancedMesh(new THREE.BoxGeometry(1.3, 0.9, 0.05).translate(0.7, 7.7, 0), new THREE.MeshStandardMaterial({ color: pal.flag, roughness: 0.8 }), carriers.length);
    const tips = new THREE.InstancedMesh(new THREE.ConeGeometry(0.2, 0.8, 5).translate(0, 8.9, 0), new THREE.MeshStandardMaterial({ color: "#2a2422", roughness: 0.5 }), carriers.length);
    const M = new THREE.Matrix4();
    carriers.forEach((w, k) => {
      M.makeRotationY(w.yaw).setPosition(w.x + Math.cos(w.yaw) * 1.6, 0, w.z - Math.sin(w.yaw) * 1.6);
      poles.setMatrixAt(k, M); flags.setMatrixAt(k, M); tips.setMatrixAt(k, M);
    });
    for (const im of [poles, flags, tips]) { im.castShadow = true; im.frustumCulled = false; g.add(im); }
  }

  const base = new THREE.Matrix4(), local = new THREE.Matrix4(), rot = new THREE.Matrix4(), out = new THREE.Matrix4(), tilt = new THREE.Matrix4();
  const put = (im: THREE.InstancedMesh, i: number, x: number, y: number, z: number, rx = 0) => {
    local.makeTranslation(x, y, z);
    if (rx) local.multiply(rot.makeRotationX(rx));
    im.setMatrixAt(i, out.multiplyMatrices(base, local));
  };
  const wrap = (v: number, lo: number, span: number) => lo + ((((v - lo) % span) + span) % span);
  const update = (f: number) => {
    for (const w of who) {
      let up = 0, upR = 0, bob = 0, swing = 0, x = w.x, z = w.z, yaw = w.yaw;
      if (w.walking) {
        const dist = speed * w.rate * f + w.phase * 3;
        // walk to the end of the rectangle, turn round, walk back (no popping from one end to the other)
        const alongX = Math.abs(Math.sin(w.travel)) > Math.abs(Math.cos(w.travel)), L = alongX ? W : D, sign = (alongX ? Math.sin(w.travel) : Math.cos(w.travel)) >= 0 ? 1 : -1;
        const s0 = alongX ? w.x - x0 : w.z - z0, u = wrap(s0 + sign * dist, 0, 2 * L), fwd = u < L, s = fwd ? u : 2 * L - u;
        if (alongX) x = x0 + s; else z = z0 + s;
        yaw = alongX ? (fwd ? Math.PI / 2 : -Math.PI / 2) : fwd ? 0 : Math.PI;
        const ph = (dist / stride) * Math.PI * 2;
        swing = Math.sin(ph) * (spec.run ? 0.96 : 0.61); bob = 0.08 * Math.abs(Math.sin(ph));
        up = spec.run ? -0.7 : -swing * 0.85; upR = spec.run ? -0.7 : swing * 0.85;
      } else if (w.cheer) {
        const t = ((f * w.rate + w.phase) / 12) * Math.PI * 2;
        up = (162 + 12 * Math.sin(t)) * (Math.PI / 180); upR = up * 0.93;
        bob = 0.15 * Math.abs(Math.sin(t));
      } else {
        // standing life (added 2026-12-03, video 5): each person shifts their weight, turns a little to look around and now
        // and then talks with one hand, on their own clock
        const t = (f * w.rate) / 30 + w.phase * 7, h = hash01(w.i * 7 + 3, seed);
        yaw += Math.sin(t * (0.35 + h * 0.3) + h * 6) * 0.22;
        bob = 0.03 * Math.sin(t * 1.9 + h * 4);
        const g = Math.max(0, Math.sin(t * (0.5 + h * 0.4) + h * 9)) ** 3 * (0.6 + h * 0.6);
        up = (hash01(w.i, seed) < 0.25 ? 0.1 : 0) + (h < 0.5 ? g : 0); upR = (hash01(w.i, seed) < 0.25 ? 0.1 : 0) + (h >= 0.5 ? g : 0);
      }
      base.makeRotationY(yaw).setPosition(x, bob * SC + (spec.lift ?? 0), z);
      if (SC !== 1) base.multiply(tilt.makeScale(SC, SC, SC));
      if (w.walking && spec.run) base.multiply(tilt.makeRotationX(0.42)); // lean into the run
      put(legL, w.i, 0.5 * BODY_W, 2, 0, -swing); put(legR, w.i, -0.5 * BODY_W, 2, 0, swing);
      put(torsos[w.style], w.tslot, 0, 3, 0);
      if (hatted[w.i] || gnome) hair.setMatrixAt(w.i, ZERO); else put(hair, w.i, 0, 3.96, 0); // the hat covers the hair (head origin: the chin)
      if (gnome) { // hat brim at the brow (the brows hide under it), beard under the mouth; a few hats flop forward
        const flop = H(w, 23) < 0.3 ? 0.35 : (H(w, 24) - 0.5) * 0.16;
        put(gHat!, w.i, 0, 4.92, -0.05, -flop); put(gBand!, w.i, 0, 4.95, -0.05);
        put(gBeard!, w.i, 0, 3.52, 0.55); put(gTip!, w.i, 0, 2.86, 0.6); put(gNose!, w.i, 0, 4.4, 0.66);
      }
      if (hatBrim && hatCrown) {
        if (hatted[w.i]) { put(hatBrim, w.i, 0, 3.96 + 0.94, 0.04); put(hatCrown, w.i, 0, 3.96 + 0.94, -0.02); } // brim at the brow, crown over the head top
        else { hatBrim.setMatrixAt(w.i, ZERO); hatCrown.setMatrixAt(w.i, ZERO); }
      }
      if (west) {
        const on = (im: THREE.InstancedMesh | null, cond: boolean, x: number, y: number, z: number, rx = 0) => { if (!im) return; if (cond) put(im, w.i, x, y, z, rx); else im.setMatrixAt(w.i, ZERO); };
        const wmn = woman[w.i];
        on(bootL, !wmn, 0.5, 2, 0, -swing); on(bootR, !wmn, -0.5, 2, 0, swing);
        on(beltM, !wmn, 0, 2.12, 0); on(buckle, !wmn, 0, 2.12, 0.54);
        on(vestL, vest[w.i], 0.68, 3.0, 0.53); on(vestR, vest[w.i], -0.68, 3.0, 0.53); on(vestBack, vest[w.i], 0, 3.0, -0.53);
        on(kerch, kerchief[w.i], 0, 3.85, 0.55); on(kerchBand, kerchief[w.i], 0, 3.98, 0);
        on(tacheM, tache[w.i], 0, 3.96 + 0.37, 0.6);
        on(hatBand, hatted[w.i], 0, 3.96 + 1.06, -0.02);
        on(skirt, wmn, 0, 2.05, 0);
        on(bonShell, bonnetOn[w.i], 0, 3.96 + 0.66, -0.02); on(bonRim, bonnetOn[w.i], 0, 3.96 + 0.62, 0.42);
      }
      put(armL, w.i, BODY_W, 4, 0, -up); put(armR, w.i, -BODY_W, 4, 0, -upR);
      const hd = heads[who.indexOf(w)];
      local.makeTranslation(0, 3.96, 0); hd.m.matrixAutoUpdate = false; hd.m.matrix.multiplyMatrices(base, local);
    }
    for (const im of [legL, legR, ...torsos, armL, armR, hair, ...(hatBrim && hatCrown ? [hatBrim, hatCrown] : [])]) im.instanceMatrix.needsUpdate = true;
    for (const im of [gHat, gBand, gBeard, gTip, gNose]) if (im) im.instanceMatrix.needsUpdate = true;
    for (const im of [bootL, bootR, beltM, buckle, vestL, vestR, vestBack, kerch, kerchBand, tacheM, hatBand, skirt, bonShell, bonRim]) if (im) im.instanceMatrix.needsUpdate = true;
    const k = Math.ceil(f);
    heads.forEach((hd, j) => {
      const face = faces[hd.seq[Math.floor((k + hd.off) / hd.hold) % hd.seq.length]];
      const blink = ((k + hd.bo) % hd.bp) < 3;
      // the eyes drift between a few directions on their own clock
      const lk = Math.floor((k + hd.off * 2) / hd.lookHold) % 2 ? hd.look : ([0, 0] as [number, number]);
      const opts = { blink: blink || undefined, look: lk[0] || lk[1] ? lk : undefined, feat: hd.feat };
      const map = headTexture(SKIN[who[j].skin], face, opts);
      if (hd.mat.map !== map) { hd.mat.map = map; hd.mat.needsUpdate = true; }
    });
  };
  update(0);
  return { object: g, update };
};
