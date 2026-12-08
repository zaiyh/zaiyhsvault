// Flowing hair (added 2026-12-08, zaiyh: "more realistic, less blocky, more flowy", modelled on licensed marketplace hair).
// Every style is a smooth scalp cap plus many tapered, curved locks. Each lock grows from a root on the scalp, bends under
// gravity, slides over the head and shoulders instead of passing through them, and ends in a sharp tip. Smooth shading,
// darker roots, lighter (or two-tone) tips and an anime-style shine band around the crown.
// Head space: head = rounded cylinder r 0.6, y 0..1.2 (origin at the chin, face toward +Z, character's left = +X);
// the torso and arm tops sit at y 0.04, x -2..2, z -0.5..0.5.
import * as THREE from "three";
import { mergeVertices } from "three/examples/jsm/utils/BufferGeometryUtils.js";
import { BODY_W } from "./body";

const PROFILE: [number, number][] = [[0, 1.2], [0.32, 1.2], [0.48, 1.16], [0.57, 1.06], [0.6, 0.92], [0.6, 0.3], [0.59, 0.18], [0.52, 0.06], [0.36, 0]];
const ARC: number[] = [0];
for (let i = 1; i < PROFILE.length; i++) ARC.push(ARC[i - 1] + Math.hypot(PROFILE[i][0] - PROFILE[i - 1][0], PROFILE[i][1] - PROFILE[i - 1][1]));
/** arc length from the crown centre to the top of the face's sides (y 0.92) */
export const A_SIDE = ARC[4];
const d2r = Math.PI / 180;

/** head radius at height y (0 outside the head) */
const rHead = (y: number) => {
  if (y > 1.2 || y < 0) return 0;
  for (let i = PROFILE.length - 1; i > 0; i--) {
    const [r0, y0] = PROFILE[i], [r1, y1] = PROFILE[i - 1];
    if (y >= Math.min(y0, y1) && y <= Math.max(y0, y1) && y0 !== y1) return r0 + ((y - y0) / (y1 - y0)) * (r1 - r0);
  }
  return 0.32;
};
/** a point on the scalp: `deg` around (0 = front, 90 = character's left), `a` = arc length down from the crown centre */
export const surf = (deg: number, a: number, out = 0) => {
  a = Math.max(0, Math.min(ARC[ARC.length - 1], a));
  let i = 1; while (i < ARC.length - 1 && ARC[i] < a) i++;
  const t = (a - ARC[i - 1]) / (ARC[i] - ARC[i - 1] || 1);
  const r = PROFILE[i - 1][0] + (PROFILE[i][0] - PROFILE[i - 1][0]) * t, y = PROFILE[i - 1][1] + (PROFILE[i][1] - PROFILE[i - 1][1]) * t;
  const dr = PROFILE[i][0] - PROFILE[i - 1][0], dy = PROFILE[i][1] - PROFILE[i - 1][1], L = Math.hypot(dr, dy) || 1;
  const nr = -dy / L, ny = dr / L, s = Math.sin(deg * d2r), c = Math.cos(deg * d2r);
  const n = new THREE.Vector3(s * nr, ny, c * nr).normalize();
  return { p: new THREE.Vector3(s * r, y, c * r).addScaledVector(n, out), n };
};

