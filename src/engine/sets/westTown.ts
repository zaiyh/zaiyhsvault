// "westTown" (added 2026-12-05 for "sheriff"): a dusty 1880s Wild West main street, dressed for close inspection.
// Layout: the dirt street runs along X through the origin (clear for actors from z -8 to +8). Plank boardwalks with
// awnings run along both sides (z -9..-13 and +9..+13), and false-front wooden buildings stand behind them, the far
// row facing +Z, the near row facing -Z, so both reverse angles show a dressed street. Buildings carry painted signs
// (SALOON, JAIL, SHERIFF, BANK ...). Dressing: hitching rails, barrels, crates, wagon wheels, a water trough, cacti,
// a water tower and windmill, and red mesas in the distance on every side.
// Params: night (lit windows, no clouds), seed, nearRow (default true: the row of buildings at +Z), mesas (default true),
// trough (default true: the water trough by the jail at x 6, z -7.4), clouds (default 5).
import * as THREE from "three";
import { makeRng, type Rng } from "../tex/pocRng";

export type WestTownParams = { night?: boolean; seed?: number; nearRow?: boolean; mesas?: boolean; trough?: boolean; clouds?: number };

const M = (color: string, rough = 0.85, metal = 0) => new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: metal });
const shade = (hex: string, k: number) => "#" + new THREE.Color(hex).multiplyScalar(k).getHexString();
const box = (p: THREE.Object3D, w: number, h: number, d: number, m: THREE.Material | THREE.Material[], x: number, y: number, z: number, ry = 0) => {
  const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y + h / 2, z); o.rotation.y = ry; o.castShadow = true; o.receiveShadow = true; p.add(o); return o;
};
const cyl = (p: THREE.Object3D, r0: number, r1: number, h: number, m: THREE.Material, x: number, y: number, z: number, seg = 12) => {
  const o = new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), m); o.position.set(x, y + h / 2, z); o.castShadow = true; o.receiveShadow = true; p.add(o); return o;
};
const mk = (w: number, h: number) => { const c = document.createElement("canvas"); c.width = w; c.height = h; return { c, g: c.getContext("2d")! }; };
const tex = (c: HTMLCanvasElement, repeat: [number, number] = [1, 1], srgb = true) => {
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...repeat); t.anisotropy = 8;
  if (srgb) t.colorSpace = THREE.SRGBColorSpace; return t;
};
const speck = (g: CanvasRenderingContext2D, w: number, h: number, r: Rng, n: number, a: number) => {
  for (let i = 0; i < n; i++) { g.fillStyle = r() < 0.55 ? `rgba(0,0,0,${a * (0.5 + r())})` : `rgba(255,255,255,${a * 0.7 * r()})`; const s = 1 + r() * 2.5; g.fillRect(r() * w, r() * h, s, s); }
};

// ---------------------------------------------------------------- surfaces
/** packed dirt (one canvas = 16 x 16 studs): sandy base, darker blotches, wheel ruts along X, hoof prints, pebbles */
const dirtMat = (seed: number, night: boolean) => {
  const S = 1024, { c, g } = mk(S, S), r = makeRng(seed);
  g.fillStyle = "#b08a5e"; g.fillRect(0, 0, S, S);
  for (let i = 0; i < 90; i++) {
    const x = r() * S, y = r() * S, rad = 30 + r() * 120, gr = g.createRadialGradient(x, y, 0, x, y, rad);
    gr.addColorStop(0, r() < 0.5 ? "rgba(90,60,35,0.22)" : "rgba(220,190,140,0.2)"); gr.addColorStop(1, "rgba(0,0,0,0)");
    g.fillStyle = gr; g.fillRect(x - rad, y - rad, rad * 2, rad * 2);
  }
  for (const y of [S * 0.3, S * 0.38, S * 0.62, S * 0.7]) { // ruts
    g.strokeStyle = "rgba(70,48,28,0.28)"; g.lineWidth = 10; g.beginPath(); g.moveTo(0, y);
    for (let x = 0; x <= S; x += 64) g.lineTo(x, y + Math.sin(x * 0.01 + y) * 4); g.stroke();
  }
  for (let i = 0; i < 160; i++) { // hoof prints
    const x = r() * S, y = r() * S; g.strokeStyle = "rgba(60,40,24,0.3)"; g.lineWidth = 3;
    g.beginPath(); g.arc(x, y, 6, Math.PI * 0.15, Math.PI * 1.85); g.stroke();
  }
  speck(g, S, S, r, 9000, 0.12);
  for (let i = 0; i < 400; i++) { g.fillStyle = `rgba(${150 + r() * 60},${130 + r() * 50},${100 + r() * 40},0.9)`; g.beginPath(); g.arc(r() * S, r() * S, 1.5 + r() * 3, 0, Math.PI * 2); g.fill(); }
  const t = tex(c, [15, 5]);
  return new THREE.MeshStandardMaterial({ map: t, roughness: 1, color: night ? "#8a8aa0" : "#ffffff" });
};

