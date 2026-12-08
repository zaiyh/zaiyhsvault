// Three sets for "sunrise" (2026-12-08), kept for later videos. One hill town seen from three places; the sun itself is
// the "sun" effect (vfx/sun.ts), so any of them can show it rising and sinking.
//
// choirHill: a grassy hilltop, flat inside radius 24 round (0, 0) at y = 0, falling away on every side. Wooden choir
//   risers face -z (east, where the sun comes up over a far ridge): three tiers 14 wide (x -7..7), tops at y 0.6 / 1.2 /
//   1.8, actor spots z 1.8 / 3.4 / 5.0 (lift 0.6 / 1.2 / 1.8); the front row stands on the grass at z 0.2. The singing
//   stone (a carved sun on a standing stone) is at (0, -7); an oak at (-15, 9), a bench at (12, 7), two lamp posts at
//   (+-10, -3), a sign at (9, -9). The town lies below at +z (roofs from z 70), so a camera at -z looking +z sees the
//   choir's faces with the town behind them; a camera at +z looking -z sees their backs and the sunrise.
//   setParams: night (town windows and the lamps lit), risers (default true), crowd (0..1: trampled grass paths and
//   lanterns stuck in the ground at the sides, for "the whole town stood on the hill"), stone ([x, z], default [0, -7]).
//
// rooftops: the hero's flat roof deck at y = 0 (x -6..6, z -5..5) with a low parapet, a chimney stack with three pots
//   at (2.6, -2.8) (stand at (2.6, 0.2) facing -z to sing to it), and the roof hatch at (-3, 1.8). The house falls to
//   the street 15 below. Neighbours' slate roofs, chimneys and a washing line all round; Choir Hill rises at -z (top
//   about 150 away) with the risers on it, so the sun comes up behind it.
//   setParams: hatch "closed" | "open" | "locked" (chain and padlock), night (windows lit), frost (white rime on edges).
//
// hillLane: a steep hill-town street. The lane runs along x at z = 0 (cobbles, z -4..4, level); tall narrow houses
//   (new style: rendered pastel walls, stone corners, steep slate roofs, round-topped doors) face it from the uphill
//   side (fronts at z -4.2) and the downhill side (fronts at z 4.2, for reverse shots). Uphill rows behind climb toward
//   Choir Hill at -z. A bakery with candlelit windows at x -10 (uphill) and x 26 (downhill); a stair street climbs
//   between houses at x 12. Milk bottles on every doorstep (doors at x = -26, -18, -2, 6, 20, 34 uphill).
//   setParams: night (windows lit, lamps on), frost (milk frozen and pushed up out of the bottles, rime on the cobbles),
//   bottles (default true).
import * as THREE from "three";
import { rng } from "../core/rng";

// ---------------------------------------------------------------- kit (as gnomeTown.ts)
const mats = new Map<string, THREE.MeshStandardMaterial>();
const M = (color: string, rough = 0.8, metal = 0) => { const k = `${color}${rough}${metal}`; let m = mats.get(k); if (!m) { m = new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: metal }); mats.set(k, m); } return m; };
const glowM = (color: string, k = 1.2) => new THREE.MeshStandardMaterial({ color, emissive: new THREE.Color(color), emissiveIntensity: k, roughness: 0.5 });
const shade = (hex: string, k: number) => "#" + new THREE.Color(hex).multiplyScalar(k).getHexString();
const sh = <T extends THREE.Object3D>(o: T) => { o.traverse((m) => { m.castShadow = true; m.receiveShadow = true; }); return o; };
const box = (p: THREE.Object3D, w: number, h: number, d: number, m: THREE.Material | THREE.Material[], x: number, y: number, z: number, ry = 0) => {
  const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y + h / 2, z); o.rotation.y = ry; p.add(sh(o)); return o;
};
const cyl = (p: THREE.Object3D, r0: number, r1: number, h: number, m: THREE.Material, x: number, y: number, z: number, seg = 16) => {
  const o = new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), m); o.position.set(x, y + h / 2, z); p.add(sh(o)); return o;
};
const S = (p: THREE.Object3D, rad: number, m: THREE.Material, x: number, y: number, z: number) => { const o = new THREE.Mesh(new THREE.SphereGeometry(rad, 10, 8), m); o.position.set(x, y, z); p.add(sh(o)); return o; };
const grp = (p: THREE.Object3D, x = 0, z = 0, ry = 0, y = 0) => { const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry; p.add(g); return g; };
const tex = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void, rep: [number, number] = [1, 1]) => {
  const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); t.anisotropy = 8; return t;
};
const speck = (g: CanvasRenderingContext2D, w: number, h: number, r: () => number, n: number, a = 0.07) => { for (let i = 0; i < n; i++) { g.fillStyle = r() < 0.5 ? `rgba(0,0,0,${a})` : `rgba(255,255,255,${a * 0.8})`; g.fillRect(r() * w, r() * h, 2, 2); } };
const grassTex = (c1: string, seed: number, rep: number) => tex(256, 256, (g) => {
  const r = rng(seed); g.fillStyle = c1; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 80; i++) { g.fillStyle = shade(c1, 0.8 + r() * 0.35); g.globalAlpha = 0.35; g.beginPath(); g.ellipse(r() * 256, r() * 256, 10 + r() * 24, 6 + r() * 14, r() * 3, 0, Math.PI * 2); g.fill(); }
  g.globalAlpha = 1;
  for (let i = 0; i < 2600; i++) { const x = r() * 256, y = r() * 256; g.strokeStyle = r() < 0.5 ? shade(c1, 1.3) : shade(c1, 0.7); g.lineWidth = 1; g.beginPath(); g.moveTo(x, y); g.lineTo(x + r() * 2 - 1, y - 3 - r() * 5); g.stroke(); }
  for (let i = 0; i < 24; i++) { g.fillStyle = ["#f6f4ee", "#f2d23a", "#c8a0e8"][i % 3]; g.beginPath(); g.arc(r() * 256, r() * 256, 1.6, 0, Math.PI * 2); g.fill(); }
}, [rep, rep]);
/** cobbles: rounded stones in rows, dark joints; rime = white frost in the joints */
const cobbleTex = (c1: string, seed: number, rep: [number, number], rime = false) => tex(256, 256, (g) => {
  const r = rng(seed); g.fillStyle = rime ? "#d8e0e8" : "#3a3634"; g.fillRect(0, 0, 256, 256);
  for (let y = 0; y < 256; y += 21) for (let x = (y / 21) % 2 ? -10 : 0; x < 256; x += 21) {
    g.fillStyle = shade(c1, 0.75 + r() * 0.45); g.beginPath(); g.ellipse(x + 10, y + 10, 8.5 + r() * 1.5, 8 + r(), r(), 0, Math.PI * 2); g.fill();
    g.fillStyle = "rgba(255,255,255,0.12)"; g.beginPath(); g.ellipse(x + 8, y + 7, 4, 3, 0, 0, Math.PI * 2); g.fill();
  }
  if (rime) { g.fillStyle = "rgba(235,242,250,0.35)"; g.fillRect(0, 0, 256, 256); }
}, rep);
const flat = (scene: THREE.Object3D, w: number, d: number, m: THREE.Material, x: number, y: number, z: number) => {
  const o = new THREE.Mesh(new THREE.PlaneGeometry(w, d), m); o.rotation.x = -Math.PI / 2; o.position.set(x, y, z); o.receiveShadow = true; scene.add(o); return o;
};
/** a gable roof (triangular prism) along local x, eaves at y0 */
const gable = (p: THREE.Object3D, w: number, d: number, rh: number, m: THREE.Material | THREE.Material[], y0: number, over = 0.7) => {
  const s = new THREE.Shape(); s.moveTo(-d / 2 - over, 0); s.lineTo(d / 2 + over, 0); s.lineTo(0, rh); s.closePath();
  const geo = new THREE.ExtrudeGeometry(s, { depth: w + over * 2, bevelEnabled: false }); geo.translate(0, 0, -(w + over * 2) / 2); geo.rotateY(Math.PI / 2);
  const o = new THREE.Mesh(geo, m); o.position.y = y0; p.add(sh(o)); return o;
};
const tree = (scene: THREE.Object3D, x: number, z: number, s: number, r: () => number, leaf: string, y = 0) => {
  const g = grp(scene, x, z, 0, y); cyl(g, 0.45 * s, 0.65 * s, 4.4 * s, M("#5a3e2a", 0.9), 0, 0, 0, 8);
  for (let k = 0; k < 5; k++) { const b = new THREE.Mesh(new THREE.IcosahedronGeometry((2.3 + r() * 1.0) * s, 1), M(shade(leaf, 0.8 + r() * 0.35), 0.9)); b.position.set((r() - 0.5) * 3 * s, (5.4 + r() * 2) * s, (r() - 0.5) * 3 * s); g.add(sh(b)); }
  return g;
};
const lamp = (scene: THREE.Object3D, x: number, z: number, night: boolean, y = 0) => {
  const lp = grp(scene, x, z, 0, y); cyl(lp, 0.14, 0.22, 6.5, M("#24282e", 0.4, 0.5), 0, 0, 0, 10);
  box(lp, 0.8, 1.0, 0.8, night ? glowM("#ffc870", 1.8) : M("#e8e2d0", 0.3), 0, 6.5, 0); const cap = new THREE.Mesh(new THREE.ConeGeometry(0.75, 0.6, 4), M("#24282e", 0.4, 0.5)); cap.rotation.y = Math.PI / 4; cap.position.set(0, 7.8, 0); lp.add(sh(cap));
  if (night) { const l = new THREE.PointLight("#ffc880", 26, 22, 1.6); l.position.set(x, y + 7, z); scene.add(l); }
};

