// "pirateShip" (added 2026-12-05 for "pirate"): a fully dressed three-masted sailing ship on an open, moving sea.
// The ship you stand on sits at the origin: its main deck is at y = 0, the bow points to +X, port side is -Z.
//   main deck (clear for actors): x -12..13, z -4.5..4.5. Masts stand at x 0 (main) and x 12 (fore); keep actors off
//   a 1.2-stud circle round them and off the hatch grating at x 5..8, z -1.4..1.4.
//   quarterdeck (raised, 3 high): x -23..-13; the ship's wheel at x -15.5, z 0 (helmsman stands at x -17, facing +X);
//   stairs up from the main deck at z -4..-2.4 and 2.4..4, x -13..-10. Actors there need lift [{f:0,y:3}].
//   forecastle (raised, 2.4 high): x 15..23, with the bowsprit beyond.
//   cannons: four a side along the main deck bulwarks (x -8, -3, 3, 8), muzzles out through gun ports.
//   sea level y -3.6; the bulwark tops are at y 2.1 (main deck), so a standing actor sees the sea over the rail.
// Params:
//   hero: { style: "pirate" | "navy" }        the ship at the origin (default pirate)
//   ships: [{ style, x, z, ry, scale?, keys?: [{ f, x, z, ry }] , sails? }]  other ships on the sea; keys move them
//   sails: "set" | "furled" | { drop: frame }  the hero ship's sails (drop = furled until the frame, then they fall open)
//   wheel: [{ f, a }]                          the wheel's turn in degrees over time (eased between keys)
//   sea: { speed? (studs/s the water streams past, sailing), chop? (wave height, default 1), color? }
//   flag: false                                hide the hero's flag; flagArt: "skull" | "flamingo" (the last shot)
//   splashes: [{ f, x, z, size? }]             cannonball splashes (a white column that rises and falls)
import * as THREE from "three";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { makeRng, type Rng } from "../tex/pocRng";
import type { Vfx } from "../vfx";

type Style = "pirate" | "navy";
type ShipKey = { f: number; x: number; z: number; ry: number };
type ShipSpec = { style: Style; x: number; z: number; ry?: number; scale?: number; keys?: ShipKey[]; sails?: "set" | "furled" };
export type PirateShipParams = {
  hero?: { style?: Style }; ships?: ShipSpec[]; sails?: "set" | "furled" | { drop: number };
  wheel?: { f: number; a: number }[]; sea?: { speed?: number; chop?: number; color?: string };
  flag?: boolean; flagArt?: "skull" | "flamingo"; splashes?: { f: number; x: number; z: number; size?: number }[]; seed?: number;
};

const FPS = 30, SEA_Y = -3.6;
const M = (color: string, rough = 0.85, metal = 0) => new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: metal });
const shade = (hex: string, k: number) => "#" + new THREE.Color(hex).multiplyScalar(k).getHexString();
const box = (p: THREE.Object3D, w: number, h: number, d: number, m: THREE.Material | THREE.Material[], x: number, y: number, z: number, ry = 0) => {
  const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y + h / 2, z); o.rotation.y = ry; o.castShadow = true; o.receiveShadow = true; p.add(o); return o;
};
const cyl = (p: THREE.Object3D, r0: number, r1: number, h: number, m: THREE.Material, x: number, y: number, z: number, seg = 14) => {
  const o = new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), m); o.position.set(x, y + h / 2, z); o.castShadow = true; o.receiveShadow = true; p.add(o); return o;
};
const mk = (w: number, h: number) => { const c = document.createElement("canvas"); c.width = w; c.height = h; return { c, g: c.getContext("2d")! }; };
const tex = (c: HTMLCanvasElement, repeat: [number, number] = [1, 1]) => {
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...repeat); t.anisotropy = 8; t.colorSpace = THREE.SRGBColorSpace; return t;
};
const speck = (g: CanvasRenderingContext2D, w: number, h: number, r: Rng, n: number, a: number) => {
  for (let i = 0; i < n; i++) { g.fillStyle = r() < 0.55 ? `rgba(0,0,0,${a * (0.5 + r())})` : `rgba(255,255,255,${a * 0.7 * r()})`; const s = 1 + r() * 2.5; g.fillRect(r() * w, r() * h, s, s); }
};
const ease = (t: number) => t * t * (3 - 2 * t);
const keyed = <K extends { f: number }>(keys: K[], f: number, get: (k: K) => number) => {
  if (!keys.length) return 0;
  if (f <= keys[0].f) return get(keys[0]);
  for (let i = 1; i < keys.length; i++) if (f <= keys[i].f) { const a = keys[i - 1], b = keys[i], t = ease((f - a.f) / Math.max(1, b.f - a.f)); return get(a) + (get(b) - get(a)) * t; }
  return get(keys[keys.length - 1]);
};