/** weathered boards (vertical for walls, horizontal for decks): paint colour, gaps, grain, peeling */
const plankCache = new Map<string, THREE.MeshStandardMaterial>();
const planks = (paint: string, seed: number, vertical: boolean, repeat: [number, number]) => {
  const key = [paint, seed, vertical, repeat.join(",")].join("|");
  const hit = plankCache.get(key); if (hit) return hit;
  const S = 512, { c, g } = mk(S, S), r = makeRng(seed), n = 8, w = S / n;
  for (let i = 0; i < n; i++) {
    g.fillStyle = shade(paint, 0.85 + r() * 0.3); vertical ? g.fillRect(i * w, 0, w, S) : g.fillRect(0, i * w, S, w);
    for (let k = 0; k < 14; k++) { // grain lines
      g.strokeStyle = `rgba(0,0,0,${0.05 + r() * 0.08})`; g.lineWidth = 1; g.beginPath();
      const o = i * w + r() * w; vertical ? (g.moveTo(o, 0), g.lineTo(o + (r() - 0.5) * 6, S)) : (g.moveTo(0, o), g.lineTo(S, o + (r() - 0.5) * 6)); g.stroke();
    }
    g.fillStyle = "rgba(20,12,6,0.65)"; vertical ? g.fillRect(i * w, 0, 3, S) : g.fillRect(0, i * w, S, 3); // gap
    for (let k = 0; k < 3; k++) { g.fillStyle = "rgba(25,18,10,0.7)"; const y = r() * S; vertical ? g.fillRect(i * w + w / 2 - 2, y, 4, 4) : g.fillRect(y, i * w + w / 2 - 2, 4, 4); } // nails
  }
  for (let i = 0; i < 40; i++) { g.fillStyle = `rgba(120,90,60,${0.25 + r() * 0.3})`; g.fillRect(r() * S, r() * S, 6 + r() * 30, 3 + r() * 10); } // bare wood where paint peeled
  speck(g, S, S, r, 2500, 0.1);
  const m = new THREE.MeshStandardMaterial({ map: tex(c, repeat), roughness: 0.92 });
  plankCache.set(key, m);
  return m;
};

/** a painted sign board */
const signMat = (text: string, bg: string, fg: string, w: number, h: number) => {
  const W = 1024, H = Math.round((W * h) / w), { c, g } = mk(W, H);
  g.fillStyle = bg; g.fillRect(0, 0, W, H);
  g.strokeStyle = fg; g.lineWidth = H * 0.05; g.strokeRect(H * 0.08, H * 0.08, W - H * 0.16, H - H * 0.16);
  g.fillStyle = fg; g.textAlign = "center"; g.textBaseline = "middle";
  let size = H * 0.62; g.font = `bold ${size}px Georgia, 'Times New Roman', serif`;
  while (g.measureText(text).width > W * 0.86) { size *= 0.92; g.font = `bold ${size}px Georgia, 'Times New Roman', serif`; }
  g.fillText(text, W / 2, H * 0.54);
  const r = makeRng(text.length * 7); speck(g, W, H, r, 1500, 0.12);
  return new THREE.MeshStandardMaterial({ map: tex(c), roughness: 0.8 });
};