// ---------------------------------------------------------------- the hill-town house (new style for this video)
type Tall = { wall: string; shutter: string; door: string; roof: string };
const TALL: Tall[] = [
  { wall: "#e8c890", shutter: "#2a5a8a", door: "#8a2a2a", roof: "#4a4e5a" }, { wall: "#c8d8e0", shutter: "#c8602a", door: "#2a5a4a", roof: "#3e4452" },
  { wall: "#e6aa94", shutter: "#2a6a6a", door: "#f2e6c8", roof: "#4a4a54" }, { wall: "#d8e0b8", shutter: "#7a3a5a", door: "#2a4a8a", roof: "#454a56" },
  { wall: "#f2e2c8", shutter: "#3a7a4a", door: "#c8402a", roof: "#40444e" }, { wall: "#d8c0d8", shutter: "#2a4a6a", door: "#e8b030", roof: "#4c4e58" },
];
const slateTex = (c1: string, seed: number, rep: [number, number], rime = false) => tex(128, 128, (c) => {
  const r = rng(seed); c.fillStyle = shade(c1, 0.6); c.fillRect(0, 0, 128, 128);
  for (let y = 0; y < 128; y += 10) for (let x = (y / 10) % 2 ? -8 : 0; x < 128; x += 16) { c.fillStyle = shade(c1, 0.8 + r() * 0.4); c.fillRect(x + 1, y + 1, 14, 8); }
  if (rime) { c.fillStyle = "rgba(235,242,250,0.45)"; for (let y = 0; y < 128; y += 10) c.fillRect(0, y, 128, 3); }
}, rep);
/** a tall narrow house facing +z, front wall at local z = 0, base at y = 0; floors = 2..4. Returns its door spot. */
const tallHouse = (p: THREE.Object3D, x: number, z: number, ry: number, h: Tall, seed: number, floors: number, night: boolean, frost = false, shop?: "bakery") => {
  const r = rng(seed), g = grp(p, x, z, ry), W = 7, D = 8, FH = 3.6, H = floors * FH + 0.6;
  const wt = tex(128, 256, (c) => { c.fillStyle = h.wall; c.fillRect(0, 0, 128, 256); speck(c, 128, 256, r, 1400, 0.05);
    for (let i = 0; i < 6; i++) { c.fillStyle = `rgba(0,0,0,${0.03 + r() * 0.04})`; c.fillRect(r() * 128, r() * 256, 20 + r() * 40, 14 + r() * 30); }   // weathered patches
    c.fillStyle = "rgba(0,0,0,0.16)"; c.fillRect(0, 236, 128, 20); }, [1, floors / 2]);
  box(g, W, H, D, new THREE.MeshStandardMaterial({ map: wt, roughness: 0.92 }), 0, 0, -D / 2);
  const stone = M("#b8ae9c", 0.85);
  for (const sx of [-1, 1]) for (let k = 0; k < floors * 4; k++) box(g, k % 2 ? 0.7 : 1.0, 0.85, 0.2, M(shade("#c8bea8", 0.85 + ((k * 7 + seed) % 5) * 0.05), 0.85), sx * (W / 2 - (k % 2 ? 0.35 : 0.5)), k * 0.9, 0.02);   // quoins
  box(g, W + 0.2, 0.7, D + 0.2, stone, 0, 0, -D / 2);                                                                // plinth
  box(g, W + 0.5, 0.35, D + 0.5, M(shade(h.wall, 0.8), 0.8), 0, H - 0.35, -D / 2);                                       // cornice
  const roofM = new THREE.MeshStandardMaterial({ map: slateTex(h.roof, seed, [3, 2], frost), roughness: 0.7 });
  gable(g, W, D, 5.2, roofM, H, 0.55).position.z = -D / 2;
  // chimney with pots
  const cx = (r() < 0.5 ? -1 : 1) * 2;
  box(g, 1.4, 3.4, 1.4, M("#9a6a52", 0.9), cx, H + 2.2, -D / 2 - 1.5); box(g, 1.6, 0.25, 1.6, M("#6a4a3a", 0.9), cx, H + 5.6, -D / 2 - 1.5);
  for (const dx of [-0.35, 0.35]) cyl(g, 0.22, 0.26, 0.7, M("#b8603a", 0.8), cx + dx, H + 5.85, -D / 2 - 1.5, 10);
  // the ground floor: a round-topped door (left or right) and a window, or a shopfront
  const winOn = (wx: number, wy: number, lit: boolean) => {
    box(g, 1.5, 2.0, 0.1, lit ? glowM(r() < 0.5 ? "#ffd890" : "#ffc070", 0.75 + r() * 0.4) : new THREE.MeshStandardMaterial({ color: "#5a7a98", roughness: 0.15, metalness: 0.35 }), wx, wy, 0.02);
    box(g, 1.8, 0.2, 0.3, stone, wx, wy - 0.15, 0.12); box(g, 0.1, 2.0, 0.12, M("#f4f0e6", 0.6), wx, wy, 0.08); box(g, 1.5, 0.1, 0.12, M("#f4f0e6", 0.6), wx, wy + 1.0, 0.08);
    for (const s2 of [-1, 1]) { const sht = box(g, 0.7, 2.1, 0.1, M(h.shutter, 0.75), wx + s2 * 1.15, wy - 0.05, 0.1); for (let k = 0; k < 6; k++) box(g, 0.66, 0.05, 0.06, M(shade(h.shutter, 0.7)), wx + s2 * 1.15, wy + 0.15 + k * 0.32, 0.17); void sht; }
    if (r() < 0.55) { box(g, 1.8, 0.4, 0.5, M("#7a5232", 0.85), wx, wy - 0.55, 0.35); for (let k = 0; k < 5; k++) S(g, 0.2, M(["#e84a6a", "#f2d23a", "#f6f4ee", "#c86ae8"][(k + seed) % 4], 0.6), wx - 0.7 + k * 0.35, wy - 0.05, 0.42); }
  };
  const dx = (seed % 2 ? 1 : -1) * 1.6;
  let door: [number, number] = [dx, 0.9];
  if (shop === "bakery") {
    // a shopfront: big lit window with loaves and candles, a striped awning, a hanging sign, the door beside it
    box(g, 4.4, 2.6, 0.12, night ? glowM("#ffb860", 0.9) : new THREE.MeshStandardMaterial({ color: "#8aa8c0", roughness: 0.15, metalness: 0.3 }), -1, 0.9, 0.03);
    box(g, 4.8, 0.3, 0.5, M("#5a3a22", 0.8), -1, 0.6, 0.25); box(g, 4.8, 0.25, 0.3, M("#5a3a22", 0.8), -1, 3.5, 0.15);
    for (let k = 0; k < 6; k++) { const lf = S(g, 0.32, M(["#c8843a", "#b87030", "#d89a4a"][k % 3], 0.75), -2.8 + k * 0.72, 1.25, 0.4); lf.scale.set(1.4, 0.7, 0.8); }
    for (const cx2 of [-2.6, -1, 0.6]) { cyl(g, 0.1, 0.1, 0.45, M("#f4ecd8", 0.6), cx2, 1.0, 0.55, 8); S(g, 0.08, glowM("#ffc040", night ? 3 : 1.2), cx2, 1.55, 0.55); }
    if (night) { const l = new THREE.PointLight("#ffb050", 8, 9, 1.8); l.position.set(-1, 1.8, 1.4); g.add(l); }
    const st = tex(128, 8, (c) => { for (let k = 0; k < 8; k++) { c.fillStyle = k % 2 ? "#f4f0e6" : "#c8402a"; c.fillRect(k * 16, 0, 16, 8); } });
    const awn = new THREE.Mesh(new THREE.BoxGeometry(5.2, 0.12, 2), new THREE.MeshStandardMaterial({ map: st, roughness: 0.9 })); awn.position.set(-1, 4.2, 1.0); awn.rotation.x = 0.35; g.add(sh(awn));
    const sg = tex(256, 128, (c) => { c.fillStyle = "#2a1a12"; c.fillRect(0, 0, 256, 128); c.fillStyle = "#e8b048"; c.font = "bold 56px serif"; c.textAlign = "center"; c.textBaseline = "middle"; c.fillText("BAKERY", 128, 66); });
    const sign = new THREE.Mesh(new THREE.BoxGeometry(2.4, 1.2, 0.1), [M("#2a1a12"), M("#2a1a12"), M("#2a1a12"), M("#2a1a12"), new THREE.MeshStandardMaterial({ map: sg }), new THREE.MeshStandardMaterial({ map: sg })]);
    sign.position.set(2.3, 5.0, 1.3); sign.rotation.y = Math.PI / 2; g.add(sh(sign)); box(g, 0.1, 0.1, 1.4, M("#2a2624", 0.4, 0.6), 2.3, 5.7, 0.6);
    door = [2.4, 0.9];
  } else winOn(-dx, 1.9, night && r() < 0.6);
  // the door: round-topped, panelled, a step and a fanlight
  const [ddx] = door;
  box(g, 1.7, 2.9, 0.12, M(h.door, 0.55), ddx, 0.7, 0.04);
  const arch = new THREE.Mesh(new THREE.CylinderGeometry(0.85, 0.85, 0.12, 16, 1, false, -Math.PI / 2, Math.PI), night ? glowM("#ffd890", 0.8) : M("#5a7a98", 0.2, 0.3)); arch.rotation.x = Math.PI / 2; arch.position.set(ddx, 3.6, 0.04); g.add(arch);
  const archS = new THREE.Mesh(new THREE.TorusGeometry(0.95, 0.14, 6, 16, Math.PI), stone); archS.position.set(ddx, 3.6, 0.1); g.add(sh(archS));
  for (const yy of [1.2, 2.4]) box(g, 1.3, 0.9, 0.06, M(shade(h.door, 0.82), 0.55), ddx, yy - 0.4, 0.12);
  S(g, 0.09, M("#d8a838", 0.3, 0.7), ddx + 0.55, 2.0, 0.18);
  box(g, 2.3, 0.35, 1.0, stone, ddx, 0, 0.55);   // doorstep
  // the upper floors: two windows each, a little iron balcony on one
  for (let f = 1; f < floors; f++) {
    for (const wx of [-1.6, 1.6]) winOn(wx, f * FH + 0.9, night && r() < 0.45);
    if (f === 1 && r() < 0.5) { box(g, 4.6, 0.2, 1.1, stone, 0, FH + 0.6, 0.55); for (let k = 0; k < 12; k++) box(g, 0.06, 1.0, 0.06, M("#24282e", 0.4, 0.5), -2.2 + k * 0.4, FH + 0.8, 1.05); box(g, 4.6, 0.08, 0.08, M("#24282e", 0.4, 0.5), 0, FH + 1.8, 1.05); }
  }
  return { g };
};