// ---------------------------------------------------------------- materials
/** planking: boards along U, tarred seams, butt joints, nails, grain and wear; paint bands for hull stripes */
const plankMat = (base: string, seed: number, repeat: [number, number], o: { bands?: { v0: number; v1: number; color: string }[]; deck?: boolean } = {}) => {
  const S = 1024, { c, g } = mk(S, S), r = makeRng(seed), rows = 16, h = S / rows;
  for (let i = 0; i < rows; i++) {
    g.fillStyle = shade(base, 0.82 + r() * 0.3); g.fillRect(0, i * h, S, h);
    for (let k = 0; k < 18; k++) { g.strokeStyle = `rgba(0,0,0,${0.04 + r() * 0.07})`; g.lineWidth = 1; g.beginPath(); const y = i * h + r() * h; g.moveTo(0, y); for (let x = 0; x <= S; x += 64) g.lineTo(x, y + Math.sin(x * 0.02 + k) * 1.5); g.stroke(); }
    let x = r() * 200; while (x < S) { g.fillStyle = "rgba(20,12,6,0.6)"; g.fillRect(x, i * h, 3, h); for (const dy of [0.25, 0.75]) { g.fillStyle = "rgba(30,24,20,0.75)"; g.fillRect(x + 6, i * h + h * dy - 2, 4, 4); g.fillRect(x - 8, i * h + h * dy - 2, 4, 4); } x += 180 + r() * 260; }
    g.fillStyle = o.deck ? "rgba(25,18,12,0.85)" : "rgba(15,10,6,0.7)"; g.fillRect(0, i * h, S, o.deck ? 4 : 3); // tarred seam
  }
  for (const b of o.bands ?? []) { g.fillStyle = b.color; g.fillRect(0, b.v0 * S, S, (b.v1 - b.v0) * S); g.fillStyle = "rgba(0,0,0,0.25)"; g.fillRect(0, b.v0 * S, S, 3); g.fillRect(0, b.v1 * S - 3, S, 3); }
  for (let i = 0; i < 60; i++) { g.fillStyle = `rgba(${o.deck ? "220,200,170" : "120,100,80"},${0.06 + r() * 0.1})`; g.beginPath(); g.ellipse(r() * S, r() * S, 20 + r() * 80, 6 + r() * 20, 0, 0, Math.PI * 2); g.fill(); } // wear and salt
  speck(g, S, S, r, 6000, 0.08);
  return new THREE.MeshStandardMaterial({ map: tex(c, repeat), roughness: 0.9 });
};
/** sailcloth: vertical panels, seams, a few patches, reef points, grime toward the foot */
const sailTex = (seed: number, base: string, patches: boolean) => {
  const S = 512, { c, g } = mk(S, S), r = makeRng(seed);
  g.fillStyle = base; g.fillRect(0, 0, S, S);
  for (let i = 0; i < 9; i++) { g.fillStyle = `rgba(0,0,0,${0.02 + r() * 0.04})`; g.fillRect((i * S) / 9, 0, S / 9, S); g.fillStyle = "rgba(90,70,40,0.35)"; g.fillRect((i * S) / 9, 0, 2, S); }
  const gd = g.createLinearGradient(0, 0, 0, S); gd.addColorStop(0, "rgba(0,0,0,0)"); gd.addColorStop(1, "rgba(80,60,30,0.18)"); g.fillStyle = gd; g.fillRect(0, 0, S, S);
  for (const y of [0.18, 0.3]) for (let x = 12; x < S; x += 22) { g.fillStyle = "rgba(60,45,30,0.5)"; g.fillRect(x, y * S, 2, 10); }
  if (patches) for (let i = 0; i < 4; i++) { const x = r() * S * 0.8, y = 0.4 * S + r() * S * 0.5, w = 30 + r() * 40, h = 24 + r() * 30; g.fillStyle = r() < 0.5 ? "rgba(150,120,80,0.45)" : "rgba(220,210,180,0.7)"; g.fillRect(x, y, w, h); g.strokeStyle = "rgba(60,45,30,0.5)"; g.setLineDash([3, 3]); g.strokeRect(x, y, w, h); g.setLineDash([]); }
  g.strokeStyle = "rgba(80,60,40,0.6)"; g.lineWidth = 6; g.strokeRect(0, 0, S, S); // bolt rope
  speck(g, S, S, r, 2500, 0.05);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
};
const flagTex = (art: "skull" | "flamingo" | "navy") => {
  const W = 512, H = 320, { c, g } = mk(W, H);
  if (art === "navy") {
    g.fillStyle = "#1e2a6a"; g.fillRect(0, 0, W, H);
    g.strokeStyle = "#e8c050"; g.fillStyle = "#e8c050"; g.lineWidth = 16; // a gold anchor
    g.beginPath(); g.moveTo(W / 2, 70); g.lineTo(W / 2, 250); g.stroke();
    g.beginPath(); g.arc(W / 2, 160, 85, 0.25 * Math.PI, 0.75 * Math.PI); g.stroke();
    g.beginPath(); g.moveTo(W / 2 - 50, 105); g.lineTo(W / 2 + 50, 105); g.stroke();
    g.beginPath(); g.arc(W / 2, 55, 18, 0, Math.PI * 2); g.lineWidth = 10; g.stroke();
    g.fillStyle = "#f2efe8"; g.fillRect(0, 0, W, 18); g.fillRect(0, H - 18, W, 18);
  } else {
    g.fillStyle = "#121214"; g.fillRect(0, 0, W, H);
    if (art === "skull") {
      g.strokeStyle = "#f2eee4"; g.lineWidth = 26; g.lineCap = "round";
      g.beginPath(); g.moveTo(160, 230); g.lineTo(352, 290); g.moveTo(352, 230); g.lineTo(160, 290); g.stroke();
      g.fillStyle = "#f2eee4"; g.beginPath(); g.arc(256, 135, 80, 0, Math.PI * 2); g.fill(); g.fillRect(206, 170, 100, 60);
      g.fillStyle = "#121214"; for (const ex of [226, 286]) { g.beginPath(); g.arc(ex, 135, 22, 0, Math.PI * 2); g.fill(); }
      g.beginPath(); g.moveTo(256, 160); g.lineTo(244, 186); g.lineTo(268, 186); g.closePath(); g.fill();
      for (const tx of [222, 246, 270]) g.fillRect(tx, 200, 12, 28);
    } else { // the crew's new flag: a pink flamingo
      g.fillStyle = "#f58ab8"; g.beginPath(); g.ellipse(270, 200, 90, 55, 0, 0, Math.PI * 2); g.fill();
      g.lineWidth = 26; g.strokeStyle = "#f58ab8"; g.lineCap = "round"; g.beginPath(); g.moveTo(200, 180); g.quadraticCurveTo(150, 120, 190, 80); g.stroke();
      g.beginPath(); g.arc(200, 72, 26, 0, Math.PI * 2); g.fill();
      g.fillStyle = "#121214"; g.beginPath(); g.moveTo(220, 70); g.lineTo(250, 92); g.lineTo(222, 86); g.closePath(); g.fill();
      g.strokeStyle = "#f58ab8"; g.lineWidth = 8; g.beginPath(); g.moveTo(280, 250); g.lineTo(280, 305); g.moveTo(300, 250); g.lineTo(310, 305); g.stroke();
    }
  }
  const r = makeRng(art.length); speck(g, W, H, r, 1500, 0.08);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
};

// ---------------------------------------------------------------- hull shape
type Hull = { L: number; B: number; keel: number; halfBeam: (x: number) => number; top: (x: number) => number };
const hullShape = (L: number, B: number, keel: number): Hull => {
  const x0 = -L / 2, x1 = L / 2;
  const halfBeam = (x: number) => {
    const u = (x - x0) / L; // 0 stern .. 1 bow
    if (u < 0.2) return (B / 2) * (0.82 + 0.18 * Math.sin((u / 0.2) * Math.PI / 2));
    if (u < 0.62) return B / 2;
    const v = (u - 0.62) / 0.38; return (B / 2) * Math.sqrt(Math.max(0, 1 - v * v * v));
  };
  const top = (x: number) => (x < x0 + 10 ? 5.1 : x > x1 - 8.5 ? 4.5 : 2.1) + (x < x0 + 10 ? (x0 + 10 - x) * 0.05 : 0); // bulwark top (sheer)
  return { L, B, keel, halfBeam, top };
};
/** hull skin from the keel up to the bulwark top, both sides plus a flat transom; UV u = x, v = height */
const hullGeometry = (h: Hull, inset = 0, fromY?: number) => {
  const nx = 60, ny = 14, pos: number[] = [], uv: number[] = [], idx: number[] = [];
  const xs = Array.from({ length: nx + 1 }, (_, i) => -h.L / 2 + (i / nx) * h.L * 0.999);
  for (const side of [-1, 1]) {
    const base = pos.length / 3;
    for (const x of xs) {
      const top = h.top(x), bot = fromY ?? -h.keel + Math.max(0, (x - h.L * 0.3)) * 0.25, hb = Math.max(0.05, h.halfBeam(x) - inset);
      for (let j = 0; j <= ny; j++) {
        const t = j / ny, y = bot + (top - bot) * t;
        const below = fromY !== undefined ? 1 : Math.min(1, Math.pow(Math.max(0, t), 0.45) * 1.08); // the bottom curves in to the keel
        pos.push(x, y, side * hb * (fromY !== undefined ? 1 : below)); uv.push(x / 4, y / 4);
      }
    }
    for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) {
      const a = base + i * (ny + 1) + j, b = a + ny + 1;
      if (side > 0) idx.push(a, b, a + 1, b, b + 1, a + 1); else idx.push(a, a + 1, b, b, a + 1, b + 1);
    }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals();
  return g;
};
/** a flat deck following the hull outline between x0 and x1 at height y */
const deckGeometry = (h: Hull, x0: number, x1: number, y: number, inset = 0.25) => {
  const s = new THREE.Shape(), n = 40;
  for (let i = 0; i <= n; i++) { const x = x0 + ((x1 - x0) * i) / n; const z = Math.max(0.05, h.halfBeam(x) - inset); i ? s.lineTo(x, z) : s.moveTo(x, z); }
  for (let i = n; i >= 0; i--) { const x = x0 + ((x1 - x0) * i) / n; s.lineTo(x, -Math.max(0.05, h.halfBeam(x) - inset)); }
  const g = new THREE.ShapeGeometry(s); g.rotateX(-Math.PI / 2); g.translate(0, y, 0); // face up
  const uv = g.attributes.uv as THREE.BufferAttribute, p = g.attributes.position as THREE.BufferAttribute;
  for (let i = 0; i < uv.count; i++) uv.setXY(i, p.getX(i) / 4, p.getZ(i) / 4);
  return g;
};