// ---------------------------------------------------------------- buildings
type Bld = { name: string; w: number; h: number; paint: string; sign: string; signFg: string; door: "plain" | "swing" | "bars" | "double"; storeys: 1 | 2; trim: string };
const ROW: Bld[] = [
  { name: "GENERAL STORE", w: 11, h: 11, paint: "#8a6a4a", sign: "#e8dcc0", signFg: "#5a2a1a", door: "double", storeys: 1, trim: "#e8dcc0" },
  { name: "SALOON", w: 13, h: 16, paint: "#9a4a32", sign: "#2a1a12", signFg: "#e8c070", door: "swing", storeys: 2, trim: "#e8c070" },
  { name: "BANK", w: 10, h: 13, paint: "#6a7a6a", sign: "#e8e0c8", signFg: "#2a3a2a", door: "double", storeys: 2, trim: "#e8e0c8" },
  { name: "SHERIFF", w: 9, h: 10.5, paint: "#a08458", sign: "#3a2a1a", signFg: "#f0d890", door: "plain", storeys: 1, trim: "#3a2a1a" },
  { name: "JAIL", w: 9, h: 10, paint: "#7a6a5a", sign: "#e8dcc0", signFg: "#1a1a1a", door: "bars", storeys: 1, trim: "#3a3028" },
  { name: "HOTEL", w: 12, h: 16, paint: "#5a6a8a", sign: "#f0e8d0", signFg: "#3a2a4a", door: "double", storeys: 2, trim: "#f0e8d0" },
  { name: "BARBER", w: 8, h: 10, paint: "#c8b890", sign: "#8a2a22", signFg: "#f2ead8", door: "plain", storeys: 1, trim: "#8a2a22" },
  { name: "POST OFFICE", w: 10, h: 11, paint: "#8a5a3a", sign: "#e8dcc0", signFg: "#2a2a4a", door: "plain", storeys: 1, trim: "#e8dcc0" },
  { name: "BLACKSMITH", w: 11, h: 10, paint: "#5a4a3a", sign: "#2a2220", signFg: "#d8d0c0", door: "double", storeys: 1, trim: "#2a2220" },
];