/** push a point out along the ray from the head's centre until it is `out` above the scalp (for combed and gathered locks) */
export const onHead = (q: THREE.Vector3, out = 0.04) => {
  const C = new THREE.Vector3(0, 0.55, 0), d = q.clone().sub(C), L = d.length();
  if (L < 1e-4) return q.clone();
  d.divideScalar(L);
  const inside = (t: number) => { const p = C.clone().addScaledVector(d, t); return p.y >= 0 && p.y <= 1.2 && Math.hypot(p.x, p.z) < rHead(p.y); };
  let lo = 0, hi = 1.2;
  for (let i = 0; i < 18; i++) { const m = (lo + hi) / 2; if (inside(m)) lo = m; else hi = m; }
  return L < hi + out ? C.clone().addScaledVector(d, hi + out) : q.clone();
};
/** keep a point outside the head, the shoulders and (unless allowed) the face; returns the push direction or null */
const DRAPE_Z = 0.5 * BODY_W; // half the torso depth
const collide = (p: THREE.Vector3, m: number, coverFace: boolean): THREE.Vector3 | null => {
  // head
  const rho = Math.hypot(p.x, p.z);
  if (p.y > -0.02 && p.y < 1.2 + m) {
    const rh = p.y > 1.2 ? (rho < 0.32 ? 0.32 : 0) : rHead(p.y);
    if (rho < 0.32 && p.y > 1.0 && p.y < 1.2 + m) { p.y = 1.2 + m; return new THREE.Vector3(0, 1, 0); }
    if (rh > 0 && rho < rh + m) {
      const k = (rh + m) / (rho || 1e-4), n = new THREE.Vector3(p.x, 0, p.z).normalize();
      if (rho < 1e-4) n.set(0, 0, -1);
      p.x *= k; p.z *= k; if (rho < 1e-4) p.z = -(rh + m);
      return n;
    }
  }
  // the face: front locks stop at the brows unless the style covers the eyes
  if (!coverFace && p.z > 0.25 && Math.abs(p.x) < 0.44 && p.y > 0.08 && p.y < 0.82) return new THREE.Vector3(NaN, 0, 0);
  // shoulders and torso (arms included): a box under the head
  const BX = 2 * BODY_W, BZ = 0.5 * BODY_W; // shoulders and arms reach x = +-2*BODY_W; the torso is BODY_W deep
  if (p.y < 0.04 + m && Math.abs(p.x) < BX + m && Math.abs(p.z) < BZ + m) {
    const pen = [0.04 + m - p.y, BZ + m - p.z, p.z + BZ + m, BX + m - Math.abs(p.x)];
    const k = pen.indexOf(Math.min(...pen));
    if (k === 0) { p.y = 0.04 + m; return new THREE.Vector3(0, 1, 0); }
    if (k === 1) { p.z = BZ + m; return new THREE.Vector3(0, 0, 1); }
    if (k === 2) { p.z = -BZ - m; return new THREE.Vector3(0, 0, -1); }
    p.x = Math.sign(p.x) * (BX + m); return new THREE.Vector3(Math.sign(p.x), 0, 0);
  }
  return null;
};

/** how a lock looks (shared by grown locks and locks along explicit points) */
export type Look = {
  w?: number;                        // width at the belly (default 0.2)
  thick?: number;                    // thickness / width (default 0.45); 1 = round (locs, braids)
  wave?: number; waves?: number;     // side-to-side wave amplitude and number of waves along the lock
  curl?: number;                     // spiral (ringlet) radius; uses `waves` turns
  flick?: number;                    // the tip flips outward (negative: curls under, as on a bob)
  phase?: number;
  shade?: number;                    // colour multiplier (under-layers darker)
  blunt?: boolean;                   // keeps its width to a rounded end (locs, braids, ties) instead of a sharp point
  color?: string;                    // a solid colour instead of the hair's (ties, cuffs)
  up?: THREE.Vector3;                // which way the flat side faces (default: away from the head's centre)
  keepWidth?: boolean;               // not thinned into skinny strands (braids, locs, ties)
};
export type LockSpec = Look & {
  deg: number; a: number;            // root on the scalp
  len: number;                       // length in studs
  sweep?: number;                    // direction over the scalp in degrees: 0 = down the head, 90 = toward the character's left
  lift?: number;                     // how far the lock rises off the scalp at the root (volume), 0..1+
  grav?: number;                     // gravity, 0 = stiff (spiky), 1 = normal, 2 = heavy
  out?: number;                      // layer: distance kept from the head (inner layers small, outer larger)
  coverFace?: boolean;
};
/** a lock along explicit points (buns, tied tails, braids) */
export type PathSpec = Look & { pts: THREE.Vector3[] };

const RING = 7;

