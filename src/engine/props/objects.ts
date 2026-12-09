// Object pack (2026-12-03, for new projects): food, cars and bicycles in the blocky style.
//   Place them in a shot with the "objects" effect:
//     "vfx": [{ "type": "objects", "items": [{ "kind": "taxi", "pos": [8, 0, -10], "yaw": -90 }, { "kind": "burger", "pos": [1, 2.8, 0] }] }]
//   item fields: kind, pos [x, y, z] (y = height of the base: 0 on the ground, about 2.8 on a table), yaw (degrees), scale,
//     color / color2 (main and second colour where a kind uses them), lights (cars: headlights and tail lights on),
//     plate (food: served on a plate), keys [{ f, pos: [x, z] or [x, y, z], yaw? }] to move it (cars and bikes roll their
//     wheels by the distance travelled and turn to face the way they go unless a yaw is given), spin (degrees a frame
//     of tumbling about x), tilt (degrees about z), lay (lie flat, face up), text (for "sign").
//   Food can also be held: actor "prop": "item", "item": { "kind": "iceCream" } (it stays upright in the right hand).
// Sizes are set against the avatar (5 studs tall): a sedan is about 11 long and 4.4 tall, a bike wheel 2 across;
// food is toy-sized (about 2.5x real) so it reads on camera.
import * as THREE from "three";
import { vfx } from "../vfx";
import { rng } from "../core/rng";

type V3 = [number, number, number];
type Opts = { color?: string; color2?: string; lights?: boolean; plate?: boolean; seed?: number; wide?: boolean; len?: number; text?: string };

// ---------------------------------------------------------------- kit
const mats = new Map<string, THREE.MeshStandardMaterial>();
const M = (color: string, rough = 0.7, metal = 0, glow = 0) => {
  const k = `${color}|${rough}|${metal}|${glow}`; let m = mats.get(k);
  if (!m) { m = new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: metal, emissive: glow ? new THREE.Color(color) : new THREE.Color(0), emissiveIntensity: glow }); mats.set(k, m); }
  return m;
};
const add = <T extends THREE.Mesh>(g: THREE.Object3D, o: T, pos: V3, rot: V3 = [0, 0, 0]) => { o.position.set(...pos); o.rotation.set(...rot); o.castShadow = o.receiveShadow = true; g.add(o); return o; };
/** box by centre */
const B = (g: THREE.Object3D, size: V3, m: THREE.Material | THREE.Material[], pos: V3, rot: V3 = [0, 0, 0]) => add(g, new THREE.Mesh(new THREE.BoxGeometry(...size), m), pos, rot);
const C = (g: THREE.Object3D, r0: number, r1: number, h: number, m: THREE.Material, pos: V3, rot: V3 = [0, 0, 0], seg = 16) => add(g, new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), m), pos, rot);
const S = (g: THREE.Object3D, r: number, m: THREE.Material, pos: V3, scale: V3 = [1, 1, 1], seg = 14) => { const o = add(g, new THREE.Mesh(new THREE.SphereGeometry(r, seg, Math.max(6, seg >> 1)), m), pos); o.scale.set(...scale); return o; };
const tube = (g: THREE.Object3D, a: V3, b: V3, r: number, m: THREE.Material) => {
  const va = new THREE.Vector3(...a), vb = new THREE.Vector3(...b), d = vb.clone().sub(va), L = d.length();
  const o = new THREE.Mesh(new THREE.CylinderGeometry(r, r, L, 8), m);
  o.position.copy(va).add(vb).multiplyScalar(0.5); o.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); o.castShadow = true; g.add(o); return o;
};
const canvasTex = (w: number, h: number, draw: (c: CanvasRenderingContext2D) => void) => { const cv = document.createElement("canvas"); cv.width = w; cv.height = h; draw(cv.getContext("2d")!); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; };
const shade = (hex: string, k: number) => "#" + new THREE.Color(hex).multiplyScalar(k).getHexString();
/** glossy moulded plastic with feather relief: kind 0 = scallops (body, neck), 1 = long wing quills; colour map + bump map */
const plastic = (col: string, kind: 0 | 1, rep: [number, number]) => {
  const k = `plastic|${col}|${kind}|${rep}`; let m = mats.get(k);
  if (m) return m;
  const r = rng(kind ? 71 : 37), draw = (c: CanvasRenderingContext2D, bump: boolean) => {
    c.fillStyle = bump ? "#808080" : col; c.fillRect(0, 0, 256, 256);
    c.lineWidth = bump ? 3 : 2;
    if (kind === 0) for (let row = 0; row < 15; row++) for (let i = -1; i < 10; i++) {   // overlapping scallops, offset rows
      const x = i * 28 + (row % 2) * 14, y = row * 18;
      if (!bump) { c.fillStyle = shade(col, 1.08 + r() * 0.06); c.beginPath(); c.arc(x, y, 12, 0.15, Math.PI - 0.15); c.fill(); }
      c.strokeStyle = bump ? "#3a3a3a" : shade(col, 0.74); c.beginPath(); c.arc(x, y, 13, 0.1, Math.PI - 0.1); c.stroke();
    }
    else for (let i = 0; i < 12; i++) {   // long quills with a centre shaft
      const x = i * 22 + 6; c.strokeStyle = bump ? "#3a3a3a" : shade(col, 0.7); c.beginPath(); c.moveTo(x, 0); c.quadraticCurveTo(x + 10, 128, x + 4, 256); c.stroke();
      c.strokeStyle = bump ? "#b0b0b0" : shade(col, 1.15); c.lineWidth = 1; c.beginPath(); c.moveTo(x + 11, 10); c.lineTo(x + 13, 246); c.stroke(); c.lineWidth = 3;
    }
    if (!bump) for (let i = 0; i < 26; i++) { c.fillStyle = `rgba(255,236,240,${0.05 + r() * 0.08})`; c.beginPath(); c.ellipse(r() * 256, r() * 256, 6 + r() * 22, 4 + r() * 12, r() * 3, 0, 6.3); c.fill(); }   // sun-faded patches
    if (!bump) for (let i = 0; i < 120; i++) { c.fillStyle = `rgba(60,30,40,${0.08 + r() * 0.12})`; c.fillRect(r() * 256, r() * 256, 1 + r() * 2, 1 + r() * 2); }   // scuffs
  };
  const map = canvasTex(256, 256, (c) => draw(c, false)), bump = canvasTex(256, 256, (c) => draw(c, true));
  bump.colorSpace = THREE.NoColorSpace;
  for (const t of [map, bump]) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); t.anisotropy = 8; }
  m = new THREE.MeshStandardMaterial({ map, bumpMap: bump, bumpScale: 1.2, roughness: kind ? 0.3 : 0.24, metalness: 0.05 });
  mats.set(k, m); return m;
};
const plate = (g: THREE.Object3D, r = 0.85) => { C(g, r, r * 0.8, 0.08, M("#f4f2ec", 0.35), [0, 0.04, 0], [0, 0, 0], 24); C(g, r * 0.7, r * 0.7, 0.01, M("#e6e2d8", 0.4), [0, 0.085, 0], [0, 0, 0], 24); return 0.09; };

