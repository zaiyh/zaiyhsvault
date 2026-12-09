// Background pack (2026-12-03, for new projects): eight everyday sets built in the blocky style, each fully dressed.
//   classroom, bedroom, livingRoom, library            (interiors: back wall at -Z, walls left and right, open toward +Z)
//   forestPath, beach, cityStreet, park                 (exteriors: open sky; the far scenery sits at -Z)
// Every set keeps a clear floor around the origin (about 7 studs each way) for the actors, so nobody stands inside a prop.
// Params (all optional): night (windows dark, lamps and signs glow and cast light), seed, and a few colours per set.
import * as THREE from "three";
import { makeRng, type Rng } from "../tex/pocRng";

export type ModernParams = { night?: boolean; seed?: number; wall?: string; floor?: string; accent?: string; market?: boolean;
  /** livingRoom only (added 2026-12-04, "mirror"): sofa false drops the sofa; stairs true builds a staircase along the
   *  back wall where the sofa was (and drops the back-wall window, which the landing would cover) */
  sofa?: boolean; stairs?: boolean;
  /** classroom only (liars-blue): the chalkboard's lines of text instead of the default sums */
  board?: string[] };

// ---------------------------------------------------------------- small kit
const M = (color: string, rough = 0.8, metal = 0) => new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: metal });
const glow = (color: string, k = 1.6) => new THREE.MeshStandardMaterial({ color, emissive: new THREE.Color(color), emissiveIntensity: k, roughness: 0.6 });
const shade = (hex: string, k: number) => "#" + new THREE.Color(hex).multiplyScalar(k).getHexString();
const geoCache = new Map<string, THREE.BoxGeometry>();
const BOX = (w: number, h: number, d: number) => { const k = `${w},${h},${d}`; let g = geoCache.get(k); if (!g) { g = new THREE.BoxGeometry(w, h, d); geoCache.set(k, g); } return g; };
/** a box whose base sits at y (not its centre) */
const box = (p: THREE.Object3D, w: number, h: number, d: number, m: THREE.Material | THREE.Material[], x: number, y: number, z: number, ry = 0) => {
  const o = new THREE.Mesh(BOX(w, h, d), m); o.position.set(x, y + h / 2, z); o.rotation.y = ry; o.castShadow = true; o.receiveShadow = true; p.add(o); return o;
};
const cyl = (p: THREE.Object3D, r0: number, r1: number, h: number, m: THREE.Material, x: number, y: number, z: number, seg = 12) => {
  const o = new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), m); o.position.set(x, y + h / 2, z); o.castShadow = true; o.receiveShadow = true; p.add(o); return o;
};
const group = (scene: THREE.Object3D, x = 0, z = 0, ry = 0) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; scene.add(g); return g; };
const canvas = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void, repeat: [number, number] = [1, 1]) => {
  const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...repeat); t.anisotropy = 8; return t;
};
const texM = (t: THREE.Texture, rough = 0.85) => new THREE.MeshStandardMaterial({ map: t, roughness: rough });
const speck = (g: CanvasRenderingContext2D, w: number, h: number, r: Rng, n: number, a = 0.06) => { for (let i = 0; i < n; i++) { g.fillStyle = r() < 0.5 ? `rgba(0,0,0,${a})` : `rgba(255,255,255,${a * 0.8})`; g.fillRect(r() * w, r() * h, 2, 2); } };

// ---------------------------------------------------------------- textures
const planks = (color: string, seed: number) => canvas(256, 256, (g) => {
  const r = makeRng(seed); g.fillStyle = color; g.fillRect(0, 0, 256, 256);
  for (let row = 0; row < 8; row++) {
    const off = r() * 256;
    for (let k = -1; k < 3; k++) { g.fillStyle = shade(color, 0.85 + r() * 0.3); g.fillRect(off + k * 128 + 2, row * 32 + 2, 124, 28); }
    for (let i = 0; i < 6; i++) { g.strokeStyle = "rgba(0,0,0,0.08)"; g.beginPath(); const y = row * 32 + 4 + r() * 24; g.moveTo(0, y); g.bezierCurveTo(80, y + r() * 6 - 3, 170, y + r() * 6 - 3, 256, y); g.stroke(); }
    g.fillStyle = "rgba(0,0,0,0.35)"; g.fillRect(0, row * 32, 256, 2);
  }
  speck(g, 256, 256, r, 800);
});
const tiles = (c1: string, c2: string, n = 4) => canvas(256, 256, (g) => {
  const s = 256 / n; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { g.fillStyle = (i + j) % 2 ? c1 : c2; g.fillRect(i * s, j * s, s, s); }
  g.strokeStyle = "rgba(0,0,0,0.18)"; g.lineWidth = 2; for (let i = 0; i <= n; i++) { g.beginPath(); g.moveTo(i * s, 0); g.lineTo(i * s, 256); g.moveTo(0, i * s); g.lineTo(256, i * s); g.stroke(); }
});
const wallpaper = (base: string, kind: "stripes" | "stars" | "dots" | "plain", c2: string, seed: number) => canvas(256, 256, (g) => {
  const r = makeRng(seed); g.fillStyle = base; g.fillRect(0, 0, 256, 256);
  if (kind === "stripes") { g.fillStyle = c2; for (let x = 0; x < 256; x += 32) g.fillRect(x, 0, 12, 256); }
  if (kind === "dots") { g.fillStyle = c2; for (let y = 16; y < 256; y += 32) for (let x = (y / 32) % 2 ? 16 : 0; x < 256; x += 32) { g.beginPath(); g.arc(x, y, 4, 0, Math.PI * 2); g.fill(); } }
  if (kind === "stars") { g.fillStyle = c2; for (let i = 0; i < 14; i++) { const x = r() * 256, y = r() * 256, s = 4 + r() * 5; g.beginPath(); for (let k = 0; k < 10; k++) { const a = -Math.PI / 2 + (k * Math.PI) / 5, rr = k % 2 ? s * 0.45 : s; g.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } g.fill(); } }
  speck(g, 256, 256, r, 500, 0.03);
});
const brick = (color: string, mortar: string, seed: number) => canvas(256, 256, (g) => {
  const r = makeRng(seed); g.fillStyle = mortar; g.fillRect(0, 0, 256, 256);
  for (let row = 0; row < 16; row++) for (let k = -1; k < 5; k++) { g.fillStyle = shade(color, 0.82 + r() * 0.35); g.fillRect(k * 64 + (row % 2) * 32 + 2, row * 16 + 2, 60, 12); }
  speck(g, 256, 256, r, 1500, 0.08);
});
const ground = (c1: string, c2: string, seed: number, blades = false) => canvas(256, 256, (g) => {
  const r = makeRng(seed); g.fillStyle = c1; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 90; i++) { g.fillStyle = c2; g.globalAlpha = 0.25 + r() * 0.3; g.beginPath(); g.ellipse(r() * 256, r() * 256, 8 + r() * 22, 6 + r() * 14, r() * 3, 0, Math.PI * 2); g.fill(); }
  g.globalAlpha = 1;
  if (blades) for (let i = 0; i < 1500; i++) { const x = r() * 256, y = r() * 256; g.strokeStyle = r() < 0.5 ? shade(c1, 1.25) : shade(c1, 0.75); g.beginPath(); g.moveTo(x, y); g.lineTo(x + r() * 2 - 1, y - 3 - r() * 4); g.stroke(); }
  speck(g, 256, 256, r, 2500, 0.07);
});
/** book spines filling a shelf face */
const books = (seed: number) => canvas(512, 128, (g) => {
  const r = makeRng(seed), cols = ["#8a2a2a", "#2a4a8a", "#2a6a3a", "#c8a03a", "#6a3a6a", "#d8d0c0", "#3a3a3a", "#c86a2a", "#4a8a9a"];
  g.fillStyle = "#2a1a12"; g.fillRect(0, 0, 512, 128);
  let x = 2; while (x < 510) { const w = 10 + r() * 16, h = 80 + r() * 44, c = cols[Math.floor(r() * cols.length)]; g.fillStyle = c; g.fillRect(x, 128 - h, w, h);
    g.fillStyle = "rgba(255,255,255,0.35)"; g.fillRect(x + 2, 128 - h + 10, w - 4, 3); g.fillRect(x + 2, 128 - 16, w - 4, 3); g.fillStyle = "rgba(0,0,0,0.25)"; g.fillRect(x + w - 2, 128 - h, 2, h); x += w + 1 + (r() < 0.08 ? 14 : 0); }
});

// ---------------------------------------------------------------- shared furniture
const sky = (night: boolean) => canvas(64, 128, (g) => {
  const gd = g.createLinearGradient(0, 0, 0, 128);
  if (night) { gd.addColorStop(0, "#0a1230"); gd.addColorStop(1, "#2a3a6a"); } else { gd.addColorStop(0, "#7ab4f0"); gd.addColorStop(1, "#dceaf8"); }
  g.fillStyle = gd; g.fillRect(0, 0, 64, 128);
  if (night) { g.fillStyle = "#fff"; for (let i = 0; i < 30; i++) g.fillRect((i * 37) % 64, (i * 53) % 90, 1, 1); g.fillStyle = "#f2ecd0"; g.beginPath(); g.arc(44, 24, 7, 0, Math.PI * 2); g.fill(); }
  else { g.fillStyle = "rgba(255,255,255,0.85)"; for (const [x, y] of [[14, 40], [40, 70]]) { g.beginPath(); g.ellipse(x, y, 14, 5, 0, 0, Math.PI * 2); g.fill(); } }
});
/** a window in a wall facing +Z (local): frame, cross bars, sill, glass showing the sky; curtains optional */
const windowUnit = (p: THREE.Object3D, w: number, h: number, night: boolean, frame: string, curtain?: string) => {
  const g = new THREE.Group(); p.add(g);
  const glass = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: sky(night), emissive: new THREE.Color("#ffffff"), emissiveMap: sky(night), emissiveIntensity: night ? 0.6 : 0.9 }));
  glass.position.set(0, h / 2, 0.02); g.add(glass);
  const fm = M(frame, 0.6);
  box(g, w + 0.6, 0.3, 0.4, fm, 0, -0.3, 0.1); box(g, w + 0.6, 0.3, 0.3, fm, 0, h, 0.1);
  for (const sx of [-1, 1]) box(g, 0.3, h, 0.3, fm, sx * (w / 2 + 0.15), 0, 0.1);
  box(g, 0.16, h, 0.16, fm, 0, 0, 0.1); box(g, w, 0.16, 0.16, fm, 0, h / 2, 0.1);
  box(g, w + 1.2, 0.2, 0.9, fm, 0, -0.5, 0.35); // sill
  if (curtain) for (const sx of [-1, 1]) {
    const cm = M(curtain, 0.95);
    for (let k = 0; k < 4; k++) box(g, 0.42, h + 1.4, 0.3, cm, sx * (w / 2 + 0.2 + k * 0.34), -0.6, 0.45 + (k % 2) * 0.12);
    box(g, w + 3.4, 0.14, 0.14, M("#3a2a1a", 0.5), 0, h + 0.9, 0.5);
  }
  return g;
};
const lamp = (scene: THREE.Object3D, p: THREE.Object3D, x: number, y: number, z: number, night: boolean, shadeColor = "#f2e2c0", intensity = 22) => {
  const m = night ? glow(shadeColor, 1.2) : M(shadeColor, 0.9);
  cyl(p, 0.5, 0.8, 0.9, m, x, y, z, 10);
  if (night) { const l = new THREE.PointLight("#ffcf90", intensity, 22, 1.6); l.position.set(x, y + 0.4, z); (p.parent ? p : scene).add(l); }
};
const chair = (p: THREE.Object3D, x: number, z: number, ry: number, c: string, legs = "#4a4a50") => {
  const g = group(p, x, z, ry), lm = M(legs, 0.5, 0.3);
  for (const [a, b] of [[-0.8, -0.8], [0.8, -0.8], [-0.8, 0.8], [0.8, 0.8]]) box(g, 0.18, 2.0, 0.18, lm, a, 0, b);
  box(g, 2.0, 0.22, 2.0, M(c, 0.7), 0, 2.0, 0); box(g, 2.0, 2.0, 0.2, M(c, 0.7), 0, 2.2, -0.9);
  return g;
};
const desk = (p: THREE.Object3D, x: number, z: number, ry: number, w: number, d: number, top: string, legs = "#4a4a50", h = 2.6) => {
  const g = group(p, x, z, ry), lm = M(legs, 0.5, 0.3);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) box(g, 0.2, h, 0.2, lm, sx * (w / 2 - 0.2), 0, sz * (d / 2 - 0.2));
  box(g, w, 0.22, d, M(top, 0.6), 0, h, 0);
  return g;
};
const shelf = (p: THREE.Object3D, x: number, z: number, ry: number, w: number, h: number, wood: string, seed: number, boards = 5) => {
  const g = group(p, x, z, ry), wm = M(wood, 0.7), d = 1.4;
  box(g, w, h, 0.2, wm, 0, 0, -d / 2 + 0.1);
  for (const sx of [-1, 1]) box(g, 0.25, h, d, wm, sx * (w / 2 - 0.12), 0, 0);
  const bk = texM(books(seed));
  for (let k = 0; k < boards; k++) {
    const y = 0.25 + (k * (h - 0.6)) / boards; box(g, w, 0.18, d, wm, 0, y, 0);
    const row = new THREE.Mesh(new THREE.PlaneGeometry(w - 0.5, (h - 0.6) / boards - 0.3), bk);
    row.position.set(0, y + 0.18 + ((h - 0.6) / boards - 0.3) / 2, 0.35); g.add(row);
    const t = (bk.map as THREE.Texture).clone(); t.offset.x = k * 0.37; t.needsUpdate = true; row.material = texM(t);
  }
  box(g, w, 0.25, d, wm, 0, h, 0);
  return g;
};
const plant = (p: THREE.Object3D, x: number, z: number, s = 1, pot = "#b8643a") => {
  const g = group(p, x, z); g.scale.setScalar(s);
  cyl(g, 0.7, 0.55, 1.2, M(pot, 0.8), 0, 0, 0);
  const lm = M("#3a8a3a", 0.8);
  for (let i = 0; i < 7; i++) { const a = (i / 7) * Math.PI * 2, l = new THREE.Mesh(new THREE.ConeGeometry(0.28, 1.8, 4), lm); l.position.set(Math.cos(a) * 0.35, 2.0, Math.sin(a) * 0.35); l.rotation.set(Math.sin(a) * 0.5, 0, -Math.cos(a) * 0.5); l.castShadow = true; g.add(l); }
  return g;
};
const frame = (p: THREE.Object3D, x: number, y: number, z: number, w: number, h: number, seed: number, ry = 0) => {
  const r = makeRng(seed), g = group(p, x, z, ry);
  box(g, w + 0.3, h + 0.3, 0.15, M("#3a2a1a", 0.5), 0, y - 0.15, 0);
  const pic = canvas(128, 128, (c) => { const sk = ["#8ac0e8", "#f2b888", "#c8a8e0"][Math.floor(r() * 3)]; c.fillStyle = sk; c.fillRect(0, 0, 128, 128); c.fillStyle = "#4a8a4a"; c.beginPath(); c.moveTo(0, 128); c.lineTo(40 + r() * 30, 50 + r() * 30); c.lineTo(128, 128); c.fill(); c.fillStyle = "#f2e08a"; c.beginPath(); c.arc(90, 30, 12, 0, Math.PI * 2); c.fill(); });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), texM(pic)); m.position.set(0, y + h / 2, 0.09); g.add(m);
};
const tree = (p: THREE.Object3D, x: number, z: number, s: number, r: Rng, leaf = "#3a8a3a") => {
  const g = group(p, x, z, r() * 6); g.scale.setScalar(s);
  box(g, 1.2, 6, 1.2, M("#6a4a2e", 0.9), 0, 0, 0);
  const lm = M(leaf, 0.85), lm2 = M(shade(leaf, 0.78), 0.85);
  box(g, 6, 3, 6, lm2, 0, 5.5, 0); box(g, 4.6, 2.6, 4.6, lm, 0.3, 8.0, -0.2); box(g, 2.8, 2, 2.8, lm, -0.2, 10.2, 0.2);
  for (let i = 0; i < 4; i++) box(g, 1.6, 1.6, 1.6, i % 2 ? lm : lm2, (r() - 0.5) * 5, 5 + r() * 3, (r() - 0.5) * 5);
};
const bush = (p: THREE.Object3D, x: number, z: number, s: number, c = "#3a7a34") => { const g = group(p, x, z); g.scale.setScalar(s); box(g, 2.4, 1.4, 2, M(c, 0.85), 0, 0, 0); box(g, 1.6, 0.9, 1.4, M(shade(c, 1.15), 0.85), 0.3, 1.2, 0); };
const fenceRun = (p: THREE.Object3D, x0: number, x1: number, z: number, c = "#e8e2d4") => {
  const m = M(c, 0.7); for (let x = x0; x <= x1; x += 1.6) box(p, 0.35, 3, 0.25, m, x, 0, z); box(p, x1 - x0, 0.3, 0.2, m, (x0 + x1) / 2, 1.0, z + 0.1); box(p, x1 - x0, 0.3, 0.2, m, (x0 + x1) / 2, 2.2, z + 0.1);
};

