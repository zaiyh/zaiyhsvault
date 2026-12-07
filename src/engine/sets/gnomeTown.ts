// Two sets for "gnomes" (2026-12-07), kept for later videos:
//
// gardenLane: a curving lane of cottages with front lawns, low picket fences, flower beds and stone garden paths, and a
//   garden gnome ornament in every garden, all of them turned to face one spot: the hero's garden (Flossie's spot, FLOSSIE
//   below). The hero's plot is centred on x = 0 behind the fence at z = 4.8; its cottage front is at z = -15.7; Flossie's spot is (2.2, -5.5). The lane runs
//   along x in front (centre z = 12 + 0.004 x^2, so it bends toward the camera at the ends); a second row of gardens faces
//   it at +z for reverse shots. Keep actors in the hero's garden inside x -7..7, z -13..3 (beds at z 2.6..4.2, x 2.7..7.7 and -7.7..-2.7).
//   setParams: gnomes "asleep" | "awake" | "none" (the ornaments' eyes), noGnome [plot numbers -4..4, s-4..s4] to leave
//   empty (a named gnome actor stands there), night (windows lit, a moon-blue look is the shot's own).
//
// summerFair: the town's summer fair on a village green (zaiyh: "hefty changes" from fairSquare: no tower, no town wall,
//   no cobbles). Grass with gravel paths, a big three-tier fountain in the middle (basin rim radius 5.6, rim top y 1.6:
//   an actor on the rim at (0, 5.6) needs lift 1.6), a white bandstand closing the back (-z) with the mayor's stage beside
//   it, half-timbered thatched houses round the edge, a pie stall, a tomato stall and a lemonade stand along the sides
//   (x = +-17), hay bales and picnic tables, summer bunting and string lights. The green inside |x| < 11, -14 < z < 16 is
//   clear apart from the fountain.
//   setParams: tomatoes (0..1: red splats over the ground, stalls and fountain), quiet (no bunting flutter, not used yet).
import * as THREE from "three";
import { rng } from "../core/rng";

export const FLOSSIE: [number, number] = [2.2, -5.5];   // mid-lawn: cameras inside the fence (z < 4.5) get ~10 studs
const laneZ = (x: number) => 12 + 0.004 * x * x;

// ---------------------------------------------------------------- kit
const mats = new Map<string, THREE.MeshStandardMaterial>();
const M = (color: string, rough = 0.8, metal = 0) => { const k = `${color}${rough}${metal}`; let m = mats.get(k); if (!m) { m = new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: metal }); mats.set(k, m); } return m; };
const glowM = (color: string, k = 1.2) => new THREE.MeshStandardMaterial({ color, emissive: new THREE.Color(color), emissiveIntensity: k, roughness: 0.5 });
const shade = (hex: string, k: number) => "#" + new THREE.Color(hex).multiplyScalar(k).getHexString();
const sh = <T extends THREE.Object3D>(o: T) => { o.traverse((m) => { m.castShadow = true; m.receiveShadow = true; }); return o; };
/** box with its base at y */
const box = (p: THREE.Object3D, w: number, h: number, d: number, m: THREE.Material | THREE.Material[], x: number, y: number, z: number, ry = 0) => {
  const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y + h / 2, z); o.rotation.y = ry; p.add(sh(o)); return o;
};
const cyl = (p: THREE.Object3D, r0: number, r1: number, h: number, m: THREE.Material, x: number, y: number, z: number, seg = 16) => {
  const o = new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), m); o.position.set(x, y + h / 2, z); p.add(sh(o)); return o;
};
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
  for (let i = 0; i < 30; i++) { g.fillStyle = ["#f6f4ee", "#f2d23a", "#f6a8c0"][i % 3]; g.beginPath(); g.arc(r() * 256, r() * 256, 1.6, 0, Math.PI * 2); g.fill(); }   // daisies
}, [rep, rep]);
const gravelTex = (c1: string, seed: number, rep: [number, number]) => tex(256, 256, (g) => {
  const r = rng(seed); g.fillStyle = c1; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 2600; i++) { g.fillStyle = shade(c1, 0.65 + r() * 0.6); g.beginPath(); g.ellipse(r() * 256, r() * 256, 1 + r() * 2.4, 1 + r() * 1.8, r() * 3, 0, Math.PI * 2); g.fill(); }
}, rep);
const flat = (scene: THREE.Object3D, w: number, d: number, m: THREE.Material, x: number, y: number, z: number, ry = 0) => {
  const o = new THREE.Mesh(new THREE.PlaneGeometry(w, d), m); o.rotation.set(-Math.PI / 2, 0, ry); o.position.set(x, y, z); o.receiveShadow = true; scene.add(o); return o;
};
/** a gable roof (triangular prism) along local x, eaves at y0 */
const gable = (p: THREE.Object3D, w: number, d: number, rh: number, m: THREE.Material, y0: number, over = 0.7) => {
  const s = new THREE.Shape(); s.moveTo(-d / 2 - over, 0); s.lineTo(d / 2 + over, 0); s.lineTo(0, rh); s.closePath();
  const geo = new THREE.ExtrudeGeometry(s, { depth: w + over * 2, bevelEnabled: false }); geo.translate(0, 0, -(w + over * 2) / 2); geo.rotateY(Math.PI / 2);
  const o = new THREE.Mesh(geo, m); o.position.y = y0; p.add(sh(o)); return o;
};
const tree = (scene: THREE.Object3D, x: number, z: number, s: number, r: () => number, leaf: string) => {
  const g = grp(scene, x, z); cyl(g, 0.45 * s, 0.6 * s, 4 * s, M("#6a4a32", 0.9), 0, 0, 0, 8);
  for (let k = 0; k < 4; k++) { const b = new THREE.Mesh(new THREE.IcosahedronGeometry((2.2 + r() * 0.9) * s, 1), M(shade(leaf, 0.85 + r() * 0.3), 0.9)); b.position.set((r() - 0.5) * 2.4 * s, (5.2 + r() * 1.6) * s, (r() - 0.5) * 2.4 * s); g.add(sh(b)); }
};
const hills = (scene: THREE.Object3D, r: () => number, R0 = 150) => {
  for (let k = 0; k < 18; k++) {
    const a = (k / 18) * Math.PI * 2 + r() * 0.2, R = R0 + r() * 30, s = 46 + r() * 18;
    const h = new THREE.Mesh(new THREE.SphereGeometry(s, 12, 6, 0, Math.PI * 2, 0, Math.PI / 2), M(["#6a9a42", "#5a8a3a", "#7aa84a"][k % 3], 1));
    h.scale.set(1.3, 0.75 + r() * 0.3, 0.8); h.rotation.y = a; h.position.set(Math.sin(a) * R, -2, Math.cos(a) * R); scene.add(h);
  }
};
const bigGround = (scene: THREE.Object3D, m: THREE.Material) => { flat(scene, 600, 600, m, 0, 0, 0); };