// ---------------------------------------------------------------- food (base at y 0, front +z)
const FOOD: Record<string, (g: THREE.Group, o: Opts, r: () => number) => void> = {
  burger: (g) => {
    const bun = M("#d8923a", 0.6);
    C(g, 0.42, 0.44, 0.14, bun, [0, 0.07, 0]);
    C(g, 0.46, 0.46, 0.13, M("#5a3220", 0.9), [0, 0.2, 0]);                                         // patty
    B(g, [0.86, 0.03, 0.86], M("#f2c23a", 0.5), [0, 0.28, 0], [0, 0.6, 0]);                          // cheese
    C(g, 0.5, 0.5, 0.04, M("#5aa83a", 0.7), [0, 0.32, 0], [0, 0, 0], 10);                             // lettuce
    C(g, 0.38, 0.38, 0.05, M("#d8382a", 0.5), [0, 0.36, 0]);                                         // tomato
    const top = S(g, 0.44, bun, [0, 0.39, 0], [1, 0.62, 1]); (top.geometry as THREE.SphereGeometry).dispose(); top.geometry = new THREE.SphereGeometry(0.44, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2);
    for (let i = 0; i < 9; i++) { const a = i * 2.4, rr = 0.1 + (i % 3) * 0.09; S(g, 0.025, M("#f6ecd0"), [Math.cos(a) * rr, 0.39 + 0.27 * Math.sqrt(1 - (rr / 0.44) ** 2) * 0.98, Math.sin(a) * rr], [1.6, 0.6, 1], 6); }
  },
  fries: (g, o, r) => {
    const box = o.color ?? "#d8282a";
    B(g, [0.5, 0.5, 0.32], M(box, 0.6), [0, 0.25, 0]);
    B(g, [0.18, 0.18, 0.01], M("#f2c23a", 0.5), [0, 0.28, 0.165]);
    for (let i = 0; i < 16; i++) B(g, [0.06, 0.45 + r() * 0.2, 0.06], M("#f2c860", 0.6), [(r() - 0.5) * 0.38, 0.5 + r() * 0.1, (r() - 0.5) * 0.2], [(r() - 0.5) * 0.4, 0, (r() - 0.5) * 0.5]);
  },
  hotdog: (g) => {
    B(g, [0.3, 0.14, 0.95], M("#d8a050", 0.6), [0, 0.07, 0]); for (const sx of [-1, 1]) B(g, [0.1, 0.16, 0.95], M("#d8a050", 0.6), [sx * 0.13, 0.17, 0]);
    C(g, 0.08, 0.08, 1.12, M("#b8482a", 0.5), [0, 0.2, 0], [Math.PI / 2, 0, 0], 10);
    for (let i = 0; i < 6; i++) B(g, [0.05, 0.03, 0.12], M("#f2c23a", 0.4), [(i % 2 ? 0.03 : -0.03), 0.29, -0.4 + i * 0.16], [0, i % 2 ? 0.6 : -0.6, 0]);
  },
  pizza: (g, o, r) => {
    const tex = canvasTex(256, 256, (c) => { c.fillStyle = "#e8a848"; c.beginPath(); c.arc(128, 128, 126, 0, Math.PI * 2); c.fill(); c.fillStyle = "#c8382a"; c.beginPath(); c.arc(128, 128, 108, 0, Math.PI * 2); c.fill(); c.fillStyle = "#f2d880"; c.beginPath(); c.arc(128, 128, 100, 0, Math.PI * 2); c.fill();
      for (let i = 0; i < 22; i++) { const a = r() * 6.3, d = r() * 85; c.fillStyle = "#a82a22"; c.beginPath(); c.arc(128 + Math.cos(a) * d, 128 + Math.sin(a) * d, 11, 0, Math.PI * 2); c.fill(); }
      for (let i = 0; i < 14; i++) { const a = r() * 6.3, d = r() * 85; c.fillStyle = "#3a7a2a"; c.fillRect(128 + Math.cos(a) * d, 128 + Math.sin(a) * d, 8, 5); }
      c.strokeStyle = "rgba(90,40,10,0.45)"; c.lineWidth = 2; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(128 + Math.cos(k * Math.PI / 4) * 126, 128 + Math.sin(k * Math.PI / 4) * 126); c.lineTo(128 - Math.cos(k * Math.PI / 4) * 126, 128 - Math.sin(k * Math.PI / 4) * 126); c.stroke(); } });
    const y = o.plate === false ? 0 : (C(g, 0.95, 0.95, 0.04, M("#8a6a42", 0.8), [0, 0.02, 0], [0, 0, 0], 28), 0.04);
    // a whole pizza with one slice taken out
    const disc = new THREE.Mesh(new THREE.CylinderGeometry(0.85, 0.85, 0.08, 32, 1, false, Math.PI / 4, Math.PI * 1.75), [M("#d89a48", 0.7), new THREE.MeshStandardMaterial({ map: tex, roughness: 0.65 }), M("#d89a48")]);
    add(g, disc, [0, y + 0.04, 0]);
    for (let k = 0; k <= 28; k++) { const th = Math.PI / 4 + (k / 28) * Math.PI * 1.75; S(g, 0.08, M("#d8923a", 0.7), [Math.sin(th) * 0.82, y + 0.09, Math.cos(th) * 0.82], [1.3, 0.8, 1.3], 8); }
  },
  pizzaSlice: (g, o, r) => {
    const sh = new THREE.Shape(); sh.moveTo(0, 0); sh.lineTo(-0.32, 0.75); sh.quadraticCurveTo(0, 0.85, 0.32, 0.75); sh.lineTo(0, 0);
    const geo = new THREE.ExtrudeGeometry(sh, { depth: 0.06, bevelEnabled: false });
    add(g, new THREE.Mesh(geo, M("#f2d070", 0.6)), [0, 0.06, 0.4], [-Math.PI / 2, 0, 0]);
    C(g, 0.06, 0.06, 0.66, M("#d8923a", 0.7), [0, 0.09, -0.4], [0, 0, Math.PI / 2], 8);
    for (let i = 0; i < 4; i++) C(g, 0.07, 0.07, 0.02, M("#a82a22", 0.6), [(r() - 0.5) * 0.25, 0.13, 0.15 - i * 0.14]);
  },
  donut: (g, o) => {
    add(g, new THREE.Mesh(new THREE.TorusGeometry(0.26, 0.13, 12, 24), M("#d8964a", 0.7)), [0, 0.13, 0], [Math.PI / 2, 0, 0]);
    const ic = new THREE.Mesh(new THREE.TorusGeometry(0.26, 0.135, 12, 24, Math.PI * 2), M(o.color ?? "#f29ac0", 0.4)); add(g, ic, [0, 0.17, 0], [Math.PI / 2, 0, 0]); ic.scale.set(1, 1, 0.55);
    const sp = ["#f2f2f2", "#3a8ae8", "#f2d23a", "#5ac85a", "#e84a4a"]; for (let i = 0; i < 16; i++) { const a = i * 0.39; B(g, [0.06, 0.02, 0.02], M(sp[i % 5], 0.5), [Math.cos(a) * (0.22 + (i % 3) * 0.05), 0.27, Math.sin(a) * (0.22 + (i % 3) * 0.05)], [0, a * 3, 0]); }
  },
  cake: (g, o) => {
    const y0 = o.plate === false ? 0 : plate(g, 1.0);
    const sp = M(o.color ?? "#f6e6ee", 0.6), fill = M(o.color2 ?? "#e8587a", 0.5);
    C(g, 0.72, 0.72, 0.34, sp, [0, y0 + 0.17, 0], [0, 0, 0], 28); C(g, 0.73, 0.73, 0.06, fill, [0, y0 + 0.37, 0], [0, 0, 0], 28); C(g, 0.72, 0.72, 0.34, sp, [0, y0 + 0.57, 0], [0, 0, 0], 28);
    for (let i = 0; i < 14; i++) { const a = (i / 14) * Math.PI * 2; S(g, 0.08, M("#fbf6f2", 0.6), [Math.cos(a) * 0.62, y0 + 0.76, Math.sin(a) * 0.62], [1, 0.8, 1], 8); S(g, 0.06, fill, [Math.cos(a) * 0.73, y0 + 0.62, Math.sin(a) * 0.73], [1, 1.6, 1], 6); }
    for (let i = 0; i < 5; i++) { const a = (i / 5) * Math.PI * 2 + 0.3; C(g, 0.035, 0.035, 0.32, M(["#3a8ae8", "#f2d23a", "#5ac85a", "#e84a4a", "#a86ae8"][i], 0.5), [Math.cos(a) * 0.32, y0 + 0.9, Math.sin(a) * 0.32], [0, 0, 0], 8); S(g, 0.05, M("#ffb84a", 0.5, 0, 2.2), [Math.cos(a) * 0.32, y0 + 1.1, Math.sin(a) * 0.32], [0.8, 1.4, 0.8], 8); }
    S(g, 0.14, M("#d8202a", 0.3), [0, y0 + 0.86, 0]);
  },
  // a fancier two-tier birthday cake (pig-pet): drips, piped borders, sprinkles, a ribbon, strawberries, ten candles, a "10" topper
  birthdayCake: (g, o) => {
    const y0 = o.plate === false ? 0 : plate(g, 1.05), r = rng(o.seed ?? 7);
    const pink = M(o.color ?? "#f6a8c0", 0.55), cream = M(o.color2 ?? "#fbf3e6", 0.5), white = M("#fffaf4", 0.45), drip = M("#e8587a", 0.35), rib = M("#7ac8e8", 0.4);
    const sp = ["#3a8ae8", "#f2d23a", "#5ac85a", "#e84a4a", "#a86ae8", "#fffaf4"].map((c) => M(c, 0.5));
    const t1 = 0.6, r1 = 0.82, t2 = 0.48, r2 = 0.54, y1 = y0 + t1, y2 = y1 + t2;
    C(g, r1, r1, t1, pink, [0, y0 + t1 / 2, 0], [0, 0, 0], 32); C(g, r1 + 0.01, r1 + 0.01, 0.1, rib, [0, y0 + 0.2, 0], [0, 0, 0], 32);
    C(g, r2, r2, t2, cream, [0, y1 + t2 / 2, 0], [0, 0, 0], 32);
    C(g, r1 + 0.005, r1 + 0.005, 0.05, white, [0, y1 - 0.02, 0], [0, 0, 0], 32); C(g, r2 + 0.005, r2 + 0.005, 0.05, drip, [0, y2 - 0.02, 0], [0, 0, 0], 32);
    for (let i = 0; i < 22; i++) { const a = (i / 22) * Math.PI * 2, l = 0.12 + ((i * 7) % 5) * 0.035; S(g, 0.06, white, [Math.cos(a) * (r1 + 0.01), y1 - 0.04 - l / 2, Math.sin(a) * (r1 + 0.01)], [1, l / 0.12 + 0.6, 0.7], 8); }
    for (let i = 0; i < 16; i++) { const a = (i / 16) * Math.PI * 2 + 0.1, l = 0.1 + ((i * 5) % 4) * 0.035; S(g, 0.05, drip, [Math.cos(a) * (r2 + 0.01), y2 - 0.04 - l / 2, Math.sin(a) * (r2 + 0.01)], [1, l / 0.1 + 0.6, 0.7], 8); }
    for (let i = 0; i < 26; i++) { const a = (i / 26) * Math.PI * 2; S(g, 0.065, white, [Math.cos(a) * (r1 + 0.02), y0 + 0.05, Math.sin(a) * (r1 + 0.02)], [1, 0.8, 1], 8); }   // base pearls
    for (let i = 0; i < 18; i++) { const a = (i / 18) * Math.PI * 2; S(g, 0.07, white, [Math.cos(a) * (r1 - 0.12), y1 + 0.05, Math.sin(a) * (r1 - 0.12)], [1, 1.1, 1], 8); }   // rosettes, bottom tier top
    for (let i = 0; i < 14; i++) { const a = (i / 14) * Math.PI * 2; S(g, 0.06, pink, [Math.cos(a) * (r2 - 0.08), y2 + 0.04, Math.sin(a) * (r2 - 0.08)], [1, 1.1, 1], 8); }   // rosettes, top tier
    for (let i = 0; i < 60; i++) { const a = r() * Math.PI * 2, top = i < 24, rr = top ? r() * (r2 - 0.15) : r1 + 0.005, y = top ? y2 + 0.005 : y0 + 0.3 + r() * (t1 - 0.4);   // sprinkles: top and bottom tier side
      B(g, [0.07, 0.022, 0.022], sp[i % sp.length], [Math.cos(a) * rr, y, Math.sin(a) * rr], top ? [0, r() * 3, 0] : [0, -a, r() * 3]); }
    for (let i = 0; i < 6; i++) { const a = (i / 6) * Math.PI * 2 + 0.5; const sx = Math.cos(a) * (r1 - 0.17), sz = Math.sin(a) * (r1 - 0.17);   // strawberries on the bottom tier's ledge
      S(g, 0.09, M("#d8202a", 0.3), [sx, y1 + 0.1, sz], [1, 1.25, 1], 10); C(g, 0.07, 0.02, 0.04, M("#3a9a3a", 0.6), [sx, y1 + 0.21, sz], [0, 0, 0], 6); }
    for (let i = 0; i < 10; i++) { const a = (i / 10) * Math.PI * 2 + 0.2, cx = Math.cos(a) * (r2 - 0.2), cz = Math.sin(a) * (r2 - 0.2);   // ten striped candles
      C(g, 0.03, 0.03, 0.3, sp[i % 5], [cx, y2 + 0.15, cz], [0, 0, 0], 8); C(g, 0.032, 0.032, 0.05, white, [cx, y2 + 0.12, cz], [0, 0, 0], 8); C(g, 0.032, 0.032, 0.05, white, [cx, y2 + 0.24, cz], [0, 0, 0], 8);
      S(g, 0.045, M("#ffb84a", 0.5, 0, 2.4), [cx, y2 + 0.36, cz], [0.8, 1.5, 0.8], 8); }
    const gold = M("#f2c43a", 0.25, 0.6, 0.2), ty = y2 + 0.42;   // "10" topper on a pick
    C(g, 0.015, 0.015, 0.3, white, [0, y2 + 0.14, 0], [0, 0, 0], 6);
    B(g, [0.07, 0.34, 0.05], gold, [-0.13, ty, 0]); B(g, [0.07, 0.06, 0.05], gold, [-0.16, ty + 0.14, 0], [0, 0, 0.6]);
    const zero = new THREE.Mesh(new THREE.TorusGeometry(0.12, 0.035, 8, 20), gold); add(g, zero, [0.1, ty, 0]); zero.scale.set(0.8, 1.35, 1);
  },
  cupcake: (g, o) => {
    const cup = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.22, 0.34, 16), M(o.color2 ?? "#5aa8e8", 0.6)); add(g, cup, [0, 0.17, 0]);
    for (let k = 0; k < 3; k++) S(g, 0.32 - k * 0.09, M(o.color ?? "#f6c2d8", 0.5), [0, 0.42 + k * 0.15, 0], [1, 0.6, 1]);
    S(g, 0.08, M("#d8202a", 0.3), [0, 0.86, 0]);
  },
  iceCream: (g, o) => {
    const cone = canvasTex(64, 64, (c) => { c.fillStyle = "#d8a050"; c.fillRect(0, 0, 64, 64); c.strokeStyle = "#a8743a"; c.lineWidth = 3; for (let k = -64; k < 128; k += 12) { c.beginPath(); c.moveTo(k, 0); c.lineTo(k + 64, 64); c.moveTo(k + 64, 0); c.lineTo(k, 64); c.stroke(); } });
    add(g, new THREE.Mesh(new THREE.ConeGeometry(0.2, 0.62, 16), new THREE.MeshStandardMaterial({ map: cone, roughness: 0.7 })), [0, 0.31, 0], [Math.PI, 0, 0]);
    S(g, 0.22, M(o.color ?? "#f6c2d8", 0.5), [0, 0.68, 0]); S(g, 0.19, M(o.color2 ?? "#7a4a2e", 0.5), [0, 0.96, 0]);
    S(g, 0.06, M("#d8202a", 0.3), [0, 1.17, 0]);
  },
  taco: (g, o, r) => {
    const sh = new THREE.Mesh(new THREE.CylinderGeometry(0.36, 0.36, 0.7, 20, 1, true, Math.PI * 0.5, Math.PI), new THREE.MeshStandardMaterial({ color: "#e8b848", roughness: 0.7, side: THREE.DoubleSide }));
    add(g, sh, [0, 0.36, 0], [0, 0, Math.PI / 2]);
    for (let i = 0; i < 10; i++) B(g, [0.12, 0.06, 0.12], M(["#5aa83a", "#d8382a", "#f2c23a", "#6a3a22"][i % 4], 0.7), [(r() - 0.5) * 0.5, 0.56 + r() * 0.1, (r() - 0.5) * 0.18], [r(), r(), r()]);
  },
  sushi: (g, o) => {
    B(g, [1.3, 0.06, 0.6], M("#2a2a2e", 0.4), [0, 0.03, 0]);
    for (let i = 0; i < 3; i++) { const x = -0.42 + i * 0.42; C(g, 0.15, 0.15, 0.2, M("#1a2a1a", 0.6), [x, 0.16, 0.1], [0, 0, 0], 14); C(g, 0.12, 0.12, 0.01, M("#f4f2ec", 0.6), [x, 0.26, 0.1]); C(g, 0.06, 0.06, 0.012, M(["#f27a4a", "#e84a5a", "#f2d23a"][i], 0.5), [x, 0.267, 0.1]); }
    for (let i = 0; i < 2; i++) { const x = -0.2 + i * 0.42; B(g, [0.34, 0.12, 0.16], M("#f4f2ec", 0.7), [x, 0.12, -0.17]); B(g, [0.38, 0.06, 0.18], M(i ? "#f27a4a" : "#e8687a", 0.4), [x, 0.21, -0.17]); }
    B(g, [0.04, 0.04, 0.9], M("#c8a070", 0.6), [0.58, 0.1, 0], [0, 0.1, 0]); B(g, [0.04, 0.04, 0.9], M("#c8a070", 0.6), [0.64, 0.1, 0], [0, 0.14, 0]);
  },
  noodles: (g, o, r) => {
    const bowl = new THREE.Mesh(new THREE.SphereGeometry(0.5, 20, 10, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), new THREE.MeshStandardMaterial({ color: o.color ?? "#d8382a", roughness: 0.4, side: THREE.DoubleSide })); add(g, bowl, [0, 0.5, 0]);
    C(g, 0.47, 0.47, 0.03, M("#c8844a", 0.4), [0, 0.42, 0], [0, 0, 0], 24);
    for (let i = 0; i < 10; i++) add(g, new THREE.Mesh(new THREE.TorusGeometry(0.1 + r() * 0.12, 0.022, 6, 14), M("#f2dc90", 0.6)), [(r() - 0.5) * 0.4, 0.45, (r() - 0.5) * 0.4], [Math.PI / 2 + (r() - 0.5) * 0.4, 0, r()]);
    C(g, 0.11, 0.11, 0.03, M("#f4f2ec", 0.5), [0.15, 0.47, 0.1]); C(g, 0.05, 0.05, 0.032, M("#f2a83a", 0.5), [0.15, 0.48, 0.1]);   // egg
    for (let i = 0; i < 4; i++) B(g, [0.06, 0.02, 0.06], M("#5ac85a", 0.6), [-0.2 + r() * 0.1, 0.47, -0.1 + i * 0.06]);
    tube(g, [0.12, 0.35, -0.05], [0.55, 1.05, -0.25], 0.022, M("#c8a070", 0.6)); tube(g, [0.18, 0.35, -0.02], [0.62, 1.02, -0.18], 0.022, M("#c8a070", 0.6));
  },
  /** a bowl of soup, no chopsticks: broth with carrot bits and greens (added 2026-12-04, "mirror") */
  soup: (g, o, r) => {
    const bowl = new THREE.Mesh(new THREE.SphereGeometry(0.5, 20, 10, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), new THREE.MeshStandardMaterial({ color: o.color ?? "#f4f2ec", roughness: 0.4, side: THREE.DoubleSide })); add(g, bowl, [0, 0.5, 0]);
    add(g, new THREE.Mesh(new THREE.TorusGeometry(0.5, 0.035, 8, 32), M(o.color2 ?? "#3a6ab8", 0.4)), [0, 0.5, 0], [Math.PI / 2, 0, 0]);   // painted rim
    C(g, 0.46, 0.46, 0.03, M("#e8b05a", 0.25), [0, 0.43, 0], [0, 0, 0], 24);                                           // broth
    for (let i = 0; i < 8; i++) B(g, [0.07, 0.03, 0.07], M(i % 2 ? "#f27a2a" : "#5ac85a", 0.6), [(r() - 0.5) * 0.6, 0.455, (r() - 0.5) * 0.6], [0, r() * 3, 0]);
  },
  /** a dinner fork standing upright (base at y 0, prongs up), for holding as an item */
  fork: (g) => {
    const s = M("#d8dce4", 0.25, 0.85);
    B(g, [0.09, 0.9, 0.05], s, [0, 0.45, 0]);                                       // handle
    B(g, [0.06, 0.18, 0.04], s, [0, 0.98, 0]);                                      // neck
    B(g, [0.3, 0.08, 0.05], s, [0, 1.1, 0]);                                        // head
    for (let k = 0; k < 4; k++) B(g, [0.045, 0.34, 0.04], s, [-0.12 + k * 0.08, 1.3, 0]);   // prongs
  },
  pancakes: (g, o) => {
    const y0 = o.plate === false ? 0 : plate(g, 0.8);
    for (let k = 0; k < 5; k++) C(g, 0.55 - (k % 2) * 0.02, 0.56, 0.1, M(k % 2 ? "#d8964a" : "#e2a85a", 0.6), [0, y0 + 0.05 + k * 0.1, 0], [0, k, 0], 24);
    const syrup = M("#8a3a10", 0.15); C(g, 0.5, 0.5, 0.03, syrup, [0, y0 + 0.51, 0], [0, 0, 0], 24); for (let i = 0; i < 6; i++) { const a = i * 1.05; C(g, 0.05, 0.04, 0.22 + (i % 2) * 0.12, syrup, [Math.cos(a) * 0.54, y0 + 0.42 - (i % 2) * 0.06, Math.sin(a) * 0.54]); }
    B(g, [0.2, 0.1, 0.2], M("#f6e08a", 0.4), [0, y0 + 0.58, 0], [0, 0.4, 0]);
  },
  sandwich: (g, o) => {
    const half = (sx: number) => { const h = new THREE.Group(); g.add(h); h.position.x = sx * 0.3; h.rotation.y = sx * 0.2;
      for (const [y, c, t] of [[0.05, "#e8c48a", 0.08], [0.12, "#5aa83a", 0.04], [0.16, "#e88a8a", 0.05], [0.21, "#f2c23a", 0.04], [0.27, "#e8c48a", 0.08]] as const) { const sh = new THREE.Shape(); sh.moveTo(-0.28, -0.28); sh.lineTo(0.28, -0.28); sh.lineTo(-0.28, 0.28); sh.lineTo(-0.28, -0.28); const geo = new THREE.ExtrudeGeometry(sh, { depth: t, bevelEnabled: false }); add(h, new THREE.Mesh(geo, M(c, 0.7)), [0, y, 0], [-Math.PI / 2, 0, sx > 0 ? Math.PI : 0]); } };
    half(-1); half(1);
  },
  watermelon: (g) => {
    const sh = new THREE.Shape(); sh.absarc(0, 0, 0.55, 0, Math.PI, false); sh.lineTo(0.55, 0);
    const geo = new THREE.ExtrudeGeometry(sh, { depth: 0.16, bevelEnabled: false, curveSegments: 18 }); add(g, new THREE.Mesh(geo, M("#3a8a3a", 0.6)), [0, 0, -0.08]);
    const sh2 = new THREE.Shape(); sh2.absarc(0, 0, 0.47, 0, Math.PI, false); sh2.lineTo(0.47, 0);
    add(g, new THREE.Mesh(new THREE.ExtrudeGeometry(sh2, { depth: 0.18, bevelEnabled: false, curveSegments: 18 }), M("#f2f2d0", 0.6)), [0, 0, -0.09]);
    const sh3 = new THREE.Shape(); sh3.absarc(0, 0, 0.42, 0, Math.PI, false); sh3.lineTo(0.42, 0);
    add(g, new THREE.Mesh(new THREE.ExtrudeGeometry(sh3, { depth: 0.2, bevelEnabled: false, curveSegments: 18 }), M("#e8384a", 0.5)), [0, 0, -0.1]);
    for (let i = 0; i < 7; i++) { const a = 0.3 + i * 0.4, d = 0.22 + (i % 2) * 0.08; S(g, 0.025, M("#1a1a1a", 0.3), [Math.cos(a) * d, Math.sin(a) * d, 0.105], [0.7, 1.2, 0.4], 6); }
  },
  milkshake: (g, o) => {
    const glass = new THREE.MeshStandardMaterial({ color: "#e8f2f8", roughness: 0.05, transparent: true, opacity: 0.45 });
    C(g, 0.26, 0.18, 0.8, glass, [0, 0.4, 0]); C(g, 0.245, 0.17, 0.7, M(o.color ?? "#f6b2c8", 0.5), [0, 0.38, 0]);
    for (let k = 0; k < 3; k++) S(g, 0.24 - k * 0.07, M("#fbf8f2", 0.5), [0, 0.82 + k * 0.1, 0], [1, 0.55, 1]);
    S(g, 0.06, M("#d8202a", 0.3), [0, 1.08, 0]); tube(g, [0.06, 0.5, 0], [0.18, 1.35, -0.06], 0.03, M("#e84a4a", 0.5));
  },
  apple: (g, o) => { S(g, 0.26, M(o.color ?? "#d8282a", 0.35), [0, 0.25, 0], [1, 0.92, 1], 16); C(g, 0.02, 0.02, 0.14, M("#5a3a22"), [0, 0.53, 0]); B(g, [0.12, 0.02, 0.07], M("#4a9a3a"), [0.07, 0.56, 0], [0, 0, 0.4]); },
};

