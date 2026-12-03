// Hair and hats: separate faceted low-poly meshes sitting on the head (head: radius 0.6, height 1.2, origin at the chin).
import * as THREE from "three";

import { HAIR_STYLES } from "../../schema/cast";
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

export const buildHair = (style: HairStyle, color: string) => {
  const grp = new THREE.Group();
  if (style === "bald") return grp;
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
    case "beanie": // H11
      mat.flatShading = false;
      add(grp, cap(R + 0.03, 0.62, 20), mat, [0, 0.78, 0]);
      add(grp, new THREE.CylinderGeometry(R + 0.06, R + 0.06, 0.2, 20), mat, [0, 0.82, 0]);
      break;
  }
  return grp;
};