// ---------------------------------------------------------------- the garden gnome ornament (about 2.4 tall, faces +z)
const gnomeFace = (eyes: "asleep" | "awake", skin: string) => tex(64, 64, (g) => {
  g.fillStyle = skin; g.fillRect(0, 0, 64, 64);
  g.strokeStyle = "#1a1210"; g.fillStyle = "#1a1210"; g.lineWidth = 3.5; g.lineCap = "round";
  for (const x of [20, 44]) { if (eyes === "asleep") { g.beginPath(); g.arc(x, 24, 6, 0.15 * Math.PI, 0.85 * Math.PI); g.stroke(); } else { g.beginPath(); g.arc(x, 26, 4.5, 0, Math.PI * 2); g.fill(); } }
  g.fillStyle = "rgba(230,110,110,0.55)"; for (const x of [12, 52]) { g.beginPath(); g.arc(x, 38, 5, 0, Math.PI * 2); g.fill(); }
});
export const gnomeOrnament = (p: THREE.Object3D, x: number, z: number, yaw: number, seed: number, eyes: "asleep" | "awake" = "asleep", held?: "lantern" | "shovel" | "sword" | "fishing") => {
  const r = rng(seed), g = grp(p, x, z, yaw);
  const HAT = ["#d8261e", "#d8261e", "#2a4ab8", "#3a8a3a", "#e83a5a", "#f28a1a"], TUN = ["#2a5ad8", "#3a9a4a", "#8a2a8a", "#d8a020", "#2a8a8a", "#c8302a"];
  const gl = (c: string) => M(c, 0.32, 0.05), skin = ["#f2c6a4", "#e8b48e", "#f0c09a"][Math.floor(r() * 3)];
  const hat = HAT[Math.floor(r() * HAT.length)], tun = TUN[Math.floor(r() * TUN.length)];
  for (const sx of [-1, 1]) { box(g, 0.42, 0.3, 0.6, gl("#4a2a16"), sx * 0.24, 0, 0.06); box(g, 0.38, 0.45, 0.4, gl(["#3a8a3a", "#6a4a2a", "#2a2a5a"][seed % 3]), sx * 0.24, 0.3, 0); }
  box(g, 1.0, 0.85, 0.7, gl(tun), 0, 0.72, 0); box(g, 1.04, 0.14, 0.74, gl("#2a1a12"), 0, 0.95, 0);
  for (const sx of [-1, 1]) box(g, 0.28, 0.7, 0.32, gl(tun), sx * 0.64, 0.85, 0.05);
  const headM = [gl(skin), gl(skin), gl(skin), gl(skin), new THREE.MeshStandardMaterial({ map: gnomeFace(eyes, skin), roughness: 0.32 }), gl(skin)];
  box(g, 0.72, 0.62, 0.62, headM, 0, 1.57, 0);
  const nose = new THREE.Mesh(new THREE.SphereGeometry(0.11, 10, 8), gl(shade(skin, 0.92))); nose.position.set(0, 1.82, 0.34); g.add(sh(nose));
  const beard = new THREE.Mesh(new THREE.ConeGeometry(0.46, 0.95, 4).rotateX(Math.PI).rotateY(Math.PI / 4), gl("#f6f4f0")); beard.scale.set(1, 1, 0.45); beard.position.set(0, 1.35, 0.33); g.add(sh(beard));
  const hc = new THREE.Mesh(new THREE.ConeGeometry(0.48, 1.25, 14), gl(hat)); hc.position.set(0, 2.78, -0.04); hc.rotation.x = (r() - 0.5) * 0.25 - (r() < 0.3 ? 0.3 : 0); g.add(sh(hc));
  cyl(g, 0.5, 0.5, 0.12, gl(shade(hat, 0.7)), 0, 2.14, -0.02);
  if (held === "lantern") { box(g, 0.05, 0.3, 0.05, M("#2a2624", 0.4, 0.6), -0.66, 0.4, 0.3); box(g, 0.3, 0.38, 0.3, glowM("#ffc848", 0.9), -0.66, 0.06, 0.3); }
  if (held === "shovel") { box(g, 0.07, 2.0, 0.07, M("#a8784a"), 0.7, 0, 0.3); box(g, 0.42, 0.5, 0.05, M("#9aa0a8", 0.35, 0.7), 0.7, -0.05, 0.3); }
  if (held === "sword") { box(g, 0.1, 1.5, 0.04, M("#d8dce2", 0.2, 0.85), -0.66, 1.15, 0.3); box(g, 0.45, 0.07, 0.1, M("#e0b030", 0.3, 0.7), -0.66, 1.1, 0.3); }
  if (held === "fishing") { const rod = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 2.6, 6), M("#6a4a2a")); rod.position.set(0.66, 1.6, 0.8); rod.rotation.x = 0.8; g.add(sh(rod)); }
  return g;
};