// ---------------------------------------------------------------- the milk bottle (doorsteps)
/** a glass milk pint with a foil cap; frozen = the milk has frozen and pushed a column up out of the neck, cap on top */
export const milkBottle = (p: THREE.Object3D, x: number, y: number, z: number, frozen: boolean, cap = "#c8c8d0") => {
  const g = grp(p, x, z, 0, y), glass = new THREE.MeshStandardMaterial({ color: "#e8f0f6", roughness: 0.08, metalness: 0.1, transparent: true, opacity: 0.45 });
  const milk = M(frozen ? "#f6f8fc" : "#fbfaf4", frozen ? 0.25 : 0.6);
  cyl(g, 0.24, 0.24, 0.62, milk, 0, 0.02, 0, 12); cyl(g, 0.27, 0.27, 0.7, glass, 0, 0, 0, 14); cyl(g, 0.15, 0.25, 0.22, glass, 0, 0.7, 0, 14);
  if (frozen) { cyl(g, 0.14, 0.15, 0.62, milk, 0, 0.72, 0, 12); cyl(g, 0.16, 0.16, 0.05, M(cap, 0.3, 0.7), 0, 1.36, 0, 12).rotation.z = 0.25; }
  else cyl(g, 0.16, 0.16, 0.05, M(cap, 0.3, 0.7), 0, 0.92, 0, 12);
  return g;
};