// ---------------------------------------------------------------- cars (face +z, wheels flagged for rolling)
type CarSpec = { len: number; wid: number; body: number; ride: number; cab: [number, number, number]; cabH: number; wheel: number; color: string; roof?: string };
const wheel = (g: THREE.Group, r: number, w: number, pos: V3, hub = "#c8c8cc") => {
  const spin = new THREE.Group(); spin.position.set(...pos); spin.userData.wheel = r; g.add(spin);
  C(spin, r, r, w, M("#1a1a1c", 0.85), [0, 0, 0], [0, 0, Math.PI / 2], 18);
  for (const sx of [-1, 1]) { C(spin, r * 0.55, r * 0.55, 0.04, M(hub, 0.3, 0.6), [sx * (w / 2 + 0.01), 0, 0], [0, 0, Math.PI / 2], 14); for (let k = 0; k < 5; k++) B(spin, [0.05, r * 0.9, 0.12], M(shade(hub, 0.7), 0.4, 0.5), [sx * (w / 2 + 0.03), 0, 0], [(k / 5) * Math.PI * 2, 0, 0]); }
  return spin;
};
const glassM = () => M("#2a3a4a", 0.08, 0.6);
const car = (g: THREE.Group, s: CarSpec, o: Opts) => {
  const body = M(s.color, 0.35, 0.25), trim = M("#2a2a2e", 0.5), chrome = M("#c8c8cc", 0.25, 0.8);
  const y0 = s.ride, hw = s.wid / 2;
  B(g, [s.wid, s.body, s.len], body, [0, y0 + s.body / 2, 0]);                                         // lower body
  // cabin: [rear z, front z, roof inset]
  const [cz0, cz1, inset] = s.cab, cl = cz1 - cz0, cy = y0 + s.body + s.cabH / 2;
  B(g, [s.wid - inset, s.cabH, cl], M(s.roof ?? s.color, 0.35, 0.25), [0, cy, (cz0 + cz1) / 2]);
  // windows: windscreen, rear, sides (split by a pillar)
  B(g, [s.wid - inset - 0.3, s.cabH * 0.72, 0.04], glassM(), [0, cy + 0.05, cz1 + 0.01]); B(g, [s.wid - inset - 0.3, s.cabH * 0.68, 0.04], glassM(), [0, cy + 0.05, cz0 - 0.01]);
  for (const sx of [-1, 1]) { const x = sx * ((s.wid - inset) / 2 + 0.01); B(g, [0.04, s.cabH * 0.68, cl - 0.5], glassM(), [x, cy + 0.05, (cz0 + cz1) / 2]); B(g, [0.06, s.cabH * 0.7, 0.18], M(s.roof ?? s.color, 0.35, 0.25), [x, cy + 0.05, (cz0 + cz1) / 2 + cl * 0.05]); }
  // doors and handles, side trim
  for (const sx of [-1, 1]) { const x = sx * (hw + 0.01); B(g, [0.03, s.body * 0.85, 0.04], trim, [x, y0 + s.body * 0.55, (cz0 + cz1) / 2 + cl * 0.05]); B(g, [0.03, s.body * 0.85, 0.04], trim, [x, y0 + s.body * 0.55, cz1 - 0.1]);
    for (const z of [cz1 - 0.6, (cz0 + cz1) / 2 - cl * 0.15]) B(g, [0.06, 0.08, 0.36], chrome, [x + sx * 0.02, y0 + s.body * 0.8, z]);
    B(g, [0.04, 0.12, s.len - 1.2], trim, [x, y0 + 0.25, 0]);
    B(g, [0.3, 0.22, 0.3], M(s.color, 0.35, 0.25), [sx * (hw + 0.15), y0 + s.body + 0.15, cz1 - 0.25]); }   // mirrors
  // front: grille, headlights, bumper, plate; back: tail lights, bumper, plate
  const fz = s.len / 2, lit = o.lights ? 2.4 : 0;
  B(g, [s.wid * 0.45, s.body * 0.35, 0.05], trim, [0, y0 + s.body * 0.5, fz + 0.02]);
  for (let k = 0; k < 3; k++) B(g, [s.wid * 0.43, 0.04, 0.06], chrome, [0, y0 + s.body * (0.4 + k * 0.1), fz + 0.04]);
  for (const sx of [-1, 1]) { B(g, [0.7, 0.32, 0.06], M("#fff6d8", 0.2, 0, lit || 0.15), [sx * (hw - 0.55), y0 + s.body * 0.62, fz + 0.02]); B(g, [0.55, 0.26, 0.06], M("#e82a2a", 0.3, 0, o.lights ? 2.0 : 0.25), [sx * (hw - 0.45), y0 + s.body * 0.62, -fz - 0.02]); }
  for (const z of [fz + 0.12, -fz - 0.12]) B(g, [s.wid + 0.1, 0.32, 0.24], trim, [0, y0 + 0.2, z]);
  for (const z of [fz + 0.25, -fz - 0.25]) { const pl = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 0.28), M("#f2f0e4", 0.5)); pl.position.set(0, y0 + 0.45, z); pl.rotation.y = z < 0 ? Math.PI : 0; g.add(pl); }
  // wheels in arches
  const wz = s.len / 2 - s.wheel - 0.6;
  // wheels stand a little proud of the body sides, as on a toy car, under a dark wheel-arch lip
  for (const sz of [-1, 1]) { for (const sx of [-1, 1]) { wheel(g, s.wheel, 0.6, [sx * (hw + 0.02), s.wheel, sz * wz]); B(g, [0.5, 0.16, s.wheel * 2.4], M("#1a1a1c", 0.7), [sx * (hw + 0.05), s.wheel * 2 + 0.1, sz * wz]); } }
  if (o.lights) { const l = new THREE.SpotLight("#fff2d0", 60, 30, 0.5, 0.6, 1.4); l.position.set(0, y0 + s.body * 0.6, fz + 0.3); l.target.position.set(0, 0, fz + 12); g.add(l, l.target); }
  return { top: y0 + s.body + s.cabH, cab: s.cab };
};
const CARS: Record<string, (g: THREE.Group, o: Opts, r: () => number) => void> = {
  kidCar: (g, o) => kidCar(g, o, "round"), kidRacer: (g, o) => kidCar(g, o, "racer"), kidTruck: (g, o) => kidCar(g, o, "truck"),
  sedan: (g, o) => { car(g, { len: 11, wid: 4.6, body: 1.5, ride: 0.6, cab: [-2.6, 2.0, 0.5], cabH: 1.6, wheel: 1.0, color: o.color ?? "#3a6ac8" }, o); },
  hatchback: (g, o) => { car(g, { len: 9, wid: 4.4, body: 1.5, ride: 0.6, cab: [-3.7, 1.6, 0.5], cabH: 1.7, wheel: 0.95, color: o.color ?? "#e8a82a" }, o); },
  sportsCar: (g, o) => { const c = o.color ?? "#d8202a"; car(g, { len: 11, wid: 4.8, body: 1.1, ride: 0.4, cab: [-2.2, 1.2, 0.8], cabH: 1.15, wheel: 0.95, color: c }, o);
    B(g, [4.4, 0.12, 0.8], M("#1a1a1c", 0.4), [0, 2.55, -5.0]); for (const sx of [-1, 1]) B(g, [0.15, 0.95, 0.4], M("#1a1a1c", 0.4), [sx * 1.6, 2.0, -5.0]);   // spoiler
    for (const sx of [-1, 1]) B(g, [0.5, 0.04, 6], M(o.color2 ?? "#f2f2f2", 0.4), [sx * 0.6, 1.51, 1.2]); },
  pickup: (g, o) => { const col = o.color ?? "#2a7a5a"; car(g, { len: 12.5, wid: 4.8, body: 1.8, ride: 0.9, cab: [-0.6, 2.8, 0.4], cabH: 1.8, wheel: 1.15, color: col }, o);
    const bm = M(col, 0.35, 0.25); for (const sx of [-1, 1]) B(g, [0.2, 0.9, 5.4], bm, [sx * 2.3, 3.15, -3.4]); B(g, [4.8, 0.9, 0.2], bm, [0, 3.15, -6.15]); B(g, [4.4, 0.1, 5.4], M("#2a2a2e"), [0, 2.71, -3.4]); },
  suv: (g, o) => { car(g, { len: 12, wid: 5, body: 1.9, ride: 0.9, cab: [-5.2, 2.6, 0.3], cabH: 1.9, wheel: 1.15, color: o.color ?? "#4a4a52" }, o);
    for (const sx of [-1, 1]) B(g, [0.15, 0.15, 7.2], M("#c8c8cc", 0.3, 0.7), [sx * 2.0, 4.78, -1.3]); },
  taxi: (g, o) => { const t = car(g, { len: 11, wid: 4.6, body: 1.5, ride: 0.6, cab: [-2.6, 2.0, 0.5], cabH: 1.6, wheel: 1.0, color: o.color ?? "#f2c418" }, o);
    const sign = canvasTex(128, 32, (c) => { c.fillStyle = "#fff8e0"; c.fillRect(0, 0, 128, 32); c.fillStyle = "#1a1a1a"; c.font = "bold 24px sans-serif"; c.textAlign = "center"; c.fillText("TAXI", 64, 25); });
    B(g, [1.6, 0.45, 0.6], new THREE.MeshStandardMaterial({ map: sign, emissive: new THREE.Color("#fff"), emissiveMap: sign, emissiveIntensity: o.lights ? 1.2 : 0.2 }), [0, t.top + 0.22, -0.3]);
    for (const sx of [-1, 1]) { const ck = canvasTex(256, 16, (c) => { for (let i = 0; i < 16; i++) { c.fillStyle = i % 2 ? "#1a1a1a" : "#f2f2f2"; c.fillRect(i * 16, 0, 16, 8); c.fillStyle = i % 2 ? "#f2f2f2" : "#1a1a1a"; c.fillRect(i * 16, 8, 16, 8); } }); const m = new THREE.Mesh(new THREE.PlaneGeometry(8, 0.3), new THREE.MeshStandardMaterial({ map: ck })); m.position.set(sx * 2.32, 1.55, 0); m.rotation.y = sx * Math.PI / 2; g.add(m); } },
  police: (g, o, r) => { const t = car(g, { len: 11, wid: 4.6, body: 1.5, ride: 0.6, cab: [-2.6, 2.0, 0.5], cabH: 1.6, wheel: 1.0, color: o.color ?? "#f2f2f2", roof: "#f2f2f2" }, o);
    for (const sx of [-1, 1]) B(g, [0.04, 1.2, 4.6], M(o.color2 ?? "#1a2a5a", 0.35, 0.25), [sx * 2.32, 1.35, 1.0]);
    const on = o.lights ? 3 : 0.3; B(g, [3, 0.25, 0.6], M("#2a2a2e"), [0, t.top + 0.12, -0.4]); B(g, [1.3, 0.35, 0.55], M("#e8202a", 0.3, 0, on), [-0.75, t.top + 0.35, -0.4]); B(g, [1.3, 0.35, 0.55], M("#2a5ae8", 0.3, 0, on), [0.75, t.top + 0.35, -0.4]); void r; },
  van: (g, o) => { const col = o.color ?? "#f2f2f2"; car(g, { len: 12, wid: 5, body: 2.2, ride: 0.8, cab: [-5.8, 3.4, 0.2], cabH: 2.6, wheel: 1.1, color: col }, o);
    for (const sx of [-1, 1]) B(g, [0.04, 0.4, 9], M(o.color2 ?? "#2a6ac8", 0.4), [sx * 2.52, 2.4, -1]); },
  schoolBus: (g, o) => { const col = o.color ?? "#f2b818", bm = M(col, 0.4, 0.2), trim = M("#1a1a1c", 0.6);
    B(g, [5.2, 4.6, 20], bm, [0, 3.3, -1.5]); B(g, [5.0, 2.2, 3.2], bm, [0, 2.1, 10.1]);   // body + hood
    for (const sx of [-1, 1]) { for (let k = 0; k < 7; k++) B(g, [0.05, 1.5, 2.2], glassM(), [sx * 2.61, 4.4, 6.5 - k * 2.6]); for (const y of [2.3, 3.4]) B(g, [0.06, 0.18, 20], trim, [sx * 2.61, y, -1.5]); }
    B(g, [4.6, 1.8, 0.05], glassM(), [0, 4.6, 8.76]); B(g, [5.2, 0.3, 0.3], trim, [0, 1.05, 11.8]); B(g, [5.2, 0.3, 0.3], trim, [0, 1.05, -11.6]);
    const sign = canvasTex(256, 40, (c) => { c.fillStyle = col; c.fillRect(0, 0, 256, 40); c.fillStyle = "#1a1a1a"; c.font = "bold 30px sans-serif"; c.textAlign = "center"; c.fillText("SCHOOL BUS", 128, 32); });
    const sm = new THREE.Mesh(new THREE.PlaneGeometry(3.6, 0.6), new THREE.MeshStandardMaterial({ map: sign })); sm.position.set(0, 5.9, 8.77); g.add(sm);
    for (const sx of [-1, 1]) { B(g, [0.6, 0.6, 0.06], M("#fff6d8", 0.2, 0, o.lights ? 2.4 : 0.15), [sx * 1.9, 2.2, 11.72]); B(g, [0.5, 0.5, 0.06], M("#e82a2a", 0.3, 0, o.lights ? 2 : 0.25), [sx * 2.0, 2.4, -11.52]); B(g, [0.5, 0.5, 0.06], M("#e8382a", 0.3, 0, o.lights ? 1.4 : 0.3), [sx * 1.6, 5.5, 8.78]); }
    B(g, [0.08, 0.9, 0.9], M("#d8202a", 0.4), [-2.7, 3.2, 7.3]);   // stop arm
    for (const z of [7.6, -7]) for (const sx of [-1, 1]) wheel(g, 1.2, 0.7, [sx * 2.65, 1.2, z]); },
  iceCreamTruck: (g, o) => { const col = o.color ?? "#f2f2f2"; car(g, { len: 13, wid: 5, body: 2.0, ride: 0.8, cab: [-6.3, 3.8, 0.2], cabH: 3.0, wheel: 1.1, color: col }, o);
    const side = canvasTex(256, 128, (c) => { c.fillStyle = "#f6b2c8"; c.fillRect(0, 0, 256, 128); c.fillStyle = "#3a2a2a"; c.fillRect(30, 30, 130, 60); c.fillStyle = "#fff"; c.font = "bold 22px sans-serif"; c.fillText("ICE CREAM", 150, 118); for (let i = 0; i < 8; i++) { c.fillStyle = ["#5ac8e8", "#f2f2f2"][i % 2]; c.fillRect(i * 32, 0, 32, 14); } });
    for (const sx of [-1, 1]) { const m = new THREE.Mesh(new THREE.PlaneGeometry(9, 4.2), new THREE.MeshStandardMaterial({ map: side, roughness: 0.6 })); m.position.set(sx * 2.52, 3.3, -1.2); m.rotation.y = sx * Math.PI / 2; g.add(m); }
    const cone = new THREE.Group(); g.add(cone); cone.position.set(0, 5.6, -1.5); FOOD.iceCream(cone, { color: "#f6c2d8", color2: "#7a4a2e" }, () => 0.5); cone.scale.setScalar(2.6); },
};


