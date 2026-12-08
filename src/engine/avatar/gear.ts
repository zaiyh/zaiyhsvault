// 3D clothing parts and accessories (added 2026-12-03 for more detailed characters): hoods, collars, 3D shoes,
// cargo pockets, skirts, backpacks, satchels, scarves, belts, headphones, goggles, beards and glasses.
// Spaces: "body" = the avatar's lean group (torso y 2..4, front face z 0.5), "head" = head space (chin y 0, top 1.2,
// radius 0.6, eyes at y 0.67, x +-0.2), "leg" = a hip group (leg box y -2..0, front z 0.5).
import * as THREE from "three";
import type { CharacterDef } from "../../schema/cast";
import { pirateArm, pirateBody, pirateHead, pirateLeg, pirateSkirt } from "./pirateGear";
import { knightArm, knightBody, knightHead, knightLeg } from "./knightGear";

const M = (color: string, rough = 0.8, metal = 0) => new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: metal });
const darker = (hex: string, k = 0.8) => "#" + new THREE.Color(hex).multiplyScalar(k).getHexString();
const put = (g: THREE.Object3D, geo: THREE.BufferGeometry, m: THREE.Material, p: [number, number, number], r: [number, number, number] = [0, 0, 0]) => {
  const o = new THREE.Mesh(geo, m);
  o.position.set(...p); o.rotation.set(...r); o.castShadow = true; o.receiveShadow = true;
  g.add(o); return o;
};
const B = (w: number, h: number, d: number) => new THREE.BoxGeometry(w, h, d);
/** a flat strap between two points in a plane at depth z (body space) */
const strap = (g: THREE.Object3D, m: THREE.Material, a: [number, number], b: [number, number], w: number, z: number, t = 0.05) => {
  const dx = b[0] - a[0], dy = b[1] - a[1], len = Math.hypot(dx, dy);
  put(g, B(w, len, t), m, [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, z], [0, 0, Math.atan2(-dx, dy)]);
};

/** apron cloth (1.5 x 2.6 studs): linen weave, piped and stitched edges, soft folds, gathered at the waist, shaded down */
const apronTexCache = new Map<string, THREE.Texture>();
const apronTex = (color: string) => {
  let t = apronTexCache.get(color);
  if (t) return t;
  const W = 300, H = 520, c = document.createElement("canvas"); c.width = W; c.height = H;
  const x = c.getContext("2d")!, edge = darker(color, 0.68);
  x.fillStyle = color; x.fillRect(0, 0, W, H);
  for (let y = 0; y < H; y += 3) { x.fillStyle = "rgba(0,0,0,0.04)"; x.fillRect(0, y, W, 1); }
  for (let u = 0; u < W; u += 3) { x.fillStyle = "rgba(255,255,255,0.03)"; x.fillRect(u, 0, 1, H); }
  for (const [u, a] of [[0.22, 0.14], [0.5, 0.1], [0.76, 0.14]] as const) { // folds falling from the waist (u, strength)
    const gd = x.createLinearGradient(u * W - 22, 0, u * W + 22, 0);
    gd.addColorStop(0, "rgba(0,0,0,0)"); gd.addColorStop(0.45, `rgba(0,0,0,${a})`); gd.addColorStop(0.55, `rgba(255,255,255,${a * 0.7})`); gd.addColorStop(1, "rgba(255,255,255,0)");
    x.fillStyle = gd; x.fillRect(u * W - 22, 0.4 * H, 44, 0.6 * H);
  }
  for (let u = 8; u < W; u += 14) { x.fillStyle = "rgba(0,0,0,0.12)"; x.fillRect(u, 0.38 * H, 3, 0.05 * H); } // gathers at the waist
  x.fillStyle = edge; x.fillRect(0, 0, W, 8); x.fillRect(0, 0, 8, H); x.fillRect(W - 8, 0, 8, H); x.fillRect(0, H - 14, W, 14); // piping
  x.save(); x.setLineDash([7, 5]); x.strokeStyle = edge; x.lineWidth = 2; x.strokeRect(16, 16, W - 32, H - 40); x.restore();
  const v = x.createLinearGradient(0, 0, 0, H); v.addColorStop(0, "rgba(255,255,255,0.08)"); v.addColorStop(0.35, "rgba(0,0,0,0)"); v.addColorStop(1, "rgba(0,0,0,0.26)");
  x.fillStyle = v; x.fillRect(0, 0, W, H);
  t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; apronTexCache.set(color, t);
  return t;
};

export const hoodUp =(def: CharacterDef) => (def.outfit.torso.kind === "hoodie" || def.outfit.torso.kind === "skeleton") && def.outfit.torso.hood === "up";