// ---------------------------------------------------------------- terrain: a smooth height field
const terrain = (scene: THREE.Scene, size: number, seg: number, hAt: (x: number, z: number) => number, m: THREE.Material, cx = 0, cz = 0) => {
  const geo = new THREE.PlaneGeometry(size, size, seg, seg); geo.rotateX(-Math.PI / 2);
  const pos = geo.attributes.position as THREE.BufferAttribute;
  for (let i = 0; i < pos.count; i++) { const x = pos.getX(i) + cx, z = pos.getZ(i) + cz; pos.setX(i, x); pos.setZ(i, z); pos.setY(i, hAt(x, z)); }
  geo.computeVertexNormals(); const o = new THREE.Mesh(geo, m); o.receiveShadow = true; scene.add(o); return o;
};
/** the far ridge the sun climbs over: a chain of soft humps along x at distance `d` toward -z, crest about `top` */
const farRidge = (scene: THREE.Object3D, r: () => number, d: number, top: number, base: number, col = "#4a6a3a") => {
  for (let k = -7; k <= 7; k++) {
    const s = 60 + r() * 40, h = new THREE.Mesh(new THREE.SphereGeometry(s, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2), M(shade(col, 0.85 + r() * 0.25), 1));
    h.scale.set(1.6, (top - base) / s * (0.75 + r() * 0.35), 0.8); h.position.set(k * 85 + (r() - 0.5) * 30, base, -d - r() * 40); scene.add(h);
  }
};
/** Choir Hill seen from the town: a big grassy dome at (x, z) whose top is at y = top, with an oak and the risers on it */
const choirHillFar = (scene: THREE.Object3D, x: number, z: number, top: number, base: number, r: () => number) => {
  // a deep green dome with field stripes and hedgerows (2026-12-08: the plain dome read as a grey blob through the fog)
  const R = 70, H = top - base;
  const fields = tex(256, 256, (c) => { const rr = rng(23); c.fillStyle = "#3a6a2e"; c.fillRect(0, 0, 256, 256);
    for (let i = 0; i < 9; i++) { c.fillStyle = ["#467a34", "#335e28", "#5a8a3a", "#3e7030"][i % 4]; c.fillRect(0, i * 28 + rr() * 6, 256, 22 + rr() * 8); }
    c.strokeStyle = "#24401c"; c.lineWidth = 4; for (let i = 0; i < 10; i++) { c.beginPath(); c.moveTo(0, i * 28); c.bezierCurveTo(80, i * 28 + 10, 170, i * 28 - 10, 256, i * 28 + 4); c.stroke(); } }, [3, 2]);
  const h = new THREE.Mesh(new THREE.SphereGeometry(R, 40, 14, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshStandardMaterial({ map: fields, roughness: 1 }));
  h.scale.set(1.5, H / R, 1); h.position.set(x, base, z); h.receiveShadow = true; scene.add(h);
  const surf = (u: number, v: number) => base + H * Math.sqrt(Math.max(0, 1 - u * u - v * v));   // u, v as fractions of the radii
  // trees scattered over the slopes (none on the top, where the choir stands), a path of lanterns up the front
  for (let i = 0; i < 60; i++) { const a = r() * Math.PI * 2, d = 0.35 + r() * 0.6, u = Math.sin(a) * d, v = Math.cos(a) * d; tree(scene, x + u * R * 1.5, z + v * R, 1.4 + r() * 0.8, r, ["#2f5a26", "#3a6a2e", "#2a5224"][i % 3], surf(u, v) - 0.5); }
  for (let k = 0; k < 9; k++) { const v = 0.95 - k * 0.09, u = Math.sin(k * 0.9) * 0.06; const lx = x + u * R * 1.5, lz = z + v * R; box(scene, 0.4, 3, 0.4, glowM("#ffc060", 0.9), lx, surf(u, v), lz); }
  const t = grp(scene, x, z, 0, top - 0.6);
  for (let k = 0; k < 3; k++) box(t, 14, 0.6 + k * 0.6, 1.6, M("#8a6038", 0.8), 0, 0, k * 1.6);   // the risers, a speck on top
  tree(t, -15, 9, 1.5, r, "#2f5a26");
  box(t, 2.4, 3.6, 1.0, M("#a8a094", 0.9), 0, 0, -7);   // the singing stone
};

// ---------------------------------------------------------------- choir hill
export type ChoirHillParams = { seed?: number; night?: boolean; risers?: boolean; crowd?: number; stone?: [number, number] };
const hillY = (x: number, z: number) => { const rr = Math.hypot(x, z * (z > 0 ? 0.85 : 1)); return rr < 24 ? 0 : -Math.min(48, 0.02 * (rr - 24) ** 2); };
export const buildChoirHill = (scene: THREE.Scene, p: ChoirHillParams) => {
  mats.clear();
  const r = rng(p.seed ?? 83), night = !!p.night;
  terrain(scene, 700, 160, hillY, new THREE.MeshStandardMaterial({ map: grassTex("#4f8a3a", 31, 140), roughness: 0.95 }));
  // grass tufts on the top
  const n = 2400, blade = new THREE.ConeGeometry(0.09, 0.6, 3); blade.translate(0, 0.3, 0);
  const tuft = new THREE.InstancedMesh(blade, new THREE.MeshStandardMaterial({ roughness: 0.9 }), n), Mx = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), c = new THREE.Color();
  for (let i = 0; i < n; i++) { const a = r() * Math.PI * 2, d = Math.sqrt(r()) * 30, x = Math.sin(a) * d, z = Math.cos(a) * d; if (Math.abs(x) < 7.5 && z > 0.5 && z < 6.3) { tuft.setMatrixAt(i, Mx.makeScale(0, 0, 0)); continue; }
    Q.setFromAxisAngle(V.set(r() - 0.5, 0, r() - 0.5).normalize(), 0.1 + r() * 0.4); const s = 0.7 + r() * 0.9; Mx.compose(V.set(x, hillY(x, z), z), Q, new THREE.Vector3(s, s, s)); tuft.setMatrixAt(i, Mx); tuft.setColorAt(i, c.set("#4f8a3a").multiplyScalar(0.75 + r() * 0.6)); }
  tuft.receiveShadow = true; scene.add(tuft);
  // the risers: three wooden tiers facing -z, with carpet runners
  if (p.risers !== false) {
    const wood = M("#9a6a3a", 0.75), dark = M("#5a3a22", 0.85), run = M("#7a1a2a", 0.9);
    for (let k = 0; k < 3; k++) {
      const z0 = 1 + k * 1.6, top = 0.6 * (k + 1);
      box(scene, 14, top, 1.6, wood, 0, 0, z0 + 0.8); box(scene, 14.1, 0.08, 1.62, M("#b8844a", 0.7), 0, top - 0.04, z0 + 0.8);
      box(scene, 13, 0.02, 0.7, run, 0, top, z0 + 0.7);
      for (let j = 0; j < 8; j++) box(scene, 0.06, top, 1.62, dark, -7 + j * 2, 0, z0 + 0.8);   // plank joints
    }
    for (const sx of [-1, 1]) box(scene, 0.25, 3.2, 0.25, dark, sx * 7.2, 0, 5.6);
  }
  // the singing stone: a standing stone with a carved sun, where the town's song starts
  const ss = grp(scene, ...(p.stone ?? [0, -7]) as [number, number]);   // stone: move it off the camera lines (sunrise climax)
  box(ss, 2.4, 3.6, 1.0, M("#a8a094", 0.9), 0, 0, 0);
  const sunT = tex(128, 128, (g) => { g.fillStyle = "#a8a094"; g.fillRect(0, 0, 128, 128); speck(g, 128, 128, rng(5), 600, 0.08); g.strokeStyle = "#6a645a"; g.lineWidth = 5; g.beginPath(); g.arc(64, 72, 22, 0, Math.PI * 2); g.stroke();
    for (let k = 0; k < 10; k++) { const a = (k / 10) * Math.PI * 2; g.beginPath(); g.moveTo(64 + Math.cos(a) * 30, 72 + Math.sin(a) * 30); g.lineTo(64 + Math.cos(a) * 44, 72 + Math.sin(a) * 44); g.stroke(); } });
  const face = new THREE.Mesh(new THREE.PlaneGeometry(2.3, 2.3), new THREE.MeshStandardMaterial({ map: sunT, roughness: 0.9 })); face.position.set(0, 2.1, -0.51); face.rotation.y = Math.PI; ss.add(face);
  const face2 = face.clone(); face2.position.z = 0.51; face2.rotation.y = 0; ss.add(face2);
  // an oak, a bench, lamp posts, a sign, a low dry-stone wall round part of the top
  tree(scene, -15, 9, 1.5, r, "#3f7a32");
  const bench = grp(scene, 12, 7, -0.6); for (const sx of [-1, 1]) box(bench, 0.3, 1.3, 1.4, M("#3a3634", 0.5, 0.5), sx * 2.2, 0, 0); box(bench, 5, 0.2, 1.4, M("#9a6a3a"), 0, 1.3, 0); box(bench, 5, 1.0, 0.18, M("#9a6a3a"), 0, 1.5, -0.65);
  for (const sx of [-1, 1]) lamp(scene, sx * 10, -3, night);
  const sg = tex(256, 128, (g) => { g.fillStyle = "#e8dcc0"; g.fillRect(0, 0, 256, 128); g.fillStyle = "#3a2a1a"; g.font = "bold 40px serif"; g.textAlign = "center"; g.fillText("CHOIR HILL", 128, 52); g.font = "22px serif"; g.fillText("sing till it clears", 128, 96); });
  const sp = grp(scene, 9, -9, 0.5); box(sp, 0.25, 3.2, 0.25, M("#5a3a22"), 0, 0, 0); const board = new THREE.Mesh(new THREE.BoxGeometry(3.2, 1.6, 0.15), [M("#5a3a22"), M("#5a3a22"), M("#5a3a22"), M("#5a3a22"), new THREE.MeshStandardMaterial({ map: sg }), new THREE.MeshStandardMaterial({ map: sg })]); board.position.set(0, 3.0, 0.15); sp.add(sh(board));
  for (let i = 0; i < 26; i++) { const a = 1.9 + (i / 26) * 2.6, x = Math.sin(a) * 23, z = Math.cos(a) * 23; const st = box(scene, 1.6, 0.9 + r() * 0.4, 1.1, M(shade("#9a948a", 0.8 + r() * 0.3), 0.95), x, -0.1, z, a); st.rotation.z = (r() - 0.5) * 0.1; }
  // the crowd's traces: worn paths and lanterns stuck in the grass round the top
  if ((p.crowd ?? 0) > 0) {
    for (let i = 0; i < Math.round(18 * (p.crowd ?? 0)); i++) { const a = r() * Math.PI * 2, d = 10 + r() * 11; if (Math.abs(Math.sin(a) * d) < 9) continue;   // posts only at the sides: front and back camera lines stay clear
      const lg = grp(scene, Math.sin(a) * d, Math.cos(a) * d); box(lg, 0.08, 2.2, 0.08, M("#3a2a1a"), 0, 0, 0); box(lg, 0.5, 0.6, 0.5, glowM("#ffc060", 1.6), 0, 2.2, 0); }
  }
  // the town below at +z: roofs and lit windows on the slope
  const town = grp(scene, 0, 0);
  for (let i = 0; i < 46; i++) {
    const x = -90 + (i % 12) * 16 + (r() - 0.5) * 6, z = 78 + Math.floor(i / 12) * 22 + (r() - 0.5) * 6;
    tallHouse(town, x, z, Math.PI + (r() - 0.5) * 0.3, TALL[i % TALL.length], 400 + i, 2 + Math.floor(r() * 2), night).g.position.y = hillY(x, z) - 0.5;
  }
  const tower = grp(scene, 22, 130, 0, hillY(22, 130)); box(tower, 6, 22, 6, M("#c8bca8", 0.9), 0, 0, 0); const sp2 = new THREE.Mesh(new THREE.ConeGeometry(4.6, 9, 4), M("#4a4e5a", 0.7)); sp2.rotation.y = Math.PI / 4; sp2.position.y = 26.5; tower.add(sh(sp2)); box(tower, 2.2, 3, 0.2, night ? glowM("#ffd890", 0.9) : M("#2a2a30"), 0, 15, 3.05);
  for (let i = 0; i < 22; i++) { const a = r() * Math.PI * 2, d = 40 + r() * 60; const x = Math.sin(a) * d, z = Math.cos(a) * d; if (z > 60) continue; tree(scene, x, z, 1.1 + r() * 0.6, r, ["#3f7a32", "#2f6a2a", "#4a8a3a"][i % 3], hillY(x, z) - 0.3); }
  farRidge(scene, r, 420, 22, -48);
};

