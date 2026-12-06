// Knights' gear in 3D (added 2026-12-05, "knights"): plate armour (normal, or three sizes too big), a knight's helm with a
// hinged visor and plume, a heraldic surcoat, a herald's cap, and the heraldic cloth used on surcoats and caparisons.
// Same spaces as gear.ts: "body" = torso y 2..4, front z 0.5; "head" = chin y 0, top 1.2, radius 0.6, eyes at y 0.67,
// mouth at y 0.18; "arm" = arm box centre, y -1..1 (hand end at -1), outer side at x = sx * 0.5; "leg" = y 0 (hip) to -2.
import * as THREE from "three";
import type { CharacterDef } from "../../schema/cast";

const M = (color: string, rough = 0.8, metal = 0) => new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: metal });
/** steel: a little metal and a soft sheen, so plates catch the key light without going black (there is no env map) */
const STEEL = (color: string) => M(color, 0.42, 0.35);
const darker = (hex: string, k = 0.8) => "#" + new THREE.Color(hex).multiplyScalar(k).getHexString();
const put = (g: THREE.Object3D, geo: THREE.BufferGeometry, m: THREE.Material, p: [number, number, number], r: [number, number, number] = [0, 0, 0]) => {
  const o = new THREE.Mesh(geo, m);
  o.position.set(...p); o.rotation.set(...r); o.castShadow = true; o.receiveShadow = true;
  g.add(o); return o;
};
const B = (w: number, h: number, d: number) => new THREE.BoxGeometry(w, h, d);
const d2r = Math.PI / 180;
/** an open cylinder band (theta 0 = front, +z), drawn on both sides */
const band = (r: number, h: number, from = 0, len = 360, rBottom = r) => {
  const geo = new THREE.CylinderGeometry(r, rBottom, h, 28, 1, true, from * d2r, len * d2r);
  return geo;
};
const two = (m: THREE.MeshStandardMaterial) => { m.side = THREE.DoubleSide; return m; };

/** heraldic cloth: a field in `color`, a charge in `color2` (quarters, chevron, cross, bend, pale), a stitched hem */
const texCache = new Map<string, THREE.CanvasTexture>();
export const heraldTex = (color: string, color2: string | undefined, pattern = "plain") => {
  const key = [color, color2, pattern].join("|");
  let t = texCache.get(key);
  if (t) return t;
  const S = 256, c = document.createElement("canvas"); c.width = c.height = S;
  const x = c.getContext("2d")!, c2 = color2 ?? "#e8d8a0";
  x.fillStyle = color; x.fillRect(0, 0, S, S);
  x.fillStyle = c2;
  if (pattern === "quarters") { x.fillRect(S / 2, 0, S / 2, S / 2); x.fillRect(0, S / 2, S / 2, S / 2); }
  if (pattern === "pale") x.fillRect(S * 0.36, 0, S * 0.28, S);
  if (pattern === "cross") { x.fillRect(S * 0.4, 0, S * 0.2, S); x.fillRect(0, S * 0.32, S, S * 0.2); }
  if (pattern === "chevron") { x.beginPath(); x.moveTo(0, S * 0.78); x.lineTo(S / 2, S * 0.3); x.lineTo(S, S * 0.78); x.lineTo(S, S * 0.98); x.lineTo(S / 2, S * 0.5); x.lineTo(0, S * 0.98); x.closePath(); x.fill(); }
  if (pattern === "bend") { x.beginPath(); x.moveTo(0, 0); x.lineTo(S * 0.3, 0); x.lineTo(S, S * 0.7); x.lineTo(S, S); x.lineTo(S * 0.7, S); x.lineTo(0, S * 0.3); x.closePath(); x.fill(); }
  // weave grain and a darker stitched hem, as on the other garments
  for (let k = 0; k < 900; k++) { x.fillStyle = k % 2 ? "rgba(0,0,0,0.05)" : "rgba(255,255,255,0.04)"; x.fillRect((k * 53) % S, (k * 97) % S, 2, 1); }
  x.strokeStyle = "rgba(0,0,0,0.25)"; x.lineWidth = 6; x.strokeRect(3, 3, S - 6, S - 6);
  x.setLineDash([6, 6]); x.strokeStyle = "rgba(255,255,255,0.25)"; x.lineWidth = 2; x.strokeRect(10, 10, S - 20, S - 20);
  t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  texCache.set(key, t); return t;
};
const cloth = (color: string, color2?: string, pattern?: string) => new THREE.MeshStandardMaterial({ map: heraldTex(color, color2, pattern), roughness: 0.9 });