/** a rope as a thin cylinder from a to b */
const ropeGeo = (a: THREE.Vector3, b: THREE.Vector3, r: number) => {
  const d = b.clone().sub(a), len = d.length(), g = new THREE.CylinderGeometry(r, r, len, 5, 1, true);
  g.translate(0, len / 2, 0);
  const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize());
  g.applyQuaternion(q); g.translate(a.x, a.y, a.z); return g;
};

// ---------------------------------------------------------------- deck dressing
const barrel = (p: THREE.Object3D, x: number, y: number, z: number, r: Rng) => {
  const wood = M(shade("#8a5a32", 0.85 + r() * 0.3), 0.85), hoop = M("#3a3438", 0.5, 0.5);
  const b = new THREE.Mesh(new THREE.CylinderGeometry(0.62, 0.62, 1.5, 16), wood); b.scale.set(1, 1, 1); b.position.set(x, y + 0.75, z); b.castShadow = b.receiveShadow = true; p.add(b);
  const bulge = new THREE.Mesh(new THREE.SphereGeometry(0.7, 16, 10), wood); bulge.scale.set(1, 0.95, 1); bulge.position.set(x, y + 0.75, z); bulge.castShadow = true; p.add(bulge);
  for (const dy of [0.2, 0.55, 0.95, 1.3]) { const t = new THREE.Mesh(new THREE.TorusGeometry(dy > 0.4 && dy < 1.1 ? 0.7 : 0.64, 0.04, 6, 20), hoop); t.rotation.x = Math.PI / 2; t.position.set(x, y + dy, z); p.add(t); }
  cyl(p, 0.6, 0.6, 0.04, M("#6a4426", 0.9), x, y + 1.5, z);
};
const crate = (p: THREE.Object3D, x: number, y: number, z: number, s: number, ry: number, r: Rng) => {
  const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry; p.add(g);
  box(g, s, s, s, plankMat("#9a7448", Math.floor(r() * 999), [s / 4, s / 4]), 0, 0, 0);
  const slat = M("#6a4a2a", 0.9);
  for (const sz of [-1, 1]) { box(g, s + 0.04, 0.16, 0.06, slat, 0, s * 0.1, sz * s / 2); box(g, s + 0.04, 0.16, 0.06, slat, 0, s * 0.8, sz * s / 2); box(g, 0.14, s, 0.06, slat, 0, 0, sz * s / 2).rotation.z = 0.78; }
};
const ropeCoil = (p: THREE.Object3D, x: number, y: number, z: number, rad = 0.7) => {
  const m = M("#b89a68", 0.95);
  for (let k = 0; k < 4; k++) { const t = new THREE.Mesh(new THREE.TorusGeometry(rad - k * 0.12, 0.08, 6, 22), m); t.rotation.x = Math.PI / 2; t.position.set(x, y + 0.08 + k * 0.13, z); t.castShadow = true; p.add(t); }
};
const cannon = (p: THREE.Object3D, x: number, y: number, z: number, side: number, navy: boolean) => {
  const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = side > 0 ? 0 : Math.PI; p.add(g); // barrel points to +Z (starboard) or -Z
  const wood = M(navy ? "#7a2a22" : "#6a4426", 0.85), iron = M("#2a2a2e", 0.45, 0.6);
  box(g, 1.3, 0.55, 2.2, wood, 0, 0.35, -0.6);  // carriage
  box(g, 1.3, 0.4, 1.2, wood, 0, 0.9, -1.0);
  for (const sx of [-1, 1]) for (const dz of [-1.4, 0.2]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(0.36, 0.36, 0.2, 14), wood); w.rotation.z = Math.PI / 2; w.position.set(sx * 0.72, 0.36, dz); w.castShadow = true; g.add(w); }
  const bar = new THREE.Mesh(new THREE.CylinderGeometry(0.26, 0.38, 3.2, 16), iron); bar.rotation.x = Math.PI / 2; bar.position.set(0, 1.25, 0.6); bar.castShadow = true; g.add(bar);
  for (const dz of [-0.6, 0.7, 2.1]) { const ring = new THREE.Mesh(new THREE.TorusGeometry(dz < 0 ? 0.39 : dz < 1 ? 0.34 : 0.29, 0.05, 6, 16), iron); ring.position.set(0, 1.25, dz); g.add(ring); }
  const cas = new THREE.Mesh(new THREE.SphereGeometry(0.2, 10, 8), iron); cas.position.set(0, 1.25, -1.05); g.add(cas);
  const muzzle = new THREE.Mesh(new THREE.CircleGeometry(0.17, 12), M("#050505", 1)); muzzle.position.set(0, 1.25, 2.21); g.add(muzzle);
  for (const sx of [-1, 1]) { const rope = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.04, 1.6, 5), M("#b89a68", 0.95)); rope.rotation.z = Math.PI / 2 + sx * 0.6; rope.position.set(sx * 0.9, 1.0, 1.0); g.add(rope); } // breeching rope
  return g;
};
const ballPile = (p: THREE.Object3D, x: number, y: number, z: number) => {
  const m = M("#1e1e22", 0.5, 0.5), r = 0.24;
  for (let l = 0; l < 3; l++) for (let i = 0; i < 3 - l; i++) for (let j = 0; j < 3 - l; j++) { const s = new THREE.Mesh(new THREE.SphereGeometry(r, 10, 8), m); s.position.set(x + (i - (2 - l) / 2) * r * 2, y + r + l * r * 1.5, z + (j - (2 - l) / 2) * r * 2); s.castShadow = true; p.add(s); }
};
const grating = (p: THREE.Object3D, x: number, y: number, z: number, w: number, d: number) => {
  const m = M("#7a5634", 0.9), dark = M("#140e08", 1);
  box(p, w + 0.4, 0.35, d + 0.4, M("#5a3a22", 0.9), x, y, z);  // coaming
  box(p, w, 0.36, d, dark, x, y, z);
  for (let i = 0; i <= 8; i++) { box(p, 0.08, 0.38, d, m, x - w / 2 + (i * w) / 8, y, z); box(p, w, 0.38, 0.08, m, x, y, z - d / 2 + (i * d) / 8); }
};
const lantern = (p: THREE.Object3D, x: number, y: number, z: number, s = 1) => {
  const brass = M("#b8902a", 0.35, 0.7), glass = new THREE.MeshStandardMaterial({ color: "#ffd890", emissive: new THREE.Color("#ffb040"), emissiveIntensity: 0.9, roughness: 0.2 });
  cyl(p, 0.3 * s, 0.3 * s, 0.7 * s, glass, x, y, z, 6);
  cyl(p, 0.36 * s, 0.36 * s, 0.1 * s, brass, x, y, z, 6); cyl(p, 0.05 * s, 0.38 * s, 0.35 * s, brass, x, y + 0.7 * s, z, 6);
  for (let k = 0; k < 6; k++) { const a = (k / 6) * Math.PI * 2; box(p, 0.04 * s, 0.7 * s, 0.04 * s, brass, x + Math.sin(a) * 0.3 * s, y, z + Math.cos(a) * 0.3 * s); }
};
const wheelOf = (p: THREE.Object3D, x: number, y: number, z: number) => {
  const wood = M("#7a4a26", 0.6), brass = M("#c8a040", 0.3, 0.7);
  const stand = new THREE.Group(); stand.position.set(x, y, z); p.add(stand);
  for (const sz of [-0.35, 0.35]) box(stand, 0.4, 2.8, 0.25, wood, 0.0, 0, sz);
  box(stand, 0.7, 0.3, 1.1, wood, 0, 0, 0);
  const wheel = new THREE.Group(); wheel.position.set(-0.35, 2.75, 0); stand.add(wheel); // turns about the X axis (faces the helmsman aft)
  const rim = new THREE.Mesh(new THREE.TorusGeometry(1.15, 0.1, 8, 32), wood); rim.rotation.y = Math.PI / 2; wheel.add(rim);
  const rim2 = new THREE.Mesh(new THREE.TorusGeometry(0.9, 0.06, 6, 28), wood); rim2.rotation.y = Math.PI / 2; wheel.add(rim2);
  const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.28, 0.4, 16), brass); hub.rotation.z = Math.PI / 2; wheel.add(hub);
  for (let k = 0; k < 8; k++) {
    const a = (k / 8) * Math.PI * 2, sp = new THREE.Group(); sp.rotation.x = a; wheel.add(sp);
    const spoke = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.08, 1.15, 8), wood); spoke.position.y = 0.58; sp.add(spoke);
    const handle = new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.06, 0.55, 8), wood); handle.position.y = 1.45; sp.add(handle);
    const knob = new THREE.Mesh(new THREE.SphereGeometry(0.1, 8, 6), wood); knob.position.y = 1.74; sp.add(knob);
  }
  wheel.traverse((o) => { o.castShadow = true; });
  return wheel;
};
const balustrade = (p: THREE.Object3D, x0: number, x1: number, z0: number, z1: number, y: number, h = 1.6) => {
  const wood = M("#6a3e22", 0.7), len = Math.hypot(x1 - x0, z1 - z0), n = Math.max(2, Math.round(len / 0.5)), ang = Math.atan2(x1 - x0, z1 - z0);
  for (let i = 0; i <= n; i++) { const t = i / n, x = x0 + (x1 - x0) * t, z = z0 + (z1 - z0) * t; cyl(p, 0.09, 0.12, h - 0.2, wood, x, y + 0.1, z, 8); const bl = new THREE.Mesh(new THREE.SphereGeometry(0.13, 8, 6), wood); bl.position.set(x, y + h * 0.45, z); p.add(bl); }
  const rail = box(p, 0.3, 0.18, len + 0.2, wood, (x0 + x1) / 2, y + h - 0.1, (z0 + z1) / 2); rail.rotation.y = ang;
  const sill = box(p, 0.28, 0.12, len + 0.2, wood, (x0 + x1) / 2, y, (z0 + z1) / 2); sill.rotation.y = ang;
};

