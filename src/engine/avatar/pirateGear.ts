// Pirate and navy clothing in 3D (added 2026-12-05, "pirate"): frock-coat lapels, cuffs and tails, a sailor shirt's
// collar and sash ends, tricorn and bicorne hats, bandana, eyepatch, swimming goggles, a flamingo swim ring, a parrot,
// a hook hand and epaulettes. Same spaces as gear.ts: "body" = torso y 2..4, front z 0.5; "head" = chin y 0, top 1.2,
// radius 0.6, eyes at y 0.67, x +-0.2; "arm" = arm box centre, y -1..1 (hand end at -1), outer side at x = sx * 0.5.
import * as THREE from "three";
import type { CharacterDef } from "../../schema/cast";

const M = (color: string, rough = 0.8, metal = 0) => new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: metal });
const darker = (hex: string, k = 0.8) => "#" + new THREE.Color(hex).multiplyScalar(k).getHexString();
const put = (g: THREE.Object3D, geo: THREE.BufferGeometry, m: THREE.Material, p: [number, number, number], r: [number, number, number] = [0, 0, 0]) => {
  const o = new THREE.Mesh(geo, m);
  o.position.set(...p); o.rotation.set(...r); o.castShadow = true; o.receiveShadow = true;
  g.add(o); return o;
};
const B = (w: number, h: number, d: number) => new THREE.BoxGeometry(w, h, d);
const GOLD = "#d8b048";
const canvasTex = (w: number, h: number, draw: (x: CanvasRenderingContext2D) => void) => {
  const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
};
/** a white skull and crossbones on a transparent badge */
const skullTex = () => canvasTex(128, 128, (x) => {
  x.strokeStyle = "#f2eee4"; x.lineWidth = 12; x.lineCap = "round";
  x.beginPath(); x.moveTo(24, 96); x.lineTo(104, 120); x.moveTo(104, 96); x.lineTo(24, 120); x.stroke();
  x.fillStyle = "#f2eee4"; x.beginPath(); x.arc(64, 54, 36, 0, Math.PI * 2); x.fill(); x.fillRect(42, 70, 44, 26);
  x.fillStyle = "#1a1416"; for (const ex of [50, 78]) { x.beginPath(); x.arc(ex, 56, 10, 0, Math.PI * 2); x.fill(); }
  x.beginPath(); x.moveTo(64, 66); x.lineTo(58, 78); x.lineTo(70, 78); x.closePath(); x.fill();
  for (const tx of [50, 60, 70]) x.fillRect(tx, 84, 5, 12);
});

