// A medieval jousting field (added 2026-12-05 for "knights"). Layout, in studs:
//   - the lists: a dirt lane along X (z -6..6) from x -36 to 36, grass all around
//   - the north stands (z -15..-25): three tiers of benches under striped awnings, the royal box in the middle
//     (platform top y = ROYAL_Y, front edge z = -14) with a purple canopy, and the king's flower beds in front of it
//   - the south rail (z 13) with standing spectators behind it (crowds), hay bales and a weapon rack
//   - the west end: the snack table (x -27, z 9) and, beyond a fence at x -36, the pig pen (x -46..-38, z -6..6) with mud
//   - the east end: Bruno's tent and the start, striped tents and banners along the back; a castle and hills far away
// setParams: { pen: true, snacks: true, flowers: true, mudSplash: 0..1 (fresh mud thrown over the pen fence), seed }
import * as THREE from "three";
import { rubbleMaterial, groundRelief } from "../tex/relief";
import { noiseCanvas, scatterStrokes } from "../tex/textures";
import { makeRng } from "../tex/pocRng";
import { buildObject } from "../props/objects";

export type TournamentParams = { pen?: boolean; snacks?: boolean; flowers?: boolean; mudSplash?: number; seed?: number };
export const ROYAL_Y = 3.2;

const M = (color: string, rough = 0.85, metal = 0) => new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: metal });
const tex = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void, rep: [number, number] = [1, 1]) => {
  const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); t.anisotropy = 4; return t;
};
const stripes = (a: string, b: string, n = 8, vertical = true) => tex(256, 256, (g) => {
  for (let k = 0; k < n; k++) { g.fillStyle = k % 2 ? b : a; if (vertical) g.fillRect((k * 256) / n, 0, 256 / n + 1, 256); else g.fillRect(0, (k * 256) / n, 256, 256 / n + 1); }
});
const woodTex = (base: string, seed: number) => {
  const c = noiseCanvas({ size: 256, seed, dark: new THREE.Color(base).multiplyScalar(0.7).getStyle(), light: base, baseCells: 2, octaves: 4, contrast: 1.2 });
  const g = c.getContext("2d")!; g.globalAlpha = 0.35; g.strokeStyle = "#2a1a10";
  for (let y = 0; y < 256; y += 32) { g.beginPath(); g.moveTo(0, y); g.lineTo(256, y + 3); g.stroke(); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; return t;
};

export const buildTournament = (scene: THREE.Scene, p: TournamentParams) => {
  const seed = p.seed ?? 71, r = makeRng(seed);
  const add = <T extends THREE.Object3D>(o: T, x = 0, y = 0, z = 0) => { o.position.set(x, y, z); o.traverse((q) => { q.castShadow = true; q.receiveShadow = true; }); scene.add(o); return o; };
  const box = (w: number, h: number, d: number, m: THREE.Material, x: number, y: number, z: number, ry = 0) => { const o = add(new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m), x, y, z); o.rotation.y = ry; return o; };
  const cyl = (r0: number, r1: number, h: number, m: THREE.Material, x: number, y: number, z: number, seg = 12) => add(new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), m), x, y, z);

  // ---------------------------------------------------------------- ground: grass with clover and darker patches
  const gc = noiseCanvas({ size: 1024, seed: seed + 1, dark: "#4f7a2e", light: "#86b04a", baseCells: 6, octaves: 6, contrast: 1.3, grain: 0.25 });
  scatterStrokes(gc, r, 9000, "#3e6a24", [3, 8], [1, 2], [0.3, 0.7]);
  scatterStrokes(gc, r, 5000, "#a8c860", [2, 6], [1, 1.5], [0.3, 0.6]);
  const grass = new THREE.Mesh(new THREE.PlaneGeometry(500, 500), groundRelief(gc, seed + 2, { repeat: [500 / 22, 500 / 22], strength: 1.6, roughness: 0.95 }));
  grass.rotation.x = -Math.PI / 2; grass.receiveShadow = true; scene.add(grass);
  // the lists: churned dirt with hoof marks
  const dc = noiseCanvas({ size: 512, seed: seed + 3, dark: "#6a4a2e", light: "#b08a5e", baseCells: 8, octaves: 5, contrast: 1.2, grain: 0.3 });
  { const g = dc.getContext("2d")!; for (let k = 0; k < 260; k++) { g.fillStyle = `rgba(60,38,20,${0.25 + r() * 0.3})`; g.beginPath(); g.ellipse(r() * 512, r() * 512, 5 + r() * 4, 3 + r() * 3, r() * 3, 0, Math.PI * 2); g.fill(); } }
  scatterStrokes(dc, r, 900, "#c8b080", [4, 10], [1, 2], [0.2, 0.5]);
  const dirt = new THREE.Mesh(new THREE.PlaneGeometry(80, 13), groundRelief(dc, seed + 4, { repeat: [80 / 14, 13 / 14], strength: 2.2, roughness: 0.95 }));
  dirt.rotation.x = -Math.PI / 2; dirt.position.set(0, 0.03, 0); dirt.receiveShadow = true; scene.add(dirt);

  const wood = new THREE.MeshStandardMaterial({ map: woodTex("#9a6a3e", seed + 5), roughness: 0.8 });
  const woodDark = new THREE.MeshStandardMaterial({ map: woodTex("#6a4428", seed + 6), roughness: 0.85 });
  // a post-and-two-rail fence from a to b
  const fence = (ax: number, az: number, bx: number, bz: number, h = 2.6, paint?: string) => {
    const len = Math.hypot(bx - ax, bz - az), n = Math.max(1, Math.round(len / 4)), ry = Math.atan2(bx - ax, bz - az);
    const railM = paint ? M(paint, 0.7) : wood;
    for (let k = 0; k <= n; k++) { const u = k / n; box(0.45, h, 0.45, woodDark, ax + (bx - ax) * u, h / 2, az + (bz - az) * u); }
    for (const y of [h * 0.45, h * 0.9]) box(0.22, 0.32, len, railM, (ax + bx) / 2, y, (az + bz) / 2, ry);
  };
  // the lists' rails: painted rails with blue-and-gold posts along both sides of the lane
  fence(-36, -6.8, 36, -6.8, 2.4, "#e8dcc0"); fence(-36, 13, 36, 13, 2.6);
  fence(-36, -6.8, -36, 13, 2.6);

  // ---------------------------------------------------------------- north stands with awnings and the royal box
  const tierM = [wood, woodDark, wood];
  const standCols = [["#2a4aa8", "#e0b030"], ["#b8202a", "#f2e8d8"], ["#2f8a5a", "#f2e8d8"], ["#e0b030", "#7a2a9a"]];
  const awning = (x0: number, x1: number, col: [string, string], high = 11.8) => {
    const w = x1 - x0, cx = (x0 + x1) / 2;
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, 0.2, 11), new THREE.MeshStandardMaterial({ map: stripes(col[0], col[1], Math.round(w / 1.6)), roughness: 0.9 }));
    add(m, cx, high, -20); m.rotation.x = -0.18;
    // scalloped valance along the front
    const vt = tex(256, 64, (g) => { g.fillStyle = col[0]; g.fillRect(0, 0, 256, 34); for (let k = 0; k < 8; k++) { g.fillStyle = k % 2 ? col[1] : col[0]; g.beginPath(); g.arc(16 + k * 32, 34, 16, 0, Math.PI); g.fill(); } });
    vt.repeat.set(w / 8, 1);
    const v = new THREE.Mesh(new THREE.PlaneGeometry(w, 1.6), new THREE.MeshStandardMaterial({ map: vt, transparent: true, alphaTest: 0.5, roughness: 0.9, side: THREE.DoubleSide }));
    add(v, cx, high - 0.1, -14.4);
    for (const x of [x0 + 0.3, x1 - 0.3]) for (const z of [-14.6, -25.7]) cyl(0.25, 0.25, high, woodDark, x, high / 2, z, 8);
  };
  const stand = (x0: number, x1: number, col: [string, string]) => {
    for (let t = 0; t < 3; t++) {
      box(x1 - x0, 0.6 + t * 1.6, 3.2, tierM[t], (x0 + x1) / 2, (0.6 + t * 1.6) / 2, -16.6 - t * 3.2);
    }
    box(x1 - x0, 7, 0.4, woodDark, (x0 + x1) / 2, 3.5, -25.4); // back boards
    awning(x0, x1, col);
  };
  stand(-34, -20, standCols[0] as [string, string]); stand(-19, -7.5, standCols[1] as [string, string]);
  stand(13, 23, standCols[2] as [string, string]); stand(24, 34, standCols[3] as [string, string]);
  // royal box: a raised dais with steps, a draped front, two thrones and a purple canopy on gold posts
  const purple = M("#6a2490", 0.8), gold = M("#d8a838", 0.35, 0.6);
  box(12, ROYAL_Y, 9, woodDark, 0, ROYAL_Y / 2, -18.5);
  const drape = new THREE.Mesh(new THREE.PlaneGeometry(12, ROYAL_Y), new THREE.MeshStandardMaterial({ map: tex(256, 64, (g) => {
    g.fillStyle = "#6a2490"; g.fillRect(0, 0, 256, 64); g.fillStyle = "#d8a838"; g.fillRect(0, 0, 256, 6);
    for (let k = 0; k < 4; k++) { g.beginPath(); g.moveTo(32 + k * 64, 14); g.lineTo(48 + k * 64, 34); g.lineTo(32 + k * 64, 54); g.lineTo(16 + k * 64, 34); g.closePath(); g.fill(); }
  }), roughness: 0.9 }));
  add(drape, 0, ROYAL_Y / 2, -13.98);
  for (let k = 0; k < 6; k++) box(1.0, ROYAL_Y * (k + 1) / 6, 3, wood, 6.5 + (5 - k) * 1.0, ROYAL_Y * (k + 1) / 12, -16); // steps up the east side
  for (const x of [-1.8, 1.8]) {
    const th = new THREE.Group();
    const B = (w: number, h: number, d: number, m: THREE.Material, x2: number, y: number, z: number) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x2, y, z); th.add(o); };
    B(2.4, 0.4, 2.2, gold, 0, 1.3, 0); B(2.4, 4.6, 0.4, gold, 0, 3.0, -1.3); B(2.0, 3.8, 0.1, purple, 0, 3.1, -1.08); // seat top 1.5, back behind the seat
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) B(0.3, 1.5, 0.3, gold, sx * 1.0, 0.75, sz * 0.9);
    add(th, x * 1.4, ROYAL_Y, -20.5);
  }
  for (const x of [-5.6, 5.6]) for (const z of [-14.6, -22.6]) cyl(0.3, 0.3, 9, gold, x, ROYAL_Y + 4.5, z, 10);
  const canopy = new THREE.Mesh(new THREE.BoxGeometry(12.6, 0.3, 8.8), new THREE.MeshStandardMaterial({ map: stripes("#6a2490", "#d8a838", 10), roughness: 0.85 }));
  add(canopy, 0, ROYAL_Y + 9, -18.6);
  const peak = new THREE.Mesh(new THREE.ConeGeometry(7.4, 3.6, 4), purple); peak.rotation.y = Math.PI / 4; peak.scale.set(1, 1, 0.7); add(peak, 0, ROYAL_Y + 10.9, -18.6);
  // royal banner hanging from the canopy front
  const crest = tex(128, 256, (g) => {
    g.fillStyle = "#6a2490"; g.beginPath(); g.moveTo(0, 0); g.lineTo(128, 0); g.lineTo(128, 256); g.lineTo(64, 216); g.lineTo(0, 256); g.closePath(); g.fill();
    g.fillStyle = "#d8a838"; g.beginPath(); g.moveTo(24, 90); g.lineTo(24, 60); g.lineTo(44, 78); g.lineTo(64, 50); g.lineTo(84, 78); g.lineTo(104, 60); g.lineTo(104, 90); g.closePath(); g.fill();
    g.fillRect(24, 96, 80, 10);
  });
  const crestM = new THREE.MeshStandardMaterial({ map: crest, transparent: true, alphaTest: 0.5, side: THREE.DoubleSide, roughness: 0.9 });
  for (const x of [-4, 4]) add(new THREE.Mesh(new THREE.PlaneGeometry(2.2, 4.4), crestM), x, ROYAL_Y + 6.6, -14.2);

  // ---------------------------------------------------------------- the king's flower beds (Biscuit's breakfast)
  if (p.flowers !== false) {
    const soil = M("#4a3020", 1);
    const petals = ["#e8384a", "#f2c83a", "#f2f2f2", "#d860b8", "#f28a2a"];
    for (const bx of [-9.5, 9.5]) {
      box(5.2, 0.6, 1.8, woodDark, bx, 0.3, -12.6); box(4.8, 0.2, 1.4, soil, bx, 0.62, -12.6);
      for (let k = 0; k < 14; k++) {
        const fx = bx - 2.1 + (k % 7) * 0.7, fz = -13.0 + Math.floor(k / 7) * 0.8, h = 0.9 + r() * 0.5;
        cyl(0.05, 0.05, h, M("#3a7a2a"), fx, 0.7 + h / 2, fz, 5);
        const head = add(new THREE.Mesh(new THREE.SphereGeometry(0.28, 8, 6), M(petals[k % petals.length], 0.6)), fx, 0.7 + h, fz); head.scale.y = 0.6;
      }
    }
  }

  // ---------------------------------------------------------------- tents and banner poles behind the stands
  const tent = (x: number, z: number, a: string, b: string, s = 1) => {
    const body = new THREE.Mesh(new THREE.CylinderGeometry(3.6 * s, 3.8 * s, 6 * s, 16, 1, true), new THREE.MeshStandardMaterial({ map: stripes(a, b, 12), side: THREE.DoubleSide, roughness: 0.9 }));
    add(body, x, 3 * s, z);
    const roof = new THREE.Mesh(new THREE.ConeGeometry(4.4 * s, 4.4 * s, 16), new THREE.MeshStandardMaterial({ map: stripes(a, b, 12), roughness: 0.9 }));
    add(roof, x, 8.2 * s, z);
    cyl(0.12, 0.12, 2.4, woodDark, x, 11 * s, z, 6);
    const pen = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 0.8), new THREE.MeshStandardMaterial({ color: a, side: THREE.DoubleSide, roughness: 0.9 })); add(pen, x + 0.8, 11.6 * s + 0.4, z);
    const door = new THREE.Mesh(new THREE.PlaneGeometry(1.8 * s, 3.6 * s), M("#2a1a14", 1)); add(door, x, 1.8 * s, z + 3.82 * s);
  };
  tent(-46, -34, "#b8202a", "#f2e8d8"); tent(-30, -38, "#2a4aa8", "#e0b030", 1.1); tent(-12, -40, "#2f8a5a", "#f2e8d8");
  tent(14, -40, "#e0b030", "#b8202a", 1.1); tent(32, -37, "#1c1a1e", "#b8202a"); tent(48, -32, "#7a2a9a", "#f2e8d8");
  tent(46, 4, "#1c1a1e", "#b8202a", 1.05);   // Bruno's tent at the east end
  tent(56, 20, "#2a4aa8", "#f2e8d8", 0.9); tent(-58, 22, "#e0b030", "#2f8a5a", 0.9);
  const bannerCols: [string, string][] = [["#2a4aa8", "#e0b030"], ["#b8202a", "#1c1a1e"], ["#2f8a5a", "#f2e8d8"], ["#6a2490", "#d8a838"]];
  const pennant = (x: number, z: number, h: number, [a, b]: [string, string]) => {
    cyl(0.18, 0.22, h, woodDark, x, h / 2, z, 8);
    add(new THREE.Mesh(new THREE.SphereGeometry(0.35, 8, 6), gold), x, h + 0.2, z);
    const t = tex(128, 320, (g) => { g.fillStyle = a; g.beginPath(); g.moveTo(0, 0); g.lineTo(128, 0); g.lineTo(128, 320); g.lineTo(64, 260); g.lineTo(0, 320); g.closePath(); g.fill(); g.fillStyle = b; g.fillRect(0, 0, 128, 18); g.fillRect(52, 18, 24, 240); g.fillRect(14, 100, 100, 22); });
    const m = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 5.4), new THREE.MeshStandardMaterial({ map: t, transparent: true, alphaTest: 0.5, side: THREE.DoubleSide, roughness: 0.9 }));
    add(m, x + 1.2, h - 3.0, z);
  };
  let bi = 0;
  for (let x = -40; x <= 40; x += 10) pennant(x, -27, 14, bannerCols[bi++ % 4]);
  for (let x = -32; x <= 32; x += 16) pennant(x, 19.8, 10, bannerCols[bi++ % 4]);

  // ---------------------------------------------------------------- a castle far behind, trees and hills
  const stone = rubbleMaterial({ seed: seed + 9, light: "#bdb4a6", dark: "#8a8276", mortar: "#4a4540", repeat: [6, 2], strength: 3, variation: 1.1,
    courses: { rows: 16, width: [1.2, 3.2], rowVar: 0.3, joint: 0.15, round: 0.3, wobble: 0.2 } }).material;
  const roofM = M("#3a4a7a", 0.8);
  box(90, 18, 6, stone, 10, 9, -105);
  for (let x = -32; x <= 54; x += 5) box(2.4, 2.4, 6.4, stone, x, 19.2, -105);
  for (const [x, h] of [[-36, 34], [56, 30], [10, 46]] as const) {
    cyl(7, 7.6, h, stone, x, h / 2, -104, 18);
    const cone = new THREE.Mesh(new THREE.ConeGeometry(8.6, 13, 18), roofM); add(cone, x, h + 6.5, -104);
    cyl(0.2, 0.2, 5, woodDark, x, h + 15, -104, 6);
  }
  const hill = M("#5e8a3a", 1);
  for (const [x, z, s] of [[-120, -170, 60], [-20, -190, 70], [90, -175, 64], [170, -150, 50], [-180, -120, 50]] as const) {
    const h = add(new THREE.Mesh(new THREE.SphereGeometry(s, 24, 12), hill), x, -s * 0.62, z); h.scale.y = 0.55;
  }
  const leafCols = ["#3e6a28", "#4a7a2e", "#57883a", "#355e22"];
  const tree = (x: number, z: number, s: number) => {
    cyl(0.5 * s, 0.7 * s, 5 * s, woodDark, x, 2.5 * s, z, 8);
    for (let k = 0; k < 3; k++) { const b = add(new THREE.Mesh(new THREE.IcosahedronGeometry((2.6 - k * 0.4) * s, 0), M(leafCols[(k + Math.floor(x)) & 3], 0.9)), x + (r() - 0.5) * s, (5.5 + k * 1.8) * s, z + (r() - 0.5) * s); b.rotation.set(r(), r(), r()); }
  };
  for (let k = 0; k < 26; k++) { const x = -110 + k * 9 + r() * 4, z = -60 - r() * 30; if (Math.abs(x - 10) > 50 || z < -80) tree(x, z, 1.6 + r() * 0.8); }
  for (let k = 0; k < 10; k++) tree(-80 + k * 18 + r() * 6, 36 + r() * 14, 1.5 + r() * 0.6);
  for (let k = 0; k < 4; k++) tree(-72 - r() * 8, -18 + k * 12, 1.4 + r() * 0.5);

  // ---------------------------------------------------------------- dressing: hay, a weapon rack, barrels, shields
  const hay = M("#d8b860", 0.95);
  for (const [x, z] of [[-20, 21.5], [-17.4, 21.7], [22, 21.5], [24.6, 21.8], [38, 9], [38, 6.2]] as const) { const h = box(2.4, 1.5, 1.6, hay, x, 0.75, z); h.rotation.y = r() * 0.3; }
  box(2.2, 1.4, 1.5, hay, -18.7, 2.2, 21.6);
  // weapon rack with lances at the east start
  box(0.3, 4, 0.3, woodDark, 40, 2, -4); box(0.3, 4, 0.3, woodDark, 40, 2, 0); box(0.3, 0.3, 4.4, woodDark, 40, 3.6, -2);
  for (let k = 0; k < 4; k++) { const l = buildObject("lance", { color: k % 2 ? "#b8202a" : "#2a4aa8", color2: "#f2e8d8" }, seed + k); l.rotation.x = 0.12; add(l, 40.4, 0, -3.6 + k * 1.1); }
  for (const [x, z] of [[41.5, 6.5], [42.6, 8.0], [-38.5, 15.5]] as const) add(buildObject("barrel", { color: "#7a4a2a" }, seed), x, 0, z);
  // painted shields on the south rail
  const shieldCols: [string, string][] = [["#2a4aa8", "#e0b030"], ["#b8202a", "#f2e8d8"], ["#1c1a1e", "#b8202a"], ["#2f8a5a", "#e0b030"], ["#6a2490", "#d8a838"]];
  for (let k = 0; k < 9; k++) {
    const [a, b] = shieldCols[k % 5], x = -30 + k * 7.4;
    const t = tex(128, 160, (g) => { g.fillStyle = a; g.beginPath(); g.moveTo(4, 4); g.lineTo(124, 4); g.lineTo(124, 80); g.quadraticCurveTo(124, 140, 64, 156); g.quadraticCurveTo(4, 140, 4, 80); g.closePath(); g.fill();
      g.fillStyle = b; if (k % 3 === 0) { g.fillRect(52, 4, 24, 140); g.fillRect(4, 50, 120, 24); } else if (k % 3 === 1) { g.beginPath(); g.moveTo(4, 110); g.lineTo(64, 40); g.lineTo(124, 110); g.lineTo(124, 84); g.lineTo(64, 16); g.lineTo(4, 84); g.fill(); } else { g.beginPath(); g.arc(64, 70, 28, 0, 7); g.fill(); } });
    const m = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 1.9), new THREE.MeshStandardMaterial({ map: t, transparent: true, alphaTest: 0.5, roughness: 0.6, metalness: 0.2 }));
    add(m, x, 1.8, 12.75); m.rotation.y = Math.PI;
    const m2 = m.clone(); add(m2, x, 1.8, 13.25); m2.rotation.y = 0;
  }

  // ---------------------------------------------------------------- snack table at the west end
  if (p.snacks !== false) {
    const t = buildObject("snackTable", {}, seed + 21); add(t, -27, 0, 9.5); t.rotation.y = Math.PI;
    const awn = new THREE.Mesh(new THREE.BoxGeometry(8.4, 0.2, 4.4), new THREE.MeshStandardMaterial({ map: stripes("#e8384a", "#f2f2ee", 10), roughness: 0.9 }));
    add(awn, -27, 7.0, 10.4); awn.rotation.x = 0.15;
    for (const x of [-30.9, -23.1]) cyl(0.15, 0.15, 7, woodDark, x, 3.5, 12.2, 6);
    const sign = new THREE.Mesh(new THREE.PlaneGeometry(4.6, 1.2), new THREE.MeshStandardMaterial({ map: tex(256, 64, (g) => {
      g.fillStyle = "#e8d8b0"; g.fillRect(0, 0, 256, 64); g.fillStyle = "#6a2a1a"; g.font = "bold 40px serif"; g.textAlign = "center"; g.fillText("PIES", 128, 48);
    }), roughness: 0.9 }));
    add(sign, -27, 6.0, 8.2); 
  }

  // ---------------------------------------------------------------- the pig pen beyond the west fence
  if (p.pen !== false) {
    const mc = noiseCanvas({ size: 256, seed: seed + 31, dark: "#3a2614", light: "#6a4a2e", baseCells: 5, octaves: 5, contrast: 1.3 });
    const mud = new THREE.Mesh(new THREE.CircleGeometry(1, 40), new THREE.MeshStandardMaterial({ map: (() => { const t = new THREE.CanvasTexture(mc); t.colorSpace = THREE.SRGBColorSpace; return t; })(), roughness: 0.22, metalness: 0.05 }));
    mud.rotation.x = -Math.PI / 2; mud.scale.set(6.5, 5.6, 1); add(mud, -44, 0.06, 0);
    const mud2 = mud.clone(); mud2.scale.set(3.5, 2.5, 1); add(mud2, -41, 0.07, 4);
    fence(-50, -7, -38.5, -7, 2.2); fence(-50, 7, -38.5, 7, 2.2); fence(-50, -7, -50, 7, 2.2);
    const trough = new THREE.Group(); const tb = new THREE.Mesh(new THREE.BoxGeometry(3, 0.9, 1.1), woodDark); tb.position.y = 0.45; trough.add(tb);
    const slop = new THREE.Mesh(new THREE.BoxGeometry(2.7, 0.1, 0.8), M("#8a7a40", 0.4)); slop.position.y = 0.86; trough.add(slop);
    add(trough, -47.5, 0, -4.8);
    const shed = new THREE.Group();
    const sb = new THREE.Mesh(new THREE.BoxGeometry(6, 4.5, 4), woodDark); sb.position.y = 2.25; shed.add(sb);
    const sr = new THREE.Mesh(new THREE.BoxGeometry(6.8, 0.3, 5), M("#8a5a3a", 0.9)); sr.position.y = 4.8; sr.rotation.x = 0.2; shed.add(sr);
    add(shed, -55, 0, -2);
    if (p.mudSplash) {   // fresh mud thrown over the fence and the near grass
      const sm = M("#4a3018", 0.3);
      for (let k = 0; k < Math.round(30 * p.mudSplash); k++) {
        const b = add(new THREE.Mesh(new THREE.SphereGeometry(0.25 + r() * 0.5, 8, 6), sm), -38 - r() * 10, 0.05, -6 + r() * 12); b.scale.y = 0.18;
      }
    }
  }
  return [];
};