// ---------------------------------------------------------------- the ship
type ShipBuild = { root: THREE.Group; wheel: THREE.Group | null; sails: { mesh: THREE.Mesh; yard: THREE.Object3D; h: number }[]; furled: THREE.Object3D[]; flag: THREE.Mesh | null };
const buildShip = (style: Style, seed: number, opts: { detail: boolean; flagArt: "skull" | "flamingo" | "navy" }): ShipBuild => {
  const navy = style === "navy", r = makeRng(seed), root = new THREE.Group();
  const h = hullShape(46, 13, 7.5);
  const hullBase = navy ? "#2a2a30" : "#5a3a22";
  const bands = navy ? [{ v0: 0.31, v1: 0.39, color: "#d8a840" }, { v0: 0.5, v1: 0.58, color: "#d8a840" }] : [{ v0: 0.44, v1: 0.5, color: "#c8a040" }, { v0: 0.28, v1: 0.31, color: "#8a2a22" }];
  // planks run along x: UV u = x / 4 (one canvas per 4 studs wide is too tight; use repeat)
  const outer = plankMat(hullBase, seed + 1, [0.5, 0.5], { bands });
  outer.side = THREE.FrontSide;
  const hull = new THREE.Mesh(hullGeometry(h), outer); hull.castShadow = true; hull.receiveShadow = true; root.add(hull);
  // inside of the bulwarks, painted (red on navy ships, plain wood on the pirate)
  const inner = new THREE.Mesh(hullGeometry(h, 0.35, -0.2), plankMat(navy ? "#8a2a22" : "#7a5634", seed + 2, [0.5, 0.5])); inner.material.side = THREE.BackSide; inner.receiveShadow = true; root.add(inner);
  // a wide cap rail along the bulwark top
  const capM = M(navy ? "#1e1e24" : "#3a2414", 0.7);
  for (const side of [-1, 1]) { const pts: THREE.BufferGeometry[] = []; for (let i = 0; i < 46; i++) { const x = -22.9 + i, x2 = x + 1, a = new THREE.Vector3(x, h.top(x) + 0.08, side * (h.halfBeam(x) - 0.17)), b = new THREE.Vector3(x2, h.top(x2) + 0.08, side * (h.halfBeam(x2) - 0.17)); const geo = ropeGeo(a, b, 0.24); pts.push(geo); } const m = new THREE.Mesh(mergeGeometries(pts), capM); m.castShadow = true; root.add(m); }
  // transom (stern) with the great cabin windows and a name board
  const stern = new THREE.Group(); stern.position.set(-23, 0, 0); root.add(stern);
  const tw = h.halfBeam(-23) * 2;
  box(stern, 0.5, 12.6, tw, plankMat(hullBase, seed + 3, [0.6, 1.4], { bands }), 0, -7.5, 0);
  const glass = new THREE.MeshStandardMaterial({ color: "#ffd890", emissive: new THREE.Color("#c88a30"), emissiveIntensity: 0.25, roughness: 0.15, metalness: 0.3 });
  for (let i = 0; i < 5; i++) { const z = -tw / 2 + 1.4 + (i * (tw - 2.8)) / 4; box(stern, 0.3, 1.6, 1.3, M(navy ? "#d8a840" : "#c8a040", 0.5), -0.2, 1.4, z); box(stern, 0.32, 1.3, 1.0, glass, -0.22, 1.55, z); box(stern, 0.34, 0.06, 1.0, capM, -0.23, 2.15, z); box(stern, 0.34, 1.3, 0.06, capM, -0.23, 1.55, z); }
  box(stern, 0.4, 0.6, tw * 0.7, M(navy ? "#1e2a6a" : "#2a1a10", 0.6), -0.3, -1.6, 0); // name board
  lantern(root, -23.6, 5.4, 0, 1.6); lantern(root, -23.4, 5.0, -4.6, 1.2); lantern(root, -23.4, 5.0, 4.6, 1.2);
  // decks
  const deckM = plankMat(navy ? "#c8ae86" : "#a8865a", seed + 4, [1, 1], { deck: true });
  for (const [x0, x1, y] of [[-12.9, 15, 0], [-22.9, -13, 3], [15, 22.6, 2.4]] as const) { const d = new THREE.Mesh(deckGeometry(h, x0, x1, y), deckM); d.receiveShadow = true; root.add(d); }
  // the step walls under the raised decks (with the cabin door and windows under the quarterdeck)
  const wallM = plankMat(navy ? "#8a2a22" : "#6a4426", seed + 5, [0.5, 0.5]);
  const qw = h.halfBeam(-13) * 2 - 0.6, fw = h.halfBeam(15) * 2 - 0.6;
  box(root, 0.4, 3, qw, wallM, -13, 0, 0); box(root, 0.4, 2.4, fw, wallM, 15, 0, 0);
  const door = M("#3a2414", 0.7);
  box(root, 0.5, 2.6, 1.8, door, -12.85, 0, 0); box(root, 0.55, 0.1, 2.0, capM, -12.85, 2.6, 0);
  cyl(root, 0.08, 0.08, 0.06, M("#c8a040", 0.3, 0.7), -12.55, 1.2, 0.6);
  for (const z of [-1.8, 1.8]) { box(root, 0.5, 0.9, 0.9, M("#c8a040", 0.5), -12.85, 1.4, z); box(root, 0.52, 0.7, 0.7, glass, -12.85, 1.5, z); }
  // stairs up to the quarterdeck on both sides, and down from the forecastle
  for (const sz of [-1, 1]) {
    for (let k = 0; k < 6; k++) box(root, 0.55, 0.5 * (k + 1), 1.6, M("#8a6a42", 0.85), -10.2 - k * 0.5, 0, sz * 3.3);
    balustrade(root, -13, -10, sz * 4.2, sz * 4.2, 0, 1.5);
  }
  balustrade(root, -13.1, -13.1, -2.2, 2.2, 3, 1.5);                      // quarterdeck front rail
  for (const sz of [-1, 1]) balustrade(root, -13.1, -13.1, sz * 2.5, sz * (h.halfBeam(-13) - 0.4), 3, 1.5);
  balustrade(root, 15.1, 15.1, -fw / 2 + 0.2, -1.4, 2.4, 1.4); balustrade(root, 15.1, 15.1, 1.4, fw / 2 - 0.2, 2.4, 1.4);
  for (let k = 0; k < 5; k++) box(root, 0.5, 0.48 * (k + 1), 2.2, M("#8a6a42", 0.85), 14.6 - k * 0.5, 0, 0);
  // the wheel on the quarterdeck, binnacle in front of it
  const wheel = wheelOf(root, -15.5, 3, 0);
  cyl(root, 0.4, 0.5, 1.5, M("#6a3e22", 0.7), -13.9, 3, 0); const bin = new THREE.Mesh(new THREE.SphereGeometry(0.42, 14, 10, 0, Math.PI * 2, 0, Math.PI / 2), M("#c8a040", 0.3, 0.7)); bin.position.set(-13.9, 4.5, 0); root.add(bin);
  // cannons along the main deck, both sides, through gun ports
  const portM = M("#0a0806", 1);
  for (const x of [-8, -3, 3, 8]) for (const side of [-1, 1]) {
    const hb = h.halfBeam(x);
    cannon(root, x, 0, side * (hb - 2.9), side, navy);
    for (const off of [-0.37, 0.02]) { const pt = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 1.1), portM); pt.position.set(x, 1.25, side * (hb + off)); pt.rotation.y = side > 0 ? (off < 0 ? Math.PI : 0) : (off < 0 ? 0 : Math.PI); root.add(pt); }
    const lid = box(root, 1.4, 1.3, 0.1, M(navy ? "#d8a840" : "#8a2a22", 0.8), x, 1.95, side * (hb + 0.1)); lid.rotation.x = side * -1.1; // gun-port lid swung up
  }
  // a lower gun deck's ports along the hull (closed on the pirate, open with muzzles on the navy ship)
  for (let i = 0; i < 11; i++) { const x = -17 + i * 3.4; for (const side of [-1, 1]) { const hb = h.halfBeam(x); if (hb < 3) continue; const pt = new THREE.Mesh(new THREE.PlaneGeometry(1.0, 0.95), navy ? portM : M("#3a2414", 0.8)); pt.position.set(x, -1.6, side * (hb + 0.03)); if (side < 0) pt.rotation.y = Math.PI; root.add(pt);
    if (navy) { const mz = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.24, 1.1, 10), M("#1a1a1e", 0.4, 0.6)); mz.rotation.x = Math.PI / 2; mz.position.set(x, -1.6, side * (hb + 0.5)); root.add(mz); } } }
  // channels (ledges for the shrouds) on the hull outside
  // masts, tops, yards, sails, rigging
  const mastM = M(navy ? "#c8a878" : "#8a6038", 0.7), yardM = M("#3a2414", 0.7), ropeM = M("#3a2c1e", 0.9), sailBase = navy ? "#f2efe4" : "#e2d4b0";
  const sails: ShipBuild["sails"] = [], furled: THREE.Object3D[] = [], ropes: THREE.BufferGeometry[] = [];
  const masts = [{ x: 12, y: 0, H: 36, yards: [9, 17, 25, 31], w: [17, 14, 11, 8] }, { x: 0, y: 0, H: 42, yards: [10, 19, 28, 36], w: [20, 17, 13, 9] }, { x: -16.5, y: 3, H: 28, yards: [8, 15, 21], w: [13, 10, 7] }];
  for (const [mi, m] of masts.entries()) {
    cyl(root, 0.42, 0.62, m.H * 0.62, mastM, m.x, m.y, 0, 16);
    cyl(root, 0.28, 0.38, m.H * 0.42, mastM, m.x, m.y + m.H * 0.58, 0, 12);
    for (let k = 0; k < 6; k++) { const t = new THREE.Mesh(new THREE.TorusGeometry(0.66, 0.06, 6, 14), M("#2a2420", 0.5, 0.4)); t.rotation.x = Math.PI / 2; t.position.set(m.x, m.y + 1.5 + k * 2.8, 0); root.add(t); } // iron bands
    // the top (platform) and the crow's nest on the main mast
    box(root, 3.6, 0.3, 4.6, yardM, m.x, m.y + m.H * 0.6, 0);
    if (mi === 1) { const nest = new THREE.Mesh(new THREE.CylinderGeometry(1.3, 1.1, 1.4, 14, 1, true), plankMat("#6a4426", seed + 9, [0.6, 0.3])); nest.position.set(m.x, m.y + m.H * 0.9 + 0.7, 0); (nest.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide; nest.castShadow = true; root.add(nest); box(root, 2.4, 0.2, 2.4, yardM, m.x, m.y + m.H * 0.9, 0); }
    // belaying-pin rail round the foot of the mast
    if (opts.detail) { box(root, 2.4, 0.18, 0.2, yardM, m.x, m.y + 1.6, -1.2); box(root, 2.4, 0.18, 0.2, yardM, m.x, m.y + 1.6, 1.2); for (const sz of [-1.2, 1.2]) for (let k = 0; k < 6; k++) cyl(root, 0.05, 0.05, 0.6, M("#c8a878", 0.6), m.x - 1 + k * 0.4, m.y + 1.4, sz, 6); for (const sx of [-1, 1]) for (const sz of [-1, 1]) box(root, 0.2, 1.8, 0.2, yardM, m.x + sx * 1.1, m.y, sz * 1.2); }
    for (const [yi, yy] of m.yards.entries()) {
      const w = m.w[yi], y = m.y + yy;
      const yard = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.26, w, 10), yardM); yard.rotation.x = Math.PI / 2; yard.position.set(m.x + 0.6, y, 0); yard.castShadow = true; root.add(yard);
      // footropes under the yard
      for (const sz of [-1, 1]) ropes.push(ropeGeo(new THREE.Vector3(m.x + 0.8, y - 0.8, sz * 0.6), new THREE.Vector3(m.x + 0.8, y - 0.6, sz * w * 0.48), 0.035));
      // the sail hangs from this yard down to the next one below (or toward the deck for the course)
      const below = yi === 0 ? m.y + (mi === 2 ? 5.5 : 6.5) : m.y + m.yards[yi - 1] + 0.4, sh = y - below - 0.2, sw0 = w * 0.96, sw1 = (yi === 0 ? w * 1.0 : m.w[yi - 1] * 0.95);
      const sg = new THREE.PlaneGeometry(1, 1, 12, 10), pos = sg.attributes.position as THREE.BufferAttribute;
      for (let i = 0; i < pos.count; i++) { const u = pos.getX(i), v = pos.getY(i) + 0.5; const wv = sw0 + (sw1 - sw0) * (1 - v); pos.setXYZ(i, u * wv, -(1 - v) * sh, Math.sin((u + 0.5) * Math.PI) * Math.sin(v * Math.PI * 0.9 + 0.15) * Math.min(3, sw0 * 0.12)); }
      sg.computeVertexNormals();
      const sail = new THREE.Mesh(sg, new THREE.MeshStandardMaterial({ map: sailTex(seed + mi * 10 + yi, sailBase, !navy), roughness: 0.95, side: THREE.DoubleSide }));
      sail.rotation.y = Math.PI / 2; sail.position.set(m.x + 0.9, y, 0); sail.castShadow = true; sail.receiveShadow = true; root.add(sail);
      sails.push({ mesh: sail, yard, h: sh });
      // the same sail furled: a lumpy roll along the top of the yard (shown instead when sails are furled)
      const roll = new THREE.Group(); roll.position.set(m.x + 0.75, y + 0.15, 0); root.add(roll);
      const rm = M(sailBase, 0.95);
      for (let k = 0; k < 10; k++) { const s = new THREE.Mesh(new THREE.SphereGeometry(0.45, 10, 8), rm); s.scale.set(0.9, 0.75, w / 10 * 0.9); s.position.z = -w * 0.42 + (k * w * 0.84) / 9; s.castShadow = true; roll.add(s); }
      for (let k = 0; k < 6; k++) { const g = new THREE.Mesh(new THREE.TorusGeometry(0.5, 0.04, 5, 12), ropeM); g.rotation.y = Math.PI / 2; g.position.z = -w * 0.35 + (k * w * 0.7) / 5; roll.add(g); }
      roll.visible = false; furled.push(roll);
    }
    // shrouds and ratlines down to the hull sides
    const top = m.y + m.H * 0.6, xs = [m.x - 1.6, m.x - 0.8, m.x, m.x + 0.8];
    for (const side of [-1, 1]) {
      const feet = xs.map((x) => new THREE.Vector3(x, h.top(x) + 0.2, side * (h.halfBeam(x) + 0.35)));
      const heads = xs.map(() => new THREE.Vector3(m.x, top, side * 1.6));
      for (let i = 0; i < xs.length; i++) ropes.push(ropeGeo(feet[i], heads[i], 0.06));
      if (opts.detail) for (let k = 1; k < 18; k++) { const t = k / 18; const a = feet[0].clone().lerp(heads[0], t), b = feet[xs.length - 1].clone().lerp(heads[xs.length - 1], t); ropes.push(ropeGeo(a, b, 0.03)); }
      ropes.push(ropeGeo(new THREE.Vector3(m.x, top + m.H * 0.3, side * 0.3), new THREE.Vector3(m.x - 3, h.top(m.x - 3) + 0.2, side * (h.halfBeam(m.x - 3) + 0.3)), 0.04)); // topmast backstay
      box(root, 5, 0.25, 0.8, yardM, m.x - 0.4, h.top(m.x) - 1.2, side * (h.halfBeam(m.x) + 0.35)); // channel
    }
    // stays forward to the next mast or the bowsprit
    const fwd = mi === 0 ? new THREE.Vector3(30, 7.5, 0) : new THREE.Vector3(masts[mi - 1].x, masts[mi - 1].y + masts[mi - 1].H * 0.45, 0);
    ropes.push(ropeGeo(new THREE.Vector3(m.x, top, 0), fwd, 0.07));
    ropes.push(ropeGeo(new THREE.Vector3(m.x, m.y + m.H * 0.95, 0), mi === 0 ? new THREE.Vector3(33, 8.6, 0) : new THREE.Vector3(masts[mi - 1].x, masts[mi - 1].y + masts[mi - 1].H * 0.85, 0), 0.05));
    // halyards and sheets hanging to the deck pin rails
    if (opts.detail) for (const [yi, yy] of m.yards.entries()) for (const sz of [-1, 1]) ropes.push(ropeGeo(new THREE.Vector3(m.x + 0.6, m.y + yy, sz * m.w[yi] * 0.47), new THREE.Vector3(m.x - 1, m.y + 1.7, sz * 1.2), 0.025));
  }
  // bowsprit and jib-boom, with two triangular jibs
  const bs = new THREE.Mesh(new THREE.CylinderGeometry(0.25, 0.45, 15, 12), mastM); bs.rotation.z = -Math.PI / 2 + 0.3; bs.position.set(28, 5.4, 0); bs.castShadow = true; root.add(bs);
  for (const [k, [ax, ay]] of ([[30, 7.5], [33, 8.6]] as const).entries()) {
    const sg = new THREE.BufferGeometry(); const mastTop = new THREE.Vector3(12, 18 + k * 8, 0);
    sg.setAttribute("position", new THREE.Float32BufferAttribute([ax, ay, 0, mastTop.x + 0.6, mastTop.y, 0, ax - 7 - k * 3, ay - 0.6 + k * 0.4 - 1.5, 0.6], 3));
    sg.setAttribute("uv", new THREE.Float32BufferAttribute([1, 0, 0, 1, 0, 0], 2)); sg.computeVertexNormals();
    const jib = new THREE.Mesh(sg, new THREE.MeshStandardMaterial({ map: sailTex(seed + 70 + k, sailBase, false), roughness: 0.95, side: THREE.DoubleSide })); jib.castShadow = true; root.add(jib);
  }
  // the figurehead under the bowsprit
  const fh = new THREE.Mesh(new THREE.ConeGeometry(0.7, 3, 8), M(navy ? "#d8a840" : "#c8a040", 0.4, 0.4)); fh.rotation.z = -Math.PI / 2 + 0.6; fh.position.set(23.6, 1.6, 0); root.add(fh);
  const rm = new THREE.Mesh(mergeGeometries(ropes), ropeM); root.add(rm);
  // flag at the main masthead
  let flag: THREE.Mesh | null = null;
  {
    const fg = new THREE.PlaneGeometry(5, 3.2, 16, 6); fg.translate(2.5, 0, 0);
    flag = new THREE.Mesh(fg, new THREE.MeshStandardMaterial({ map: flagTex(opts.flagArt), roughness: 0.9, side: THREE.DoubleSide }));
    flag.position.set(0, 42 + 1.0, 0); flag.rotation.y = Math.PI; flag.castShadow = true; root.add(flag); // streams aft (-X)
    cyl(root, 0.06, 0.06, 4, ropeM, 0, 40.5, 0, 5);
  }
  // deck dressing (the pirate ship is cluttered, the navy ship tidy)
  if (opts.detail) {
    grating(root, 6.5, 0, 0, 2.6, 2.6);
    grating(root, -6.5, 0, 0, 2.2, 2.2);
    const capstan = new THREE.Group(); capstan.position.set(-9.5, 0, 0); root.add(capstan);
    cyl(capstan, 0.7, 0.9, 1.6, M("#6a4426", 0.8), 0, 0, 0, 12); cyl(capstan, 1.0, 1.0, 0.3, M("#4a2e1a", 0.8), 0, 1.6, 0, 12);
    for (let k = 0; k < 8; k++) { const a = (k / 8) * Math.PI * 2; const bar = box(capstan, 0.12, 0.12, 2.4, M("#8a6038", 0.8), Math.sin(a) * 1.4, 1.65, Math.cos(a) * 1.4); bar.rotation.y = a; }
    // the ship's bell on a little belfry at the forecastle rail
    const bell = new THREE.Group(); bell.position.set(16, 2.4, 0); root.add(bell);
    for (const sz of [-0.6, 0.6]) box(bell, 0.2, 2.2, 0.2, M("#6a3e22"), 0, 0, sz); box(bell, 0.3, 0.2, 1.6, M("#6a3e22"), 0, 2.2, 0);
    const bm = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.42, 0.7, 14, 1, true), M("#c8a040", 0.25, 0.8)); bm.position.set(0, 1.75, 0); (bm.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide; bell.add(bm);
    if (!navy) {
      for (const [x, z] of [[-11.6, -4.6], [-11.6, 4.6], [11.6, -4.0], [13.8, 3.6], [-0.9, 3.9]] as const) barrel(root, x, 0, z, r);
      barrel(root, -11.2, 1.48, 4.4, r);
      for (const [x, z, s, ry] of [[10, 4.6, 1.3, 0.2], [10.4, -4.4, 1.0, 0.5], [-21, 3.4, 1.2, 0.1], [21, -2.4, 1.1, 0.4]] as const) crate(root, x, x < -13 ? 3 : x > 15 ? 2.4 : 0, z, s, ry, r);
      for (const [x, y, z] of [[1.2, 0, -1.6], [13.2, 0, 1.4], [-19.5, 3, -3.5], [19, 2.4, 2.6]] as const) ropeCoil(root, x, y, z);
      ballPile(root, -1.5, 0, -4.0); ballPile(root, 5.5, 0, 4.4);
      // a mop and bucket, a hanging lantern on the main mast
      cyl(root, 0.35, 0.3, 0.6, M("#7a5634", 0.85), -4.8, 0, -1.2, 12); const mop = box(root, 0.1, 3, 0.1, M("#c8a878"), -4.4, 0.2, -1.6); mop.rotation.z = 0.35;
      lantern(root, -0.8, 4.2, 0.75);
    } else {
      for (const [x, z] of [[-11.6, -4.6], [-11.6, 4.6]] as const) barrel(root, x, 0, z, r);
      ballPile(root, -1.5, 0, -4.0); ballPile(root, 5.5, 0, 4.4);
    }
  }
  root.traverse((o) => { if ((o as THREE.Mesh).isMesh && o !== rm) { o.castShadow = true; o.receiveShadow = true; } });
  return { root, wheel, sails, furled, flag };
};