/** torso parts (lean group, body space) */
export const pirateBody = (def: CharacterDef, g: THREE.Group) => {
  const t = def.outfit.torso, gear = def.gear ?? {};
  if (t.kind === "frockCoat") {
    const coat = M(t.color, 0.75), tr = M(t.trim, 0.5, 0.3);
    // turned-back lapels from the shoulders down into the opening, edged in braid
    for (const sx of [-1, 1]) {
      put(g, B(0.42, 1.2, 0.08), coat, [sx * 0.52, 3.45, 0.55], [0, 0, sx * 0.12]);
      put(g, B(0.08, 1.2, 0.1), tr, [sx * 0.33, 3.43, 0.56], [0, 0, sx * 0.12]);
    }
    put(g, B(1.7, 0.32, 0.16), coat, [0, 4.1, -0.4]); for (const sx of [-1, 1]) put(g, B(0.16, 0.32, 0.8), coat, [sx * 0.76, 4.1, 0.02]); // rolled collar
    // lace jabot: three stacked ruffles under the chin
    const lace = M("#f4f0e6", 0.9);
    if (!t.bare) for (let k = 0; k < 3; k++) put(g, new THREE.ConeGeometry(0.24 - k * 0.04, 0.28, 8), lace, [0, 3.92 - k * 0.2, 0.58], [0.25, 0, 0]);
  }
  if (t.kind === "pirateShirt") {
    const m = M(t.color, 0.9);
    for (const sx of [-1, 1]) put(g, B(0.4, 0.08, 0.5), m, [sx * 0.34, 4.02, 0.36], [0.5, sx * 0.3, sx * -0.35]); // floppy open collar
    if (t.sash) { // the sash knot at the left hip with two ends hanging down the thigh
      const s = M(t.sash, 0.85);
      put(g, new THREE.SphereGeometry(0.2, 10, 8), s, [0.72, 2.6, 0.55]);
      put(g, B(0.24, 0.9, 0.06), s, [0.72, 2.05, 0.58], [0, 0, 0.12]);
      put(g, B(0.22, 0.75, 0.06), s, [0.9, 2.12, 0.56], [0, 0, -0.18]);
    }
  }
  if (gear.waistSash) { // wound round the waist, a knot at the right hip and a long end hanging to the knee
    const s = M(gear.waistSash, 0.85), d = M(darker(gear.waistSash, 0.78), 0.85);
    put(g, B(2.1, 0.55, 1.1), s, [0, 2.2, 0]);
    for (const y of [2.06, 2.32]) put(g, B(2.12, 0.04, 1.12), d, [0, y, 0]);
    put(g, new THREE.SphereGeometry(0.24, 10, 8), s, [-0.7, 2.2, 0.6]);
    put(g, B(0.42, 1.5, 0.07), s, [-0.72, 1.35, 0.62], [0.06, 0, -0.06]);
    put(g, B(0.44, 0.06, 0.08), d, [-0.76, 0.6, 0.66], [0.06, 0, -0.06]);
  }
  if (gear.swords) { // two sheathed curved swords through the sash at the left hip, hilts forward
    const sw = gear.swords, sheath = M(sw.color, 0.4), hilt = M(sw.hilt ?? "#1a1a22", 0.7), guard = M("#c8a040", 0.35, 0.6);
    for (const [k, dy] of [[0, 0], [1, -0.22]] as const) {
      const grp = new THREE.Group(); grp.position.set(1.12 + k * 0.08, 2.15 + dy, 0.1); grp.rotation.set(0, 0.5, 0.32); g.add(grp);
      put(grp, B(0.14, 0.14, 2.6), sheath, [0, 0, -0.55]);
      put(grp, B(0.16, 0.16, 0.08), M("#d8d8dc", 0.3, 0.7), [0, 0, -1.84]);  // end cap
      put(grp, new THREE.CylinderGeometry(0.17, 0.17, 0.06, 12), guard, [0, 0, 0.78], [Math.PI / 2, 0, 0]);
      put(grp, B(0.12, 0.12, 0.7), hilt, [0, 0, 1.16]);
      for (let w = 0; w < 4; w++) put(grp, B(0.13, 0.13, 0.04), M("#e8e0c8", 0.8), [0, 0, 0.9 + w * 0.17]); // cord wrap
    }
  }
  if (gear.floatRing) { // an inflatable flamingo ring round the hips (below the arms), neck and head rising at the front left
    const f = gear.floatRing, pink = M(f.color, 0.35), hi = M("#ffffff", 0.3);
    const ring = put(g, new THREE.TorusGeometry(1.42, 0.34, 14, 32), pink, [0, 1.62, 0], [Math.PI / 2, 0, 0]); ring.scale.set(1, 0.72, 1);
    const shine = put(g, new THREE.TorusGeometry(1.42, 0.06, 6, 32, Math.PI * 0.7), hi, [0, 1.88, 0], [Math.PI / 2, 0, Math.PI * 0.15]); shine.scale.set(1, 0.72, 1);
    put(g, new THREE.SphereGeometry(0.06, 8, 6), M(darker(f.color, 0.6)), [-1.3, 1.65, -0.6]); // the valve
    // the neck: an S-curve of spheres from the ring's front up to the head
    const neck: [number, number, number][] = [];
    for (let i = 0; i <= 20; i++) { const u = i / 20; neck.push([0.85 + Math.sin(u * Math.PI * 1.1) * 0.25, 1.75 + u * 1.9, 1.05 + Math.sin(u * Math.PI) * 0.25 - u * 0.1]); }
    for (const [i, p] of neck.entries()) put(g, new THREE.SphereGeometry(0.25 - i * 0.004, 12, 10), pink, p);
    const [hx, hy, hz] = neck[neck.length - 1];
    const head = put(g, new THREE.SphereGeometry(0.36, 16, 12), pink, [hx, hy + 0.1, hz + 0.08]); head.scale.set(0.9, 0.95, 1.15);
    const beakBase = M(f.beak ?? "#f2efe8", 0.4), beakTip = M("#1a1416", 0.4);
    put(g, new THREE.ConeGeometry(0.12, 0.34, 10), beakBase, [hx, hy + 0.02, hz + 0.44], [Math.PI / 2 + 0.5, 0, 0]);
    put(g, new THREE.ConeGeometry(0.07, 0.18, 10), beakTip, [hx, hy - 0.1, hz + 0.56], [Math.PI / 2 + 1.0, 0, 0]);
    for (const sx of [-1, 1]) { put(g, new THREE.SphereGeometry(0.075, 10, 8), M("#ffffff", 0.3), [hx + sx * 0.2, hy + 0.18, hz + 0.18]); put(g, new THREE.SphereGeometry(0.04, 8, 6), M("#111111", 0.3), [hx + sx * 0.24, hy + 0.19, hz + 0.22]); }
    for (let k = 0; k < 3; k++) put(g, new THREE.ConeGeometry(0.16, 0.5, 6), pink, [-0.2 + k * 0.2, 1.95, -1.15], [-0.9, 0, (k - 1) * 0.3]); // tail feathers
  }
  if (gear.parrot) { // perched on the left shoulder (x +1.5), facing forward
    const p = gear.parrot, body = M(p.color, 0.6), wing = M(p.wing ?? "#2a6ad8", 0.6), tail = M(p.tail ?? p.wing ?? "#2a6ad8", 0.6);
    const pg = new THREE.Group(); pg.position.set(1.45, 4.0, -0.05); g.add(pg);
    const b = put(pg, new THREE.SphereGeometry(0.34, 14, 12), body, [0, 0.4, 0]); b.scale.set(0.85, 1.15, 0.9);
    put(pg, new THREE.SphereGeometry(0.26, 14, 12), body, [0, 0.86, 0.06]);
    for (const sx of [-1, 1]) { const w = put(pg, new THREE.SphereGeometry(0.24, 10, 8), wing, [sx * 0.26, 0.38, -0.04]); w.scale.set(0.35, 1.25, 0.9); }
    for (const sx of [-1, 1]) put(pg, B(0.06, 0.12, 0.3), M("#f2c83a", 0.6), [sx * 0.29, 0.22, -0.04]); // yellow wing bars
    put(pg, B(0.16, 0.7, 0.08), tail, [0, 0.0, -0.32], [-0.5, 0, 0]);
    put(pg, B(0.1, 0.5, 0.06), M("#f2c83a", 0.6), [0, -0.12, -0.38], [-0.45, 0, 0]);
    const beak = M("#f2eee4", 0.4);
    put(pg, new THREE.ConeGeometry(0.11, 0.26, 8), beak, [0, 0.8, 0.32], [Math.PI / 2 + 0.7, 0, 0]);
    put(pg, B(0.14, 0.12, 0.1), M("#2a2422", 0.5), [0, 0.74, 0.27]);
    for (const sx of [-1, 1]) { put(pg, new THREE.SphereGeometry(0.07, 8, 6), M("#ffffff", 0.3), [sx * 0.15, 0.92, 0.22]); put(pg, new THREE.SphereGeometry(0.035, 6, 4), M("#111111", 0.3), [sx * 0.17, 0.92, 0.27]); }
    for (const sx of [-1, 1]) put(pg, B(0.06, 0.1, 0.16), M("#4a4a4a", 0.6), [sx * 0.1, 0.04, 0.08]); // feet gripping the shoulder
  }
};

