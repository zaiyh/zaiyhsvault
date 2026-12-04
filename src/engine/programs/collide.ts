// The clipping check (added 2026-12-04 after zaiyh's review of "bikes": cars through cars, bikes through play areas,
// things in the middle of a walkway). It builds every shot with the real engine, steps through its frames and tests
// the actual meshes against each other with oriented boxes:
//   - every actor (people, dogs, standing shadows, riders and their bikes) against every other actor,
//   - actors, crowd members and objects (cars, bikes, food) against the set (houses, lamp posts, bus stop, fences...),
//   - objects against each other and against actors.
// Flat cast shadows, ground-level meshes (paving, puddles, kerbs under 0.4 studs), glows and the Dark are skipped.
// Results are printed to the browser console as lines starting with "COLLIDE " (scripts/collide_check.ts reads them).
// props: { shots: <shots file>, only?: [shot ids], every?: frames between samples (default 4), allow?: { shotId: [[a, b]] } }
import * as THREE from "three";
import { OBB } from "three/examples/jsm/math/OBB.js";
import cast from "../../../data/cast.json";
import { castFile } from "../../schema/cast";
import { shotsFile } from "../../schema/shots";
import { programs } from "../Engine";
import { buildShot } from "./reel";

type Body = { owner: string; obb: OBB; box: THREE.Box3 };
const SHRINK = 0.06;               // each box loses this much per side: touching surfaces and a sole on the paving are fine

const tmpBox = new THREE.Box3(), tmpM = new THREE.Matrix4(), tmpI = new THREE.Matrix4();
/** oriented boxes of every solid mesh under `root` (InstancedMesh: one per instance) */
const collect = (root: THREE.Object3D, owner: (m: THREE.Object3D, inst: number) => string | null, out: Body[], ground = true) => {
  root.updateMatrixWorld(true);
  root.traverse((o) => {
    const m = o as THREE.Mesh;
    if (!m.isMesh || !m.visible) return;
    let vis = true; for (let p: THREE.Object3D | null = m; p; p = p.parent) if (!p.visible) { vis = false; break; }
    if (!vis) return;
    const mats = Array.isArray(m.material) ? m.material : [m.material];
    // glows, halos, light cones and fog cards are not solid
    if (mats.every((x: any) => x.transparent && (x.opacity < 0.6 || x.depthWrite === false || x.blending === THREE.AdditiveBlending))) return;
    if (!m.geometry.boundingBox) m.geometry.computeBoundingBox();
    const gb = m.geometry.boundingBox!;
    const add = (world: THREE.Matrix4, inst: number) => {
      const who = owner(m, inst);
      if (!who) return;
      if (gb.isEmpty() || !Number.isFinite(gb.min.x)) return;          // empty geometry (a hidden placeholder)
      const box = tmpBox.copy(gb).applyMatrix4(world).clone();
      const size = box.getSize(new THREE.Vector3());
      if (ground && box.max.y < 0.4) return;                       // paving, kerbs, puddles, rugs
      if (size.x > 200 || size.z > 200) return;                    // the ground plane, the sky dome
      const obb = new OBB().fromBox3(gb);
      // shrink each side a little (thin parts proportionally, so a thin rail or panel still counts)
      const h = obb.halfSize;
      h.set(h.x - Math.min(SHRINK, h.x * 0.3), h.y - Math.min(SHRINK, h.y * 0.3), h.z - Math.min(SHRINK, h.z * 0.3));
      obb.applyMatrix4(world);
      const sh = new THREE.Vector3(Math.min(SHRINK, size.x * 0.3), Math.min(SHRINK, size.y * 0.3), Math.min(SHRINK, size.z * 0.3));
      box.min.add(sh); box.max.sub(sh);
      out.push({ owner: who, obb, box });
    };
    const im = m as unknown as THREE.InstancedMesh;
    if (im.isInstancedMesh) for (let i = 0; i < im.count; i++) { im.getMatrixAt(i, tmpI); add(tmpM.multiplyMatrices(m.matrixWorld, tmpI).clone(), i); }
    else add(m.matrixWorld, -1);
  });
};

/** the set's solid parts are built once per shot; a coarse grid makes the lookups cheap */
const grid = (bodies: Body[], cell = 8) => {
  const g = new Map<string, Body[]>();
  for (const b of bodies) {
    for (let x = Math.floor(b.box.min.x / cell); x <= Math.floor(b.box.max.x / cell); x++)
      for (let z = Math.floor(b.box.min.z / cell); z <= Math.floor(b.box.max.z / cell); z++) {
        const k = x + "," + z; let l = g.get(k); if (!l) g.set(k, (l = [])); l.push(b);
      }
  }
  return (b: Body) => {
    const seen = new Set<Body>();
    for (let x = Math.floor(b.box.min.x / cell); x <= Math.floor(b.box.max.x / cell); x++)
      for (let z = Math.floor(b.box.min.z / cell); z <= Math.floor(b.box.max.z / cell); z++) for (const s of g.get(x + "," + z) ?? []) seen.add(s);
    return seen;
  };
};