/** a room shell: floor, back wall at -D, side walls at +-W/2, baseboards and a cornice */
const room = (scene: THREE.Scene, W: number, D: number, H: number, floorM: THREE.Material, wallM: THREE.Material, trim: string, night = false) => {
  const f = new THREE.Mesh(new THREE.PlaneGeometry(W, D + 40), floorM); f.rotation.x = -Math.PI / 2; f.position.set(0, 0, -D / 2 + 20); f.receiveShadow = true; scene.add(f);
  // walls and ceiling only receive shadows, so the sun still reaches the floor through the open "fourth wall" and roof
  const noCast = (o: THREE.Mesh) => { o.castShadow = false; return o; };
  noCast(box(scene, W, H, 1, wallM, 0, 0, -D - 0.5));
  for (const sx of [-1, 1]) noCast(box(scene, 1, H, D + 40, wallM, sx * (W / 2 + 0.5), 0, -D / 2 + 20));
  const ceil = noCast(box(scene, W + 2, 0.6, D + 40, glow("#e8e0d2", night ? 0.08 : 0.55), 0, H, -D / 2 + 20)); ceil.receiveShadow = false;
  // at night the ceiling lights are on: a warm fill over the actors so faces stay readable
  if (night) { const f = new THREE.PointLight("#ffe2b8", 55, 46, 1.4); f.position.set(0, H - 2, 5); scene.add(f); }
  for (const x of [-W / 4, W / 4]) for (const z of [-D + 4, 2]) noCast(box(scene, 5, 0.3, 1.2, glow("#fffaf0", 0.9), x, H - 0.3, z));
  const tm = M(trim, 0.6);
  box(scene, W, 0.8, 0.3, tm, 0, 0, -D + 0.15); box(scene, W, 0.5, 0.5, tm, 0, H - 0.5, -D + 0.25);
  for (const sx of [-1, 1]) box(scene, 0.3, 0.8, D + 40, tm, sx * (W / 2 - 0.15), 0, -D / 2 + 20);
};
const outdoorGround = (scene: THREE.Scene, t: THREE.Texture) => { const g = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), texM(t, 0.95)); g.rotation.x = -Math.PI / 2; g.receiveShadow = true; scene.add(g); };

// ---------------------------------------------------------------- the sets
export const buildClassroom = (scene: THREE.Scene, p: ModernParams) => {
  const night = !!p.night, s = p.seed ?? 3, W = 40, D = 16, H = 16;
  const wall = new THREE.MeshStandardMaterial({ map: wallpaper(p.wall ?? "#efe6cf", "plain", "#000", s), roughness: 0.9 });
  room(scene, W, D, H, texM(planks(p.floor ?? "#b8875a", s), 0.7), wall, "#6a8a6a", night);
  box(scene, W, 3.6, 0.2, M(p.accent ?? "#7a9a78", 0.8), 0, 0, -D + 0.1);                       // wainscot
  // chalkboard with chalk writing
  const board = canvas(512, 200, (g) => {
    g.fillStyle = "#2a4a3a"; g.fillRect(0, 0, 512, 200); g.fillStyle = "rgba(255,255,255,0.05)"; for (let i = 0; i < 30; i++) g.fillRect(i * 17 % 512, (i * 31) % 200, 60, 8);
    g.strokeStyle = "rgba(240,240,230,0.85)"; g.fillStyle = "rgba(240,240,230,0.9)"; g.lineWidth = 3; g.font = "bold 30px sans-serif";
    if (p.board) { g.font = "bold 40px sans-serif"; p.board.forEach((l, i) => g.fillText(l, 30, 60 + i * 56)); return; }
    g.fillText("2 + 3 = 5", 30, 60); g.fillText("A  B  C", 30, 120); g.fillText("Today:", 300, 50);
    g.beginPath(); g.arc(400, 120, 30, 0, Math.PI * 2); g.stroke(); g.beginPath(); g.moveTo(330, 170); g.lineTo(380, 100); g.lineTo(430, 170); g.closePath(); g.stroke();
  });
  const bm = new THREE.Mesh(new THREE.PlaneGeometry(18, 7), texM(board, 0.9)); bm.position.set(0, 6.2 + 3.5, -D + 0.2); scene.add(bm);
  box(scene, 18.8, 0.5, 0.3, M("#8a6a42"), 0, 5.9, -D + 0.15); box(scene, 18.8, 7.8, 0.15, M("#8a6a42"), 0, 5.8, -D + 0.05);
  box(scene, 18.8, 0.3, 0.7, M("#8a6a42"), 0, 5.9, -D + 0.4);                                      // chalk ledge
  for (const [x, c] of [[-4, "#fff"], [-3.4, "#f2e08a"], [3, "#fff"]] as const) box(scene, 0.4, 0.12, 0.12, M(c), x, 6.2, -D + 0.5);
  // clock and alphabet strip
  const clock = canvas(128, 128, (g) => { g.fillStyle = "#fff"; g.beginPath(); g.arc(64, 64, 60, 0, Math.PI * 2); g.fill(); g.strokeStyle = "#222"; g.lineWidth = 6; g.stroke(); for (let k = 0; k < 12; k++) { const a = (k / 12) * Math.PI * 2; g.fillStyle = "#222"; g.fillRect(64 + Math.cos(a) * 48 - 2, 64 + Math.sin(a) * 48 - 2, 5, 5); } g.lineWidth = 5; g.beginPath(); g.moveTo(64, 64); g.lineTo(64, 26); g.moveTo(64, 64); g.lineTo(92, 70); g.stroke(); });
  const cm = new THREE.Mesh(new THREE.CircleGeometry(1.3, 24), texM(clock, 0.5)); cm.position.set(12, 12, -D + 0.2); scene.add(cm);
  const letters = canvas(1024, 64, (g) => { const cols = ["#e84a4a", "#4a8ae8", "#e8b84a", "#4ab86a"]; "ABCDEFGHIJKLMNOPQRSTUVWXYZ".split("").forEach((L, i) => { g.fillStyle = cols[i % 4]; g.fillRect(i * 39 + 2, 4, 36, 56); g.fillStyle = "#fff"; g.font = "bold 40px sans-serif"; g.fillText(L, i * 39 + 8, 48); }); });
  const lm = new THREE.Mesh(new THREE.PlaneGeometry(36, 2.2), texM(letters)); lm.position.set(0, 14.2, -D + 0.15); scene.add(lm);
  // windows on the left wall, a door on the right
  for (const z of [-11, -3, 5]) { const w = windowUnit(scene, 5, 6, night, "#e8e2d4"); w.position.set(-W / 2 + 0.05, 5, z); w.rotation.y = Math.PI / 2; }
  const door = group(scene, W / 2 - 0.05, -9, -Math.PI / 2); box(door, 4.4, 9.4, 0.3, M("#8a5a3a", 0.6), 0, 0, 0); cyl(door, 0.2, 0.2, 0.4, M("#c8b070", 0.3, 0.6), 1.6, 4.4, 0.3);
  // teacher's desk to one side, apple and books, a globe
  desk(scene, 11, -10, 0, 7, 3.2, "#8a5a3a", "#5a3a22", 3.0);
  box(scene, 6.6, 2.6, 0.2, M("#7a4a2e"), 11, 0.2, -8.5);
  const apple = new THREE.Mesh(new THREE.IcosahedronGeometry(0.35, 1), M("#d8282a", 0.5)); apple.position.set(9, 3.6, -10); scene.add(apple);
  box(scene, 1.6, 0.3, 1.1, M("#2a4a8a"), 12.4, 3.22, -10.2); box(scene, 1.5, 0.3, 1.0, M("#c8a03a"), 12.4, 3.52, -10.1);
  const globe = new THREE.Mesh(new THREE.SphereGeometry(0.8, 16, 12), M("#3a7ac8", 0.5)); globe.position.set(13.6, 4.6, -10.4); scene.add(globe);
  cyl(scene, 0.4, 0.5, 0.5, M("#8a6a42"), 13.6, 3.2, -10.4);
  // student desks in rows on both sides of a centre aisle (the actors use the aisle)
  const deskTops = ["#d8b88a"]; void deskTops;
  for (const sx of [-1, 1]) for (const z of [-3, 3, 9]) for (const k of [0, 1]) {
    const x = sx * (9 + k * 6);
    desk(scene, x, z, 0, 3.6, 2.4, "#d8b88a", "#4a6a8a");
    chair(scene, x, z + 2.6, Math.PI, "#4a7ab8", "#4a4a50");
    box(scene, 1.2, 0.12, 0.9, M(["#e84a4a", "#4ab86a", "#e8b84a"][(k + z + 9) % 3]), x - 0.6, 2.82, z);  // a notebook
  }
  shelf(scene, -15, -13.6, 0, 6, 7, "#8a6a42", s + 5, 4);
  plant(scene, 17.5, -13.5, 1.1);
  if (night) for (const x of [-10, 10]) { const l = new THREE.PointLight("#ffe8c8", 30, 30, 1.6); l.position.set(x, 14, -4); scene.add(l); }
};

export const buildBedroom = (scene: THREE.Scene, p: ModernParams) => {
  const night = !!p.night, s = p.seed ?? 5, W = 30, D = 14, H = 15;
  room(scene, W, D, H, texM(ground(p.floor ?? "#9aa8c8", shade(p.floor ?? "#9aa8c8", 0.85), s), 0.95), texM(wallpaper(p.wall ?? "#bcd0ea", "stars", "#f2f2fa", s), 0.9), "#f2efe8", night);
  const w = windowUnit(scene, 6, 6, night, "#f2efe8", p.accent ?? "#e8a8b8"); w.position.set(0, 5.5, -D + 0.05);
  // bed against the back wall, left: frame, mattress, quilt with a pattern, two pillows, headboard
  const bed = group(scene, -9.5, -D + 5.2);
  box(bed, 6.4, 1.4, 9.6, M("#8a5a3a", 0.6), 0, 0, 0); box(bed, 6.4, 5, 0.6, M("#8a5a3a", 0.6), 0, 0, -4.9);
  box(bed, 6, 1, 9.2, M("#f2f2ee", 0.9), 0, 1.4, 0);
  const quilt = canvas(128, 128, (g) => { g.fillStyle = p.accent ?? "#e8a8b8"; g.fillRect(0, 0, 128, 128); g.fillStyle = "#f2efe8"; for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) if ((i + j) % 2) g.fillRect(i * 32, j * 32, 32, 32); g.strokeStyle = "rgba(0,0,0,0.2)"; g.setLineDash([4, 3]); for (let i = 0; i <= 4; i++) { g.beginPath(); g.moveTo(i * 32, 0); g.lineTo(i * 32, 128); g.moveTo(0, i * 32); g.lineTo(128, i * 32); g.stroke(); } });
  box(bed, 6.3, 0.5, 6.6, texM(quilt, 0.95), 0, 2.3, 1.4);
  for (const x of [-1.5, 1.5]) box(bed, 2.6, 0.8, 1.6, M("#f8f6f0", 0.95), x, 2.4, -3.4);
  const teddy = group(bed, 2.2, 0.8); const tm = M("#b8844a", 0.95); box(teddy, 0.9, 1, 0.7, tm, 0, 2.8, 0); box(teddy, 0.8, 0.8, 0.7, tm, 0, 3.8, 0); for (const sx of [-1, 1]) box(teddy, 0.3, 0.3, 0.2, tm, sx * 0.35, 4.5, 0);
  // nightstand + lamp, desk + computer + chair on the right, posters, rug, toy shelf
  box(scene, 2.4, 2.4, 2.2, M("#f2efe8", 0.7), -4.6, 0, -D + 1.6); lamp(scene, scene, -4.6, 2.4, -D + 1.6, night, "#f2d88a");
  desk(scene, 9.5, -D + 2.2, 0, 7, 3, "#f2efe8", "#c8c8c8", 2.9);
  box(scene, 3, 2, 0.25, M("#1a1a1e", 0.4), 9.5, 3.2, -D + 1.4); const scr = new THREE.Mesh(new THREE.PlaneGeometry(2.7, 1.7), night ? glow("#6ab0f0", 1.4) : M("#3a6a9a", 0.3)); scr.position.set(9.5, 4.2, -D + 1.54); scene.add(scr);
  box(scene, 2.4, 0.12, 0.9, M("#2a2a2e"), 9.5, 3.12, -D + 2.6);
  chair(scene, 9.5, -D + 5, Math.PI, "#e8742a", "#2a2a2e");
  const poster = (x: number, y: number, c: string, k: number) => { const t = canvas(96, 128, (g) => { g.fillStyle = c; g.fillRect(0, 0, 96, 128); g.fillStyle = "#fff"; if (k === 0) { g.beginPath(); g.arc(48, 56, 28, 0, Math.PI * 2); g.fill(); g.strokeStyle = "#fff"; g.lineWidth = 4; g.beginPath(); g.ellipse(48, 56, 44, 12, -0.3, 0, Math.PI * 2); g.stroke(); } else { g.beginPath(); g.moveTo(48, 20); g.lineTo(80, 100); g.lineTo(16, 100); g.closePath(); g.fill(); } g.font = "bold 16px sans-serif"; g.fillText(k ? "CLIMB!" : "SPACE", 20, 120); }); const m = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 3.2), texM(t)); m.position.set(x, y, -D + 0.08); scene.add(m); };
  poster(8, 9.5, "#2a2a5a", 0); poster(11.5, 9, "#3a8a6a", 1);
  const rug = new THREE.Mesh(new THREE.CircleGeometry(4.5, 28), texM(canvas(128, 128, (g) => { for (let r = 64; r > 0; r -= 10) { g.fillStyle = r % 20 ? "#f2d88a" : "#e8a8b8"; g.beginPath(); g.arc(64, 64, r, 0, Math.PI * 2); g.fill(); } }), 0.95));
  rug.rotation.x = -Math.PI / 2; rug.position.set(1, 0.03, -3); rug.receiveShadow = true; scene.add(rug);
  shelf(scene, -W / 2 + 1, -2, Math.PI / 2, 5, 6, "#f2efe8", s + 2, 3);
  const ball = new THREE.Mesh(new THREE.SphereGeometry(0.7, 16, 12), M("#e84a4a", 0.5)); ball.position.set(12, 0.7, 2); ball.castShadow = true; scene.add(ball);
  frame(scene, -9.5, 9, -D + 0.1, 3, 2.2, s + 1);
};

