// SET — the lantern town's square with the gate tower (story "lanterns").
// Cobbled square, a row of houses down each side (the town-street builder), and at the back (-Z) a town wall with the
// gate tower in the middle: a tall square stone tower with an arched gateway, an open belfry level, a pyramid roof,
// and an empty iron lantern hook under the front eave. Optional fair dressing: market stalls with striped awnings,
// pies, barrels and crates, and strings of red, blue and gold lanterns and bunting across the square.
// The subject stands near the origin; the tower stands at z = towerZ, facing +Z.
//
// Animated (frames are shot-local):
//   hum: true              the roof trembles (the summer hum)
//   crackAt: frame         the roof splits in two halves that swing open, and the hive inside shows
//   roofOpen: true         the roof is already open (later shots)
//   hook: "empty" | "smoke" | "red" | "blue" | "gold"   what hangs on the hook (default empty); smokeAmount for "smoke"
import * as THREE from "three";
import { rng } from "../core/rng";
import { rubbleMaterial } from "../tex/relief";
import type { Vfx } from "../vfx";
import { buildLantern, HANG, lanternSmoke, VENT, type LanternKind } from "../props/lantern";
import { buildTownStreet, type TownStreetParams } from "./townStreet";

export type FairSquareParams = {
  seed: number;
  towerZ: number; towerW: number; towerH: number;
  stone: string; stoneDark: string; mortar: string; roof: string; roofDark: string;
  houses: Partial<TownStreetParams["houses"]>;
  ground: Partial<TownStreetParams["ground"]>;
  fair: boolean;
  /** brightness of the hanging lanterns' glow (0.6 by day, 2 at dusk) */
  glow: number;
  hum: boolean; crackAt: number | null; roofOpen: boolean;
  hook: "empty" | LanternKind; smokeAmount?: unknown;
  /** kite fair dressing: carts, balloons, kites, tents, and past the open +Z end an arch, a Ferris wheel, a carousel, houses */
  kiteFair?: boolean; gateText?: string;
};
export const FAIR_SQUARE: FairSquareParams = {
  seed: 31, towerZ: -46, towerW: 14, towerH: 30,
  stone: "#b8a890", stoneDark: "#857660", mortar: "#4a3e34", roof: "#7a3a2c", roofDark: "#4e241c",
  // guess: warm plaster-and-stone houses with red-brown roofs, so the three flame colours stand out against them
  houses: { sides: ["left", "right"], x: 22, z0: 30, z1: -40, gap: 1.5, width: [12, 16], height: [12, 17],
            wall: "#c9b89c", wallDark: "#9a8a70", roofColor: "#a4503c", roofDark: "#6e3226", window: "#2a2a34", windowLit: "#f0c878", lit: 0.2, trim: "#efe6d6" },
  ground: { stone: "#c8b8a0", stoneDark: "#9e8e78", gap: "#5e5246" },
  fair: true, glow: 0.6, hum: false, crackAt: null, roofOpen: false, hook: "empty",
};

const shadow = <T extends THREE.Object3D>(m: T) => { m.traverse((o) => { o.castShadow = true; o.receiveShadow = true; }); return m; };