/** one false-front building with its face at local z 0 (facing +z), the body extending to -z */
const building = (p: THREE.Object3D, b: Bld, night: boolean, seed: number) => {
  const r = makeRng(seed), g = new THREE.Group(); p.add(g);
  const wall = planks(b.paint, seed, true, [b.w / 4, b.h / 4]), side = planks(shade(b.paint, 0.8), seed + 1, true, [3, b.h / 4]);
  const trim = M(b.trim, 0.8), dark = M("#1a120c", 0.9);
  const bodyH = b.storeys === 2 ? b.h - 3 : b.h - 3.5;
  box(g, b.w, bodyH, 12, [side, side, M(shade(b.paint, 0.6)), M("#3a2a1e"), wall, wall], 0, 0, -6);
  box(g, b.w, b.h - bodyH, 0.4, wall, 0, bodyH, -0.2); // the false front rising above the roof
  box(g, b.w + 0.4, 0.35, 0.6, trim, 0, b.h, -0.2); // cornice
  for (let i = 0; i < 5; i++) box(g, 0.35, 0.35, 0.5, trim, -b.w / 2 + 0.4 + (i * (b.w - 0.8)) / 4, b.h - 0.6, 0.05); // brackets
  for (const sx of [-1, 1]) box(g, 0.3, b.h, 0.5, trim, sx * (b.w / 2 - 0.15), 0, 0.05); // corner boards
  // sign board
  const sw = Math.min(b.w - 1.4, 9), sh = 1.9;
  const sign = new THREE.Mesh(new THREE.PlaneGeometry(sw, sh), signMat(b.name, b.sign, b.signFg, sw, sh));
  sign.position.set(0, b.storeys === 2 ? b.h - 2 : b.h - 1.7, 0.08); g.add(sign);
  // windows: dark panes with a warm glow at night, white frames and a sill
  const glass = (lit: boolean) => new THREE.MeshStandardMaterial({ color: lit ? "#ffcf7a" : "#2a2e34", roughness: 0.15, metalness: 0.2, emissive: new THREE.Color(lit ? "#ffb050" : "#000000"), emissiveIntensity: lit ? 1.1 : 0 });
  const win = (x: number, y: number, w = 2.2, h = 3) => {
    box(g, w + 0.3, h + 0.3, 0.2, trim, x, y - 0.15, 0.02);
    box(g, w, h, 0.1, glass(night && r() < 0.75), x, y, 0.1);
    box(g, 0.12, h, 0.12, trim, x, y, 0.16); box(g, w, 0.12, 0.12, trim, x, y + h / 2 - 0.06, 0.16);
    box(g, w + 0.6, 0.2, 0.4, trim, x, y - 0.2, 0.2);
  };
  const doorW = b.door === "double" ? 2.8 : 2.2;
  const wx = b.w / 2 - 2.2;
  if (b.w > 9) { win(-wx, 1.8); win(wx, 1.8); } else win(-wx + 0.4, 1.8, 1.8, 2.6);
  if (b.storeys === 2) for (const x of [-b.w / 3, 0, b.w / 3]) win(x, 7.2, 1.8, 2.4); // upper floor, below the sign
  // door
  box(g, doorW + 0.4, 4.6, 0.2, trim, 0, 0, 0.02);
  if (b.door === "swing") {
    box(g, doorW, 4.4, 0.1, M(night ? "#ffb860" : "#1a120c", 0.9), 0, 0, 0.05); // the bright (or dark) room behind
    for (const sx of [-1, 1]) { const d = box(g, doorW / 2 - 0.08, 2.0, 0.12, planks(shade(b.paint, 1.15), seed + 5, true, [0.6, 0.6]), sx * (doorW / 4 + 0.02), 1.3, 0.25); d.rotation.y = sx * 0.12; }
  } else if (b.door === "bars") {
    box(g, doorW, 4.4, 0.1, dark, 0, 0, 0.06);
    for (let i = 0; i < 6; i++) cyl(g, 0.06, 0.06, 4.2, M("#3a3a3e", 0.5, 0.6), -doorW / 2 + 0.2 + (i * (doorW - 0.4)) / 5, 0.1, 0.18, 6);
    for (const y of [1.2, 3.6]) box(g, doorW, 0.14, 0.12, M("#3a3a3e", 0.5, 0.6), 0, y, 0.18);
  } else {
    const dm = planks(shade(b.paint, 0.6), seed + 6, true, [0.6, 1]);
    if (b.door === "double") for (const sx of [-1, 1]) box(g, doorW / 2 - 0.05, 4.4, 0.12, dm, sx * doorW / 4, 0, 0.08);
    else box(g, doorW, 4.4, 0.12, dm, 0, 0, 0.08);
    cyl(g, 0.09, 0.09, 0.1, M("#c8a040", 0.3, 0.7), doorW / 2 - 0.35, 2.1, 0.2, 8);
  }
  if (b.name === "BARBER") { // a striped pole
    const c2 = mk(64, 256); for (let i = -8; i < 16; i++) { c2.g.fillStyle = i % 2 ? "#c82a22" : "#f2f0ea"; c2.g.beginPath(); c2.g.moveTo(0, i * 24); c2.g.lineTo(64, i * 24 + 40); c2.g.lineTo(64, i * 24 + 64); c2.g.lineTo(0, i * 24 + 24); c2.g.fill(); }
    cyl(g, 0.22, 0.22, 2.6, new THREE.MeshStandardMaterial({ map: tex(c2.c), roughness: 0.4 }), b.w / 2 - 0.8, 1.2, 0.6);
  }
  if (b.name === "SHERIFF") { // a tin star painted on the front
    const st = new THREE.Shape(); for (let i = 0; i < 10; i++) { const a = (i / 10) * Math.PI * 2 + Math.PI / 2, rr = i % 2 ? 0.38 : 0.9; i ? st.lineTo(Math.cos(a) * rr, Math.sin(a) * rr) : st.moveTo(Math.cos(a) * rr, Math.sin(a) * rr); }
    const s = new THREE.Mesh(new THREE.ExtrudeGeometry(st, { depth: 0.08, bevelEnabled: false }), M("#e8c040", 0.35, 0.6));
    s.position.set(0, b.h - 4.2, 0.12); g.add(s);
  }
  return g;
};

/** plank boardwalk with posts and a shed awning, running along X at local z 0..depth (front edge at z = depth) */
const boardwalk = (p: THREE.Object3D, x0: number, x1: number, depth: number, seed: number) => {
  const w = x1 - x0, cx = (x0 + x1) / 2, deck = planks("#8a6a48", seed, false, [w / 4, depth / 4]);
  box(p, w, 0.6, depth, [M("#5a4430"), M("#5a4430"), deck, M("#3a2a1e"), M("#5a4430"), M("#5a4430")], cx, 0, depth / 2);
  box(p, w, 0.5, 0.25, M("#4a3828", 0.9), cx, 0.05, depth - 0.05); // fascia board (shadowed)
  const awning = planks("#6a5038", seed + 2, false, [w / 4, 1]);
  const a = box(p, w, 0.2, depth + 0.6, awning, cx, 7.2, depth / 2 + 0.1); a.rotation.x = 0.1;
  for (let x = x0 + 1.5; x <= x1 - 1; x += 6) cyl(p, 0.18, 0.2, 6.8, M("#6a5038", 0.9), x, 0.6, depth - 0.3, 8);
};

