// Flowing hairstyles (2026-12-08). zaiyh: hair should be "more realistic, less blocky, more flowy"; the first styles copy
// licensed marketplace hair zaiyh picked (IMG_6213), and every older style was rebuilt the same way under its old name.
//   from the marketplace: fluffyBoy, animeMessy, wolfLong, summerWaves, wavyBangs, wispyBun, curlyPigtails,
//     y2kCap (messy layered hair under a baseball cap), catEarHat (fluffy hair under a beanie with cat ears)
//   rebuilt: every other style in HAIR_STYLES except bald and the plain hats (beanie, rainHat, cap, capBack, bentBrimHat stay
//     in hair.ts; the hair under them is flowing too, see hairUnderHat)
// `tips` (optional) is a second colour the locks fade into; `hat` (optional) colours y2kCap's cap and catEarHat's beanie.
import { blenderHairMesh, hasBlenderHair } from "./blenderHair";
import * as THREE from "three";
import { A_SIDE, FlowHair, jit, onHead, spread, surf, type LockSpec } from "./flowHair";

const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
/** the cap reaches the brows at the front, past the ears at the sides and to the nape at the back */
const shortEdge = (deg: number) => A_SIDE + 0.04 + 0.16 * Math.min(1, Math.abs(deg) / 75);
const longEdge = (deg: number) => A_SIDE + 0.04 + 0.22 * Math.min(1, Math.abs(deg) / 70);
/** a faded cut: close to the head, down to the ears and nape */
const fadeEdge = (deg: number) => A_SIDE + 0.02 + 0.36 * Math.min(1, Math.abs(deg) / 75);

type Top = { stiff?: number; spiky?: number; fringeSweep?: number; chaos?: number; len?: number; fringe?: boolean; fringeLen?: number; crown?: boolean };
/** the fluffy layered short cut (fluffyBoy and friends): under-layer, middle layer, crown volume, fringe, sideburns */
const fluffyTop = (h: FlowHair, o: Top = {}) => {
  // zaiyh (2026-12-08): the boys' hair should lie down: low lift, stronger gravity, layers close to the head, small flicks
  const stiff = o.stiff ?? 0.2, spiky = o.spiky ?? 0.2, chaos = o.chaos ?? 1, L = o.len ?? 1, fs = o.fringeSweep ?? 18;
  const w = 0.36 - spiky * 0.08, th = 0.45 - spiky * 0.1;
  spread(h, 20, 55, 305, (deg, i) => ({ deg, a: A_SIDE - 0.24 + jit(i, 1) * 0.08, len: (0.58 + jit(i, 2) * 0.1) * L, w: w + 0.04, thick: th,
    sweep: jit(i, 3) * 16 * chaos, lift: 0, grav: 1.8 - stiff * 0.3, flick: 0.02 + spiky * 0.04, out: 0.025, shade: 0.95 }));
  spread(h, 18, 35, 325, (deg, i) => ({ deg, a: 0.3 + jit(i, 4) * 0.12, len: (0.7 + jit(i, 5) * 0.1) * L, w: w + 0.02, thick: th,
    sweep: jit(i, 6) * 22 * chaos, lift: 0.02 + stiff * 0.06, grav: 1.8 - stiff * 0.4, flick: 0.02 + spiky * 0.05, out: 0.045 }));
  if (o.crown !== false) spread(h, 12, 0, 330, (deg, i) => ({ deg, a: 0.05 + jit(i, 7) * 0.06, len: (0.55 + jit(i, 8) * 0.1 + spiky * 0.06) * Math.min(1, L), w, thick: th,
    sweep: jit(i, 9) * 30 * chaos, lift: 0.06 + stiff * 0.18, grav: 1.8 - stiff * 0.5, flick: 0.02, out: 0.065 }));
  if (o.fringe !== false) spread(h, 9, -52, 52, (deg, i) => ({ deg, a: 0.2 + jit(i, 10) * 0.06, len: (o.fringeLen ?? 0.72) + jit(i, 11) * 0.08, w: w - 0.03, thick: th - 0.05,
    sweep: fs + deg * 0.25 + jit(i, 12) * 10 * chaos, lift: 0.04 + stiff * 0.08, grav: 1.6 - stiff * 0.3, flick: -0.02, out: 0.075 }));
  for (const sx of [-1, 1]) spread(h, 3, sx * 60, sx * 82, (deg, i) => ({ deg, a: A_SIDE - 0.06, len: (0.42 + jit(i, 13) * 0.06) * Math.min(1, L),
    w: 0.24, thick: th, sweep: -sx * 8, lift: 0, grav: 1.8, out: 0.03 }));
};

/** long locks all round: back, sides and (optionally) in front of the shoulders.
 *  zaiyh (2026-12-08): "too fluffed up, needs a trim": the layers hang close to the head, ends are even and neat */