// ---------------------------------------------------------------- toy cars a kid drives (added 2026-12-03, video 5)
// An open-top toy car, sized for a seated avatar at scale 1: one seat, a steering wheel, a little windscreen, a trunk
// lid behind the seat that cargo can be piled on. color2 = stripes and seat. len stretches the hood and trunk (9 = normal;
// 20 = "as long as a bus"). Read by the reel's actor "drive": userData.drive = seat top/z, wheel height/z.
const kidCar = (g: THREE.Group, o: Opts, style: "round" | "racer" | "truck") => {
  const col = o.color ?? "#e84a3a", c2 = o.color2 ?? "#f2f2ee", body = M(col, 0.32, 0.25), trim = M("#2a2a2e", 0.5), chrome = M("#d8d8dc", 0.2, 0.8);
  const L = o.len ?? 9, hw = style === "truck" ? 2.5 : 2.3, sz = -0.6;        // sz = seat centre
  const front = sz + 1.8 + (L - 9) * 0.45 + 2.6, back = sz - 1.4 - (L - 9) * 0.55 - 1.6;
  const ride = style === "truck" ? 0.85 : 0.6, sideTop = style === "racer" ? 2.0 : 2.35;
  // floor pan and the low sides around the cockpit
  B(g, [hw * 2, 0.5, front - back], body, [0, ride + 0.25, (front + back) / 2]);
  for (const sx of [-1, 1]) B(g, [0.35, sideTop - ride - 0.5, 3.4], body, [sx * (hw - 0.175), (sideTop + ride + 0.5) / 2, sz + 0.2]);
  // hood (in front of the cockpit) and trunk (behind the seat), each a solid block with a rounded nose
  const hoodH = style === "racer" ? 1.55 : style === "truck" ? 2.6 : 2.1, trunkH = style === "truck" ? 1.9 : 2.0;
  const hz0 = sz + 1.8, hl = front - hz0; B(g, [hw * 2, hoodH - ride, hl], body, [0, (hoodH + ride) / 2, hz0 + hl / 2]);
  const tz1 = sz - 1.4, tl = tz1 - back; B(g, [hw * 2, trunkH - ride, tl], body, [0, (trunkH + ride) / 2, back + tl / 2]);
  if (style === "round") for (const z of [front, back]) C(g, (hoodH - ride) / 2, (hoodH - ride) / 2, hw * 2, body, [0, (hoodH + ride) / 2 - 0.02, z], [0, 0, Math.PI / 2], 16);
  if (style === "truck") { for (const sx of [-1, 1]) B(g, [0.2, 0.8, tl], body, [sx * (hw - 0.1), trunkH + 0.4, back + tl / 2]); B(g, [hw * 2, 0.8, 0.2], body, [0, trunkH + 0.4, back + 0.1]); }
  if (style === "racer") { B(g, [hw * 2 + 0.4, 0.15, 1.0], trim, [0, trunkH + 0.9, back + 0.6]); for (const sx of [-1, 1]) B(g, [0.15, 0.9, 0.5], trim, [sx * 1.4, trunkH + 0.45, back + 0.6]);
    const n = canvasTex(64, 64, (c) => { c.fillStyle = "#f2f2ee"; c.beginPath(); c.arc(32, 32, 28, 0, Math.PI * 2); c.fill(); c.fillStyle = "#1a1a1a"; c.font = "bold 36px sans-serif"; c.textAlign = "center"; c.fillText("7", 32, 45); });
    for (const sx of [-1, 1]) { const m = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 1.2), new THREE.MeshStandardMaterial({ map: n, transparent: true })); m.position.set(sx * (hw + 0.01), ride + 0.9, hz0 + 1.2); m.rotation.y = sx * Math.PI / 2; g.add(m); } }
  // stripes down the hood and trunk
  for (const dx of [-0.45, 0.45]) { B(g, [0.4, 0.02, hl - 0.2], M(c2, 0.4), [dx, hoodH + 0.01, hz0 + hl / 2]); B(g, [0.4, 0.02, tl - 0.2], M(c2, 0.4), [dx, trunkH + 0.01, back + tl / 2]); }
  // seat with a backrest, dashboard, steering column and wheel, a small framed windscreen
  B(g, [2.4, 0.5, 1.6], M(c2, 0.8), [0, ride + 0.75, sz]); B(g, [2.4, 1.9, 0.4], M(c2, 0.8), [0, ride + 1.5, sz - 0.95]);
  B(g, [hw * 2 - 0.4, 0.5, 0.5], trim, [0, hoodH - 0.15, hz0 + 0.15]);
  const wy = hoodH + 0.25, wz = hz0 - 0.35;
  tube(g, [0, hoodH - 0.2, hz0 + 0.1], [0, wy, wz], 0.07, trim);
  add(g, new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.07, 6, 18), trim), [0, wy, wz], [-1.0, 0, 0]);
  const glass = new THREE.MeshStandardMaterial({ color: "#bfe0f2", roughness: 0.05, metalness: 0.2, transparent: true, opacity: 0.35 });
  B(g, [hw * 2 - 0.6, 0.9, 0.06], glass, [0, hoodH + 0.55, hz0 + 0.45], [-0.25, 0, 0]); for (const sx of [-1, 1]) tube(g, [sx * (hw - 0.3), hoodH, hz0 + 0.35], [sx * (hw - 0.3), hoodH + 1.0, hz0 + 0.6], 0.06, chrome);
  // lights, bumpers, grille, mirrors, wheels with arches
  const lit = o.lights ? 2.4 : 0.15;
  for (const sx of [-1, 1]) { C(g, 0.32, 0.32, 0.12, M("#fff6d8", 0.2, 0, lit), [sx * (hw - 0.6), (hoodH + ride) / 2 + 0.15, front + (style === "round" ? (hoodH - ride) / 2 : 0) + 0.04], [Math.PI / 2, 0, 0], 14);
    B(g, [0.5, 0.3, 0.08], M("#e82a2a", 0.3, 0, o.lights ? 2 : 0.25), [sx * (hw - 0.5), (trunkH + ride) / 2 + 0.2, back - (style === "round" ? (hoodH - ride) / 2 : 0) - 0.04]);
    B(g, [0.25, 0.2, 0.3], body, [sx * (hw + 0.1), hoodH + 0.1, hz0 + 0.2]); }
  const fb = front + (style === "round" ? (hoodH - ride) / 2 : 0), bb = back - (style === "round" ? (hoodH - ride) / 2 : 0);
  B(g, [hw * 2 + 0.2, 0.35, 0.3], chrome, [0, ride + 0.2, fb + 0.1]); B(g, [hw * 2 + 0.2, 0.35, 0.3], chrome, [0, ride + 0.2, bb - 0.1]);
  B(g, [1.4, 0.5, 0.05], trim, [0, (hoodH + ride) / 2, fb + 0.03]);
  const wr = style === "truck" ? 1.05 : 0.85, wz2 = [front - 1.4, back + 1.4];
  for (const z of wz2) for (const sx of [-1, 1]) { wheel(g, wr, 0.7, [sx * (hw + 0.05), wr, z]); B(g, [0.6, 0.2, wr * 2.3], M(shade(col, 0.7), 0.5), [sx * (hw + 0.05), wr * 2 + 0.05, z]); }
  if (o.lights) { const l = new THREE.SpotLight("#fff2d0", 40, 24, 0.5, 0.6, 1.4); l.position.set(0, ride + 1, fb + 0.3); l.target.position.set(0, 0, fb + 10); g.add(l, l.target); }
  g.userData.drive = { seat: [ride + 1.0, sz], wheel: [wy, wz], trunk: [trunkH, back + tl / 2, tl], hood: [hoodH, hz0 + hl / 2, hl], width: hw * 2 };
};

// ---------------------------------------------------------------- bicycles (face +z; 1 stud ~ 35 cm, wheels 2 studs across)
const bikeWheel = (g: THREE.Group, r: number, pos: V3, tyre = "#1a1a1c", spokes = 12, rim = "#c8c8cc") => {
  const spin = new THREE.Group(); spin.position.set(...pos); spin.userData.wheel = r; g.add(spin);
  add(spin, new THREE.Mesh(new THREE.TorusGeometry(r - 0.06, 0.08, 8, 28), M(tyre, 0.85)), [0, 0, 0], [0, Math.PI / 2, 0]);
  add(spin, new THREE.Mesh(new THREE.TorusGeometry(r - 0.15, 0.03, 6, 28), M(rim, 0.3, 0.7)), [0, 0, 0], [0, Math.PI / 2, 0]);
  for (let k = 0; k < spokes; k++) { const a = (k / spokes) * Math.PI * 2; tube(spin, [0, 0, 0], [0, Math.sin(a) * (r - 0.15), Math.cos(a) * (r - 0.15)], 0.012, M(rim, 0.3, 0.7)); }
  C(spin, 0.09, 0.09, 0.22, M("#5a5a60", 0.4, 0.6), [0, 0, 0], [0, 0, Math.PI / 2], 10);
  return spin;
};
type BikeSpec = { r: number; wb: number; color: string; seatH: number; barH: number; low?: boolean; basket?: boolean; train?: boolean; fat?: boolean; bar?: number };
const bike = (g: THREE.Group, s: BikeSpec, z0 = 0) => {
  const fm = M(s.color, 0.35, 0.4), metal = M("#9a9aa0", 0.3, 0.7), dark = M("#1a1a1c", 0.6);
  const rear: V3 = [0, s.r, z0 - s.wb / 2], front: V3 = [0, s.r, z0 + s.wb / 2];
  bikeWheel(g, s.r, rear, "#1a1a1c", s.fat ? 0 : 12); bikeWheel(g, s.r, front, "#1a1a1c", s.fat ? 0 : 12);
  if (s.fat) for (const w of [rear, front]) { for (let k = 0; k < 5; k++) { const a = (k / 5) * Math.PI * 2; tube(g, w, [0, w[1] + Math.sin(a) * (s.r - 0.15), w[2] + Math.cos(a) * (s.r - 0.15)], 0.05, M(s.color, 0.35, 0.4)); } }
  const crank: V3 = [0, s.r * 0.85, z0 - s.wb * 0.05], seatTop: V3 = [0, s.seatH, z0 - s.wb * 0.2], head: V3 = [0, s.barH - 0.35, z0 + s.wb * 0.36];
  const t = s.fat ? 0.09 : 0.065;
  tube(g, crank, seatTop, t, fm);                                        // seat tube
  tube(g, s.low ? [0, s.r * 0.95, crank[2] + 0.2] : seatTop.map((v, i) => (i === 1 ? v - 0.25 : v)) as V3, head, t, fm);   // top tube (dropped on a step-through)
  tube(g, crank, [0, head[1] - 0.25, head[2]], t, fm);                    // down tube
  tube(g, crank, rear, t * 0.8, fm); tube(g, [0, seatTop[1] - 0.25, seatTop[2]], rear, t * 0.8, fm);   // chain and seat stays
  tube(g, [0, head[1] + 0.25, head[2] - 0.05], front, t * 0.9, fm);       // fork
  tube(g, head, [0, s.barH, head[2] - 0.15], t, metal);                   // stem
  const hb = s.bar ?? 0.75;   // half the handlebar width (wide = a rider's hands, 1.5 from the middle)
  tube(g, [-hb, s.barH, head[2] - 0.2], [hb, s.barH, head[2] - 0.2], 0.05, metal);
  for (const sx of [-1, 1]) C(g, 0.07, 0.07, 0.4, dark, [sx * (hb + 0.1), s.barH, head[2] - 0.2], [0, 0, Math.PI / 2], 8);
  // where a rider goes (read by the reel's "ride"): saddle top, grips, crank and the bell
  g.userData.ride = { seat: [s.seatH + 0.15, seatTop[2] - 0.05], grip: [s.barH, head[2] - 0.2, hb + 0.1], crank: [crank[1], crank[2]], r: s.r };
  B(g, [0.42, 0.14, 0.8], dark, [0, s.seatH + 0.08, seatTop[2] - 0.05]);  // saddle
  C(g, 0.33, 0.33, 0.05, metal, crank, [0, 0, Math.PI / 2], 16);
  const cr = new THREE.Group(); cr.position.set(...crank); g.add(cr); g.userData.crankSpin = cr;
  for (const sx of [-1, 1]) { B(cr, [0.06, 0.06, 0.6], metal, [sx * 0.2, 0, 0], [sx * 0.9, 0, 0]); B(cr, [0.3, 0.06, 0.18], dark, [sx * 0.32, sx * 0.23, sx * 0.18]); }
  tube(g, [0.12, crank[1] + 0.33, crank[2]], [0.12, rear[1] + 0.12, rear[2]], 0.02, dark); tube(g, [0.12, crank[1] - 0.33, crank[2]], [0.12, rear[1] - 0.12, rear[2]], 0.02, dark);  // chain
  if (s.basket) { const bk = M("#b8884a", 0.9); B(g, [1.1, 0.7, 0.8], bk, [0, s.barH - 0.2, head[2] + 0.55]); for (let k = 0; k < 4; k++) B(g, [1.12, 0.04, 0.82], M("#8a6234", 0.9), [0, s.barH - 0.45 + k * 0.17, head[2] + 0.55]); }
  if (s.train) for (const sx of [-1, 1]) { tube(g, [sx * 0.1, s.r, rear[2]], [sx * 0.75, s.r * 0.6, rear[2] - 0.1], 0.04, metal); bikeWheel(g, s.r * 0.4, [sx * 0.8, s.r * 0.4, rear[2] - 0.1], "#f2f2f2", 6); }
  // reflector and bell
  B(g, [0.25, 0.18, 0.05], M("#e82a2a", 0.3, 0, 0.3), [0, seatTop[1] - 0.15, seatTop[2] - 0.25]);
  C(g, 0.1, 0.1, 0.08, M("#c8c8cc", 0.2, 0.8), [0.45, s.barH + 0.08, head[2] - 0.2], [0, 0, 0], 10);
};
const BIKES: Record<string, (g: THREE.Group, o: Opts, r: () => number) => void> = {
  bike: (g, o) => bike(g, { r: 1.0, wb: 3.4, color: o.color ?? "#2a8ae8", seatH: 2.55, barH: 2.75, bar: o.wide ? 1.4 : undefined }),
  bmx: (g, o) => bike(g, { r: 0.75, wb: 2.6, color: o.color ?? "#e8382a", seatH: 1.75, barH: 2.4, fat: true, bar: o.wide ? 1.4 : undefined }),
  cruiser: (g, o) => bike(g, { r: 1.0, wb: 3.6, color: o.color ?? "#7ad8c8", seatH: 2.5, barH: 2.9, low: true, basket: true, bar: o.wide ? 1.4 : undefined }),
  kidsBike: (g, o) => bike(g, { r: 0.6, wb: 2.0, color: o.color ?? "#f26ab8", seatH: 1.55, barH: 1.9, train: true, low: true, bar: o.wide ? 1.4 : undefined }),
  tandem: (g, o) => { bike(g, { r: 1.0, wb: 3.4, color: o.color ?? "#f2a82a", seatH: 2.55, barH: 2.75 }, 1.0); const fm = M(o.color ?? "#f2a82a", 0.35, 0.4);
    tube(g, [0, 0.85, -0.6], [0, 0.85, -2.6], 0.065, fm); tube(g, [0, 0.85, -2.6], [0, 2.55, -3.0], 0.065, fm); B(g, [0.42, 0.14, 0.8], M("#1a1a1c", 0.6), [0, 2.63, -3.05]);
    tube(g, [0, 2.3, -3.0], [0, 2.3, -1.0], 0.06, fm); tube(g, [-0.5, 2.6, -2.4], [0.5, 2.6, -2.4], 0.05, M("#9a9aa0", 0.3, 0.7)); tube(g, [0, 2.3, -2.4], [0, 2.6, -2.4], 0.05, M("#9a9aa0", 0.3, 0.7));
    bikeWheel(g, 1.0, [0, 1.0, -3.9]); tube(g, [0, 0.85, -2.6], [0, 1.0, -3.9], 0.05, fm); tube(g, [0, 2.3, -3.0], [0, 1.0, -3.9], 0.05, fm);
    C(g, 0.33, 0.33, 0.05, M("#9a9aa0", 0.3, 0.7), [0, 0.85, -2.6], [0, 0, Math.PI / 2], 16); },
  tricycle: (g, o) => { const fm = M(o.color ?? "#e8382a", 0.35, 0.4), metal = M("#9a9aa0", 0.3, 0.7);
    bikeWheel(g, 0.75, [0, 0.75, 1.0], "#1a1a1c", 10); for (const sx of [-1, 1]) bikeWheel(g, 0.45, [sx * 0.9, 0.45, -0.9], "#1a1a1c", 8);
    tube(g, [-0.9, 0.45, -0.9], [0.9, 0.45, -0.9], 0.07, metal); tube(g, [0, 0.45, -0.9], [0, 1.6, 0.75], 0.08, fm); tube(g, [0, 1.6, 0.75], [0, 0.75, 1.0], 0.07, fm);
    tube(g, [0, 1.6, 0.75], [0, 2.0, 0.6], 0.06, metal); tube(g, [-0.6, 2.0, 0.6], [0.6, 2.0, 0.6], 0.05, metal); for (const sx of [-1, 1]) C(g, 0.07, 0.07, 0.3, M("#f2f2f2"), [sx * 0.68, 2.0, 0.6], [0, 0, Math.PI / 2], 8);
    B(g, [0.6, 0.16, 0.7], M("#1a1a1c", 0.6), [0, 1.25, -0.35]); B(g, [1.4, 0.1, 0.7], fm, [0, 0.62, -1.35]);
    for (const sx of [-1, 1]) B(g, [0.25, 0.06, 0.15], M("#1a1a1c"), [sx * 0.3, 0.75 + sx * 0.1, 1.0]); },
};