// ---------------------------------------------------------------- dressing
const barrel = (p: THREE.Object3D, x: number, z: number, r: Rng, ry = 0) => {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; p.add(g);
  const wood = planks(shade("#8a5a32", 0.9 + r() * 0.2), Math.floor(r() * 99), true, [2, 0.5]);
  const body = new THREE.Mesh(new THREE.CylinderGeometry(0.95, 0.95, 2.6, 16), wood); body.position.y = 1.3; body.castShadow = body.receiveShadow = true; body.scale.set(1, 1, 1); g.add(body);
  const mid = new THREE.Mesh(new THREE.CylinderGeometry(1.05, 1.05, 1.2, 16), wood); mid.position.y = 1.3; mid.castShadow = true; g.add(mid);
  for (const y of [0.35, 1.0, 1.6, 2.25]) cyl(g, y > 0.6 && y < 2 ? 1.08 : 0.98, y > 0.6 && y < 2 ? 1.08 : 0.98, 0.12, M("#3a3432", 0.5, 0.5), 0, y, 0, 16);
  cyl(g, 0.9, 0.9, 0.04, M("#5a3a22", 0.9), 0, 2.6, 0, 16);
  return g;
};
const crate = (p: THREE.Object3D, x: number, z: number, s: number, ry: number, seed: number) => {
  const c = box(p, s, s, s, planks("#a8845a", seed, false, [0.5, 0.5]), x, 0, z, ry);
  return c;
};
const hitchRail = (p: THREE.Object3D, x: number, z: number, len: number) => {
  const m = M("#6a4a30", 0.9);
  for (const sx of [-1, 1]) cyl(p, 0.16, 0.18, 3, m, x + (sx * len) / 2, 0, z, 8);
  const bar = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.13, len + 0.6, 8), m); bar.rotation.z = Math.PI / 2; bar.position.set(x, 2.8, z); bar.castShadow = true; p.add(bar);
};
/** a long wooden water trough on legs, with water in it (Bart falls into it) */
export const trough = (p: THREE.Object3D, x: number, z: number, ry = 0) => {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; p.add(g);
  const wood = planks("#6a4a2e", 77, false, [1.5, 0.4]);
  box(g, 5, 1.6, 0.25, wood, 0, 0.4, 0.95); box(g, 5, 1.6, 0.25, wood, 0, 0.4, -0.95);
  box(g, 0.25, 1.6, 2.15, wood, 2.4, 0.4, 0); box(g, 0.25, 1.6, 2.15, wood, -2.4, 0.4, 0);
  box(g, 5, 0.25, 2.15, wood, 0, 0.4, 0);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) box(g, 0.3, 0.45, 0.3, M("#4a3420"), sx * 2.1, 0, sz * 0.8);
  const water = new THREE.Mesh(new THREE.PlaneGeometry(4.6, 1.7), new THREE.MeshStandardMaterial({ color: "#3a6a7a", roughness: 0.08, metalness: 0.3 }));
  water.rotation.x = -Math.PI / 2; water.position.y = 1.75; g.add(water);
  return g;
};
const wagonWheel = (p: THREE.Object3D, x: number, z: number, ry: number) => {
  const g = new THREE.Group(); g.position.set(x, 1.5, z); g.rotation.set(0, ry, 0.2); p.add(g);
  const m = M("#5a3a22", 0.85);
  const rim = new THREE.Mesh(new THREE.TorusGeometry(1.4, 0.12, 6, 24), m); rim.castShadow = true; g.add(rim);
  for (let i = 0; i < 6; i++) { const s = new THREE.Mesh(new THREE.BoxGeometry(0.1, 2.8, 0.1), m); s.rotation.z = (i / 6) * Math.PI; g.add(s); }
  const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.3, 0.3, 10), m); hub.rotation.x = Math.PI / 2; g.add(hub);
};
const cactus = (p: THREE.Object3D, x: number, z: number, s: number, r: Rng) => {
  const m = M(r() < 0.5 ? "#4a7a3a" : "#5a8a44", 0.8), g = new THREE.Group(); g.position.set(x, 0, z); g.scale.setScalar(s); p.add(g);
  cyl(g, 0.5, 0.55, 5, m, 0, 0, 0, 10);
  for (const sx of [-1, 1]) { const y = 1.6 + r() * 1.2; cyl(g, 0.32, 0.32, 1.2, m, sx * 1.0, y + 0.0, 0, 8); box(g, 1.0, 0.5, 0.5, m, sx * 0.6, y, 0); }
};
const tumbleweed = (p: THREE.Object3D, x: number, z: number, r: Rng) => {
  const g = new THREE.Group(); g.position.set(x, 0.7, z); p.add(g);
  const m = M("#a08458", 1);
  for (let i = 0; i < 26; i++) { const t = new THREE.Mesh(new THREE.TorusGeometry(0.55 + r() * 0.2, 0.025, 4, 12), m); t.rotation.set(r() * 3, r() * 3, r() * 3); g.add(t); }
};
const waterTower = (p: THREE.Object3D, x: number, z: number) => {
  const m = M("#6a5038", 0.9);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) cyl(p, 0.25, 0.3, 12, m, x + sx * 2.2, 0, z + sz * 2.2, 6);
  box(p, 5.4, 0.4, 5.4, m, x, 12, z);
  cyl(p, 3, 3, 6, planks("#7a5a3e", 88, true, [4, 1.5]), x, 12.4, z, 18);
  const roof = new THREE.Mesh(new THREE.ConeGeometry(3.3, 2.2, 18), M("#4a3a2e")); roof.position.set(x, 19.5, z); roof.castShadow = true; p.add(roof);
};
const windmill = (p: THREE.Object3D, x: number, z: number) => {
  const m = M("#5a5a5e", 0.6, 0.4);
  for (const sx of [-1, 1]) { const l = box(p, 0.25, 16, 0.25, m, x + sx * 1.2, 0, z); l.rotation.z = -sx * 0.07; }
  const hub = new THREE.Group(); hub.position.set(x, 16.5, z + 0.6); p.add(hub);
  for (let i = 0; i < 12; i++) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.5, 2.8, 0.05), M("#b8b4a8", 0.6, 0.3)); const a = (i / 12) * Math.PI * 2; b.position.set(Math.sin(a) * 1.8, Math.cos(a) * 1.8, 0); b.rotation.z = -a; hub.add(b); }
  box(p, 0.2, 0.2, 3, m, x, 16.4, z - 1.2);
  box(p, 0.06, 1.8, 2.4, M("#b8b4a8", 0.6, 0.3), x, 15.6, z - 2.8);
};
/** red mesas and buttes on the horizon: stacked boxes with stripes of rock */
const mesas = (p: THREE.Object3D, night: boolean, r: Rng) => {
  const S = 512, { c, g } = mk(S, S);
  const bands = ["#b85a3a", "#c87048", "#a84a32", "#d08458", "#9a4a30"];
  for (let y = 0; y < S; y += 24 + Math.floor(r() * 30)) { g.fillStyle = bands[Math.floor(r() * bands.length)]; g.fillRect(0, y, S, 60); }
  for (let i = 0; i < 300; i++) { g.fillStyle = `rgba(60,20,10,${0.1 + r() * 0.2})`; g.fillRect(r() * S, r() * S, 2, 10 + r() * 50); }
  const rock = new THREE.MeshStandardMaterial({ map: tex(c, [3, 1]), roughness: 1, color: night ? "#6a6a90" : "#ffffff" });
  const ring = [
    ...Array.from({ length: 9 }, (_, i) => [-180 + i * 45 + r() * 20, -150 - r() * 60] as const),
    ...Array.from({ length: 9 }, (_, i) => [-180 + i * 45 + r() * 20, 150 + r() * 60] as const),
    ...Array.from({ length: 4 }, (_, i) => [-230 - r() * 30, -120 + i * 80] as const),
    ...Array.from({ length: 4 }, (_, i) => [230 + r() * 30, -120 + i * 80] as const),
  ];
  for (const [x, z] of ring) {
    const w = 30 + r() * 50, h = 18 + r() * 30, d = 20 + r() * 25;
    box(p, w, h, d, rock, x, -1, z, r() * 0.6);
    box(p, w * 0.7, h * 0.25, d * 0.7, rock, x + (r() - 0.5) * 6, h - 1, z, r() * 0.6);
    if (r() < 0.4) box(p, w * 0.25, h * 0.8, d * 0.3, rock, x + w * 0.6, -1, z + (r() - 0.5) * 10); // a butte
  }
  const desert = new THREE.Mesh(new THREE.PlaneGeometry(700, 700), M(night ? "#5a5060" : "#c8a070", 1));
  desert.rotation.x = -Math.PI / 2; desert.position.y = -0.05; desert.receiveShadow = true; p.add(desert);
};
const clouds = (p: THREE.Object3D, n: number, r: Rng) => {
  const m = new THREE.MeshStandardMaterial({ color: "#ffffff", roughness: 1, emissive: new THREE.Color("#fff4e8"), emissiveIntensity: 0.25 });
  for (let i = 0; i < n; i++) {
    const g = new THREE.Group(); g.position.set(-140 + r() * 280, 60 + r() * 25, (r() < 0.5 ? -1 : 1) * (110 + r() * 60)); p.add(g);
    for (let k = 0; k < 7; k++) { const s = new THREE.Mesh(new THREE.SphereGeometry(6 + r() * 6, 12, 8), m); s.position.set((k - 3) * 7 + r() * 3, r() * 4, r() * 5); s.scale.y = 0.6; g.add(s); }
  }
};