const longFall = (h: FlowHair, len: number, wave: number, o: { front?: boolean; layered?: boolean; curl?: number } = {}) => {
  const wv = (i: number) => (o.curl ? { curl: o.curl, waves: 4 + (i % 3), phase: i * 1.3 } : { wave, waves: 1.6 });
  spread(h, 22, 92, 268, (deg, i) => ({ deg, a: A_SIDE - 0.34 + jit(i, 20) * 0.12, len: len + jit(i, 21) * 0.1 - (o.layered ? (i % 3) * 0.15 : 0),
    w: 0.42, thick: 0.34, sweep: jit(i, 22) * 6, lift: 0, grav: 1.9, ...wv(i), flick: o.layered ? 0.03 : 0, out: 0.014 + (i % 2) * 0.012,
    shade: i % 2 ? 1 : 0.93 }));
  for (const sx of [-1, 1]) {
    spread(h, 6, sx * 58, sx * 100, (deg, i) => ({ deg, a: A_SIDE - 0.34 + jit(i, 23) * 0.08, len: len * 0.94 + jit(i, 24) * 0.08,
      w: 0.38, thick: 0.34, sweep: jit(i, 25) * 5, lift: 0, grav: 1.9, ...wv(i + 3), out: 0.02 }));
    if (o.front) spread(h, 3, sx * 42, sx * 56, (deg, i) => ({ deg, a: A_SIDE - 0.24, len: len * 0.85 + jit(i, 26) * 0.06,
      w: 0.3, thick: 0.36, sweep: -sx * 4, lift: 0, grav: 1.9, ...wv(i + 7), out: 0.026 }));
  }
};
/** (zaiyh, 2026-12-08: long girl hair had too much volume; outs halved so it lies close to the head) */
/** the top of long hair: locks from a middle part (or swept to one side with `side`) lying smooth down each side */
const partTop = (h: FlowHair, o: { side?: number; len?: number; wave?: number } = {}) => {
  for (const sx of [-1, 1]) spread(h, 8, sx * 8, sx * 170, (deg, i) => ({ deg, a: 0.1 + jit(i, 40) * 0.05, len: (o.len ?? 0.9) + jit(i, 41) * 0.08,
    w: 0.4, thick: 0.34, sweep: o.side !== undefined ? o.side * 40 * sx : sx * 30, lift: 0, grav: 1.8, wave: o.wave ?? 0, out: 0.022 }));
};
/** full bangs to the brows */
const bangs = (h: FlowHair, w = 0.28, len = 0.62, n = 9, spreadDeg = 48, sweep = 0) =>
  spread(h, n, -spreadDeg, spreadDeg, (deg, i) => ({ deg, a: 0.22 + jit(i, 43) * 0.05, len: len + jit(i, 44) * 0.1, w, thick: 0.38,
    sweep: sweep + deg * 0.2 + jit(i, 45) * 8, lift: 0.08, grav: 1.4, out: 0.07 }));
/** curtain bangs parting at the middle */
const curtainBangs = (h: FlowHair, len = 0.95) => {
  for (const sx of [-1, 1]) spread(h, 3, sx * 8, sx * 40, (deg, i) => ({ deg, a: 0.25, len: len + jit(i, 46) * 0.1, w: 0.26, thick: 0.4,
    sweep: sx * 55, lift: 0.08, grav: 1.4, wave: 0.03, out: 0.07 }));
};
/** locks combed from the hairline (or a range of the scalp) to a point: a ponytail's or bun's gather. Each lock follows the
 *  scalp (points along the way are pushed out to it), so the hair reads as pulled tight over the head */
const gather = (h: FlowHair, to: THREE.Vector3, n: number, from = 0, upto = 360, o: { a?: (deg: number) => number; w?: number; spreadTie?: number; out?: number } = {}) =>
  spread(h, n, from, upto, (deg, i) => {
    const a0 = o.a ? o.a(deg) : shortEdge(deg) - 0.12, p = surf(deg, a0, 0.02).p, st = o.spreadTie ?? 0.08;
    const end = to.clone().add(V(jit(i, 50) * st, jit(i, 49) * st * 0.6, jit(i, 51) * st)), pts = [p];
    for (let k = 1; k < 6; k++) pts.push(onHead(p.clone().lerp(end, k / 6), (o.out ?? 0.045) * (1 + (i % 2) * 0.3)));
    pts.push(end);
    h.path({ pts, w: o.w ?? 0.34, thick: 0.32, shade: i % 2 ? 1 : 0.92, blunt: true });
    return null;
  });
/** a round bun of curled locks wound round a centre */
const bunAt = (h: FlowHair, c: THREE.Vector3, r = 0.3, n = 9) => {
  n = Math.round(n * h.density);
  for (let i = 0; i < n; i++) {
    const a0 = (i / n) * Math.PI * 2, pts: THREE.Vector3[] = [];
    for (let k = 0; k <= 6; k++) {
      const a = a0 + k * 0.75, rr = r - k * 0.012, y = ((k - 3) * 0.05 + jit(i, 52) * 0.06) * (r / 0.3);
      pts.push(c.clone().add(V(Math.cos(a) * rr, y + Math.sin(a * 0.5) * 0.08 * (r / 0.3), Math.sin(a) * rr)));
    }
    h.path({ pts, w: 0.3 * (r / 0.3), thick: 0.6 });
  }
};
/** a hanging tail from a tie: several locks through the given control points (offset per lock) */
const tailFrom = (h: FlowHair, pts: THREE.Vector3[], n: number, o: { w?: number; spread?: number; wave?: number; curl?: number; waves?: number } = {}) => {
  n = Math.round(n * h.density);
  for (let k = 0; k < n; k++) {
    const off = V(jit(k, 65) * (o.spread ?? 0.16), 0, jit(k, 66) * (o.spread ?? 0.16));
    h.path({ pts: pts.map((p, j) => p.clone().addScaledVector(off, j === 0 ? 0.25 : 1).add(V(0, j === pts.length - 1 ? jit(k, 67) * 0.3 : 0, 0))),
      w: o.w ?? 0.3, thick: o.curl ? 0.6 : 0.42, wave: o.wave, waves: o.waves ?? 1.6, curl: o.curl, phase: k * 0.9, shade: k % 2 ? 1 : 0.9 });
  }
};
const tie = (h: FlowHair, at: THREE.Vector3, axis: THREE.Vector3, r = 0.11, color = "#f2efe8") =>
  h.path({ pts: [at.clone().addScaledVector(axis, -0.05), at.clone().addScaledVector(axis, 0.05)], w: r * 2, thick: 1, blunt: true, color });