// ---------------------------------------------------------------- cottages
type House = { wall: string; roof: string; door: string; trim: string; shutter: string };
const COTTAGES: House[] = [
  { wall: "#f2e6c8", roof: "#b8543a", door: "#2a6ab8", trim: "#f8f6f0", shutter: "#3a8a5a" }, { wall: "#cfe6d8", roof: "#5a5e6a", door: "#d8a020", trim: "#f8f6f0", shutter: "#2a5a8a" },
  { wall: "#f6d2b8", roof: "#8a3a2a", door: "#3a8a5a", trim: "#fbf3e6", shutter: "#8a4a6a" }, { wall: "#cfe0f2", roof: "#a8483a", door: "#c8302a", trim: "#ffffff", shutter: "#2a4a7a" },
  { wall: "#f6eaa8", roof: "#4a5a4a", door: "#6a3a8a", trim: "#fbf8ec", shutter: "#3a6a8a" }, { wall: "#e2d4ee", roof: "#7a4a3a", door: "#2a8a8a", trim: "#ffffff", shutter: "#6a4a8a" },
];
const HERO: House = { wall: "#f8f6f0", roof: "#c0604a", door: "#f2559a", trim: "#ffffff", shutter: "#f28ab8" };   // Flossie's pink on the hero's door
const cottage = (p: THREE.Object3D, x: number, z: number, ry: number, h: House, seed: number, night: boolean) => {
  const r = rng(seed), g = grp(p, x, z, ry), W = 12, D = 9, H = 7;
  const wallT = tex(128, 128, (c) => { c.fillStyle = h.wall; c.fillRect(0, 0, 128, 128); speck(c, 128, 128, r, 900, 0.05); c.fillStyle = "rgba(0,0,0,0.12)"; c.fillRect(0, 118, 128, 10); }, [2, 1]);
  const wm = new THREE.MeshStandardMaterial({ map: wallT, roughness: 0.9 });
  box(g, W, H, D, wm, 0, 0, -D / 2);
  box(g, W + 0.3, 0.8, D + 0.3, M(shade(h.wall, 0.7), 0.9), 0, 0, -D / 2);                                   // plinth
  const roofT = tex(128, 128, (c) => { c.fillStyle = shade(h.roof, 0.75); c.fillRect(0, 0, 128, 128); for (let y = 0; y < 128; y += 12) for (let xx = -(y % 24) / 2; xx < 128; xx += 12) { c.fillStyle = shade(h.roof, 0.85 + r() * 0.3); c.fillRect(xx + 1, y + 1, 10, 10); } }, [4, 2]);
  gable(g, W, D, 4.6, new THREE.MeshStandardMaterial({ map: roofT, roughness: 0.85 }), H, 0.8).position.z = -D / 2;
  box(g, 1.3, 3.5, 1.3, M("#a8604a", 0.9), W / 2 - 2.5, H + 1.2, -D / 2 - 1.2); box(g, 1.5, 0.3, 1.5, M("#6a3a2a", 0.9), W / 2 - 2.5, H + 4.7, -D / 2 - 1.2);   // chimney
  // door with a little porch roof, two windows with shutters and flower boxes, a round window in the gable
  box(g, 2.2, 3.9, 0.2, M(h.door, 0.5), 0, 0.8, 0.05); box(g, 2.6, 0.25, 0.3, M(h.trim, 0.6), 0, 4.7, 0.1); S(g, 0.12, M("#d8a838", 0.3, 0.7), 0.75, 2.6, 0.2);
  const porch = gable(grp(g, 0, 0.8), 3.4, 1.6, 0.9, M(h.roof, 0.8), 4.0, 0.15); porch.position.z = 0.6;
  const winM = night ? glowM("#ffd890", 0.7) : new THREE.MeshStandardMaterial({ color: "#9ac8e8", roughness: 0.1, metalness: 0.3 });
  for (const sx of [-1, 1]) {
    const wx = sx * 3.6; box(g, 2.2, 2.2, 0.1, winM, wx, 2.6, 0.02); box(g, 2.5, 0.22, 0.25, M(h.trim, 0.6), wx, 4.8, 0.08); box(g, 2.5, 0.22, 0.3, M(h.trim, 0.6), wx, 2.4, 0.1);
    box(g, 0.12, 2.2, 0.12, M(h.trim, 0.6), wx, 2.6, 0.08); box(g, 2.2, 0.12, 0.12, M(h.trim, 0.6), wx, 3.64, 0.08);
    for (const s2 of [-1, 1]) box(g, 0.8, 2.4, 0.12, M(h.shutter, 0.7), wx + s2 * 1.55, 2.5, 0.1);
    box(g, 2.4, 0.5, 0.6, M("#8a5a3a", 0.8), wx, 1.85, 0.4);
    for (let k = 0; k < 6; k++) S(g, 0.2, M(["#e84a6a", "#f2d23a", "#f6f4ee", "#a86ae8"][(k + seed) % 4], 0.6), wx - 1 + k * 0.4, 2.45, 0.45);
  }
  const rw = new THREE.Mesh(new THREE.CircleGeometry(0.7, 20), winM); rw.position.set(0, H + 1.6, 0.03); g.add(rw);
  return g;
};
const S = (p: THREE.Object3D, rad: number, m: THREE.Material, x: number, y: number, z: number) => { const o = new THREE.Mesh(new THREE.SphereGeometry(rad, 10, 8), m); o.position.set(x, y, z); p.add(sh(o)); return o; };

/** a run of white pickets along local x from x0 to x1 (gaps where gate) */
const pickets = (p: THREE.Object3D, x0: number, x1: number, color: string, gate?: [number, number]) => {
  const m = M(color, 0.6), n = Math.floor((x1 - x0) / 0.55);
  const geo = new THREE.BoxGeometry(0.28, 1.7, 0.12), tip = new THREE.ConeGeometry(0.2, 0.3, 4).rotateY(Math.PI / 4);
  const im = new THREE.InstancedMesh(geo, m, n), it = new THREE.InstancedMesh(tip, m, n), Mx = new THREE.Matrix4(); let k = 0;
  for (let i = 0; i < n; i++) { const x = x0 + 0.25 + i * 0.55; if (gate && x > gate[0] && x < gate[1]) continue; Mx.makeTranslation(x, 0.85, 0); im.setMatrixAt(k, Mx); Mx.makeTranslation(x, 1.85, 0); it.setMatrixAt(k++, Mx); }
  im.count = it.count = k; im.castShadow = it.castShadow = true; p.add(im, it);
  for (const y of [0.5, 1.35]) { if (gate) { box(p, gate[0] - x0, 0.14, 0.1, m, (x0 + gate[0]) / 2, y, -0.1); box(p, x1 - gate[1], 0.14, 0.1, m, (gate[1] + x1) / 2, y, -0.1); } else box(p, x1 - x0, 0.14, 0.1, m, (x0 + x1) / 2, y, -0.1); }
};
const flowerBed = (p: THREE.Object3D, x: number, z: number, w: number, d: number, r: () => number, ry = 0) => {
  const g = grp(p, x, z, ry); box(g, w, 0.35, d, M("#5a3a22", 0.95), 0, 0, 0);
  const cols = ["#e84a6a", "#f2d23a", "#f6f4ee", "#a86ae8", "#f2803a", "#f6a8c0", "#4a8ae8"];
  const n = Math.floor(w * d * 3), stem = new THREE.InstancedMesh(new THREE.BoxGeometry(0.07, 0.6, 0.07), M("#4a8a3a"), n), head = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(0.2, 0), M("#ffffff", 0.6), n);
  const Mx = new THREE.Matrix4(), c = new THREE.Color();
  for (let i = 0; i < n; i++) { const fx = (r() - 0.5) * (w - 0.3), fz = (r() - 0.5) * (d - 0.3), h = 0.5 + r() * 0.5; Mx.makeTranslation(fx, 0.35 + h / 2, fz); stem.setMatrixAt(i, Mx); Mx.makeTranslation(fx, 0.35 + h, fz); head.setMatrixAt(i, Mx); head.setColorAt(i, c.set(cols[Math.floor(r() * cols.length)])); }
  stem.castShadow = head.castShadow = true; g.add(stem, head);
  for (let i = 0; i < Math.floor(w); i++) S(g, 0.35, M("#3a7a32", 0.85), -w / 2 + 0.5 + i, 0.5, d / 2 - 0.25);   // leafy edge
};
const hedge = (p: THREE.Object3D, x: number, z: number, len: number, ry: number) => {
  const g = grp(p, x, z, ry); box(g, len, 1.8, 1.2, M("#3a7a32", 0.95), 0, 0, 0);
  for (let i = 0; i < len / 0.8; i++) S(g, 0.45, M(i % 2 ? "#4a8a3a" : "#357030", 0.95), -len / 2 + 0.4 + i * 0.8, 1.75, 0);
};
/** 3D lawn detail (2026-12-07, gnomes storyboard detail 40/100: flat lawns read as plain green): grass tufts, clover
 *  and daisies scattered over [x0,x1] x [z0,z1] at `per` per square stud, except where skip(x, z) */
