// "westTown" (added 2026-12-05 for "sheriff"): a dusty 1880s Wild West main street, dressed for close inspection.
// Layout: the dirt street runs along X through the origin (clear for actors from z -8 to +8). Plank boardwalks with
// awnings run along both sides (z -9..-13 and +9..+13), and false-front wooden buildings stand behind them, the far
// row facing +Z, the near row facing -Z, so both reverse angles show a dressed street. Buildings carry painted signs
// (SALOON, JAIL, SHERIFF, BANK ...). Dressing: hitching rails, barrels, crates, wagon wheels, a water trough, cacti,
// a water tower and windmill, and red mesas in the distance on every side.
// Params: night (lit windows, no clouds), seed, tumbleweeds (rolling, see RollingWeed), nearRow (default true: the row of buildings at +Z), mesas (default true),
// trough (default true: the water trough by the jail at x 6, z -7.4), clouds (default 5).
import * as THREE from "three";
import { makeRng, type Rng } from "../tex/pocRng";
import { Horse } from "../avatar/horse";
import type { Vfx } from "../vfx";

export type WestTownParams = { night?: boolean; seed?: number; nearRow?: boolean; mesas?: boolean; trough?: boolean; clouds?: number;
  /** tumbleweeds rolling down the street in this shot (default: two, one each side of the street); [] for none */
  tumbleweeds?: RollingWeed[] };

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
  // on the roof behind the false front: a stovepipe or a brick chimney
  if (r() < 0.7) { cyl(g, 0.22, 0.22, 2.4, M("#2a2a2e", 0.5, 0.5), (r() - 0.5) * b.w * 0.6, bodyH, -4 - r() * 5, 8); cyl(g, 0.34, 0.34, 0.3, M("#2a2a2e", 0.5, 0.5), 0, 0, 0).visible = false; }
  else box(g, 1.0, 2.2, 1.0, M("#8a4a3a", 0.95), (r() - 0.5) * b.w * 0.6, bodyH, -6);
  // a balcony with a railing on two-storey buildings (saloon, hotel, bank)
  if (b.storeys === 2) {
    const wood = M(shade(b.trim, 0.85), 0.85);
    box(g, b.w - 0.6, 0.25, 2.2, planks("#7a5a3e", seed + 9, false, [b.w / 4, 0.6]), 0, 6.75, 1.1);
    box(g, b.w - 0.6, 0.15, 0.15, wood, 0, 7.95, 2.15);
    for (let x = -b.w / 2 + 0.6; x <= b.w / 2 - 0.5; x += 0.55) box(g, 0.08, 1.1, 0.08, wood, x, 7.0, 2.15);
  }
  // wanted posters and notices pasted beside the door
  const poster = (x: number, y: number, rot: number, kind: number) => {
    const P = mk(128, 180); P.g.fillStyle = kind ? "#e8dcb8" : "#efe4c4"; P.g.fillRect(0, 0, 128, 180);
    P.g.fillStyle = "#2a1a10"; P.g.textAlign = "center"; P.g.font = "bold 26px Georgia, serif"; P.g.fillText(kind ? "NOTICE" : "WANTED", 64, 30);
    if (!kind) { P.g.fillStyle = "#6a5a48"; P.g.fillRect(30, 44, 68, 70); P.g.fillStyle = "#2a1a10"; P.g.fillRect(44, 60, 40, 40); P.g.font = "bold 20px Georgia, serif"; P.g.fillText("$500", 64, 146); }
    else for (let i = 0; i < 8; i++) P.g.fillRect(16, 50 + i * 14, 96 - (i % 3) * 14, 4);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 1.26), new THREE.MeshStandardMaterial({ map: tex(P.c), roughness: 0.9 }));
    m.position.set(x, y, 0.12); m.rotation.z = rot; g.add(m);
  };
  if (r() < 0.8) poster(doorW / 2 + 0.9, 2.6, (r() - 0.5) * 0.15, 0);
  if (r() < 0.5) poster(doorW / 2 + 1.95, 2.4, (r() - 0.5) * 0.15, 1);
  if (b.name === "BANK" || b.name === "HOTEL") { // a flag on a pole above the false front
    cyl(g, 0.06, 0.06, 4, M("#d8d4c8", 0.5, 0.3), b.w / 2 - 0.6, b.h, -0.2, 6);
    const F = mk(96, 64); for (let i = 0; i < 7; i++) { F.g.fillStyle = i % 2 ? "#f2efe8" : "#b8282a"; F.g.fillRect(0, i * 9.2, 96, 9.2); } F.g.fillStyle = "#2a3a7a"; F.g.fillRect(0, 0, 42, 37);
    const fl = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 1.4, 6, 1), new THREE.MeshStandardMaterial({ map: tex(F.c), roughness: 0.9, side: THREE.DoubleSide }));
    const pos = fl.geometry.attributes.position; for (let i = 0; i < pos.count; i++) pos.setZ(i, Math.sin(pos.getX(i) * 2.2) * 0.15);
    fl.position.set(b.w / 2 - 0.6 - 1.1, b.h + 3.2, -0.2); g.add(fl);
  }
  if (b.name === "BARBER") { // a striped pole
    const c2 = mk(64, 256); for (let i = -8; i < 16; i++) { c2.g.fillStyle = i % 2 ? "#c82a22" : "#f2f0ea"; c2.g.beginPath(); c2.g.moveTo(0, i * 24); c2.g.lineTo(64, i * 24 + 40); c2.g.lineTo(64, i * 24 + 64); c2.g.lineTo(0, i * 24 + 24); c2.g.fill(); }
    cyl(g, 0.22, 0.22, 2.6, new THREE.MeshStandardMaterial({ map: tex(c2.c), roughness: 0.4 }), b.w / 2 - 0.8, 1.2, 0.18);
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
  const lamp = new THREE.MeshStandardMaterial({ color: "#ffd890", emissive: new THREE.Color("#ffb050"), emissiveIntensity: 0.6, roughness: 0.3 });
  const iron = M("#2a2622", 0.5, 0.5), r = makeRng(seed + 3);
  const SH = ["ROOMS", "BATHS 25c", "FEED", "GUNS", "DRY GOODS", "ASSAY", "DENTIST", "LAND OFFICE"];
  let k = 0;
  for (let x = x0 + 1.5; x <= x1 - 1; x += 6) {
    cyl(p, 0.18, 0.2, 6.8, M("#6a5038", 0.9), x, 0.6, depth - 0.3, 8);
    if (r() < 0.4) { // a lantern hanging from the post
      box(p, 0.7, 0.08, 0.08, iron, x, 6.2, depth - 0.3 + 0.35, Math.PI / 2); // hangs out over the street, clear of hats on the boardwalk
      box(p, 0.36, 0.5, 0.36, lamp, x, 5.6, depth + 0.05); box(p, 0.42, 0.08, 0.42, iron, x, 6.1, depth + 0.05);
    } else if (r() < 0.45) { // a small shingle sign hanging under the awning, edge-on to the street
      const t = SH[k++ % SH.length];
      const sg = new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.9, 2.4), [M("#3a2a1e"), M("#3a2a1e"), M("#3a2a1e"), M("#3a2a1e"), signMat(t, "#e8dcc0", "#3a1a10", 2.4, 0.9), signMat(t, "#e8dcc0", "#3a1a10", 2.4, 0.9)]);
      sg.rotation.y = Math.PI / 2; sg.position.set(x + 1.6, 5.6, depth - 0.4); sg.castShadow = true; p.add(sg);
      for (const sx of [-1, 1]) box(p, 0.04, 0.6, 0.04, iron, x + 1.6 + sx * 1.0, 6.05, depth - 0.4);
    }
  }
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
  const core = new THREE.Mesh(new THREE.IcosahedronGeometry(0.45, 0), M("#8a7048", 1)); core.castShadow = true; g.add(core);
  const m = M("#a08458", 1);
  for (let i = 0; i < 26; i++) { const t = new THREE.Mesh(new THREE.TorusGeometry(0.55 + r() * 0.2, 0.025, 4, 12), m); t.rotation.set(r() * 3, r() * 3, r() * 3); t.castShadow = true; g.add(t); }
  return g;
};
/** a tumbleweed that rolls down the street on the wind: along X at `speed` studs a frame, hopping now and then.
 *  Lanes default to the edges of the street (z -7.6 and +7.4) so they pass behind and in front of the actors, not through them. */
