// Jewelry (added for "kings-taster"): crowns, chains, medals, brooches, earrings and hat bands as small, clean,
// slightly shiny meshes. Head pieces are in head space (head bottom at y 0, top at 1.2, radius 0.6);
// torso pieces in body space (torso front face at z 0.5, y 2..4). They stay still with the rigid parts.
import * as THREE from "three";
import type { CharacterDef } from "../../schema/cast";

type J = NonNullable<CharacterDef["jewelry"]>;
const metal = (c: string) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.4, metalness: 0.2 });
const gemM = (c: string) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.2, metalness: 0.1, emissive: new THREE.Color(c), emissiveIntensity: 0.18 });
const mesh = (g: THREE.BufferGeometry, m: THREE.Material, x: number, y: number, z: number, rx = 0, ry = 0, rz = 0) => {
  const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.rotation.set(rx, ry, rz); o.castShadow = true; return o;
};

/** a strap between two points on the chest, lying flat on the torso front */
const strap = (grp: THREE.Group, m: THREE.Material, a: [number, number], b: [number, number], w: number, z: number) => {
  const dx = b[0] - a[0], dy = b[1] - a[1], len = Math.hypot(dx, dy);
  grp.add(mesh(new THREE.BoxGeometry(w, len, 0.05), m, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, z, 0, 0, Math.atan2(-dx, dy)));
};

export const buildHeadJewelry = (j: J | undefined, hairStyle: string) => {
  const g = new THREE.Group();
  if (!j) return g;
  if (j.crown) {
    const m = metal(j.crown.color), n = j.crown.points ?? 5, y0 = hairStyle === "bald" ? 1.1 : 1.16;
    g.add(mesh(new THREE.CylinderGeometry(0.6, 0.58, 0.24, 28, 1, true), m, 0, y0, 0));
    (g.children[0] as THREE.Mesh).material = new THREE.MeshStandardMaterial({ color: j.crown.color, roughness: 0.4, metalness: 0.2, side: THREE.DoubleSide });
    for (let i = 0; i < n; i++) {
      const a = (i / n) * Math.PI * 2;
      g.add(mesh(new THREE.ConeGeometry(0.12, 0.3, 4), m, Math.sin(a) * 0.58, y0 + 0.26, Math.cos(a) * 0.58, 0, a + Math.PI / 4, 0));
    }
    if (j.crown.gem) g.add(mesh(new THREE.OctahedronGeometry(0.09), gemM(j.crown.gem), 0, y0, 0.61));
  }
  if (j.hatBand) {
    g.add(mesh(new THREE.CylinderGeometry(0.685, 0.685, 0.13, 28), metal(j.hatBand.color), 0, 0.8, 0));
    if (j.hatBand.gem) g.add(mesh(new THREE.OctahedronGeometry(0.1), gemM(j.hatBand.gem), 0, 0.8, 0.7));
  }
  if (j.earrings) for (const sx of [-1, 1]) g.add(mesh(new THREE.SphereGeometry(0.07, 10, 8), metal(j.earrings), sx * 0.61, 0.32, -0.02));
  return g;
};