const hit = (a: Body, b: Body) => a.box.intersectsBox(b.box) && a.obb.intersectsOBB(b.obb);
/** standing (or parked) on top of it: a top surface just above the bottom of the thing on it is a floor, not a clash */
const onTop = (m: Body, s: Body) => s.box.max.y - m.box.min.y < 0.25 && m.box.max.y > s.box.max.y;
const where = (b: Body) => { const c = b.box.getCenter(new THREE.Vector3()), s = b.box.getSize(new THREE.Vector3()); return `at (${c.x.toFixed(1)}, ${c.y.toFixed(1)}, ${c.z.toFixed(1)}) size ${s.x.toFixed(1)}x${s.y.toFixed(1)}x${s.z.toFixed(1)}`; };

programs.add("collide", (e, props) => {
  const file = shotsFile.parse(props.shots);
  const CAST = castFile.parse(file.cast ?? cast);
  const only = props.only as string[] | undefined, every = (props.every as number) ?? 4;
  const allow = (props.allow ?? {}) as Record<string, string[][]>;
  let start = 0;
  file.shots.forEach((spec, index) => {
    const s0 = start; start += spec.frames;
    if (only && !only.includes(spec.id)) return;
    const t0 = performance.now();
    const b = buildShot(e, spec, s0, index, CAST);
    const P = b.parts;
    const ok = (x: string, y: string) => (allow[spec.id] ?? []).concat(allow["*"] ?? []).some(([p, q]) => (x.includes(p) && y.includes(q)) || (x.includes(q) && y.includes(p)));
    const label = (i: number) => `${spec.actors[i].character}#${i}${spec.actors[i].silhouette ? "(shadow)" : ""}`;
    // the set and the static effects (lamp posts, prop blocks), once
    const statics: Body[] = [];
    for (const r of P.setRoots) collect(r, () => "set", statics);
    P.fx.forEach((f, k) => { if (f.type === "streetLamps" || f.type === "props" || f.type === "mirrors") collect(f.object, () => `${f.type}`, statics); });
    const near = grid(statics);
    const problems = new Map<string, { pair: string; frames: number[]; detail: string }>();
    const note = (x: Body, y: Body, f: number) => {
      if (ok(x.owner, y.owner)) return;
      const pair = [x.owner, y.owner].sort().join(" <> ");
      let p = problems.get(pair);
      if (!p) problems.set(pair, (p = { pair, frames: [], detail: `${x.owner} ${where(x)} / ${y.owner} ${where(y)}` }));
      if (p.frames[p.frames.length - 1] !== f) p.frames.push(f);
    };
    const frames: number[] = [];
    for (let f = 0; f < spec.frames; f += every) frames.push(f);
    if (frames[frames.length - 1] !== spec.frames - 1) frames.push(spec.frames - 1);
    for (const f of frames) {
      b.update(f);
      const movers: Body[] = [];
      P.actors.forEach((x, i) => {
        if (x.a.silhouette?.flat) return;                            // a cast shadow lies on the ground; it may cross anything
        if (x.a.mirrorOnly) return;                                   // a reflection exists only inside the glass
        for (const r of [x.root, ...x.extra]) collect(r, () => label(i), movers, false);
      });
      P.fx.forEach((fx) => {
        if (fx.type !== "objects") return;
        fx.object.children.forEach((item, k) => collect(item, () => `${(item.children[0]?.userData.kind as string) ?? "object"}@${k}`, movers));
      });
      P.crowds.forEach((c, k) => collect(c, (_m, inst) => `crowd${k}`, movers));
      for (const m of movers) {
        for (const s of near(m)) if (!onTop(m, s) && hit(m, s)) note(m, s, f);
      }
      for (let i = 0; i < movers.length; i++) for (let j = i + 1; j < movers.length; j++) {
        const x = movers[i], y = movers[j];
        if (x.owner === y.owner) continue;
        if (x.owner.startsWith("crowd") && y.owner.startsWith("crowd")) continue;   // crowd.ts keeps its own members apart
        if (!onTop(x, y) && !onTop(y, x) && hit(x, y)) note(x, y, f);
      }
    }
    e.release(b.stage);
    const list = [...problems.values()];
    console.warn("COLLIDE " + JSON.stringify({ shot: spec.id, index, frames: spec.frames, ms: Math.round(performance.now() - t0), problems: list }));
  });
  console.warn("COLLIDE " + JSON.stringify({ done: true }));
  return () => {};
});