const lawnDetail = (scene: THREE.Object3D, x0: number, x1: number, z0: number, z1: number, per: number, base: string, r: () => number, skip: (x: number, z: number) => boolean) => {
  const n = Math.floor((x1 - x0) * (z1 - z0) * per), Mx = new THREE.Matrix4(), Q = new THREE.Quaternion(), V = new THREE.Vector3(), Sc = new THREE.Vector3(), c = new THREE.Color(), up = new THREE.Vector3(0, 1, 0);
  const blade = new THREE.ConeGeometry(0.09, 0.55, 3); blade.translate(0, 0.27, 0);
  const tuft = new THREE.InstancedMesh(blade, new THREE.MeshStandardMaterial({ roughness: 0.9 }), n * 3);
  const dots = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(0.11, 0), new THREE.MeshStandardMaterial({ roughness: 0.7 }), n);
  let k = 0, d = 0;
  for (let i = 0; i < n; i++) {
    const x = x0 + r() * (x1 - x0), z = z0 + r() * (z1 - z0); if (skip(x, z)) continue;
    const tone = 0.7 + r() * 0.6;
    for (let b = 0; b < 3; b++) {   // a tuft: three blades leaning out
      Q.setFromAxisAngle(V.set(r() - 0.5, 0, r() - 0.5).normalize(), 0.15 + r() * 0.35).multiply(new THREE.Quaternion().setFromAxisAngle(up, r() * 6.3));
      const s = 0.7 + r() * 0.8; Mx.compose(V.set(x + (r() - 0.5) * 0.3, 0, z + (r() - 0.5) * 0.3), Q, Sc.set(s, s, s)); tuft.setMatrixAt(k, Mx); tuft.setColorAt(k++, c.set(base).multiplyScalar(tone * (0.85 + b * 0.12)));
    }
    if (r() < 0.35) { const col = r() < 0.55 ? "#f6f4ee" : r() < 0.6 ? "#f2d23a" : "#c890e0"; Mx.makeTranslation(x + 0.2, 0.1 + r() * 0.15, z - 0.1); dots.setMatrixAt(d, Mx); dots.setColorAt(d++, c.set(col)); }
  }
  tuft.count = k; dots.count = d; tuft.receiveShadow = dots.receiveShadow = true; scene.add(tuft, dots);
};