/** honeycomb: golden hexagon cells on a dark wax ground (seen through the split roof) */
const honeyTexture = () => {
  const c = document.createElement("canvas"); c.width = c.height = 256;
  const g = c.getContext("2d")!;
  g.fillStyle = "#6a3a0a"; g.fillRect(0, 0, 256, 256);
  const R = 16, h = R * Math.sqrt(3);
  for (let row = -1; row < 256 / h + 1; row++) for (let col = -1; col < 256 / (R * 1.5) + 1; col++) {
    const x = col * R * 1.5, y = row * h + (col % 2 ? h / 2 : 0);
    g.beginPath();
    for (let k = 0; k < 6; k++) g.lineTo(x + Math.cos((k * Math.PI) / 3) * (R - 2), y + Math.sin((k * Math.PI) / 3) * (R - 2));
    g.closePath();
    g.fillStyle = (row * 7 + col * 3) % 5 === 0 ? "#f6c43a" : "#e0961c"; g.fill();
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(2, 2);
  return t;
};

/** a striped awning cloth */
const stripes = (a: string, b: string) => {
  const c = document.createElement("canvas"); c.width = 128; c.height = 8;
  const g = c.getContext("2d")!;
  for (let k = 0; k < 8; k++) { g.fillStyle = k % 2 ? b : a; g.fillRect(k * 16, 0, 16, 8); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  return t;
};

export const buildFairSquare = (scene: THREE.Scene, p: FairSquareParams): Vfx[] => {
  const r = rng(p.seed), fx: Vfx[] = [];
  // ground and the two rows of houses (no kerb, no fire bowls)
  const base: TownStreetParams = {
    seed: p.seed,
    ground: { stone: "#c8b8a0", stoneDark: "#9e8e78", gap: "#5e5246", repeat: 20, sett: 16, ...p.ground },
    houses: { ...FAIR_SQUARE.houses, ...p.houses, depth: 16, roof: [6, 9] } as TownStreetParams["houses"],
    kerb: null, bowls: null,
  };
  buildTownStreet(scene, base);

  const Z = p.towerZ, TW = p.towerW, TH = p.towerH, X = base.houses.x;
  const wallMat = (len: number, hh: number, seed = 2) => rubbleMaterial({ seed: p.seed + seed, light: p.stone, dark: p.stoneDark, mortar: p.mortar, repeat: [len / 14, hh / 14], strength: 3.2, variation: 1.2,
    courses: { rows: 22, width: [1.2, 3.5], rowVar: 0.4, joint: 0.2, round: 0.35, wobble: 0.2 } }).material;
  const dark = new THREE.MeshBasicMaterial({ color: "#0e0a08" });
  const wood = new THREE.MeshStandardMaterial({ color: "#6a4a32", roughness: 0.85 });
  const iron = new THREE.MeshStandardMaterial({ color: "#2a2624", roughness: 0.5, metalness: 0.6 });

  // ---- town wall either side of the tower, closing the square at the back
  const WH = 13, wm = wallMat(X * 2, WH, 5);
  for (const sx of [-1, 1]) {
    const len = X + 8 - TW / 2, m = new THREE.Mesh(new THREE.BoxGeometry(len, WH, 3), wm);
    m.position.set(sx * (TW / 2 + len / 2), WH / 2, Z + 1);
    scene.add(shadow(m));
    for (let x = TW / 2 + 1.4; x < TW / 2 + len; x += 4) { const mer = new THREE.Mesh(new THREE.BoxGeometry(2.2, 2, 3.2), wm); mer.position.set(sx * x, WH + 1, Z + 1); scene.add(shadow(mer)); }
  }

  // ---- the gate tower: body in pieces around the gateway, so the arch is a real opening
  const tm = wallMat(TW, TH, 3), D = TW * 0.85, GW = 6.5, GH = 9;
  const piece = (x0: number, x1: number, y0: number, y1: number) => {
    const m = new THREE.Mesh(new THREE.BoxGeometry(x1 - x0, y1 - y0, D), tm);
    m.position.set((x0 + x1) / 2, (y0 + y1) / 2, Z);
    scene.add(shadow(m));
  };
  piece(-TW / 2, -GW / 2, 0, TH); piece(GW / 2, TW / 2, 0, TH); piece(-GW / 2, GW / 2, GH + GW / 2, TH);
  // arch: a half-disc lintel stone ring over the square opening, dark passage behind, open wooden doors
  const arch = new THREE.Mesh(new THREE.CylinderGeometry(GW / 2, GW / 2, D, 24, 1, false, Math.PI / 2, Math.PI), dark);
  arch.rotation.x = Math.PI / 2; arch.position.set(0, GH, Z);
  const archFill = new THREE.Mesh(new THREE.BoxGeometry(GW, GW / 2, D - 0.1), tm); // stone above the arch curve
  archFill.position.set(0, GH + GW / 4, Z);
  const passage = new THREE.Mesh(new THREE.BoxGeometry(GW, GH, D + 0.02), dark); passage.position.set(0, GH / 2, Z);
  scene.add(archFill, arch, passage);
  const voussoir = new THREE.MeshStandardMaterial({ color: p.stoneDark, roughness: 0.9 });
  for (let k = 0; k <= 8; k++) { // the stones of the arch, slightly proud of the wall
    const a = (k / 8) * Math.PI, v = new THREE.Mesh(new THREE.BoxGeometry(1.1, 0.7, 0.5), voussoir);
    v.position.set(Math.cos(a) * (GW / 2 + 0.45), GH + Math.sin(a) * (GW / 2 + 0.45), Z + D / 2 + 0.2); v.rotation.z = a - Math.PI / 2;
    scene.add(shadow(v));
  }
  for (const sx of [-1, 1]) { // doors swung open against the passage walls
    const d = new THREE.Mesh(new THREE.BoxGeometry(0.4, GH + 1.5, GW / 2), wood);
    d.position.set(sx * (GW / 2 - 0.3), (GH + 1.5) / 2, Z + D / 2 - GW / 4 - 0.2);
    scene.add(shadow(d));
  }
  // slit windows and a string course
  for (const [x, y] of [[-3.5, 16], [3.5, 16], [0, 21.5]]) { const w = new THREE.Mesh(new THREE.BoxGeometry(0.9, 2.6, 0.2), dark); w.position.set(x, y, Z + D / 2 + 0.02); scene.add(w); }
  const course = new THREE.Mesh(new THREE.BoxGeometry(TW + 0.8, 0.7, D + 0.8), voussoir); course.position.set(0, TH - 0.35, Z); scene.add(shadow(course));

  // ---- belfry: four corner piers with open arches, where the hive lives
  const BH = 7, bel = new THREE.Group(); bel.position.set(0, TH, Z);
  for (const [sx, sz] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { const pier = new THREE.Mesh(new THREE.BoxGeometry(2.6, BH, 2.6), tm); pier.position.set(sx * (TW / 2 - 1.3), BH / 2, sz * (D / 2 - 1.3)); bel.add(pier); }
  const inner = new THREE.Mesh(new THREE.BoxGeometry(TW - 2.9, BH, D - 2.9), new THREE.MeshStandardMaterial({ color: "#2a1e16", roughness: 1 }));
  inner.position.y = BH / 2; bel.add(inner);
  // the hive, filling the belfry: a big comb that only shows once the roof is open (and dimly through the arches)
  const hive = new THREE.Mesh(new THREE.BoxGeometry(TW - 3.2, BH - 0.6, D - 3.2), new THREE.MeshStandardMaterial({ map: honeyTexture(), roughness: 0.4, emissive: "#a0600a", emissiveIntensity: 0.25 }));
  hive.position.y = BH / 2 + 0.2; bel.add(hive);
  const cap = new THREE.Mesh(new THREE.BoxGeometry(TW + 0.8, 0.8, D + 0.8), voussoir); cap.position.y = BH + 0.4; bel.add(cap);
  scene.add(shadow(bel));

  // ---- the iron hook under the front eave (the "empty lantern hook")
  const hookY = TH + BH - 1.0, hookZ = Z + D / 2 + 1.6;
  const arm = new THREE.Mesh(new THREE.BoxGeometry(0.25, 0.25, 2.0), iron); arm.position.set(0, hookY, Z + D / 2 + 0.7);
  const brace = new THREE.Mesh(new THREE.BoxGeometry(0.2, 0.2, 1.9), iron); brace.position.set(0, hookY - 0.75, Z + D / 2 + 0.4); brace.rotation.x = -0.75;
  const hook = new THREE.Mesh(new THREE.TorusGeometry(0.3, 0.07, 6, 14, Math.PI * 1.5), iron); hook.position.set(0, hookY - 0.4, hookZ); hook.rotation.y = Math.PI / 2;
  scene.add(shadow(arm), shadow(brace), shadow(hook));
  if (p.hook !== "empty") {
    const l = buildLantern(p.hook, p.seed + 9, { light: p.hook === "smoke" ? 0 : 6, scale: 1.6 });
    l.object.position.set(0, hookY - 0.7 - HANG * 1.6, hookZ);
    scene.add(l.object);
    fx.push(...l.fx);
    if (p.hook === "smoke") {
      const s = lanternSmoke(p.smokeAmount ?? 0.4, p.seed + 10, { pos: [0, l.object.position.y + VENT * 1.6, hookZ], size: 3.2, wind: [0.6, 0.4] });
      scene.add(s.object);
      fx.push(s);
    }
  }

  // ---- pyramid roof in two halves (split along the ridge line front to back), hinged at the eaves
  const RW = TW + 3, RH = 11, roofTex = (() => {
    const c = document.createElement("canvas"); c.width = c.height = 256; const g = c.getContext("2d")!;
    g.fillStyle = p.roofDark; g.fillRect(0, 0, 256, 256);
    for (let y = 0; y < 256; y += 16) for (let x = -(y % 32) / 2; x < 256; x += 16) { g.fillStyle = r() < 0.5 ? p.roof : p.roofDark; g.fillRect(x + 1, y + 1, 14, 13); }
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(3, 3); return t;
  })();
  const roofMat = new THREE.MeshStandardMaterial({ map: roofTex, roughness: 0.85, side: THREE.DoubleSide });
  const half = (sx: number) => {
    // a half pyramid: apex at (0, RH, 0), base corners at x = 0 .. sx * RW / 2
    const h = RW / 2, v = [0, RH, 0, 0, 0, h, sx * h, 0, h, sx * h, 0, -h, 0, 0, -h];
    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.Float32BufferAttribute(v, 3));
    geo.setAttribute("uv", new THREE.Float32BufferAttribute([0.5, 1, 0, 0, 1, 0, 0, 0, 1, 0], 2));
    geo.setIndex(sx > 0 ? [0, 1, 2, 0, 2, 3, 0, 3, 4, 1, 4, 3, 1, 3, 2] : [0, 2, 1, 0, 3, 2, 0, 4, 3, 1, 3, 4, 1, 2, 3]);
    geo.computeVertexNormals();
    const m = new THREE.Mesh(geo, roofMat);
    m.position.x = -sx * h;           // pivot at the outer eave
    const pivot = new THREE.Group(); pivot.position.set(sx * h, TH + BH + 0.8, Z); pivot.add(m);
    scene.add(shadow(pivot));
    return pivot;
  };
  const halves = [half(-1), half(1)];
  const finial = new THREE.Mesh(new THREE.SphereGeometry(0.5, 10, 8), iron); finial.position.set(0, TH + BH + 0.8 + RH + 0.4, Z);
  scene.add(finial);
  // falling roof tiles after the crack
  const tiles = Array.from({ length: 14 }, () => {
    const t = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.18, 0.7), new THREE.MeshStandardMaterial({ color: p.roof, roughness: 0.85 }));
    t.castShadow = true; scene.add(t);
    return { t, vx: (r() - 0.5) * 0.5, vz: 0.15 + r() * 0.35, y0: TH + BH + 2 + r() * 6, x0: (r() - 0.5) * RW * 0.7, spin: (r() - 0.5) * 0.6, delay: r() * 6 };
  });
  const roofBase = TH + BH + 0.8;
  fx.push({
    object: new THREE.Group(),
    update: (f) => {
      const c = p.crackAt;
      const open = p.roofOpen ? 1 : c === null ? 0 : Math.min(1, Math.max(0, (f - c) / 9));
      // swing with a small overshoot and settle
      const ang = open <= 0 ? 0 : 0.62 * (1 - Math.cos(open * Math.PI)) / 2 + (open < 1 ? Math.sin(open * Math.PI) * 0.12 : 0);
      const tremble = (p.hum && open === 0) ? Math.sin(f * 2.9) * 0.004 + Math.sin(f * 4.7) * 0.003 : 0;
      halves[0].rotation.z = ang + tremble; halves[1].rotation.z = -ang - tremble;
      halves[0].position.y = halves[1].position.y = roofBase + (open > 0 ? Math.sin(Math.min(1, open * 2) * Math.PI) * 0.6 : Math.abs(tremble) * 8);
      finial.visible = open === 0;
      inner.visible = open === 0;   // closed: dark louvred belfry (the hum is a mystery); open: the comb shows
      for (const q of tiles) {
        const age = c === null || p.roofOpen ? -1 : f - c - q.delay;
        q.t.visible = age > 0 && age < 50;
        if (!q.t.visible) continue;
        const y = q.y0 + 0.25 * age - 0.025 * age * age;
        q.t.position.set(q.x0 + q.vx * age, Math.max(0.1, y), Z + D / 2 + q.vz * age);
        q.t.rotation.set(q.spin * age, q.spin * age * 0.7, 0);
      }
    },
  });

  if (p.fair) dressFair(scene, p, X, Z, r);
  if (p.kiteFair) dressKiteFair(scene, p, X, r);
  return fx;
};