/** a rivet row along a plate edge */
const rivets = (g: THREE.Object3D, m: THREE.Material, pts: [number, number, number][]) => { for (const p of pts) put(g, new THREE.SphereGeometry(0.045, 6, 5), m, p); };

/** breastplate, backplate, gorget, tassets and surcoat (body space) */
export const knightBody = (def: CharacterDef, g: THREE.Group) => {
  const gear = def.gear ?? {};
  if (gear.armour) {
    const a = gear.armour, big = !!a.oversize, s = STEEL(a.color), dk = STEEL(darker(a.color, 0.7)), tr = M(a.trim ?? "#c8a040", 0.4, 0.5);
    // too big: everything is wider, and the breastplate hangs down to the thighs, tipped forward
    const W = big ? 1.24 : 1.12, drop = big ? 0.2 : 0;
    const plate = new THREE.Group(); g.add(plate);
    if (big) { plate.position.set(0.06, 0, 0.05); plate.rotation.set(0.07, 0, -0.05); }
    // breastplate: the front of a flattened cylinder, a ridge down the middle, a rolled top edge
    const bp = put(plate, band(W, 1.75, -78, 156), two(STEEL(a.color)), [0, 3.15 - drop, 0]); bp.scale.set(1, 1, 0.58);
    put(plate, B(0.08, 1.7, 0.1), dk, [0, 3.15 - drop, W * 0.58 + 0.02]);                     // the ridge
    const lip = put(plate, new THREE.TorusGeometry(W * 0.98, 0.07, 6, 24, 156 * d2r), tr, [0, 4.0 - drop, 0], [Math.PI / 2, 0, 12 * d2r]); // arc centred on the front
    lip.scale.set(1, 0.58, 1);
    // backplate
    put(plate, B(W * 1.78, 1.75, 0.14), s, [0, 3.15 - drop, -0.58]);
    for (const sx of [-1, 1]) put(plate, B(0.14, 1.6, 1.1), s, [sx * W * 0.9, 3.15 - drop, -0.02]); // side plates closing the shell
    // gorget round the neck (rides up to the ears when too big)
    put(g, band(0.78, 0.32, 0, 360, big ? 1.05 : 0.95), two(STEEL(a.color)), [0, 4.02, 0]); // too big: wider, never over the mouth
    put(g, new THREE.TorusGeometry(0.8, 0.05, 6, 24), tr, [0, 4.18, 0], [Math.PI / 2, 0, 0]);
    // tassets: three overlapping lames flaring over the hips (front and back), the lowest edged in trim
    for (let k = 0; k < (big ? 2 : 3); k++) {
      const y = 2.3 - drop - k * 0.28, r = W + 0.04 + k * 0.05;
      const l = put(plate, band(r, 0.3, -70, 140, r + 0.06), two(k % 2 ? STEEL(darker(a.color, 0.9)) : STEEL(a.color)), [0, y, 0]); l.scale.set(1, 1, 0.62);
      const lb = put(plate, band(r, 0.3, 110, 140, r + 0.06), two(STEEL(a.color)), [0, y, 0]); lb.scale.set(1, 1, 0.62);
    }
    rivets(plate, tr, [[-0.5, 3.85 - drop, W * 0.5], [0.5, 3.85 - drop, W * 0.5], [-0.75, 2.5 - drop, W * 0.42], [0.75, 2.5 - drop, W * 0.42]]);
    if (big) { // a dent and a crooked strap: it plainly belongs to someone much bigger
      const dent = put(plate, new THREE.SphereGeometry(0.22, 10, 8), dk, [0.42, 3.0 - drop, W * 0.5]); dent.scale.set(1, 0.8, 0.25);
    }
    if (gear.satchel) { // a bag worn over the armour: a strap across the breastplate, the bag at the left hip, a white name tag
      const bm = M(gear.satchel, 0.75);
      put(plate, B(0.2, 2.9, 0.08), bm, [0.1, 3.05 - drop * 0.5, W * 0.6 + 0.16], [0, 0, 0.72]);   // on the plate, so it tips with it
      put(g, B(0.55, 0.95, 1.1), bm, [W + 0.38, 2.15, 0.05]);
      put(g, B(0.57, 0.12, 1.12), M("#f4f2ee", 0.7), [W + 0.38, 2.5, 0.05]);                     // drawstring band
      put(g, B(0.04, 0.3, 0.55), M("#f4f2ee", 0.6), [W + 0.67, 2.05, 0.05]);                     // name tag
    }
    if (a.surcoat) { // the tabard: front and back panels hanging below the tassets, a belt
      const sc = a.surcoat, cm = cloth(sc.color, sc.color2, sc.pattern ?? "plain");
      const front = put(plate, B(1.6, 2.5, 0.05), cm, [0, 2.75 - drop, W * 0.6 + 0.08]); front.rotation.x = -0.04;
      put(plate, B(1.6, 2.5, 0.05), cm, [0, 2.75 - drop, -0.68]);
      put(plate, B(W * 1.85, 0.2, 1.45), M("#3a2418", 0.7), [0, 2.35 - drop, 0]);                 // belt
      put(plate, B(0.24, 0.24, 0.06), tr, [0, 2.35 - drop, W * 0.62 + 0.12]);                    // buckle
    }
  }
};