// ---------------------------------------------------------------- rooftops
/** small things on a neighbour's roof (tallHouse local space, eaves at H, ridge at H + 5.2 over z -4): a dormer, an aerial, pigeons, a weathervane */
const roofBits = (g: THREE.Object3D, H: number, i: number, r: () => number, night: boolean) => {
  const dx = r() < 0.5 ? -1.4 : 1.4;
  box(g, 1.8, 1.7, 2.2, M("#e8e2d0", 0.85), dx, H + 0.9, -1.7); box(g, 2.2, 0.22, 2.6, M("#4a4e5a", 0.7), dx, H + 2.6, -1.7);
  box(g, 1.1, 0.9, 0.06, night ? glowM("#ffd890", 0.8) : new THREE.MeshStandardMaterial({ color: "#5a7a98", roughness: 0.15, metalness: 0.35 }), dx, H + 1.5, -0.58);
  if (i % 3 !== 2) {   // a TV aerial on a pole by the ridge
    const ax = -dx; cyl(g, 0.05, 0.05, 2.6, M("#8a8e94", 0.4, 0.7), ax, H + 4.4, -4, 6);
    for (let k = 0; k < 4; k++) box(g, 1.4 - k * 0.25, 0.05, 0.05, M("#8a8e94", 0.4, 0.7), ax, H + 5.6 + k * 0.35, -4);
  }
  if (i % 4 === 1) {   // a weathervane: a cockerel arrow
    cyl(g, 0.04, 0.04, 1.6, M("#2a2624", 0.4, 0.6), 0, H + 5.2, -4, 6); box(g, 1.2, 0.06, 0.06, M("#2a2624", 0.4, 0.6), 0, H + 6.2, -4);
    box(g, 0.5, 0.45, 0.05, M("#2a2624", 0.4, 0.6), 0.25, H + 6.3, -4);
  }
  for (let k = 0; k < (i % 2 ? 3 : 0); k++) {   // pigeons along the ridge
    const px = -2.2 + k * 1.1 + r() * 0.4; S(g, 0.22, M("#8a8e98", 0.8), px, H + 5.4, -4).scale.set(1.3, 0.9, 0.9); S(g, 0.12, M("#6a6e78", 0.8), px + 0.25, H + 5.65, -4);
  }
};
export type RooftopsParams = { seed?: number; hatch?: "closed" | "open" | "locked"; night?: boolean; frost?: boolean };
export const buildRooftops = (scene: THREE.Scene, p: RooftopsParams) => {
  mats.clear();
  const r = rng(p.seed ?? 91), night = !!p.night, frost = !!p.frost, STREET = -15;
  flat(scene, 800, 800, new THREE.MeshStandardMaterial({ map: cobbleTex("#7a746c", 3, [200, 200]), roughness: 0.9 }), 0, STREET, 0);
  // the hero's house: walls down to the street, a lead-flashed flat deck with a parapet
  const wallT = tex(128, 256, (c) => { c.fillStyle = "#e8c890"; c.fillRect(0, 0, 128, 256); speck(c, 128, 256, r, 1400, 0.05); for (let y = 30; y < 256; y += 60) { c.fillStyle = "#5a7a98"; c.fillRect(20, y, 26, 34); c.fillRect(82, y, 26, 34); } }, [2, 1]);
  box(scene, 12, -STREET, 10, new THREE.MeshStandardMaterial({ map: wallT, roughness: 0.9 }), 0, STREET - 0.01, 0);
  const deckT = tex(256, 256, (c) => { const rr = rng(4); c.fillStyle = "#7a7e84"; c.fillRect(0, 0, 256, 256); for (let x = 0; x < 256; x += 42) { c.fillStyle = "#5a5e64"; c.fillRect(x, 0, 4, 256); } speck(c, 256, 256, rr, 2200, 0.06);
    for (let i = 0; i < 8; i++) { c.fillStyle = "rgba(40,60,40,0.25)"; c.beginPath(); c.ellipse(rr() * 256, rr() * 256, 14, 8, rr(), 0, Math.PI * 2); c.fill(); }   // moss
    if (frost) { c.fillStyle = "rgba(235,242,250,0.45)"; c.fillRect(0, 0, 256, 256); } }, [1, 1]);
  flat(scene, 12, 10, new THREE.MeshStandardMaterial({ map: deckT, roughness: 0.75, metalness: 0.15 }), 0, 0.01, 0);
  const par = M(frost ? "#d8d4cc" : "#b8a888", 0.9), coping = M(frost ? "#eef2f6" : "#c8c0b0", 0.8);
  for (const [w, d, x, z] of [[12.4, 0.5, 0, -5.2], [12.4, 0.5, 0, 5.2], [0.5, 10, -6.2, 0], [0.5, 10, 6.2, 0]] as const) { box(scene, w, 1.0, d, par, x, 0, z); box(scene, w + 0.2, 0.15, d + 0.2, coping, x, 1.0, z); }
  // the chimney she sings to: a wide brick stack with three pots and a soot stain
  const brick = new THREE.MeshStandardMaterial({ map: tex(128, 128, (c) => { c.fillStyle = "#6a3a2a"; c.fillRect(0, 0, 128, 128); for (let y = 0; y < 128; y += 10) for (let x = (y / 10) % 2 ? -10 : 0; x < 128; x += 20) { c.fillStyle = shade("#a8583e", 0.8 + r() * 0.35); c.fillRect(x + 1, y + 1, 18, 8); } c.fillStyle = "rgba(20,14,10,0.5)"; c.fillRect(0, 0, 128, 18); }, [1, 2]), roughness: 0.9 });
  box(scene, 3.2, 4.6, 1.8, brick, 2.6, 0, -2.8); box(scene, 3.5, 0.3, 2.1, M("#5a4a40", 0.9), 2.6, 4.6, -2.8);
  for (const dx of [-0.95, 0, 0.95]) { cyl(scene, 0.32, 0.4, 1.0, M("#b8603a", 0.8), 2.6 + dx, 4.9, -2.8, 12); cyl(scene, 0.38, 0.38, 0.12, M("#8a4028", 0.8), 2.6 + dx, 5.9, -2.8, 12); }
  // the roof hatch: a raised timber frame with a trapdoor, hinged at its -z edge
  const hatch = p.hatch ?? "closed";
  const hf = grp(scene, -3, 1.8); const frameM = M("#6a4a2e", 0.85);
  for (const [w, d, x, z] of [[2.2, 0.25, 0, -1.0], [2.2, 0.25, 0, 1.0], [0.25, 2.2, -1.0, 0], [0.25, 2.2, 1.0, 0]] as const) box(hf, w, 0.5, d, frameM, x, 0, z);
  const lid = grp(hf, 0, -1.0, 0, 0.5);
  const lidM = new THREE.MeshStandardMaterial({ map: tex(64, 64, (c) => { c.fillStyle = "#8a6038"; c.fillRect(0, 0, 64, 64); c.fillStyle = "#5a3a22"; for (let x = 0; x < 64; x += 13) c.fillRect(x, 0, 2, 64); }), roughness: 0.85 });
  const lp = new THREE.Mesh(new THREE.BoxGeometry(2.1, 0.15, 2.1), lidM); lp.position.set(0, 0.08, 1.05); lid.add(sh(lp));
  for (const zz of [0.4, 1.7]) { const strap = new THREE.Mesh(new THREE.BoxGeometry(1.9, 0.04, 0.2), M("#2a2624", 0.4, 0.6)); strap.position.set(0, 0.17, zz); lid.add(strap); }
  const ring = new THREE.Mesh(new THREE.TorusGeometry(0.16, 0.04, 6, 12), M("#2a2624", 0.4, 0.6)); ring.position.set(0, 0.2, 1.85); ring.rotation.x = Math.PI / 2; lid.add(ring);
  if (hatch === "open") {
    lid.rotation.x = -1.85;
    box(hf, 1.9, 0.02, 1.9, M("#140c08"), 0, 0.3, 0);   // the dark hole
    for (const sx of [-0.55, 0.55]) box(hf, 0.12, 1.6, 0.12, M("#9a7a52"), sx, 0.3, 0.6); box(hf, 1.2, 0.08, 0.1, M("#9a7a52"), 0, 1.3, 0.6);   // ladder top
  }
  if (hatch === "locked") {
    // a chain through the ring and a staple on the frame, a big brass padlock hanging off it
    const steel = M("#8a8e94", 0.3, 0.8);
    for (let k = 0; k < 6; k++) { const l = new THREE.Mesh(new THREE.TorusGeometry(0.12, 0.035, 6, 10), steel); l.position.set(-0.3 + k * 0.12, 0.66, 1.0 + (k % 2) * 0.02); l.rotation.set(Math.PI / 2, k % 2 ? Math.PI / 2 : 0, 0); l.scale.set(1.4, 1, 1); hf.add(l); }
    const lock = grp(hf, 0.48, 1.15, 0, 0.15); box(lock, 0.5, 0.55, 0.22, M("#d8a838", 0.3, 0.75), 0, 0, 0); const sh2 = new THREE.Mesh(new THREE.TorusGeometry(0.17, 0.05, 6, 12, Math.PI), steel); sh2.position.set(0, 0.55, 0); lock.add(sh2);
    box(lock, 0.08, 0.16, 0.02, M("#2a2624"), 0, 0.16, 0.12);
  }
  // a skylight and a drainpipe, a pot plant and a stool: someone uses this roof
  box(scene, 1.6, 0.4, 1.2, M("#5a5e64", 0.6, 0.3), -3.6, 0, -3.2); box(scene, 1.4, 0.06, 1.0, new THREE.MeshStandardMaterial({ color: "#8aa8c8", roughness: 0.1, metalness: 0.3 }), -3.6, 0.4, -3.2);
  cyl(scene, 0.5, 0.4, 0.8, M("#b8603a", 0.8), 5.1, 0, 4.2, 12); for (let k = 0; k < 6; k++) S(scene, 0.32, M("#3f7a32", 0.9), 5.1 + Math.sin(k) * 0.3, 1.0 + (k % 3) * 0.25, 4.2 + Math.cos(k) * 0.3);
  const stool = grp(scene, -4.6, 4.0, 0.4); cyl(stool, 0.6, 0.6, 0.15, M("#9a6a3a"), 0, 1.3, 0, 14); for (let k = 0; k < 3; k++) { const a = (k / 3) * Math.PI * 2; box(stool, 0.12, 1.3, 0.12, M("#7a5232"), Math.sin(a) * 0.4, 0, Math.cos(a) * 0.4); }
  // neighbours: rows of tall houses whose roofs sit round this one at different heights
  for (let i = 0; i < 40; i++) {
    const gx = (i % 8) - 3.5, gz = Math.floor(i / 8) - 2; if (Math.abs(gx) < 1 && gz === 0) continue;
    const x = gx * 15 + (r() - 0.5) * 3, z = gz * 16 + (r() - 0.5) * 3, front = r() < 0.5; if (Math.abs(x) < 14.5 && Math.abs(z + (front ? 0 : 8)) < 14) continue;   // keep 8 studs clear round the deck
    const floors = 3 + Math.floor(r() * 3);
    const hg = tallHouse(scene, x, z + 4, front ? 0 : Math.PI, TALL[i % TALL.length], 600 + i, floors, night, frost).g; hg.position.y = STREET + (r() - 0.5) * 3;
    roofBits(hg, floors * 3.6 + 0.6, i, r, night);
  }
  // a clock tower over the roofs, where the 0:28 roof shots look (zaiyh: they read empty)
  const ct = grp(scene, 16, -58, -0.3, STREET); box(ct, 6, 30, 6, M("#c8bca8", 0.9), 0, 0, 0); box(ct, 6.8, 0.6, 6.8, M("#a89c88", 0.9), 0, 30, 0);
  for (const [fx, fz, ry] of [[0, 3.05, 0], [0, -3.05, Math.PI], [3.05, 0, Math.PI / 2], [-3.05, 0, -Math.PI / 2]] as const) {
    const cf = grp(ct, fx, fz, ry, 25); cyl(cf, 1.8, 1.8, 0.1, M("#f4f0e6", 0.6), 0, 0, 0, 24).rotation.x = Math.PI / 2;
    box(cf, 0.12, 1.3, 0.06, M("#2a2624"), 0, -0.1, 0.1); box(cf, 0.9, 0.12, 0.06, M("#2a2624"), 0.4, 0, 0.12);
  }
  const spire = new THREE.Mesh(new THREE.ConeGeometry(4.8, 10, 4), M("#4a4e5a", 0.7)); spire.rotation.y = Math.PI / 4; spire.position.y = 35.6; ct.add(sh(spire));  // a washing line across a neighbour's flat roof, and smoke-less chimney pots everywhere (the town is still asleep)
  const wl = grp(scene, -15, -12, 0.2, -1.5); for (const sx of [-1, 1]) box(wl, 0.12, 2.4, 0.12, M("#5a5e64", 0.4, 0.5), sx * 4, 0, 0);
  const line = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.02, 8, 4), M("#e8e4dc")); line.rotation.z = Math.PI / 2; line.position.y = 2.3; wl.add(line);
  for (let k = 0; k < 6; k++) { const cl = new THREE.Mesh(new THREE.BoxGeometry(0.7 + r() * 0.4, 0.9 + r() * 0.6, 0.04), M(["#f4f0e6", "#e84a6a", "#4a8ae8", "#f2d23a"][k % 4], 0.9)); cl.position.set(-3 + k * 1.2, 1.75, 0); wl.add(sh(cl)); }
  // Choir Hill at -z, the far ridge behind it, and hills round the town
  choirHillFar(scene, -10, -170, 34, STREET, r);
  farRidge(scene, r, 520, 70, STREET);
  for (let k = 0; k < 14; k++) { const a = (k / 14) * Math.PI * 2, R = 260 + r() * 40; if (Math.cos(a) < -0.6) continue; const h = new THREE.Mesh(new THREE.SphereGeometry(70, 14, 6, 0, Math.PI * 2, 0, Math.PI / 2), M(["#3a5a32", "#4a6a3a"][k % 2], 1)); h.scale.set(1.4, 0.5, 0.9); h.position.set(Math.sin(a) * R, STREET, Math.cos(a) * R); scene.add(h); }
};