// a plain table to serve food on (top at 2.8, 7 x 3.4): color = wood, color2 = a tablecloth
const FURNITURE: Record<string, (g: THREE.Group, o: Opts, r: () => number) => void> = {
  // cargo to pile on a car (added 2026-12-03, video 5): a sofa, a floor lamp, a stack of pizza boxes, a suitcase,
  // a tied bundle of shopping bags, a boxed TV and a potted plant. Base at y 0, front +z.
  sofa: (g, o) => { const c = M(o.color ?? "#c86a4a", 0.9), c2 = M(shade(o.color ?? "#c86a4a", 0.8), 0.9);
    B(g, [5, 0.9, 2.2], c, [0, 0.75, 0]); B(g, [5, 1.6, 0.6], c, [0, 1.6, -0.8]); for (const sx of [-1, 1]) B(g, [0.6, 1.3, 2.2], c2, [sx * 2.5, 1.0, 0]);
    for (const sx of [-1, 1]) B(g, [2.3, 0.35, 1.7], c2, [sx * 1.2, 1.37, 0.15]); for (const sx of [-1, 1]) for (const sz of [-1, 1]) B(g, [0.25, 0.3, 0.25], M("#3a2a1e"), [sx * 2.3, 0.15, sz * 0.9]); },
  floorLamp: (g, o) => { C(g, 0.5, 0.55, 0.15, M("#2a2a2e", 0.4, 0.5), [0, 0.08, 0]); C(g, 0.06, 0.06, 4, M("#2a2a2e", 0.4, 0.5), [0, 2.1, 0]);
    const sh = C(g, 0.45, 0.85, 1.0, M(o.color ?? "#f2e2b0", 0.8, 0, o.lights ? 1.2 : 0.1), [0, 4.3, 0], [0, 0, 0], 14); (sh.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide; },
  pizzaBoxes: (g, o, r) => { for (let k = 0; k < 5; k++) { const b = B(g, [1.8, 0.22, 1.8], M(k % 2 ? "#e8d8b8" : "#dccaa4", 0.9), [(r() - 0.5) * 0.25, 0.12 + k * 0.23, (r() - 0.5) * 0.25], [0, (r() - 0.5) * 0.3, 0]); void b;
      B(g, [0.6, 0.01, 0.6], M(o.color ?? "#d8382a", 0.6), [0, 0.24 + k * 0.23, 0]); } },
  suitcase: (g, o) => { const c = M(o.color ?? "#3a6ac8", 0.4, 0.2); B(g, [2.0, 1.4, 0.8], c, [0, 0.75, 0]); for (const x of [-0.6, 0, 0.6]) B(g, [0.06, 1.42, 0.82], M(shade(o.color ?? "#3a6ac8", 0.75), 0.4), [x, 0.75, 0]);
    tube(g, [-0.3, 1.45, 0], [-0.3, 1.75, 0], 0.05, M("#2a2a2e")); tube(g, [0.3, 1.45, 0], [0.3, 1.75, 0], 0.05, M("#2a2a2e")); tube(g, [-0.3, 1.75, 0], [0.3, 1.75, 0], 0.05, M("#2a2a2e")); },
  bags: (g, o, r) => { const cols = [o.color ?? "#e84a6a", "#f2c83a", "#4ab8e8", "#f2f2ee", "#8ad84a"];
    for (let k = 0; k < 5; k++) { const x = (k - 2) * 0.55, h = 1.0 + r() * 0.5; B(g, [0.9, h, 0.5], M(cols[k], 0.8), [x, h / 2, (k % 2) * 0.35 - 0.15], [0, (r() - 0.5) * 0.4, 0]);
      add(g, new THREE.Mesh(new THREE.TorusGeometry(0.22, 0.04, 5, 12, Math.PI), M("#2a2a2e")), [x, h, (k % 2) * 0.35 - 0.15]); } },
  tvBox: (g, o) => { B(g, [3, 2.0, 0.7], M("#c8a878", 0.9), [0, 1.0, 0]); const t = canvasTex(128, 96, (c) => { c.fillStyle = "#c8a878"; c.fillRect(0, 0, 128, 96); c.fillStyle = "#1a1a1e"; c.fillRect(14, 14, 100, 60); c.fillStyle = o.color ?? "#5ab8e8"; c.fillRect(20, 20, 88, 48); c.fillStyle = "#1a1a1e"; c.font = "bold 14px sans-serif"; c.fillText("BIG TV", 40, 90); });
    for (const z of [0.36, -0.36]) { const m = new THREE.Mesh(new THREE.PlaneGeometry(3, 2), new THREE.MeshStandardMaterial({ map: t, roughness: 0.9 })); m.position.set(0, 1.0, z); m.rotation.y = z < 0 ? Math.PI : 0; g.add(m); } },
  plant: (g, o, r) => { C(g, 0.55, 0.42, 0.9, M(o.color2 ?? "#c8643a", 0.8), [0, 0.45, 0]); for (let k = 0; k < 9; k++) { const a = k * 0.7, h = 1.2 + r() * 1.2; const lf = B(g, [0.25, h, 0.08], M(o.color ?? "#3a9a3a", 0.7), [Math.cos(a) * 0.2, 0.9 + h / 2, Math.sin(a) * 0.2], [Math.sin(a) * 0.4, a, Math.cos(a) * 0.4]); void lf; } },
  boxes: (g, o, r) => { for (const [x, y, z, w] of [[0, 0, 0, 1.6], [0.1, 1.6, 0.05, 1.3], [1.4, 0, 0.2, 1.1]] as const) { B(g, [w, w, w], M(shade(o.color ?? "#c8a070", 0.9 + r() * 0.2), 0.9), [x, y + w / 2, z], [0, (r() - 0.5) * 0.3, 0]); B(g, [w + 0.02, 0.12, 0.25], M("#d8c8a0", 0.6), [x, y + w, z]); } },

  // a folded paper map held open (added 2026-12-03, video 4): green land, blue water, roads and a red route with a star
  map: (g, o) => {
    const t = canvasTex(256, 192, (c) => {
      c.fillStyle = "#e8e2c8"; c.fillRect(0, 0, 256, 192); c.fillStyle = "#a8d098"; c.fillRect(0, 0, 150, 192); c.fillStyle = "#9cc8e8"; c.beginPath(); c.ellipse(220, 40, 60, 50, 0, 0, Math.PI * 2); c.fill();
      c.strokeStyle = "#f2f2ea"; c.lineWidth = 7; for (const [a, b, d, e] of [[0, 60, 256, 80], [0, 140, 256, 120], [70, 0, 90, 192], [180, 0, 170, 192]]) { c.beginPath(); c.moveTo(a, b); c.lineTo(d, e); c.stroke(); }
      c.strokeStyle = o.color ?? "#d8343a"; c.lineWidth = 4; c.setLineDash([8, 6]); c.beginPath(); c.moveTo(40, 170); c.quadraticCurveTo(120, 100, 200, 60); c.stroke(); c.setLineDash([]);
      c.fillStyle = o.color ?? "#d8343a"; c.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + (i * Math.PI) / 5, rr = i % 2 ? 5 : 12; c.lineTo(200 + Math.cos(a) * rr, 60 + Math.sin(a) * rr); } c.fill();
      c.strokeStyle = "rgba(0,0,0,0.18)"; c.lineWidth = 2; for (const x of [85, 170]) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, 192); c.stroke(); }
    });
    const paper = new THREE.MeshStandardMaterial({ map: t, roughness: 0.9, side: THREE.DoubleSide });
    // three panels folded like a zigzag, facing forward (+z)
    for (let k = 0; k < 3; k++) { const pg = new THREE.PlaneGeometry(0.62, 1.1); const uv = pg.attributes.uv as THREE.BufferAttribute; for (let i = 0; i < uv.count; i++) uv.setX(i, (uv.getX(i) + k) / 3);
      add(g, new THREE.Mesh(pg, paper), [(k - 1) * 0.6, 0.55, k === 1 ? 0.05 : 0], [0, (k - 1) * -0.25, 0]); }
  },
  /** Grandma's kitchen table (added 2026-12-04, "mirror"): top at 2.6, 4.6 x 3.0, plank top with a rounded overhang, an
   *  apron, four turned legs, a checked tablecloth runner, a placemat in the middle (for a bowl), salt and pepper, a
   *  teapot, a little vase of flowers and a folded napkin. color = wood, color2 = the checks */
  kitchenTable: (g, o, r) => {
    const wood = M(o.color ?? "#a8703e", 0.55), dark = M(shade(o.color ?? "#a8703e", 0.75), 0.55), top = 2.6;
    const planks = canvasTex(256, 128, (c) => { c.fillStyle = o.color ?? "#a8703e"; c.fillRect(0, 0, 256, 128); for (let i = 0; i < 5; i++) { c.fillStyle = `rgba(${i % 2 ? "255,255,255,0.06" : "0,0,0,0.06"})`; c.fillRect(0, i * 25.6, 256, 25.6); c.fillStyle = "rgba(0,0,0,0.3)"; c.fillRect(0, i * 25.6, 256, 2); }
      c.strokeStyle = "rgba(60,30,10,0.18)"; for (let i = 0; i < 30; i++) { const y = r() * 128; c.beginPath(); c.moveTo(0, y); c.bezierCurveTo(90, y + r() * 6 - 3, 170, y + r() * 6 - 3, 256, y); c.stroke(); } });
    B(g, [4.6, 0.22, 3.0], [dark, dark, new THREE.MeshStandardMaterial({ map: planks, roughness: 0.5 }), dark, wood, wood] as unknown as THREE.Material, [0, top - 0.11, 0]);
    for (const sz of [-1, 1]) C(g, 0.11, 0.11, 4.6, wood, [0, top - 0.11, sz * 1.5], [0, 0, Math.PI / 2], 10);       // rounded long edges
    for (const sx of [-1, 1]) C(g, 0.11, 0.11, 3.0, wood, [sx * 2.3, top - 0.11, 0], [Math.PI / 2, 0, 0], 10);
    for (const sz of [-1, 1]) B(g, [3.9, 0.45, 0.12], dark, [0, top - 0.45, sz * 1.2]); for (const sx of [-1, 1]) B(g, [0.12, 0.45, 2.3], dark, [sx * 1.95, top - 0.45, 0]);   // apron
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) {                                                  // turned legs
      const x = sx * 1.9, z = sz * 1.15;
      B(g, [0.34, 0.5, 0.34], wood, [x, top - 0.47, z]);
      C(g, 0.15, 0.12, 0.7, wood, [x, 1.6, z]); S(g, 0.2, dark, [x, 1.2, z], [1, 0.55, 1], 12); C(g, 0.12, 0.16, 0.8, wood, [x, 0.7, z]); S(g, 0.17, dark, [x, 0.22, z], [1, 0.6, 1], 12); C(g, 0.13, 0.1, 0.18, dark, [x, 0.09, z]);
    }
    const checks = canvasTex(128, 64, (c) => { c.fillStyle = "#fbf8f2"; c.fillRect(0, 0, 128, 64); c.fillStyle = o.color2 ?? "#c84a4a"; c.globalAlpha = 0.75; for (let i = 0; i < 16; i++) for (let j = 0; j < 8; j++) if ((i + j) % 2) c.fillRect(i * 8, j * 8, 8, 8); c.globalAlpha = 1; c.fillStyle = o.color2 ?? "#c84a4a"; c.fillRect(0, 0, 128, 3); c.fillRect(0, 61, 128, 3); });
    B(g, [4.9, 0.03, 1.5], new THREE.MeshStandardMaterial({ map: checks, roughness: 0.9 }), [0, top + 0.015, 0]);                       // runner, hanging over the ends
    for (const sx of [-1, 1]) B(g, [0.03, 0.5, 1.5], new THREE.MeshStandardMaterial({ map: checks, roughness: 0.9 }), [sx * 2.44, top - 0.24, 0]);
    C(g, 0.75, 0.75, 0.02, M("#e8d8a8", 0.8), [0, top + 0.04, 0], [0, 0, 0], 24);                                                          // woven placemat
    for (const [x, c0] of [[-1.75, "#f4f2ec"], [-1.45, "#3a3a3e"]] as const) { C(g, 0.1, 0.12, 0.3, M(c0, 0.3), [x, top + 0.18, 0.75]); S(g, 0.1, M("#c8ccd4", 0.2, 0.7), [x, top + 0.34, 0.75], [1, 0.6, 1], 10); }   // salt, pepper
    S(g, 0.38, M("#5a8ab8", 0.3), [1.5, top + 0.36, -0.6], [1, 0.85, 1], 16); C(g, 0.12, 0.16, 0.1, M("#5a8ab8", 0.3), [1.5, top + 0.72, -0.6]); S(g, 0.07, M("#f4f2ec", 0.3), [1.5, top + 0.8, -0.6]);   // teapot
    tube(g, [1.2, top + 0.3, -0.6], [0.95, top + 0.55, -0.6], 0.06, M("#5a8ab8", 0.3));
    add(g, new THREE.Mesh(new THREE.TorusGeometry(0.2, 0.04, 6, 14, Math.PI), M("#5a8ab8", 0.3)), [1.88, top + 0.4, -0.6], [0, 0, Math.PI / 2]);
    C(g, 0.12, 0.16, 0.42, M("#e8f0f4", 0.1), [1.6, top + 0.21, 0.65]); for (let k = 0; k < 5; k++) { tube(g, [1.6, top + 0.4, 0.65], [1.6 + (r() - 0.5) * 0.4, top + 0.85, 0.65 + (r() - 0.5) * 0.3], 0.02, M("#3a8a3a")); S(g, 0.09, M(["#f2d84a", "#e86a8a", "#f8f4ec"][k % 3], 0.7), [1.6 + (r() - 0.5) * 0.45, top + 0.88 + r() * 0.1, 0.65 + (r() - 0.5) * 0.3], [1, 1, 1], 8); }   // vase
    B(g, [0.5, 0.05, 0.5], M("#f2d8e0", 0.9), [-0.95, top + 0.05, 0.55], [0, 0.3, 0]); B(g, [0.5, 0.04, 0.25], M("#e8c8d4", 0.9), [-0.95, top + 0.09, 0.5], [0, 0.3, 0]);   // napkin
  },
  // ---- Wild West pack (added 2026-12-05, "sheriff"); toy scale like the food
  /** a smartphone, screen lit (color = case, color2 = screen glow); stands on its edge, screen to +z */
  phone: (g, o) => {
    B(g, [0.62, 1.2, 0.1], M(o.color ?? "#1e1e24", 0.35, 0.3), [0, 0.6, 0]);
    const scr = canvasTex(64, 128, (c) => { const gr = c.createLinearGradient(0, 0, 0, 128); gr.addColorStop(0, o.color2 ?? "#5ac8f0"); gr.addColorStop(1, "#8a5ae8"); c.fillStyle = gr; c.fillRect(0, 0, 64, 128);
      c.fillStyle = "#ffffff"; c.font = "bold 22px sans-serif"; c.textAlign = "center"; c.fillText("7:00", 32, 44); c.beginPath(); c.arc(32, 86, 14, 0, Math.PI * 2); c.fill(); c.fillStyle = "#e84a4a"; c.beginPath(); c.arc(32, 86, 9, 0, Math.PI * 2); c.fill(); });
    const sm = new THREE.MeshStandardMaterial({ map: scr, emissive: new THREE.Color("#ffffff"), emissiveMap: scr, emissiveIntensity: 0.9, roughness: 0.2 });
    add(g, new THREE.Mesh(new THREE.PlaneGeometry(0.54, 1.08), sm), [0, 0.6, 0.052]);
  },
  /** the same phone with a dead, black screen (and a tiny empty battery) */
  deadPhone: (g, o) => {
    B(g, [0.62, 1.2, 0.1], M(o.color ?? "#1e1e24", 0.35, 0.3), [0, 0.6, 0]);
    B(g, [0.54, 1.08, 0.01], M("#060608", 0.08, 0.2), [0, 0.6, 0.052]);
    B(g, [0.16, 0.08, 0.012], M("#c83a3a", 0.5), [0, 0.6, 0.058]); B(g, [0.03, 0.04, 0.012], M("#c83a3a", 0.5), [0.095, 0.6, 0.058]);
  },
  /** a grape juice box with a straw */
  juiceBox: (g, o) => {
    const lab = canvasTex(64, 96, (c) => { c.fillStyle = o.color ?? "#7a3ac8"; c.fillRect(0, 0, 64, 96); c.fillStyle = "#f2f0ea"; c.fillRect(6, 30, 52, 34);
      c.fillStyle = "#5a2a9a"; for (const [x, y] of [[24, 42], [34, 42], [44, 42], [29, 52], [39, 52], [34, 61]]) { c.beginPath(); c.arc(x - 2, y - 4, 5, 0, Math.PI * 2); c.fill(); }
      c.fillStyle = "#4a9a3a"; c.fillRect(30, 30, 4, 6); });
    const lm = new THREE.MeshStandardMaterial({ map: lab, roughness: 0.6 }), side = M(o.color ?? "#7a3ac8", 0.6);
    B(g, [0.62, 0.95, 0.42], [side, side, M("#e8e4dc", 0.6), side, lm, lm], [0, 0.48, 0]);
    const straw = C(g, 0.035, 0.035, 0.6, M("#f2f2f2", 0.4), [0.16, 1.15, 0.05]); straw.rotation.z = -0.25;
  },
  /** a wooden barrel; color2 = hoops. Its lid is a separate kind (barrelLid) so it can lift */
  barrel: (g, o) => {
    const wood = M(o.color ?? "#8a5a32", 0.85), hoop = M(o.color2 ?? "#3a3432", 0.5, 0.5);
    C(g, 1.25, 1.25, 3.2, wood, [0, 1.6, 0], [0, 0, 0], 18); C(g, 1.38, 1.38, 1.4, wood, [0, 1.6, 0], [0, 0, 0], 18);
    for (const y of [0.35, 1.05, 2.15, 2.85]) C(g, y > 0.6 && y < 2.6 ? 1.41 : 1.28, y > 0.6 && y < 2.6 ? 1.41 : 1.28, 0.14, hoop, [0, y, 0], [0, 0, 0], 18);
    C(g, 1.12, 1.12, 0.06, M("#1a120c", 0.9), [0, 3.17, 0], [0, 0, 0], 18); // dark inside, seen when the lid is off
    for (let i = 0; i < 9; i++) { const a = (i / 9) * Math.PI * 2; B(g, [0.04, 3.1, 0.06], M(shade(o.color ?? "#8a5a32", 0.6), 0.9), [Math.sin(a) * 1.3, 1.6, Math.cos(a) * 1.3], [0, a, 0]); } // stave lines
  },
  barrelLid: (g, o) => { C(g, 1.22, 1.22, 0.16, M(o.color ?? "#7a4a2a", 0.85), [0, 0.08, 0], [0, 0, 0], 18); B(g, [0.24, 0.12, 0.5], M("#3a3432", 0.5, 0.5), [0, 0.2, 0]); },
  /** a plank sign with painted text (text); color = board, color2 = paint */
  sign: (g, o) => {
    const w = o.len ?? 6, t = canvasTex(512, 128, (c) => { c.fillStyle = o.color ?? "#c8a878"; c.fillRect(0, 0, 512, 128); c.strokeStyle = "rgba(0,0,0,0.25)"; for (let i = 1; i < 3; i++) { c.beginPath(); c.moveTo(0, i * 43); c.lineTo(512, i * 43); c.stroke(); }
      c.fillStyle = o.color2 ?? "#2a1a10"; c.textAlign = "center"; c.textBaseline = "middle"; let sz = 84; c.font = `bold ${sz}px Georgia, serif`; const tx = o.text ?? "SHERIFF";
      while (c.measureText(tx).width > 470) { sz -= 4; c.font = `bold ${sz}px Georgia, serif`; } c.fillText(tx, 256, 68); });
    B(g, [w, w / 4, 0.14], [M(o.color ?? "#c8a878"), M(o.color ?? "#c8a878"), M(o.color ?? "#c8a878"), M(o.color ?? "#c8a878"), new THREE.MeshStandardMaterial({ map: t, roughness: 0.85 }), M(o.color ?? "#c8a878")], [0, w / 8, 0]);
  },
  /** a paint pot with a brush */
  paintPot: (g, o) => { C(g, 0.35, 0.32, 0.5, M("#8a8a90", 0.4, 0.5), [0, 0.25, 0]); C(g, 0.3, 0.3, 0.02, M(o.color ?? "#2a1a10", 0.3), [0, 0.5, 0]); B(g, [0.08, 0.9, 0.08], M("#a8784a"), [0.12, 0.8, 0], [0, 0, -0.3]); },
  table: (g, o) => { const wood = M(o.color ?? "#8a5a3a", 0.6); B(g, [7, 0.25, 3.4], wood, [0, 2.68, 0]); for (const sx of [-1, 1]) for (const sz of [-1, 1]) B(g, [0.3, 2.55, 0.3], wood, [sx * 3.2, 1.28, sz * 1.4]);
    if (o.color2) { const cl = canvasTex(64, 64, (c) => { c.fillStyle = "#f6f2ea"; c.fillRect(0, 0, 64, 64); c.fillStyle = o.color2!; for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) if ((i + j) % 2) c.fillRect(i * 8, j * 8, 8, 8); }); cl.wrapS = cl.wrapT = THREE.RepeatWrapping; cl.repeat.set(3, 1.5);
      B(g, [7.3, 0.04, 3.7], new THREE.MeshStandardMaterial({ map: cl, roughness: 0.9 }), [0, 2.82, 0]); for (const sz of [-1, 1]) B(g, [7.3, 0.7, 0.04], new THREE.MeshStandardMaterial({ map: cl, roughness: 0.9 }), [0, 2.48, sz * 1.85]); } },
  // ---- added 2026-12-05 ("pirate")
  /** an inflatable flamingo swim ring lying on the ground or deck (diameter ~3.4 at scale 1): glossy ring, S-neck, head
   *  and beak, a valve; grows smoothly with "grow" keys (scale 1 = worn size, 12 = taller than the sail) */
  flamingo: (g, o) => {
    const pink = M(o.color ?? "#f58ab8", 0.3), hi = M("#ffffff", 0.25);
    const ring = new THREE.Mesh(new THREE.TorusGeometry(1.4, 0.42, 16, 36), pink); ring.rotation.x = Math.PI / 2; ring.scale.set(1, 1, 0.9); add(g, ring, [0, 0.42, 0], [Math.PI / 2, 0, 0]);
    const sh = new THREE.Mesh(new THREE.TorusGeometry(1.4, 0.08, 6, 36, Math.PI * 0.6), hi); add(g, sh, [0, 0.72, 0], [Math.PI / 2, 0, Math.PI * 0.2]);
    for (let k = 0; k < 22; k++) { const u = k / 21; S(g, 0.32 - u * 0.05, pink, [0, 0.5 + u * 2.7, 1.3 + Math.sin(u * Math.PI * 1.1) * 0.45 - u * 0.35]); }
    const hy = 3.3, hz = 0.95; S(g, 0.46, pink, [0, hy, hz + 0.1], [0.9, 0.95, 1.2]);
    C(g, 0.16, 0.08, 0.5, M("#f2efe8", 0.35), [0, hy - 0.05, hz + 0.6], [Math.PI / 2 + 0.5, 0, 0]);
    C(g, 0.08, 0.02, 0.26, M("#141214", 0.35), [0, hy - 0.22, hz + 0.78], [Math.PI / 2 + 1.0, 0, 0]);
    for (const sx of [-1, 1]) { S(g, 0.1, M("#ffffff", 0.3), [sx * 0.26, hy + 0.22, hz + 0.3]); S(g, 0.05, M("#111111", 0.3), [sx * 0.3, hy + 0.23, hz + 0.37]); }
    for (let k = 0; k < 3; k++) { const c = new THREE.Mesh(new THREE.ConeGeometry(0.22, 0.7, 6), pink); add(g, c, [-0.25 + k * 0.25, 0.75, -1.65], [-0.9, 0, (k - 1) * 0.3]); }
    C(g, 0.07, 0.07, 0.14, M(shade(o.color ?? "#f58ab8", 0.6), 0.4), [1.45, 0.45, -0.6], [0, 0, Math.PI / 2]);
  },
  /** a brass spyglass (length ~1.6), pointing along +z */
  telescope: (g) => {
    const brass = M("#c8a040", 0.25, 0.75), lea = M("#4a2e1a", 0.8);
    C(g, 0.11, 0.11, 0.7, lea, [0, 0, -0.25], [Math.PI / 2, 0, 0]); C(g, 0.13, 0.13, 0.08, brass, [0, 0, 0.12], [Math.PI / 2, 0, 0]);
    C(g, 0.1, 0.1, 0.5, brass, [0, 0, 0.35], [Math.PI / 2, 0, 0]); C(g, 0.085, 0.085, 0.4, brass, [0, 0, 0.75], [Math.PI / 2, 0, 0]);
    C(g, 0.14, 0.12, 0.12, brass, [0, 0, 0.96], [Math.PI / 2, 0, 0]); C(g, 0.12, 0.12, 0.08, M("#9ad8f2", 0.05, 0.3), [0, 0, 1.0], [Math.PI / 2, 0, 0]);
  },
  /** a lost flag floating flat on the sea (the navy's), with a broken pole */
  floatingFlag: (g, o) => {
    const t = canvasTex(256, 160, (c) => { c.fillStyle = "#1e2a6a"; c.fillRect(0, 0, 256, 160); c.strokeStyle = "#e8c050"; c.lineWidth = 9; c.beginPath(); c.moveTo(128, 35); c.lineTo(128, 125); c.stroke(); c.beginPath(); c.arc(128, 80, 42, 0.25 * Math.PI, 0.75 * Math.PI); c.stroke(); c.beginPath(); c.moveTo(103, 52); c.lineTo(153, 52); c.stroke(); c.fillStyle = "#f2efe8"; c.fillRect(0, 0, 256, 9); c.fillRect(0, 151, 256, 9); });
    const geo = new THREE.PlaneGeometry(5, 3.2, 10, 6), pos = geo.attributes.position as THREE.BufferAttribute;
    for (let i = 0; i < pos.count; i++) pos.setZ(i, Math.sin(pos.getX(i) * 1.7) * 0.12 + Math.cos(pos.getY(i) * 2.1) * 0.08);
    geo.computeVertexNormals();
    add(g, new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: t, roughness: 0.9, side: THREE.DoubleSide })), [0, 0.05, 0], [-Math.PI / 2, 0, 0.2]);
    C(g, 0.08, 0.08, 3.4, M("#8a6038", 0.8), [-2.8, 0.08, -0.4], [0, 0, Math.PI / 2 - 0.1]);
  },
  /** a three-cornered hat on its own (to be held or handed over) */
  tricornHat: (g, o) => {
    const m = M(o.color ?? "#16141a", 0.85), tr = M(o.color2 ?? "#d8b048", 0.45, 0.4);
    C(g, 0.66, 0.72, 0.62, m, [0, 0.31, 0]); C(g, 1.62, 1.62, 0.07, m, [0, 0.02, 0.12], [0, 0, 0], 3);
    for (const a of [Math.PI, Math.PI / 3, -Math.PI / 3]) { const w = new THREE.Group(); w.position.set(Math.sin(a) * 0.8, 0, 0.12 + Math.cos(a) * 0.8); w.rotation.y = a; g.add(w); const l = new THREE.Group(); l.rotation.x = 0.3; w.add(l); B(l, [2.6, 0.52, 0.08], m, [0, 0.26, 0]); B(l, [2.6, 0.07, 0.12], tr, [0, 0.52, 0]); }
  },
  // ---- final-circle (added 2026-12-05): a generic chunky toy blaster (barrel along +y from the grip) and a shield potion (upright)
  blaster: (g, o) => { const body = M(o.color ?? "#e8742a", 0.45), dark = M(o.color2 ?? "#2a2c34", 0.6);
    B(g, [0.5, 1.5, 0.62], body, [0, 0.75, 0.1]); C(g, 0.16, 0.16, 0.9, dark, [0, 1.9, 0.18], [0, 0, 0], 12);
    B(g, [0.38, 0.5, 0.6], dark, [0, 0.35, -0.38]); B(g, [0.52, 0.4, 0.3], M("#3ac8c0", 0.4), [0, 1.1, 0.48]); },
  potion: (g, o) => { const glass = M(o.color ?? "#3a8ef0", 0.15, 0.1, 0.35);
    S(g, 0.42, glass, [0, 0.45, 0], [1, 1.1, 1], 18); C(g, 0.13, 0.15, 0.32, glass, [0, 0.98, 0]); C(g, 0.16, 0.14, 0.16, M("#b07a48", 0.8), [0, 1.2, 0]); },
  // ---- knights (added 2026-12-05). Held kinds point along +y from the grip at the origin.
  /** a foam pool noodle (color), 6.5 long */
  poolNoodle: (g, o) => { const m = M(o.color ?? "#2ad84a", 0.55); C(g, 0.24, 0.24, 6.5, m, [0, 2.4, 0], [0, 0, 0], 12); C(g, 0.1, 0.1, 6.52, M("#1a1a1a", 0.9), [0, 2.4, 0], [0, 0, 0], 8); },
  /** the same noodle bent in half: the top half flops over and hangs down */
  poolNoodleBent: (g, o) => { const m = M(o.color ?? "#2ad84a", 0.55);
    C(g, 0.24, 0.24, 3.1, m, [0, 0.7, 0], [0, 0, 0], 12); S(g, 0.3, m, [0, 2.3, 0.15], [1, 1, 1], 10);
    tube(g, [0, 2.3, 0.25], [0, -0.4, 0.7], 0.24, m); },
  /** a jousting lance: striped shaft (color, color2), a flared hand guard; 12 long */
  lance: (g, o) => {
    const t = canvasTex(64, 256, (c) => { c.fillStyle = o.color2 ?? "#f2e8d8"; c.fillRect(0, 0, 64, 256); c.strokeStyle = o.color ?? "#2a4aa8"; c.lineWidth = 18;
      for (let y = -64; y < 320; y += 48) { c.beginPath(); c.moveTo(0, y); c.lineTo(64, y + 40); c.stroke(); } });
    t.wrapT = THREE.RepeatWrapping; t.repeat.set(1, 4);
    const sh = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.26, 11, 12), new THREE.MeshStandardMaterial({ map: t, roughness: 0.6 })); add(g, sh, [0, 5.2, 0]);
    C(g, 0.18, 0.75, 1.0, M("#c8ccd2", 0.3, 0.8), [0, 0.2, 0], [0, 0, 0], 14); C(g, 0.14, 0.14, 1.4, M("#3a2418", 0.8), [0, -0.9, 0], [0, 0, 0], 8);
    C(g, 0.07, 0.07, 0.3, M("#c8ccd2", 0.3, 0.8), [0, 10.8, 0], [0, 0, 0], 8);
  },
  /** a herald's long trumpet with a hanging banner (color = banner, color2 = its charge) */
  trumpet: (g, o) => { const brass = M("#e8b838", 0.25, 0.85);
    C(g, 0.07, 0.07, 3.6, brass, [0, 1.6, 0], [0, 0, 0], 10); C(g, 0.08, 0.55, 0.9, brass, [0, 3.8, 0], [0, 0, 0], 16); C(g, 0.12, 0.09, 0.25, brass, [0, -0.25, 0], [0, 0, 0], 10);
    const bt = canvasTex(64, 96, (c) => { c.fillStyle = o.color ?? "#2a4aa8"; c.fillRect(0, 0, 64, 80); c.beginPath(); c.moveTo(0, 80); c.lineTo(16, 96); c.lineTo(32, 80); c.lineTo(48, 96); c.lineTo(64, 80); c.fill();
      c.fillStyle = o.color2 ?? "#e0b030"; c.fillRect(0, 0, 64, 6); c.beginPath(); c.arc(32, 40, 14, 0, 7); c.fill(); });
    const b = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 1.35), new THREE.MeshStandardMaterial({ map: bt, side: THREE.DoubleSide, roughness: 0.9 })); add(g, b, [0, 1.9, 0.12], [0, Math.PI / 2, 0]); },
  /** a diamond kite facing +Z, centre at the origin, 2.4 tall: four panels (color, color2), cross spars, a bow tail (sneezes) */
  kite: (g, o) => { const a = o.color ?? "#e84a4a", b = o.color2 ?? "#f2d23a", spar = M("#6a4a2a", 0.8);
    const tri = (pts: number[], c: string) => { const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.Float32BufferAttribute(pts, 3)); geo.computeVertexNormals();
      add(g, new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: c, side: THREE.DoubleSide, roughness: 0.8 })), [0, 0, 0]); };
    tri([0, 1.6, 0, -0.95, 0.5, 0, 0, 0.5, 0.02], a); tri([0, 1.6, 0, 0, 0.5, 0.02, 0.95, 0.5, 0], b);
    tri([-0.95, 0.5, 0, 0, -0.8, 0, 0, 0.5, 0.02], b); tri([0, 0.5, 0.02, 0, -0.8, 0, 0.95, 0.5, 0], a);
    tube(g, [0, 1.6, -0.03], [0, -0.8, -0.03], 0.03, spar); tube(g, [-0.95, 0.5, -0.03], [0.95, 0.5, -0.03], 0.03, spar);
    tube(g, [0, -0.8, 0], [0.15, -2.6, 0], 0.015, M("#f4f2ee"));
    for (let i = 0; i < 4; i++) { const y = -1.15 - i * 0.42, x = 0.04 * i; B(g, [0.28, 0.1, 0.04], M(i % 2 ? a : b, 0.8), [x, y, 0], [0, 0, 0.6]); B(g, [0.28, 0.1, 0.04], M(i % 2 ? a : b, 0.8), [x, y, 0], [0, 0, -0.6]); } },
  /** a big glass pepper shaker (about 1 tall): pepper inside, a silver cap with holes (sneezes: Grandpa's pepper) */
  pepperShaker: (g, o) => { const glass = new THREE.MeshStandardMaterial({ color: "#dfe8ee", roughness: 0.08, metalness: 0.1, transparent: true, opacity: 0.45 });
    C(g, 0.22, 0.2, 0.55, M(o.color ?? "#2a2420", 0.95), [0, 0.3, 0], [0, 0, 0], 14); C(g, 0.26, 0.24, 0.75, glass, [0, 0.38, 0], [0, 0, 0], 18);
    C(g, 0.2, 0.27, 0.24, M("#c8ccd4", 0.25, 0.85), [0, 0.87, 0], [0, 0, 0], 18); S(g, 0.2, M("#c8ccd4", 0.25, 0.85), [0, 0.98, 0], [1, 0.45, 1], 16);
    for (let i = 0; i < 6; i++) { const t = (i / 6) * Math.PI * 2; C(g, 0.025, 0.025, 0.02, M("#1a1a1e"), [Math.cos(t) * 0.1, 1.07, Math.sin(t) * 0.1], [0, 0, 0], 6); }
    C(g, 0.025, 0.025, 0.02, M("#1a1a1e"), [0, 1.075, 0], [0, 0, 0], 6); },
  /** one paper tissue held up by its middle: a soft white square pinched at the bottom, corners flopping */
  tissue: (g) => { const w = M("#fbfbf8", 0.95);
    B(g, [0.5, 0.5, 0.06], w, [0, 0.45, 0], [0.15, 0, 0.785]); B(g, [0.36, 0.36, 0.05], w, [0.08, 0.5, 0.06], [-0.3, 0.4, 0.5]);
    C(g, 0.06, 0.1, 0.3, w, [0, 0.12, 0], [0, 0, 0], 8); },
  /** a marching-band trumpet, bell pointing +Z (forward from the hand), about 1.4 long */
  bandTrumpet: (g) => { const brass = M("#e8b838", 0.25, 0.85);
    C(g, 0.05, 0.05, 1.1, brass, [0, 0.25, 0.25], [Math.PI / 2, 0, 0], 10); C(g, 0.06, 0.32, 0.45, brass, [0, 0.25, 0.95], [Math.PI / 2, 0, 0], 18);
    C(g, 0.05, 0.05, 0.7, brass, [0, 0.05, 0.3], [Math.PI / 2, 0, 0], 10); for (const z of [0.15, 0.3, 0.45]) C(g, 0.04, 0.04, 0.22, M("#d8dce2", 0.3, 0.8), [0, 0.38, z], [0, 0, 0], 8);
    C(g, 0.06, 0.04, 0.12, M("#c8ccd2", 0.3, 0.8), [0, 0.25, -0.35], [Math.PI / 2, 0, 0], 10); },
  /** a drawstring swimming bag with a name on it (text, color) */
  swimBag: (g, o) => { const m = M(o.color ?? "#16b8c6", 0.7);
    B(g, [1.3, 1.6, 0.35], m, [0, -0.9, 0]); B(g, [1.35, 0.15, 0.4], M("#f2f2ee", 0.6), [0, -0.12, 0]);
    const t = canvasTex(128, 64, (c) => { c.fillStyle = "#f2f2ee"; c.fillRect(0, 0, 128, 64); c.fillStyle = "#1a3a8a"; c.font = "bold 34px sans-serif"; c.textAlign = "center"; c.fillText(o.text ?? "THEO", 64, 44); });
    const l = new THREE.Mesh(new THREE.PlaneGeometry(1.05, 0.5), new THREE.MeshStandardMaterial({ map: t, roughness: 0.8 })); add(g, l, [0, -0.95, 0.18]);
    tube(g, [-0.55, -0.1, 0], [0, 0.5, 0], 0.03, M("#f2f2ee")); tube(g, [0.55, -0.1, 0], [0, 0.5, 0], 0.03, M("#f2f2ee")); },
  /** a fair snack table (top at 2.8): pies, loaves, apples, a roast chicken and jugs on a checked cloth */
  snackTable: (g, o, r) => {
    const wood = M(o.color ?? "#8a5a3a", 0.6); B(g, [7, 0.25, 3.2], wood, [0, 2.68, 0]); for (const sx of [-1, 1]) for (const sz of [-1, 1]) B(g, [0.3, 2.6, 0.3], wood, [sx * 3.2, 1.3, sz * 1.3]);
    const cloth = canvasTex(128, 64, (c) => { for (let x = 0; x < 8; x++) for (let y = 0; y < 4; y++) { c.fillStyle = (x + y) % 2 ? "#f2f2ee" : "#d83a3a"; c.fillRect(x * 16, y * 16, 16, 16); } });
    const cm = new THREE.Mesh(new THREE.BoxGeometry(7.2, 0.05, 3.4), new THREE.MeshStandardMaterial({ map: cloth, roughness: 0.9 })); add(g, cm, [0, 2.83, 0]);
    const fr = new THREE.Mesh(new THREE.BoxGeometry(7.2, 0.9, 0.04), new THREE.MeshStandardMaterial({ map: cloth, roughness: 0.9 })); add(g, fr, [0, 2.4, 1.72]);
    const crust = M("#d89a4a", 0.7), crustD = M("#b0702a", 0.7);
    for (const [x, z] of [[-2.6, -0.5], [-1.2, 0.6], [2.4, 0.5]] as const) { C(g, 0.75, 0.6, 0.35, crust, [x, 3.03, z], [0, 0, 0], 18); C(g, 0.62, 0.62, 0.06, crustD, [x, 3.22, z], [0, 0, 0], 18); for (let k = 0; k < 4; k++) B(g, [1.1, 0.04, 0.08], crust, [x, 3.26, z], [0, k * 0.8, 0]); }
    for (const [x, z] of [[0.2, -0.7], [0.9, -0.4]] as const) S(g, 0.45, M("#c8843a", 0.7), [x, 3.15, z], [1.6, 0.8, 0.9], 12);
    for (let k = 0; k < 7; k++) S(g, 0.22, M(k % 3 ? "#d8282a" : "#8ac83a", 0.35), [-0.4 + (r() - 0.5) * 1.2, 3.07, 0.9 + (r() - 0.5) * 0.6], [1, 0.9, 1], 10);
    S(g, 0.6, M("#c8783a", 0.5), [1.4, 3.3, 0.5], [1.2, 0.85, 1], 14); for (const sx of [-1, 1]) C(g, 0.12, 0.08, 0.6, M("#c8783a", 0.5), [1.4 + sx * 0.5, 3.4, 1.0], [0.8, 0, 0], 8);
    for (const x of [-3.0, 3.1]) { C(g, 0.35, 0.3, 0.9, M("#a86a3a", 0.6), [x, 3.3, -1.0], [0, 0, 0], 12); }
  },
  // ---- added 2026-12-07 ("gnomes")
  /** Flossie: a glossy pink plastic lawn flamingo on one leg (about 4.4 tall, front +z) with a steel stake into the lawn.
   *  text "broken": the leg is gone below a jagged stub (pair it with "flamingoLeg" standing where the leg was, so the two
   *  read as one bird until they part); text "glued": a white bandage and a glue drip round the knee (the new leg) */
  lawnFlamingo: (g, o) => {
    const col = o.color ?? "#f2559a", leg = M("#e8789a", 0.3), ink = M("#141214", 0.3);
    // moulded feather scallops and sun-faded wear (2026-12-07: plain glossy pink was the plainest close-up on the board)
    const pink = plastic(col, 0, [3, 2]), deep = plastic(shade(col, 0.72), 1, [1, 2]);
    const broken = o.text === "broken";
    S(g, 0.95, pink, [0, 2.75, -0.05], [0.82, 0.7, 1.25], 20);                                  // body
    S(g, 0.6, pink, [0, 2.95, -1.05], [0.6, 0.45, 0.9], 14);                                   // tail end, raised
    for (const sx of [-1, 1]) { const w = S(g, 0.62, deep, [sx * 0.62, 2.85, -0.25], [0.25, 0.55, 1.1], 14); w.rotation.x = 0.25; } // folded wings
    for (let k = 0; k < 4; k++) B(g, [0.04, 0.04, 0.55], M(shade(col, 0.55), 0.3), [0.72, 2.95 - k * 0.12, -0.35 - k * 0.12], [0, 0.08, 0]);   // moulded feather lines
    for (let k = 0; k < 18; k++) { const u = k / 17; S(g, 0.22 - u * 0.05, pink, [0, 3.15 + u * 1.15, 0.75 + Math.sin(u * Math.PI * 1.15) * 0.45 - u * 0.5], [1, 1, 1], 10); } // S-neck
    const hy = 4.4, hz = 0.32; S(g, 0.34, pink, [0, hy, hz], [0.85, 0.9, 1.15], 16);
    const beak = new THREE.Group(); beak.position.set(0, hy - 0.04, hz + 0.25); beak.rotation.x = 0.55; g.add(beak);
    C(beak, 0.13, 0.08, 0.38, M("#f6f0e4", 0.3), [0, 0, 0.18], [Math.PI / 2, 0, 0], 10); C(beak, 0.08, 0.02, 0.3, ink, [0, -0.04, 0.48], [Math.PI / 2 + 0.6, 0, 0], 10);
    for (const sx of [-1, 1]) { S(g, 0.085, M("#ffffff", 0.2), [sx * 0.22, hy + 0.1, hz + 0.16]); S(g, 0.045, ink, [sx * 0.25, hy + 0.11, hz + 0.21]); }
    S(g, 0.06, M("#ffffff", 0.1), [0.12, 3.1, 0.62]);                                           // a highlight glint on the plastic
    // the tucked leg: thigh forward-down, shin folded back under the belly
    C(g, 0.07, 0.07, 0.8, leg, [0.18, 1.95, 0.2], [0.9, 0, 0], 8); C(g, 0.06, 0.06, 0.75, leg, [0.18, 1.9, -0.15], [-0.4, 0, 0], 8);
    if (broken) {   // a jagged stub of leg under the body
      C(g, 0.08, 0.08, 0.45, leg, [-0.12, 1.85, 0], [0, 0, 0], 8);
      for (let k = 0; k < 3; k++) { const c = new THREE.Mesh(new THREE.ConeGeometry(0.04, 0.14, 4), leg); add(g, c, [-0.12 + (k - 1) * 0.05, 1.57, (k % 2) * 0.04], [Math.PI, 0, (k - 1) * 0.4]); }
      return;
    }
    FURNITURE.flamingoLeg(g, o, () => 0.5);
    if (o.text === "glued") {
      C(g, 0.13, 0.13, 0.28, M("#f6f4ee", 0.85), [-0.12, 1.25, 0], [0, 0, 0.08], 10);          // bandage
      for (const y of [1.17, 1.33]) C(g, 0.135, 0.135, 0.025, M("#d8d4c8", 0.9), [-0.12, y, 0], [0, 0, 0.08], 10);
      S(g, 0.06, M("#fbfbf4", 0.1), [-0.02, 1.05, 0.06], [1, 1.8, 1]);                            // a glue drip
    }
  },
  /** Flossie's standing leg on its own (knee at 1.1, foot plate and stake), the part that snaps off */
  flamingoLeg: (g, o) => {
    const leg = M("#e8789a", 0.3), steel = M("#9aa0a8", 0.35, 0.7);
    C(g, 0.08, 0.075, 1.0, leg, [-0.12, 1.55, 0], [0, 0, 0], 8); S(g, 0.11, leg, [-0.12, 1.08, 0]); C(g, 0.075, 0.07, 1.0, leg, [-0.12, 0.58, 0.02], [0.04, 0, 0], 8);
    B(g, [0.34, 0.06, 0.5], leg, [-0.12, 0.08, 0.12]); C(g, 0.03, 0.03, 0.5, steel, [-0.12, -0.2, 0], [0, 0, 0], 6);
  },
  /** a red air horn: canister with a white trumpet on top pointing +z (hold it with "blowHorn") */
  airHorn: (g) => {
    const red = M("#d8261e", 0.3, 0.2), white = M("#f4f2ee", 0.3);
    C(g, 0.26, 0.26, 0.85, red, [0, 0.3, 0], [0, 0, 0], 16); C(g, 0.27, 0.27, 0.06, M("#f4f2ee", 0.4), [0, 0.55, 0], [0, 0, 0], 16);
    B(g, [0.3, 0.16, 0.2], M("#1a1a1c", 0.5), [0, 0.8, 0]); C(g, 0.08, 0.08, 0.3, M("#1a1a1c", 0.5), [0, 0.82, 0.2], [Math.PI / 2, 0, 0], 10);
    C(g, 0.09, 0.32, 0.75, white, [0, 0.85, 0.7], [Math.PI / 2, 0, 0], 18); C(g, 0.33, 0.33, 0.04, M("#c8c4bc", 0.4), [0, 0.85, 1.07], [Math.PI / 2, 0, 0], 18);
    const lab = canvasTex(128, 64, (c) => { c.fillStyle = "#d8261e"; c.fillRect(0, 0, 128, 64); c.fillStyle = "#f4f2ee"; c.font = "bold 26px sans-serif"; c.textAlign = "center"; c.fillText("LOUD!", 64, 42); });
    add(g, new THREE.Mesh(new THREE.PlaneGeometry(0.42, 0.22), new THREE.MeshStandardMaterial({ map: lab, roughness: 0.4 })), [0, 0.3, 0.265]);
  },
  /** a garden hose nozzle (pistol grip, nozzle +z) with the green hose hanging down behind */
  hoseNozzle: (g) => {
    const yel = M("#f2c418", 0.4), grn = M("#2a9a3a", 0.5);
    B(g, [0.18, 0.6, 0.22], M("#2a2a2e", 0.5), [0, -0.1, 0]); C(g, 0.12, 0.09, 0.75, yel, [0, 0.25, 0.32], [Math.PI / 2, 0, 0], 12);
    C(g, 0.1, 0.1, 0.12, M("#c8c4bc", 0.3, 0.6), [0, 0.25, 0.72], [Math.PI / 2, 0, 0], 12);
    tube(g, [0, -0.35, 0], [0, -1.6, -0.6], 0.1, grn); tube(g, [0, -1.6, -0.6], [0, -3.6, -1.6], 0.1, grn);
  },
  /** a hose reel cart with the green hose coiled on it */
  hoseReel: (g) => {
    const grn = M("#2a9a3a", 0.5), frame = M("#f2c418", 0.5);
    for (const sx of [-1, 1]) { B(g, [0.12, 2.2, 0.12], frame, [sx * 0.9, 1.1, 0]); const w = C(g, 0.35, 0.35, 0.18, M("#1a1a1c", 0.7), [sx * 1.0, 0.35, 0.3], [0, 0, Math.PI / 2], 14); w.userData.wheel = 0.35; }
    for (let k = 0; k < 6; k++) add(g, new THREE.Mesh(new THREE.TorusGeometry(0.75 + (k % 2) * 0.05, 0.1, 8, 28), grn), [-0.6 + k * 0.24, 1.25, 0], [0, Math.PI / 2, 0]);
    B(g, [1.9, 0.1, 0.1], frame, [0, 2.2, 0]);
  },
  /** a gnome's shovel: grip at the hand (y 0), blade at the bottom (y -3.4) */
  shovel: (g) => {
    const wood = M("#a8784a", 0.7), steel = M("#9aa0a8", 0.35, 0.7);
    B(g, [0.5, 0.08, 0.08], wood, [0, 0.35, 0]); for (const sx of [-1, 1]) B(g, [0.08, 0.35, 0.08], wood, [sx * 0.22, 0.2, 0]);
    C(g, 0.06, 0.06, 2.9, wood, [0, -1.3, 0], [0, 0, 0], 8); C(g, 0.08, 0.08, 0.25, steel, [0, -2.8, 0], [0, 0, 0], 8);
    B(g, [0.7, 0.75, 0.06], steel, [0, -3.25, 0.03], [0.12, 0, 0]);
  },
  /** a gnome's sword: grip at the hand (y 0), blade pointing up */
  gnomeSword: (g) => {
    const steel = M("#d8dce2", 0.2, 0.85), gold = M("#e0b030", 0.3, 0.7);
    B(g, [0.12, 0.45, 0.12], M("#4a2a16", 0.7), [0, 0.05, 0]); S(g, 0.09, gold, [0, -0.22, 0]);
    B(g, [0.75, 0.1, 0.14], gold, [0, 0.33, 0]);
    B(g, [0.2, 2.5, 0.05], steel, [0, 1.65, 0]); const tip = new THREE.Mesh(new THREE.ConeGeometry(0.14, 0.35, 4), steel); add(g, tip, [0, 3.07, 0], [0, Math.PI / 4, 0]); tip.scale.set(1, 1, 0.35);
    B(g, [0.04, 2.3, 0.06], M("#a8acb4", 0.3, 0.8), [0, 1.6, 0]);
  },
  /** a ripe tomato (about 0.6 across) */
  tomato: (g) => { S(g, 0.3, M("#d8261e", 0.3), [0, 0.27, 0], [1, 0.85, 1], 14); for (let k = 0; k < 5; k++) B(g, [0.06, 0.02, 0.2], M("#3a8a2a", 0.6), [Math.sin(k * 1.26) * 0.08, 0.51, Math.cos(k * 1.26) * 0.08], [0, k * 1.26, 0]); },
  /** a wooden crate heaped with tomatoes (the fair's tomato stall) */
  tomatoCrate: (g, o, r) => {
    const wood = M("#b8884a", 0.8); for (const y of [0.15, 0.55]) for (const sz of [-1, 1]) B(g, [2.0, 0.3, 0.08], wood, [0, y, sz * 0.7]);
    for (const y of [0.15, 0.55]) for (const sx of [-1, 1]) B(g, [0.08, 0.3, 1.4], wood, [sx * 1.0, y, 0]); B(g, [2.0, 0.06, 1.4], wood, [0, 0.03, 0]);
    for (let k = 0; k < 16; k++) S(g, 0.28, M(k % 7 ? "#d8261e" : "#e8501e", 0.3), [-0.75 + (k % 6) * 0.3 + (r() - 0.5) * 0.08, 0.75 + Math.floor(k / 6) * 0.12, -0.4 + ((k * 5) % 4) * 0.27], [1, 0.85, 1], 12);
  },
  /** a fruit pie (crust, lattice top); color = filling */
  pie: (g, o) => {
    const crust = M("#d89a4a", 0.7), fill = M(o.color ?? "#8a1a3a", 0.5);
    C(g, 0.62, 0.5, 0.3, crust, [0, 0.15, 0], [0, 0, 0], 20); C(g, 0.55, 0.55, 0.04, fill, [0, 0.3, 0], [0, 0, 0], 20);
    for (let k = -2; k <= 2; k++) { B(g, [1.05 - Math.abs(k) * 0.2, 0.05, 0.09], crust, [0, 0.33, k * 0.2]); B(g, [0.09, 0.05, 1.05 - Math.abs(k) * 0.2], crust, [k * 0.2, 0.35, 0]); }
    const rim = new THREE.Mesh(new THREE.TorusGeometry(0.58, 0.07, 6, 24), crust); add(g, rim, [0, 0.31, 0], [Math.PI / 2, 0, 0]);
  },
  /** a sick puddle (cartoon green splat with drops) */
  puddle: (g, o) => {
    const m = M(o.color ?? "#8ac83a", 0.15);
    for (const [x, z, r] of [[0, 0, 0.8], [0.6, 0.3, 0.45], [-0.5, 0.4, 0.4], [0.2, -0.6, 0.35], [-0.7, -0.3, 0.3], [1.1, -0.2, 0.18], [-1.1, 0.6, 0.15]] as const) { const d = new THREE.Mesh(new THREE.CylinderGeometry(r, r, 0.06, 18), m); d.scale.set(1, 1, 0.8); add(g, d, [x, 0.03, z]); }
  },
  // ---- liars-blue (2026-12-08). Old TVs are the "tv" effect (vfx/tv.ts); these are the small props around them.
  /** a screwdriver lying along x (tip at +x), so `spin` turns it about its own shaft; color = handle */
  screwdriver: (g, o) => {
    C(g, 0.16, 0.16, 0.9, M(o.color ?? "#e8b020", 0.35), [-0.45, 0, 0], [0, 0, Math.PI / 2], 6);
    C(g, 0.17, 0.17, 0.12, M("#1a1a1a", 0.5), [-0.02, 0, 0], [0, 0, Math.PI / 2], 6);
    C(g, 0.05, 0.05, 1.0, M("#c8ccd0", 0.25, 0.9), [0.55, 0, 0], [0, 0, Math.PI / 2], 8);
    B(g, [0.14, 0.09, 0.02], M("#c8ccd0", 0.25, 0.9), [1.08, 0, 0]);
  },
  /** a chunky cassette tape recorder (front +z): handle, buttons, a cassette window with two reels */
  tapeRecorder: (g, o) => {
    const body = M(o.color ?? "#2a2a2e", 0.5);
    B(g, [1.8, 0.5, 1.1], body, [0, 0.25, 0]);
    const t = canvasTex(128, 64, (c) => { c.fillStyle = "#18181a"; c.fillRect(0, 0, 128, 64); c.fillStyle = "#e8e0c8"; c.fillRect(14, 12, 100, 40); c.fillStyle = "#c8302a"; c.fillRect(14, 12, 100, 8); c.fillStyle = "#2a2a2e"; for (const x of [40, 88]) { c.beginPath(); c.arc(x, 34, 9, 0, Math.PI * 2); c.fill(); } });
    add(g, new THREE.Mesh(new THREE.PlaneGeometry(0.9, 0.45), new THREE.MeshStandardMaterial({ map: t, roughness: 0.3 })), [-0.25, 0.501, 0.05], [-Math.PI / 2, 0, 0]);
    ["#c8302a", "#d8d8d8", "#d8d8d8", "#d8d8d8"].forEach((col, k) => B(g, [0.16, 0.1, 0.22], M(col, 0.4), [0.45 + k * 0.17 - 0.1, 0.55, 0.38]));
    for (let k = 0; k < 6; k++) B(g, [0.5, 0.03, 0.02], M("#101012", 0.8), [0.55, 0.38 - k * 0.05, 0.56]); // speaker slots
    B(g, [1.3, 0.08, 0.1], M("#444448", 0.5), [0, 0.85, -0.35]); for (const s of [-1, 1]) B(g, [0.08, 0.35, 0.1], M("#444448", 0.5), [s * 0.61, 0.66, -0.35]);
  },
  /** a wall plug on its cord: the plug at the origin pointing -z (into a socket), the cord trailing +z along the floor */
  plug: (g, o) => {
    const m = M(o.color ?? "#e8e4dc", 0.5);
    B(g, [0.35, 0.3, 0.3], m, [0, 0.15, 0]); for (const s of [-1, 1]) B(g, [0.04, 0.12, 0.18], M("#c8a848", 0.3, 0.8), [s * 0.08, 0.15, -0.24]);
    tube(g, [0, 0.15, 0.15], [0, 0.06, 0.9], 0.05, M("#2a2a2a", 0.6)); tube(g, [0, 0.06, 0.9], [0.4, 0.05, 3.5], 0.05, M("#2a2a2a", 0.6));
  },
  /** an old wooden tabletop radio (front +z): cloth speaker, a dial window, two knobs */
  radio: (g, o) => {
    B(g, [2.0, 1.2, 0.9], M(o.color ?? "#9a5a30", 0.45), [0, 0.6, 0]);
    B(g, [1.0, 0.8, 0.02], M("#d8c8a0", 0.95), [-0.4, 0.62, 0.46]);
    B(g, [0.6, 0.3, 0.02], M("#f2e2a0", 0.3, 0, 0.3), [0.55, 0.82, 0.46]);
    for (const x of [0.4, 0.72]) C(g, 0.1, 0.1, 0.1, M("#3a2a1e", 0.4), [x, 0.38, 0.48], [Math.PI / 2, 0, 0], 12);
  },
  /** a kid's crayon drawing on a sheet (faces +z, stands upright on its bottom edge; use lay for flat): a house, a sun, two stick people */
  drawing: (g, o) => {
    const t = canvasTex(256, 192, (c) => {
      c.fillStyle = "#fbfaf4"; c.fillRect(0, 0, 256, 192); c.lineWidth = 6; c.lineCap = "round";
      c.fillStyle = "#f2c230"; c.beginPath(); c.arc(214, 40, 22, 0, Math.PI * 2); c.fill();
      c.strokeStyle = "#c8302a"; c.strokeRect(40, 90, 70, 60); c.beginPath(); c.moveTo(32, 92); c.lineTo(75, 52); c.lineTo(118, 92); c.stroke();
      c.strokeStyle = "#2a9a4a"; c.beginPath(); c.moveTo(0, 165); c.lineTo(256, 168); c.stroke();
      for (const [x, col] of [[150, "#7a4a9a"], [196, "#2a7a3a"]] as const) { c.strokeStyle = col; c.beginPath(); c.arc(x, 100, 11, 0, Math.PI * 2); c.moveTo(x, 111); c.lineTo(x, 140); c.moveTo(x - 14, 122); c.lineTo(x + 14, 122); c.moveTo(x, 140); c.lineTo(x - 10, 160); c.moveTo(x, 140); c.lineTo(x + 10, 160); c.stroke(); }
    });
    add(g, new THREE.Mesh(new THREE.PlaneGeometry(1.6, 1.2), new THREE.MeshStandardMaterial({ map: t, roughness: 0.95, side: THREE.DoubleSide })), [0, 0.6, 0]);
  },
  /** a debate podium (front +z), 3.4 tall: color = body, color2 = trim; text on the front panel */
  podium: (g, o) => {
    const body = M(o.color ?? "#6a1e2a", 0.5), trim = M(o.color2 ?? "#e2b23a", 0.35, 0.5);
    B(g, [2.2, 3.2, 1.4], body, [0, 1.6, 0]); B(g, [2.5, 0.16, 1.7], trim, [0, 3.28, 0.05], [0.12, 0, 0]); B(g, [2.4, 0.2, 1.6], trim, [0, 0.1, 0]);
    const t = canvasTex(256, 128, (c) => { c.fillStyle = o.color ?? "#6a1e2a"; c.fillRect(0, 0, 256, 128); c.strokeStyle = o.color2 ?? "#e2b23a"; c.lineWidth = 8; c.strokeRect(10, 10, 236, 108); c.fillStyle = o.color2 ?? "#e2b23a"; c.font = "bold 40px sans-serif"; c.textAlign = "center"; c.fillText(o.text ?? "DEBATE", 128, 78); });
    add(g, new THREE.Mesh(new THREE.PlaneGeometry(1.9, 0.95), new THREE.MeshStandardMaterial({ map: t, roughness: 0.6 })), [0, 2.1, 0.71]);
    C(g, 0.04, 0.04, 0.9, M("#2a2a2a", 0.4, 0.6), [0.5, 3.7, 0.3], [0.4, 0, 0], 6); S(g, 0.12, M("#1a1a1a", 0.6), [0.5, 4.12, 0.48]);
  },
  /** the mayor's town banner (front +z), 6 x 8 hanging from a rod: his smiling face and a slogan. Not a drop of blue.
   *  color = cloth (maroon), color2 = gold, text = slogan */
  townBanner: (g, o) => {
    const cloth = o.color ?? "#6a1e2a", gold = o.color2 ?? "#e2b23a";
    const t = canvasTex(384, 512, (c) => {
      c.fillStyle = cloth; c.fillRect(0, 0, 384, 512); c.strokeStyle = gold; c.lineWidth = 14; c.strokeRect(14, 14, 356, 484);
      c.fillStyle = "#d9a27a"; c.fillRect(112, 70, 160, 190); // face
      c.fillStyle = "#151318"; c.fillRect(104, 52, 176, 46); c.fillRect(104, 52, 22, 90);
      c.fillStyle = "#1a1418"; c.fillRect(142, 138, 22, 30); c.fillRect(220, 138, 22, 30);
      c.strokeStyle = "#1a1418"; c.lineWidth = 9; c.beginPath(); c.arc(192, 196, 46, 0.15 * Math.PI, 0.85 * Math.PI); c.stroke();
      c.fillStyle = "#4a1018"; c.fillRect(92, 262, 200, 70); c.fillStyle = gold; c.beginPath(); c.moveTo(192, 262); c.lineTo(206, 330); c.lineTo(178, 330); c.fill();
      c.fillStyle = gold; c.font = "bold 46px sans-serif"; c.textAlign = "center";
      const words = (o.text ?? "HONEST. ALWAYS.").split(" "); words.forEach((w, k) => c.fillText(w, 192, 400 + k * 54));
    });
    add(g, new THREE.Mesh(new THREE.PlaneGeometry(6, 8), new THREE.MeshStandardMaterial({ map: t, roughness: 0.85, side: THREE.DoubleSide })), [0, 4, 0]);
    C(g, 0.12, 0.12, 6.8, M(gold, 0.3, 0.6), [0, 8.05, 0], [0, 0, Math.PI / 2], 10);
    for (const s of [-1, 1]) S(g, 0.22, M(gold, 0.3, 0.6), [s * 3.5, 8.05, 0]);
  },
  /** a person turned into a blueberry (front +z): a 3.4-wide berry with a worried face, a leafy crown, legs and arms
   *  sticking out. color = the blue, color2 = trousers */
  blueberry: (g, o) => {
    const blue = o.color ?? "#3a5ad0";
    for (const s of [-1, 1]) { B(g, [0.7, 1.3, 0.7], M(o.color2 ?? "#3a3a48", 0.8), [s * 0.55, 0.65, 0]); B(g, [0.75, 0.25, 0.85], M("#1a1a1e", 0.6), [s * 0.55, 0.12, 0.06]); }
    const face = canvasTex(512, 256, (c) => {
      c.fillStyle = blue; c.fillRect(0, 0, 512, 256);
      c.fillStyle = "#14121a"; for (const x of [208, 304]) { c.beginPath(); c.ellipse(x, 118, 13, 20, 0, 0, Math.PI * 2); c.fill(); }
      c.strokeStyle = "#14121a"; c.lineWidth = 7; c.beginPath(); c.moveTo(182, 96); c.lineTo(228, 80); c.moveTo(330, 96); c.lineTo(284, 80); c.stroke();
      c.beginPath(); c.arc(256, 186, 26, 1.15 * Math.PI, 1.85 * Math.PI); c.stroke();
      c.fillStyle = "rgba(255,255,255,0.22)"; c.beginPath(); c.ellipse(150, 70, 40, 22, -0.4, 0, Math.PI * 2); c.fill();
    });
    face.wrapS = THREE.RepeatWrapping; face.offset.x = 0.25; // three's sphere starts its u at -x: shift the face to +z
    const berry = S(g, 1.7, new THREE.MeshStandardMaterial({ map: face, roughness: 0.35 }), [0, 2.9, 0], [1, 0.94, 1], 28);
    berry.castShadow = true;
    const leaf = M("#2a6a3a", 0.6);
    for (let k = 0; k < 5; k++) { const a = (k / 5) * Math.PI * 2; B(g, [0.22, 0.08, 0.7], leaf, [Math.sin(a) * 0.3, 4.48, Math.cos(a) * 0.3], [0.5, a, 0]); }
    for (const s of [-1, 1]) B(g, [0.6, 1.3, 0.6], M(blue, 0.5), [s * 1.8, 2.3, 0], [0, 0, s * 0.35]);
  },
};