/** parts that sit on the torso */
export const buildBodyGear = (def: CharacterDef) => {
  const g = new THREE.Group(), t = def.outfit.torso, gear = def.gear ?? {};
  if (t.kind === "hoodie" && (t.hood ?? "down") === "down") {
    // the hood lies folded behind the neck: a thick rounded roll
    const m = M(t.color, 0.85);
    put(g, new THREE.TorusGeometry(0.55, 0.2, 8, 16, Math.PI), m, [0, 4.02, -0.12], [Math.PI / 2 + 0.15, 0, Math.PI]);
    put(g, B(1.1, 0.7, 0.3), m, [0, 3.75, -0.62], [0.15, 0, 0]);
  }
  if (t.kind === "jacket" || t.kind === "puffer") {
    // a standing collar around the neck
    const m = M(t.kind === "jacket" ? t.trim ?? darker(t.color, 0.75) : t.color, 0.8);
    put(g, B(1.5, 0.28, 0.12), m, [0, 4.1, -0.38]);
    for (const sx of [-1, 1]) put(g, B(0.12, 0.28, 0.8), m, [sx * 0.72, 4.1, 0.02]);
    if (t.kind === "jacket") for (const sx of [-1, 1]) put(g, B(0.42, 0.06, 0.32), m, [sx * 0.52, 4.03, 0.4], [0.5, 0, sx * -0.2]);
  }
  if (t.kind === "raincoat") {
    // a wide pointed collar and the hood lying folded behind the neck, both glossy
    const tr = M(t.trim ?? darker(t.color, 0.72), 0.35), body = M(t.color, 0.35);
    for (const sx of [-1, 1]) put(g, B(0.62, 0.1, 0.55), tr, [sx * 0.42, 4.02, 0.32], [0.35, sx * 0.35, sx * -0.25]);
    put(g, new THREE.TorusGeometry(0.55, 0.22, 8, 16, Math.PI), body, [0, 4.02, -0.14], [Math.PI / 2 + 0.15, 0, Math.PI]);
    put(g, B(1.15, 0.75, 0.3), body, [0, 3.72, -0.64], [0.15, 0, 0]);
  }
  if (t.kind === "suit") for (const sx of [-1, 1]) put(g, B(0.3, 0.16, 0.5), M(t.shirt), [sx * 0.35, 4.03, 0.18], [0, 0, sx * 0.15]); // shirt collar points
  if (gear.belt) {
    put(g, B(2.04, 0.2, 1.04), M(gear.belt, 0.6), [0, 2.12, 0]);
    put(g, B(0.34, 0.26, 0.06), M("#c8b070", 0.35, 0.6), [0, 2.12, 0.53]);
    put(g, B(0.2, 0.12, 0.07), M(gear.belt, 0.6), [0, 2.12, 0.54]);
  }
  if (gear.holster) { // a gun belt slung low on the hips, a holster with the grip showing on one or both sides
    const h = gear.holster, m = M(h.color, 0.65), gun = M(h.gun ?? "#5a3a22", 0.5), steel = M("#4a4a50", 0.35, 0.7);
    put(g, B(2.08, 0.22, 1.08), m, [0, 1.95, 0], [0, 0, 0.06]);
    for (let i = 0; i < 7; i++) put(g, B(0.08, 0.14, 0.06), M("#c8a040", 0.4, 0.6), [-0.75 + i * 0.25, 1.95 + i * 0.015, 0.56]); // bullet loops
    for (const sx of h.both ? [-1, 1] : [-1]) {
      put(g, B(0.3, 0.95, 0.55), m, [sx * 1.16, 1.42, 0.1]);
      put(g, B(0.2, 0.18, 0.3), steel, [sx * 1.16, 1.98, 0.22]);           // cylinder and hammer
      put(g, B(0.2, 0.5, 0.26), gun, [sx * 1.18, 2.12, 0.05], [-0.35, 0, 0]); // grip
    }
  }
  if (gear.ruff) { // a chorister's pleated white ruff round the neck (added 2026-12-08, "sunrise")
    const m = M(gear.ruff, 0.75), n = 22;
    for (let i = 0; i < n; i++) {
      const a = (i / n) * Math.PI * 2;
      put(g, new THREE.SphereGeometry(0.2, 8, 6), m, [Math.sin(a) * 0.92, 4.06, Math.cos(a) * 0.62], [0, a, 0]).scale.set(0.55, 0.85, 1.1);
    }
    put(g, new THREE.CylinderGeometry(0.85, 0.95, 0.22, 24), M(darker(gear.ruff, 0.9), 0.8), [0, 4.0, 0]).scale.set(1, 1, 0.66);
  }
  if (gear.scarf) {
    const m = M(gear.scarf, 0.9);
    put(g, B(1.7, 0.36, 1.08), m, [0, 4.02, 0]);
    put(g, B(0.42, 1.0, 0.12), m, [0.42, 3.45, 0.56], [0, 0, 0.08]);
    for (let i = 0; i < 4; i++) put(g, B(0.08, 0.14, 0.1), m, [0.27 + i * 0.1, 2.88, 0.56]); // fringe
    // stripes on the hanging end
    for (const y of [3.2, 3.4]) put(g, B(0.43, 0.06, 0.13), M(darker(gear.scarf, 0.6)), [0.42, y, 0.56], [0, 0, 0.08]);
  }
  if (gear.backpack) {
    const m = M(gear.backpack, 0.8), d = M(darker(gear.backpack, 0.7), 0.8);
    put(g, B(1.6, 1.7, 0.6), m, [0, 3.0, -0.82]);
    put(g, B(1.3, 0.7, 0.25), d, [0, 2.55, -1.2]);                       // front pocket
    put(g, B(0.5, 0.12, 0.08), d, [0, 3.9, -0.82]);                       // handle
    for (const sx of [-1, 1]) {                                            // shoulder straps over the front
      put(g, B(0.22, 0.12, 1.1), d, [sx * 0.55, 4.02, -0.05]);
      strap(g, d, [sx * 0.55, 3.98], [sx * 0.62, 2.7], 0.22, 0.53);
    }
  }
  if (gear.satchel && !gear.armour) { // over armour: knightGear.ts draws it outside the plates
    const m = M(gear.satchel, 0.75), d = M(darker(gear.satchel, 0.7), 0.75);
    strap(g, d, [-0.8, 4.0], [0.75, 2.35], 0.18, 0.53);                   // across the chest
    strap(g, d, [-0.8, 4.0], [0.75, 2.35], 0.18, -0.53);                  // and the back
    put(g, B(0.18, 0.12, 1.08), d, [-0.8, 4.03, 0]);
    put(g, B(0.85, 0.6, 0.28), m, [0.55, 2.3, 0.66]);
    put(g, B(0.87, 0.3, 0.3), d, [0.55, 2.45, 0.67]);                     // flap
    put(g, B(0.12, 0.12, 0.05), M("#c8b070", 0.35, 0.6), [0.55, 2.3, 0.83]);
  }
  // ---------------------------------------------------------------- outfit pack 2 (2026-12-03)
  if (t.kind === "bomber") { // a thick ribbed collar ring
    const ring = put(g, new THREE.TorusGeometry(0.68, 0.11, 8, 20), M(t.trim ?? darker(t.color, 0.6), 0.9), [0, 4.02, -0.02], [Math.PI / 2, 0, 0]);
    ring.scale.set(1, 0.74, 1);
  }
  if (t.kind === "denim" || t.kind === "tracksuit") { // standing collar (fleece on the denim jacket)
    const m = M(t.kind === "denim" ? t.collar ?? "#efe4d0" : t.color, t.kind === "denim" ? 1 : 0.7);
    put(g, B(1.5, 0.3, 0.14), m, [0, 4.12, -0.38]);
    for (const sx of [-1, 1]) put(g, B(0.14, 0.3, 0.8), m, [sx * 0.72, 4.12, 0.02]);
    if (t.kind === "denim") for (const sx of [-1, 1]) put(g, B(0.46, 0.08, 0.4), m, [sx * 0.5, 4.04, 0.38], [0.45, 0, sx * -0.25]);
  }
  if (t.kind === "blazer" || t.kind === "waistcoat" || t.kind === "labCoat") for (const sx of [-1, 1]) put(g, B(0.3, 0.16, 0.5), M(t.kind === "labCoat" ? t.inner : t.shirt), [sx * 0.35, 4.03, 0.18], [0, 0, sx * 0.15]);
  if (t.kind === "waistcoat") { // 3D bow tie
    const m = M(t.bow, 0.6);
    for (const sx of [-1, 1]) put(g, new THREE.ConeGeometry(0.16, 0.3, 4), m, [sx * 0.15, 3.9, 0.56], [0, 0, sx * Math.PI / 2]);
    put(g, B(0.1, 0.12, 0.1), m, [0, 3.9, 0.58]);
  }
  if (t.kind === "chef") { // neckerchief knotted at the front over a standing band
    const m = M(t.scarf ?? "#c83a2a", 0.85);
    put(g, B(1.6, 0.22, 1.08), M(t.color, 0.8), [0, 4.06, 0]);
    put(g, B(1.4, 0.16, 1.1), m, [0, 3.95, 0]);
    put(g, new THREE.ConeGeometry(0.2, 0.42, 4), m, [0, 3.72, 0.56], [Math.PI, Math.PI / 4, 0]);
  }
  if (t.kind === "cardigan") { // a thick shawl collar rolling from the neck down into the V
    const m = M(darker(t.color, 0.9), 0.95);
    for (const sx of [-1, 1]) put(g, B(0.3, 1.0, 0.14), m, [sx * 0.34, 3.66, 0.55], [0.12, 0, sx * -0.42]);
    put(g, new THREE.TorusGeometry(0.5, 0.13, 6, 14, Math.PI), m, [0, 4.0, -0.02], [Math.PI / 2 + 0.1, 0, Math.PI]);
  }
  if (t.kind === "windbreaker") { // a stand-up collar, zip pull at the half zip
    const m = M(t.color, 0.6);
    put(g, B(1.3, 0.3, 0.08), m, [0, 4.1, 0.46]); for (const sx of [-1, 1]) put(g, B(0.08, 0.3, 0.9), m, [sx * 0.65, 4.1, 0.02]); put(g, B(1.3, 0.3, 0.08), m, [0, 4.1, -0.42]);
    put(g, B(0.08, 0.2, 0.05), M("#e8e4dc", 0.3, 0.5), [0, 3.85, 0.53]);
  }
  if (t.kind === "racerJacket") { // a ribbed band collar, open at the zip, with a snap tab
    const m = M(t.color2, 0.7);
    put(g, B(0.55, 0.26, 0.08), m, [-0.37, 4.1, 0.46]); put(g, B(0.38, 0.26, 0.08), m, [0.47, 4.1, 0.46]);
    for (const sx of [-1, 1]) put(g, B(0.08, 0.26, 0.9), m, [sx * 0.65, 4.1, 0.02]); put(g, B(1.3, 0.26, 0.08), m, [0, 4.1, -0.42]);
    put(g, B(0.22, 0.12, 0.05), M(t.stripe, 0.5), [0.2, 4.0, 0.52]); put(g, new THREE.CylinderGeometry(0.05, 0.05, 0.04, 10), M("#d8d4cc", 0.3, 0.7), [0.27, 4.0, 0.56], [Math.PI / 2, 0, 0]);
  }
  if (t.kind === "labCoat") { // lapels over the chest
    const m = M(darker(t.color, 0.94), 0.8);
    for (const sx of [-1, 1]) put(g, B(0.34, 0.9, 0.05), m, [sx * 0.42, 3.6, 0.53], [0, 0, sx * -0.38]);
  }
  if (gear.cape) {
    const c = gear.cape, m = M(c.color, 0.85), lin = M(c.lining ?? darker(c.color, 0.6), 0.85);
    const back = new THREE.Group(); back.position.set(0, 4.08, -0.58); back.rotation.x = 0.07; g.add(back);
    put(back, B(2.35, 3.3, 0.07), m, [0, -1.65, -0.04]);                 // cape, hanging from the shoulders
    put(back, B(2.25, 3.2, 0.03), lin, [0, -1.62, 0.02]);                // lining on the inside
    for (let i = 0; i < 4; i++) put(back, B(0.05, 3.0, 0.05), M(darker(c.color, 0.75)), [-0.84 + i * 0.56, -1.7, -0.09]); // folds
    put(g, B(2.3, 0.14, 0.62), m, [0, 4.07, -0.28]);                     // mantle over the shoulders
    const cl = M(c.clasp ?? "#d8b84a", 0.3, 0.7);
    for (const sx of [-1, 1]) put(g, new THREE.CylinderGeometry(0.1, 0.1, 0.06, 12), cl, [sx * 0.62, 3.96, 0.53], [Math.PI / 2, 0, 0]);
    put(g, B(1.1, 0.04, 0.04), cl, [0, 3.93, 0.55]);
  }
  if (gear.apron) { // 2026-12-07 (gnomes, zaiyh: Grandma's apron was a flat white panel): printed cloth, frilled hem, bow
    const tx = apronTex(gear.apron), m = new THREE.MeshStandardMaterial({ map: tx, bumpMap: tx, bumpScale: 3, roughness: 0.9 });
    const d = M(darker(gear.apron, 0.8), 0.9), trim = M(darker(gear.apron, 0.68), 0.85);
    put(g, B(1.5, 2.6, 0.05), m, [0, 2.55, 0.54]);                       // bib down over the thighs
    for (let i = 0; i < 8; i++) put(g, B(0.2, 0.14, 0.07), i % 2 ? d : trim, [-0.66 + i * 0.19, 1.2, 0.56], [0, 0, (i % 2 ? 1 : -1) * 0.12]); // frill
    put(g, B(2.06, 0.12, 1.06), d, [0, 2.75, 0]);                        // waist tie
    for (const sx of [-1, 1]) { // a bow at the back, ends hanging
      put(g, B(0.34, 0.22, 0.1), d, [sx * 0.2, 2.78, -0.58], [0, 0, sx * 0.35]);
      put(g, B(0.1, 0.5, 0.05), d, [sx * 0.12, 2.48, -0.56], [0, 0, sx * 0.15]);
    }
    for (const sx of [-1, 1]) strap(g, d, [sx * 0.7, 3.85], [sx * 0.45, 4.05], 0.12, 0.3);
    put(g, B(0.9, 0.42, 0.04), d, [0, 2.2, 0.58]);                       // front pocket
    put(g, B(0.04, 0.42, 0.05), m, [0, 2.2, 0.6]);
  }
  if (gear.stethoscope) { // tubing round the back of the neck, both ends down the chest, a silver chest piece
    const m = M(gear.stethoscope, 0.5), metal = M("#d8d8dc", 0.2, 0.8);
    put(g, new THREE.TorusGeometry(0.62, 0.06, 6, 18, Math.PI), m, [0, 4.02, -0.02], [Math.PI / 2, 0, Math.PI]);
    strap(g, m, [-0.6, 4.0], [-0.35, 3.1], 0.09, 0.56); strap(g, m, [0.6, 4.0], [0.2, 2.75], 0.09, 0.56);
    put(g, new THREE.CylinderGeometry(0.17, 0.17, 0.08, 14), metal, [0.2, 2.68, 0.6], [Math.PI / 2, 0, 0]);
    for (const x of [-0.35, -0.22]) put(g, new THREE.SphereGeometry(0.06, 8, 6), metal, [x, 3.08, 0.6]);
  }
  if (gear.sash) { // a broad band from the right shoulder to the left hip, with a rosette
    const m = M(gear.sash.color, 0.6);
    put(g, B(0.5, 2.6, 0.06), m, [0.05, 2.95, 0.55], [0, 0, -0.62]); put(g, B(0.5, 2.6, 0.06), m, [0.05, 2.95, -0.55], [0, 0, 0.62]);
    const ro = M(gear.sash.rosette ?? "#e8c04a", 0.35, 0.5);
    put(g, new THREE.CylinderGeometry(0.28, 0.28, 0.06, 12), ro, [-0.38, 3.55, 0.6], [Math.PI / 2, 0, 0]); put(g, new THREE.CylinderGeometry(0.14, 0.14, 0.07, 10), m, [-0.38, 3.55, 0.63], [Math.PI / 2, 0, 0]);
    for (const sx of [-1, 1]) put(g, B(0.12, 0.45, 0.04), ro, [-0.38 + sx * 0.1, 3.2, 0.6], [0, 0, sx * 0.25]);
  }
  if (gear.lanyard) {
    const m = M(gear.lanyard, 0.8);
    strap(g, m, [-0.42, 4.0], [0, 3.05], 0.09, 0.53); strap(g, m, [0.42, 4.0], [0, 3.05], 0.09, 0.53);
    put(g, B(0.46, 0.6, 0.03), M("#f2f2ee", 0.6), [0, 2.76, 0.56]);
    put(g, B(0.46, 0.14, 0.035), m, [0, 2.99, 0.565]);
    put(g, B(0.18, 0.2, 0.035), M("#9aa4b4", 0.6), [-0.1, 2.72, 0.567]);  // photo
    for (const y of [2.76, 2.68]) put(g, B(0.14, 0.025, 0.035), M("#6a6a6a"), [0.12, y, 0.567]);
  }
  pirateBody(def, g);
  knightBody(def, g);
  return g;
};