/** pauldrons, couters, vambraces and gauntlets (arm space) */
export const knightArm = (def: CharacterDef, side: "L" | "R", g: THREE.Group) => {
  const a = def.gear?.armour; if (!a) return;
  const sx = side === "L" ? 1 : -1, big = !!a.oversize, k = big ? 1.12 : 0.84;
  const s = STEEL(a.color), dk = STEEL(darker(a.color, 0.75)), tr = M(a.trim ?? "#c8a040", 0.4, 0.5);
  // pauldron: a rounded cap over the shoulder and two lames below it
  const cap = put(g, new THREE.SphereGeometry(0.74 * k, 20, 12, 0, Math.PI * 2, 0, Math.PI / 2), two(STEEL(a.color)), [sx * 0.08 * k, 0.78 + (big ? 0.12 : 0), 0]);
  cap.scale.set(1, 0.62, 0.95);
  put(g, new THREE.TorusGeometry(0.73 * k, 0.05, 6, 24), tr, [sx * 0.08 * k, 0.78 + (big ? 0.12 : 0), 0], [Math.PI / 2, 0, 0]);
  for (let i = 0; i < 2; i++) {
    const l = put(g, band(0.7 * k - i * 0.05, 0.24, 0, 360, 0.74 * k - i * 0.05), two(i ? STEEL(a.color) : dk), [sx * 0.05, 0.64 - i * 0.22 + (big ? 0.1 : 0), 0]);
    l.scale.set(1, 1, 0.95);
  }
  // couter at the elbow: a round plate on the outside
  const c = put(g, new THREE.SphereGeometry(0.28 * k, 14, 10), s, [sx * 0.52, -0.05, -0.05]); c.scale.set(0.5, 1, 1);
  // vambrace and a flared gauntlet cuff; too big: the gauntlet swallows the hand
  put(g, B(1.08, 0.6, 1.08), s, [0, -0.45, 0]);
  put(g, band(0.62 * k, 0.34, 0, 360, 0.74 * k), two(STEEL(darker(a.color, 0.85))), [0, -0.86 - (big ? 0.12 : 0), 0]);
  put(g, B(1.04 * Math.min(k, 1.2), 0.32 * k, 1.04 * Math.min(k, 1.2)), dk, [0, -1.12 - (big ? 0.18 : 0), 0]);
  for (let i = 0; i < 3; i++) put(g, B(1.06 * Math.min(k, 1.2), 0.04, 0.08), tr, [0, -0.98 - i * 0.12 - (big ? 0.18 : 0), 0.52 * Math.min(k, 1.2)]);
};