/** a strand of hair framing each side of the face, from the temple to the chin or below */
const frame = (h: FlowHair, len = 1.0, w = 0.16, deg = 52) => {
  for (const sx of [-1, 1]) h.lock({ deg: sx * deg, a: A_SIDE - 0.04, len, w, thick: 0.4, sweep: -sx * 4, lift: 0, grav: 2.2, wave: 0.04, waves: 2, out: 0.06 });
};
const rOf = (y: number) => (y <= 0.92 ? 0.6 : y >= 1.2 ? 0.32 : y <= 1.06 ? 0.6 - ((y - 0.92) / 0.14) * 0.03 : y <= 1.16 ? 0.57 - ((y - 1.06) / 0.1) * 0.09 : 0.48 - ((y - 1.16) / 0.04) * 0.16);
/** a path over the head in the plane x = x0, from the front hairline over the top to the nape (cornrows) */
const meridian = (x0: number, yFront: number, yBack: number, out = 0.04, n = 10) => {
  const pts: THREE.Vector3[] = [];
  const zAt = (y: number) => { const r = rOf(y) + out; return Math.sqrt(Math.max(0.0001, r * r - x0 * x0)); };
  for (let k = 0; k <= n; k++) { const y = yFront + (1.2 - yFront) * (k / n); if (rOf(y) > Math.abs(x0) + 0.02) pts.push(V(x0, y, zAt(y))); }
  pts.push(V(x0, 1.2 + out, 0));
  for (let k = n; k >= 0; k--) { const y = yBack + (1.2 - yBack) * (k / n); if (rOf(y) > Math.abs(x0) + 0.02) pts.push(V(x0, y, -zAt(y))); }
  return pts.filter((p, i) => i === 0 || p.distanceTo(pts[i - 1]) > 0.04);
};
/** tight coils over an ellipsoid (afros, puffs; zaiyh 2026-12-08: "the afro is more detailed"): hundreds of small spiral
 *  curls standing out from a bumpy base, each a slightly different shade; `keep(p)` drops coils (over the face) */
const coils = (h: FlowHair, c: THREE.Vector3, r: THREE.Vector3, n: number, keep: (p: THREE.Vector3) => boolean = () => true, warp?: (q: THREE.Vector3, n: THREE.Vector3) => void) => {
  n = Math.round(n * (h.detail < 1 ? 0.3 : 1));
  const ga = Math.PI * (3 - Math.sqrt(5));
  for (let i = 0; i < n; i++) {
    const y = 1 - (2 * (i + 0.5)) / n, rr = Math.sqrt(1 - y * y), th = i * ga;
    const u = V(Math.cos(th) * rr, y, Math.sin(th) * rr), p = c.clone().add(V(u.x * r.x, u.y * r.y, u.z * r.z));
    warp?.(p, u);
    if (!keep(p)) continue;
    const nrm = V(u.x / r.x, u.y / r.y, u.z / r.z).normalize(), side = V(-nrm.z, 0, nrm.x).normalize();
    const L = 0.1 + (jit(i, 140) + 0.5) * 0.07, tilt = side.multiplyScalar(jit(i, 141) * 0.05);
    h.path({ pts: [p.clone().addScaledVector(nrm, -0.04), p.clone().addScaledVector(nrm, L * 0.5).add(tilt), p.clone().addScaledVector(nrm, L).addScaledVector(tilt, 1.6)],
      w: 0.045 + (jit(i, 142) + 0.5) * 0.02, thick: 1, curl: 0.024, waves: 3, phase: i * 2.3, keepWidth: true, shade: 0.88 + (jit(i, 143) + 0.5) * 0.3 });
  }
};
/** a baseball cap sitting on flowing hair (y2kCap) */
const baseballCap = (h: FlowHair, color: string) => {
  const dark = "#" + new THREE.Color(color).multiplyScalar(0.8).getHexString();
  h.solid(new THREE.SphereGeometry(0.7, 32, 12, 0, Math.PI * 2, 0, Math.PI / 2), color, [0, 0.9, 0], [-0.06, 0, 0], [1, 0.74, 1.02], 0.7);
  h.solid(new THREE.CylinderGeometry(0.7, 0.7, 0.1, 32, 1, true), dark, [0, 0.92, 0], [-0.06, 0, 0], [1, 1, 1.02], 0.7);
  h.solid(new THREE.CylinderGeometry(0.5, 0.5, 0.05, 24, 1, false, -Math.PI / 2, Math.PI), dark, [0, 0.93, 0.62], [0.16, 0, 0], [1.15, 1, 1], 0.7);
  h.solid(new THREE.SphereGeometry(0.07, 8, 6), color, [0, 1.42, -0.03], [0, 0, 0], [1, 1, 1], 0.7);
};