/** the coat's tails (skirt slot, lean group) */
export const pirateSkirt = (def: CharacterDef, g: THREE.Group) => {
  const t = def.outfit.torso;
  if (t.kind !== "frockCoat" || t.bare) return; // an open coat on a bare chest is cut short at the waist
  const m = M(t.color, 0.75), tr = M(t.trim, 0.5, 0.3), br = M(t.buttons ?? GOLD, 0.3, 0.7);
  put(g, B(2.1, 1.35, 0.08), m, [0, 1.36, -0.56]);
  for (const sx of [-1, 1]) {
    put(g, B(0.6, 1.35, 0.08), m, [sx * 0.74, 1.36, 0.56]); put(g, B(0.08, 1.35, 1.12), m, [sx * 1.06, 1.36, 0]);
    put(g, B(0.07, 1.35, 0.1), tr, [sx * 0.45, 1.36, 0.58]);                                  // braided front edge
    put(g, B(0.7, 0.24, 0.08), M(darker(t.color, 0.85)), [sx * 1.1, 1.6, 0], [0, Math.PI / 2, 0]); // side pocket flap
    for (const z of [-0.2, 0.2]) put(g, new THREE.SphereGeometry(0.05, 8, 6), br, [sx * 1.15, 1.56, z]);
  }
  put(g, B(2.14, 0.08, 0.1), tr, [0, 0.72, -0.57]); for (const sx of [-1, 1]) { put(g, B(0.62, 0.08, 0.1), tr, [sx * 0.74, 0.72, 0.57]); put(g, B(0.1, 0.08, 1.14), tr, [sx * 1.07, 0.72, 0]); } // hem braid
  put(g, B(0.08, 1.2, 0.1), M(darker(t.color, 0.8)), [0, 1.4, -0.6]);                       // back vent
  for (const sx of [-1, 1]) put(g, new THREE.SphereGeometry(0.06, 8, 6), br, [sx * 0.2, 1.95, -0.62]);
};