/** A straight wooden staircase along the back wall (added 2026-12-04, "mirror"), rising right to left:
 *  10 steps of 0.75 x 1.0, first riser at x 3, top at x -7, 3.6 deep from the back wall, then a landing at 7.5 running to
 *  the left wall with a doorway up there. Treads overhang a little, risers are painted, a red runner goes down the middle,
 *  panelling closes the space under the flight to the floor. The banister (newel, balusters, handrail) starts at step 6,
 *  so the lowest five steps are open on the room side (a child can sit on them, or slip off them). */
const staircase = (scene: THREE.Scene, o: { D: number; W: number; wall: string; night: boolean }) => {
  const { D, W } = o, n = 10, rise = 0.75, run = 1.0, x0 = 3, dep = 3.6, zb = -D, zf = -D + dep, zc = -D + dep / 2;
  const tread = M("#8a5a32", 0.55), riser = M("#f2ece0", 0.7), runner = M("#9a2a2a", 0.95), runEdge = M("#d8b060", 0.8), trim = M("#f2ece0", 0.6);
  const panelTex = canvas(128, 128, (g) => { g.fillStyle = "#ece4d4"; g.fillRect(0, 0, 128, 128); g.strokeStyle = "rgba(0,0,0,0.16)"; g.lineWidth = 4; g.strokeRect(14, 14, 100, 100); g.strokeStyle = "rgba(255,255,255,0.5)"; g.lineWidth = 2; g.strokeRect(19, 19, 90, 90); }, [1, 1]);
  const xs = (k: number) => x0 + 0.5 - k * run;                          // centre x of step k (1..n)
  for (let k = 1; k <= n; k++) {
    const top = k * rise, cx = xs(k);
    const fill = box(scene, run, top - 0.12, dep, texM(panelTex, 0.8), cx, 0, zc); fill.castShadow = false;   // solid under the step
    box(scene, run + 0.12, 0.12, dep + 0.12, tread, cx + 0.06, top - 0.12, zc + 0.06);                     // tread with a nose
    box(scene, 0.06, rise - 0.12, dep - 0.1, riser, cx + run / 2 + 0.01, top - rise, zc - 0.05);           // painted riser
    box(scene, run + 0.12, 0.03, 1.8, runner, cx + 0.06, top, zc - 0.2);                                   // carpet runner
    box(scene, 0.03, rise - 0.12, 1.8, runner, cx + run / 2 + 0.05, top - rise, zc - 0.2);
    for (const dz of [-1.12, 0.72]) box(scene, 0.1, 0.06, 0.1, runEdge, cx + run / 2 + 0.06, top - 0.06, zc + dz);   // stair rods
  }
  // the side stringer on the room side, following the nosing line
  const ang = Math.atan2(n * rise, n * run), len = Math.hypot(n * rise, n * run) + 0.4;
  const str = new THREE.Mesh(new THREE.BoxGeometry(len, 0.9, 0.22), trim); str.castShadow = true;
  str.position.set(x0 - (n * run) / 2, (n * rise) / 2 - 0.25, zf + 0.12); str.rotation.z = -ang; scene.add(str);
  // the landing, back-left, to the left wall: panelled front, boards on top
  const lx0 = x0 - n * run, lx1 = -W / 2, lw = lx0 - lx1, lcx = (lx0 + lx1) / 2;
  box(scene, lw, n * rise - 0.12, dep, texM(canvas(256, 128, (g) => { g.fillStyle = "#ece4d4"; g.fillRect(0, 0, 256, 128); g.strokeStyle = "rgba(0,0,0,0.16)"; g.lineWidth = 4; for (let i = 0; i < 4; i++) g.strokeRect(10 + i * 62, 14, 52, 100); }), 0.8), lcx, 0, zc);
  box(scene, lw, 0.14, dep + 0.12, tread, lcx, n * rise - 0.14, zc + 0.06); box(scene, lw, 0.03, 2.4, runner, lcx, n * rise, zc - 0.2);
  box(scene, lw, 0.5, 0.24, trim, lcx, n * rise - 0.62, zf + 0.12);
  // banister: chunky newel at step 6, square balusters two per step, handrail up the slope and along the landing
  const wood = M("#6a4228", 0.5), bal = M("#f2ece0", 0.6), railH = 2.8, zr = zf - 0.18;
  const railY = (x: number) => rise * (x0 + 1 - x) / run + railH;          // rail height over the nosing line
  const k0 = 6, nx = xs(k0) + 0.3;
  box(scene, 0.55, k0 * rise + railH + 0.3, 0.55, wood, nx, 0, zr); box(scene, 0.75, 0.25, 0.75, wood, nx, k0 * rise + railH + 0.3, zr);
  const ball = new THREE.Mesh(new THREE.SphereGeometry(0.3, 12, 8), wood); ball.position.set(nx, k0 * rise + railH + 0.8, zr); ball.castShadow = true; scene.add(ball);
  for (let k = k0; k <= n; k++) for (const dx of [-0.25, 0.25]) { const x = xs(k) + dx; if (k === k0 && dx > 0) continue; box(scene, 0.13, railY(x) - k * rise, 0.13, bal, x, k * rise, zr); }
  const rx1 = x0 - n * run, rl = Math.hypot(nx - rx1, railY(rx1) - railY(nx));
  const rail = new THREE.Mesh(new THREE.BoxGeometry(rl, 0.22, 0.3), wood); rail.castShadow = true;
  rail.position.set((nx + rx1) / 2, (railY(nx) + railY(rx1)) / 2 + 0.1, zr); rail.rotation.z = -ang; scene.add(rail);
  const ly = n * rise + railH;
  box(scene, 0.4, ly - n * rise + 0.3, 0.4, wood, rx1, n * rise, zr);                                     // post at the top
  box(scene, lw, 0.22, 0.3, wood, lcx, ly, zr);
  for (let x = rx1 - 0.6; x > lx1 + 0.3; x -= 0.6) box(scene, 0.13, railH, 0.13, bal, x, n * rise, zr);
  // the doorway upstairs, in the left wall above the landing (dark hall beyond)
  const dz = zc - 0.1, dh = 6.2, dwid = 2.6;
  const hole = new THREE.Mesh(new THREE.PlaneGeometry(dwid, dh), M(o.night ? "#0a0a10" : "#3a3028", 0.9)); hole.rotation.y = Math.PI / 2; hole.position.set(-W / 2 + 0.02, n * rise + dh / 2, dz); scene.add(hole);
  for (const s of [-1, 1]) box(scene, 0.2, dh + 0.2, 0.3, trim, -W / 2 + 0.1, n * rise, dz + s * (dwid / 2 + 0.15));
  box(scene, 0.2, 0.3, dwid + 0.6, trim, -W / 2 + 0.1, n * rise + dh, dz);
};

export const buildLivingRoom =(scene: THREE.Scene, p: ModernParams) => {
  const night = !!p.night, s = p.seed ?? 7, W = 34, D = 14, H = 15;
  room(scene, W, D, H, texM(planks(p.floor ?? "#9a6a42", s), 0.7), texM(wallpaper(p.wall ?? "#e8d8c0", "stripes", "#e0ceb2", s), 0.9), "#f2efe8", night);
  // sofa against the back wall with cushions
  if (p.sofa !== false && !p.stairs) {
  const sofaC = p.accent ?? "#3a6a8a", so = group(scene, -3, -D + 2.2);
  box(so, 10, 1.8, 3.4, M(sofaC, 0.95), 0, 0.4, 0); box(so, 10, 3, 1, M(shade(sofaC, 0.9), 0.95), 0, 2.2, -1.2);
  for (const sx of [-1, 1]) box(so, 1, 2.6, 3.4, M(shade(sofaC, 0.9), 0.95), sx * 4.8, 0.4, 0);
  for (const x of [-2.2, 2.2]) box(so, 4.2, 0.6, 3, M(shade(sofaC, 1.1), 0.95), x, 2.2, 0.2);
  for (const [x, c] of [[-3.2, "#e8c84a"], [3.2, "#e8742a"]] as const) box(so, 1.6, 1.6, 0.5, M(c, 0.95), x, 2.8, -0.6, 0.1);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) box(so, 0.3, 0.4, 0.3, M("#2a1a12"), sx * 4.6, 0, sz * 1.4);
  }
  if (p.stairs) staircase(scene, { D, W, wall: p.wall ?? "#e8d8c0", night });
  // coffee table offset to the left, TV on a stand at the right, floor lamp, side table, bookshelf, window, pictures
  desk(scene, -10.5, -2, 0, 4.4, 2.6, "#6a4228", "#6a4228", 1.4);
  box(scene, 1.4, 0.2, 1.0, M("#c83a3a"), -11.2, 1.6, -2); const mug = cyl(scene, 0.25, 0.25, 0.5, M("#f2f2ee"), -9.6, 1.62, -1.8); void mug;
  const tv = group(scene, W / 2 - 2.4, -4, -Math.PI / 2);
  box(tv, 6, 2.4, 1.8, M("#3a2a1e", 0.6), 0, 0, 0); box(tv, 6.4, 3.8, 0.3, M("#121214", 0.3), 0, 3.0, 0);
  const tvs = new THREE.Mesh(new THREE.PlaneGeometry(6, 3.4), night ? glow("#7ab4e8", 1.0) : M("#1a2a3a", 0.2)); tvs.position.set(0, 4.9, 0.16); tv.add(tvs);
  plant(scene, W / 2 - 2.2, -D + 2, 1.3);
  const fl = group(scene, 4.8, -D + 2.6); cyl(fl, 0.6, 0.7, 0.2, M("#2a2a2e", 0.4, 0.4), 0, 0, 0); cyl(fl, 0.08, 0.08, 6.4, M("#2a2a2e", 0.4, 0.4), 0, 0.2, 0); lamp(scene, fl, 0, 6.4, 0, night, "#f2e2c0", 26);
  if (!p.stairs) { const w = windowUnit(scene, 5, 5.5, night, "#f2efe8", "#c86a4a"); w.position.set(-11, 5.5, -D + 0.05); }
  if (p.stairs) { frame(scene, -1, 9.8, -D + 0.1, 3, 2.2, s + 3); frame(scene, 2.6, 7.6, -D + 0.1, 1.6, 2, s + 4); }        // hung up the stair wall
  else { frame(scene, -3, 8.6, -D + 0.1, 4, 2.6, s + 3); frame(scene, 2, 9.2, -D + 0.1, 1.8, 2.2, s + 4); }
  shelf(scene, -W / 2 + 1, -6, Math.PI / 2, 6, 9, "#6a4228", s + 6, 5);
  const rug = new THREE.Mesh(new THREE.PlaneGeometry(14, 9), texM(canvas(128, 96, (g) => { g.fillStyle = "#8a2a2a"; g.fillRect(0, 0, 128, 96); g.strokeStyle = "#e8c88a"; g.lineWidth = 4; g.strokeRect(8, 8, 112, 80); for (let i = 0; i < 5; i++) { g.beginPath(); g.moveTo(20 + i * 22, 48); g.lineTo(31 + i * 22, 30); g.lineTo(42 + i * 22, 48); g.lineTo(31 + i * 22, 66); g.closePath(); g.stroke(); } }), 0.95));
  rug.rotation.x = -Math.PI / 2; rug.position.set(-2, 0.03, -3); rug.receiveShadow = true; scene.add(rug);
};

export const buildLibrary = (scene: THREE.Scene, p: ModernParams) => {
  const night = !!p.night, s = p.seed ?? 11, W = 40, D = 18, H = 20;
  room(scene, W, D, H, texM(planks(p.floor ?? "#7a4a2a", s), 0.7), texM(wallpaper(p.wall ?? "#6a3a2a", "plain", "#000", s), 0.9), "#3a2418", night);
  // the back wall is all bookshelves with an arched window in the middle
  for (const x of [-14.5, -7.5, 7.5, 14.5]) shelf(scene, x, -D + 0.8, 0, 7, 14, "#5a3420", s + x * 7, 7);
  const w = windowUnit(scene, 6, 9, night, "#3a2418"); w.position.set(0, 4, -D + 0.05);
  const arch = new THREE.Mesh(new THREE.CircleGeometry(3, 24, 0, Math.PI), new THREE.MeshStandardMaterial({ map: sky(night), emissive: new THREE.Color("#fff"), emissiveMap: sky(night), emissiveIntensity: night ? 0.6 : 0.9 })); arch.position.set(0, 13, -D + 0.07); scene.add(arch);
  // side shelves, a rolling ladder, reading tables with green lamps, a globe, a rug runner
  for (const sx of [-1, 1]) for (const z of [-10, -3]) shelf(scene, sx * (W / 2 - 1), z, -sx * Math.PI / 2, 6.5, 12, "#5a3420", s + z * 3 + sx, 6);
  const lad = group(scene, -10.5, -D + 2.6, 0.08), lm = M("#8a6a42", 0.6);
  for (const sx of [-1, 1]) box(lad, 0.25, 13, 0.25, lm, sx * 0.9, 0, 0); for (let k = 1; k < 13; k += 1.5) box(lad, 1.8, 0.18, 0.25, lm, 0, k, 0);
  for (const sx of [-1, 1]) {
    desk(scene, sx * 11, 1, 0, 6, 3, "#5a3420", "#3a2418", 2.8);
    for (const dz of [-2.6, 2.6]) chair(scene, sx * 11, 1 + dz, dz < 0 ? 0 : Math.PI, "#7a2a2a", "#3a2418");
    const lp = group(scene, sx * 11 + 1.6, 1); cyl(lp, 0.3, 0.4, 0.15, M("#c8a03a", 0.3, 0.7), 0, 3.0, 0); cyl(lp, 0.06, 0.06, 1.2, M("#c8a03a", 0.3, 0.7), 0, 3.0, 0);
    const sh = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.9, 0.6, 12, 1, true), night ? glow("#2a8a4a", 0.8) : M("#2a7a4a", 0.4)); sh.position.set(0, 4.3, 0); (sh.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide; lp.add(sh);
    if (night) { const l = new THREE.PointLight("#ffd8a0", 18, 16, 1.6); l.position.set(sx * 11 + 1.6, 4, 1); scene.add(l); }
    box(scene, 1.8, 0.35, 1.3, M("#2a4a8a"), sx * 11 - 1.4, 3.02, 1.2, 0.3);
  }
  const globe = new THREE.Mesh(new THREE.SphereGeometry(1.1, 18, 12), M("#c8b07a", 0.6)); globe.position.set(14, 4.2, 6); scene.add(globe); cyl(scene, 0.15, 0.5, 3.1, M("#5a3420"), 14, 0, 6);
  const runner = new THREE.Mesh(new THREE.PlaneGeometry(6, 60), texM(canvas(64, 256, (g) => { g.fillStyle = "#7a1a22"; g.fillRect(0, 0, 64, 256); g.fillStyle = "#c8a03a"; g.fillRect(4, 0, 4, 256); g.fillRect(56, 0, 4, 256); }), 0.95));
  runner.rotation.x = -Math.PI / 2; runner.position.set(0, 0.03, -D + 30); runner.receiveShadow = true; scene.add(runner);
  if (night) { const l = new THREE.PointLight("#ffc88a", 40, 40, 1.4); l.position.set(0, 17, -6); scene.add(l); }
};