export class FlowHair {
  private pos: number[] = []; private col: number[] = []; private idx: number[] = [];
  private nLock = 0;
  /** parts with their own materials (hats, scrunchies, cuffs) */
  readonly extra: THREE.Object3D[] = [];
  readonly base: THREE.Color; readonly tips: THREE.Color; readonly root: THREE.Color;
  /** segments along each lock: fewer for low detail (crowds) */
  private seg: number;
  /** skinny strands (zaiyh, 2026-12-08: "the hair strands need to be skinny"): every lock is drawn this much narrower,
   *  and spread() grows `density` times as many so the hair stays full */
  strand = 0.52; density = 1.8;
  /** at least this round in cross-section (0 = flat ribbons as given; fine strands look real when nearly round) */
  round = 0;
  /** under a hat: drop locks rooted on the crown and keep the rest below the brim */
  constructor(color: string, tips?: string, public underHat = false, public detail = 1, public gloss = 0.55) {
    this.base = new THREE.Color(color);
    this.root = this.base.clone().multiplyScalar(0.78); // roots a little darker (0.62 read as a dark patch under the hair)
    this.tips = tips ? new THREE.Color(tips) : this.base.clone().lerp(new THREE.Color("#ffffff"), 0.12);
    this.seg = detail < 1 ? 9 : 16;
    if (detail < 1) { this.strand = 0.75; this.density = 1.2; } // crowds: fewer, wider strands
  }

  /** grow a lock from the scalp */
  lock(s: LockSpec): THREE.Vector3[] | null {
    if (this.underHat && s.a < 0.62) { if (s.len < 1.2) return null; s = { ...s, a: 0.64 }; }
    const { p: p0, n: n0 } = surf(s.deg, s.a, 0.01);
    const down = new THREE.Vector3(0, -1, 0);
    let tD = down.clone().addScaledVector(n0, -down.dot(n0));
    if (tD.lengthSq() < 1e-4) tD.set(Math.sin(s.deg * d2r), 0, Math.cos(s.deg * d2r));
    tD.normalize();
    const tS = new THREE.Vector3().crossVectors(n0, tD).normalize();
    const sw = (s.sweep ?? 0) * d2r, lift = s.lift ?? 0.15, grav = s.grav ?? 1, out = s.out ?? 0.04;
    const d = tD.clone().multiplyScalar(Math.cos(sw)).addScaledVector(tS, Math.sin(sw)).addScaledVector(n0, lift).normalize();
    const SEG = this.seg, pts = [p0.clone()], ds = s.len / SEG, p = p0.clone();
    for (let i = 1; i <= SEG; i++) {
      d.y -= grav * ds * 1.6 * (0.4 + i / SEG); d.normalize();
      const prev = p.clone();
      p.addScaledVector(d, ds);
      const m = out * Math.min(1, 0.35 + (i / SEG) * 2);
      // drape onto the body: the head is deeper than the skinny torso, so below the jaw locks ease in to lie on the back
      // and chest instead of hanging straight down behind it (zaiyh, 2026-12-08: "fix the hair to fit the body shape")
      if (p.y < 0.3) {
        const t = DRAPE_Z + m * 0.6, k = Math.min(1, (0.3 - p.y) / 0.6) * 0.45;
        if (Math.abs(p.z) > t) { p.z -= Math.sign(p.z) * (Math.abs(p.z) - t) * k; d.copy(p).sub(prev).normalize(); }
      }
      const hit = collide(p, m, !!s.coverFace);
      if (hit && Number.isNaN(hit.x)) break; // reached the face: the lock ends here
      if (hit) {
        const into = d.dot(hit); if (into < 0) d.addScaledVector(hit, -into);
        if (hit.y > 0.9 && p.y < 0.3) d.z += Math.sign(p.z || -1) * 0.5; // resting on a shoulder: slide off front or back
        if (this.underHat && p.y > 1.04) p.y = 1.04;
        d.normalize();
      }
      if (this.underHat && p.y > 1.06) p.y = 1.06;
      pts.push(p.clone());
    }
    if (pts.length < 3) return null;
    this.tube(pts, s);
    return pts;
  }

  /** a lock along given points */
  path(s: PathSpec) {
    if (this.underHat && s.pts.some((q) => q.y > 1.1)) return;
    const c = new THREE.CatmullRomCurve3(s.pts), pts = c.getPoints(this.seg);
    this.tube(pts, { thick: 0.5, ...s });
  }