/** cuisses, poleyns and greaves (leg space) */
export const knightLeg = (def: CharacterDef, g: THREE.Group) => {
  const a = def.gear?.armour; if (!a || a.legs === false) return;
  const s = STEEL(a.color), dk = STEEL(darker(a.color, 0.75)), tr = M(a.trim ?? "#c8a040", 0.4, 0.5);
  put(g, B(1.06, 0.8, 1.08), s, [0, -0.5, 0.01]);                                        // cuisse over the thigh
  const knee = put(g, new THREE.SphereGeometry(0.27, 14, 10), s, [0, -1.0, 0.5]); knee.scale.set(1.3, 0.9, 0.5); // poleyn
  put(g, new THREE.ConeGeometry(0.12, 0.2, 4), tr, [0, -1.0, 0.6], [Math.PI / 2, Math.PI / 4, 0]);
  put(g, B(1.06, 0.7, 1.08), s, [0, -1.48, 0.01]);                                       // greave
  put(g, B(1.1, 0.06, 1.12), tr, [0, -1.14, 0.01]);
  put(g, B(1.08, 0.3, 1.24), dk, [0, -1.86, 0.08]);                                       // sabaton over the foot
};

/** the knight's helm and the herald's cap (head space). Returns true when the helm hides the hair */
export const knightHead = (def: CharacterDef, g: THREE.Group) => {
  const gear = def.gear ?? {};
  if (gear.knightHelmet) {
    const h = gear.knightHelmet, big = !!h.oversize, s = two(STEEL(h.color)), dk = STEEL(darker(h.color, 0.7)), tr = M(h.trim ?? "#c8a040", 0.4, 0.5);
    const helm = new THREE.Group(); g.add(helm);
    // too big: larger, sunk down over the brow and tipped to one side
    if (big) { helm.scale.setScalar(1.16); helm.position.set(0.04, -0.06, -0.02); helm.rotation.set(0.04, 0, -0.12); }
    // skull: open at the face (theta +-52 deg), a brow band over the eyes' top, a domed top with a comb
    put(helm, band(0.7, 1.12, 52, 256, 0.72), s, [0, 0.46, 0]);
    put(helm, band(0.71, 0.16, 0, 360), two(STEEL(h.color)), [0, 1.0, 0]);
    put(helm, new THREE.TorusGeometry(0.71, 0.035, 6, 28), tr, [0, 1.08, 0], [Math.PI / 2, 0, 0]);
    const dome = put(helm, new THREE.SphereGeometry(0.71, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), s, [0, 1.07, 0]); dome.scale.set(1, 0.62, 1);
    put(helm, B(0.1, 0.22, 1.25), dk, [0, 1.42, 0]);                                       // comb along the top
    // bevor guarding the chin and neck, below the mouth
    put(helm, band(0.74, 0.26, 0, 360, 0.86), two(STEEL(darker(h.color, 0.9))), [0, -0.12, 0]);
    // rivets round the brow
    for (let k = 0; k < 10; k++) { const t = (k / 10) * Math.PI * 2; if (Math.abs(Math.sin(t / 2)) < 0.3) continue; put(helm, new THREE.SphereGeometry(0.04, 6, 5), tr, [Math.sin(t) * 0.73, 0.93, Math.cos(t) * 0.73]); }
    // the visor on two side pivots: down = covers the face with an eye slit and breathing holes; up = raised over the brow
    const visor = h.visor ?? "open";
    if (visor !== "none") {
      const piv = new THREE.Group(); piv.position.set(0, 0.92, 0); helm.add(piv);
      piv.rotation.x = visor === "closed" ? 0 : -1.3; // raised: it stands up over the brow like a peak
      put(piv, band(0.8, 1.0, -58, 116, 0.78), two(STEEL(h.color)), [0, -0.46, 0]);
      const snout = put(piv, new THREE.ConeGeometry(0.42, 0.5, 4, 1, true), two(STEEL(h.color)), [0, -0.62, 0.86], [Math.PI / 2, Math.PI / 4, 0]); snout.scale.set(1.25, 1, 0.75); // a blunt pointed snout
      put(piv, B(0.92, 0.07, 0.1), M("#0c0b0e", 0.9), [0, -0.27, 0.8]);                    // the eye slit
      for (let r = 0; r < 2; r++) for (let c = -2; c <= 2; c++) put(piv, B(0.06, 0.06, 0.05), M("#0c0b0e", 0.9), [c * 0.13 + (r ? 0.065 : 0), -0.62 - r * 0.12, 0.98 - Math.abs(c) * 0.035]); // breaths
      for (const sx of [-1, 1]) put(piv, new THREE.CylinderGeometry(0.09, 0.09, 0.08, 10), tr, [sx * 0.76, 0, 0], [0, 0, Math.PI / 2]); // pivot bolts
    }
    if (h.plume) { // a plume of tufts streaming up and back from the top
      const p1 = M(h.plume, 0.95), p2 = M(h.plume2 ?? h.plume, 0.95);
      put(helm, new THREE.CylinderGeometry(0.1, 0.14, 0.3, 8), M(h.trim ?? "#c8a040", 0.4, 0.5), [0, 1.62, -0.1]); // the plume holder
      for (let i = 0; i < 8; i++) {
        const u = i / 7, o = put(helm, new THREE.SphereGeometry(0.34, 12, 10), i % 2 ? p2 : p1, [0, 1.85 + Math.sin(u * 2.6) * 0.75 - u * 0.2, -0.1 - u * 1.5], [0.2 + u * 1.3, 0, 0]);
        o.scale.set(0.8, 1.45 - u * 0.4, 0.9);
      }
    }
    return true;
  }
  if (gear.heraldCap) { // a flat velvet beret worn tipped to the right, a stiff feather at the left
    const c = gear.heraldCap, m = M(c.color, 0.95);
    const top = put(g, new THREE.CylinderGeometry(0.86, 0.7, 0.26, 26), m, [-0.08, 1.12, 0.02], [0, 0, 0.12]); top.scale.set(1, 1, 0.92);
    put(g, new THREE.CylinderGeometry(0.64, 0.64, 0.14, 26), M(darker(c.color, 0.7), 0.9), [0, 0.98, 0]);
    if (c.feather) { const f = put(g, new THREE.SphereGeometry(0.2, 10, 8), M(c.feather, 0.9), [0.6, 1.45, -0.15], [0.3, 0, -0.5]); f.scale.set(0.35, 2.2, 0.6); }
  }
  return false;
};