// ---------------------------------------------------------------- hill lane
export type HillLaneParams = { seed?: number; night?: boolean; frost?: boolean; bottles?: boolean };
/** the ground of the lane set: level street, rising to -z behind the uphill row, falling to +z behind the downhill row */
const laneY = (x: number, z: number) => (z < -12 ? (-12 - z) * 0.45 : z > 12 ? -(z - 12) * 0.4 : 0) + 0 * x;
export const UPHILL_DOORS = [-26, -18, -2, 6, 20, 34];
export const buildHillLane = (scene: THREE.Scene, p: HillLaneParams) => {
  mats.clear();
  const r = rng(p.seed ?? 97), night = !!p.night, frost = !!p.frost;
  terrain(scene, 600, 120, laneY, new THREE.MeshStandardMaterial({ map: grassTex("#3f6a32", 41, 120), roughness: 0.95 }));
  flat(scene, 220, 8.4, new THREE.MeshStandardMaterial({ map: cobbleTex("#8a8278", 7, [55, 2], frost), roughness: 0.85 }), 0, 0.03, 0);
  for (const s of [-1, 1]) { box(scene, 220, 0.25, 0.4, M("#a8a090", 0.85), 0, 0, s * 4.15); }   // kerbs
  // uphill row (fronts at z -4.2, facing +z) and downhill row (fronts at z 4.2, facing -z)
  const up = [-30, -22, -14, -6, 2, 10, 24, 32, 40], down = [-30, -22, -14, -6, 2, 10, 18, 26, 34, 42];
  up.forEach((x, i) => { if (x === 10) return; tallHouse(scene, x - 4, -4.2, 0, TALL[i % TALL.length], 200 + i, 3 + (i % 2), night, frost, x === -6 ? "bakery" : undefined); });
  down.forEach((x, i) => { tallHouse(scene, x - 4, 4.2, Math.PI, TALL[(i + 3) % TALL.length], 260 + i, 2 + (i % 3 === 0 ? 1 : 0), night, frost, x === 26 ? "bakery" : undefined); });
  // the stair street between houses at x 12, climbing to -z
  for (let k = 0; k < 16; k++) box(scene, 4.6, 0.45, 1.2, M(shade("#a8a090", 0.85 + (k % 3) * 0.06), 0.9), 12, k * 0.45, -4.6 - k * 1.2);
  for (const sx of [-1, 1]) for (let k = 0; k < 8; k++) box(scene, 0.12, 1.2, 0.12, M("#24282e", 0.4, 0.5), 12 + sx * 2.3, k * 0.9 + 0.45, -5.5 - k * 2.4);
  // houses climbing the slope behind, the church tower, Choir Hill above them at -z
  for (let i = 0; i < 26; i++) { const x = -70 + (i % 13) * 11 + (r() - 0.5) * 3, z = -24 - Math.floor(i / 13) * 16 - r() * 3; tallHouse(scene, x, z, (r() - 0.5) * 0.2, TALL[(i + 2) % TALL.length], 300 + i, 3 + Math.floor(r() * 2), night, frost).g.position.y = laneY(x, z) - 1; }
  const tower = grp(scene, -24, -62, 0, laneY(-24, -62)); box(tower, 6, 24, 6, M("#c8bca8", 0.9), 0, 0, 0); const sp = new THREE.Mesh(new THREE.ConeGeometry(4.6, 9, 4), M("#4a4e5a", 0.7)); sp.rotation.y = Math.PI / 4; sp.position.y = 28.5; tower.add(sh(sp));
  const clock = new THREE.Mesh(new THREE.CircleGeometry(1.6, 24), new THREE.MeshStandardMaterial({ map: tex(64, 64, (c) => { c.fillStyle = "#f4ecd8"; c.beginPath(); c.arc(32, 32, 31, 0, 7); c.fill(); c.strokeStyle = "#2a2420"; c.lineWidth = 3; c.beginPath(); c.moveTo(32, 32); c.lineTo(32, 10); c.moveTo(32, 32); c.lineTo(32, 48); c.stroke(); }), emissive: night ? new THREE.Color("#ffe0a0") : new THREE.Color(0), emissiveIntensity: 0.5 }));
  clock.position.set(0, 19, 3.01); tower.add(clock);   // six o'clock
  choirHillFar(scene, 10, -150, 70, laneY(10, -100), r);
  farRidge(scene, r, 520, 95, 0);
  // street life: lamps, milk bottles on the doorsteps, crates, a water trough, flower pots
  for (const x of [-22, 2, 26]) lamp(scene, x, -3.6, night);
  for (const x of [-10, 14, 38]) lamp(scene, x, 3.6, night);
  if (p.bottles !== false) for (const dx of UPHILL_DOORS) { const side = rng(dx + 300)() < 0.5 ? 1 : -1; for (let k = 0; k < 2; k++) milkBottle(scene, dx + side * 0.6 + k * 0.55, 0.35, -3.3, frost, ["#c8c8d0", "#d8a838", "#c8302a"][Math.abs(dx) % 3]); }
  const crate = (x: number, z: number, ry: number) => { const g = grp(scene, x, z, ry); box(g, 1.4, 1.0, 1.0, M("#9a6a3a", 0.85), 0, 0, 0); for (const yy of [0.15, 0.55]) box(g, 1.42, 0.12, 1.02, M("#7a5232", 0.85), 0, yy, 0); for (let k = 0; k < 6; k++) cyl(g, 0.16, 0.16, 0.5, M("#f4f2ee", 0.3), -0.45 + (k % 3) * 0.45, 1.0, -0.22 + Math.floor(k / 3) * 0.44, 10); };
  crate(-13.5, -3.2, 0.1); crate(23, 3.3, -0.2);
  const trough = grp(scene, 30, -3.1); box(trough, 3.2, 1.1, 1.2, M("#9a948a", 0.9), 0, 0, 0); box(trough, 2.9, 0.05, 0.9, frost ? M("#dce8f2", 0.15) : new THREE.MeshStandardMaterial({ color: "#4a6a7a", roughness: 0.05, metalness: 0.3 }), 0, 1.0, 0);
  for (const [x, z] of [[-29, -3.3], [-5, -3.3], [17, 3.3], [3, 3.3]] as const) { cyl(scene, 0.45, 0.35, 0.7, M("#b8603a", 0.8), x, 0, z, 12); for (let k = 0; k < 5; k++) S(scene, 0.26, M(["#e84a6a", "#3f7a32", "#f2d23a"][k % 3], 0.8), x + Math.sin(k * 1.3) * 0.25, 0.85 + (k % 2) * 0.2, z + Math.cos(k * 1.3) * 0.25); }
  // bunting of old song sheets across the lane
  for (const x0 of [-18, 22]) { const pts = Array.from({ length: 13 }, (_, i) => new THREE.Vector3(x0 + Math.sin(i) * 0.2, 9 - 1.6 * 4 * (i / 12) * (1 - i / 12), -4 + (i / 12) * 8)); scene.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({ color: "#3a3430" })));
    for (let i = 1; i < 12; i++) { const f = new THREE.Mesh(new THREE.PlaneGeometry(0.6, 0.8), new THREE.MeshStandardMaterial({ color: ["#f4ecd8", "#e8d8b8"][i % 2], side: THREE.DoubleSide, roughness: 0.9 })); f.position.copy(pts[i]).add(new THREE.Vector3(0, -0.45, 0)); f.rotation.y = Math.PI / 2; scene.add(f); } }
};
