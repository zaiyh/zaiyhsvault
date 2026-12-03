// Lanterns for the "lanterns" story world: every person carries one, and its flame colour picks their job.
// One builder serves the hand-held lantern (actor prop), the lantern on the gate tower hook and loose lanterns on
// stalls. The lantern stands on y = 0 (its base) and is about 1.5 studs tall with the bail; the bail top is the hang
// point at y = HANG. A smoke lantern has no flame: dark smoky glass, and the caller adds a "smoke" effect at its vent.
import * as THREE from "three";
import { vfx, type Vfx } from "../vfx";

export type LanternKind = "red" | "blue" | "gold" | "smoke" | "none";
/** flame colours: core, body, tip, and the colour of the light it throws */
export const FLAME_COLORS: Record<string, { core: string; mid: string; tip: string; light: string; glass: string }> = {
  red: { core: "#ffe6c8", mid: "#ff5a36", tip: "#b8201a", light: "#ff6a40", glass: "#ffb090" },
  blue: { core: "#e8f6ff", mid: "#3c9cff", tip: "#1c3ac8", light: "#5aa8ff", glass: "#a8d4ff" },
  gold: { core: "#fffbd8", mid: "#ffc42e", tip: "#e0820e", light: "#ffc050", glass: "#ffe2a0" },
};
export const HANG = 1.5;   // height of the bail top above the base
export const VENT = 1.2;   // height of the vent in the cap, where smoke leaves

const iron = () => new THREE.MeshStandardMaterial({ color: "#2a2624", roughness: 0.55, metalness: 0.6 });

/** builds one lantern; `light` is the point-light intensity of a flame (0 = none: use for far or many lanterns) */
export const buildLantern = (kind: LanternKind, seed: number, o: { light?: number; scale?: number } = {}) => {
  const g = new THREE.Group(), m = iron(), W = 0.8, H = 1.0;
  const add = (geo: THREE.BufferGeometry, x: number, y: number, z: number, mat: THREE.Material = m) => {
    const mesh = new THREE.Mesh(geo, mat); mesh.position.set(x, y, z); mesh.castShadow = true; g.add(mesh); return mesh;
  };
  add(new THREE.BoxGeometry(W + 0.12, 0.12, W + 0.12), 0, 0.06, 0);                       // base plate
  for (const [x, z] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) add(new THREE.BoxGeometry(0.08, H, 0.08), (x * W) / 2, 0.12 + H / 2, (z * W) / 2); // corner posts
  add(new THREE.BoxGeometry(W + 0.12, 0.08, W + 0.12), 0, 0.12 + H, 0);                    // top rim
  const cap = add(new THREE.ConeGeometry((W + 0.1) * 0.72, 0.36, 4), 0, 0.12 + H + 0.22, 0);   // pyramid cap
  cap.rotation.y = Math.PI / 4;
  add(new THREE.CylinderGeometry(0.07, 0.07, 0.1, 8), 0, VENT, 0);                         // vent
  const bail = add(new THREE.TorusGeometry(0.16, 0.035, 6, 16), 0, HANG - 0.12, 0);         // ring to hold it by
  bail.castShadow = false;

  const c = FLAME_COLORS[kind];
  const smoke = kind === "smoke";
  const glass = new THREE.MeshStandardMaterial({
    color: c ? c.glass : smoke ? "#8a8a90" : "#c8d0d8", roughness: 0.2, metalness: 0, transparent: true,
    opacity: smoke ? 0.72 : 0.32, depthWrite: false, emissive: c ? new THREE.Color(c.glass) : new THREE.Color(0), emissiveIntensity: c ? 0.35 : 0,
  });
  add(new THREE.BoxGeometry(W - 0.02, H - 0.02, W - 0.02), 0, 0.12 + H / 2, 0, glass).castShadow = false;
  const fx: Vfx[] = [];
  if (c) {
    const f = vfx.get("flame")({ pos: [0, 0.18, 0], size: 0.42, gain: 1.4, colors: kind, light: o.light ?? 0, reach: 9, halo: 0.08 }, seed);
    g.add(f.object);
    fx.push(f);
  }
  if (smoke) {
    // grey smoke swirling inside the glass: two slow sprites, so the lantern reads as "full of smoke" in a close-up
    const inner = vfx.get("steam")({ pos: [0, 0.25, 0], count: 4, spread: 0.3, rise: 0.6, size: 0.9, period: 70, opacity: 0.55, color: "#bdbdc2" }, seed);
    g.add(inner.object);
    fx.push(inner);
  }
  g.scale.setScalar(o.scale ?? 1);
  return { object: g, fx, kind };
};

/** smoke leaving a smoke lantern's vent; `amount` 0..1 or keys (see the "smoke" effect) */
export const lanternSmoke = (amount: unknown, seed: number, extra: Record<string, unknown> = {}) =>
  vfx.get("smoke")({ amount: amount ?? 0.35, ...extra }, seed) as Vfx & { setOrigin: (fn: (f: number, out: THREE.Vector3) => THREE.Vector3) => void };

// A lantern standing or hanging somewhere in the set (on a stall, on the gate tower hook).
//   { type: "lantern", kind: "red" | "blue" | "gold" | "smoke" | "none", pos: [x, y, z] (base), hang: true = pos is the
//     bail top, light: point-light intensity, scale, smoke: amount for a smoke lantern }
vfx.add("lantern", (p, seed) => {
  const kind = (p.kind ?? "gold") as LanternKind, sc = p.scale ?? 1;
  const l = buildLantern(kind, seed, { light: p.light ?? 3, scale: sc });
  const at = (p.pos ?? [0, 0, 0]) as [number, number, number];
  l.object.position.set(at[0], at[1] - (p.hang ? HANG * sc : 0), at[2]);
  const holder = new THREE.Group();
  holder.add(l.object);
  const fx = [...l.fx];
  if (kind === "smoke") {
    const s = lanternSmoke(p.smoke, seed + 3, { pos: [at[0], l.object.position.y + VENT * sc, at[2]], size: 1.6 * sc, ...(p.smokeParams ?? {}) });
    holder.add(s.object);
    fx.push(s);
  }
  return { object: holder, update: (f, cam) => { for (const v of fx) v.update(f, cam); } };
});