export const buildTorsoJewelry = (j: J | undefined) => {
  const g = new THREE.Group();
  if (!j) return g;
  const z = 0.53;
  if (j.necklace) {
    const m = metal(j.necklace.color), w = j.necklace.heavy ? 0.16 : 0.07, bottom = j.necklace.heavy ? 3.2 : 3.35;
    strap(g, m, [-0.6, 4.0], [0, bottom], w, z); strap(g, m, [0.6, 4.0], [0, bottom], w, z);
    if (j.necklace.heavy) for (let i = 1; i < 4; i++) for (const sx of [-1, 1]) // links read as a chain of office
      g.add(mesh(new THREE.BoxGeometry(0.2, 0.2, 0.06), m, sx * 0.6 * (1 - i / 4), 4.0 - (4.0 - bottom) * (i / 4), z + 0.02, 0, 0, Math.PI / 4));
    if (j.necklace.pendant) {
      g.add(mesh(new THREE.CylinderGeometry(j.necklace.heavy ? 0.24 : 0.14, j.necklace.heavy ? 0.24 : 0.14, 0.06, 20), m, 0, bottom - 0.18, z + 0.02, Math.PI / 2));
      g.add(mesh(new THREE.OctahedronGeometry(j.necklace.heavy ? 0.12 : 0.08), gemM(j.necklace.pendant), 0, bottom - 0.18, z + 0.08));
    }
  }
  if (j.medal) {
    const r = new THREE.MeshStandardMaterial({ color: j.medal.ribbon, roughness: 0.8 });
    strap(g, r, [-0.35, 4.0], [-0.05, 3.45], 0.14, z); strap(g, r, [0.35, 4.0], [0.05, 3.45], 0.14, z);
    g.add(mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.06, 24), metal(j.medal.color), 0, 3.28, z + 0.03, Math.PI / 2));
  }
  if (j.star) { // a tin star with a ball on each point
    const sh = new THREE.Shape();
    for (let i = 0; i < 10; i++) { const a = (i / 10) * Math.PI * 2 + Math.PI / 2, rr = i % 2 ? 0.12 : 0.3; i ? sh.lineTo(Math.cos(a) * rr, Math.sin(a) * rr) : sh.moveTo(Math.cos(a) * rr, Math.sin(a) * rr); }
    const m = new THREE.MeshStandardMaterial({ color: j.star, roughness: 0.3, metalness: 0.65 });
    g.add(mesh(new THREE.ExtrudeGeometry(sh, { depth: 0.05, bevelEnabled: true, bevelSize: 0.015, bevelThickness: 0.015, bevelSegments: 1 }), m, 0.58, 3.5, z));
    for (let i = 0; i < 5; i++) { const a = (i / 5) * Math.PI * 2 + Math.PI / 2; g.add(mesh(new THREE.SphereGeometry(0.045, 8, 6), m, 0.58 + Math.cos(a) * 0.31, 3.5 + Math.sin(a) * 0.31, z + 0.04)); }
  }
  if (j.splat) { // flat blobs and drips over the chest front, so the stain moves with the body
    const m = new THREE.MeshStandardMaterial({ color: j.splat, roughness: 0.35, metalness: 0.05 }), m2 = new THREE.MeshStandardMaterial({ color: new THREE.Color(j.splat).multiplyScalar(1.35), roughness: 0.3 });
    const blobs: [number, number, number, THREE.Material][] = [[-0.1, 3.3, 0.5, m], [0.32, 3.62, 0.34, m], [-0.45, 3.0, 0.3, m], [0.25, 2.95, 0.26, m2], [-0.2, 3.72, 0.22, m2], [0.55, 3.2, 0.18, m], [-0.62, 3.45, 0.16, m2]];
    blobs.forEach(([x, y, r, mm], i) => g.add(mesh(new THREE.CylinderGeometry(r, r * 0.92, 0.03, 12 + (i % 3) * 2), mm, x, y, z + 0.015 + i * 0.002, Math.PI / 2)));
    for (const [x, y0, len] of [[-0.3, 2.95, 0.7], [0.05, 3.0, 0.95], [0.3, 2.8, 0.55], [-0.55, 2.85, 0.5]] as const) { // drips running down
      g.add(mesh(new THREE.BoxGeometry(0.07, len, 0.025), m, x, y0 - len / 2, z + 0.02)); g.add(mesh(new THREE.SphereGeometry(0.06, 8, 6), m, x, y0 - len, z + 0.02));
    }
  }
  if (j.brooch) {
    g.add(mesh(new THREE.CylinderGeometry(0.13, 0.13, 0.05, 6), metal("#d4a62a"), 0.58, 3.55, z, Math.PI / 2));
    g.add(mesh(new THREE.OctahedronGeometry(0.09), gemM(j.brooch), 0.58, 3.55, z + 0.05));
  }
  return g;
};