export const buildForestPath = (scene: THREE.Scene, p: ModernParams) => {
  const s = p.seed ?? 13, r = makeRng(s);
  outdoorGround(scene, ground(p.floor ?? "#4a8a3a", "#3a6a2a", s, true));
  const path = new THREE.Mesh(new THREE.PlaneGeometry(7, 140), texM(ground("#9a7a52", "#7a5a3a", s + 1), 0.95)); (path.material as THREE.MeshStandardMaterial).map!.repeat.set(1, 18);
  path.rotation.x = -Math.PI / 2; path.position.set(0, 0.03, -40); path.receiveShadow = true; scene.add(path);
  // trees in layers on both sides, thicker farther back; never inside the path
  for (let i = 0; i < 70; i++) {
    const side = i % 2 ? 1 : -1, z = 12 - r() * 110, x = side * (7 + r() * 30) + (z < -50 ? (r() - 0.5) * 10 : 0);
    if (Math.abs(x) < 6.5) continue;
    tree(scene, x, z, 0.9 + r() * 0.7, r, ["#3a8a3a", "#2e7a34", "#4a9a3a", "#3a7a2a"][i % 4]);
  }
  for (let i = 0; i < 26; i++) { const side = i % 2 ? 1 : -1; bush(scene, side * (4.5 + r() * 10), 6 - r() * 60, 0.7 + r() * 0.6); }
  // rocks, a fallen log, mushrooms, flowers along the path edges
  for (let i = 0; i < 14; i++) { const side = i % 2 ? 1 : -1; const rk = new THREE.Mesh(new THREE.DodecahedronGeometry(0.5 + r() * 0.8, 0), M("#8a8a86", 0.9)); rk.position.set(side * (4.2 + r() * 6), 0.3, 4 - r() * 50); rk.scale.y = 0.6; rk.castShadow = true; scene.add(rk); }
  const log = new THREE.Mesh(new THREE.CylinderGeometry(0.9, 0.9, 7, 10), M("#6a4a2e", 0.9)); log.rotation.set(0, 0.4, Math.PI / 2); log.position.set(-9, 0.9, -8); log.castShadow = true; scene.add(log);
  for (let i = 0; i < 10; i++) { const x = (i % 2 ? 1 : -1) * (4.2 + r() * 3), z = 2 - r() * 30; cyl(scene, 0.12, 0.15, 0.5, M("#f2efe4"), x, 0, z, 6); const cap = new THREE.Mesh(new THREE.SphereGeometry(0.38, 10, 6, 0, Math.PI * 2, 0, Math.PI / 2), M("#d8302a", 0.6)); cap.position.set(x, 0.5, z); scene.add(cap); }
  const fc = ["#f2e04a", "#f2f2f2", "#e86aa0", "#8a6ae8"];
  for (let i = 0; i < 60; i++) { const x = (i % 2 ? 1 : -1) * (3.9 + r() * 5), z = 8 - r() * 60; const fl = new THREE.Mesh(new THREE.IcosahedronGeometry(0.16, 0), M(fc[i % 4], 0.6)); fl.position.set(x, 0.35, z); scene.add(fl); cyl(scene, 0.03, 0.03, 0.35, M("#2a6a2a"), x, 0, z, 4); }
  // a wooden signpost at the side of the path
  const sp = group(scene, 5.2, -6, -0.3); box(sp, 0.4, 4.6, 0.4, M("#7a5a3a"), 0, 0, 0); box(sp, 3, 0.9, 0.2, M("#9a7a52"), 1.0, 3.4, 0.25, 0); box(sp, 2.6, 0.8, 0.2, M("#9a7a52"), -0.8, 2.3, 0.25);
};

export const buildBeach = (scene: THREE.Scene, p: ModernParams) => {
  const s = p.seed ?? 17, r = makeRng(s);
  outdoorGround(scene, ground(p.floor ?? "#ecd6a2", "#d8be86", s));
  // the sea: a band of water from z -22 back, with wave stripes and a foam line
  const sea = canvas(256, 256, (g) => { const gd = g.createLinearGradient(0, 0, 0, 256); gd.addColorStop(0, "#2a6ab8"); gd.addColorStop(1, "#3ab0c8"); g.fillStyle = gd; g.fillRect(0, 0, 256, 256); g.strokeStyle = "rgba(255,255,255,0.35)"; g.lineWidth = 3; for (let y = 10; y < 256; y += 22) { g.beginPath(); for (let x = 0; x <= 256; x += 8) g.lineTo(x, y + Math.sin(x / 20 + y) * 3); g.stroke(); } }, [8, 2]);
  const water = new THREE.Mesh(new THREE.PlaneGeometry(400, 200), new THREE.MeshStandardMaterial({ map: sea, roughness: 0.15, metalness: 0.1 })); water.rotation.x = -Math.PI / 2; water.position.set(0, 0.05, -122); scene.add(water);
  const wet = new THREE.Mesh(new THREE.PlaneGeometry(400, 5), M("#c8ac78", 0.4)); wet.rotation.x = -Math.PI / 2; wet.position.set(0, 0.04, -20); scene.add(wet);
  for (let k = 0; k < 3; k++) { const foam = new THREE.Mesh(new THREE.PlaneGeometry(400, 0.6), M("#f8f8f2", 0.6)); foam.rotation.x = -Math.PI / 2; foam.position.set(0, 0.07, -22.3 - k * 3.2); scene.add(foam); }
  // palms at the sides, a striped parasol with towels, a sandcastle, a beach ball, a lifeguard tower, rocks, shells
  const palm = (x: number, z: number, sc: number) => { const g = group(scene, x, z, r() * 6); g.scale.setScalar(sc); const tm = M("#8a6a42", 0.9); for (let k = 0; k < 8; k++) box(g, 1.0 - k * 0.04, 1.3, 1.0 - k * 0.04, tm, k * 0.22, k * 1.25, 0, k * 0.2);
    const lm = M("#3a9a3a", 0.8); for (let i = 0; i < 7; i++) { const a = (i / 7) * Math.PI * 2, f = new THREE.Mesh(BOX(0.9, 0.2, 5), lm); f.position.set(1.76 + Math.cos(a) * 2.2, 10.2, Math.sin(a) * 2.2); f.rotation.set(0, -a + Math.PI / 2, 0.35); f.rotateX(0.4); f.castShadow = true; g.add(f); }
    for (let i = 0; i < 3; i++) { const c = new THREE.Mesh(new THREE.SphereGeometry(0.4, 8, 6), M("#6a4a22")); c.position.set(1.76 + (i - 1) * 0.5, 9.6, 0.3); g.add(c); } };
  for (const [x, z, sc] of [[-14, -6, 1.1], [-19, -12, 0.9], [15, -4, 1.0], [21, -14, 1.2], [-26, 2, 1.0], [26, 4, 0.9]]) palm(x, z, sc);
  const para = group(scene, -9, -1); cyl(para, 0.1, 0.1, 7, M("#f2f2ee"), 0, 0, 0);
  const canopy = new THREE.Mesh(new THREE.ConeGeometry(4.2, 1.6, 12, 1, true), new THREE.MeshStandardMaterial({ map: canvas(256, 32, (g) => { for (let i = 0; i < 12; i++) { g.fillStyle = i % 2 ? "#f2f2ee" : "#e84a4a"; g.fillRect(i * 21.3, 0, 21.3, 32); } }), side: THREE.DoubleSide, roughness: 0.8 }));
  canopy.position.y = 7.4; canopy.castShadow = true; para.add(canopy);
  for (const [x, z, c] of [[-10.5, 1.5, "#3a8ae8"], [-7, 2, "#e8c84a"]] as const) { const t = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 5.2), texM(canvas(32, 64, (g) => { g.fillStyle = c; g.fillRect(0, 0, 32, 64); g.fillStyle = "#fff"; for (let y = 6; y < 64; y += 14) g.fillRect(0, y, 32, 4); }))); t.rotation.x = -Math.PI / 2; t.position.set(x, 0.06, z); scene.add(t); }
  const castle = group(scene, 9, -9); const sm = M("#d8be86", 0.95); box(castle, 3.4, 1.6, 3.4, sm, 0, 0, 0); for (const [a, b] of [[-1.5, -1.5], [1.5, -1.5], [-1.5, 1.5], [1.5, 1.5]]) { cyl(castle, 0.6, 0.7, 2.4, sm, a, 0, b, 8); const c = new THREE.Mesh(new THREE.ConeGeometry(0.7, 0.9, 8), sm); c.position.set(a, 2.85, b); castle.add(c); }
  box(castle, 0.05, 0.9, 0.6, M("#e84a4a"), 0, 1.6, 0); cyl(castle, 0.03, 0.03, 1.2, M("#f2f2ee"), 0, 1.6, -0.3, 4);
  const ball = new THREE.Mesh(new THREE.SphereGeometry(0.9, 16, 12), new THREE.MeshStandardMaterial({ map: canvas(128, 64, (g) => { const c = ["#e84a4a", "#f2f2ee", "#3a8ae8", "#f2f2ee", "#e8c84a", "#f2f2ee"]; c.forEach((col, i) => { g.fillStyle = col; g.fillRect(i * 21.3, 0, 21.3, 64); }); }), roughness: 0.4 })); ball.position.set(7, 0.9, 3); ball.castShadow = true; scene.add(ball);
  const tower = group(scene, 18, -12, -0.4), wm = M("#f2f2ee", 0.7); for (const [a, b] of [[-1.6, -1.6], [1.6, -1.6], [-1.6, 1.6], [1.6, 1.6]]) box(tower, 0.35, 6, 0.35, wm, a, 0, b);
  box(tower, 4, 0.3, 4, wm, 0, 6, 0); box(tower, 4, 2, 0.2, M("#e84a4a"), 0, 6.3, 1.9); box(tower, 4.6, 0.3, 4.6, M("#e84a4a"), 0, 9.6, 0); for (const [a, b] of [[-2, -2], [2, -2], [-2, 2], [2, 2]]) box(tower, 0.2, 3.3, 0.2, wm, a, 6.3, b);
  for (let i = 0; i < 8; i++) { const rk = new THREE.Mesh(new THREE.DodecahedronGeometry(0.6 + r() * 1.2, 0), M("#6a6a6a", 0.8)); rk.position.set(-22 + r() * 8, 0.3, -18 + r() * 4); rk.scale.y = 0.6; rk.castShadow = true; scene.add(rk); }
  for (let i = 0; i < 16; i++) { const sh = new THREE.Mesh(new THREE.SphereGeometry(0.16, 6, 4, 0, Math.PI * 2, 0, Math.PI / 2), M(["#f2d8c8", "#f2b8a8", "#f2f2ee"][i % 3])); sh.position.set((r() - 0.5) * 30, 0.02, -4 - r() * 14); sh.scale.set(1, 0.6, 1.3); scene.add(sh); }
};