// ---------------------------------------------------------------- the sea
/** a wide moving sea: Gerstner waves in the vertex shader, deep blue-green with sky reflection, crest foam and sun glints */
const buildSea = (p: PirateShipParams["sea"] = {}) => {
  const chop = p.chop ?? 1;
  const mat = new THREE.ShaderMaterial({
    fog: true, lights: false,
    uniforms: THREE.UniformsUtils.merge([THREE.UniformsLib.fog, {
      uT: { value: 0 }, uShift: { value: 0 }, uChop: { value: chop },
      uDeep: { value: new THREE.Color(p.color ?? "#0e4a6a") }, uShallow: { value: new THREE.Color("#2a8aa0") }, uSky: { value: new THREE.Color("#b9d4f0") },
      uFoam: { value: new THREE.Color("#f4fbfc") }, uSun: { value: new THREE.Vector3(-0.55, 0.7, 0.55).normalize() },
    }]),
    vertexShader: /* glsl */ `
      #include <fog_pars_vertex>
      uniform float uT, uShift, uChop; varying vec3 vW; varying vec3 vN; varying float vCrest;
      // one Gerstner wave: direction, wavelength, steepness
      vec3 gw(vec2 d, float L, float s, vec2 p, inout vec3 t, inout vec3 b) {
        float k = 6.28318 / L, c = sqrt(9.8 / k), a = s / k; d = normalize(d);
        float f = k * (dot(d, p) - c * uT * 0.55);
        t += vec3(-d.x * d.x * s * sin(f), d.x * s * cos(f), -d.x * d.y * s * sin(f));
        b += vec3(-d.x * d.y * s * sin(f), d.y * s * cos(f), -d.y * d.y * s * sin(f));
        return vec3(d.x * a * cos(f), a * sin(f), d.y * a * cos(f));
      }
      void main() {
        vec4 w0 = modelMatrix * vec4(position, 1.0);
        vec2 p = w0.xz + vec2(uShift, 0.0);
        float fade = 1.0 - smoothstep(120.0, 420.0, length(w0.xz)); // calmer toward the horizon (no aliasing)
        vec3 t = vec3(1, 0, 0), b = vec3(0, 0, 1), o = vec3(0);
        o += gw(vec2(1.0, 0.35), 34.0, 0.16 * uChop * fade, p, t, b);
        o += gw(vec2(0.7, -0.8), 19.0, 0.14 * uChop * fade, p, t, b);
        o += gw(vec2(-0.3, 1.0), 11.0, 0.12 * uChop * fade, p, t, b);
        o += gw(vec2(0.9, 0.2), 6.3, 0.10 * uChop * fade, p, t, b);
        o += gw(vec2(-0.6, -0.7), 3.7, 0.08 * uChop * fade, p, t, b);
        vec3 wp = w0.xyz + o;
        vW = wp; vN = normalize(cross(b, t)); vCrest = o.y;
        vec4 mvPosition = viewMatrix * vec4(wp, 1.0); gl_Position = projectionMatrix * mvPosition;
        #include <fog_vertex>
      }`,
    fragmentShader: /* glsl */ `
      #include <fog_pars_fragment>
      uniform float uT, uShift, uChop; uniform vec3 uDeep, uShallow, uSky, uFoam, uSun; varying vec3 vW; varying vec3 vN; varying float vCrest;
      float h(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
      float n(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(h(i), h(i + vec2(1, 0)), f.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), f.x), f.y); }
      float fbm(vec2 p) { float a = 0.5, s = 0.0; for (int i = 0; i < 4; i++) { s += a * n(p); p *= 2.03; a *= 0.5; } return s; }
      void main() {
        vec2 q = vW.xz + vec2(uShift, 0.0);
        // small ripples bend the normal
        vec2 e = vec2(0.6, 0.0);
        float r0 = fbm(q * 0.9 + vec2(uT * 0.6, uT * 0.3)), rx = fbm((q + e.xy) * 0.9 + vec2(uT * 0.6, uT * 0.3)), rz = fbm((q + e.yx) * 0.9 + vec2(uT * 0.6, uT * 0.3));
        vec3 N = normalize(vN + vec3(r0 - rx, 0.0, r0 - rz) * 0.9);
        vec3 V = normalize(cameraPosition - vW);
        float fres = pow(1.0 - max(dot(N, V), 0.0), 4.0);
        vec3 col = mix(uDeep, uShallow, clamp(vCrest * 0.35 + 0.35, 0.0, 1.0) * 0.6);
        col = mix(col, uSky, 0.15 + fres * 0.7);
        // crest foam and drifting streaks
        float foam = smoothstep(0.9, 1.35, vCrest / max(0.3, uChop) + fbm(q * 0.35 + uT * 0.2) * 0.5 - 0.15) * smoothstep(0.35, 0.7, fbm(q * 1.4 - uT * 0.3));
        float streak = smoothstep(0.66, 0.8, fbm(q * vec2(0.18, 0.5) + vec2(uT * 0.05, 0.0))) * 0.3;
        col = mix(col, uFoam, clamp(foam * 0.85 + streak * fbm(q * 2.0), 0.0, 1.0));
        // sun glints
        vec3 H = normalize(uSun + V);
        float spec = pow(max(dot(N, H), 0.0), 220.0) * 2.2;
        col += vec3(1.0, 0.96, 0.85) * spec;
        gl_FragColor = vec4(col, 1.0);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
        #include <fog_fragment>
      }`,
  });
  // dense near the middle, coarser far away: a fine 240x240 grid plus a big flat skirt to the horizon
  const near = new THREE.Mesh(new THREE.PlaneGeometry(480, 480, 320, 320), mat); near.rotation.x = -Math.PI / 2; near.position.y = SEA_Y; near.frustumCulled = false;
  const ring = new THREE.Mesh(new THREE.RingGeometry(235, 3000, 64, 1), mat); ring.rotation.x = -Math.PI / 2; ring.position.y = SEA_Y - 0.05;
  const g = new THREE.Group(); g.add(near, ring);
  return { object: g, mat };
};