type Ctx = { hat?: string };
const STYLES: Record<string, (h: FlowHair, c: Ctx) => void> = {
  // ------------------------------------------------ copied from the marketplace picks
  fluffyBoy: (h) => { h.cap(shortEdge); fluffyTop(h); },
  animeMessy: (h) => { h.cap(shortEdge); fluffyTop(h, { stiff: 0.75, spiky: 1, fringeSweep: 10 }); },
  wolfLong: (h) => { // "Fluffy Mox Wolfcut": a big shaggy crown, full sides, long wispy layers flaring out at the shoulders
    // zaiyh (2026-12-08): the first version had "no volume"; this one stands off the head on purpose
    h.cap(longEdge);
    // inner layer: long locks all round from mid-head to below the shoulders, flaring out at the ends
    spread(h, 22, 70, 290, (deg, i) => ({ deg, a: A_SIDE - 0.3 + jit(i, 30) * 0.12, len: 1.5 + jit(i, 31) * 0.35, w: 0.36, thick: 0.4,
      sweep: jit(i, 32) * 14, lift: 0.18, grav: 1.4, flick: 0.14, out: 0.07 + (i % 3) * 0.02, shade: i % 2 ? 1 : 0.9 }));
    // shaggy middle layer: shorter, standing off the head, ends flicking out
    spread(h, 24, 30, 330, (deg, i) => ({ deg, a: 0.28 + jit(i, 33) * 0.14, len: 0.85 + jit(i, 34) * 0.2, w: 0.34, thick: 0.42,
      sweep: jit(i, 35) * 24, lift: 0.28, grav: 1.3, flick: 0.12, out: 0.11, wave: 0.03 }));
    // crown: a puffed-up top of short locks that rise before they fall
    spread(h, 16, 0, 340, (deg, i) => ({ deg, a: 0.04 + jit(i, 36) * 0.06, len: 0.62 + jit(i, 37) * 0.14, w: 0.32, thick: 0.42,
      sweep: jit(i, 38) * 36, lift: 0.5, grav: 1.25, flick: 0.06, out: 0.14 }));
    // choppy fringe to the brows and long face-framing pieces
    spread(h, 11, -50, 50, (deg, i) => ({ deg, a: 0.2 + jit(i, 39) * 0.08, len: 0.78 + jit(i, 40) * 0.12, w: 0.3, thick: 0.4,
      sweep: deg * 0.3 + jit(i, 41) * 14, lift: 0.25, grav: 1.3, flick: -0.02, out: 0.12 }));
    for (const sx of [-1, 1]) spread(h, 4, sx * 44, sx * 68, (deg, i) => ({ deg, a: A_SIDE - 0.2, len: 1.15 + jit(i, 42) * 0.2,
      w: 0.3, thick: 0.4, sweep: -sx * 6, lift: 0.2, grav: 1.4, flick: 0.12, out: 0.1 }));
  },
  summerWaves: (h) => { h.cap(longEdge); partTop(h); longFall(h, 2.55, 0.06, { front: true }); curtainBangs(h); },
  wavyBangs: (h) => { h.cap(longEdge); partTop(h, { side: 0 }); longFall(h, 2.55, 0.06, { front: true }); bangs(h); },
  wispyBun: (h) => {
    h.cap((deg) => shortEdge(deg) - 0.05, 0.85);
    const c = V(0, 1.44, -0.2); gather(h, c.clone().add(V(0, -0.05, 0)), 24, 0, 345); bunAt(h, c);
    spread(h, 7, -42, 42, (deg, i) => ({ deg, a: 0.24, len: 0.6 + jit(i, 53) * 0.12, w: 0.2, thick: 0.35, sweep: deg * 0.3 + jit(i, 54) * 20, lift: 0.3, grav: 1.1, out: 0.08 }));
    frame(h);
  },
  curlyPigtails: (h) => {
    h.cap(longEdge, 0.85); bangs(h, 0.3, 0.64);
    for (const sx of [-1, 1]) {
      const t = V(sx * 0.66, 0.78, -0.22);
      gather(h, t, 9, sx * 30, sx * 175, { a: () => 0.08, w: 0.38, spreadTie: 0.06 });
      tailFrom(h, [t, t.clone().add(V(sx * 0.18, -0.25, -0.1)), V(sx * 0.85, 0.05, -0.62), V(sx * 0.9, -1.2, -0.66)], 7, { curl: 0.09, waves: 3.5, spread: 0.2 });
      tie(h, t, V(sx, 0, 0), 0.1, "#1a1a1e");
    }
    spread(h, 8, 120, 240, (deg, i) => ({ deg, a: A_SIDE - 0.2, len: 0.6, w: 0.3, thick: 0.4, sweep: jit(i, 68) * 10, lift: 0.08, grav: 1.2, out: 0.04, shade: 0.9 }));
  },
  y2kCap: (h, c) => { // messy layered anime hair under a baseball cap
    h.cap(longEdge);
    spread(h, 9, -50, 50, (deg, i) => ({ deg, a: 0.66, len: 0.42 + jit(i, 80) * 0.1, w: 0.26, thick: 0.4, sweep: deg * 0.3 + jit(i, 81) * 20, lift: 0.1, grav: 1.2, out: 0.1 }));
    longFall(h, 2.2, 0.03, { front: true, layered: true });
    spread(h, 10, 60, 300, (deg, i) => ({ deg, a: 0.7, len: 0.7, w: 0.34, thick: 0.45, sweep: jit(i, 82) * 30, lift: 0.1, grav: 1.3, flick: 0.12, out: 0.12 }));
    baseballCap(h, c.hat ?? "#1d1d22");
  },
  catEarHat: (h, c) => { // fluffy hair under a beanie with cat ears
    h.cap(shortEdge);
    fluffyTop(h, { crown: false, len: 1.15, fringe: false });
    spread(h, 9, -50, 50, (deg, i) => ({ deg, a: 0.66, len: 0.42 + jit(i, 83) * 0.08, w: 0.3, thick: 0.4, sweep: 10 + deg * 0.3 + jit(i, 84) * 16, lift: 0.12, grav: 1.2, out: 0.1 }));
    const hat = c.hat ?? "#f2f0ec";
    h.solid(new THREE.SphereGeometry(0.69, 32, 12, 0, Math.PI * 2, 0, Math.PI / 2), hat, [0, 0.86, -0.02], [-0.08, 0, 0], [1, 0.78, 1], 0.95);
    h.solid(new THREE.TorusGeometry(0.67, 0.07, 10, 40), hat, [0, 0.88, -0.02], [Math.PI / 2 - 0.08, 0, 0], [1, 1, 1], 0.95);
    for (const sx of [-1, 1]) {
      h.solid(new THREE.ConeGeometry(0.2, 0.34, 4, 1), hat, [sx * 0.38, 1.42, -0.06], [0, Math.PI / 4, -sx * 0.35], [1, 1, 0.55], 0.95);
      h.solid(new THREE.ConeGeometry(0.12, 0.22, 4, 1), "#f2a7b8", [sx * 0.37, 1.41, -0.015], [0, Math.PI / 4, -sx * 0.35], [1, 1, 0.3], 0.9);
    }
  },

  // ------------------------------------------------ short cuts
  messy: (h) => { h.cap(shortEdge); fluffyTop(h, { stiff: 0.45, spiky: 0.5, chaos: 2.2, fringeSweep: 0 }); },
  swoop: (h) => { h.cap(shortEdge); fluffyTop(h, { stiff: 0.25, spiky: 0.3, fringeSweep: 55, len: 1.15, fringeLen: 0.85 }); },
  tufts: (h) => {
    h.cap(shortEdge); fluffyTop(h, { len: 0.7, spiky: 0.6, stiff: 0.5, crown: false });
    spread(h, 10, 0, 330, (deg, i) => ({ deg, a: 0.08 + (i % 2) * 0.14, len: 0.36, w: 0.26, thick: 0.45, sweep: jit(i, 90) * 50, lift: 1.0, grav: 0.7, out: 0.1 }));
  },
  spikyTop: (h) => {
    h.cap(fadeEdge, 0.7); fluffyTop(h, { len: 0.62, spiky: 1, stiff: 0.8, crown: false, fringeLen: 0.5 });
    spread(h, 14, 0, 335, (deg, i) => ({ deg, a: 0.06 + (i % 3) * 0.1, len: 0.5 + jit(i, 91) * 0.1, w: 0.26, thick: 0.4, sweep: 180 + jit(i, 92) * 40, lift: 2.2, grav: 0.15, out: 0.08 }));
  },
  pixie: (h) => { h.cap(fadeEdge); fluffyTop(h, { len: 0.72, spiky: 0.1, fringeSweep: 50, fringeLen: 0.8 }); },
  sidePart: (h) => {
    h.gloss = 0.45; h.cap(fadeEdge, 0.8);
    // combed from a parting on the character's left: locks lie flat on the scalp, the fringe sweeps across the forehead
    const part = 35;
    spread(h, 22, part - 360 + 10, part - 5, (deg, i) => {
      const p = surf(part, 0.12 + (i % 3) * 0.12, 0.02).p, end = surf(deg, fadeEdge(deg) - 0.05, 0.05).p, pts = [p];
      for (let k = 1; k < 5; k++) pts.push(onHead(p.clone().lerp(end, k / 5), 0.06 + (i % 2) * 0.02));
      pts.push(end);
      h.path({ pts, w: 0.36, thick: 0.3, shade: i % 2 ? 1 : 0.9 });
      return null;
    });
    spread(h, 7, part + 10, 120, (deg) => ({ deg, a: 0.3, len: 0.5, w: 0.36, thick: 0.3, lift: 0.04, grav: 1.6, out: 0.06 }));
    spread(h, 5, -15, 30, (deg) => ({ deg, a: 0.28, len: 0.72, w: 0.34, thick: 0.32, sweep: -62, lift: 0.2, grav: 1.0, out: 0.1 }));
  },
  slickBack: (h) => {
    h.gloss = 0.3; h.cap(fadeEdge, 0.8);
    const nS = Math.round(13 * h.density);
    for (let k = 0; k < nS; k++) {
      const x = (k / (nS - 1) - 0.5) * 0.9, zf = Math.sqrt(Math.max(0.01, 0.36 - x * x));
      h.path({ pts: [V(x, 0.98, zf - 0.02), V(x * 1.02, 1.17, zf * 0.6), V(x * 1.05, 1.26, 0), V(x * 1.08, 1.18, -zf * 0.75), V(x * 1.1, 0.88, -zf - 0.06)], w: 0.2, thick: 0.4, shade: k % 2 ? 1 : 0.9 });
    }
    for (const sx of [-1, 1]) spread(h, 5, sx * 70, sx * 115, (deg) => ({ deg, a: A_SIDE - 0.12, len: 0.5, w: 0.32, thick: 0.3, sweep: sx * 75, lift: 0.02, grav: 0.4, out: 0.05 }));
  },
  quiff: (h) => {
    h.gloss = 0.4; h.cap(fadeEdge, 0.75);
    const nQ = Math.round(11 * h.density);
    for (let k = 0; k < nQ; k++) { // tall front locks swept up and back, each a little different
      const x = (k / (nQ - 1) - 0.5) * 0.8, up = 0.3 + Math.cos(x * 2.2) * 0.12 + jit(k, 130) * 0.06;
      h.path({ pts: [onHead(V(x, 0.95, 0.6), 0.02), V(x * 1.05, 1.2 + up * 0.6, 0.6), V(x * 1.1 + jit(k, 131) * 0.08, 1.22 + up, 0.25), onHead(V(x * 1.1, 1.3, -0.25 + jit(k, 132) * 0.1), 0.06)],
        w: 0.3, thick: 0.45, shade: k % 2 ? 1 : 0.88 });
    }
    spread(h, 10, -40, 40, (deg) => ({ deg, a: 0.15, len: 0.6, w: 0.36, thick: 0.35, sweep: 180, lift: 0.05, grav: 0.2, out: 0.08 }));
    for (const sx of [-1, 1]) spread(h, 6, sx * 60, sx * 160, (deg) => ({ deg, a: A_SIDE - 0.18, len: 0.45, w: 0.34, thick: 0.3, sweep: sx * 70, lift: 0.02, grav: 0.5, out: 0.05 }));
    spread(h, 6, 150, 210, (deg) => ({ deg, a: 0.4, len: 0.6, w: 0.34, thick: 0.3, lift: 0.04, grav: 1.4, out: 0.05 }));
  },
  mohawk: (h) => {
    h.cap(fadeEdge, 0.45, 0.25);
    for (let k = 0; k < 9; k++) { // a crest of flat fins from the forehead to the nape
      const t = k / 8, phi = -1.0 + t * 2.6, root = V(0, 0.62 + 0.6 * Math.cos(phi), -0.6 * Math.sin(phi)); // phi: angle from straight up
      const n = root.clone().sub(V(0, 0.62, 0)).normalize(), back = V(0, 0, -1), hgt = 0.6 + Math.sin(Math.PI * t) * 0.3;
      h.path({ pts: [root, root.clone().addScaledVector(n, hgt * 0.5).addScaledVector(back, 0.08), root.clone().addScaledVector(n, hgt).addScaledVector(back, 0.26)], w: 0.5, thick: 0.3, up: V(1, 0, 0), keepWidth: true });
    }
  },
  buzz: (h) => { h.gloss = 0.9; h.cap(fadeEdge, 0.85, 0.25); },
  flatTop: (h) => {
    h.gloss = 0.9; h.cap(fadeEdge, 0.55, 0.2);
    h.volume(V(0, 1.18, -0.02), V(0.64, 0.42, 0.66), { bump: 0.03, freq: 16, flatTop: 1.52 });
  },
  manBun: (h) => {
    h.cap(fadeEdge, 0.5, 0.2);
    const c = V(0, 1.36, -0.3); gather(h, c, 16, -80, 80, { a: () => 0.62, w: 0.3 }); gather(h, c, 8, 100, 260, { a: () => 0.5, w: 0.3 }); bunAt(h, c, 0.22, 7);
  },
  mullet: (h) => {
    h.cap(shortEdge); fluffyTop(h, { len: 0.7, spiky: 0.5, stiff: 0.4, fringeSweep: 25 });
    spread(h, 12, 115, 245, (deg, i) => ({ deg, a: A_SIDE - 0.1 + jit(i, 97) * 0.1, len: 1.25 + jit(i, 98) * 0.2, w: 0.34, thick: 0.4, sweep: jit(i, 99) * 8, lift: 0, grav: 1.8, flick: 0.05, out: 0.05 }));
  },
  wolfCut: (h) => {
    h.cap(longEdge); fluffyTop(h, { stiff: 0.3, spiky: 0.4, fringeSweep: 0, chaos: 1.4, fringe: false }); curtainBangs(h, 0.75);
    spread(h, 10, 115, 245, (deg, i) => ({ deg, a: A_SIDE - 0.15, len: 0.95 + jit(i, 100) * 0.2, w: 0.34, thick: 0.42, sweep: jit(i, 101) * 12, lift: 0.02, grav: 1.7, flick: 0.06, out: 0.05 }));
  },
  curtains: (h) => {
    h.cap(longEdge); partTop(h, { len: 0.75 }); curtainBangs(h, 0.85);
    spread(h, 16, 70, 290, (deg, i) => ({ deg, a: A_SIDE - 0.3 + jit(i, 102) * 0.1, len: 0.95 + jit(i, 103) * 0.12, w: 0.4, thick: 0.4, sweep: jit(i, 104) * 10, lift: 0.06, grav: 1.5, flick: 0.06, out: 0.06 }));
  },
  curly: (h) => {
    h.cap(shortEdge, 0.7);
    spread(h, 40, 0, 350, (deg, i) => ({ deg, a: 0.05 + (i % 4) * 0.2 + jit(i, 105) * 0.06, len: 0.36 + jit(i, 106) * 0.06, w: 0.3, thick: 0.75,
      curl: 0.05, waves: 1.6, sweep: jit(i, 107) * 60, lift: 0.6, grav: 1.0, out: 0.06 + (i % 4) * 0.02, blunt: true }));
  },

  // ------------------------------------------------ long and tied styles
  long: (h) => { h.cap(longEdge); partTop(h, { side: 1 }); longFall(h, 2.3, 0.02, { front: true, layered: true }); },
  longWavy: (h) => { h.cap(longEdge); partTop(h, { wave: 0.03 }); longFall(h, 2.35, 0.065, { front: true }); },
  sleekLong: (h) => { h.gloss = 0.3; h.cap(longEdge); partTop(h, { len: 1.0 }); longFall(h, 2.9, 0, { front: true }); },
  bigCurls: (h) => { h.cap(longEdge, 0.8); partTop(h, { wave: 0.05 }); longFall(h, 2.4, 0, { front: true, curl: 0.075 }); },
  bob: (h) => {
    h.cap(longEdge); partTop(h, { len: 0.8, side: 0 });
    spread(h, 20, 50, 310, (deg, i) => ({ deg, a: A_SIDE - 0.3 + jit(i, 108) * 0.06, len: 0.95, w: 0.4, thick: 0.4, lift: 0.08, grav: 1.6, flick: -0.12, out: 0.06 }));
    bangs(h, 0.3, 0.6, 10, 50);
  },
  ponytail: (h) => {
    h.cap(shortEdge, 0.85);
    const t = V(0, 0.86, -0.66); gather(h, t, 22, -170, 170);
    tailFrom(h, [t, t.clone().add(V(0, -0.2, -0.16)), V(0, -0.5, -0.66), V(0, -1.3, -0.62)], 7, { wave: 0.04 });
    tie(h, t, V(0, 0, 1));
    spread(h, 5, -30, 45, (deg, i) => ({ deg, a: 0.3, len: 0.62, w: 0.24, thick: 0.38, sweep: 30 + jit(i, 109) * 10, lift: 0.25, grav: 1.1, out: 0.1 }));
  },
  highPony: (h) => {
    h.cap(shortEdge, 0.85);
    const t = V(0, 1.3, -0.5); gather(h, t, 24, -175, 175);
    tailFrom(h, [t, t.clone().add(V(0, 0.18, -0.25)), V(0.05, 0.9, -0.95), V(0.08, -0.4, -0.8)], 9, { wave: 0.05, spread: 0.2 });
    h.solid(new THREE.TorusGeometry(0.13, 0.07, 8, 16), "#f06a9a", [t.x, t.y, t.z], [Math.PI / 2 - 0.9, 0, 0], [1, 1, 1], 0.9);
    spread(h, 5, -20, 50, (deg, i) => ({ deg, a: 0.32, len: 0.72, w: 0.28, thick: 0.38, sweep: 50 + jit(i, 110) * 8, lift: 0.3, grav: 1.1, out: 0.1 }));
  },
  twinTails: (h) => {
    h.cap(longEdge, 0.85); bangs(h, 0.28, 0.62);
    for (const sx of [-1, 1]) {
      const t = V(sx * 0.66, 1.0, -0.15);
      gather(h, t, 9, sx * 30, sx * 175, { a: () => 0.08, w: 0.38, spreadTie: 0.05 });
      tailFrom(h, [t, t.clone().add(V(sx * 0.2, -0.15, -0.05)), V(sx * 0.95, 0.2, -0.45), V(sx * 0.95, -1.3, -0.62)], 7, { wave: 0.04, spread: 0.18 });
      tie(h, t, V(sx, 0, 0), 0.1, "#e04a6a");
    }
  },
  spaceBuns: (h) => {
    h.cap(shortEdge, 0.85); bangs(h, 0.24, 0.56, 9, 46);
    for (const sx of [-1, 1]) { const c = V(sx * 0.36, 1.38, -0.05); gather(h, c, 10, sx * 15, sx * 175, { w: 0.3 }); bunAt(h, c, 0.24, 7); }
    frame(h, 0.7, 0.12, 58);
  },
  bun: (h) => {
    h.cap(shortEdge, 0.85);
    const c = V(0, 1.44, -0.12); gather(h, c, 22, -175, 175); bunAt(h, c, 0.28, 8);
    spread(h, 4, -10, 40, (deg, i) => ({ deg, a: 0.34, len: 0.6, w: 0.26, thick: 0.38, sweep: 40 + jit(i, 111) * 10, lift: 0.25, grav: 1.1, out: 0.1 }));
  },
  halfUp: (h) => {
    h.cap(longEdge); longFall(h, 2.35, 0.02, { front: true });
    const c = V(0, 1.18, -0.6); gather(h, c, 14, -175, 175, { a: () => 0.3, w: 0.32 }); bunAt(h, c, 0.17, 6);
    frame(h, 1.2, 0.18, 50);
  },
  braids: (h) => {
    h.cap(longEdge, 0.85); partTop(h, { len: 0.7 });
    spread(h, 10, 110, 250, (deg) => ({ deg, a: A_SIDE - 0.2, len: 0.55, w: 0.36, thick: 0.4, lift: 0.04, grav: 1.6, out: 0.05 }));
    for (const sx of [-1, 1]) h.braid([V(sx * 0.6, 0.78, 0.0), V(sx * 0.66, 0.25, 0.32), V(sx * 0.6, -0.25, 0.6), V(sx * 0.56, -1.1, 0.62)], 0.26, { tie: "#e04a6a" });
  },
  sideBraid: (h) => {
    h.cap(longEdge, 0.85); partTop(h, { side: 1, len: 0.8 });
    spread(h, 12, 120, 270, (deg) => ({ deg, a: A_SIDE - 0.25, len: 0.7, w: 0.38, thick: 0.4, sweep: 50, lift: 0.04, grav: 1.4, out: 0.05 }));
    h.braid([V(0.62, 0.72, -0.1), V(0.7, 0.2, 0.25), V(0.62, -0.3, 0.6), V(0.55, -1.25, 0.62)], 0.32, { tie: "#f2efe8" });
  },
  crownBraid: (h) => {
    h.cap(shortEdge, 0.8);
    gather(h, V(0, 1.22, -0.02), 18, -175, 175, { a: (deg) => 0.62 + Math.min(1, Math.abs(deg) / 90) * 0.12, w: 0.3, spreadTie: 0.2 });
    const ring: THREE.Vector3[] = [];
    for (let k = 0; k <= 24; k++) { const a = (k / 24) * Math.PI * 2 + 0.3, y = 1.05 + 0.04 * Math.cos(a); ring.push(V(Math.sin(a) * 0.62, y, Math.cos(a) * 0.62)); }
    h.braid(ring, 0.26, { tail: 0 });
    frame(h, 0.6, 0.1, 62);
  },
  locs: (h) => {
    h.cap(longEdge, 0.7, 0.2);
    let k = 0;
    spread(h, 28, 40, 320, (deg, i) => {
      const pts = h.lock({ deg, a: 0.2 + (i % 3) * 0.2, len: 1.35 + jit(i, 112) * 0.2, w: 0.17, thick: 1, blunt: true, keepWidth: true, sweep: jit(i, 113) * 10, lift: 0.2, grav: 1.4, out: 0.08 + (i % 3) * 0.03 });
      if (pts && k++ % 5 === 1) { const j = Math.floor(pts.length * 0.65); h.path({ pts: [pts[j], pts[j + 1]], w: 0.21, thick: 1, blunt: true, color: "#d9a93a" }); }
      return null;
    });
    spread(h, 5, -36, 36, (deg) => ({ deg, a: 0.25, len: 0.55, w: 0.16, thick: 1, blunt: true, keepWidth: true, sweep: deg, lift: 0.4, grav: 1.4, out: 0.1 }));
  },
  cornrows: (h) => {
    h.cap(fadeEdge, 0.55, 0.15);
    for (let k = 0; k < 8; k++) { const x = (k / 7 - 0.5) * 0.98; h.braid(meridian(x, 0.98, 0.62, 0.035), 0.13, { tail: 0 }); }
  },
  afro: (h) => {
    h.gloss = 0.85; h.cap(longEdge, 0.8);
    // one round shape that reaches lower at the back to cover the nape (a separate nape lump read as a second little head)
    const c = V(0, 1.2, -0.18), r = V(0.94, 0.74, 0.86);
    const warp = (q: THREE.Vector3, n: THREE.Vector3) => { const back = Math.max(0, -n.z), low = Math.max(0, 0.35 - n.y); q.y -= 0.42 * back * low; q.z -= 0.06 * back * low; };
    h.volume(c, r.clone().multiplyScalar(0.93), { bump: 0.05, freq: 15, shade: 0.7, warp }); // the dense base, darker between the coils
    coils(h, c, r.clone().multiplyScalar(0.95), 1100, (p) => !(p.z > 0.3 && p.y < 0.9) && p.y > 0.4, warp); // keep the face clear
    // a soft edge of small coils along the hairline and temples
    spread(h, 14, -70, 70, (deg, i) => ({ deg, a: A_SIDE - 0.02, len: 0.12, w: 0.07, thick: 1, curl: 0.025, waves: 2, blunt: true, keepWidth: true, lift: 0.9, grav: 0.2, out: 0.03, shade: 0.9 + jit(i, 144) * 0.2 }));
  },
  afroPuffs: (h) => {
    h.cap(shortEdge, 0.8, 0.15);
    for (const sx of [-1, 1]) {
      gather(h, V(sx * 0.55, 1.15, -0.06), 9, sx * 6, sx * 174, { a: () => 0.05, w: 0.3, spreadTie: 0.05 });
      const pc = V(sx * 0.78, 1.24, -0.08), pr = V(0.46, 0.44, 0.44);
      h.volume(pc, pr.clone().multiplyScalar(0.92), { bump: 0.04, freq: 15, shade: 0.7 });
      coils(h, pc, pr.clone().multiplyScalar(0.95), 320, (p) => Math.abs(p.x) > 0.45);
      tie(h, V(sx * 0.48, 1.13, -0.06), V(sx, -0.6, 0).normalize(), 0.16, "#e8c84a");
    }
  },
};