/** stalls, barrels, crates, lantern strings and bunting */
const dressFair = (scene: THREE.Scene, p: FairSquareParams, X: number, Z: number, r: () => number) => {
  const wood = new THREE.MeshStandardMaterial({ color: "#8a6444", roughness: 0.85 }), woodDark = new THREE.MeshStandardMaterial({ color: "#5a3e2a", roughness: 0.9 });
  const add = (m: THREE.Object3D) => { scene.add(shadow(m)); return m; };
  // stalls along both sides, in front of the houses, facing the middle
  const awnings = [["#c8302a", "#f4ece0"], ["#2f6fb8", "#f4ece0"], ["#e0a826", "#f4ece0"], ["#c8302a", "#e0a826"]];
  const pie = new THREE.MeshStandardMaterial({ color: "#c88a48", roughness: 0.7 }), pieTop = new THREE.MeshStandardMaterial({ color: "#8a2a3a", roughness: 0.6 });
  let k = 0;
  for (const sx of [-1, 1]) for (const z of [16, 0, -16]) {
    const g = new THREE.Group(), [a, b] = awnings[k++ % awnings.length];
    const table = new THREE.Mesh(new THREE.BoxGeometry(3.2, 2.4, 7), wood); table.position.y = 1.2; g.add(table);
    for (const [px, pz] of [[-1.4, -3.3], [-1.4, 3.3], [1.4, -3.3], [1.4, 3.3]]) { const post = new THREE.Mesh(new THREE.BoxGeometry(0.3, 6.6, 0.3), woodDark); post.position.set(px, 3.3, pz); g.add(post); }
    const awn = new THREE.Mesh(new THREE.BoxGeometry(4.4, 0.15, 8), [woodDark, woodDark, new THREE.MeshStandardMaterial({ map: stripes(a, b), roughness: 0.9 }), new THREE.MeshStandardMaterial({ color: a, roughness: 0.9 }), woodDark, woodDark]);
    awn.position.set(0.4, 6.7, 0); awn.rotation.z = -0.22; g.add(awn);
    for (let i = 0; i < 5; i++) { // pies and jars on the table
      const pp = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.6, 0.35, 14), pie); pp.position.set(0.6 - (i % 2) * 1.1, 2.58, -2.6 + i * 1.3); g.add(pp);
      const tp = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.42, 0.05, 14), pieTop); tp.position.set(pp.position.x, 2.78, pp.position.z); g.add(tp);
    }
    g.position.set(sx * (X - 5), 0, z);
    g.rotation.y = sx < 0 ? 0 : Math.PI;
    add(g);
    // a barrel and a stack of crates beside the stall
    const barrel = new THREE.Mesh(new THREE.CylinderGeometry(0.9, 0.9, 2.2, 12), woodDark); barrel.position.set(sx * (X - 5.5), 1.1, z + 5.2); add(barrel);
    const crate = new THREE.Mesh(new THREE.BoxGeometry(1.6, 1.6, 1.6), wood); crate.position.set(sx * (X - 4), 0.8, z - 5.2); crate.rotation.y = r(); add(crate);
    const crate2 = crate.clone(); crate2.position.y = 2.4; crate2.rotation.y = r(); add(crate2);
  }
  // strings across the square, each with lanterns and bunting flags (instanced)
  const strings = [18, 6, -8, -22], perString = 15, kinds = ["red", "blue", "gold"] as const;
  const glowCol: Record<string, string> = { red: "#ff6040", blue: "#5aa8ff", gold: "#ffc848" };
  const lantGeo = new THREE.BoxGeometry(0.7, 0.9, 0.7), capGeo = new THREE.ConeGeometry(0.55, 0.35, 4).rotateY(Math.PI / 4).translate(0, 0.6, 0);
  const lantMats = kinds.map((c) => new THREE.MeshStandardMaterial({ color: glowCol[c], emissive: glowCol[c], emissiveIntensity: p.glow, roughness: 0.4 }));
  const lantIM = lantMats.map((m) => new THREE.InstancedMesh(lantGeo, m, strings.length * perString));
  const capIM = new THREE.InstancedMesh(capGeo, new THREE.MeshStandardMaterial({ color: "#2a2624", roughness: 0.5, metalness: 0.5 }), strings.length * perString);
  const flagGeo = new THREE.BufferGeometry(); flagGeo.setAttribute("position", new THREE.Float32BufferAttribute([-0.5, 0, 0, 0.5, 0, 0, 0, -1.0, 0], 3)); flagGeo.computeVertexNormals();
  const flagCols = ["#c8302a", "#2f6fb8", "#e0a826", "#f4ece0"];
  const flagIM = new THREE.InstancedMesh(flagGeo, new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, roughness: 0.9 }), strings.length * perString * 2);
  const counts = [0, 0, 0]; let nc = 0, nf = 0;
  const M = new THREE.Matrix4(), col = new THREE.Color(), lineMat = new THREE.LineBasicMaterial({ color: "#2a2420" });
  for (const z of strings) {
    const x0 = -X - 1, x1 = X + 1, y0 = 15 + r() * 2, sag = 3.5;
    const yAt = (u: number) => y0 - sag * 4 * u * (1 - u);
    const pts = Array.from({ length: 33 }, (_, i) => new THREE.Vector3(x0 + (x1 - x0) * (i / 32), yAt(i / 32), z));
    scene.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), lineMat));
    for (let i = 0; i < perString; i++) {
      const u = (i + 0.5) / perString, x = x0 + (x1 - x0) * u, y = yAt(u), kind = Math.floor(r() * 3);
      M.makeTranslation(x, y - 1.05, z); lantIM[kind].setMatrixAt(counts[kind]++, M); capIM.setMatrixAt(nc++, M);
      for (const du of [0.33, 0.66]) { // two little flags between this lantern and the next
        const uu = u + du / perString; if (uu > 1) continue;
        M.makeTranslation(x0 + (x1 - x0) * uu, yAt(uu), z); flagIM.setMatrixAt(nf, M); flagIM.setColorAt(nf++, col.set(flagCols[Math.floor(r() * 4)]));
      }
    }
  }
  lantIM.forEach((im, i) => { im.count = counts[i]; im.castShadow = true; scene.add(im); });
  capIM.count = nc; flagIM.count = nf; scene.add(capIM, flagIM);
};