// ---------------------------------------------------------------- garden lane
export type GardenLaneParams = { seed?: number; gnomes?: "asleep" | "awake" | "none"; noGnome?: (number | string)[]; night?: boolean };
export const buildGardenLane = (scene: THREE.Scene, p: GardenLaneParams) => {
  mats.clear();
  const r = rng(p.seed ?? 53), night = !!p.night, eyes = p.gnomes === "awake" ? "awake" : "asleep";
  bigGround(scene, new THREE.MeshStandardMaterial({ map: grassTex("#5a9a3a", 7, 120), roughness: 0.95 }));
  lawnDetail(scene, -75, 75, -32, 45, 2.2, "#5a9a3a", rng((p.seed ?? 53) + 1), (x, z) => Math.abs(z - laneZ(x)) < 7.6 || Math.abs(((x + 8.5) % 17 + 17) % 17 - 8.5 - 0.25) < 1.3);   // not on the road or the stone garden paths
  // the lane: a bent strip with kerbs and pavements
  const strip = (w: number, y: number, m: THREE.Material, off = 0) => {
    const geo = new THREE.PlaneGeometry(240, w, 120, 1); geo.rotateX(-Math.PI / 2);
    const pos = geo.attributes.position as THREE.BufferAttribute;
    for (let i = 0; i < pos.count; i++) pos.setZ(i, pos.getZ(i) + laneZ(pos.getX(i)) + off);
    geo.computeVertexNormals(); const o = new THREE.Mesh(geo, m); o.position.y = y; o.receiveShadow = true; scene.add(o);
  };
  strip(9, 0.04, new THREE.MeshStandardMaterial({ map: gravelTex("#6a6a70", 3, [60, 2]), roughness: 0.9 }));
  for (const s of [-1, 1]) { strip(2.6, 0.12, new THREE.MeshStandardMaterial({ map: gravelTex("#c8c0b0", 5, [80, 1]), roughness: 0.9 }), s * 5.8); strip(0.4, 0.14, M("#e8e4dc", 0.7), s * 4.6); }
  // two rows of gardens: n = -4..4 at -z (north, facing the lane, the hero's at 0) and s-4..s4 at +z
  const skip = new Set((p.noGnome ?? []).map(String));
  const props: [string, number][] = [["lantern", -1], ["shovel", 1], ["sword", -2], ["fishing", 2]];
  for (const side of [-1, 1]) for (let n = -4; n <= 4; n++) {
    const x = n * 17, zl = laneZ(x), zf = zl + side * 7.2, hero = side < 0 && n === 0, ry = side < 0 ? 0 : Math.PI;
    const plot = grp(scene, x, zf, ry + (side < 0 ? -1 : 1) * Math.atan(0.008 * x) * 0);   // fence line, local +z toward the lane
    pickets(plot, -8.2, 8.2, hero ? "#f8f6f0" : ["#f8f6f0", "#e8dcc0", "#cfe0e8", "#f8f6f0"][Math.abs(n + side) % 4], [-1.4, 1.4]);
    for (const sx of [-1, 1]) box(plot, 0.4, 2.2, 0.4, M("#f8f6f0", 0.6), sx * 1.6, 0, 0);
    // the garden: path from the gate to the door, beds along the fence and the house, hedges on the plot lines
    const back = 20.5;
    const path = grp(plot, 0, -back / 2 + 0.2);
    for (let k = 0; k < 11; k++) { const sl = new THREE.Mesh(new THREE.CylinderGeometry(0.85 + (k % 3) * 0.08, 0.9, 0.12, 7), M(["#c8c0b0", "#b8b0a0", "#d0c8b8"][k % 3], 0.9)); sl.position.set((k % 2 ? 0.25 : -0.25), 0.06, back / 2 - 1.3 - k * 1.8); sl.rotation.y = k; path.add(sh(sl)); }
    flowerBed(plot, -5.2, -1.4, 5, 1.6, r); flowerBed(plot, 5.2, -1.4, 5, 1.6, r);
    flowerBed(plot, -6.3, -back + 1.6, 2.6, 1.4, r); flowerBed(plot, 6.3, -back + 1.6, 2.6, 1.4, r);
    hedge(plot, -8.5, -back / 2 - 0.6, back - 1.5, Math.PI / 2); if (n === 4 || side > 0) hedge(plot, 8.5, -back / 2 - 0.6, back - 1.5, Math.PI / 2);
    cottage(plot, 0, -back, 0, hero ? HERO : COTTAGES[(n + 4 + (side > 0 ? 3 : 0)) % COTTAGES.length], 900 + n * 7 + side * 3, night);
    if (!hero && n % 2 === 0) { const mb = grp(plot, 2.6, 0.4); box(mb, 0.18, 2.4, 0.18, M("#6a4a32"), 0, 0, 0); box(mb, 0.7, 0.6, 1.0, M(["#c8302a", "#2a4ab8", "#3a8a3a"][Math.abs(n) % 3], 0.4, 0.3), 0, 2.4, 0); }   // a letterbox
    if (!hero && (n === -3 || n === 3)) tree(plot, side * -4.5, -back + 3.5, 0.8, r, "#4a9a3a");
    // the garden gnome, turned toward Flossie
    const key = side < 0 ? String(n) : `s${n}`;
    if (!hero && p.gnomes !== "none" && !skip.has(key)) {
      const gx = n < 0 ? 3.6 : -3.6, gz = -6;   // beside the path, in the middle of the lawn
      const wx = x + (side < 0 ? gx : -gx), wz = zf + (side < 0 ? gz : -gz);
      const yaw = Math.atan2(FLOSSIE[0] - wx, FLOSSIE[1] - wz) - ry;
      const held = props.find(([, nn]) => nn === n && side < 0)?.[0] as any;
      gnomeOrnament(plot, gx, gz, yaw, 300 + n * 11 + side * 5, eyes, held);
    }
  }
  // trees behind the rows, lamp posts on the pavement, and the hills
  for (let i = 0; i < 30; i++) { const side = i % 2 ? 1 : -1, x = -110 + (i / 30) * 220 + (r() - 0.5) * 6; tree(scene, x, laneZ(x) + side * (34 + r() * 8), 1.2 + r() * 0.5, r, ["#4a9a3a", "#3a8a3a", "#5aa83a"][i % 3]); }
  for (const x of [-26, 26, -60, 60]) {
    const z = laneZ(x) - 5.8, lp = grp(scene, x, z); cyl(lp, 0.14, 0.2, 7.5, M("#2a3a2a", 0.4, 0.5), 0, 0, 0);
    box(lp, 0.9, 1.0, 0.9, night ? glowM("#ffe2a0", 1.6) : M("#f2f0e4", 0.3), 0, 7.5, 0); box(lp, 1.2, 0.2, 1.2, M("#2a3a2a", 0.4, 0.5), 0, 8.5, 0);
    if (night) { const l = new THREE.PointLight("#ffd8a0", 22, 26, 1.6); l.position.set(x, 8, z); scene.add(l); }
  }
  hills(scene, r);
};