export const buildCityStreet = (scene: THREE.Scene, p: ModernParams) => {
  const night = !!p.night, s = p.seed ?? 19, r = makeRng(s);
  // near sidewalk (actors), the road behind them, a far sidewalk and a row of shops
  const walk = texM(tiles("#b8b4ac", "#aca8a0", 8), 0.85); (walk.map as THREE.Texture).repeat.set(40, 4);
  const near = new THREE.Mesh(new THREE.PlaneGeometry(240, 30), walk); near.rotation.x = -Math.PI / 2; near.position.set(0, 0, 11); near.receiveShadow = true; scene.add(near);
  const asphalt = ground("#3a3a40", "#2e2e34", s); asphalt.repeat.set(40, 2);
  const road = new THREE.Mesh(new THREE.PlaneGeometry(240, 14), texM(asphalt, 0.9)); road.rotation.x = -Math.PI / 2; road.position.set(0, -0.3, -11); road.receiveShadow = true; scene.add(road);
  box(scene, 240, 0.3, 0.6, M("#9a968e"), 0, -0.3, -3.7); box(scene, 240, 0.3, 0.6, M("#9a968e"), 0, -0.3, -18.3);          // kerbs
  for (let x = -110; x < 110; x += 8) box(scene, 4, 0.02, 0.4, M("#f2e8a0", 0.6), x, -0.3, -11);                                  // centre dashes
  for (let k = -3; k <= 3; k++) box(scene, 1.2, 0.02, 12, M("#f2f2ee", 0.6), -14 + k * 2.2, -0.29, -11);                          // crosswalk
  const far = new THREE.Mesh(new THREE.PlaneGeometry(240, 10), walk); far.rotation.x = -Math.PI / 2; far.position.set(0, 0, -23.5); scene.add(far);
  // shops: brick or painted fronts, big windows (lit at night), awnings, signs, doors
  const SHOPS = [["#c8643a", "BAKERY", "#e8c84a"], ["#3a6a8a", "BOOKS", "#f2f2ee"], ["#6a3a5a", "CAFE", "#f2b8c8"], ["#4a7a4a", "TOYS", "#f2e04a"], ["#8a3a2a", "PIZZA", "#f2f2ee"], ["#2a4a6a", "MUSIC", "#8ae8f2"], ["#a87a4a", "FLOWERS", "#f2a8c8"]];
  let x0 = -63;
  SHOPS.forEach(([c, name, sc], i) => {
    const w = 16 + (i % 3) * 2, h = 16 + (i % 2) * 6, g = group(scene, x0 + w / 2, -30);
    x0 += w + 0.5;
    box(g, w, h, 8, i % 2 ? texM(brick(c, "#4a3a32", s + i), 0.9) : M(c, 0.85), 0, 0, -4);
    box(g, w + 0.4, 0.8, 8.4, M(shade(c, 0.7), 0.7), 0, h, -4);                                                                 // cornice
    const win = new THREE.Mesh(new THREE.PlaneGeometry(w * 0.55, 5.6), night ? glow("#ffd890", 0.55) : new THREE.MeshStandardMaterial({ color: "#9ac0d8", roughness: 0.05, metalness: 0.4 }));
    win.position.set(-w * 0.15, 4.4, 0.03); g.add(win);
    box(g, w * 0.55 + 0.4, 0.3, 0.3, M("#2a2a2e"), -w * 0.15, 1.4, 0.1); box(g, 0.25, 5.6, 0.25, M("#2a2a2e"), -w * 0.15, 1.6, 0.1);
    box(g, 3, 7, 0.3, M(shade(c, 0.55), 0.6), w * 0.32, 0, 0.1); cyl(g, 0.15, 0.15, 0.3, M("#c8b070", 0.3, 0.7), w * 0.32 + 1, 3.4, 0.3);   // door
    // awning: a striped slope
    const aw = new THREE.Mesh(BOX(w * 0.62, 0.2, 3), new THREE.MeshStandardMaterial({ map: canvas(128, 16, (gg) => { for (let k = 0; k < 8; k++) { gg.fillStyle = k % 2 ? "#f2f2ee" : sc; gg.fillRect(k * 16, 0, 16, 16); } }), roughness: 0.8 }));
    aw.position.set(-w * 0.15, 8.0, 1.3); aw.rotation.x = 0.4; aw.castShadow = true; g.add(aw);
    const sign = canvas(256, 64, (gg) => { gg.fillStyle = night ? "#1a1a1e" : "#f2efe8"; gg.fillRect(0, 0, 256, 64); gg.fillStyle = sc === "#f2f2ee" ? "#2a2a2e" : sc; if (night) gg.fillStyle = sc; gg.font = "bold 40px sans-serif"; gg.textAlign = "center"; gg.fillText(name, 128, 46); });
    const sm = new THREE.Mesh(new THREE.PlaneGeometry(w * 0.6, 2.2), night ? new THREE.MeshStandardMaterial({ map: sign, emissive: new THREE.Color("#fff"), emissiveMap: sign, emissiveIntensity: 1.3 }) : texM(sign, 0.6));
    sm.position.set(0, 10.6, 0.05); g.add(sm);
    for (let k = 0; k < 3; k++) { const uw = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 3), night && r() < 0.6 ? glow("#ffe0a0", 0.6) : M("#4a5a6a", 0.2, 0.3)); uw.position.set(-w * 0.3 + k * w * 0.3, h - 4.4, 0.03); g.add(uw); }
    if (night) { const l = new THREE.PointLight("#ffd090", 14, 18, 1.6); l.position.set(-w * 0.15, 4, 3); g.add(l); }
  });
  // street furniture on the near sidewalk: lamps, a bench, a hydrant, a bin, a bus-stop sign, a tree in a planter, traffic light
  for (const x of [-38, -17, 17, 38]) { const lp = group(scene, x, -2.6); cyl(lp, 0.25, 0.3, 11, M("#2a2a30", 0.4, 0.5), 0, 0, 0); box(lp, 0.3, 0.3, 2.6, M("#2a2a30", 0.4, 0.5), 0, 10.8, 1.1);
    box(lp, 1.0, 0.5, 1.2, night ? glow("#fff0c8", 2) : M("#e8e8e0", 0.4), 0, 10.4, 2.2); if (night) { const l = new THREE.PointLight("#ffe0b0", 40, 26, 1.5); l.position.set(x, 9.8, -0.4); scene.add(l); } }
  const bench = group(scene, -12, -1.8); const bw = M("#8a5a3a", 0.7), bi = M("#2a2a30", 0.4, 0.5);
  for (const sx of [-1, 1]) box(bench, 0.3, 1.8, 1.6, bi, sx * 2.6, 0, 0); for (let k = 0; k < 3; k++) box(bench, 5.8, 0.18, 0.45, bw, 0, 1.8, -0.55 + k * 0.55); for (let k = 0; k < 2; k++) box(bench, 5.8, 0.4, 0.18, bw, 0, 2.6 + k * 0.6, -0.8);
  const hy = group(scene, 9, -2.4); cyl(hy, 0.45, 0.5, 1.6, M("#d8302a", 0.5), 0, 0, 0); const hc = new THREE.Mesh(new THREE.SphereGeometry(0.45, 10, 6, 0, Math.PI * 2, 0, Math.PI / 2), M("#d8302a", 0.5)); hc.position.y = 1.6; hy.add(hc); for (const sx of [-1, 1]) { const n = cyl(hy, 0.18, 0.18, 0.5, M("#d8302a", 0.5), sx * 0.55, 0.9, 0); n.rotation.z = Math.PI / 2; }
  const bin = group(scene, 14, -2.2); cyl(bin, 0.8, 0.7, 2.4, M("#3a6a4a", 0.6, 0.2), 0, 0, 0); cyl(bin, 0.85, 0.85, 0.2, M("#2a4a3a", 0.6, 0.2), 0, 2.4, 0);
  const tl = group(scene, -26, -2.6); cyl(tl, 0.2, 0.2, 8, M("#2a2a30", 0.4, 0.5), 0, 0, 0); box(tl, 1.1, 3, 0.9, M("#1a1a1e", 0.5), 0, 8, 0);
  ["#e83a2a", "#e8b82a", "#3ae86a"].forEach((c, k) => { const l = new THREE.Mesh(new THREE.CircleGeometry(0.35, 14), k === (night ? 0 : 2) ? glow(c, 2.2) : M(shade(c, 0.35), 0.4)); l.position.set(0, 10.4 - k * 0.95, 0.46); tl.add(l); });
  const pl = group(scene, 28, -2.4); box(pl, 3, 1.4, 3, M("#8a8a86", 0.8), 0, 0, 0); tree(pl, 0, 0, 0.55, r);
  // a parked blocky car on the road
  const car = group(scene, 34, -7.5), cc = M("#3a7ac8", 0.35, 0.3);
  box(car, 9, 2, 4, cc, 0, 0.7, 0); box(car, 5, 2, 3.8, cc, -0.5, 2.7, 0); for (const sx of [-1, 1]) { const g2 = new THREE.Mesh(new THREE.PlaneGeometry(4.6, 1.6), M("#9ac0d8", 0.05, 0.5)); g2.position.set(-0.5, 3.6, sx * 1.92); g2.rotation.y = sx < 0 ? Math.PI : 0; car.add(g2); }
  for (const a of [-3, 3]) for (const b of [-2, 2]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(0.9, 0.9, 0.6, 14), M("#1a1a1e", 0.8)); w.rotation.x = Math.PI / 2; w.position.set(a, 0.6, b); w.castShadow = true; car.add(w); }
  car.position.y = -0.3;
  if (p.market) nightMarket(scene, night, r);
};

// market stalls and string lights along the far sidewalk and the near kerb (cityStreet "market": true; added 2026-12-03, video 5)
const nightMarket = (scene: THREE.Scene, night: boolean, r: Rng) => {
  const TOPS = ["#e84a4a", "#3a8ae8", "#f2c83a", "#4ab86a", "#e87ab8", "#f2843a"];
  const goods = ["#f2d04a", "#e84a3a", "#7ad84a", "#f2f2ee", "#8a5ae8", "#f29a3a"];
  const stall = (x: number, z: number, i: number) => {
    const g = group(scene, x, z); const top = TOPS[i % TOPS.length], wood = M("#8a5a3a", 0.8);
    box(g, 7, 2.4, 3, wood, 0, 0, 0); box(g, 7.2, 0.2, 3.2, M("#6a4228", 0.8), 0, 2.4, 0);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) box(g, 0.25, 6.2, 0.25, wood, sx * 3.4, 0, sz * 1.4);
    const aw = new THREE.Mesh(BOX(7.8, 0.25, 4.2), new THREE.MeshStandardMaterial({ map: canvas(128, 16, (gg) => { for (let k = 0; k < 8; k++) { gg.fillStyle = k % 2 ? "#f2f2ee" : top; gg.fillRect(k * 16, 0, 16, 16); } }), roughness: 0.8 }));
    aw.position.set(0, 6.6, 0.3); aw.rotation.x = 0.25; aw.castShadow = true; g.add(aw);
    for (let k = 0; k < 9; k++) { const c = goods[(k + i) % goods.length]; const o = new THREE.Mesh(k % 3 ? BOX(0.6, 0.5, 0.6) : new THREE.SphereGeometry(0.35, 8, 6), M(c, 0.6)); o.position.set(-2.8 + (k % 5) * 1.3 + r() * 0.2, 2.85 + Math.floor(k / 5) * 0.4, -0.6 + (k % 2) * 0.9); o.castShadow = true; g.add(o); }
    // a hanging lamp under the awning
    const lb = new THREE.Mesh(new THREE.SphereGeometry(0.35, 10, 8), night ? glow("#ffd890", 2.2) : M("#f2e8c8", 0.4)); lb.position.set(0, 5.6, 0.6); g.add(lb);
    if (night) { const l = new THREE.PointLight("#ffc880", 16, 14, 1.6); l.position.set(0, 5.2, 1.6); g.add(l); }
  };
  [-40, -31, -22, -13, 13, 22, 31, 40].forEach((x, i) => stall(x, -21.5, i));
  // strings of bulbs swinging across the road between poles
  const bulbM = glow("#ffd890", night ? 2.4 : 0.4), bulbC = ["#ffd890", "#ff9a6a", "#fff0c8", "#9ad8ff"];
  // poles on both sidewalks; bulbs sag between neighbouring poles along the street and zigzag across it
  const poles: [number, number][] = []; for (const x of [-48, -32, -16, 0, 16, 32, 48]) { poles.push([x, -20]); poles.push([x + 8, -2]); }
  for (const [x, z] of poles) cyl(scene, 0.15, 0.15, 12, M("#2a2a30", 0.4, 0.5), x, z === -2 ? 0 : -0.3, z, 6);
  const run = (a: [number, number], b: [number, number], n: number, sag: number, off: number) => { for (let k = 1; k < n; k++) { const u = k / n, y = 11.6 - Math.sin(u * Math.PI) * sag;
    const bb = new THREE.Mesh(new THREE.SphereGeometry(0.22, 8, 6), night ? glow(bulbC[(k + off) % 4], 2.4) : bulbM); bb.position.set(a[0] + (b[0] - a[0]) * u, y, a[1] + (b[1] - a[1]) * u); scene.add(bb); } };
  for (let i = 0; i + 2 < poles.length; i += 2) { run(poles[i], poles[i + 2], 14, 1.8, i); run(poles[i + 1], poles[i + 3] ?? poles[i + 1], 14, 1.8, i + 1); run(poles[i + 1], poles[i + 2], 16, 2.4, i + 2); }
};

// A long road bridge over a river at the edge of town (added 2026-12-03, video 5). The deck runs along X; actors and cars
// use the deck around the origin (z -12..7, y 0). Near rail at z 9 (low, so the camera can look over it), far rail at
// z -15, suspension towers at x -48 and 48, lamp posts on both rails, the river 30 below and a city skyline across it.
export const buildBridge = (scene: THREE.Scene, p: ModernParams) => {
  const night = !!p.night, s = p.seed ?? 29, r = makeRng(s);
  const asphalt = ground("#3a3a40", "#2e2e34", s); asphalt.repeat.set(30, 3);
  const deck = new THREE.Mesh(new THREE.PlaneGeometry(260, 20), texM(asphalt, 0.9)); deck.rotation.x = -Math.PI / 2; deck.position.set(0, 0, -3); deck.receiveShadow = true; scene.add(deck);
  for (let x = -126; x < 126; x += 8) box(scene, 4, 0.02, 0.4, M("#f2e8a0", 0.6), x, 0.01, -3);                                 // centre dashes
  for (const z of [-12.6, 6.6]) box(scene, 260, 0.02, 0.3, M("#f2f2ee", 0.6), 0, 0.01, z);                                         // edge lines
  const walk = texM(tiles("#a8a49c", "#9c988e", 8), 0.85); (walk.map as THREE.Texture).repeat.set(60, 1);
  for (const [z, w] of [[8.2, 2.6], [-14.2, 2.6]] as const) { box(scene, 260, 0.35, w, walk, 0, 0, z); }                          // sidewalks
  // the deck's side beams (seen from below/aside) and the steel rails
  const steel = M(p.accent ?? "#4a6a8a", 0.45, 0.5), dark = M("#2a2e36", 0.6, 0.3);
  for (const z of [9.6, -15.6]) { box(scene, 260, 2.6, 0.8, dark, 0, -2.6, z);
    box(scene, 260, 0.25, 0.25, steel, 0, 2.4, z); box(scene, 260, 0.2, 0.2, steel, 0, 1.3, z);
    for (let x = -128; x <= 128; x += 2.5) box(scene, 0.2, 2.4, 0.2, steel, x, 0.35, z); }
  // suspension towers with cross beams, and cables swooping between them and down to the deck
  for (const tx of [-48, 48]) { for (const z of [10.6, -16.6]) box(scene, 2.2, 46, 2.2, steel, tx, -4, z);
    for (const y of [16, 34]) box(scene, 2, 1.6, 27.2, steel, tx, y, -3);
    for (let k = 0; k < 4; k++) { const l = new THREE.Mesh(new THREE.SphereGeometry(0.35, 8, 6), night ? glow("#ff4a3a", 2.5) : M("#d83a2a", 0.4)); l.position.set(tx, 42.4, 10.6 - k * 9); scene.add(l); } }
  const cableM = M("#5a6a7a", 0.4, 0.6);
  const cab = (a: THREE.Vector3, b: THREE.Vector3, rr = 0.18) => { const d = b.clone().sub(a), L = d.length(); const o = new THREE.Mesh(new THREE.CylinderGeometry(rr, rr, L, 6), cableM); o.position.copy(a).add(b).multiplyScalar(0.5); o.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); scene.add(o); };
  for (const z of [10.6, -16.6]) {
    const curve = (x: number) => 15 + 27 * ((x / 48) ** 2);
    for (let x = -48; x < 48; x += 4) cab(new THREE.Vector3(x, curve(x), z), new THREE.Vector3(x + 4, curve(x + 4), z), 0.3);
    for (let x = -44; x <= 44; x += 4) cab(new THREE.Vector3(x, 2.4, z), new THREE.Vector3(x, curve(x), z), 0.06);
    for (const sx of [-1, 1]) cab(new THREE.Vector3(sx * 48, 42, z), new THREE.Vector3(sx * 110, 2.4, z), 0.3);
  }
  // lamp posts on both rails; warm pools of light at night
  // near-rail posts skip the middle of the deck, so nothing stands between the camera and the action
  for (let x = -66; x <= 66; x += 16.5) for (const [z, dz] of [[8.9, -1], [-15, 1]] as const) {
    if (z > 0 && Math.abs(x) < 20) { if (night) { const l = new THREE.PointLight("#ffcf90", 40, 26, 1.5); l.position.set(x, 9, z - 1.9); scene.add(l); } continue; }
    const lp = group(scene, x, z); cyl(lp, 0.22, 0.28, 10, M("#2a2a30", 0.4, 0.5), 0, 0, 0); box(lp, 0.25, 0.25, 2.2, M("#2a2a30", 0.4, 0.5), 0, 9.8, dz * 0.9);
    box(lp, 0.9, 0.45, 1.1, night ? glow("#ffe0a8", 2.2) : M("#e8e8e0", 0.4), 0, 9.4, dz * 1.9);
    if (night && Math.abs(x) < 40) { const l = new THREE.PointLight("#ffcf90", 46, 26, 1.5); l.position.set(x, 9, z + dz * 1.9); scene.add(l); } }
  // the river far below, with streaks of reflected light, and the far shore's skyline
  const water = new THREE.Mesh(new THREE.PlaneGeometry(800, 600), new THREE.MeshStandardMaterial({ color: night ? "#0e1e36" : "#3a6a8a", roughness: 0.15, metalness: 0.3 }));
  water.rotation.x = -Math.PI / 2; water.position.set(0, -30, -200); scene.add(water);
  for (let i = 0; i < 90; i++) { const st = new THREE.Mesh(new THREE.PlaneGeometry(1.5 + r() * 5, 0.25), night ? glow(["#ffd890", "#ff9a6a", "#9ad8ff"][i % 3], 0.8) : M("#a8c8e0", 0.2)); st.rotation.x = -Math.PI / 2; st.position.set((r() - 0.5) * 260, -29.9, -30 - r() * 120); scene.add(st); }
  const SKY = ["#2a3a5a", "#3a3a4a", "#4a3a3a", "#2a4a4a", "#3a2e4a"];
  for (let i = 0; i < 34; i++) {
    const w = 8 + r() * 10, h = 22 + r() * 50, x = -180 + i * 11 + r() * 3, z = -170 - r() * 30;
    const tw = canvas(64, 128, (g) => { g.fillStyle = night ? SKY[i % 5] : ["#a8b4c4", "#c4b8a8", "#b4c4c0"][i % 3]; g.fillRect(0, 0, 64, 128); for (let yy = 4; yy < 124; yy += 8) for (let xx = 4; xx < 60; xx += 10) { g.fillStyle = night ? (r() < 0.45 ? ["#ffd890", "#fff0c8", "#ffb870"][Math.floor(r() * 3)] : "#1a2030") : "#6a8aa8"; g.fillRect(xx, yy, 6, 5); } });
    box(scene, w, h, 8, new THREE.MeshStandardMaterial({ map: tw, emissive: new THREE.Color(night ? "#ffffff" : "#000000"), emissiveMap: tw, emissiveIntensity: night ? 0.55 : 0, roughness: 0.8 }), x, -30, z);
  }
  // a big moon or sun behind the skyline
  const disc = new THREE.Mesh(new THREE.CircleGeometry(9, 32), glow(night ? "#f6eed0" : "#fff6d8", night ? 1.4 : 1.0)); disc.position.set(60, 60, -260); scene.add(disc);
};