/** parts on one arm (arm space: box centre, y -1..1, front +z) */
export const buildArmGear = (def: CharacterDef, side: "L" | "R") => {
  const g = new THREE.Group(), gear = def.gear ?? {};
  if (gear.watch && side === "L") {
    put(g, B(1.05, 0.18, 1.05), M("#2a2a2e", 0.6), [0, -0.62, 0]);
    put(g, new THREE.CylinderGeometry(0.2, 0.2, 0.08, 16), M(gear.watch, 0.25, 0.7), [0.53, -0.62, 0], [0, 0, Math.PI / 2]);
    put(g, new THREE.CylinderGeometry(0.15, 0.15, 0.085, 16), M("#f2f0e8", 0.3), [0.54, -0.62, 0], [0, 0, Math.PI / 2]);
  }
  pirateArm(def, side, g);
  knightArm(def, side, g);
  return g;
};

/** parts on the head (hood up, headphones, goggles, beard, glasses) */
export const buildHeadGear = (def: CharacterDef) => {
  const g = new THREE.Group(), t = def.outfit.torso, gear = def.gear ?? {};
  if (hoodUp(def)) {
    // a hood shell around the head, open at the face, with a thick rim
    const m = M(t.color, 0.85);
    const shell = new THREE.SphereGeometry(0.78, 20, 12, Math.PI * 0.72, Math.PI * 1.56, 0, Math.PI * 0.62);
    const o = put(g, shell, m, [0, 0.62, -0.04], [0, 0, 0]);
    o.scale.set(1, 1.05, 1.08);
    (o.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide;
    put(g, new THREE.TorusGeometry(0.66, 0.09, 6, 20, Math.PI * 1.2), M(darker(t.color, 0.85)), [0, 0.62, 0.4], [0, 0, -Math.PI * 0.1]);
  }
  if (gear.headphones) {
    const m = M(gear.headphones, 0.45);
    put(g, new THREE.TorusGeometry(0.7, 0.06, 6, 20, Math.PI), m, [0, 0.66, 0], [0, 0, 0]);
    for (const sx of [-1, 1]) put(g, new THREE.CylinderGeometry(0.22, 0.22, 0.18, 14), m, [sx * 0.66, 0.6, 0], [0, 0, Math.PI / 2]);
  }
  if (gear.goggles) {
    put(g, new THREE.CylinderGeometry(0.64, 0.64, 0.12, 24, 1, true), M("#2a2624", 0.6), [0, 1.0, 0]).material = new THREE.MeshStandardMaterial({ color: "#2a2624", roughness: 0.6, side: THREE.DoubleSide });
    const lens = new THREE.MeshStandardMaterial({ color: gear.goggles, roughness: 0.1, metalness: 0.3, emissive: new THREE.Color(gear.goggles), emissiveIntensity: 0.15 });
    for (const sx of [-1, 1]) {
      put(g, new THREE.CylinderGeometry(0.17, 0.17, 0.14, 16), M("#3a3634", 0.5), [sx * 0.22, 1.02, 0.6], [Math.PI / 2 - 0.3, 0, 0]);
      put(g, new THREE.CylinderGeometry(0.13, 0.13, 0.15, 16), lens, [sx * 0.22, 1.03, 0.62], [Math.PI / 2 - 0.3, 0, 0]);
    }
  }
  if (gear.helmet) { // a vented cycling helmet: shell, stripe, vents, visor peak and a chin strap
    const h = gear.helmet, m = M(h.color, 0.35, 0.1);
    const shell = put(g, new THREE.SphereGeometry(0.8, 22, 10, 0, Math.PI * 2, 0, Math.PI * 0.52), m, [0, 0.98, -0.02]);
    shell.scale.set(1.02, 0.78, 1.14);
    const rim = put(g, new THREE.CylinderGeometry(0.82, 0.82, 0.1, 22, 1, true), M(darker(h.color, 0.55), 0.6), [0, 0.97, -0.02]);
    rim.scale.set(1.02, 1, 1.14); (rim.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide;
    if (h.stripe) put(g, B(0.22, 0.06, 1.7), M(h.stripe, 0.4), [0, 1.6, -0.04], [0.06, 0, 0]);
    const vent = M("#1a1a1e", 0.7);
    for (const sx of [-1, 1]) for (const k of [-1, 0, 1]) put(g, B(0.1, 0.06, 0.5), vent, [sx * 0.36, 1.48 - Math.abs(k) * 0.08, k * 0.42], [0, 0, sx * -0.45]);
    put(g, B(0.9, 0.05, 0.3), M(h.visor ?? darker(h.color, 0.4), 0.5), [0, 1.02, 0.92], [-0.18, 0, 0]);
    const st = M("#1e1e22", 0.8);
    for (const sx of [-1, 1]) put(g, B(0.06, 0.95, 0.08), st, [sx * 0.63, 0.5, 0.18], [0.2, 0, 0]);
    put(g, B(0.3, 0.12, 0.1), st, [0, 0.03, 0.5]);
  }
  if (gear.cowboyHat) { // sits low on the head: brim at the brow line, a squared crown that encloses the head top, a dent
    const h = gear.cowboyHat, m = M(h.color, 0.85), k = h.brim ?? 1, y0 = 1.02;
    const brim = put(g, new THREE.CylinderGeometry(1.2 * k, 1.24 * k, 0.09, 28), m, [0, y0, 0.04]);
    brim.scale.set(1, 1, 1.08);
    for (const sx of [-1, 1]) put(g, B(0.4 * k, 0.08, 1.85 * k), m, [sx * 1.05 * k, y0 + 0.13, 0.04], [0, 0, sx * 0.5]); // sides curled up
    put(g, B(0.9 * k, 0.08, 0.36 * k), m, [0, y0 - 0.03, 1.22 * k], [0.12, 0, 0]);                                    // front dips a little
    // crown: a square frustum (4-sided cylinder turned 45 degrees), wider than the head box so its corners stay inside
    const crown = put(g, new THREE.CylinderGeometry(0.66, 0.98, 0.72, 4), m, [0, y0 + 0.38, -0.02], [0, Math.PI / 4, 0]);
    crown.scale.set(1, 1, 1.06);
    put(g, B(0.13, 0.05, 0.72), M(darker(h.color, 0.6), 0.9), [0, y0 + 0.74, -0.02]); // the dent along the top
    if (h.band) { const b = put(g, new THREE.CylinderGeometry(0.95, 1.0, 0.16, 4), M(h.band, 0.6), [0, y0 + 0.12, -0.02], [0, Math.PI / 4, 0]); b.scale.set(1, 1, 1.06); }
  }
  if (gear.bowler) { // a round crown with a narrow rolled brim and a ribbon band
    const m = M(gear.bowler, 0.55), y0 = 1.02;
    const brim = put(g, new THREE.CylinderGeometry(0.98, 1.0, 0.08, 28), m, [0, y0, 0.02]); brim.scale.set(1, 1, 1.08);
    for (const sx of [-1, 1]) put(g, B(0.18, 0.08, 1.6), m, [sx * 0.92, y0 + 0.06, 0.02], [0, 0, sx * 0.6]);
    const crown = put(g, new THREE.SphereGeometry(0.86, 22, 12, 0, Math.PI * 2, 0, Math.PI / 2), m, [0, y0, 0]); crown.scale.set(1, 0.86, 1.06);
    const band = put(g, new THREE.CylinderGeometry(0.87, 0.87, 0.14, 24, 1, true), M(darker(gear.bowler, 0.5), 0.6), [0, y0 + 0.1, 0]); band.scale.set(1, 1, 1.06);
    (band.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide;
  }
  if (gear.bandHat) { // marching-band shako: tall flat-topped crown, shiny black peak, gold plate and cords, a plume, chin strap
    const b = gear.bandHat, m = M(b.color, 0.7), gold = M(b.trim ?? "#d8a838", 0.35, 0.6), y0 = 1.1, H = 0.9;
    const crown = put(g, new THREE.CylinderGeometry(0.8, 0.72, H, 24), m, [0, y0 + H / 2, -0.02]); crown.scale.set(1, 1, 1.06);
    put(g, new THREE.CylinderGeometry(0.81, 0.81, 0.06, 24), gold, [0, y0 + H, -0.02]);               // gold top rim
    put(g, new THREE.CylinderGeometry(0.75, 0.75, 0.1, 24, 1, true), gold, [0, y0 + 0.08, -0.02]);    // gold band at the base
    const peak = put(g, B(1.2, 0.06, 0.5), M(b.peak ?? "#16161a", 0.25), [0, y0 + 0.02, 0.8], [-0.12, 0, 0]);   // tipped up so the brows stay visible   // starts outside the head (r 0.62)
    peak.castShadow = true;
    put(g, B(0.42, 0.46, 0.06), gold, [0, y0 + 0.5, 0.8]);                                                // front plate
    for (const sx of [-1, 1]) put(g, B(0.7, 0.04, 0.04), gold, [sx * 0.2, y0 + 0.3, 0.79], [0, 0, sx * 0.35]); // cords
    put(g, new THREE.CylinderGeometry(0.05, 0.05, 0.4, 8), gold, [0, y0 + H + 0.2, 0.3]);                 // plume holder
    const pl = put(g, new THREE.SphereGeometry(0.24, 12, 10), M(b.plume ?? "#f4f2ee", 0.95), [0, y0 + H + 0.55, 0.3]); pl.scale.set(0.8, 1.7, 0.8);
    for (const sx of [-1, 1]) put(g, B(0.04, 1.05, 0.04), M("#16161a", 0.4), [sx * 0.62, 0.45, 0.22], [0.12, 0, sx * 0.06]);
  }
  if (gear.partyHat) { // a striped paper cone on top of the hair, a pompom, a thin elastic under the chin
    const p = gear.partyHat, hat = new THREE.Group(), n = 5, H = 1.15, R = 0.46;
    hat.position.set(0, 1.3, 0); hat.rotation.z = -(p.tilt ?? 0.18); g.add(hat);
    for (let i = 0; i < n; i++) { // stacked frustums, alternating colour = stripe bands
      const r0 = R * (1 - i / n), r1 = R * (1 - (i + 1) / n);
      put(hat, new THREE.CylinderGeometry(r1, r0, H / n, 20), M(i % 2 && p.stripe ? p.stripe : p.color, 0.6), [0, (i + 0.5) * H / n, 0]);
    }
    put(hat, new THREE.SphereGeometry(0.17, 12, 8), M(p.pompom ?? p.stripe ?? "#f4f2ee", 0.95), [0, H + 0.06, 0]);
    for (const sx of [-1, 1]) put(g, B(0.03, 1.3, 0.03), M("#e8e4dc", 0.8), [sx * 0.6, 0.45, 0.2], [0.1, 0, sx * 0.08]);
  }
  if (gear.gnomeHat) { // a felt cone pulled down to the brows (starts outside the head's r 0.6), the top half flopping forward
    const p = gear.gnomeHat, m = M(p.color, 0.6), n = 5, H = 1.9 * (p.height ?? 1), R = 0.7, h = H / n;
    let seg: THREE.Object3D = new THREE.Group(); seg.position.set(0, 0.98, -0.02); g.add(seg);
    for (let i = 0; i < n; i++) {
      const r0 = R * (1 - i / n), r1 = Math.max(R * (1 - (i + 1) / n), 0.03);
      put(seg, new THREE.CylinderGeometry(r1, r0, h, 20), m, [0, h / 2, 0]);
      const bend = i >= 2 && i < n - 1;
      if (bend) put(seg, new THREE.SphereGeometry(r1 * 0.97, 14, 8), m, [0, h, 0]); // hides the gap at each bend
      const next = new THREE.Group(); next.position.set(0, h, 0); next.rotation.x = bend ? (p.flop ?? 0.3) : 0;
      seg.add(next); seg = next;
    }
    put(g, new THREE.TorusGeometry(0.69, 0.08, 8, 28), M(p.brim ?? darker(p.color, 0.78), 0.65), [0, 1.0, -0.02], [Math.PI / 2, 0, 0]);
  }
  if (gear.bonnet) { // a cloth bonnet: a shell over the back and top of the head, a stiff brim round the face, a bow
    const b = gear.bonnet, m = M(b.color, 0.9);
    const shell = put(g, new THREE.SphereGeometry(0.82, 20, 12, Math.PI * 0.75, Math.PI * 1.5, 0, Math.PI * 0.72), m, [0, 0.66, -0.02]);
    shell.scale.set(1, 1.08, 1.1); (shell.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide;
    const rim = put(g, new THREE.TorusGeometry(0.8, 0.14, 6, 22, Math.PI * 1.25), m, [0, 0.62, 0.42], [0, 0, -Math.PI * 0.125]);
    rim.scale.set(1.08, 1.12, 1);
    put(g, B(0.08, 0.12, 0.08), m, [0, 0.02, 0.6]);
    const rb = M(b.ribbon ?? darker(b.color, 0.6), 0.7);
    for (const sx of [-1, 1]) { put(g, B(0.22, 0.14, 0.06), rb, [sx * 0.13, 0.0, 0.62], [0, 0, sx * 0.3]); put(g, B(0.06, 0.32, 0.05), rb, [sx * 0.07, -0.18, 0.62], [0, 0, sx * 0.15]); }
  }
  if (gear.headband) { // a band round the forehead, over the hair
    const hb = put(g, new THREE.CylinderGeometry(0.69, 0.69, 0.16, 24, 1, true), M(gear.headband, 0.9), [0, 0.98, 0]);
    (hb.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide;
  }
  if (gear.earplugs) { // foam earplugs poking out of both ears (added 2026-12-08, "sunrise": Dad's callback)
    const m = M(gear.earplugs, 0.9);
    for (const sx of [-1, 1]) put(g, new THREE.CylinderGeometry(0.09, 0.11, 0.2, 10), m, [sx * 0.66, 0.55, 0.05], [0, 0, Math.PI / 2]);
  }
  if (gear.glasses) {
    const m = M(gear.glasses, 0.4, 0.3);
    for (const sx of [-1, 1]) put(g, new THREE.TorusGeometry(0.15, 0.025, 6, 18), m, [sx * 0.2, 0.67, 0.62]);
    put(g, B(0.12, 0.03, 0.03), m, [0, 0.69, 0.63]);
    for (const sx of [-1, 1]) put(g, B(0.03, 0.03, 0.62), m, [sx * 0.36, 0.69, 0.32]);
  }
  if (gear.beard) {
    const m = new THREE.MeshStandardMaterial({ color: gear.beard.color, roughness: 0.9, flatShading: true });
    const st = gear.beard.style;
    if (st === "full") {
      put(g, B(0.9, 0.36, 0.36), m, [0, 0.13, 0.44]);                     // chin block below the mouth
      put(g, new THREE.ConeGeometry(0.32, 0.4, 4), m, [0, -0.08, 0.46], [Math.PI, Math.PI / 4, 0]);
      for (const sx of [-1, 1]) put(g, B(0.2, 0.62, 0.9), m, [sx * 0.52, 0.36, 0.05]); // along the jaw to the ears
      put(g, B(0.5, 0.09, 0.12), m, [0, 0.37, 0.6]);                       // moustache
    } else if (st === "gnome") { // the mouth (y ~0.18) stays visible: beard below the chin and along the jaw, moustache wings above it
      for (const sx of [-1, 1]) put(g, B(0.18, 0.5, 0.7), m, [sx * 0.55, 0.22, 0.15]);
      put(g, B(1.0, 0.3, 0.5), m, [0, -0.1, 0.38]);
      put(g, new THREE.ConeGeometry(0.5, 1.0, 4), m, [0, -0.72, 0.46], [Math.PI, Math.PI / 4, 0]);
      for (const sx of [-1, 1]) put(g, B(0.26, 0.08, 0.1), m, [sx * 0.15, 0.34, 0.61], [0, 0, sx * 0.25]);
    } else if (st === "moustache") {
      put(g, B(0.46, 0.09, 0.12), m, [0, 0.37, 0.6]);
      for (const sx of [-1, 1]) put(g, B(0.14, 0.08, 0.1), m, [sx * 0.27, 0.33, 0.58], [0, 0, sx * 0.4]);
    } else if (st === "goatee") {
      put(g, B(0.3, 0.26, 0.2), m, [0, 0.1, 0.52]);
      put(g, B(0.38, 0.08, 0.12), m, [0, 0.37, 0.6]);
    } else {
      // stubble: a speckled dark shell over the jaw
      const c = document.createElement("canvas"); c.width = c.height = 128; const x = c.getContext("2d")!;
      for (let i = 0; i < 1500; i++) { x.fillStyle = gear.beard.color; x.globalAlpha = 0.5; x.fillRect((i * 53) % 128, (i * 97) % 128, 2, 2); }
      const tx = new THREE.CanvasTexture(c);
      put(g, new THREE.CylinderGeometry(0.61, 0.58, 0.36, 24, 1, true, -Math.PI * 0.45, Math.PI * 0.9), new THREE.MeshStandardMaterial({ map: tx, transparent: true, depthWrite: false, roughness: 1 }), [0, 0.18, 0]);
    }
  }
  pirateHead(def, g);
  knightHead(def, g);
  return g;
};

/** parts on one leg: 3D shoes, cargo pockets */
export const buildLegGear = (def: CharacterDef, side: "L" | "R") => {
  const g = new THREE.Group(), legs = def.outfit.legs, sx = side === "L" ? 1 : -1;
  const shoe = legs.shoes ?? "#0c0a0e", sole = legs.sole ?? "#f2efe8";
  if (legs.shoeStyle === "sneaker") {
    put(g, B(1.0, 0.36, 1.18), M(shoe, 0.7), [0, -1.8, 0.1]);
    put(g, B(1.04, 0.13, 1.26), M(sole, 0.6), [0, -1.94, 0.11]);
    put(g, B(1.02, 0.18, 0.2), M(sole, 0.6), [0, -1.86, 0.66]);           // toe cap
    for (let i = 0; i < 3; i++) put(g, B(0.5, 0.04, 0.05), M(sole, 0.6), [0, -1.66 + i * 0.0, 0.25 + i * 0.13], [0.5, 0, 0]); // laces
    put(g, B(0.04, 0.2, 0.55), M(sole, 0.6), [sx * 0.51, -1.78, 0.05], [0, 0, 0]);                                            // side stripe
  } else if (legs.shoeStyle === "boot") {
    put(g, B(1.06, 0.62, 1.16), M(shoe, 0.75), [0, -1.68, 0.06]);
    put(g, B(1.1, 0.16, 1.24), M(darker(shoe, 0.5), 0.8), [0, -1.93, 0.08]);
    put(g, B(1.08, 0.1, 1.18), M(darker(shoe, 0.7), 0.6), [0, -1.38, 0.06]); // cuff
  }
  if (legs.shoeStyle === "wellies") {
    // glossy rubber rain boots up to mid-shin, with a darker sole, a toe bump and a pull tab
    const m = M(shoe, 0.22), d = M(darker(shoe, 0.55), 0.6);
    put(g, B(1.08, 1.05, 1.1), m, [0, -1.47, 0.02]);
    put(g, B(1.12, 0.1, 1.16), M(darker(shoe, 0.8), 0.25), [0, -0.98, 0.02]);   // rolled top
    put(g, B(1.1, 0.24, 0.5), m, [0, -1.85, 0.62]);                               // toe
    put(g, B(1.14, 0.14, 1.32), d, [0, -1.95, 0.12]);                             // sole
    put(g, B(0.3, 0.3, 0.06), d, [0, -0.86, -0.56]);                              // pull tab at the back
    put(g, B(0.04, 0.5, 0.5), M(darker(shoe, 1.25), 0.2), [sx * 0.55, -1.5, 0.15]); // side shine
  } else if (legs.shoeStyle === "hightop") {
    put(g, B(1.04, 0.78, 1.18), M(shoe, 0.7), [0, -1.6, 0.08]);
    put(g, B(1.08, 0.14, 1.26), M(sole, 0.6), [0, -1.94, 0.1]);
    put(g, B(1.06, 0.2, 0.22), M(sole, 0.6), [0, -1.84, 0.62]);              // toe cap
    put(g, B(1.08, 0.12, 1.1), M(darker(shoe, 0.7), 0.8), [0, -1.22, 0.02]); // padded ankle collar
    for (let i = 0; i < 5; i++) put(g, B(0.5, 0.04, 0.05), M(sole, 0.6), [0, -1.32 - i * 0.1, 0.62 - i * 0.0], [0, 0, 0]); // laces up the front
    put(g, new THREE.CylinderGeometry(0.17, 0.17, 0.04, 14), M(sole, 0.5), [sx * 0.53, -1.45, -0.1], [0, 0, Math.PI / 2]); // ankle patch
  } else if (legs.shoeStyle === "sandal") {
    const m = M(shoe, 0.7);
    put(g, B(1.06, 0.12, 1.24), M(darker(shoe, 0.75), 0.8), [0, -1.95, 0.1]);
    for (const z of [0.15, 0.45]) put(g, B(1.06, 0.07, 0.14), m, [0, -1.86, z]);
    put(g, B(1.04, 0.07, 1.04), m, [0, -1.72, 0]);
  } else if (legs.shoeStyle === "loafer") {
    const m = M(shoe, 0.35);
    put(g, B(1.02, 0.3, 1.2), m, [0, -1.82, 0.1]);
    put(g, B(1.06, 0.1, 1.26), M(darker(shoe, 0.5), 0.7), [0, -1.95, 0.11]);
    put(g, B(1.04, 0.06, 0.24), M(darker(shoe, 0.7), 0.4), [0, -1.67, 0.3]);  // saddle strap
    put(g, B(0.26, 0.065, 0.06), M("#1a1410"), [0, -1.67, 0.3]);               // its slot
  } else if (legs.shoeStyle === "clog") {
    put(g, B(1.06, 0.42, 1.2), M(shoe, 0.6), [0, -1.72, 0.1]);
    put(g, B(1.1, 0.2, 1.28), M("#b8844a", 0.7), [0, -1.92, 0.12]);
    put(g, B(1.08, 0.2, 0.3), M(shoe, 0.6), [0, -1.78, 0.62]);
  }
  if (legs.style === "cargo") {
    const m = M(darker(legs.color, 0.88), 0.85);
    put(g, B(0.1, 0.55, 0.6), m, [sx * 0.52, -0.95, 0]);
    put(g, B(0.12, 0.16, 0.62), M(darker(legs.color, 0.75)), [sx * 0.53, -0.7, 0]);
  }
  pirateLeg(def, g);
  knightLeg(def, g);
  return g;
};


/** cloth for 3D skirts: base colour, optional print, soft vertical folds (or crisp pleats) and a stitched hem */
const skirtCloth = (color: string, opts: { print?: string; color2?: string; pleats?: number; stripe?: string } = {}) => {
  const c = document.createElement("canvas"); c.width = 512; c.height = 256; const x = c.getContext("2d")!;
  x.fillStyle = color; x.fillRect(0, 0, 512, 256);
  const c2 = opts.color2 ?? "#f2efe8";
  if (opts.print === "dots") { x.fillStyle = c2; for (let y = 10; y < 256; y += 32) for (let u = (y / 32) % 2 ? 16 : 0; u < 512; u += 32) { x.beginPath(); x.arc(u, y, 5, 0, Math.PI * 2); x.fill(); } }
  if (opts.print === "gingham") { x.globalAlpha = 0.45; x.fillStyle = c2; for (let i = 0; i < 32; i++) { x.fillRect(i * 32, 0, 16, 256); } for (let i = 0; i < 16; i++) x.fillRect(0, i * 32, 512, 16); x.globalAlpha = 1; }
  // the skirt stretches this texture about 2.6x sideways round the hem, so flowers are drawn squeezed by SQ and packed closer
  // (2026-12-07, gnomes: they read as wide yellow blobs); petals with gaps, a contrasting centre, two leaves
  const SQ = 0.38;
  if (opts.print === "flowers") for (let y = 18; y < 256; y += 44) for (let u = (y / 44) % 2 ? 9 : 0; u < 512; u += 18) {
    x.save(); x.translate(u, y); x.scale(SQ, 1);
    x.fillStyle = "rgba(0,0,0,0.3)"; for (const s of [-1, 1]) { x.beginPath(); x.ellipse(s * 13, 11, 7, 2.8, s * 0.6, 0, Math.PI * 2); x.fill(); }
    x.fillStyle = c2; for (let k = 0; k < 5; k++) { const a = (k / 5) * Math.PI * 2 + (u + y) % 6; x.beginPath(); x.ellipse(Math.cos(a) * 8, Math.sin(a) * 8, 6, 3.6, a, 0, Math.PI * 2); x.fill(); }
    x.fillStyle = darker(c2, 0.5); x.beginPath(); x.arc(0, 0, 3.8, 0, Math.PI * 2); x.fill();
    x.restore();
  }
  const n = opts.pleats ?? 12;
  for (let i = 0; i < n; i++) { // a fold: dark on one side, light on the other
    const u = (i / n) * 512, w = 512 / n, gd = x.createLinearGradient(u, 0, u + w, 0);
    if (opts.pleats) { gd.addColorStop(0, "rgba(255,255,255,0.12)"); gd.addColorStop(0.85, "rgba(0,0,0,0.05)"); gd.addColorStop(1, "rgba(0,0,0,0.35)"); }
    else { gd.addColorStop(0, "rgba(0,0,0,0)"); gd.addColorStop(0.5, "rgba(0,0,0,0.16)"); gd.addColorStop(0.75, "rgba(255,255,255,0.1)"); gd.addColorStop(1, "rgba(0,0,0,0)"); }
    x.fillStyle = gd; x.fillRect(u, 0, w, 256);
  }
  if (opts.stripe) { x.fillStyle = opts.stripe; x.fillRect(0, 200, 512, 8); x.fillRect(0, 60, 512, 5); }
  x.save(); x.setLineDash([6, 5]); x.strokeStyle = "rgba(0,0,0,0.3)"; x.lineWidth = 2; x.beginPath(); x.moveTo(0, 244); x.lineTo(512, 244); x.stroke(); x.restore();
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return new THREE.MeshStandardMaterial({ map: t, roughness: 0.85, side: THREE.DoubleSide });
};
/** a skirt flaring out from the waist (static: it hides the tops of the legs). Also the long skirt of a dress, a pleated
 *  school skirt, a tunic's flaps and a lab coat's tails (added 2026-12-03). */
export const buildSkirt = (def: CharacterDef) => {
  const g = new THREE.Group(), t = def.outfit.torso;
  pirateSkirt(def, g);
  if (t.kind === "dress") {
    const geo = new THREE.CylinderGeometry(1.1, 1.65, 1.6, 16, 1, true); geo.scale(1, 1, 0.62);
    put(g, geo, skirtCloth(t.color, { print: t.pattern, color2: t.color2, pleats: undefined }), [0, 1.3, 0]);
    const hem = new THREE.CylinderGeometry(1.66, 1.68, 0.14, 16, 1, true); hem.scale(1, 1, 0.62);
    (put(g, hem, M(t.sash ?? darker(t.color, 0.7), 0.85), [0, 0.55, 0]).material as THREE.MeshStandardMaterial).side = THREE.DoubleSide;
    return g;
  }
  if (t.kind === "tunic") { // flaps over the hips with a trimmed hem
    const m = M(t.color, 0.85), tr = M(t.trim, 0.8);
    for (const z of [0.54, -0.54]) { put(g, B(2.04, 0.75, 0.06), m, [0, 1.66, z]); put(g, B(2.06, 0.1, 0.07), tr, [0, 1.32, z]); }
    for (const sx of [-1, 1]) { put(g, B(0.06, 0.75, 1.1), m, [sx * 1.03, 1.66, 0]); put(g, B(0.07, 0.1, 1.12), tr, [sx * 1.04, 1.32, 0]); }
  }
  if (t.kind === "labCoat") { // the coat's tails to above the knee, open at the front
    const m = M(t.color, 0.8);
    put(g, B(2.06, 1.15, 0.06), m, [0, 1.45, -0.54]);
    for (const sx of [-1, 1]) { put(g, B(0.62, 1.15, 0.06), m, [sx * 0.72, 1.45, 0.54]); put(g, B(0.06, 1.15, 1.1), m, [sx * 1.04, 1.45, 0]); }
    put(g, B(0.08, 1.15, 0.07), M(darker(t.color, 0.85)), [0, 1.45, -0.56]);  // back vent
  }
  const legs = def.outfit.legs;
  if (legs.style === "pleated") { // a short pleated skirt (school uniform): 16 crisp pleats
    const geo = new THREE.CylinderGeometry(1.08, 1.4, 0.95, 16, 1, true); geo.scale(1, 1, 0.6);
    put(g, geo, skirtCloth(legs.color, { pleats: 16, stripe: legs.stripe }), [0, 1.6, 0]);
    put(g, B(2.04, 0.14, 1.04), M(legs.color, 0.85), [0, 2.06, 0]);                         // waistband
    return g;
  }
  if (legs.style !== "skirt") return g;
  const m = M(def.outfit.legs.color, 0.85);
  const geo = new THREE.CylinderGeometry(0.8, 1.25, 1.2, 4, 1, true).rotateY(Math.PI / 4);
  geo.scale(1.4, 1, 0.82);
  const o = put(g, geo, m, [0, 1.48, 0]);
  (o.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide;
  for (let i = 0; i < 8; i++) { const a = (i / 8) * Math.PI * 2; put(g, B(0.04, 1.1, 0.04), M(darker(def.outfit.legs.color, 0.75)), [Math.sin(a) * 1.15, 1.45, Math.cos(a) * 0.82], [Math.cos(a) * 0.3, 0, -Math.sin(a) * 0.3]); } // pleats
  return g;
};
