// Hair and hats: separate faceted low-poly meshes sitting on the head (head: radius 0.6, height 1.2, origin at the chin).
import * as THREE from "three";

import { HAIR_STYLES } from "../../schema/cast";
import { buildHair3, HAIR3_STYLES, type Hair3Style } from "./hair2";
export type HairStyle = (typeof HAIR_STYLES)[number];

/** A chunky lock of hair: a flattened 4-sided spike whose root sits at `root` and which points along (pitch, yaw).
 *  pitch 0 = straight up, 90 = horizontal toward +Z (forward) after yaw; yaw 0 = forward, 90 = to the character's left. */
const LOCK = new THREE.ConeGeometry(1, 1, 4, 1).translate(0, 0.5, 0).rotateY(Math.PI / 4);
const lock = (grp: THREE.Group, mat: THREE.Material, root: [number, number, number], pitch: number, yaw: number, len: number, w = 0.2, t = 0.55, twist = 0) => {
  const piv = new THREE.Group();
  piv.position.set(...root);
  piv.rotation.set(0, (yaw * Math.PI) / 180, 0, "YXZ");
  const inner = new THREE.Group();
  inner.rotation.set((pitch * Math.PI) / 180, 0, (twist * Math.PI) / 180);
  const m = new THREE.Mesh(LOCK, mat);
  m.scale.set(w, len, w * t);
  m.castShadow = true;
  inner.add(m); piv.add(inner); grp.add(piv);
  return piv;
};
/** a close-cropped, speckled shell hugging the head (buzz cut, shaved sides) */
const shell = (grp: THREE.Group, color: string) => {
  const c = document.createElement("canvas"); c.width = c.height = 128; const g2 = c.getContext("2d")!;
  g2.fillStyle = color; g2.fillRect(0, 0, 128, 128);
  for (let i = 0; i < 900; i++) { g2.fillStyle = `rgba(0,0,0,${0.15 + (i % 5) * 0.04})`; g2.fillRect((i * 37) % 128, (i * 91) % 128, 2, 2); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  // the head is a rounded cylinder (r 0.6, top at 1.2): a lathe just outside its upper part fits it exactly
  const prof: [number, number][] = [[0.615, 0.84], [0.615, 0.92], [0.585, 1.065], [0.495, 1.175], [0.33, 1.215], [0, 1.215]];
  const geo = new THREE.LatheGeometry(prof.map(([r, y]) => new THREE.Vector2(r, y)), 32);
  const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: t, roughness: 0.95, side: THREE.DoubleSide }));
  m.castShadow = true;
  grp.add(m);
};
/** deterministic jitter for hand-placed hair */
const jit = (i: number, k: number) => { const x = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453; return x - Math.floor(x) - 0.5; };

const cap = (r: number, h: number, seg = 9) => {
  // faceted dome covering the top of the head
  const g = new THREE.SphereGeometry(r, seg, 4, 0, Math.PI * 2, 0, Math.PI / 2);
  g.scale(1, h / r, 1);
  return g;
};
const add = (grp: THREE.Group, geo: THREE.BufferGeometry, mat: THREE.Material, p: [number, number, number], rot: [number, number, number] = [0, 0, 0], s: [number, number, number] = [1, 1, 1]) => {
  const m = new THREE.Mesh(geo, mat);
  m.position.set(...p); m.rotation.set(...rot); m.scale.set(...s);
  m.castShadow = true;
  grp.add(m);
  return m;
};