export const buildPark = (scene: THREE.Scene, p: ModernParams) => {
  const night = !!p.night, s = p.seed ?? 23, r = makeRng(s);
  outdoorGround(scene, ground(p.floor ?? "#5a9a3a", "#4a8a32", s, true));
  const path = texM(tiles("#c8b89a", "#bcac8e", 6), 0.9); (path.map as THREE.Texture).repeat.set(2, 24);
  const pm = new THREE.Mesh(new THREE.PlaneGeometry(8, 120), path); pm.rotation.x = -Math.PI / 2; pm.position.set(0, 0.03, -40); pm.receiveShadow = true; scene.add(pm);
  // playground behind on the left: a slide, a swing set, a sandbox
  const pg = group(scene, -13, -16);
  const sl = group(pg, -3, 0, 0.3); const red = M("#e84a3a", 0.5), blue = M("#3a7ae8", 0.5), yel = M("#f2c83a", 0.5);
  for (const [a, b] of [[-1.2, -1.2], [1.2, -1.2], [-1.2, 1.2], [1.2, 1.2]]) box(sl, 0.3, 6, 0.3, blue, a, 0, b);
  box(sl, 2.8, 0.3, 2.8, yel, 0, 5.4, 0); box(sl, 2.8, 2, 0.15, red, 0, 5.7, -1.4);
  const ramp = new THREE.Mesh(BOX(2, 0.25, 7.8), red); ramp.position.set(0, 2.9, 5); ramp.rotation.x = 0.78; ramp.castShadow = true; sl.add(ramp);
  for (let k = 0; k < 6; k++) box(sl, 2.2, 0.2, 0.3, yel, 0, 0.9 * k, -2.4 - k * 0.0);
  const sw = group(pg, 4, 1, -0.2), sm = M("#2a5a8a", 0.4, 0.4); // x 4 = world -9: at 9 it stood across the path (zaiyh, pig-pet storyboard)
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const leg = new THREE.Mesh(BOX(0.3, 8.4, 0.3), sm); leg.position.set(sx * 4.2, 4, sz * 1.2); leg.rotation.x = -sz * 0.28; leg.castShadow = true; sw.add(leg); }
  box(sw, 8.8, 0.35, 0.35, sm, 0, 8, 0);
  for (const x of [-2, 2]) { for (const dx of [-0.6, 0.6]) box(sw, 0.05, 6.2, 0.05, M("#9a9a9a", 0.4, 0.6), x + dx, 1.8, 0); box(sw, 1.6, 0.2, 0.7, x < 0 ? red : yel, x, 1.6, 0); }
  const sb = group(pg, 2, 5); box(sb, 6, 0.6, 5, M("#8a5a3a", 0.8), 0, 0, 0); const sand = new THREE.Mesh(new THREE.PlaneGeometry(5.2, 4.2), M("#e8d09a", 0.95)); sand.rotation.x = -Math.PI / 2; sand.position.y = 0.5; sb.add(sand);
  const bucket = cyl(sb, 0.35, 0.28, 0.6, M("#e84a4a", 0.5), 1, 0.5, 0.5, 10); void bucket;
  // benches along the path, lamp posts, trees, flower beds, a fence and a pond on the right
  const bench = (x: number, z: number, ry: number) => { const b = group(scene, x, z, ry), bw = M("#7a5a3a", 0.7), bi = M("#2a2a30", 0.4, 0.5); for (const sx of [-1, 1]) box(b, 0.3, 1.8, 1.6, bi, sx * 2.6, 0, 0); for (let k = 0; k < 3; k++) box(b, 5.8, 0.18, 0.45, bw, 0, 1.8, -0.55 + k * 0.55); for (let k = 0; k < 2; k++) box(b, 5.8, 0.4, 0.18, bw, 0, 2.6 + k * 0.6, -0.8); };
  bench(7.5, -3, -Math.PI / 2); bench(-7.5, 6, Math.PI / 2);
  for (const z of [-8, -28]) for (const sx of [-1, 1]) { const lp = group(scene, sx * 5.2, z); cyl(lp, 0.2, 0.25, 9, M("#2a3a2a", 0.4, 0.5), 0, 0, 0); const head = new THREE.Mesh(new THREE.SphereGeometry(0.7, 12, 8), night ? glow("#fff0c8", 2) : M("#f2f2e8", 0.3)); head.position.y = 9.5; lp.add(head); if (night) { const l = new THREE.PointLight("#ffe8c0", 30, 22, 1.5); l.position.set(sx * 5.2, 9, z); scene.add(l); } }
  for (let i = 0; i < 26; i++) { const side = i % 2 ? 1 : -1, x = side * (12 + r() * 30), z = 10 - r() * 80; if (Math.abs(x + 13) < 12 && z < -6 && z > -26) continue; tree(scene, x, z, 0.8 + r() * 0.6, r, ["#4a9a3a", "#3a8a3a", "#5aa83a"][i % 3]); }
  const fc = ["#e84a6a", "#f2d04a", "#f2f2ee", "#8a6ae8"];
  for (const sx of [-1, 1]) { const bed = group(scene, sx * 6.2, -15); box(bed, 2, 0.5, 8, M("#6a4a2e", 0.9), 0, 0, 0); for (let i = 0; i < 18; i++) { const f = new THREE.Mesh(new THREE.IcosahedronGeometry(0.22, 0), M(fc[i % 4], 0.6)); f.position.set((r() - 0.5) * 1.6, 0.75, (r() - 0.5) * 7.4); bed.add(f); } }
  const pond = new THREE.Mesh(new THREE.CircleGeometry(7, 28), new THREE.MeshStandardMaterial({ color: "#3a8ab8", roughness: 0.1, metalness: 0.2 })); pond.rotation.x = -Math.PI / 2; pond.position.set(20, 0.04, -20); pond.scale.set(1.4, 1, 1); scene.add(pond);
  for (let i = 0; i < 18; i++) { const a = (i / 18) * Math.PI * 2, rk = new THREE.Mesh(new THREE.DodecahedronGeometry(0.6, 0), M("#9a9a92", 0.9)); rk.position.set(20 + Math.cos(a) * 9.8, 0.25, -20 + Math.sin(a) * 7); rk.scale.y = 0.5; scene.add(rk); }
  for (const [x, z] of [[17, -19], [22, -22]]) { const d = group(scene, x, z, r() * 6); box(d, 1.2, 0.8, 0.8, M("#f2f2ee", 0.6), 0, 0.05, 0); box(d, 0.5, 0.6, 0.5, M("#f2f2ee", 0.6), 0.5, 0.8, 0); box(d, 0.3, 0.15, 0.25, M("#e8a02a"), 0.85, 1.0, 0); }  // ducks
  fenceRun(scene, -40, 40, -48);
  // Backdrop past the back fence, so low shots looking down the path end in trees and town, not sky.
  for (let x = -40; x <= 40; x += 6) tree(scene, x + (r() - 0.5) * 3, -55 - r() * 5, 1.3 + r() * 0.6, r, ["#4a9a3a", "#3a8a3a", "#5aa83a"][Math.abs(x) % 3]);
  const walls = ["#e8d8b8", "#d89a7a", "#c8d8e8", "#f2e2a8", "#b8c8a0"], roofs = ["#8a4a3a", "#5a5a6a", "#7a3a3a"], win = glow("#ffe8b0", 0.25);
  for (let i = 0, x = -66; x <= 66; i++, x += 12) {
    const h = 13 + (i % 3) * 4, g = group(scene, x, -74 - (i % 2) * 5);
    box(g, 10, h, 8, M(walls[i % walls.length], 0.85), 0, 0, 0);
    const roof = new THREE.Mesh(new THREE.ConeGeometry(7.6, 4.5, 4), M(roofs[i % roofs.length], 0.8)); roof.rotation.y = Math.PI / 4; roof.scale.set(1, 1, 0.8); roof.position.set(0, h + 2.25, 0); g.add(roof);
    for (const wx of [-2.6, 2.6]) for (let wy = 2; wy < h - 1; wy += 3.2) box(g, 1.6, 1.6, 0.1, win, wx, wy, 4.05);
  }
};

/** Grandma's bedroom: same shell as the bedroom (back wall at -14, side walls at +-15), dressed old-fashioned.
 *  The right wall (x 9..15, z -7..2) is kept clear for a wall mirror and the actor standing at it. */
