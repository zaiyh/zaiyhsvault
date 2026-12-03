// 3D clothing parts and accessories (added 2026-12-03 for more detailed characters): hoods, collars, 3D shoes,
// cargo pockets, skirts, backpacks, satchels, scarves, belts, headphones, goggles, beards and glasses.
// Spaces: "body" = the avatar's lean group (torso y 2..4, front face z 0.5), "head" = head space (chin y 0, top 1.2,
// radius 0.6, eyes at y 0.67, x +-0.2), "leg" = a hip group (leg box y -2..0, front z 0.5).
import * as THREE from "three";
import type { CharacterDef } from "../../schema/cast";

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

export const hoodUp = (def: CharacterDef) => def.outfit.torso.kind === "hoodie" && def.outfit.torso.hood === "up";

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
  if (gear.satchel) {
    const m = M(gear.satchel, 0.75), d = M(darker(gear.satchel, 0.7), 0.75);
    strap(g, d, [-0.8, 4.0], [0.75, 2.35], 0.18, 0.53);                   // across the chest
    strap(g, d, [-0.8, 4.0], [0.75, 2.35], 0.18, -0.53);                  // and the back
    put(g, B(0.18, 0.12, 1.08), d, [-0.8, 4.03, 0]);
    put(g, B(0.85, 0.6, 0.28), m, [0.55, 2.3, 0.66]);
    put(g, B(0.87, 0.3, 0.3), d, [0.55, 2.45, 0.67]);                     // flap
    put(g, B(0.12, 0.12, 0.05), M("#c8b070", 0.35, 0.6), [0.55, 2.3, 0.83]);
  }
  return g;
};

/** parts on the head (hood up, headphones, goggles, beard, glasses) */
export const buildHeadGear = (def: CharacterDef) => {
  const g = new THREE.Group(), t = def.outfit.torso, gear = def.gear ?? {};
  if (hoodUp(def) && t.kind === "hoodie") {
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
  } else if (legs.style === "cargo") {
    const m = M(darker(legs.color, 0.88), 0.85);
    put(g, B(0.1, 0.55, 0.6), m, [sx * 0.52, -0.95, 0]);
    put(g, B(0.12, 0.16, 0.62), M(darker(legs.color, 0.75)), [sx * 0.53, -0.7, 0]);
  }
  return g;
};

/** a skirt flaring out from the waist (static: it hides the tops of the legs) */
export const buildSkirt = (def: CharacterDef) => {
  const g = new THREE.Group();
  if (def.outfit.legs.style !== "skirt") return g;
  const m = M(def.outfit.legs.color, 0.85);
  const geo = new THREE.CylinderGeometry(0.8, 1.25, 1.2, 4, 1, true).rotateY(Math.PI / 4);
  geo.scale(1.4, 1, 0.82);
  const o = put(g, geo, m, [0, 1.48, 0]);
  (o.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide;
  for (let i = 0; i < 8; i++) { const a = (i / 8) * Math.PI * 2; put(g, B(0.04, 1.1, 0.04), M(darker(def.outfit.legs.color, 0.75)), [Math.sin(a) * 1.15, 1.45, Math.cos(a) * 0.82], [Math.cos(a) * 0.3, 0, -Math.sin(a) * 0.3]); } // pleats
  return g;
};