// ---------------------------------------------------------------- summer fair on the village green
export type SummerFairParams = { seed?: number; tomatoes?: number };
const stripesTex = (a: string, b: string, n = 8) => tex(128, 8, (g) => { for (let k = 0; k < n; k++) { g.fillStyle = k % 2 ? b : a; g.fillRect((k * 128) / n, 0, 128 / n, 8); } });
const signTex = (text: string, bg: string, fg: string) => tex(512, 128, (g) => { g.fillStyle = bg; g.fillRect(0, 0, 512, 128); g.fillStyle = fg; g.fillRect(0, 0, 512, 10); g.fillRect(0, 118, 512, 10);
  g.font = "bold 70px sans-serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(text, 256, 68); });
/** a stall facing +z: counter, striped awning on posts, a sign board */
const stall = (p: THREE.Object3D, x: number, z: number, ry: number, a: string, b: string, sign: string, fill: (g: THREE.Group) => void) => {
  const g = grp(p, x, z, ry), wood = M("#b8884a", 0.8), dark = M("#6a4a2e", 0.85);
  box(g, 7, 2.6, 2.4, new THREE.MeshStandardMaterial({ map: stripesTex(a, "#f8f6f0", 10), roughness: 0.9 }), 0, 0, 0); box(g, 7.3, 0.2, 2.7, wood, 0, 2.6, 0);
  for (const sx of [-1, 1]) for (const sz of [-1.2, 1.4]) box(g, 0.25, 6.8, 0.25, dark, sx * 3.4, 0, sz);
  const awn = new THREE.Mesh(new THREE.BoxGeometry(7.8, 0.15, 3.6), [dark, dark, new THREE.MeshStandardMaterial({ map: stripesTex(a, b, 10), roughness: 0.9 }), M(a, 0.9), dark, dark]);
  awn.position.set(0, 6.9, 0.4); awn.rotation.x = 0.2; g.add(sh(awn));
  for (let k = 0; k < 10; k++) { const sc = new THREE.Mesh(new THREE.ConeGeometry(0.4, 0.5, 3), M(k % 2 ? a : b, 0.9)); sc.rotation.x = Math.PI; sc.position.set(-3.5 + k * 0.78, 6.3, 2.25); g.add(sc); }   // scalloped edge
  const sg = new THREE.Mesh(new THREE.PlaneGeometry(5.2, 1.3), new THREE.MeshStandardMaterial({ map: signTex(sign, b === "#f8f6f0" ? a : b, "#ffffff"), roughness: 0.7 })); sg.position.set(0, 7.9, 1.0); g.add(sg);
  box(g, 5.4, 1.5, 0.15, dark, 0, 7.15, 0.92);
  fill(g); return g;
};
const pieOn = (g: THREE.Object3D, x: number, y: number, z: number, fillC: string) => {
  cyl(g, 0.62, 0.5, 0.3, M("#d89a4a", 0.7), x, y, z, 18); cyl(g, 0.55, 0.55, 0.04, M(fillC, 0.5), x, y + 0.3, z, 18);
  for (let k = -1; k <= 1; k++) { box(g, 1.0, 0.05, 0.1, M("#d89a4a", 0.7), x, y + 0.32, z + k * 0.25); box(g, 0.1, 0.05, 1.0, M("#d89a4a", 0.7), x + k * 0.25, y + 0.34, z); }
};
const halfTimber = (p: THREE.Object3D, x: number, z: number, ry: number, seed: number) => {
  const r = rng(seed), g = grp(p, x, z, ry), W = 13 + r() * 4, H = 9 + r() * 3, D = 10;
  const wall = ["#f4ecd8", "#f2e2c0", "#efe6dc", "#f6e8d0"][seed % 4], beam = ["#4a3020", "#3a2a1e", "#5a3a24"][seed % 3];
  const wt = tex(256, 256, (c) => { c.fillStyle = wall; c.fillRect(0, 0, 256, 256); speck(c, 256, 256, r, 1200, 0.05);
    c.fillStyle = beam; for (const xx of [0, 84, 170, 248]) c.fillRect(xx, 0, 10, 256); for (const yy of [0, 120, 246]) c.fillRect(0, yy, 256, 10);
    c.lineWidth = 9; c.strokeStyle = beam; c.beginPath(); c.moveTo(10, 120); c.lineTo(84, 10); c.moveTo(170, 10); c.lineTo(248, 120); c.moveTo(10, 246); c.lineTo(84, 130); c.moveTo(170, 130); c.lineTo(248, 246); c.stroke();
    c.fillStyle = "#3a5a7a"; for (const xx of [110, 30, 190]) { c.fillRect(xx, 40, 36, 44); c.fillRect(xx, 160, 36, 44); } c.fillStyle = "#f8f6f0"; for (const xx of [110, 30, 190]) { c.fillRect(xx + 16, 40, 4, 44); c.fillRect(xx + 16, 160, 4, 44); }
  });
  box(g, W, H, D, new THREE.MeshStandardMaterial({ map: wt, roughness: 0.9 }), 0, 0, 0);
  const th = tex(128, 128, (c) => { c.fillStyle = "#b8904a"; c.fillRect(0, 0, 128, 128); for (let i = 0; i < 900; i++) { c.strokeStyle = shade(["#c8a050", "#a87a38", "#d8b868"][i % 3], 1); c.lineWidth = 1.5; const xx = r() * 128, yy = r() * 128; c.beginPath(); c.moveTo(xx, yy); c.lineTo(xx + (r() - 0.5) * 3, yy + 8 + r() * 6); c.stroke(); } }, [3, 2]);
  gable(g, W, D, 6.5, new THREE.MeshStandardMaterial({ map: th, roughness: 1 }), H, 1.1);
  box(g, 2.0, 3.6, 0.2, M(["#2a5a8a", "#8a2a2a", "#2a6a3a"][seed % 3], 0.6), r() < 0.5 ? -2.5 : 2.5, 0, D / 2 + 0.05);
  for (const sx of [-1, 1]) { box(g, 2.4, 0.5, 0.6, M("#8a5a3a"), sx * 4, 2.2, D / 2 + 0.3); for (let k = 0; k < 5; k++) S(g, 0.22, M(["#e84a6a", "#f2d23a", "#a86ae8"][k % 3], 0.6), sx * 4 - 0.9 + k * 0.45, 2.85, D / 2 + 0.35); }
};
export const buildSummerFair = (scene: THREE.Scene, p: SummerFairParams) => {
  mats.clear();
  const r = rng(p.seed ?? 61);
  bigGround(scene, new THREE.MeshStandardMaterial({ map: grassTex("#62a83e", 9, 110), roughness: 0.95 }));
  lawnDetail(scene, -48, 48, -48, 48, 2.2, "#62a83e", rng((p.seed ?? 61) + 1), (x, z) => Math.hypot(x, z) < 13.2 || Math.abs(x) < 2.7 || Math.abs(z) < 2.7);
  // gravel: a ring round the fountain and four paths out to the edges
  const gm = (rep: [number, number]) => new THREE.MeshStandardMaterial({ map: gravelTex("#d8c8a0", 13, rep), roughness: 0.95 });
  const ring = new THREE.Mesh(new THREE.RingGeometry(5.8, 13, 48), gm([6, 6])); ring.rotation.x = -Math.PI / 2; ring.position.y = 0.03; ring.receiveShadow = true; scene.add(ring);
  flat(scene, 5, 60, gm([2, 24]), 0, 0.025, 42); flat(scene, 5, 40, gm([2, 16]), 0, 0.025, -32); flat(scene, 60, 5, gm([24, 2]), 42, 0.025, 0); flat(scene, 60, 5, gm([24, 2]), -42, 0.025, 0);
  // the fountain: a round basin (rim radius 5.6, top 1.6), water, a pedestal and two bowls with falling water
  const stone = M("#d8d0c0", 0.75), stoneD = M("#b8ae9c", 0.8);
  const basin = new THREE.Mesh(new THREE.TorusGeometry(5.6, 0.55, 10, 48), stone); basin.rotation.x = Math.PI / 2; basin.position.y = 1.15; scene.add(sh(basin));
  const wallC = new THREE.Mesh(new THREE.CylinderGeometry(5.9, 6.1, 1.2, 48, 1, true), stoneD); wallC.position.y = 0.6; scene.add(sh(wallC));
  const water = new THREE.Mesh(new THREE.CircleGeometry(5.3, 48), new THREE.MeshStandardMaterial({ color: "#5ab8d8", roughness: 0.05, metalness: 0.25, emissive: "#1a6a8a", emissiveIntensity: 0.25 })); water.rotation.x = -Math.PI / 2; water.position.y = 1.1; scene.add(water);
  cyl(scene, 0.9, 1.2, 4.2, stone, 0, 1, 0, 16);
  const bowl = (rad: number, y: number) => { const b = new THREE.Mesh(new THREE.CylinderGeometry(rad, rad * 0.45, 0.8, 32), stone); b.position.y = y; scene.add(sh(b)); const rim = new THREE.Mesh(new THREE.TorusGeometry(rad, 0.18, 8, 32), stone); rim.rotation.x = Math.PI / 2; rim.position.y = y + 0.4; scene.add(sh(rim));
    const wtr = new THREE.Mesh(new THREE.CylinderGeometry(rad + 0.05, rad + 0.35, y - 1.1, 32, 1, true), new THREE.MeshStandardMaterial({ color: "#bfe6ff", transparent: true, opacity: 0.32, roughness: 0.05, side: THREE.DoubleSide, depthWrite: false })); wtr.position.y = (y + 1.1) / 2; scene.add(wtr); };
  bowl(2.8, 5.0); cyl(scene, 0.5, 0.7, 2.4, stone, 0, 5.3, 0, 12); bowl(1.5, 7.6); cyl(scene, 0.3, 0.4, 1.0, stone, 0, 7.9, 0, 10);
  const fin = new THREE.Mesh(new THREE.SphereGeometry(0.45, 14, 10), M("#e0b030", 0.3, 0.7)); fin.position.y = 9.2; scene.add(sh(fin));
  // the bandstand at the back: octagonal stage, white posts, a striped roof, a pennant
  const bs = grp(scene, 0, -36);
  const oct = new THREE.Mesh(new THREE.CylinderGeometry(7.5, 7.5, 1.6, 8), M("#f2ece0", 0.7)); oct.position.y = 0.8; bs.add(sh(oct));
  for (let k = 0; k < 8; k++) { const a = (k / 8) * Math.PI * 2 + Math.PI / 8; cyl(bs, 0.25, 0.25, 7, M("#ffffff", 0.5), Math.cos(a) * 6.9, 1.6, Math.sin(a) * 6.9, 10); box(bs, 5.2, 1.0, 0.15, M("#ffffff", 0.5), Math.cos(a) * 6.9, 2.0, Math.sin(a) * 6.9, -a + Math.PI / 2 + Math.PI / 8); }
  const rf = new THREE.Mesh(new THREE.ConeGeometry(9, 4.5, 8, 1, true), new THREE.MeshStandardMaterial({ map: stripesTex("#2a8a7a", "#f8f6f0", 16), roughness: 0.8, side: THREE.DoubleSide })); rf.position.y = 10.9; bs.add(sh(rf));
  box(bs, 0.12, 3, 0.12, M("#6a4a32"), 0, 13, 0); box(bs, 1.6, 0.9, 0.05, M("#f2603a", 0.8), 0.85, 15.0, 0);
  for (let k = 0; k < 4; k++) { const ch = grp(bs, -3 + k * 2, -1 + (k % 2), 0, 1.6); box(ch, 1.0, 1.2, 1.0, M("#b8884a"), 0, 0, 0); box(ch, 1.0, 1.4, 0.12, M("#b8884a"), 0, 1.2, -0.45); }   // band chairs
  // the mayor's stage beside it, with the banner
  const st = grp(scene, -22, -30, 0.35); box(st, 12, 1.8, 6, M("#8a5a3a", 0.8), 0, 0, 0); box(st, 12.4, 0.2, 6.4, M("#b8884a", 0.8), 0, 1.8, 0);
  for (const sx of [-1, 1]) box(st, 0.3, 8, 0.3, M("#f8f6f0"), sx * 5.8, 1.8, -2.8);
  const bn = new THREE.Mesh(new THREE.PlaneGeometry(11.4, 2.2), new THREE.MeshStandardMaterial({ map: signTex("SUMMER FAIR", "#2a8a7a", "#ffffff"), roughness: 0.8, side: THREE.DoubleSide })); bn.position.set(0, 8.6, -2.8); st.add(bn);
  box(st, 1.2, 2.4, 0.8, M("#2a4ab0", 0.6), 0, 2.0, 1.2);   // a lectern
  // stalls along the sides, facing the green
  stall(scene, -17, 8, Math.PI / 2, "#f2603a", "#f8f6f0", "PIES", (g) => { for (let k = 0; k < 6; k++) pieOn(g, -2.6 + k * 1.05, 2.8, (k % 2) * 0.6 - 0.3, ["#8a1a3a", "#e8a838", "#5a2a6a"][k % 3]); });
  stall(scene, -17, -8, Math.PI / 2, "#d8261e", "#f2d23a", "TOMATOES", (g) => { for (let k = 0; k < 24; k++) S(g, 0.3, M(k % 7 ? "#d8261e" : "#e8501e", 0.3), -3 + (k % 12) * 0.55, 3.05 + Math.floor(k / 12) * 0.25, -0.4 + Math.floor(k / 12) * 0.5); });
  stall(scene, 17, 8, -Math.PI / 2, "#f2d23a", "#f8f6f0", "LEMONADE", (g) => { for (let k = 0; k < 3; k++) { const j = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.45, 1.2, 14), new THREE.MeshStandardMaterial({ color: "#fff27a", transparent: true, opacity: 0.8, roughness: 0.05 })); j.position.set(-2 + k * 2, 3.4, 0); g.add(j); S(g, 0.18, M("#f2d23a", 0.4), -2 + k * 2 + 0.3, 3.9, 0.2); } });
  stall(scene, 17, -8, -Math.PI / 2, "#2a8a7a", "#f8f6f0", "JAM & CAKES", (g) => { for (let k = 0; k < 8; k++) cyl(g, 0.25, 0.25, 0.5, M(["#8a1a3a", "#e8a838", "#5a2a6a", "#d8261e"][k % 4], 0.3), -2.8 + k * 0.8, 2.8, 0.3, 12); });
  // hay bales and picnic tables near the stalls
  const hay = (x: number, z: number, ry: number, y = 0) => { const g = grp(scene, x, z, ry, y); box(g, 2.6, 1.5, 1.6, new THREE.MeshStandardMaterial({ map: tex(64, 64, (c) => { c.fillStyle = "#d8b860"; c.fillRect(0, 0, 64, 64); for (let i = 0; i < 300; i++) { c.strokeStyle = ["#c8a040", "#e8c870", "#b89030"][i % 3]; c.beginPath(); const xx = r() * 64, yy = r() * 64; c.moveTo(xx, yy); c.lineTo(xx + 6, yy + (r() - 0.5) * 3); c.stroke(); } }), roughness: 1 }), 0, 0, 0);
    for (const sx of [-0.7, 0.7]) box(g, 0.08, 1.52, 1.62, M("#8a5a2a"), sx, 0, 0); };
  for (const [x, z, ry] of [[-14, 16, 0.2], [-12.4, 17.4, 1.5], [14, -16, 0.4], [13.5, 15.5, 1.2], [-14, -17, 0.7]] as const) hay(x, z, ry);
  hay(-13.2, 16.6, 0.9, 1.5);
  const picnic = (x: number, z: number, ry: number) => { const g = grp(scene, x, z, ry), w = M("#a8784a", 0.8);
    const cloth = new THREE.MeshStandardMaterial({ map: tex(64, 64, (c) => { for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) { c.fillStyle = (i + j) % 2 ? "#f8f6f0" : "#4a8ae8"; c.fillRect(i * 8, j * 8, 8, 8); } }, [2, 1]), roughness: 0.9 });
    box(g, 6, 0.25, 2.6, cloth, 0, 2.5, 0); for (const sx of [-1, 1]) { box(g, 0.25, 2.5, 2.2, w, sx * 2.6, 0, 0); box(g, 6, 0.2, 0.8, w, 0, 1.5, sx * 2.0); } };
  picnic(25, 22, 0.3); picnic(-26, 22, -0.2); picnic(27, -22, 0.1);
  // big oaks at the corners, half-timbered thatched houses round the edge (none in front of the bandstand)
  for (const [x, z, s] of [[-30, -14, 1.6], [30, -16, 1.7], [-34, 26, 1.5], [33, 28, 1.6], [-12, -46, 1.4], [14, -48, 1.5]] as const) tree(scene, x, z, s, r, ["#3a8a3a", "#4a9a3a", "#5aa83a"][Math.round(x) % 3 === 0 ? 0 : 1]);
  for (let i = 0; i < 6; i++) { halfTimber(scene, -46, 30 - i * 16, Math.PI / 2, 700 + i); halfTimber(scene, 46, 30 - i * 16, -Math.PI / 2, 720 + i); }
  for (let i = 0; i < 7; i++) { const x = -54 + i * 18; if (Math.abs(x) < 12) continue; halfTimber(scene, x, -58, 0, 740 + i); }
  for (let i = 0; i < 7; i++) halfTimber(scene, -54 + i * 18, 62, Math.PI, 760 + i);
  // bunting and warm string lights from the stall posts to the bandstand and across the green
  const flags = ["#f2603a", "#2a8a7a", "#f2d23a", "#f8f6f0", "#7ac8e8", "#f6a8c0"];
  const flagGeo = new THREE.BufferGeometry(); flagGeo.setAttribute("position", new THREE.Float32BufferAttribute([-0.45, 0, 0, 0.45, 0, 0, 0, -0.9, 0], 3)); flagGeo.computeVertexNormals();
  const runs: [number[], number[]][] = [[[-17, 9.5, 12], [0, 9.5, -36]], [[17, 9.5, 12], [0, 9.5, -36]], [[-17, 9.5, -4], [17, 9.5, -4]], [[-17, 9.5, 16], [17, 9.5, 16]], [[-22, 9.5, -30], [0, 11, -36]]];
  const flagIM = new THREE.InstancedMesh(flagGeo, new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, roughness: 0.9 }), 400), bulbIM = new THREE.InstancedMesh(new THREE.SphereGeometry(0.16, 8, 6), glowM("#ffe2a0", 1.5), 400);
  const Mx = new THREE.Matrix4(), c = new THREE.Color(), lineM = new THREE.LineBasicMaterial({ color: "#3a3430" }); let nf = 0, nb = 0;
  for (const [a, b] of runs) {
    const len = Math.hypot(b[0] - a[0], b[2] - a[2]), n = Math.floor(len / 1.1), yaw = Math.atan2(b[0] - a[0], b[2] - a[2]) + Math.PI / 2;
    const at = (u: number) => [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u - 2.4 * 4 * u * (1 - u), a[2] + (b[2] - a[2]) * u];
    scene.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(Array.from({ length: 25 }, (_, i) => new THREE.Vector3(...at(i / 24)))), lineM));
    for (let i = 0; i < n; i++) { const q = at((i + 0.5) / n); Mx.makeRotationY(yaw).setPosition(q[0], q[1], q[2]); flagIM.setMatrixAt(nf, Mx); flagIM.setColorAt(nf++, c.set(flags[(i + nb) % flags.length]));
      if (i % 2 === 0) { const q2 = at((i + 1) / n); Mx.makeTranslation(q2[0], q2[1] - 0.25, q2[2]); bulbIM.setMatrixAt(nb++, Mx); } }
  }
  flagIM.count = nf; bulbIM.count = nb; scene.add(flagIM, bulbIM);
  // tomato splats (after the gnomes' tomato fight)
  const tAmt = p.tomatoes ?? 0;
  if (tAmt > 0) {
    const n = Math.round(90 * tAmt), red = M("#c8261e", 0.25), im = new THREE.InstancedMesh(new THREE.CylinderGeometry(1, 1, 0.05, 12), red, n * 3);
    let k = 0;
    for (let i = 0; i < n; i++) { const a = r() * Math.PI * 2, d = 4 + r() * 22, x = Math.sin(a) * d, z = Math.cos(a) * d * 0.9, s = 0.3 + r() * 0.5;
      for (let j = 0; j < 3; j++) { Mx.compose(new THREE.Vector3(x + (r() - 0.5) * s * 2, 0.06, z + (r() - 0.5) * s * 2), new THREE.Quaternion(), new THREE.Vector3(s * (0.4 + r() * 0.6), 1, s * (0.4 + r() * 0.6))); im.setMatrixAt(k++, Mx); } }
    im.count = k; scene.add(im);
    for (let i = 0; i < 14; i++) { const a = r() * Math.PI * 2; S(scene, 0.25, red, Math.sin(a) * 5.65, 1.7, Math.cos(a) * 5.65).scale.set(1.6, 0.3, 1.6); }   // on the fountain rim
  }
  hills(scene, r, 160);
};