export const buildGrandmaRoom = (scene: THREE.Scene, p: ModernParams) => {
  const night = !!p.night, s = p.seed ?? 29, W = 30, D = 14, H = 15, r = makeRng(s);
  const wallC = p.wall ?? "#d8c8e0", accent = p.accent ?? "#c8a0b8", wood = "#5a3420", woodL = "#7a4a2a";
  const paper = canvas(256, 256, (g) => {                                     // small flower sprigs on the wallpaper
    g.fillStyle = wallC; g.fillRect(0, 0, 256, 256);
    for (let y = 16; y < 256; y += 42) for (let x = (y / 42) % 2 ? 26 : 4; x < 256; x += 44) {
      g.fillStyle = shade(wallC, 0.82); for (let k = 0; k < 5; k++) { const a = (k / 5) * Math.PI * 2; g.beginPath(); g.arc(x + Math.cos(a) * 4, y + Math.sin(a) * 4, 3, 0, Math.PI * 2); g.fill(); }
      g.fillStyle = shade(accent, 0.9); g.beginPath(); g.arc(x, y, 2.5, 0, Math.PI * 2); g.fill();
      g.strokeStyle = "rgba(90,120,80,0.45)"; g.lineWidth = 2; g.beginPath(); g.moveTo(x, y + 6); g.lineTo(x + 6, y + 16); g.stroke();
    }
    speck(g, 256, 256, r, 500, 0.03);
  }, [3, 2]);
  room(scene, W, D, H, texM(planks(p.floor ?? "#8a6a5a", s), 0.7), texM(paper, 0.9), "#f2ead8", night);
  box(scene, W, 4, 0.25, M(shade(accent, 0.75), 0.8), 0, 0, -D + 0.12);                     // wainscot and chair rail
  box(scene, W, 0.25, 0.4, M("#f2ead8", 0.6), 0, 4, -D + 0.2);
  for (const sx of [-1, 1]) { box(scene, 0.25, 4, D + 40, M(shade(accent, 0.75), 0.8), sx * (W / 2 - 0.12), 0, -D / 2 + 20); box(scene, 0.4, 0.25, D + 40, M("#f2ead8", 0.6), sx * (W / 2 - 0.2), 4, -D / 2 + 20); }
  // window with lace curtains, back wall left of centre
  const w = windowUnit(scene, 5, 5.5, night, "#f2ead8", "#f8f4ec"); w.position.set(-2, 5.6, -D + 0.05);
  box(scene, 5.6, 0.12, 0.2, M("#f8f4ec", 0.95), -2, 10.9, -D + 0.4);
  // big wooden bed, back left: tall carved headboard, footboard, patchwork quilt, pillows, a crocheted throw
  const bed = group(scene, -10, -D + 5.4);
  box(bed, 6.6, 1.6, 9.4, M(wood, 0.6), 0, 0.4, 0);
  box(bed, 6.8, 6.4, 0.6, M(wood, 0.6), 0, 0, -4.9); box(bed, 5.6, 1.0, 0.7, M(woodL, 0.6), 0, 6.4, -4.9);
  for (const sx of [-1, 1]) { cyl(bed, 0.35, 0.35, 7.2, M(wood, 0.6), sx * 3.3, 0, -4.9, 10); cyl(bed, 0.32, 0.32, 3.6, M(wood, 0.6), sx * 3.3, 0, 4.7, 10); const k = new THREE.Mesh(new THREE.SphereGeometry(0.45, 12, 8), M(woodL, 0.5)); k.position.set(sx * 3.3, 7.4, -4.9); bed.add(k); }
  box(bed, 6.8, 3.2, 0.5, M(wood, 0.6), 0, 0, 4.7);
  box(bed, 6.2, 1, 9, M("#f6f2ea", 0.9), 0, 2.0, 0);
  const quilt = canvas(192, 192, (g) => { const cols = ["#c86a6a", "#e8c88a", "#8aa8c8", "#a8c88a", "#c8a0b8", "#f2ead8", "#d88a5a"]; for (let i = 0; i < 6; i++) for (let j = 0; j < 6; j++) { g.fillStyle = cols[Math.floor(r() * cols.length)]; g.fillRect(i * 32, j * 32, 32, 32); g.fillStyle = "rgba(255,255,255,0.35)"; g.fillRect(i * 32 + 10, j * 32 + 10, 12, 12); } g.strokeStyle = "rgba(0,0,0,0.25)"; g.setLineDash([4, 3]); for (let i = 0; i <= 6; i++) { g.beginPath(); g.moveTo(i * 32, 0); g.lineTo(i * 32, 192); g.moveTo(0, i * 32); g.lineTo(192, i * 32); g.stroke(); } });
  box(bed, 6.6, 0.5, 6.8, texM(quilt, 0.95), 0, 2.9, 1.2); box(bed, 6.6, 1.6, 0.4, texM(quilt, 0.95), 0, 1.4, 4.5);
  for (const x of [-1.5, 1.5]) box(bed, 2.6, 0.8, 1.6, M("#fbf8f2", 0.95), x, 3.0, -3.4);
  box(bed, 6.7, 0.3, 1.6, M(accent, 0.95), 0, 3.4, 3.4);
  // nightstand with a fringed lamp, a glass of water and her reading glasses' case
  const ns = group(scene, -4.9, -D + 1.6);
  box(ns, 2.4, 2.6, 2.0, M(woodL, 0.6), 0, 0, 0); box(ns, 2.0, 0.08, 0.1, M("#c8a03a", 0.3, 0.7), 0, 1.8, 1.02);
  cyl(ns, 0.35, 0.5, 1.2, M("#e8d8c0", 0.4), -0.3, 2.6, 0, 10); lamp(scene, ns, -0.3, 3.8, 0, night, "#f2c8a8", 20);
  for (let k = 0; k < 14; k++) { const a = (k / 14) * Math.PI * 2; box(ns, 0.08, 0.3, 0.08, M("#c86a6a"), -0.3 + Math.cos(a) * 0.8, 3.55, Math.sin(a) * 0.8); }
  cyl(ns, 0.18, 0.18, 0.5, new THREE.MeshStandardMaterial({ color: "#cfe6f2", roughness: 0.1, transparent: true, opacity: 0.6 }), 0.6, 2.6, 0.3);
  // tall grandfather clock in the back right corner
  const ck = group(scene, 12.6, -D + 1.1);
  box(ck, 2, 9, 1.6, M(wood, 0.5), 0, 0, 0); box(ck, 2.4, 0.6, 1.9, M(woodL, 0.5), 0, 9, 0); box(ck, 1.4, 0.6, 1.2, M(woodL, 0.5), 0, 9.6, 0);
  const face = canvas(64, 64, (g) => { g.fillStyle = "#f6eed8"; g.beginPath(); g.arc(32, 32, 30, 0, Math.PI * 2); g.fill(); g.fillStyle = "#2a1a12"; for (let k = 0; k < 12; k++) { const a = (k / 12) * Math.PI * 2; g.fillRect(32 + Math.cos(a) * 24 - 2, 32 + Math.sin(a) * 24 - 2, 4, 4); } g.strokeStyle = "#2a1a12"; g.lineWidth = 3; g.beginPath(); g.moveTo(32, 32); g.lineTo(32, 14); g.moveTo(32, 32); g.lineTo(44, 38); g.stroke(); });
  const cf = new THREE.Mesh(new THREE.CircleGeometry(0.8, 24), texM(face, 0.5)); cf.position.set(0, 7.6, 0.82); ck.add(cf);
  box(ck, 1.2, 4, 0.1, new THREE.MeshStandardMaterial({ color: "#3a2418", roughness: 0.2 }), 0, 1.6, 0.8);
  cyl(ck, 0.3, 0.3, 0.06, M("#c8a03a", 0.3, 0.8), 0, 2.4, 0.86, 16); box(ck, 0.06, 2.2, 0.06, M("#c8a03a", 0.3, 0.8), 0, 2.6, 0.86);
  // chest of drawers on the back wall with photos in frames, a vase of flowers and a lace runner
  const dr = group(scene, 6.4, -D + 1.3);
  box(dr, 6, 4.2, 2.2, M(woodL, 0.6), 0, 0, 0); box(dr, 6.3, 0.25, 2.4, M(wood, 0.6), 0, 4.2, 0);
  for (const y of [0.6, 1.8, 3.0]) { box(dr, 5.6, 1.0, 0.1, M(shade(woodL, 1.1), 0.6), 0, y, 1.1); for (const sx of [-1, 1]) box(dr, 0.5, 0.18, 0.15, M("#c8a03a", 0.3, 0.7), sx * 1.6, y + 0.42, 1.18); }
  box(dr, 4.4, 0.04, 1.8, M("#fbf8f2", 0.95), 0, 4.45, 0);
  for (const [x, ww, hh] of [[-2.1, 1.0, 1.3], [-0.8, 1.3, 1.0], [2.4, 0.9, 1.2]] as const) { const ph = group(dr, x, -0.2, (r() - 0.5) * 0.4); box(ph, ww + 0.2, hh + 0.2, 0.12, M("#c8a03a", 0.4, 0.6), 0, 4.5, 0); const pic = canvas(48, 64, (g) => { g.fillStyle = ["#d8c8a8", "#c8d8e0", "#e0d0c0"][Math.floor(r() * 3)]; g.fillRect(0, 0, 48, 64); g.fillStyle = "#8a6a4a"; g.beginPath(); g.arc(24, 26, 10, 0, Math.PI * 2); g.fill(); g.fillRect(12, 38, 24, 26); }); const pm = new THREE.Mesh(new THREE.PlaneGeometry(ww, hh), texM(pic)); pm.position.set(0, 4.6 + hh / 2, 0.07); ph.add(pm); }
  cyl(dr, 0.35, 0.5, 1.1, M("#5a8ab8", 0.3), 1.0, 4.45, 0.1, 12);
  for (let k = 0; k < 7; k++) { const fl = new THREE.Mesh(new THREE.SphereGeometry(0.28, 8, 6), M(["#e86a8a", "#f2d84a", "#f8f4ec"][k % 3], 0.7)); fl.position.set(1.0 + (r() - 0.5) * 0.9, 5.9 + r() * 0.6, 0.1 + (r() - 0.5) * 0.6); fl.castShadow = true; dr.add(fl); }
  frame(scene, 6.4, 7.2, -D + 0.1, 4.2, 3, s + 1);                                    // pictures on the walls
  frame(scene, -10, 9.2, -D + 0.1, 2.4, 1.8, s + 2); frame(scene, -6.6, 8.6, -D + 0.1, 1.4, 1.8, s + 3);
  // a wing armchair at the front left, with a side table (teacup, book) and a knitting basket
  const ac = group(scene, -10.5, -1.5, 0.6), cc = M(accent, 0.95), cd = M(shade(accent, 0.8), 0.95);
  box(ac, 3.6, 1.6, 3.2, cc, 0, 0.6, 0); box(ac, 3.6, 4.4, 0.8, cd, 0, 0.6, -1.4); for (const sx of [-1, 1]) { box(ac, 0.7, 2.6, 3.0, cd, sx * 1.8, 0.6, -0.1); box(ac, 0.5, 2.0, 1.4, cd, sx * 1.6, 3.2, -1.0); }
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) box(ac, 0.3, 0.6, 0.3, M(wood), sx * 1.5, 0, sz * 1.3);
  box(ac, 3.0, 0.4, 2.4, M(shade(accent, 1.1), 0.95), 0, 2.2, 0.2);
  const st = group(scene, -6.8, -3.4); cyl(st, 1.1, 1.1, 0.15, M(woodL, 0.6), 0, 2.6, 0, 20); cyl(st, 0.15, 0.25, 2.6, M(wood, 0.6), 0, 0, 0, 10); cyl(st, 0.7, 0.8, 0.12, M(wood, 0.6), 0, 0, 0, 16);
  cyl(st, 0.3, 0.22, 0.35, M("#fbf8f2", 0.4), 0.3, 2.75, 0.2, 12); cyl(st, 0.5, 0.5, 0.05, M("#fbf8f2", 0.4), 0.3, 2.75, 0.2, 16); box(st, 0.9, 0.25, 1.2, M("#6a2a2a", 0.8), -0.4, 2.75, -0.2, 0.3);
  const bk = group(scene, -7.6, 0.6); cyl(bk, 0.9, 0.75, 1.0, M("#b8884a", 0.95), 0, 0, 0, 14);
  for (const [x, z, c] of [[-0.3, 0, "#c84a4a"], [0.35, 0.2, "#4a7ac8"], [0, -0.35, "#e8c84a"]] as const) { const y = new THREE.Mesh(new THREE.SphereGeometry(0.42, 12, 8), M(c, 0.95)); y.position.set(x, 1.2, z); y.castShadow = true; bk.add(y); }
  for (const sx of [-1, 1]) { const n = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 2.2, 6), M("#c8c8d0", 0.3, 0.8)); n.position.set(sx * 0.15, 1.6, 0); n.rotation.z = sx * 0.4; bk.add(n); }
  // a standing lamp with a fringed shade behind the chair
  const fl = group(scene, -13, -5); cyl(fl, 0.6, 0.7, 0.2, M(wood, 0.5), 0, 0, 0); cyl(fl, 0.08, 0.08, 6.6, M("#c8a03a", 0.3, 0.7), 0, 0.2, 0); lamp(scene, fl, 0, 6.6, 0, night, "#f2c8a8", 22);
  for (let k = 0; k < 14; k++) { const a = (k / 14) * Math.PI * 2; box(fl, 0.08, 0.35, 0.08, M("#c86a6a"), Math.cos(a) * 0.8, 6.3, Math.sin(a) * 0.8); }
  // oval braided rug in the middle
  const rug = new THREE.Mesh(new THREE.CircleGeometry(5, 32), texM(canvas(128, 128, (g) => { for (let rr = 64, k = 0; rr > 0; rr -= 6, k++) { g.fillStyle = ["#a84a4a", "#d8b88a", "#6a8a6a", "#c8a0b8"][k % 4]; g.beginPath(); g.arc(64, 64, rr, 0, Math.PI * 2); g.fill(); } }), 0.95));
  rug.rotation.x = -Math.PI / 2; rug.scale.set(1.4, 1, 1); rug.position.set(-1, 0.03, -4); rug.receiveShadow = true; scene.add(rug);
  // a closed front wall at z = FZ (her room has four walls), with the door and a picture on its inner face
  const FZ = 8;
  const fw = box(scene, W, H, 0.6, texM(paper, 0.9), 0, 0, FZ + 0.3); fw.castShadow = false;
  box(scene, W, 4, 0.25, M(shade(accent, 0.75), 0.8), 0, 0, FZ - 0.12); box(scene, W, 0.25, 0.4, M("#f2ead8", 0.6), 0, 4, FZ - 0.2);
  const door = group(scene, -6, FZ - 0.1, Math.PI);
  box(door, 4.2, 8.6, 0.3, M("#f2ead8", 0.6), 0, 0, 0); box(door, 3.4, 8.0, 0.3, M(woodL, 0.6), 0, 0, 0.12);
  for (const y of [1.0, 4.6]) box(door, 2.6, 2.8, 0.1, M(shade(woodL, 1.12), 0.6), 0, y, 0.3);
  const knob = new THREE.Mesh(new THREE.SphereGeometry(0.22, 10, 8), M("#c8a03a", 0.3, 0.8)); knob.position.set(1.2, 4.0, 0.4); door.add(knob);
  frame(scene, 4, 7.4, FZ - 0.1, 3, 2.2, s + 5, Math.PI);
  if (night) { const l = new THREE.PointLight("#ffd0a0", 30, 30, 1.5); l.position.set(-4, 8, -6); scene.add(l); }
};

// ---------------------------------------------------------------- liars-blue sets (2026-12-08)
/** a wingback armchair (front +Z), seat top at 2.0 like `chair`, so the sit clips land on it */
const armchair = (p: THREE.Object3D, x: number, z: number, ry: number, c: string) => {
  const g = group(p, x, z, ry), m = M(c, 0.95), d = M(shade(c, 0.85), 0.95), leg = M("#3a2418", 0.5);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) box(g, 0.25, 0.6, 0.25, leg, sx * 1.1, 0, sz * 1.0);
  box(g, 2.6, 1.0, 2.4, m, 0, 0.6, 0); box(g, 2.0, 0.4, 2.0, M(shade(c, 1.1), 0.95), 0, 1.6, 0.15); // seat cushion top at 2.0
  box(g, 2.6, 3.6, 0.6, d, 0, 1.6, -1.0);                                                          // tall back
  for (const sx of [-1, 1]) { box(g, 0.45, 1.2, 2.4, d, sx * 1.3, 1.6, 0); box(g, 0.5, 1.6, 0.7, d, sx * 1.2, 3.6, -0.75); } // arms, wings
  const doily = new THREE.Mesh(new THREE.CircleGeometry(0.6, 16), M("#f6f2ea", 0.95)); doily.position.set(0, 4.6, -0.69); g.add(doily);
  return g;
};

/** Grandma's parlour (liars-blue): rose dotted wallpaper, dark floor, a round green rug, her wingback chair, a side table with
 *  a lamp, a grandfather clock, a lace-curtained window and family photos. No TV: place one with the `tv` effect.
 *  chairAt: [x, z, yaw deg] of the armchair (default [-3, -3, 50]) */