export const OBJECT_KINDS = { food: Object.keys(FOOD), cars: Object.keys(CARS), bikes: Object.keys(BIKES), things: Object.keys(FURNITURE) };
const ALL = { ...FOOD, ...CARS, ...BIKES, ...FURNITURE };

export function buildObject(kind: string, o: Opts = {}, seed = 1): THREE.Group {
  const make = ALL[kind];
  if (!make) throw new Error(`objects: unknown kind "${kind}". Known: ${Object.keys(ALL).join(", ")}`);
  const g = new THREE.Group();
  make(g, o, rng(seed * 31 + 7));
  g.userData.kind = kind;
  g.traverse((x) => { if ((x as THREE.Mesh).isMesh) { x.castShadow = true; x.receiveShadow = true; } });
  return g;
}

type Key = { f: number; pos: number[]; yaw?: number };
/** linear between scale keys, held before the first and after the last */
export const scaleAt = (k: { f: number; v: number }[], f: number) => { if (f <= k[0].f) return k[0].v; for (let i = 1; i < k.length; i++) if (f <= k[i].f) { const u = (f - k[i - 1].f) / (k[i].f - k[i - 1].f || 1); const e = u * u * (3 - 2 * u); return k[i - 1].v + (k[i].v - k[i - 1].v) * e; } return k[k.length - 1].v; };
/** pile cargo on a car (or anything): [{ kind, pos: [x, y, z] in the car's own units (y = 0 on the ground), yaw, scale, color }].
 *  On a toy car, pos y "trunk" / "hood" puts it on the trunk lid or the hood */