// ---------------------------------------------------------------- splashes
const buildSplash = (s: { f: number; x: number; z: number; size?: number }) => {
  // a burst of white water: many soft blobs thrown up in a tall plume (closed form in time), a foam ring spreading out
  const k = s.size ?? 1, g = new THREE.Group(), m = new THREE.MeshStandardMaterial({ color: "#f4fbfc", roughness: 0.4, transparent: true, opacity: 0.8, depthWrite: false, emissive: new THREE.Color("#4a5a66") });
  const r = makeRng(Math.round(s.x * 31 + s.z * 17 + s.f));
  const drops = Array.from({ length: 110 }, (_, i) => ({ a: r() * Math.PI * 2, out: (i < 60 ? 0.15 + r() * 0.5 : 0.6 + r() * 1.6), up: (i < 60 ? 9 + r() * 8 : 4 + r() * 6), sz: (i < 60 ? 0.28 + r() * 0.3 : 0.08 + r() * 0.18), lag: r() * 0.25 }));
  const meshes = drops.map((d) => { const o = new THREE.Mesh(new THREE.IcosahedronGeometry(d.sz * k, 1), m); g.add(o); return o; });
  const ringM = new THREE.Mesh(new THREE.RingGeometry(0.6, 1, 32), new THREE.MeshStandardMaterial({ color: "#f4fbfc", transparent: true, opacity: 0.8, side: THREE.DoubleSide, depthWrite: false })); ringM.rotation.x = -Math.PI / 2; ringM.position.y = 0.05; g.add(ringM);
  g.position.set(s.x, SEA_Y, s.z);
  return {
    object: g,
    update: (f: number) => {
      const t = (f - s.f) / FPS; g.visible = t >= 0 && t < 3;
      if (!g.visible) return;
      drops.forEach((d, i) => { const o = meshes[i], tt = Math.max(0, t - d.lag), x = Math.cos(d.a) * d.out * k * (1 + tt * 1.5), y = d.up * k * tt - 9.8 * tt * tt * 0.8, z = Math.sin(d.a) * d.out * k * (1 + tt * 1.5);
        o.position.set(x, Math.max(0, y), z); o.visible = tt > 0 && y > -0.1; o.scale.setScalar(1 + tt * 0.8); });
      const rr = 1 + t * 4 * k; ringM.scale.set(rr, rr, 1); (ringM.material as THREE.MeshStandardMaterial).opacity = Math.max(0, 0.8 - t * 0.3);
      m.opacity = Math.max(0, 0.9 - Math.max(0, t - 1.2) * 0.6);
    },
  };
};