/** the horse's caparison and chanfron, built into the horse's body and head groups */
export const caparison = (cap: { color: string; color2?: string; pattern?: string; chanfron?: string }, body: THREE.Group, head: THREE.Group, neck: THREE.Group) => {
  const cm = cloth(cap.color, cap.color2, cap.pattern ?? "plain"), trim = M(cap.color2 ?? "#e8d8a0", 0.8);
  // a drape over the barrel to the knees, slightly wider than the body, open under the belly
  for (const sx of [-1, 1]) {
    put(body, B(0.06, 2.6, 4.7), cm, [sx * 0.86, 3.85, 0]);
    put(body, B(0.08, 0.14, 4.72), trim, [sx * 0.87, 2.57, 0]);
    // three dagged scallops along the hem
    for (let k = 0; k < 6; k++) put(body, new THREE.ConeGeometry(0.2, 0.3, 3), trim, [sx * 0.87, 2.38, -2.0 + k * 0.8], [Math.PI, 0, 0]);
  }
  put(body, B(1.78, 0.08, 4.7), cm, [0, 5.14, 0]);                                         // over the back
  put(body, B(1.78, 2.6, 0.06), cm, [0, 3.85, 2.42]);                                      // chest
  put(body, B(1.78, 2.6, 0.06), cm, [0, 3.85, -2.42]);                                     // rump
  put(neck, B(1.05, 2.4, 1.25), cm, [0, 1.2, -0.02]);                                      // crinet over the neck
  if (cap.chanfron) { // a steel plate down the face with a small spike
    const st = STEEL(cap.chanfron);
    put(head, B(0.9, 0.3, 1.2), st, [0, 0.42, 1.3]);
    put(head, new THREE.ConeGeometry(0.1, 0.45, 6), st, [0, 1.12, 0.6], [-0.3, 0, 0]);   // a spike above the forehead (the face plate stays clear)
  }
};