  /** a three-strand plait along the points; ends in a tie and a short brush unless `tail` is 0 */
  braid(pts: THREE.Vector3[], w: number, opts: { tie?: string; tail?: number; shade?: number } = {}) {
    const c = new THREE.CatmullRomCurve3(pts), L = c.getLength(), turns = Math.max(2, L / (w * 1.15));
    for (let k = 0; k < 3; k++)
      this.path({ pts, w: w * 0.62, thick: 0.85, curl: w * 0.24, waves: turns, phase: (k * Math.PI * 2) / 3, blunt: true, keepWidth: true, shade: (opts.shade ?? 1) * (k === 1 ? 0.92 : 1) });
    const tail = opts.tail ?? 0.3, end = c.getPoint(1), dir = c.getTangent(1);
    if (tail > 0) {
      if (opts.tie) this.path({ pts: [end.clone().addScaledVector(dir, -0.04), end.clone().addScaledVector(dir, 0.05)], w: w * 0.75, thick: 1, blunt: true, color: opts.tie });
      for (let k = 0; k < 3; k++) this.path({ pts: [end.clone(), end.clone().addScaledVector(dir, tail * 0.5).add(new THREE.Vector3((k - 1) * 0.04, 0, 0)), end.clone().addScaledVector(dir, tail).add(new THREE.Vector3((k - 1) * 0.07, 0, 0.02))], w: w * 0.45, thick: 0.7, keepWidth: true });
    }
  }

  /** a soft curly volume (afro, puffs, a high-top): a bumpy ellipsoid, shaded darker in the dips */
  volume(center: THREE.Vector3, radii: THREE.Vector3, opts: { bump?: number; freq?: number; shade?: number; flatTop?: number; warp?: (q: THREE.Vector3, n: THREE.Vector3) => void } = {}) {
    let g: THREE.BufferGeometry = new THREE.IcosahedronGeometry(1, this.detail < 1 ? 3 : 5);
    g.deleteAttribute("normal"); g.deleteAttribute("uv");
    g = mergeVertices(g);
    const P = g.getAttribute("position"), v0 = this.pos.length / 3, bump = opts.bump ?? 0.06, f = opts.freq ?? 9, tmp = new THREE.Color();
    for (let i = 0; i < P.count; i++) {
      const n = new THREE.Vector3(P.getX(i), P.getY(i), P.getZ(i)).normalize();
      const nz = (Math.sin(n.x * f + 1.3) * Math.sin(n.y * f * 1.1 + 0.7) * Math.sin(n.z * f * 0.9 + 2.1) + 0.5 * Math.sin((n.x + n.y - n.z) * f * 2.1)) / 1.5;
      const q = new THREE.Vector3(n.x * radii.x, n.y * radii.y, n.z * radii.z).addScaledVector(n, bump * nz);
      if (opts.flatTop !== undefined && q.y > opts.flatTop) q.y = opts.flatTop + (q.y - opts.flatTop) * 0.15;
      q.add(center);
      opts.warp?.(q, n);
      this.pos.push(q.x, q.y, q.z);
      tmp.copy(this.base).multiplyScalar((opts.shade ?? 1) * (0.78 + 0.3 * (nz * 0.5 + 0.5)));
      const band = Math.max(0, 1 - Math.abs(q.y - 1.15) / 0.12) * Math.max(0, n.z);
      tmp.lerp(new THREE.Color("#ffffff"), 0.18 * band);
      this.col.push(tmp.r, tmp.g, tmp.b);
    }
    const I = g.getIndex()!;
    for (let i = 0; i < I.count; i++) this.idx.push(v0 + I.getX(i));
    this.nLock++;
  }