export const addCargo = (g: THREE.Group, cargo: any[] | undefined, seed: number) => {
  const d = g.userData.drive as { trunk: number[]; hood: number[] } | undefined;
  (cargo ?? []).forEach((c, k) => {
    const o = buildObject(c.kind, { color: c.color, color2: c.color2, lights: c.lights }, seed + k * 7);
    const p = c.pos ?? [0, 0, 0]; let y = p[1], z = p[2];
    if (c.on === "trunk" && d) { y = d.trunk[0] + (p[1] ?? 0); z = d.trunk[1] + (p[2] ?? 0); }
    if (c.on === "hood" && d) { y = d.hood[0] + (p[1] ?? 0); z = d.hood[1] + (p[2] ?? 0); }
    o.position.set(p[0] ?? 0, y, z); o.rotation.set(THREE.MathUtils.degToRad(c.tilt ?? 0), THREE.MathUtils.degToRad(c.yaw ?? 0), THREE.MathUtils.degToRad(c.roll ?? 0)); o.scale.setScalar(c.scale ?? 1);
    g.add(o);
  });
};
vfx.add("objects", (p, seed) => {
  mats.clear(); // a shot's materials are freed with the shot
  const root = new THREE.Group();
  const movers: ((f: number) => void)[] = [];
  ((p.items ?? []) as any[]).forEach((it, i) => {
    const g = buildObject(it.kind, { color: it.color, color2: it.color2, lights: it.lights, plate: it.plate, len: it.len, text: it.text }, seed * 13 + i * 977 + (it.seed ?? 0));
    if (it.spin) movers.push((f) => { g.rotation.x = THREE.MathUtils.degToRad(it.spin * f); }); // tumbling (degrees a frame), e.g. a thrown juice box
    if (it.tilt !== undefined) g.rotation.z = THREE.MathUtils.degToRad(it.tilt);
    if (it.lay) g.rotation.x = -Math.PI / 2; // lying flat on its back (a phone face up on the ground)
    // tipping over about the base (added 2026-12-07, gnomes: Flossie falls): tiltKeys / pitchKeys [{ f, v }] degrees about z / x
    const tk = it.tiltKeys as { f: number; v: number }[] | undefined, pk = it.pitchKeys as { f: number; v: number }[] | undefined;
    if (tk?.length || pk?.length) movers.push((f) => { if (tk?.length) g.rotation.z = THREE.MathUtils.degToRad(scaleAt(tk, f)); if (pk?.length) g.rotation.x = THREE.MathUtils.degToRad(scaleAt(pk, f)); });
    addCargo(g, it.cargo, seed * 17 + i * 31);
    const holder = new THREE.Group(); holder.add(g); root.add(holder);
    holder.scale.setScalar(it.scale ?? 1);
    const grow = it.grow as { f: number; v: number }[] | undefined;   // scale keys (added 2026-12-03, video 5): a car that grows
    if (grow?.length) movers.push((f) => holder.scale.setScalar(scaleAt(grow, f)));
    const P = (v: number[]): V3 => (v.length === 2 ? [v[0], 0, v[1]] : [v[0], v[1], v[2]]);
    const place = (pos: V3, yawRad: number) => { holder.position.set(...pos); holder.rotation.y = yawRad; };
    const yaw0 = THREE.MathUtils.degToRad(it.yaw ?? 0);
    place(P(it.pos ?? [0, 0, 0]), yaw0);
    const keys = (it.keys ?? []) as Key[];
    if (keys.length > 1) {
      const wheels: THREE.Object3D[] = []; g.traverse((x) => { if (x.userData.wheel) wheels.push(x); });
      movers.push((f) => {
        let dist = 0, pos = P(keys[0].pos), yaw = keys[0].yaw !== undefined ? THREE.MathUtils.degToRad(keys[0].yaw) : yaw0;
        for (let k = 1; k < keys.length; k++) {
          const a = keys[k - 1], b = keys[k], pa = P(a.pos), pb = P(b.pos), u = b.f === a.f ? 1 : Math.min(1, Math.max(0, (f - a.f) / (b.f - a.f)));
          const dx = pb[0] - pa[0], dz = pb[2] - pa[2], len = Math.hypot(dx, dz);
          if (u > 0 || k === 1) yaw = b.yaw !== undefined ? THREE.MathUtils.degToRad((a.yaw ?? b.yaw) + (b.yaw - (a.yaw ?? b.yaw)) * u) : len > 0.001 ? Math.atan2(dx, dz) : yaw;
          pos = [pa[0] + (pb[0] - pa[0]) * u, pa[1] + (pb[1] - pa[1]) * u, pa[2] + dz * u]; dist += len * u;
          if (u < 1) break;
        }
        place(pos, yaw);
        const sc = grow?.length ? scaleAt(grow, f) : it.scale ?? 1;
        for (const w of wheels) w.rotation.x = dist / (w.userData.wheel * sc);
        if (g.userData.crankSpin) g.userData.crankSpin.rotation.x = (dist / sc) * 0.55;
      });
    }
  });
  return { object: root, update: (f: number) => { for (const m of movers) m(f); } };
});