/** kite fair dressing (sneezes, 2026-12-07; zaiyh: "the fair looks too plain", "when you turn around it's an open back"):
 *  along the sides, between the stalls: candy and popcorn carts, balloon bunches, kites hung on the stall posts, striped
 *  tents in the back corners; past the open +Z end: an entrance arch with a painted banner (gateText), a Ferris wheel,
 *  a carousel and a row of houses closing the view. The middle of the square (|x| < 12) is left clear for the action. */
const at = <T extends THREE.Object3D>(o: T, x: number, y: number, z: number) => { o.position.set(x, y, z); return o; };
const dressKiteFair = (scene: THREE.Scene, p: FairSquareParams, X: number, r: () => number) => {
  const mat = (c: string, rough = 0.7, metal = 0) => new THREE.MeshStandardMaterial({ color: c, roughness: rough, metalness: metal });
  const put = <T extends THREE.Object3D>(m: T, x: number, y: number, z: number, ry = 0) => { m.position.set(x, y, z); m.rotation.y = ry; scene.add(shadow(m)); return m; };
  const box = (w: number, h: number, d: number, m: THREE.Material) => new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m);
  const cyl = (r0: number, r1: number, h: number, m: THREE.Material, seg = 16) => new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), m);
  const pal = ["#e84a4a", "#3a8ae8", "#f2d23a", "#5ac85a", "#a86ae8", "#f2803a", "#f6a8c0"];
  const striped = (a: string, b: string, rep = 1) => { const t = stripes(a, b); t.wrapS = THREE.RepeatWrapping; t.repeat.set(rep, 1); return new THREE.MeshStandardMaterial({ map: t, roughness: 0.85 }); };
  // ---- along the sides (x = +-(X - 2.5), between the stalls at z 16, 0, -16)
  for (const sx of [-1, 1]) for (const [i, z] of [8, -8, -24, 26].entries()) {
    const x = sx * (X - 2.6);
    if (i % 2 === 0) { // a candy cart: wheeled box, striped canopy on four poles, jars on top
      const g = new THREE.Group();
      g.add(at(box(3.2, 1.6, 2, mat(pal[(i + (sx > 0 ? 3 : 0)) % 7], 0.6)), 0, 1.5, 0));
      for (const wx of [-1.1, 1.1]) { const w = cyl(0.55, 0.55, 0.25, mat("#2a2624", 0.6), 14); w.rotation.x = Math.PI / 2; w.position.set(wx, 0.55, 1.05); g.add(w); }
      for (const [px, pz] of [[-1.5, -0.9], [1.5, -0.9], [-1.5, 0.9], [1.5, 0.9]]) g.add(at(box(0.12, 2.6, 0.12, mat("#f4f2ee")), px, 3.6, pz));
      const can = new THREE.Mesh(new THREE.ConeGeometry(2.6, 1.2, 4, 1, true), striped("#e84a4a", "#f4f2ee", 2)); can.rotation.y = Math.PI / 4; can.position.y = 5.5; g.add(can);
      for (let k = 0; k < 4; k++) g.add(at(cyl(0.28, 0.28, 0.6, mat(pal[(k + 2) % 7], 0.3)), -1.1 + k * 0.75, 2.6, 0));
      put(g, x, 0, z, sx < 0 ? Math.PI / 2 : -Math.PI / 2);
    } else { // a balloon bunch tied to a post, and a little kite seller's rack
      const post = put(box(0.2, 4.5, 0.2, mat("#6a4a32")), x, 2.25, z);
      void post;
      for (let k = 0; k < 9; k++) {
        const a = k * 2.4, h = 6.4 + (k % 3) * 0.8, bx = x + Math.cos(a) * 0.9, bz = z + Math.sin(a) * 0.9;
        const b = new THREE.Mesh(new THREE.SphereGeometry(0.55, 14, 10), new THREE.MeshStandardMaterial({ color: pal[k % 7], roughness: 0.25, emissive: pal[k % 7], emissiveIntensity: 0.08 }));
        b.scale.set(1, 1.2, 1); put(b, bx, h, bz);
        const s = box(0.03, h - 4.5, 0.03, mat("#f4f2ee")); put(s, (x + bx) / 2, (h + 4.5) / 2, (z + bz) / 2);
      }
    }
  }
  // kites hung on the stall posts (flat diamonds with a tail of bows)
  for (const sx of [-1, 1]) for (const z of [16, 0, -16]) for (const dz of [-3.3, 3.3]) {
    const c = pal[Math.floor(r() * 7)], k = new THREE.Mesh(new THREE.PlaneGeometry(1.3, 1.3), new THREE.MeshStandardMaterial({ color: c, side: THREE.DoubleSide, roughness: 0.8 }));
    k.rotation.set(0, sx < 0 ? Math.PI / 2 : -Math.PI / 2, Math.PI / 4); put(k, sx * (X - 5 - 1.6), 5.4, z + dz, sx < 0 ? Math.PI / 2 : -Math.PI / 2);
    for (let b = 0; b < 3; b++) put(box(0.08, 0.18, 0.35, mat(pal[(b + 2) % 7])), sx * (X - 5 - 1.6), 4.1 - b * 0.45, z + dz);
  }
  // striped tents in the back corners
  for (const [x, z, a, b] of [[-17, -32, "#3a8ae8", "#f4f2ee"], [17, -32, "#e84a4a", "#f2d23a"]] as const) {
    put(cyl(4.2, 4.2, 4.5, striped(a, b, 6), 20), x, 2.25, z);
    put(new THREE.Mesh(new THREE.ConeGeometry(4.8, 3.6, 20), striped(a, b, 6)), x, 6.3, z);
    put(box(0.12, 2.2, 0.12, mat("#6a4a32")), x, 9.2, z); put(box(1.4, 0.8, 0.05, mat(b === "#f4f2ee" ? a : b)), x + 0.75, 9.9, z);
    put(box(2.2, 3.4, 0.2, mat("#2a2420")), x, 1.7, z + 4.15);   // the dark doorway
  }
  // ---- past the open end
  const Z0 = 40;
  // entrance arch: two striped pillars, a beam with the painted banner, flags on top
  const pil = striped("#e84a4a", "#f4f2ee", 1); (pil.map as THREE.Texture).rotation = Math.PI / 2;
  for (const sx of [-1, 1]) { put(box(1.8, 14, 1.8, pil), sx * 13, 7, Z0); put(new THREE.Mesh(new THREE.ConeGeometry(1.6, 2.4, 4), mat("#f2d23a", 0.5)), sx * 13, 15.2, Z0, Math.PI / 4); }
  const bc = document.createElement("canvas"); bc.width = 1024; bc.height = 160; const g2 = bc.getContext("2d")!;
  g2.fillStyle = "#2f6fb8"; g2.fillRect(0, 0, 1024, 160); g2.fillStyle = "#f2d23a"; g2.fillRect(0, 0, 1024, 12); g2.fillRect(0, 148, 1024, 12);
  g2.fillStyle = "#ffffff"; g2.font = "bold 92px sans-serif"; g2.textAlign = "center"; g2.textBaseline = "middle"; g2.fillText(p.gateText ?? "WELCOME TO THE FAIR", 512, 84);
  const bt = new THREE.CanvasTexture(bc); bt.colorSpace = THREE.SRGBColorSpace;
  const beam = box(26, 3.2, 0.8, mat("#2f6fb8")); (beam.material as THREE.MeshStandardMaterial).map = bt;
  put(beam, 0, 12.4, Z0, Math.PI);   // the painted face toward the square (-Z side reads left to right)
  for (let k = 0; k < 13; k++) { const f = new THREE.Mesh(new THREE.ConeGeometry(0.45, 1.1, 3), mat(pal[k % 7], 0.8)); f.rotation.x = Math.PI; put(f, -12 + k * 2, 10.2, Z0 - 0.5); }
  // Ferris wheel
  const W = new THREE.Group(), R = 15, CY = 19, steel = mat("#f4f2ee", 0.4, 0.3), red = mat("#e84a4a", 0.5);
  for (const dz of [-1.3, 1.3]) { const ring = new THREE.Mesh(new THREE.TorusGeometry(R, 0.32, 8, 64), steel); ring.position.z = dz; W.add(ring);
    const inner = new THREE.Mesh(new THREE.TorusGeometry(R * 0.55, 0.22, 8, 48), steel); inner.position.z = dz; W.add(inner); }
  for (let k = 0; k < 16; k++) {
    const a = (k / 16) * Math.PI * 2, sp = box(0.22, R, 0.22, steel); sp.position.set(Math.cos(a) * R / 2, Math.sin(a) * R / 2, 0); sp.rotation.z = a - Math.PI / 2; W.add(sp);
    const gx = Math.cos(a) * R, gy = Math.sin(a) * R, gnd = new THREE.Group();
    gnd.add(at(box(2.0, 1.5, 2.0, mat(pal[k % 7], 0.5)), 0, -1.4, 0));
    gnd.add(at(box(2.3, 0.25, 2.3, mat("#f4f2ee", 0.5)), 0, -0.45, 0));
    gnd.position.set(gx, gy, 0); W.add(gnd);
  }
  const hub = cyl(1.1, 1.1, 3.2, red); hub.rotation.x = Math.PI / 2; W.add(hub);
  put(W, 16, CY, 74);
  for (const dz of [-2.4, 2.4]) for (const sx of [-1, 1]) { const leg = box(0.7, CY / Math.cos(0.32) + 1, 0.7, red); leg.rotation.z = sx * 0.32; put(leg, 16 + sx * Math.tan(0.32) * CY / 2, CY / 2, 74 + dz); }
  put(box(12, 1.2, 7, mat("#8a6444")), 16, 0.6, 74);
  // carousel
  const C = new THREE.Group();
  C.add(at(cyl(7, 7, 1.2, mat("#f2d23a", 0.5), 32), 0, 0.6, 0));
  C.add(at(cyl(0.6, 0.6, 7, mat("#d8a838", 0.3, 0.6)), 0, 4.7, 0));
  C.add(at(new THREE.Mesh(new THREE.ConeGeometry(8, 3.8, 24), striped("#e84a4a", "#f4f2ee", 8)), 0, 10.1, 0));
  C.add(at(cyl(8, 8, 0.9, mat("#2f6fb8", 0.5), 32), 0, 7.9, 0));
  for (let k = 0; k < 8; k++) {
    const a = (k / 8) * Math.PI * 2, x = Math.cos(a) * 5, z = Math.sin(a) * 5;
    C.add(at(cyl(0.1, 0.1, 6.6, mat("#d8a838", 0.3, 0.6), 8), x, 4.5, z));
    const h = new THREE.Group(); const hc = pal[k % 7] === "#f2d23a" ? "#f4f2ee" : pal[k % 7];
    h.add(at(box(0.8, 1.0, 2.2, mat(hc, 0.4)), 0, 0, 0), at(box(0.6, 1.0, 0.6, mat(hc, 0.4)), 0, 0.8, 1.0));
    for (const lz of [-0.8, 0.8]) h.add(at(box(0.25, 1.0, 0.25, mat(hc, 0.4)), 0, -0.9, lz));
    h.position.set(x, 2.8 + (k % 2) * 0.8, z); h.rotation.y = -a; C.add(h);
  }
  put(C, -17, 0, 60);
  // a row of houses closing the view, and trees in front of them
  for (let x = -70; x < 70; ) {
    const w = 11 + r() * 6, h = 11 + r() * 8, c = ["#c9b89c", "#d8c8a8", "#b89a7a", "#c8a890", "#d0c0b0"][Math.floor(r() * 5)];
    const wc = document.createElement("canvas"); wc.width = 64; wc.height = 64; const gw = wc.getContext("2d")!;
    gw.fillStyle = c; gw.fillRect(0, 0, 64, 64); gw.fillStyle = "#2a2a34"; for (let yy = 10; yy < 56; yy += 22) for (let xx = 8; xx < 56; xx += 20) gw.fillRect(xx, yy, 9, 12);
    const wt = new THREE.CanvasTexture(wc); wt.colorSpace = THREE.SRGBColorSpace; wt.wrapS = wt.wrapT = THREE.RepeatWrapping; wt.repeat.set(Math.round(w / 6), Math.round(h / 6));
    put(box(w, h, 10, new THREE.MeshStandardMaterial({ map: wt, roughness: 0.9 })), x + w / 2, h / 2, 100);
    const roof = box(w + 0.6, 1.0, 8.4, mat(["#a4503c", "#6e3226", "#8a4a3a"][Math.floor(r() * 3)], 0.8));
    roof.rotation.x = 0.5; put(roof, x + w / 2, h + 1.9, 97.6); const roof2 = roof.clone(); roof2.rotation.x = -0.5; put(roof2, x + w / 2, h + 1.9, 102.4);
    x += w + 1;
  }
  for (let k = 0; k < 14; k++) {
    const x = -60 + k * 9 + r() * 3, z = 88 + r() * 4;
    if (Math.abs(x - 16) < 10 || Math.abs(x + 17) < 9) continue;
    put(cyl(0.45, 0.55, 3, mat("#6a4a32")), x, 1.5, z);
    put(new THREE.Mesh(new THREE.IcosahedronGeometry(2.6 + r(), 1), mat(["#4a9a3a", "#3a8a3a", "#5aa83a"][k % 3], 0.9)), x, 5.2, z);
  }
  // a ring of green hills all round, so a sideways or high view (the tower ledge) ends in land, not an empty horizon
  for (let k = 0; k < 16; k++) {
    const a = (k / 16) * Math.PI * 2 + r() * 0.2, R = 130 + r() * 25, s = 42 + r() * 16;
    const hill = new THREE.Mesh(new THREE.SphereGeometry(s, 10, 6, 0, Math.PI * 2, 0, Math.PI / 2), mat(["#5a8a3a", "#4a7a34", "#6a9a42"][k % 3], 1));
    hill.scale.set(1.3, 0.9 + r() * 0.3, 0.8); hill.rotation.y = a; put(hill, Math.sin(a) * R, -2, Math.cos(a) * R);
  }
};

/** defaults merged with a shot's setParams */
export const fairSquare = (scene: THREE.Scene, q: Partial<FairSquareParams>) => buildFairSquare(scene, { ...FAIR_SQUARE, ...q, houses: { ...FAIR_SQUARE.houses, ...q.houses }, ground: { ...FAIR_SQUARE.ground, ...q.ground } });