/** the styles built here (everything but bald and the plain hats) */
export const FLOW_STYLE_NAMES = Object.keys(STYLES);
export const isFlowStyle = (s: string) => s in STYLES;

/** the girls' styles: fine, round strands, many more of them (zaiyh, 2026-12-08: strands "way too thick", "make them authentic") */
const FINE = new Set(["summerWaves", "wavyBangs", "wispyBun", "curlyPigtails", "y2kCap", "bob", "long", "longWavy", "sleekLong", "bigCurls",
  "ponytail", "highPony", "twinTails", "spaceBuns", "bun", "halfUp", "braids", "sideBraid", "crownBraid", "curtains", "pixie", "afroPuffs"]);

export const buildFlowHair = (style: string, color: string, tips?: string, opts: { underHat?: boolean; detail?: number; hat?: string } = {}) => {
  const hatted = style === "y2kCap" || style === "catEarHat";
  // a hairstyle made in Blender (public/hair/<style>.bin, see blenderHair.ts) replaces the code-built one, except under a hat
  if (hasBlenderHair(style) && !opts.underHat && !hatted && (opts.detail ?? 1) >= 1) {
    const g = new THREE.Group(); g.add(blenderHairMesh(style, color, tips)); return g;
  }
  const h = new FlowHair(color, tips, opts.underHat || hatted, opts.detail ?? 1);
  if (FINE.has(style) && (opts.detail ?? 1) >= 1) { h.strand = 0.24; h.density = 3.4; h.round = 0.8; }
  STYLES[style]?.(h, { hat: opts.hat });
  return h.group();
};