// ---------------------------------------------------------------- helpers for style pack 2 (2026-12-03)
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const UP = new THREE.Vector3(0, 1, 0);
/** a round rope (loc, cornrow) from a to b */
const rope = (grp: THREE.Group, mat: THREE.Material, a: THREE.Vector3, b: THREE.Vector3, r: number, sides = 6) => {
  const d = b.clone().sub(a), m = new THREE.Mesh(new THREE.CylinderGeometry(r, r * 0.92, d.length(), sides), mat);
  m.position.copy(a).addScaledVector(d, 0.5); m.quaternion.setFromUnitVectors(UP, d.normalize()); m.castShadow = true; grp.add(m); return m;
};
/** a plaited braid along a polyline: overlapping lumps that alternate left and right */
const braid = (grp: THREE.Group, mat: THREE.Material, pts: THREE.Vector3[], r: number, step = 0.13) => {
  const curve = new THREE.CatmullRomCurve3(pts), n = Math.max(3, Math.round(curve.getLength() / step));
  for (let k = 0; k <= n; k++) {
    const p = curve.getPoint(k / n), tg = curve.getTangent(k / n), side = new THREE.Vector3().crossVectors(tg, V(0, 0, 1)).normalize();
    if (side.lengthSq() < 0.01) side.set(1, 0, 0);
    const lump = new THREE.Mesh(new THREE.IcosahedronGeometry(r * (1 - (k / n) * 0.3), 0), mat);
    lump.position.copy(p).addScaledVector(side, (k % 2 ? 1 : -1) * r * 0.35); lump.scale.set(1, 0.8, 0.8); lump.castShadow = true; grp.add(lump);
  }
};
/** a point on the scalp: angle around (0 = front, 90 = character's left), height on the head; pushed out by `out` */
const scalp = (deg: number, y: number, out = 0.04) => {
  const r = (y <= 0.92 ? 0.6 : Math.sqrt(Math.max(0, 0.6 * 0.6 - ((y - 0.92) / 0.28) ** 2 * 0.36))) + out;
  return V(Math.sin((deg * Math.PI) / 180) * r, y, Math.cos((deg * Math.PI) / 180) * r);
};
/** a speckled hair material for tight textures (fades, flat tops, puffs) */
const speckled = (color: string, rough = 0.95) => {
  const c = document.createElement("canvas"); c.width = c.height = 128; const g2 = c.getContext("2d")!;
  g2.fillStyle = color; g2.fillRect(0, 0, 128, 128);
  for (let i = 0; i < 1400; i++) { g2.fillStyle = i % 3 ? `rgba(0,0,0,${0.12 + (i % 5) * 0.04})` : "rgba(255,255,255,0.08)"; g2.fillRect((i * 37) % 128, (i * 91) % 128, 2, 2); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(3, 3);
  return new THREE.MeshStandardMaterial({ map: t, roughness: rough, flatShading: true });
};
const tieM = (color = "#f2efe8") => new THREE.MeshStandardMaterial({ color, roughness: 0.55 });
const darkOf = (color: string, k = 0.35) => "#" + new THREE.Color(color).multiplyScalar(k).getHexString();

export const buildHair = (style: HairStyle, color: string) => {
  const grp = new THREE.Group();
  if (style === "bald") return grp;
  if ((HAIR3_STYLES as readonly string[]).includes(style)) return buildHair3(style as Hair3Style, color);
  const mat = new THREE.MeshStandardMaterial({ color, roughness: 0.75, flatShading: true });
  const R = 0.66;
  const spike = new THREE.ConeGeometry(0.16, 0.42, 4);
  const box = new THREE.BoxGeometry(1, 1, 1);
  switch (style) {
    case "sidePart": { // H01: smooth swept cap sitting low on the forehead, lower on one side, short pointed sideburns
      const smooth = new THREE.MeshStandardMaterial({ color, roughness: 0.75 });
      // hairline: high over the forehead (tilted back), lower at the back; tilted sideways so one side sits lower
      const dome = new THREE.SphereGeometry(0.71, 16, 8, 0, Math.PI * 2, 0, Math.PI * 0.5);
      add(grp, dome, smooth, [0, 0.8, -0.05], [-0.3, 0, -0.14], [1, 0.86, 1.03]);
      add(grp, new THREE.SphereGeometry(0.3, 10, 6), smooth, [0.22, 1.0, 0.34], [0, 0, -0.3], [1.25, 0.5, 1]); // the swept fringe bulge
      for (const sx of [-1, 1]) add(grp, spike, smooth, [sx * 0.59, 0.72, 0.1], [Math.PI, 0, 0], [0.3, 0.6, 0.8]);
      break;
    }
    case "bob": // H02: shoulder-length straight bob with a straight fringe
      add(grp, cap(R, 0.4), mat, [0, 0.9, 0]);
      add(grp, box, mat, [0, 0.42, -0.34], [0, 0, 0], [1.34, 1.05, 0.66]);
      for (const sx of [-1, 1]) add(grp, box, mat, [sx * 0.6, 0.45, 0], [0, 0, 0], [0.16, 1.0, 0.9]);
      add(grp, box, mat, [0, 0.98, 0.52], [0, 0, 0], [1.1, 0.2, 0.16]);
      break;
    case "long": // H03: long layered hair, one thick lock in front of the shoulder
      add(grp, cap(R + 0.04, 0.48), mat, [0, 0.9, 0]);
      add(grp, box, mat, [0, 0.1, -0.4], [0.08, 0, 0], [1.4, 1.9, 0.6]);
      add(grp, box, mat, [0.62, 0.0, 0.2], [0, 0, 0.08], [0.34, 1.8, 0.4]);
      add(grp, box, mat, [-0.62, 0.45, 0.05], [0, 0, 0], [0.18, 1.0, 0.8]);
      add(grp, spike, mat, [0.2, 0.98, 0.5], [1.75, 0, 0.9], [1.1, 1.1, 0.6]);
      break;
    case "ponytail": // H04
      add(grp, cap(R + 0.02, 0.46), mat, [0, 0.9, 0]);
      add(grp, box, mat, [0, 0.65, -0.3], [0, 0, 0], [1.3, 0.6, 0.7]);
      add(grp, box, mat, [0.5, -0.1, -0.2], [0, 0, 0.12], [0.36, 1.7, 0.36]);
      break;
    case "tufts": // H05
      add(grp, cap(R, 0.36), mat, [0, 0.92, 0]);
      for (let i = 0; i < 6; i++) add(grp, spike, mat, [Math.cos(i * 1.05) * 0.36, 1.2, Math.sin(i * 1.05) * 0.36], [Math.sin(i) * 0.5, 0, Math.cos(i * 2) * 0.5], [0.8, 0.7, 0.8]);
      break;
    case "bun": // H06
      add(grp, cap(R, 0.4), mat, [0, 0.9, 0]);
      add(grp, new THREE.IcosahedronGeometry(0.26, 0), mat, [0, 1.42, -0.1]);
      break;
    case "curly": // H07
      for (let i = 0; i < 9; i++) add(grp, new THREE.IcosahedronGeometry(0.3, 0), mat, [Math.cos(i * 0.7) * 0.42 * (i < 8 ? 1 : 0), 0.95 + (i % 3) * 0.13, Math.sin(i * 0.7) * 0.42 * (i < 8 ? 1 : 0) - 0.05]);
      break;
    case "spikyTop": // H08
      add(grp, cap(R, 0.3), mat, [0, 0.92, 0]);
      for (let i = 0; i < 7; i++) add(grp, spike, mat, [Math.cos(i * 0.9) * 0.3, 1.32, Math.sin(i * 0.9) * 0.3], [0, i, 0], [0.9, 1.3, 0.9]);
      break;
    case "rainHat": // a domed hat with a wide brim, lower at the back
      mat.flatShading = false;
      add(grp, cap(R + 0.04, 0.6, 20), mat, [0, 0.8, 0]);
      add(grp, new THREE.CylinderGeometry(R + 0.42, R + 0.5, 0.09, 24), mat, [0, 0.82, -0.06], [-0.12, 0, 0]);
      break;
    // ------------------------------------------------ added 2026-12-03: chunky, layered styles
    case "swoop": { // big layered hair with a side-swept fringe and locks flicking out at the sides and back
      const smooth = new THREE.MeshStandardMaterial({ color, roughness: 0.7, flatShading: true });
      add(grp, cap(0.7, 0.55, 12), smooth, [0, 0.82, -0.04], [-0.12, 0, 0]);
      // fringe: five locks swept to the character's right, hanging over the forehead (stop above the eyes)
      for (let i = 0; i < 5; i++) lock(grp, smooth, [-0.34 + i * 0.17, 1.24, 0.34], 148 + jit(i, 1) * 10, -25 + i * 4, 0.46 + (i === 3 ? 0.1 : 0), 0.27, 0.5, 20);
      // sides: locks down past the ears, flicking out
      for (const sx of [-1, 1]) for (let i = 0; i < 3; i++) lock(grp, smooth, [sx * 0.56, 1.02 - i * 0.08, 0.16 - i * 0.22], 160 - i * 8, sx * (95 + i * 15), 0.58 + i * 0.06, 0.27, 0.5, sx * 15);
      // back: a fan of locks pointing down and out
      for (let i = 0; i < 6; i++) lock(grp, smooth, [-0.45 + i * 0.18, 1.0 - Math.abs(i - 2.5) * 0.03, -0.45], 150 + jit(i, 2) * 14, 180 + (i - 2.5) * 14, 0.62 + jit(i, 3) * 0.1, 0.28, 0.5);
      // crown volume
      for (let i = 0; i < 5; i++) lock(grp, smooth, [-0.3 + i * 0.15, 1.3, -0.1 + jit(i, 4) * 0.2], 60 + jit(i, 5) * 20, i * 70, 0.4, 0.28, 0.5);
      break;
    }
    case "messy": { // short, untidy locks pointing every way
      add(grp, cap(R + 0.02, 0.42), mat, [0, 0.9, 0]);
      for (let i = 0; i < 18; i++) {
        const a = (i / 18) * Math.PI * 2 + jit(i, 1) * 0.4, ring = i % 3, r = 0.2 + ring * 0.17;
        lock(grp, mat, [Math.sin(a) * r, 1.28 - ring * 0.1, Math.cos(a) * r], 35 + ring * 25 + jit(i, 2) * 25, (a * 180) / Math.PI, 0.3 + jit(i, 3) * 0.12, 0.18);
      }
      for (let i = 0; i < 4; i++) lock(grp, mat, [-0.25 + i * 0.17, 1.18, 0.4], 135 + jit(i, 4) * 15, jit(i, 5) * 30, 0.26, 0.16);
      break;
    }
    case "mohawk": { // shaved sides, a crest of tall spikes from front to back
      shell(grp, "#" + new THREE.Color(color).multiplyScalar(0.35).getHexString());
      add(grp, box, mat, [0, 1.2, -0.04], [-0.1, 0, 0], [0.26, 0.2, 1.2]);
      // a crest of flat fins, wide front-to-back and thin side-to-side, leaning back a little
      for (let i = 0; i < 5; i++) {
        const piv = lock(grp, mat, [0, 1.24 - Math.abs(i - 2) * 0.04, 0.42 - i * 0.22], 0, 90, 0.5 + (2 - Math.abs(i - 2)) * 0.12, 0.34, 0.28);
        piv.rotation.x = -0.25 - i * 0.08;
      }
      break;
    }
    case "afro": { // big round volume made of faceted clumps
      const big = new THREE.IcosahedronGeometry(1, 1);
      add(grp, big, mat, [0, 1.12, -0.12], [0, 0, 0], [0.92, 0.78, 0.9]);
      for (let i = 0; i < 14; i++) {
        const a = (i / 14) * Math.PI * 2, y = 1.1 + jit(i, 1) * 0.5;
        add(grp, new THREE.IcosahedronGeometry(0.28, 0), mat, [Math.sin(a) * 0.85, y, Math.cos(a) * 0.8 - 0.12]);
      }
      add(grp, box, mat, [0, 0.95, 0.5], [0, 0, 0], [1.1, 0.15, 0.18]);   // a clean hairline over the forehead
      break;
    }
    case "twinTails": { // fringe and two long tails tied at the sides
      add(grp, cap(R + 0.03, 0.46, 12), mat, [0, 0.88, 0]);
      for (let i = 0; i < 4; i++) lock(grp, mat, [-0.27 + i * 0.18, 1.2, 0.36], 155, jit(i, 1) * 12, 0.34, 0.2, 0.5);
      for (const sx of [-1, 1]) {
        add(grp, new THREE.CylinderGeometry(0.12, 0.12, 0.12, 10), new THREE.MeshStandardMaterial({ color: "#e84a6a", roughness: 0.5 }), [sx * 0.68, 1.0, -0.12], [0, 0, Math.PI / 2]);
        for (let k = 0; k < 3; k++) lock(grp, mat, [sx * (0.78 + k * 0.03), 1.0 - k * 0.05, -0.12 + (k - 1) * 0.08], 170 - k * 6, sx * 100, 1.5 - k * 0.15, 0.24, 0.6);
      }
      break;
    }
    case "longWavy": { // long hair down the back in wavy locks
      add(grp, cap(R + 0.04, 0.5, 12), mat, [0, 0.88, 0]);
      add(grp, box, mat, [0, 0.98, 0.5], [0, 0, 0], [0.9, 0.16, 0.14]);
      for (let i = 0; i < 7; i++) {
        const x = -0.6 + i * 0.2, z = -0.35 - Math.abs(i - 3) * -0.04;
        // each lock: three segments that zig-zag, so the hair waves
        let y = 0.95;
        for (let k = 0; k < 3; k++) { lock(grp, mat, [x + (k % 2 ? 0.06 : -0.04), y, z - k * 0.04], 180 + (k % 2 ? 12 : -12), 0, 0.62, 0.2, 0.6); y -= 0.58; }
      }
      for (const sx of [-1, 1]) for (let k = 0; k < 2; k++) lock(grp, mat, [sx * 0.6, 0.95 - k * 0.55, 0.1], 180 + (k % 2 ? 10 : -10), 0, 0.6, 0.2, 0.6);
      break;
    }
    case "buzz": // very short: a thin, slightly speckled cap close to the head
      shell(grp, color);
      break;
    case "slickBack": { // smooth, combed straight back with ridges
      const smooth = new THREE.MeshStandardMaterial({ color, roughness: 0.4 });
      add(grp, new THREE.SphereGeometry(0.69, 20, 10, 0, Math.PI * 2, 0, Math.PI * 0.5), smooth, [0, 0.84, -0.06], [-0.22, 0, 0], [1, 0.8, 1.06]);
      for (const x of [-0.25, 0, 0.25]) add(grp, new THREE.CylinderGeometry(0.05, 0.05, 1.0, 6), smooth, [x, 1.22, -0.08], [Math.PI / 2 - 0.25, 0, 0]);
      add(grp, box, smooth, [0, 0.72, -0.55], [0.2, 0, 0], [1.1, 0.45, 0.3]);
      break;
    }
    case "braids": { // two braids down the front of the shoulders
      add(grp, cap(R + 0.03, 0.46, 12), mat, [0, 0.88, 0]);
      add(grp, box, mat, [0, 0.98, 0.5], [0, 0, 0], [0.9, 0.14, 0.12]);
      for (const sx of [-1, 1]) {
        for (let k = 0; k < 7; k++) add(grp, new THREE.IcosahedronGeometry(0.15, 0), mat, [sx * (0.62 + (k % 2 ? 0.04 : -0.02)), 0.75 - k * 0.2, 0.1 + k * 0.02]);
        add(grp, new THREE.CylinderGeometry(0.08, 0.08, 0.08, 8), new THREE.MeshStandardMaterial({ color: "#f2c84a", roughness: 0.5 }), [sx * 0.62, -0.62, 0.24]);
      }
      break;
    }
    case "cap": case "capBack": { // baseball cap (colour = the cap), short hair showing at the sides and back
      const back = style === "capBack" ? Math.PI : 0;
      const capM = new THREE.MeshStandardMaterial({ color, roughness: 0.7 });
      const hairM = new THREE.MeshStandardMaterial({ color: "#2e221a", roughness: 0.8, flatShading: true });
      add(grp, cap(R + 0.04, 0.5, 20), capM, [0, 0.88, 0]);
      add(grp, new THREE.CylinderGeometry(R + 0.05, R + 0.05, 0.12, 20), new THREE.MeshStandardMaterial({ color: new THREE.Color(color).multiplyScalar(0.8), roughness: 0.7 }), [0, 0.9, 0]);
      const brim = new THREE.Group(); brim.rotation.y = back; grp.add(brim);
      add(brim as THREE.Group, new THREE.CylinderGeometry(0.5, 0.5, 0.06, 20, 1, false, -Math.PI / 2, Math.PI), new THREE.MeshStandardMaterial({ color: new THREE.Color(color).multiplyScalar(0.85), roughness: 0.7 }), [0, 0.92, 0.55], [0.12, 0, 0], [1.1, 1, 1]);
      add(grp, new THREE.SphereGeometry(0.07, 8, 6), capM, [0, 1.38, 0]);
      for (let i = 0; i < 5; i++) lock(grp, hairM, [-0.4 + i * 0.2, 0.92, -0.5], 165, 180 + (i - 2) * 12, 0.25, 0.16);
      if (style === "capBack") for (let i = 0; i < 3; i++) lock(grp, hairM, [-0.18 + i * 0.18, 1.0, 0.5], 140, jit(i, 1) * 20, 0.22, 0.16);
      break;
    }
    case "bentBrimHat": { // added 2026-12-04 (shadows): a felt hat sitting on the brow, its brim bent down at the front
      // The hat is built around the head, never through it: the head is radius 0.6 up to y 0.92, then rounds to 0.32 at
      // y 1.2. The crown is wider than the head at its base, the brim is a ring starting outside the head, and the front
      // half tilts down about the side-to-side axis, which keeps its inner edge outside the face.
      const hatM = new THREE.MeshStandardMaterial({ color, roughness: 0.85 });
      const band = new THREE.MeshStandardMaterial({ color: new THREE.Color(color).multiplyScalar(0.45), roughness: 0.7 });
      const brimM = new THREE.MeshStandardMaterial({ color: new THREE.Color(color).multiplyScalar(0.9), roughness: 0.85, side: THREE.DoubleSide });
      const hairM = new THREE.MeshStandardMaterial({ color: "#2e221a", roughness: 0.8, flatShading: true });
      for (let i = 0; i < 5; i++) lock(grp, hairM, [-0.4 + i * 0.2, 0.86, -0.52], 165, 180 + (i - 2) * 12, 0.25, 0.16);   // hair at the nape
      const Y = 0.98;                                                                                          // brow line
      add(grp, new THREE.CylinderGeometry(0.6, 0.68, 0.66, 24), hatM, [0, Y + 0.33, 0]);                      // crown
      add(grp, new THREE.BoxGeometry(0.42, 0.1, 0.95), band, [0, Y + 0.64, 0]);                                // the pinch on top
      add(grp, new THREE.CylinderGeometry(0.69, 0.69, 0.16, 24), band, [0, Y + 0.09, 0]);                     // band
      const ring = (a0: number) => new THREE.LatheGeometry([new THREE.Vector2(0.66, 0), new THREE.Vector2(1.12, 0), new THREE.Vector2(1.12, 0.05), new THREE.Vector2(0.66, 0.05)], 16, a0, Math.PI);
      add(grp, ring(Math.PI * 0.5), brimM, [0, Y, 0]);                                                        // back half, flat
      const bent = new THREE.Group(); bent.position.set(0, Y, 0); bent.rotation.set(0.22, 0, 0); grp.add(bent);
      add(bent, ring(-Math.PI * 0.5), brimM, [0, 0, 0]);                                                      // front half, drooping
      break;
    }
    case "spaceBuns": { // added 2026-12-03: two round buns high on the head, a choppy fringe, wisps at the temples
      add(grp, cap(R + 0.03, 0.46, 12), mat, [0, 0.88, 0]);
      for (let i = 0; i < 5; i++) lock(grp, mat, [-0.34 + i * 0.17, 1.18, 0.38], 150 + jit(i, 2) * 14, jit(i, 3) * 14, 0.32, 0.19, 0.5);
      const tie = new THREE.MeshStandardMaterial({ color: "#f2efe8", roughness: 0.6 });
      for (const sx of [-1, 1]) {
        add(grp, new THREE.CylinderGeometry(0.2, 0.24, 0.12, 10), tie, [sx * 0.36, 1.26, -0.06], [0, 0, sx * -0.35]);
        const bun = add(grp, new THREE.IcosahedronGeometry(0.33, 1), mat, [sx * 0.46, 1.48, -0.08]);
        bun.scale.set(1, 0.9, 1);
        for (let k = 0; k < 4; k++) lock(grp, mat, [sx * (0.46 + Math.cos(k * 1.6) * 0.2), 1.5 + Math.sin(k * 1.6) * 0.15, -0.08 + 0.26], 60 + k * 30, sx * 20, 0.18, 0.12, 0.5); // wrapped strands
        lock(grp, mat, [sx * 0.6, 0.98, 0.25], 175, 0, 0.42, 0.12, 0.5);   // wisp at the temple
      }
      break;
    }
    case "curtains": { // added 2026-12-03: a middle part with two curtains of fringe swept out to the sides, full back
      add(grp, cap(R + 0.04, 0.5, 12), mat, [0, 0.88, 0]);
      for (const sx of [-1, 1]) {
        for (let i = 0; i < 4; i++) lock(grp, mat, [sx * (0.06 + i * 0.13), 1.22 - i * 0.03, 0.4 - i * 0.04], 150 - i * 6, sx * (25 + i * 12), 0.5 - i * 0.04, 0.22, 0.5, sx * -10);
        for (let k = 0; k < 2; k++) lock(grp, mat, [sx * 0.62, 1.0 - k * 0.2, 0.15 - k * 0.2], 178, sx * 6, 0.45, 0.2, 0.55);  // side layers over the ears
      }
      for (let i = 0; i < 5; i++) lock(grp, mat, [-0.44 + i * 0.22, 1.0, -0.5], 182 + jit(i, 5) * 10, 180, 0.55, 0.24, 0.55);   // back layers to the nape
      break;
    }
    // ------------------------------------------------ style pack 2 (2026-12-03). Hair that falls below the shoulders goes
    // in front of the chest (z > 0.62) or down the back (z < -0.58) so that it never cuts through the torso.
    case "pixie": { // W: a short cropped cut, a soft fringe swept to one side, tapered at the nape
      add(grp, cap(R + 0.02, 0.44, 12), mat, [0, 0.88, -0.02]);
      for (let i = 0; i < 6; i++) lock(grp, mat, [-0.36 + i * 0.13, 1.16 - i * 0.01, 0.36], 128 + i * 3, -40 + jit(i, 1) * 8, 0.34 - i * 0.02, 0.24, 0.45, 15);
      for (let i = 0; i < 7; i++) lock(grp, mat, [-0.36 + i * 0.12, 0.92, -0.5], 168 + jit(i, 2) * 8, 180 + (i - 3) * 10, 0.24, 0.2, 0.45);
      for (const sx of [-1, 1]) { lock(grp, mat, [sx * 0.6, 0.98, 0.12], 172, sx * 80, 0.28, 0.2, 0.45); lock(grp, mat, [sx * 0.6, 0.98, -0.18], 170, sx * 100, 0.26, 0.2, 0.45); }
      for (let i = 0; i < 6; i++) lock(grp, mat, [-0.25 + i * 0.1, 1.26, -0.05 + jit(i, 3) * 0.2], 70 + jit(i, 4) * 20, 150 + i * 12, 0.26, 0.22, 0.45);
      break;
    }
    case "wolfCut": { // unisex: a choppy, shaggy crown, a short curtain fringe, long layers at the nape
      add(grp, cap(R + 0.04, 0.5, 12), mat, [0, 0.88, 0]);
      for (let i = 0; i < 12; i++) { const a = (i / 12) * 360 + jit(i, 1) * 20; lock(grp, mat, [Math.sin((a * Math.PI) / 180) * 0.3, 1.3, Math.cos((a * Math.PI) / 180) * 0.3 - 0.05], 55 + jit(i, 2) * 30, a, 0.34 + jit(i, 3) * 0.1, 0.22, 0.5); }
      for (const sx of [-1, 1]) for (let i = 0; i < 3; i++) lock(grp, mat, [sx * (0.08 + i * 0.15), 1.16, 0.42 - i * 0.04], 158 - i * 4, sx * (20 + i * 15), 0.3, 0.22, 0.5, sx * -12);
      for (const sx of [-1, 1]) for (let k = 0; k < 3; k++) lock(grp, mat, [sx * 0.64, 0.98 - k * 0.16, 0.18 - k * 0.22], 172 - k * 6, sx * (70 + k * 25), 0.42, 0.22, 0.5, sx * 20);
      for (let i = 0; i < 7; i++) lock(grp, mat, [-0.45 + i * 0.15, 0.85 - Math.abs(i - 3) * 0.03, -0.52], 176 + jit(i, 5) * 10, 180 + (i - 3) * 12, 0.75 + jit(i, 6) * 0.15, 0.24, 0.5);
      break;
    }
    case "locs": { // M/W: shoulder-length locs all round (not over the face), gathered loosely, with a few gold cuffs
      add(grp, cap(R + 0.03, 0.48, 14), mat, [0, 0.88, 0]);
      const cuff = new THREE.MeshStandardMaterial({ color: "#d8b048", roughness: 0.3, metalness: 0.6 });
      for (let i = 0; i < 20; i++) {
        const a = -150 + (i / 19) * 300; if (Math.abs(a) < 48) continue;  // leave the face open
        const top = scalp(a, 1.02, 0.06), back = Math.abs(a) > 100;
        const mid = V(top.x * 1.12, 0.45, back ? top.z - 0.05 : top.z * 1.1);
        const end = V(mid.x * 1.02, back ? -0.35 : 0.12, back ? Math.min(mid.z, -0.62) : mid.z);
        rope(grp, mat, top, mid, 0.075); rope(grp, mat, mid, end, 0.07);
        if (i % 5 === 2) { const c = rope(grp, cuff, mid.clone().lerp(end, 0.45), mid.clone().lerp(end, 0.6), 0.09, 8); c.castShadow = false; }
      }
      for (let i = 0; i < 5; i++) { const a = -40 + i * 20; rope(grp, mat, scalp(a, 1.0, 0.05), scalp(a * 1.4 + (a >= 0 ? 60 : -60), 1.22, 0.02), 0.075); } // front locs swept back over the top
      break;
    }
    // ------------------------------------------------ added 2026-12-03 (video 5)
    case "mullet": { // unisex: short spiky top and sides, a flicked fringe, long straight layers falling down the back of the neck
      add(grp, cap(R + 0.03, 0.46, 12), mat, [0, 0.9, 0]);
      for (let i = 0; i < 9; i++) { const a = -60 + i * 15; lock(grp, mat, [Math.sin((a * Math.PI) / 180) * 0.32, 1.28, Math.cos((a * Math.PI) / 180) * 0.32], 40 + jit(i, 1) * 25, a + 180, 0.32 + jit(i, 2) * 0.08, 0.22, 0.5); }
      for (let i = 0; i < 5; i++) lock(grp, mat, [-0.3 + i * 0.15, 1.18, 0.44], 150 + jit(i, 3) * 8, (i - 2) * 12, 0.28, 0.22, 0.5, 10);
      for (const sx of [-1, 1]) lock(grp, mat, [sx * 0.63, 1.0, 0.05], 175, sx * 85, 0.3, 0.2, 0.45);
      for (let i = 0; i < 8; i++) lock(grp, mat, [-0.5 + i * 0.143, 0.9, -0.6], 178 + jit(i, 4) * 6, 180 + (i - 3.5) * 6, 1.25 + jit(i, 5) * 0.2, 0.24, 0.5);
      break;
    }
    case "highPony": { // W: hair pulled up into a high ponytail with a scrunchie, a soft swooped fringe, the tail swinging down the back
      add(grp, cap(R + 0.03, 0.46, 14), mat, [0, 0.9, 0]);
      for (let i = 0; i < 6; i++) lock(grp, mat, [-0.4 + i * 0.13, 1.18 - i * 0.015, 0.4], 135 + i * 4, -35 + jit(i, 1) * 8, 0.42 - i * 0.03, 0.24, 0.5, 15);
      const top = V(0, 1.42, -0.32);
      add(grp, new THREE.TorusGeometry(0.17, 0.08, 6, 14), tieM("#e84a8a"), [top.x, top.y, top.z], [Math.PI / 2 - 0.5, 0, 0]);
      rope(grp, mat, top, V(0, 1.2, -0.72), 0.17, 8); rope(grp, mat, V(0, 1.2, -0.72), V(0, 0.55, -0.82), 0.15, 8); rope(grp, mat, V(0, 0.55, -0.82), V(0, 0.1, -0.74), 0.1, 8);
      for (let i = 0; i < 4; i++) lock(grp, mat, [(i - 1.5) * 0.08, 0.3, -0.8], 180 + jit(i, 2) * 10, 180, 0.35, 0.14, 0.5);
      break;
    }
    case "manBun": { // M: shaved sides, the top combed back into a bun at the crown
      shell(grp, darkOf(color, 0.4));
      const smooth = new THREE.MeshStandardMaterial({ color, roughness: 0.55, flatShading: true });
      add(grp, new THREE.SphereGeometry(0.62, 16, 8, 0, Math.PI * 2, 0, Math.PI * 0.45), smooth, [0, 0.96, -0.02], [-0.15, 0, 0], [0.78, 0.6, 1.02]);
      for (const x of [-0.18, 0, 0.18]) add(grp, new THREE.CylinderGeometry(0.045, 0.045, 0.9, 6), smooth, [x, 1.26, 0.0], [Math.PI / 2 - 0.35, 0, 0]);
      const bun = add(grp, new THREE.IcosahedronGeometry(0.26, 1), smooth, [0, 1.28, -0.42]); bun.scale.set(1, 0.85, 0.9);
      add(grp, new THREE.CylinderGeometry(0.15, 0.17, 0.08, 10), tieM("#1a1a1a"), [0, 1.2, -0.34], [0.9, 0, 0]);
      break;
    }
    case "quiff": { // M: short sides and a tall front swept up and back
      shell(grp, darkOf(color, 0.55));
      add(grp, cap(R - 0.02, 0.4, 12), mat, [0, 0.94, -0.06], [-0.1, 0, 0], [0.82, 1, 1]);
      for (let i = 0; i < 5; i++) lock(grp, mat, [-0.26 + i * 0.13, 1.1, 0.32], 22 + jit(i, 1) * 10, jit(i, 2) * 20, 0.55 - Math.abs(i - 2) * 0.06, 0.3, 0.5, 0);
      for (let i = 0; i < 4; i++) lock(grp, mat, [-0.2 + i * 0.13, 1.42, 0.25], 120, 180 + jit(i, 3) * 10, 0.5, 0.28, 0.5);   // rolling back over the top
      for (let i = 0; i < 5; i++) lock(grp, mat, [-0.24 + i * 0.12, 1.3, -0.15], 125, 180, 0.4, 0.26, 0.5);
      break;
    }
    case "cornrows": { // M/W: tight braided rows from the hairline over the head to the nape
      shell(grp, darkOf(color, 0.6));
      const rowM = new THREE.MeshStandardMaterial({ color: new THREE.Color(color).multiplyScalar(1.6).getHexString() === "000000" ? "#2a1a12" : "#" + new THREE.Color(color).lerp(new THREE.Color("#5a3a28"), 0.35).getHexString(), roughness: 0.45, flatShading: true });
      for (let r = -3; r <= 3; r++) {
        const x = r * 0.15, pts: THREE.Vector3[] = [];
        for (let k = 0; k <= 12; k++) {
          const ph = 0.62 + (k / 12) * 2.0, y = 0.62 + Math.sin(ph) * 0.6, rz = Math.sqrt(Math.max(0, 0.66 * 0.66 - x * x * 1.1));
          pts.push(V(x * (1 - 0.15 * Math.sin(ph)), Math.min(y, 1.24), Math.cos(ph) * rz));
        }
        for (let k = 0; k < pts.length - 1; k++) { const l = rope(grp, rowM, pts[k], pts[k + 1], 0.068, 5); l.scale.x = 1.3; }
      }
      break;
    }
    case "sideBraid": { // W: long hair swept to one side into a thick braid lying over the front of the left shoulder
      add(grp, cap(R + 0.04, 0.5, 12), mat, [0, 0.88, 0], [0, 0, 0.1]);
      for (let i = 0; i < 5; i++) lock(grp, mat, [-0.36 + i * 0.16, 1.18, 0.38], 140 + i * 3, 60 - jit(i, 1) * 10, 0.4, 0.24, 0.5, 10);   // fringe swept to her left
      for (let i = 0; i < 7; i++) lock(grp, mat, [-0.5 + i * 0.16, 0.95, -0.5 + Math.abs(i - 3) * 0.03], 160 + i * 2, 180 - 35 - i * 4, 0.75 - i * 0.04, 0.26, 0.5, 15); // swept round to the braid
      braid(grp, mat, [V(0.55, 0.62, -0.25), V(0.72, 0.25, 0.25), V(0.66, -0.25, 0.72), V(0.6, -1.0, 0.74)], 0.2);
      add(grp, new THREE.CylinderGeometry(0.1, 0.1, 0.1, 10), tieM("#e84a6a"), [0.6, -1.05, 0.74]);
      for (let k = 0; k < 3; k++) lock(grp, mat, [0.6, -1.1, 0.74], 180 + (k - 1) * 15, 90, 0.3, 0.14, 0.6);                             // the tuft
      lock(grp, mat, [-0.58, 0.95, 0.2], 176, -10, 0.55, 0.2, 0.5);                                                                     // a wisp by the right cheek
      break;
    }
    case "halfUp": { // W: long straight hair down the back, the top half tied into a small bun, face-framing pieces
      add(grp, cap(R + 0.04, 0.5, 12), mat, [0, 0.88, 0]);
      add(grp, box, mat, [0, 0.98, 0.5], [0, 0, 0], [0.8, 0.14, 0.12]);
      for (let i = 0; i < 7; i++) lock(grp, mat, [-0.5 + i * 0.167, 0.95, -0.56], 180 + jit(i, 1) * 6, 180, 1.12 + jit(i, 2) * 0.12, 0.26, 0.5);
      add(grp, box, mat, [0, 0.4, -0.6], [0.02, 0, 0], [1.3, 1.1, 0.12]);
      for (const sx of [-1, 1]) lock(grp, mat, [sx * 0.62, 1.0, 0.25], 180, 0, 0.75, 0.2, 0.5, sx * 6);                                  // face-framing pieces
      const bun = add(grp, new THREE.IcosahedronGeometry(0.22, 1), mat, [0, 1.22, -0.5]); bun.scale.set(1, 0.85, 0.85);
      add(grp, new THREE.CylinderGeometry(0.13, 0.15, 0.07, 10), tieM("#f2efe8"), [0, 1.15, -0.42], [1.0, 0, 0]);
      break;
    }
    case "bigCurls": { // W: a big cloud of long spiral curls past the shoulders
      add(grp, cap(R + 0.06, 0.5, 12), mat, [0, 0.88, 0]);
      const curl = new THREE.IcosahedronGeometry(0.17, 0);
      for (let i = 0; i < 18; i++) { const a = -160 + (i / 17) * 320; if (Math.abs(a) < 40) continue; const p = scalp(a, 1.05 + jit(i, 1) * 0.15, 0.14); add(grp, new THREE.IcosahedronGeometry(0.22, 0), mat, [p.x, p.y, p.z]); }
      for (let i = 0; i < 8; i++) add(grp, new THREE.IcosahedronGeometry(0.2, 0), mat, [-0.4 + i * 0.115, 1.3 + jit(i, 2) * 0.06, 0.1 - Math.abs(i - 3.5) * 0.05]);
      for (const sx of [-1, 1]) for (let k = 0; k < 4; k++) add(grp, curl, mat, [sx * (0.74 + jit(k, 3) * 0.06), 0.85 - k * 0.2, 0.0 - k * 0.12]);     // down the sides to the shoulders
      for (let c = 0; c < 7; c++) for (let k = 0; k < 6; k++) add(grp, curl, mat, [-0.6 + c * 0.2 + (k % 2) * 0.08, 0.95 - k * 0.24, -0.62 - (k % 2) * 0.06]);  // down the back
      break;
    }
    case "crownBraid": { // W: a braid wrapped round the head like a crown, soft wisps at the temples
      add(grp, cap(R + 0.03, 0.46, 12), mat, [0, 0.88, 0]);
      const pts: THREE.Vector3[] = [];
      for (let k = 0; k <= 24; k++) { const a = (k / 24) * Math.PI * 2; pts.push(V(Math.sin(a) * 0.62, 1.04 + Math.cos(a) * 0.05 + (Math.cos(a) > 0 ? 0.04 : -0.06), Math.cos(a) * 0.62)); }
      braid(grp, mat, pts, 0.15, 0.1);
      for (const sx of [-1, 1]) lock(grp, mat, [sx * 0.58, 0.98, 0.32], 176, sx * 10, 0.42, 0.13, 0.5, sx * 10);
      add(grp, new THREE.SphereGeometry(0.06, 8, 6), tieM("#f2e08a"), [0.45, 1.12, 0.45]);                                              // a little flower pin
      break;
    }
    case "flatTop": { // M: a high-top fade: tall, square-topped, faded short at the sides
      shell(grp, darkOf(color, 0.6));
      const sp = speckled(color);
      add(grp, new THREE.CylinderGeometry(0.6, 0.62, 0.46, 20), sp, [0, 1.24, -0.03], [0, 0, 0], [1, 1, 0.96]);
      add(grp, new THREE.CylinderGeometry(0.54, 0.6, 0.08, 20), sp, [0, 1.5, -0.03], [0, 0, 0], [1, 1, 0.96]);
      for (let i = 0; i < 16; i++) { const a = (i / 16) * Math.PI * 2; add(grp, new THREE.IcosahedronGeometry(0.1, 0), sp, [Math.sin(a) * 0.55, 1.5, Math.cos(a) * 0.53 - 0.03]); } // soft, textured top edge
      add(grp, box, sp, [0, 1.04, 0.52], [0, 0, 0], [0.95, 0.12, 0.1]);                                                               // a sharp line-up at the front
      break;
    }
    case "sleekLong": { // W: glossy, very long straight hair with a middle part, down the back and over both shoulders
      const gloss = new THREE.MeshStandardMaterial({ color, roughness: 0.3, flatShading: false });
      add(grp, new THREE.SphereGeometry(0.67, 20, 10, 0, Math.PI * 2, 0, Math.PI * 0.5), gloss, [0, 0.86, 0], [0, 0, 0], [1, 0.75, 1.02]);
      add(grp, box, darkOf(color, 0.4) ? new THREE.MeshStandardMaterial({ color: darkOf(color, 0.5) }) : gloss, [0, 1.28, 0.2], [0, 0, 0], [0.025, 0.02, 0.5]); // the part
      add(grp, box, gloss, [0, 0.0, -0.63], [0.02, 0, 0], [1.34, 2.1, 0.14]);                                                        // down the back
      const groove = new THREE.MeshStandardMaterial({ color: darkOf(color, 0.55), roughness: 0.4 });
      for (let i = 0; i < 6; i++) add(grp, box, groove, [-0.5 + i * 0.2, 0.05, -0.705], [0.02, 0, 0], [0.025, 1.9, 0.02]);            // strands
      for (let i = 0; i < 7; i++) lock(grp, gloss, [-0.6 + i * 0.2, -1.0, -0.63], 180, 180, 0.2 + (i % 2) * 0.08, 0.2, 0.5);          // tapered ends
      for (const sx of [-1, 1]) {
        add(grp, box, gloss, [sx * 0.64, 0.68, 0.06], [0, 0, 0], [0.12, 0.62, 0.9]);                                                  // over the ears
        add(grp, box, gloss, [sx * 0.55, -0.55, 0.66], [0.04, 0, 0], [0.34, 1.3, 0.12]);                                                // in front of the shoulders
        add(grp, box, gloss, [sx * 0.6, 0.2, 0.5], [0.85, 0, 0], [0.3, 0.12, 0.62]);                                                    // over the shoulder edge
      }
      break;
    }
    case "afroPuffs": { // W: a centre part and two big fluffy puffs at the sides of the head
      const sp = speckled(color, 1);
      add(grp, cap(R + 0.03, 0.44, 14), sp, [0, 0.88, 0]);
      add(grp, box, new THREE.MeshStandardMaterial({ color: darkOf(color, 0.5) }), [0, 1.3, 0.1], [0, 0, 0], [0.03, 0.02, 0.6]);
      for (const sx of [-1, 1]) {
        const puff = add(grp, new THREE.IcosahedronGeometry(0.48, 1), sp, [sx * 0.72, 1.22, -0.08]); puff.scale.set(1, 0.95, 0.95);
        for (let k = 0; k < 6; k++) add(grp, new THREE.IcosahedronGeometry(0.16, 0), sp, [sx * (0.72 + Math.cos(k) * 0.4), 1.22 + Math.sin(k * 1.3) * 0.36, -0.08 + Math.sin(k) * 0.3]);
        add(grp, new THREE.CylinderGeometry(0.22, 0.26, 0.1, 12), tieM("#e8c84a"), [sx * 0.44, 1.12, -0.06], [0, 0, sx * 0.9]);
      }
      add(grp, box, sp, [0, 0.98, 0.52], [0, 0, 0], [0.95, 0.1, 0.1]);
      break;
    }
    case "beanie": // H11
      mat.flatShading = false;
      add(grp, cap(R + 0.03, 0.62, 20), mat, [0, 0.78, 0]);
      add(grp, new THREE.CylinderGeometry(R + 0.06, R + 0.06, 0.2, 20), mat, [0, 0.82, 0]);
      break;
  }
  return grp;
};