/** hats, scarves, patches and goggles (head space) */
export const pirateHead = (def: CharacterDef, g: THREE.Group) => {
  const gear = def.gear ?? {};
  if (gear.tricorn) {
    const h = gear.tricorn, m = M(h.color, 0.85), tr = M(h.trim ?? GOLD, 0.45, 0.4), y0 = 1.0;
    const crown = put(g, new THREE.CylinderGeometry(0.66, 0.72, 0.62, 20), m, [0, y0 + 0.3, 0]); crown.scale.set(1, 1, 1.05);
    put(g, new THREE.CylinderGeometry(1.62, 1.62, 0.07, 3), m, [0, y0, 0.12]);               // flat triangular brim, a corner at the front
    // three upturned walls along the triangle's sides (inradius 0.81), leaning outwards, braid on the top edge
    for (const a of [Math.PI, Math.PI / 3, -Math.PI / 3]) {
      const wall = new THREE.Group(); wall.position.set(Math.sin(a) * 0.8, y0, 0.12 + Math.cos(a) * 0.8); wall.rotation.y = a; g.add(wall);
      const lean = new THREE.Group(); lean.rotation.x = 0.3; wall.add(lean); // tipped outwards
      put(lean, B(2.6, 0.52, 0.08), m, [0, 0.26, 0]);
      put(lean, B(2.6, 0.07, 0.12), tr, [0, 0.52, 0]);
      if (h.skull && a === Math.PI / 3) { const sk = put(lean, new THREE.PlaneGeometry(0.42, 0.42), new THREE.MeshStandardMaterial({ map: skullTex(), transparent: true, roughness: 0.8 }), [0.1, 0.27, 0.05]); sk.castShadow = false; }
    }
    if (h.feather) { // a broad curled plume lying along the left side of the crown
      const f = M(h.feather, 0.95);
      for (let i = 0; i < 5; i++) { const u = i / 4; const o = put(g, new THREE.SphereGeometry(0.3, 12, 10), f, [0.62 + u * 0.12, y0 + 0.7 - u * 0.1, 0.25 - u * 0.5], [0.5 - u * 0.4, 0, -0.35]); o.scale.set(0.22, 0.5, 1.2 - u * 0.4); }
    }
  }
  if (gear.strawHat) { // a wide woven straw brim, a round crown and a ribbon band
    const h = gear.strawHat, y0 = 1.0;
    const weave = new THREE.MeshStandardMaterial({ roughness: 0.95, map: canvasTex(256, 256, (x) => {
      x.fillStyle = h.color; x.fillRect(0, 0, 256, 256);
      for (let y = 0; y < 256; y += 8) for (let u = (y / 8) % 2 ? 0 : 8; u < 256; u += 16) { x.fillStyle = "rgba(90,60,20,0.25)"; x.fillRect(u, y, 8, 8); x.fillStyle = "rgba(255,250,220,0.18)"; x.fillRect(u + 1, y + 1, 6, 2); }
      for (let k = 0; k < 400; k++) { x.fillStyle = "rgba(80,50,10,0.25)"; x.fillRect((k * 53) % 256, (k * 97) % 256, 3, 1); }
    }) });
    put(g, new THREE.CylinderGeometry(1.5, 1.55, 0.08, 36), weave, [0, y0, 0]);
    put(g, new THREE.TorusGeometry(1.53, 0.05, 6, 36), weave, [0, y0 + 0.02, 0], [Math.PI / 2, 0, 0]);            // rolled rim
    put(g, new THREE.CylinderGeometry(0.7, 0.72, 0.42, 26), weave, [0, y0 + 0.24, 0]);
    const top = put(g, new THREE.SphereGeometry(0.7, 26, 10, 0, Math.PI * 2, 0, Math.PI / 2), weave, [0, y0 + 0.44, 0]); top.scale.set(1, 0.45, 1);
    const band = put(g, new THREE.CylinderGeometry(0.735, 0.735, 0.2, 26, 1, true), M(h.band ?? "#c8202a", 0.7), [0, y0 + 0.15, 0]);
    (band.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide;
    // shaggy hair poking out under the brim all round: spiky tufts at the sides and back, a ragged fringe at the front
    const hm = new THREE.MeshStandardMaterial({ color: def.hair.color, roughness: 0.85, flatShading: true });
    for (let k = 0; k < 16; k++) {
      const a = (k / 16) * Math.PI * 2; if (Math.abs(Math.sin(a / 2)) < 0.2) continue; // leave the face clear
      const len = 0.55 + ((k * 37) % 5) * 0.07;
      put(g, new THREE.ConeGeometry(0.22, len, 4), hm, [Math.sin(a) * 0.66, y0 - 0.2, Math.cos(a) * 0.66], [Math.PI - Math.cos(a) * 0.5, 0, Math.sin(a) * 0.5]);
    }
    const cap = put(g, new THREE.CylinderGeometry(0.64, 0.64, 0.2, 24, 1, true), hm, [0, y0 - 0.08, 0]); (cap.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide;
    for (const [x, len] of [[-0.38, 0.42], [-0.13, 0.5], [0.13, 0.4], [0.38, 0.46]] as const) put(g, new THREE.ConeGeometry(0.16, len, 4), hm, [x, y0 - 0.14, 0.61], [Math.PI - 0.25, 0, x * 0.4]); // fringe
  }
  if (gear.bicorne) { // two half-moon flaps standing up, worn side to side, gold edging and a cockade on the left
    const h = gear.bicorne, m = M(h.color, 0.8), tr = M(h.trim ?? GOLD, 0.45, 0.4), y0 = 1.0;
    put(g, new THREE.CylinderGeometry(0.64, 0.7, 0.4, 20), m, [0, y0 + 0.2, 0]);
    for (const sz of [-1, 1]) {
      const flap = new THREE.Group(); flap.position.set(0, y0 - 0.02, sz * 0.24); flap.rotation.x = sz * -0.16; g.add(flap);
      put(flap, new THREE.CylinderGeometry(1.45, 1.45, 0.08, 28, 1, false, -Math.PI / 2, Math.PI), m, [0, 0, 0], [-Math.PI / 2, 0, 0]).scale.set(1, 1, 0.62);
      const edge = put(flap, new THREE.TorusGeometry(1.45, 0.045, 6, 28, Math.PI), tr, [0, 0, sz * 0.05]); edge.scale.set(1, 0.62, 1);
    }
    put(g, new THREE.CylinderGeometry(0.2, 0.2, 0.05, 14), M(h.cockade ?? "#1a1a22", 0.6), [0.62, y0 + 0.5, 0.32], [Math.PI / 2 - 0.16, 0, 0]);
    put(g, new THREE.CylinderGeometry(0.09, 0.09, 0.06, 10), tr, [0.62, y0 + 0.5, 0.34], [Math.PI / 2 - 0.16, 0, 0]);
    put(g, B(0.06, 0.62, 0.04), tr, [0.62, y0 + 0.45, 0.31], [-0.16, 0, 0]); // loop down from the cockade
  }
  if (gear.bandana) {
    const b = gear.bandana;
    const mat = b.dots
      ? new THREE.MeshStandardMaterial({ roughness: 0.9, map: canvasTex(256, 128, (x) => { x.fillStyle = b.color; x.fillRect(0, 0, 256, 128); x.fillStyle = b.dots!; for (let y = 8; y < 128; y += 22) for (let u = (y / 22) % 2 ? 11 : 0; u < 256; u += 22) { x.beginPath(); x.arc(u, y, 4, 0, Math.PI * 2); x.fill(); } }) })
      : M(b.color, 0.9);
    const cap = put(g, new THREE.SphereGeometry(0.66, 22, 12, 0, Math.PI * 2, 0, Math.PI * 0.5), mat, [0, 0.98, 0]); cap.scale.set(1, 0.55, 1.04);
    put(g, new THREE.CylinderGeometry(0.665, 0.665, 0.22, 24, 1, true), mat, [0, 1.0, 0]).scale.set(1, 1, 1.04);
    put(g, new THREE.SphereGeometry(0.14, 10, 8), mat, [0, 0.98, -0.7]);                       // knot at the back
    put(g, B(0.2, 0.55, 0.06), mat, [-0.1, 0.68, -0.72], [0.15, 0, 0.25]); put(g, B(0.18, 0.45, 0.06), mat, [0.12, 0.72, -0.71], [0.1, 0, -0.3]);
  }
  if (gear.eyepatch) {
    const m = M(gear.eyepatch, 0.7);
    put(g, B(0.34, 0.28, 0.06), m, [0.2, 0.68, 0.6]);
    const strap = put(g, new THREE.CylinderGeometry(0.615, 0.615, 0.05, 28, 1, true), m, [0, 0.82, 0], [0, 0, 0.32]);
    (strap.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide;
  }
  if (gear.swimGoggles) {
    const s = gear.swimGoggles, strap = M(s.color, 0.5);
    const band = put(g, new THREE.CylinderGeometry(0.615, 0.615, 0.1, 28, 1, true), strap, [0, 0.69, 0]); (band.material as THREE.MeshStandardMaterial).side = THREE.DoubleSide;
    const lens = new THREE.MeshStandardMaterial({ color: s.lens ?? "#8ad8f2", roughness: 0.05, metalness: 0.1, transparent: true, opacity: 0.32 });
    for (const sx of [-1, 1]) {
      const rim = put(g, new THREE.TorusGeometry(0.17, 0.045, 8, 20), strap, [sx * 0.21, 0.68, 0.64]); rim.scale.set(1, 0.85, 1);
      put(g, new THREE.CylinderGeometry(0.17, 0.17, 0.02, 20), lens, [sx * 0.21, 0.68, 0.66], [Math.PI / 2, 0, 0]).scale.set(1, 1, 0.85);
    }
    put(g, B(0.1, 0.04, 0.04), strap, [0, 0.7, 0.64]);
  }
};

/** a fur band round the hem of shorts (leg space: leg box y -2..0) */
export const pirateLeg = (def: CharacterDef, g: THREE.Group) => {
  const legs = def.outfit.legs; if (!legs.fur) return;
  const len = legs.length ?? 0.42, y = -2 * len, m = new THREE.MeshStandardMaterial({ color: legs.fur, roughness: 1, flatShading: true });
  put(g, B(1.14, 0.26, 1.14), m, [0, y, 0]);
  for (let k = 0; k < 10; k++) { const a = (k / 10) * Math.PI * 2; put(g, new THREE.IcosahedronGeometry(0.13, 0), m, [Math.sin(a) * 0.56, y - 0.12, Math.cos(a) * 0.56]); }
};

/** cuffs, hook and epaulettes (arm space) */
export const pirateArm = (def: CharacterDef, side: "L" | "R", g: THREE.Group) => {
  const t = def.outfit.torso, gear = def.gear ?? {}, sx = side === "L" ? 1 : -1;
  if (t.kind === "frockCoat") { // a big turned-back cuff with three buttons on the outside
    const c = M(t.cuffs ?? darker(t.color, 0.7), 0.7), br = M(t.buttons ?? GOLD, 0.3, 0.7);
    put(g, B(1.16, 0.55, 1.16), c, [0, -0.62, 0]);
    put(g, B(1.18, 0.06, 1.18), M(t.trim, 0.5, 0.3), [0, -0.33, 0]);
    for (const k of [-1, 0, 1]) put(g, new THREE.SphereGeometry(0.05, 8, 6), br, [sx * 0.59, -0.62, k * 0.25]);
    const lace = M("#f4f0e6", 0.9); put(g, B(1.02, 0.14, 1.02), lace, [0, -0.93, 0]);    // lace at the wrist
  }
  if (gear.hook && side === "L") { // the hand end becomes a leather cuff and an iron hook
    put(g, B(1.04, 0.42, 1.04), M("#5a3a22", 0.8), [0, -0.82, 0]);
    put(g, new THREE.CylinderGeometry(0.1, 0.1, 0.3, 10), M("#6a6a70", 0.3, 0.8), [0, -1.15, 0]);
    put(g, new THREE.TorusGeometry(0.22, 0.06, 8, 16, Math.PI * 1.3), M("#7a7a80", 0.25, 0.85), [0, -1.5, 0.1], [0, Math.PI / 2, Math.PI * 0.85]);
  }
  if (gear.epaulettes) { // a board on top of the shoulder, its fringe hanging over the outer side
    const m = M(gear.epaulettes, 0.35, 0.6);
    put(g, B(0.96, 0.1, 0.96), m, [0, 1.04, 0]);
    put(g, B(0.2, 0.12, 0.96), m, [sx * 0.42, 0.98, 0]);
    for (let k = 0; k < 7; k++) put(g, new THREE.CylinderGeometry(0.035, 0.035, 0.42, 6), m, [sx * 0.55, 0.78, -0.42 + k * 0.14]);
  }
};