  /** a part with its own material (a hat, a scrunchie, a cuff) */
  solid(geo: THREE.BufferGeometry, color: string, at: [number, number, number], rot: [number, number, number] = [0, 0, 0], scale: [number, number, number] = [1, 1, 1], rough = 0.8) {
    const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color, roughness: rough, side: THREE.DoubleSide }));
    m.position.set(...at); m.rotation.set(...rot); m.scale.set(...scale); m.castShadow = true; m.receiveShadow = true;
    this.extra.push(m);
    return m;
  }

  private tube(raw: THREE.Vector3[], o: Look) {
    const w = (o.w ?? 0.2) * (o.color || o.keepWidth ? 1 : this.strand), thick = Math.max(o.thick ?? 0.45, o.keepWidth ? 0 : this.round), shade = o.shade ?? 1, wave = o.wave ?? 0, waves = o.waves ?? 2, curl = o.curl ?? 0;
    const phase = o.phase ?? this.nLock * 1.7, flick = o.flick ?? 0, solid = o.color ? new THREE.Color(o.color) : null;
    const curve = new THREE.CatmullRomCurve3(raw), N = this.seg * (curl ? 2 : 1), ring = Math.max(5, Math.round(RING * this.detail));
    const P = curve.getSpacedPoints(N), C = new THREE.Vector3(0, 0.6, 0);
    const frames: { T: THREE.Vector3; Nn: THREE.Vector3; B: THREE.Vector3 }[] = [];
    for (let i = 0; i <= N; i++) {
      const T = curve.getTangentAt(i / N).normalize();
      const Nn = o.up ? o.up.clone() : P[i].clone().sub(C); Nn.addScaledVector(T, -Nn.dot(T));
      if (Nn.lengthSq() < 1e-3) { Nn.copy(i ? frames[i - 1].Nn : new THREE.Vector3(0, 0, 1)); Nn.addScaledVector(T, -Nn.dot(T)); }
      if (Nn.lengthSq() < 1e-6) Nn.set(1, 0, 0).addScaledVector(T, -T.x);
      Nn.normalize();
      frames.push({ T, Nn, B: new THREE.Vector3().crossVectors(T, Nn).normalize() });
    }
    // waves, curls and a flicked tip move the centre line
    for (let i = 0; i <= N; i++) {
      const t = i / N, f = frames[i], ramp = o.blunt ? 1 : Math.min(1, t * 3);
      if (wave) P[i].addScaledVector(f.B, wave * Math.sin(phase + t * waves * Math.PI * 2) * ramp);
      if (curl) { const th = phase + t * waves * Math.PI * 2; P[i].addScaledVector(f.B, curl * Math.cos(th) * ramp).addScaledVector(f.Nn, curl * Math.sin(th) * ramp); }
      if (flick) P[i].addScaledVector(f.Nn, flick * t * t);
    }
    const v0 = this.pos.length / 3, tmp = new THREE.Color(), shineDir = new THREE.Vector3(0, 0.55, 0.85).normalize();
    for (let i = 0; i <= N; i++) {
      const t = i / N, f = frames[i];
      // a full clump that keeps its width for most of its length, then comes to a sharp point (or a rounded end if blunt)
      const taper = o.blunt ? Math.sqrt(Math.max(0, 1 - Math.pow(Math.max(0, (t - 0.88) / 0.12), 2))) * Math.sqrt(Math.min(1, 0.3 + t * 12))
        : (0.6 + 0.4 * Math.min(1, t / 0.12)) * (t < 0.45 ? 1 : Math.pow(Math.max(0, 1 - (t - 0.45) / 0.55), 0.8)) * (1 + 0.12 * Math.sin(Math.PI * t));
      const rw = w * 0.5 * taper, rt = rw * thick;
      for (let k = 0; k < ring; k++) {
        const th = (k / ring) * Math.PI * 2, cx = Math.cos(th), sx = Math.sin(th);
        const q = P[i].clone().addScaledVector(f.B, cx * rw).addScaledVector(f.Nn, sx * rt);
        this.pos.push(q.x, q.y, q.z);
        if (solid) { tmp.copy(solid).multiplyScalar(0.85 + 0.15 * sx); this.col.push(tmp.r, tmp.g, tmp.b); continue; }
        // colour: dark roots, base, lighter tips; strand streaks; a shine band around the crown on the lit side
        tmp.copy(this.root).lerp(this.base, Math.min(1, t / 0.35));
        if (t > 0.5) tmp.lerp(this.tips, Math.min(1, (t - 0.5) / 0.45));
        const nv = f.Nn.clone().multiplyScalar(sx).addScaledVector(f.B, cx * 0.6).normalize();
        const band = Math.max(0, 1 - Math.abs(q.y - 1.08) / 0.09), lit = Math.pow(Math.max(0, nv.dot(shineDir)), 3);
        tmp.lerp(new THREE.Color("#ffffff"), 0.32 * band * lit);
        const streak = 1 + 0.07 * Math.sin(th * 3 + phase * 5) - 0.18 * Math.max(0, -sx); // the underside is darker
        tmp.multiplyScalar(shade * streak);
        this.col.push(tmp.r, tmp.g, tmp.b);
      }
    }
    for (let i = 0; i < N; i++) for (let k = 0; k < ring; k++) {
      const a = v0 + i * ring + k, b = v0 + i * ring + ((k + 1) % ring), c = a + ring, d = b + ring;
      this.idx.push(a, c, b, b, c, d);
    }
    this.nLock++;
  }

  /** a smooth cap over the scalp so no skin shows between locks; edge(deg) = how far down it reaches (arc length) */
  /** the scalp under the style: short skinny strands lying flat, combed down the head, out to edge(deg) (arc length).
   *  zaiyh (2026-12-08): a smooth flat cap under the hair looked bad, so the base is strands too; a thin shadowed backing
   *  sits just under them, stopping short of their ends, so skin never shows through the gaps. `speckle` > 0 = a fade or
   *  buzz cut: very short strands. */
  cap(edge: (deg: number) => number, shade = 0.75, speckle = 0) {
    // backing: hidden under the strands, only seen as shadow in the gaps between them
    const v0 = this.pos.length / 3, U = 48, V = 8, c = this.base.clone().multiplyScalar(0.5), tmp = new THREE.Color();
    for (let j = 0; j <= V; j++) for (let i = 0; i <= U; i++) {
      const deg = (i / U) * 360, a = (j / V) * (edge(deg > 180 ? deg - 360 : deg) - 0.06);
      const { p } = surf(deg, a, 0.004);
      this.pos.push(p.x, p.y, p.z); this.col.push(c.r, c.g, c.b);
    }
    for (let j = 0; j < V; j++) for (let i = 0; i < U; i++) {
      const a = v0 + j * (U + 1) + i, b = a + 1, c2 = a + U + 1, d = c2 + 1;
      this.idx.push(a, b, c2, b, d, c2);
    }
    // strands: rows from the crown down to the edge, spaced by the scalp's width at that height
    const short = speckle > 0, step = short ? 0.07 : 0.1, gap = (short ? 0.05 : 0.065) / Math.min(1, this.detail * 1.6);
    const sh = 0.8 + 0.2 * shade;
    let k = 0;
    for (let a = 0.03; a < 1.4; a += step) {
      const r = Math.max(0.05, surf(0, a).p.setY(0).length()), n = Math.max(5, Math.round((Math.PI * 2 * r) / gap));
      for (let i = 0; i < n; i++, k++) {
        const deg = (i / n) * 360 + jit(k, 150) * (360 / n), e = edge(deg > 180 ? deg - 360 : deg);
        if (a > e - 0.02) continue;
        const len = short ? 0.09 + (jit(k, 151) + 0.5) * 0.04 : Math.min(0.3, e - a + 0.06) + jit(k, 152) * 0.04;
        if (this.underHat && a < 0.62) continue;
        this.lock({ deg, a, len, w: short ? 0.11 : 0.2, thick: 0.45, sweep: jit(k, 153) * 30, lift: 0, grav: 2.2, out: 0.012,
          shade: sh * (short ? 1 - speckle * (0.4 + jit(k, 154)) : 0.92 + jit(k, 155) * 0.12) });
      }
    }
  }

  get count() { return this.nLock; }

  mesh() {
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute(this.pos, 3));
    g.setAttribute("color", new THREE.Float32BufferAttribute(this.col, 3));
    g.setIndex(this.idx);
    g.computeVertexNormals();
    const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: this.gloss, metalness: 0, side: THREE.DoubleSide }));
    m.castShadow = true; m.receiveShadow = true;
    m.userData.flowHair = true;
    return m;
  }

  /** the hair mesh plus any parts with their own materials */
  group() {
    const g = new THREE.Group();
    if (this.pos.length) g.add(this.mesh());
    for (const e of this.extra) g.add(e);
    return g;
  }
}

/** deterministic jitter in -0.5..0.5 */
export const jit = (i: number, k: number) => { const x = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453; return x - Math.floor(x) - 0.5; };
/** n locks spread between two angles (with jitter); spec(deg, i, t) returns the lock */
export const spread = (h: FlowHair, n: number, from: number, to: number, spec: (deg: number, i: number, t: number) => LockSpec | null) => {
  n = Math.max(2, Math.round(n * h.detail * h.density));
  for (let i = 0; i < n; i++) {
    const t = n === 1 ? 0.5 : i / (n - 1), deg = from + (to - from) * t + jit(i, from) * ((to - from) / n) * 0.6;
    const s = spec(deg, i, t); if (s) h.lock(s);
  }
};