export const buildParlour = (scene: THREE.Scene, p: ModernParams & { chairAt?: number[] }) => {
  const night = !!p.night, s = p.seed ?? 19, W = 26, D = 12, H = 13;
  room(scene, W, D, H, texM(planks(p.floor ?? "#5a3a26", s), 0.7), texM(wallpaper(p.wall ?? "#b88aa0", "dots", "#e8c8d4", s), 0.9), "#f2e6d8", night);
  box(scene, W, 3.2, 0.2, M(p.accent ?? "#6a4a5a", 0.8), 0, 0, -D + 0.1); // wainscot
  const rug = new THREE.Mesh(new THREE.CircleGeometry(5.5, 40), texM(canvas(128, 128, (g) => { g.fillStyle = "#4a6a4a"; g.fillRect(0, 0, 128, 128); g.strokeStyle = "#c8b07a"; g.lineWidth = 4; for (const r of [56, 44, 30]) { g.beginPath(); g.arc(64, 64, r, 0, Math.PI * 2); g.stroke(); } }), 0.95));
  rug.rotation.x = -Math.PI / 2; rug.position.set(0, 0.03, -3); rug.receiveShadow = true; scene.add(rug);
  const [cx, cz, cr] = p.chairAt ?? [-3, -3, 50];
  armchair(scene, cx, cz, THREE.MathUtils.degToRad(cr), "#8a3a4a");
  // side table with a lamp, a doily and a teacup
  const st = group(scene, cx - 2.6, cz - 1.0); cyl(st, 0.9, 0.9, 0.12, M("#5a3420", 0.5), 0, 2.4, 0); cyl(st, 0.14, 0.3, 2.4, M("#5a3420", 0.5), 0, 0, 0);
  cyl(st, 0.6, 0.6, 0.02, M("#f6f2ea", 0.95), 0, 2.52, 0); cyl(st, 0.16, 0.12, 0.25, M("#f2f0ee", 0.4), 0.35, 2.54, 0.2);
  cyl(st, 0.2, 0.3, 1.0, M("#c8a070", 0.4), -0.2, 2.52, -0.2); lamp(scene, st, -0.2, 3.5, -0.2, night, "#f2d8c0", 18);
  // grandfather clock against the back wall
  const ck = group(scene, 9, -D + 1.0); box(ck, 1.8, 8.5, 1.2, M("#4a2a1a", 0.5), 0, 0, 0);
  const face = new THREE.Mesh(new THREE.CircleGeometry(0.7, 20), texM(canvas(64, 64, (g) => { g.fillStyle = "#f2ead6"; g.beginPath(); g.arc(32, 32, 30, 0, Math.PI * 2); g.fill(); g.strokeStyle = "#222"; g.lineWidth = 3; g.beginPath(); g.moveTo(32, 32); g.lineTo(32, 12); g.moveTo(32, 32); g.lineTo(46, 36); g.stroke(); }), 0.5));
  face.position.set(0, 7.2, 0.61); ck.add(face); box(ck, 0.8, 3, 0.05, M("#c8a03a", 0.3, 0.6), 0, 2.6, 0.6);
  const w = windowUnit(scene, 5, 5, night, "#f2ece0", "#f4efe6"); w.position.set(-2, 5, -D + 0.05);
  for (const [x, y, fw, fh, k] of [[-9, 8, 2.4, 3, 1], [-6.4, 9, 1.6, 2, 2], [4.5, 8.4, 2, 2.6, 3], [4.6, 5.6, 1.4, 1.6, 4]]) frame(scene, x, y, -D + 0.1, fw, fh, s + k);
  plant(scene, -W / 2 + 2, -D + 2, 1.0, "#8a5a8a");
  shelf(scene, W / 2 - 1, -4, -Math.PI / 2, 5, 7, "#5a3420", s + 9, 4);
};

/** the mayor's office (liars-blue): maroon and gold striped walls over dark panelling, a red carpet, a big desk under a
 *  tall curtained window, flags, bookshelves and a leather chair. Put his gift TV on the desk with the `tv` effect */
export const buildMayorOffice = (scene: THREE.Scene, p: ModernParams) => {
  const night = !!p.night, s = p.seed ?? 23, W = 30, D = 14, H = 16;
  const carpet = canvas(256, 256, (g) => { g.fillStyle = p.floor ?? "#8a1e26"; g.fillRect(0, 0, 256, 256); g.strokeStyle = "#c89a3a"; g.lineWidth = 6; g.strokeRect(10, 10, 236, 236); g.strokeRect(24, 24, 208, 208); speck(g, 256, 256, makeRng(s), 1800, 0.05); }, [3, 3]);
  room(scene, W, D, H, texM(carpet, 0.95), texM(wallpaper(p.wall ?? "#6a1e2a", "stripes", "#7e2c38", s), 0.9), "#c89a3a", night);
  box(scene, W, 4.4, 0.25, M("#3a2216", 0.5), 0, 0, -D + 0.12); box(scene, W, 0.25, 0.4, M("#c89a3a", 0.35, 0.5), 0, 4.4, -D + 0.2);
  for (const sx of [-1, 1]) box(scene, 0.25, 4.4, D + 40, M("#3a2216", 0.5), sx * (W / 2 - 0.12), 0, -D / 2 + 20);
  const w = windowUnit(scene, 6, 8, night, "#3a2216", "#c89a3a"); w.position.set(0, 4.6, -D + 0.05);
  // the desk: a solid front panel with gold trim, a nameplate, a phone and papers; his chair behind it
  const dk = group(scene, 0, -7.5);
  box(dk, 9, 3.0, 3.4, M("#4a2a18", 0.45), 0, 0, 0); box(dk, 9.4, 0.25, 3.8, M("#5a341e", 0.35), 0, 3.0, 0); box(dk, 9.0, 0.12, 0.05, M("#c89a3a", 0.3, 0.6), 0, 2.6, 1.71);
  const np = canvas(128, 32, (g) => { g.fillStyle = "#c89a3a"; g.fillRect(0, 0, 128, 32); g.fillStyle = "#3a1a10"; g.font = "bold 20px serif"; g.textAlign = "center"; g.fillText("THE MAYOR", 64, 23); });
  const plate = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 0.4), texM(np, 0.4)); plate.position.set(-2.6, 3.5, 1.4); plate.rotation.x = -0.4; dk.add(plate);
  box(dk, 0.9, 0.35, 0.6, M("#1a1a1a", 0.4), 3.4, 3.25, 0.4); box(dk, 1.6, 0.06, 1.1, M("#f2f0e8", 0.9), -1.0, 3.25, 0.6);
  chair(scene, 0, -10.5, 0, "#4a1a14", "#2a1a10");
  // a banker's lamp on the desk; at night it and a warm fill light the room (the dark panelling swallows the ceiling light)
  cyl(dk, 0.3, 0.4, 0.12, M("#c89a3a", 0.3, 0.6), -3.6, 3.22, -0.6); cyl(dk, 0.05, 0.05, 1.0, M("#c89a3a", 0.3, 0.6), -3.6, 3.3, -0.6);
  box(dk, 1.2, 0.35, 0.5, night ? glow("#2a8a4a", 0.5) : M("#2a7a4a", 0.4), -3.6, 4.2, -0.6);
  if (night) { const l = new THREE.PointLight("#ffd29a", 16, 14, 1.6); l.position.set(-3.6, 4.6, -8.4); scene.add(l); const f = new THREE.PointLight("#ffcf9a", 45, 30, 1.4); f.position.set(0, 9, 2); scene.add(f); }
  for (const sx of [-1, 1]) { // flags on poles
    const fg = group(scene, sx * 6.5, -D + 1.6); cyl(fg, 0.08, 0.08, 9, M("#c89a3a", 0.3, 0.6), 0, 0, 0);
    box(fg, 2.6, 3.4, 0.05, M(sx < 0 ? "#8a1e26" : "#c89a3a", 0.8), 1.3 * -sx, 5.2, 0); const top = new THREE.Mesh(new THREE.SphereGeometry(0.2, 10, 8), M("#c89a3a", 0.3, 0.6)); top.position.y = 9.1; fg.add(top);
  }
  for (const sx of [-1, 1]) shelf(scene, sx * (W / 2 - 1), -6, -sx * Math.PI / 2, 6, 10, "#3a2216", s + sx * 5, 5);
  plant(scene, W / 2 - 2.5, -D + 2, 1.2, "#c89a3a");
};

/** the town square (liars-blue): cobbles, the town hall at -Z (columns, steps, a clock tower; the mayor's office is the
 *  big window over the door, lit with officeLit), Elm Row houses down both sides (tvGlow: their windows flicker TV blue
 *  at night), lamp posts and trees. stage: a debate platform in front of the hall */
export const buildTownSquare = (scene: THREE.Scene, p: ModernParams & { officeLit?: boolean; tvGlow?: boolean; stage?: boolean }) => {
  const night = !!p.night, s = p.seed ?? 29, r = makeRng(s);
  outdoorGround(scene, canvas(256, 256, (g) => { g.fillStyle = "#8a8478"; g.fillRect(0, 0, 256, 256); for (let y = 0; y < 16; y++) for (let x = 0; x < 16; x++) { g.fillStyle = shade("#9a9488", 0.8 + r() * 0.35); g.fillRect(x * 16 + (y % 2) * 8 + 1, y * 16 + 1, 14, 14); } speck(g, 256, 256, r, 2000, 0.07); }, [60, 60]));
  const stone = M(p.wall ?? "#e4d8c0", 0.85), trim = M("#c8b898", 0.8), HZ = -26;
  const hall = group(scene, 0, HZ);
  box(hall, 34, 16, 10, stone, 0, 0, 0); box(hall, 36, 1.2, 11, trim, 0, 16, 0);
  for (let k = 0; k < 4; k++) box(hall, 22 - k * 1.5, 0.5, 3 - k * 0.6, trim, 0, k * 0.5, 6.2 - k * 0.3); // steps
  for (const x of [-8, -4.8, 4.8, 8]) { cyl(hall, 0.7, 0.7, 10, M("#f2eadb", 0.7), x, 0, 5.6, 14); box(hall, 1.8, 0.6, 1.8, trim, x, 10, 5.6); }
  box(hall, 19, 1.2, 2.2, trim, 0, 10.6, 5.6); // entablature over the columns
  box(hall, 5, 7, 0.3, M("#5a341e", 0.5), 0, 0.1, 5.05); // doors
  const office = night && p.officeLit !== false ? glow("#f2a83a", 0.55) : M(night ? "#1a2238" : "#6a8aa8", 0.2);
  box(hall, 4.6, 3.6, 0.2, office, 0, 12.0, 5.05); box(hall, 5.2, 0.3, 0.6, trim, 0, 11.7, 5.2);
  if (night && p.officeLit !== false) { const l = new THREE.PointLight("#ffcf7a", 18, 16, 1.8); l.position.set(0, 13.6, HZ + 10); scene.add(l); }
  for (const x of [-13, -8.5, 8.5, 13]) for (const y of [2.5, 11.5]) box(hall, 2.4, 3.4, 0.2, M(night ? "#1a2238" : "#6a8aa8", 0.2), x, y, 5.05);
  // clock tower
  box(hall, 7, 8, 6, stone, 0, 17.2, -1); box(hall, 7.6, 0.8, 6.6, trim, 0, 25.2, -1); cyl(hall, 0.1, 3.8, 4, M("#5a6a7a", 0.6), 0, 26, -1, 4);
  const clock = new THREE.Mesh(new THREE.CircleGeometry(2.2, 28), texM(canvas(128, 128, (g) => { g.fillStyle = "#f6f0de"; g.beginPath(); g.arc(64, 64, 62, 0, Math.PI * 2); g.fill(); g.strokeStyle = "#1a1a1a"; g.lineWidth = 6; g.beginPath(); g.moveTo(64, 64); g.lineTo(64, 14); g.moveTo(64, 64); g.lineTo(64, 104); g.stroke(); for (let k = 0; k < 12; k++) { const a = (k / 12) * Math.PI * 2; g.fillStyle = "#1a1a1a"; g.fillRect(64 + Math.cos(a) * 52 - 3, 64 + Math.sin(a) * 52 - 3, 6, 6); } }), 0.5));
  clock.position.set(0, 21.4, 2.06); hall.add(clock); if (night) (clock.material as THREE.MeshStandardMaterial).emissive.set("#3a3428");
  // Elm Row: houses down both sides, facing the square
  const cols = ["#d88a6a", "#8ab0c8", "#e8c87a", "#a8c890", "#c8a0c0", "#e8e0d0"];
  for (const sx of [-1, 1]) for (let k = 0; k < 6; k++) {
    const hz = -12 + k * 9, hg = group(scene, sx * 22, hz, -sx * Math.PI / 2), c = cols[(k * 2 + (sx > 0 ? 1 : 0)) % cols.length];
    box(hg, 8, 7, 7, M(c, 0.85), 0, 0, 0); const roof = new THREE.Mesh(new THREE.CylinderGeometry(0.01, 6, 3.4, 4), M(shade(c, 0.55), 0.8)); roof.rotation.y = Math.PI / 4; roof.scale.set(1, 1, 0.85); roof.position.y = 8.7; roof.castShadow = true; hg.add(roof);
    box(hg, 1.8, 3.4, 0.2, M("#5a3a2a", 0.6), -1.6, 0, 3.55);
    const lit = night ? (p.tvGlow ? glow(r() < 0.5 ? "#5a8aff" : "#7aa8ff", 1.1 + r() * 0.5) : glow("#ffd890", 0.9)) : M("#7a98b8", 0.2);
    box(hg, 2.2, 2, 0.2, lit, 1.8, 2.6, 3.55); box(hg, 2.2, 1.6, 0.2, night ? glow("#ffd890", 0.6) : M("#7a98b8", 0.2), 0, 5.0, 3.55);
    fenceRun(hg, -4, 4, 6.2, "#f2ece0");
  }
  for (const sx of [-1, 1]) for (const z of [-14, 0, 14]) { // lamp posts
    const lp = group(scene, sx * 13, z); cyl(lp, 0.15, 0.2, 7, M("#2a2a2e", 0.5, 0.4), 0, 0, 0); box(lp, 0.9, 1.1, 0.9, night ? glow("#ffe0a0", 1.4) : M("#f2ecd8", 0.4), 0, 7, 0);
    if (night) { const l = new THREE.PointLight("#ffd8a0", 14, 18, 1.8); l.position.set(sx * 13, 7.4, z); scene.add(l); }
  }
  for (const [x, z] of [[-30, -18], [30, -20], [-32, 30], [31, 26]]) tree(scene, x, z, 1.1, r);
  if (p.stage) { // the debate platform with bunting
    box(scene, 16, 1.4, 7, M("#6a1e26", 0.7), 0, 0, -16); box(scene, 16.4, 0.2, 7.4, M("#c89a3a", 0.4, 0.4), 0, 1.4, -16);
    for (let k = 0; k < 3; k++) box(scene, 4, 0.45, 1, M("#5a341e", 0.6), 0, k * 0.45, -12 + k * -0.9 + 0.4);
    for (let k = 0; k < 15; k++) { const f = new THREE.Mesh(new THREE.ConeGeometry(0.35, 0.8, 3), M(k % 2 ? "#c89a3a" : "#8a1e26", 0.8)); f.rotation.x = Math.PI; f.position.set(-7.5 + k * (15 / 14), 8.2 - Math.sin((k / 14) * Math.PI) * 1.2, -19.3); scene.add(f); }
    for (const sx of [-1, 1]) cyl(scene, 0.12, 0.12, 9, M("#c89a3a", 0.4, 0.5), sx * 8, 0, -19.3);
  }
};

/** register the sets; each takes ModernParams through setParams */
export const MODERN_SETS: Record<string, (scene: THREE.Scene, p: ModernParams) => void> = {
  classroom: buildClassroom, bedroom: buildBedroom, livingRoom: buildLivingRoom, library: buildLibrary,
  forestPath: buildForestPath, beach: buildBeach, cityStreet: buildCityStreet, park: buildPark, grandmaRoom: buildGrandmaRoom, bridge: buildBridge,
  parlour: buildParlour, mayorOffice: buildMayorOffice, townSquare: buildTownSquare,
};