// ---------------------------------------------------------------- the set
export const buildPirateShip = (scene: THREE.Scene, p: PirateShipParams): Vfx[] => {
  const seed = p.seed ?? 61, out: Vfx[] = [];
  const heroStyle = p.hero?.style ?? "pirate";
  const hero = buildShip(heroStyle, seed, { detail: true, flagArt: heroStyle === "navy" ? "navy" : p.flagArt ?? "skull" });
  scene.add(hero.root);
  if (p.flag === false && hero.flag) hero.flag.visible = false;
  const sea = buildSea(p.sea); scene.add(sea.object);
  const others = (p.ships ?? []).map((s, i) => {
    const b = buildShip(s.style, seed + 100 + i * 7, { detail: false, flagArt: s.style === "navy" ? "navy" : "skull" });
    b.root.scale.setScalar(s.scale ?? 1); scene.add(b.root);
    if (s.sails === "furled") { b.sails.forEach((x) => (x.mesh.visible = false)); b.furled.forEach((x) => (x.visible = true)); }
    return { s, b };
  });
  const splashes = (p.splashes ?? []).map((s) => { const sp = buildSplash(s); scene.add(sp.object); return sp; });
  const sails = p.sails ?? "set";
  const flagWave = (flag: THREE.Mesh | null, f: number, ph: number) => {
    if (!flag) return; const pos = (flag.geometry as THREE.BufferGeometry).attributes.position as THREE.BufferAttribute;
    for (let i = 0; i < pos.count; i++) { const x = pos.getX(i); pos.setZ(i, Math.sin(x * 1.3 - f * 0.35 + ph) * 0.35 * (x / 5)); }
    pos.needsUpdate = true; (flag.geometry as THREE.BufferGeometry).computeVertexNormals();
  };
  out.push({
    object: new THREE.Group(),
    update: (f) => {
      const t = f / FPS;
      sea.mat.uniforms.uT.value = t; sea.mat.uniforms.uShift.value = t * (p.sea?.speed ?? 0);
      // hero sails: set, furled, or dropping open at a frame (each sail unrolls from its yard over 12 frames)
      hero.sails.forEach((s, i) => {
        let open = sails === "furled" ? 0 : 1;
        if (typeof sails === "object") open = Math.max(0, Math.min(1, (f - sails.drop - (i % 4) * 2) / 12));
        s.mesh.visible = open > 0.02; s.mesh.scale.set(1, Math.max(0.02, ease(open)), 1); hero.furled[i].visible = open < 0.5;
      });
      if (hero.wheel && p.wheel?.length) hero.wheel.rotation.x = THREE.MathUtils.degToRad(keyed(p.wheel, f, (k) => k.a));
      flagWave(hero.flag, f, 0);
      for (const [i, { s, b }] of others.entries()) {
        const x = s.keys?.length ? keyed(s.keys, f, (k) => k.x) : s.x, z = s.keys?.length ? keyed(s.keys, f, (k) => k.z) : s.z, ry = s.keys?.length ? keyed(s.keys, f, (k) => k.ry) : s.ry ?? 0;
        b.root.position.set(x, Math.sin(t * 0.9 + i) * 0.35, z);
        b.root.rotation.set(Math.sin(t * 0.7 + i * 2) * 0.035, THREE.MathUtils.degToRad(ry), Math.sin(t * 0.5 + i) * 0.02);
        flagWave(b.flag, f, i * 2);
      }
      splashes.forEach((sp) => sp.update(f));
    },
  });
  return out;
};