export const buildWestTown = (scene: THREE.Scene, p: WestTownParams) => {
  const night = !!p.night, s = p.seed ?? 41, r = makeRng(s);
  const root = new THREE.Group(); scene.add(root);
  const street = new THREE.Mesh(new THREE.PlaneGeometry(240, 80), dirtMat(s, night));
  street.rotation.x = -Math.PI / 2; street.receiveShadow = true; root.add(street);
  // far row (faces +Z) and near row (faces -Z), each on a boardwalk
  const row = (zFace: number, flip: boolean, order: Bld[], seedBase: number) => {
    const g = new THREE.Group(); g.position.z = zFace; if (flip) g.rotation.y = Math.PI; root.add(g);
    let x = -order.reduce((a, b) => a + b.w + 0.6, 0) / 2;
    for (const [i, b] of order.entries()) { const bg = building(g, b, night, seedBase + i * 31); bg.position.x = x + b.w / 2; x += b.w + 0.6; }
    boardwalk(g, -60, 60, 4, seedBase + 7);
    return g;
  };
  // the buildings stand back from the boardwalk edge: boardwalk occupies local z 0..4, buildings at z 0 face it
  row(-13, false, ROW, s * 3);
  if (p.nearRow !== false) row(13, true, [ROW[5], ROW[7], ROW[1], ROW[8], ROW[0], ROW[6], ROW[2]], s * 5);
  // street dressing (keep the actors' area, x -8..8 and z -8..8, clear)
  const d = (x: number, z: number) => Math.abs(x) > 9 || Math.abs(z) > 8.5;
  for (const [x, z] of [[-14, -8.6], [-12.4, -8.4], [11, -8.5], [20, -8.4], [-22, 8.6], [15, 8.5], [16.6, 8.7]] as const) if (d(x, z)) barrel(root, x, z, r, r() * 3);
  for (const [x, z, sz] of [[-17, -8.6, 1.6], [-18.2, -8.2, 1.1], [24, 8.6, 1.5], [9.6, 8.7, 1.2]] as const) crate(root, x, z, sz, r() * 0.5, Math.floor(r() * 99));
  for (const [x, z] of [[-6, -8.2], [26, -8.2], [-28, 8.2], [4, 8.2]] as const) hitchRail(root, x, z, 4);
  if (p.trough !== false) trough(root, 6, -7.4);
  wagonWheel(root, 13.5, -8.8, 0.1);
  wagonWheel(root, -9.5, 8.9, Math.PI);
  for (const [x, z] of [[-38, -5], [34, 4], [-50, 3]] as const) tumbleweed(root, x, z, r);
  // the street ends open to the desert on both sides: cacti, a water tower and a windmill
  for (const [x, z, sc] of [[-68, -6, 1.2], [-74, 7, 0.9], [70, -3, 1.1], [80, 9, 1.3], [-90, 15, 1.0], [95, -14, 1.2]] as const) cactus(root, x, z, sc, r);
  waterTower(root, 44, -30);
  windmill(root, -52, -34);
  if (p.mesas !== false) mesas(root, night, r);
  if (!night) clouds(root, p.clouds ?? 5, r);
};