export type RollingWeed = { z: number; x0: number; speed?: number; size?: number };
const rolling = (p: THREE.Object3D, w: RollingWeed, r: Rng): Vfx => {
  const g = tumbleweed(p, w.x0, w.z, r), s = w.size ?? 1, v = w.speed ?? 0.14, ph = r() * 10;
  g.scale.setScalar(s);
  return { object: g, update: (f) => {
    const x = w.x0 + v * f;
    const hop = Math.abs(Math.sin((f + ph * 10) * 0.09)) * 0.9 * s * (0.6 + 0.4 * Math.sin(f * 0.031 + ph));
    g.position.set(x, 0.7 * s + hop, w.z + Math.sin(f * 0.05 + ph) * 0.3);
    g.rotation.z = -x / (0.7 * s); // rolls as it travels
    g.rotation.y = ph;
  } };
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
/** the desert all round: scrub, rocks and low dunes near town, red mesas with talus slopes in the middle distance,
 *  and a blue mountain range on the horizon */
const rockTex = (r: Rng, night: boolean) => {
  const S = 512, { c, g } = mk(S, S);
  const bands = ["#b8583a", "#c86c44", "#a4462e", "#d4865a", "#984230", "#c27850"];
  let y = 0; while (y < S) {
    const h = 10 + Math.floor(r() * 46); g.fillStyle = bands[Math.floor(r() * bands.length)];
    g.beginPath(); g.moveTo(0, y); for (let x = 0; x <= S; x += 32) g.lineTo(x, y + Math.sin(x * 0.02 + y) * 5 + (r() - 0.5) * 4);
    for (let x = S; x >= 0; x -= 32) g.lineTo(x, y + h + Math.sin(x * 0.02 + y + h) * 5); g.closePath(); g.fill(); y += h;
  }
  for (let i = 0; i < 500; i++) { g.fillStyle = `rgba(50,18,8,${0.08 + r() * 0.2})`; g.fillRect(r() * S, r() * S, 2 + r() * 3, 20 + r() * 90); } // vertical erosion streaks
  for (let i = 0; i < 200; i++) { g.fillStyle = `rgba(255,220,180,${0.05 + r() * 0.1})`; g.fillRect(r() * S, r() * S, 3, 10 + r() * 40); }
  return new THREE.MeshStandardMaterial({ map: tex(c, [2, 1]), roughness: 1, color: night ? "#6a6a90" : "#ffffff", flatShading: true });
};
const mesa = (p: THREE.Object3D, x: number, z: number, w: number, h: number, d: number, rock: THREE.Material, scree: THREE.Material, r: Rng) => {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = r() * Math.PI; p.add(g);
  // a cliff: a slightly tapered block, a cap rock, then a scree slope round the base
  const cliff = new THREE.Mesh(new THREE.CylinderGeometry(w * 0.48, w * 0.55, h, 7, 1), rock); cliff.position.y = h * 0.62; cliff.scale.z = d / w; g.add(cliff);
  const cap = new THREE.Mesh(new THREE.CylinderGeometry(w * 0.5, w * 0.48, h * 0.12, 7, 1), rock); cap.position.y = h * 1.17; cap.scale.z = d / w; g.add(cap);
  const talus = new THREE.Mesh(new THREE.CylinderGeometry(w * 0.56, w * 0.85, h * 0.4, 9, 1), scree); talus.position.y = h * 0.2; talus.scale.z = d / w; g.add(talus);
  if (r() < 0.5) { const sp = new THREE.Mesh(new THREE.CylinderGeometry(w * 0.07, w * 0.12, h * 1.1, 6), rock); sp.position.set(w * 0.75, h * 0.55, 0); g.add(sp); } // a spire
};
const desert = (p: THREE.Object3D, night: boolean, r: Rng, withMesas: boolean) => {
  const S = 1024, { c, g } = mk(S, S);
  g.fillStyle = "#c89a68"; g.fillRect(0, 0, S, S);
  for (let i = 0; i < 160; i++) { const x = r() * S, y = r() * S, rad = 40 + r() * 160, gr = g.createRadialGradient(x, y, 0, x, y, rad); gr.addColorStop(0, r() < 0.5 ? "rgba(150,90,50,0.25)" : "rgba(230,200,150,0.25)"); gr.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = gr; g.fillRect(x - rad, y - rad, rad * 2, rad * 2); }
  speck(g, S, S, r, 20000, 0.1);
  const sand = new THREE.MeshStandardMaterial({ map: tex(c, [12, 12]), roughness: 1, color: night ? "#7a7090" : "#ffffff" });
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(900, 900), sand); ground.rotation.x = -Math.PI / 2; ground.position.y = -0.05; ground.receiveShadow = true; p.add(ground);
  // low dunes and rises beyond the buildings
  const dune = M(night ? "#5a5068" : "#c8955e", 1);
  for (let i = 0; i < 40; i++) {
    const a = r() * Math.PI * 2, rad = 60 + r() * 70, x = Math.cos(a) * rad * 1.4, z = Math.sin(a) * rad;
    const m = new THREE.Mesh(new THREE.SphereGeometry(10 + r() * 14, 10, 6, 0, Math.PI * 2, 0, Math.PI / 2), dune); m.scale.y = 0.18 + r() * 0.15; m.position.set(x, -0.5, z); m.receiveShadow = true; p.add(m);
  }
  // sagebrush and rocks scattered around town
  const brush = [M("#7a8a4a", 1), M("#8a8a5a", 1), M("#6a7a44", 1)], stone = M("#8a6a52", 0.95);
  for (let i = 0; i < 160; i++) {
    const x = (r() - 0.5) * 300, z = (r() < 0.5 ? -1 : 1) * (28 + r() * 90);
    if (r() < 0.7) { const b = new THREE.Mesh(new THREE.IcosahedronGeometry(0.8 + r() * 1.0, 0), brush[i % 3]); b.position.set(x, 0.4, z); b.scale.y = 0.6; b.castShadow = true; p.add(b); }
    else { const s2 = new THREE.Mesh(new THREE.DodecahedronGeometry(0.6 + r() * 1.6, 0), stone); s2.position.set(x, 0.3, z); s2.rotation.set(r(), r(), r()); s2.castShadow = true; p.add(s2); }
  }
  if (!withMesas) return;
  const rock = rockTex(r, night), scree = M(night ? "#5a4a5a" : "#b06a44", 1);
  // middle distance: a ring of mesas, nearer down the street ends so both ends of the street have a backdrop
  const spots: [number, number][] = [[-190, -30], [-210, 50], [-170, 120], [190, -40], [180, 60], [210, 140], [-80, -190], [20, -215], [110, -195], [-60, 200], [60, 215], [150, 180], [-150, -150], [160, -150]];
  for (const [x, z] of spots) mesa(p, x + (r() - 0.5) * 20, z + (r() - 0.5) * 20, 55 + r() * 45, 16 + r() * 16, 30 + r() * 25, rock, scree, r);
  // the far range: big pale-blue peaks (the fog does the rest)
  const range = M(night ? "#3a3a5a" : "#8a8ab8", 1);
  for (let i = 0; i < 26; i++) {
    const a = (i / 26) * Math.PI * 2 + r() * 0.1, rad = 330 + r() * 40;
    const m = new THREE.Mesh(new THREE.ConeGeometry(70 + r() * 50, 35 + r() * 40, 9), range); m.position.set(Math.cos(a) * rad, 10, Math.sin(a) * rad); m.rotation.y = r() * 3; m.scale.z = 0.5; p.add(m);
  }
};
/** a whitewashed frontier church closing one end of the street: a long nave with a true gable roof, a front gable wall
 *  with a round window, a square bell tower rising from the front with a louvred belfry and an eight-sided steeple,
 *  arched side windows, front steps and a picket fence. Local +z is the front (it faces the street). */