/** short flowing hair under a hat (the plain-hat styles in hair.ts): locks at the nape and sides; `front` adds a fringe */
export const hairUnderHat = (color: string, front = false) => {
  const h = new FlowHair(color, undefined, true);
  spread(h, 12, 70, 290, (deg, i) => ({ deg, a: A_SIDE - 0.1, len: 0.42 + jit(i, 120) * 0.08, w: 0.3, thick: 0.4, sweep: jit(i, 121) * 20, lift: 0.04, grav: 1.4, flick: 0.06, out: 0.05 }));
  if (front) spread(h, 5, -35, 35, (deg) => ({ deg, a: 0.66, len: 0.3, w: 0.24, thick: 0.4, sweep: deg * 0.3, lift: 0.1, grav: 1.2, out: 0.1 }));
  return h.mesh();
};

// ---------------------------------------------------------------- facial hair (2026-12-08): soft locks instead of boxes.
// The mouth (y about 0.1..0.28 at the front) stays clear so every expression still reads.
const aAt = (y: number) => A_SIDE + (0.92 - y); // arc length of height y on the side of the head (y 0.3..0.92)
export const buildFlowBeard = (style: "full" | "moustache" | "goatee" | "gnome", color: string) => {
  const h = new FlowHair(color);
  const stache = (bushy: number) => {
    for (const sx of [-1, 1]) for (let k = 0; k < 2 + bushy; k++) {
      const dy = k * 0.025;
      h.path({ pts: [V(sx * 0.02, 0.34 - dy, 0.635), V(sx * 0.16, 0.33 - dy, 0.625), V(sx * (0.3 + k * 0.02), 0.27 - dy * 1.5, 0.585)],
        w: 0.13 - k * 0.015, thick: 0.6, shade: 1 - k * 0.08 });
    }
  };
  const chin = (n: number, from: number, to: number, len: number, w: number) =>
    spread(h, n, from, to, (deg, i): LockSpec => ({ deg, a: aAt(0.3) + 0.24 + Math.abs(deg) * 0.0008, len: len + jit(i, 70) * 0.08, w, thick: 0.6,
      sweep: -deg * 0.4, lift: 0.25, grav: 1.2, flick: 0.02, out: 0.04, coverFace: true }));
  if (style === "full") {
    for (const sx of [-1, 1]) spread(h, 6, sx * 92, sx * 38, (deg, i, t) => ({ deg, a: aAt(0.58 - t * 0.32), len: 0.34 + t * 0.08 + jit(i, 71) * 0.05,
      w: 0.24, thick: 0.55, sweep: sx * 6, lift: 0.1, grav: 1.3, out: 0.035, coverFace: true }));
    chin(7, -34, 34, 0.42, 0.24);
    stache(1);
  } else if (style === "goatee") {
    chin(4, -18, 18, 0.32, 0.2);
    stache(0);
  } else if (style === "moustache") {
    stache(1);
  } else { // gnome: jaw locks and a long beard to a point on the chest; mouth clear, moustache wings above it
    const tip = V(0, -0.95, 0.62);
    for (const sx of [-1, 1]) spread(h, 5, sx * 90, sx * 40, (deg, i, t) => ({ deg, a: aAt(0.55 - t * 0.28), len: 0.36, w: 0.26, thick: 0.55,
      sweep: sx * 8, lift: 0.1, grav: 1.3, out: 0.035, coverFace: true }));
    const nG = Math.round(11 * h.density);
    for (let k = 0; k < nG; k++) {
      const x = (k / (nG - 1) - 0.5) * 0.95, z = 0.62 - Math.abs(x) * 0.25;
      h.path({ pts: [V(x, 0.12 - Math.abs(x) * 0.1, z), V(x * 0.8, -0.2, z + 0.08), V(x * 0.4, -0.6, 0.66), tip.clone().add(V(x * 0.08, jit(k, 72) * 0.08, 0))],
        w: 0.26, thick: 0.6, wave: 0.03, waves: 2, shade: k % 2 ? 1 : 0.9 });
    }
    stache(1);
  }
  return h.mesh();
};

/** crowds (2026-12-08): one low-detail fluffy cut in white, tinted per person with the instance colour; head space (chin at 0) */
let CROWD: THREE.BufferGeometry | null = null;
export const crowdHairGeometry = () => {
  if (CROWD) return CROWD;
  const h = new FlowHair("#ffffff", "#ffffff", false, 0.5);
  h.cap(shortEdge); fluffyTop(h);
  return (CROWD = h.mesh().geometry);
};