const church = (p: THREE.Object3D, x: number, z: number, night: boolean) => {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = Math.PI / 2; p.add(g);
  const white = planks("#ece6d8", 501, false, [3, 2.5]), trim = M("#f6f2ea", 0.8), roof = M("#4a3a34", 0.9), dark = M("#2a2420", 0.9);
  const glow = (on: boolean) => new THREE.MeshStandardMaterial({ color: on ? "#ffcf7a" : "#2e3e5a", roughness: 0.2, emissive: new THREE.Color(on ? "#ffb050" : "#000000"), emissiveIntensity: on ? 1 : 0 });
  const W = 11, L = 20, H = 8.5, R = 4.5; // nave width, length, wall height, roof rise
  // nave walls, front at z 0, back at -L
  box(g, W, H, L, white, 0, 0, -L / 2);
  // gable ends (front and back) as triangles, and a pitched roof of two slabs with overhangs
  const tri = new THREE.Shape(); tri.moveTo(-W / 2, 0); tri.lineTo(W / 2, 0); tri.lineTo(0, R); tri.closePath();
  for (const zz of [0, -L]) { const gm = new THREE.Mesh(new THREE.ShapeGeometry(tri), white); gm.position.set(0, H, zz + (zz ? -0.01 : 0.01)); if (zz) gm.rotation.y = Math.PI; g.add(gm); }
  const slope = Math.hypot(W / 2 + 0.8, R + 0.5), ang = Math.atan2(R + 0.5, W / 2 + 0.8);
  for (const sx of [-1, 1]) {
    const slab = new THREE.Mesh(new THREE.BoxGeometry(slope, 0.35, L + 1.6), roof); slab.castShadow = slab.receiveShadow = true;
    slab.position.set(sx * (W / 2 + 0.8) / 2, H - 0.5 + (R + 0.5) / 2, -L / 2); slab.rotation.z = -sx * ang; g.add(slab);
  }
  box(g, 0.5, 0.4, L + 1.6, roof, 0, H + R - 0.05, -L / 2); // ridge cap
  // trim: corner boards, a band under the eaves, raking boards up the front gable
  for (const sx of [-1, 1]) for (const zz of [0.05, -L - 0.05]) box(g, 0.4, H, 0.4, trim, sx * (W / 2), 0, zz);
  box(g, W + 0.4, 0.35, 0.3, trim, 0, H - 0.35, 0.12);
  for (const sx of [-1, 1]) { const rk = new THREE.Mesh(new THREE.BoxGeometry(Math.hypot(W / 2, R) + 0.6, 0.35, 0.3), trim); rk.position.set(sx * W / 4, H + R / 2, 0.15); rk.rotation.z = -sx * Math.atan2(R, W / 2); g.add(rk); }
  // round window high in the front gable
  const rose = new THREE.Mesh(new THREE.CylinderGeometry(0.9, 0.9, 0.12, 20), glow(night)); rose.rotation.x = Math.PI / 2; rose.position.set(0, H + 1.4, 0.08); g.add(rose);
  const rim = new THREE.Mesh(new THREE.TorusGeometry(0.95, 0.12, 6, 20), trim); rim.position.set(0, H + 1.4, 0.14); g.add(rim);
  for (let i = 0; i < 4; i++) { const sp = new THREE.Mesh(new THREE.BoxGeometry(0.06, 1.8, 0.06), trim); sp.rotation.z = (i / 4) * Math.PI; sp.position.set(0, H + 1.4, 0.16); g.add(sp); }
  // arched side windows: a tall pane with a half-disc on top
  const arch = (xx: number, zz: number) => {
    const sx = Math.sign(xx), gw = new THREE.Group(); gw.position.set(xx + sx * 0.06, 2.4, zz); gw.rotation.y = sx * Math.PI / 2; g.add(gw);
    box(gw, 1.6, 3.2, 0.12, trim, 0, -0.1, 0); box(gw, 1.3, 2.9, 0.14, glow(night), 0, 0, 0.02);
    const top = new THREE.Mesh(new THREE.CircleGeometry(0.65, 12, 0, Math.PI), glow(night)); top.position.set(0, 2.9, 0.1); gw.add(top);
    const tt = new THREE.Mesh(new THREE.TorusGeometry(0.72, 0.1, 5, 12, Math.PI), trim); tt.position.set(0, 2.9, 0.1); gw.add(tt);
    box(gw, 0.08, 2.9, 0.16, trim, 0, 0, 0.04);
  };
  for (const sx of [-1, 1]) for (let i = 0; i < 3; i++) arch(sx * W / 2, -5 - i * 5);
  // bell tower: rises from the front of the nave, a little proud of the front wall
  const T = 4.2, TX = 0, TZ = 0.8, base = H + R + 0.2;
  box(g, T, base, T, white, TX, 0, TZ - T / 2 + 0.6);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) box(g, 0.3, base, 0.3, trim, TX + sx * T / 2, 0, TZ - T / 2 + 0.6 + sz * T / 2);
  // double front door with a pointed transom, steps below
  box(g, 2.8, 4.6, 0.2, trim, TX, 0.9, TZ + 0.62);
  for (const sx of [-1, 1]) box(g, 1.15, 4.2, 0.12, planks("#7a3a22", 502, true, [0.4, 1]), TX + sx * 0.6, 0.9, TZ + 0.72);
  const tr = new THREE.Shape(); tr.moveTo(-1.4, 0); tr.lineTo(1.4, 0); tr.lineTo(0, 1.2); tr.closePath();
  const trm = new THREE.Mesh(new THREE.ShapeGeometry(tr), trim); trm.position.set(TX, 5.5, TZ + 0.74); g.add(trm);
  for (let i = 0; i < 3; i++) box(g, 4.4 - i * 0.6, 0.3, 1.0, M("#b8ac98", 0.95), TX, i * 0.3, TZ + 1.1 + (2 - i) * 0.5 - 0.5);
  // a tall window over the door on the tower front
  box(g, 1.2, 2.4, 0.12, trim, TX, 7.2, TZ + 0.62); box(g, 0.9, 2.1, 0.14, glow(night), TX, 7.35, TZ + 0.66);
  // belfry: an open stage with corner posts, louvres on each face and a cornice; a bell hanging inside
  const by = base;
  box(g, T + 0.6, 0.35, T + 0.6, trim, TX, by, TZ - T / 2 + 0.6);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) box(g, 0.45, 3.2, 0.45, white, TX + sx * (T / 2 - 0.25), by + 0.35, TZ - T / 2 + 0.6 + sz * (T / 2 - 0.25));
  for (let k = 0; k < 4; k++) {
    const f = new THREE.Group(); f.position.set(TX, by + 0.35, TZ - T / 2 + 0.6); f.rotation.y = (k * Math.PI) / 2; g.add(f);
    for (let i = 0; i < 6; i++) { const l = box(f, T - 1.0, 0.1, 0.35, M("#d8d0c0", 0.9), 0, 0.4 + i * 0.45, T / 2 - 0.25); l.rotation.x = 0.5; }
  }
  const bell = new THREE.Mesh(new THREE.CylinderGeometry(0.35, 0.75, 1.0, 14, 1, true), M("#b88a3a", 0.35, 0.8)); (bell.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide; bell.position.set(TX, by + 2.4, TZ - T / 2 + 0.6); g.add(bell);
  box(g, T + 0.8, 0.4, T + 0.8, trim, TX, by + 3.55, TZ - T / 2 + 0.6);
  // steeple: eight-sided spire, a ball and a cross
  const spire = new THREE.Mesh(new THREE.ConeGeometry(T * 0.62, 8.5, 8), roof); spire.castShadow = true; spire.position.set(TX, by + 3.95 + 4.25, TZ - T / 2 + 0.6); g.add(spire);
  const ball = new THREE.Mesh(new THREE.SphereGeometry(0.22, 10, 8), M("#d8b048", 0.35, 0.7)); ball.position.set(TX, by + 12.55, TZ - T / 2 + 0.6); g.add(ball);
  box(g, 0.18, 1.8, 0.18, M("#d8b048", 0.35, 0.7), TX, by + 12.6, TZ - T / 2 + 0.6); box(g, 1.0, 0.18, 0.18, M("#d8b048", 0.35, 0.7), TX, by + 13.75, TZ - T / 2 + 0.6);
  // picket fence along the front with a gap for the path
  const pick = M("#efe9dc", 0.85);
  for (let xx = -9; xx <= 9; xx += 0.55) if (Math.abs(xx) > 1.6) { box(g, 0.14, 1.3, 0.1, pick, xx, 0, 6); }
  for (const sx of [-1, 1]) box(g, 7.4, 0.12, 0.08, pick, sx * 5.3, 0.9, 6.05);
  void dark;
};
/** a corral with a rail fence and a stable (horses tied inside), closing the other end of the street */
const corral = (p: THREE.Object3D, x: number, z: number, r: Rng) => {
  const rail = M("#7a5a3e", 0.9);
  const W = 22, D = 16;
  for (let i = 0; i <= W; i += 2.75) for (const zz of [-D / 2, D / 2]) cyl(p, 0.18, 0.2, 3.2, rail, x - W / 2 + i, 0, z + zz, 6);
  for (let i = 0; i <= D; i += 2.66) for (const xx of [-W / 2, W / 2]) cyl(p, 0.18, 0.2, 3.2, rail, x + xx, 0, z - D / 2 + i, 6);
  for (const y of [1.2, 2.5]) {
    for (const zz of [-D / 2, D / 2]) box(p, W, 0.2, 0.15, rail, x, y, z + zz);
    for (const xx of [-W / 2, W / 2]) box(p, 0.15, 0.2, D, rail, x + xx, y, z);
  }
  // the stable: a red barn behind the corral
  const barn = planks("#8a3a2a", 601, true, [3, 2]);
  box(p, 16, 8, 12, barn, x + W / 2 + 9, 0, z - 2);
  const roof = new THREE.Mesh(new THREE.CylinderGeometry(0, 9.5, 5, 4, 1), M("#4a3a32", 0.9)); roof.rotation.y = Math.PI / 4; roof.scale.set(1.15, 1, 0.85); roof.position.set(x + W / 2 + 9, 10.5, z - 2); p.add(roof);
  box(p, 0.3, 5.6, 5, M("#f2efe8"), x + W / 2 + 0.85, 0, z - 2);
  // horses in the corral
  const coats = ["#8a5a32", "#c8a070", "#5a3a22", "#d8d0c0"];
  for (let i = 0; i < 3; i++) {
    const h = new Horse({ species: "horse", coat: coats[i], blaze: r() < 0.5 ? "#f2efe8" : undefined, socks: r() < 0.4 ? "#f2efe8" : undefined });
    h.root.position.set(x - 6 + i * 6, 0, z + (r() - 0.5) * 6); h.root.rotation.y = r() * Math.PI * 2; h.root.traverse((o) => { o.castShadow = true; }); p.add(h.root);
  }
  // a hay pile and a covered wagon by the gate
  const hay = M("#d8b85a", 1);
  for (let i = 0; i < 4; i++) box(p, 2.2, 1.2, 1.4, hay, x - W / 2 - 3, i < 3 ? 0 : 1.2, z - 4 + (i % 3) * 1.5);
};
const coveredWagon = (p: THREE.Object3D, x: number, z: number, ry: number) => {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; p.add(g);
  box(g, 3.2, 1.4, 8, planks("#7a5a3a", 701, false, [1, 2]), 0, 1.6, 0);
  for (let i = 0; i < 4; i++) { const hoop = new THREE.Mesh(new THREE.CylinderGeometry(1.7, 1.7, 1.9, 16, 1, true, -Math.PI / 2, Math.PI), M("#efe8d6", 0.95)); hoop.rotation.z = Math.PI / 2; hoop.rotation.y = 0; hoop.position.set(0, 3.0, -3 + i * 2); (hoop.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide; hoop.rotation.set(0, 0, 0); hoop.rotateX(Math.PI / 2); hoop.rotateY(Math.PI / 2); g.add(hoop); }
  for (const zz of [-2.8, 2.8]) for (const sx of [-1, 1]) wagonWheel(g, sx * 1.75, zz, Math.PI / 2 + 0.0);
  box(g, 0.2, 0.2, 4, M("#5a3a22"), 0, 1.0, 6);
};
/** telegraph poles along the road out of town */
const telegraph = (p: THREE.Object3D, from: number, to: number, z: number) => {
  const m = M("#6a5040", 0.9), wire = M("#1a1a1a", 0.6);
  const xs: number[] = []; for (let x = from; x <= to; x += 22) xs.push(x);
  for (const x of xs) { cyl(p, 0.2, 0.25, 11, m, x, 0, z, 6); box(p, 2.4, 0.2, 0.2, m, x, 10, z); }
  for (let i = 0; i < xs.length - 1; i++) for (const dx of [-1, 1]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.02, 22, 3), wire); w.rotation.z = Math.PI / 2; w.position.set(xs[i] + 11, 10.1, z + dx * 0); w.position.z = z; w.position.y = 10.25; p.add(w); }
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
  for (const [x, z] of [[-14, -7.9], [-12.4, -7.8], [11, -7.9], [20, -7.8], [-22, 7.9], [15, 7.9], [16.6, 8.0]] as const) if (d(x, z)) barrel(root, x, z, r, r() * 3);
  for (const [x, z, sz] of [[-17, -8.0, 1.6], [-18.2, -7.7, 1.1], [24, 8.0, 1.5], [9.6, 8.0, 1.2]] as const) crate(root, x, z, sz, r() * 0.5, Math.floor(r() * 99));
  for (const [x, z] of [[-6, -8.2], [26, -8.2], [-28, 8.2], [4, 8.2]] as const) hitchRail(root, x, z, 4);
  if (p.trough !== false) trough(root, 6, -7.4);
  wagonWheel(root, 13.5, -8.8, 0.1);
  wagonWheel(root, -9.5, 8.9, Math.PI);
  for (const [x, z] of [[-38, -8.4], [34, 8.4], [-50, 8.6]] as const) tumbleweed(root, x, z, r);
  // the street ends open to the desert on both sides: cacti, a water tower and a windmill
  for (const [x, z, sc] of [[-62, -14, 1.2], [-60, 16, 0.9], [62, 14, 1.1], [100, 9, 1.3], [-90, 15, 1.0], [95, -24, 1.2], [-110, -30, 1.4], [40, 40, 1.1], [-30, -45, 1.2], [20, 48, 0.9]] as const) cactus(root, x, z, sc, r);
  waterTower(root, 44, -30);
  windmill(root, -52, -34);
  // sheds and outhouses behind both rows, so gaps between the fronts show more town, not empty desert
  for (let i = 0; i < 14; i++) {
    const side = i % 2 ? 1 : -1, x = -45 + (i / 14) * 90 + r() * 4, z = side * (30 + r() * 8), w = 5 + r() * 5, h = 4 + r() * 4;
    box(root, w, h, 5 + r() * 4, planks(["#7a5a3e", "#8a6a48", "#6a4a30"][i % 3], 300 + i, true, [w / 4, h / 4]), x, 0, z, r() * 0.3);
    const rf = box(root, w + 0.6, 0.3, 6 + r() * 3, M("#4a3a2e", 0.9), x, h, z, r() * 0.3); rf.rotation.x = side * 0.15;
  }
  // both ends of the street are closed with something to look at: the church west, the corral and barn east
  church(root, -72, 0, night);
  corral(root, 74, -2, r);
  coveredWagon(root, 58, 12, 0.3);
  telegraph(root, -200, -80, 20);
  telegraph(root, 90, 220, -20);
  desert(root, night, r, p.mesas !== false);
  if (!night) clouds(root, p.clouds ?? 5, r);
  const weeds = p.tumbleweeds ?? [{ z: -7.6, x0: -16, speed: 0.15, size: 1.3 }, { z: 7.4, x0: -30, speed: 0.12, size: 1.1 }];
  return weeds.map((w) => rolling(root, w, makeRng(s + Math.round(w.x0 * 7 + w.z * 13))));
};
