// Hair pack 3 (2026-12-05): smooth, layered hair for zaiyh's "not just blocks" ask. The bodies stay blocky; this hair is
// built from curved, tapered strand clumps (a flattened tube along a spline, lying on the head) over a smooth scalp
// layer, with soft root-to-tip shading and a gentle sheen. Head-local units: head r 0.6, chin at y 0, top at y 1.2;
// the torso top is at y 0.04 and spans x +-1, z +-0.5; arms hang at |x| 1..2. Hair below y 0.1 must therefore be
// behind the back (z < -0.58) or in front of the chest (z > 0.56, |x| < 0.9), never beside the neck over the shoulders.
import * as THREE from "three";

export const HAIR3_STYLES = ["wavyLayers", "sideSwept", "curlyBun", "crimpLong", "softBob", "bangsLong",
  "twists", "animeMessy", "wolfMullet", "spikyAnime", "slickSoft", "middleWavy", "emoFringe"] as const;
export type Hair3Style = (typeof HAIR3_STYLES)[number];

const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const D = Math.PI / 180;
const HEAD: [number, number][] = [[0.36, 0], [0.52, 0.06], [0.59, 0.18], [0.6, 0.3], [0.6, 0.92], [0.57, 1.06], [0.48, 1.16], [0.32, 1.2], [0, 1.2]];
/** the head's radius at height y */
export const headR = (y: number) => {
  if (y <= 0) return 0.36;
  for (let i = 1; i < HEAD.length; i++) {
    const [r0, y0] = HEAD[i - 1], [r1, y1] = HEAD[i];
    if (y <= y1) return y1 === y0 ? Math.min(r0, r1) : r0 + ((y - y0) / (y1 - y0)) * (r1 - r0);
  }
  return 0;
};
/** a point on (or `out` above) the scalp at angle a (0 = front, +90 = the character's left) and height y.
 *  Above y 1.0 the dome is steep, so the point is pushed out along the dome's normal instead of sideways. */
const S = (a: number, y: number, out = 0) => {
  const r = headR(Math.min(y, 1.2)), up = y > 1.0 ? Math.min(1, (y - 1.0) / 0.2) : 0;
  const rr = r + out * (1 - up * 0.6), yy = Math.min(y, 1.2) + out * up * 0.9;
  return V(Math.sin(a * D) * rr, yy, Math.cos(a * D) * rr);
};
const jit = (i: number, k: number) => { const x = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453; return x - Math.floor(x) - 0.5; };

// ------------------------------------------------------------------------------------------------ the strand clump
type StrandOpts = { w0: number; w1?: number; thick?: number; tip?: number; seg?: number; dark?: number; flat?: boolean };
const outward = (p: THREE.Vector3) => {
  const c = V(0, THREE.MathUtils.clamp(p.y, 0.35, 0.85), 0);
  const o = p.clone().sub(c); if (p.y < 0.2) o.y = 0; // below the head: point away from the body
  return o.lengthSq() < 1e-6 ? V(0, 0, -1) : o.normalize();
};
/** one clump of hair along the spline through `pts`: an elliptical tube, wide across the head and thin away from it,
 *  curled slightly around the head at its edges, tapering to a point over the last `tip` of its length. */
export const strandGeo = (pts: THREE.Vector3[], o: StrandOpts) => {
  const curve = new THREE.CatmullRomCurve3(pts, false, "centripetal");
  const N = o.seg ?? Math.max(10, Math.round(curve.getLength() / 0.05)), M = 10;
  const w1 = o.w1 ?? o.w0 * 0.8, th = o.thick ?? 0.38, tip = o.tip ?? 0.35, dark = o.dark ?? 0.62;
  const pos: number[] = [], col: number[] = [], idx: number[] = [];
  const frames = curve.computeFrenetFrames(N, false);
  for (let i = 0; i <= N; i++) {
    const t = i / N, p = curve.getPointAt(t), T = frames.tangents[i];
    let out = outward(p); out.addScaledVector(T, -out.dot(T)); if (out.lengthSq() < 1e-6) out = frames.normals[i].clone(); out.normalize();
    const side = new THREE.Vector3().crossVectors(T, out).normalize();
    const taper = (t < 0.08 ? 0.75 + (t / 0.08) * 0.25 : 1) * (t > 1 - tip ? Math.pow((1 - t) / tip, 0.75) : 1);
    const w = (o.w0 + (w1 - o.w0) * t) * Math.max(taper, 0.015), h = w * th;
    // shading: darker at the root (hair underneath), lighter mid-length, a touch darker at the tip
    const shade = 1 - dark * (1 - Math.min(1, t / 0.28)) * 0.55 - (t > 0.85 ? (t - 0.85) * 0.5 : 0);
    for (let k = 0; k < M; k++) {
      const th2 = (k / M) * Math.PI * 2, c = Math.cos(th2), s = Math.sin(th2);
      const curl = o.flat === false ? 0 : -c * c * w * 0.22; // the edges tuck in toward the head
      const q = p.clone().addScaledVector(side, (c * w) / 2).addScaledVector(out, (s * h) / 2 + curl);
      pos.push(q.x, q.y, q.z);
      const under = s < 0 ? 0.78 : 1; // the side against the head is darker
      col.push(shade * under, shade * under, shade * under);
    }
  }
  for (let i = 0; i < N; i++) for (let k = 0; k < M; k++) {
    const a = i * M + k, b = i * M + ((k + 1) % M), c = (i + 1) * M + k, d = (i + 1) * M + ((k + 1) % M);
    idx.push(a, c, b, b, c, d);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute("color", new THREE.Float32BufferAttribute(col, 3));
  g.setIndex(idx); g.computeVertexNormals();
  return g;
};

// ------------------------------------------------------------------------------------------------ materials
const hairMat = (color: string, rough = 0.42) => {
  const c = new THREE.Color(color);
  // very dark hair reads as a flat hole on screen: lift it a little so the shading and sheen show
  const l = c.getHSL({ h: 0, s: 0, l: 0 }).l; if (l < 0.06) c.setHSL(c.getHSL({ h: 0, s: 0, l: 0 }).h, c.getHSL({ h: 0, s: 0, l: 0 }).s, 0.06);
  return new THREE.MeshStandardMaterial({ color: c, roughness: rough, metalness: 0.05, vertexColors: true, side: THREE.DoubleSide });
};
const solid = (color: string, rough = 0.5) => new THREE.MeshStandardMaterial({ color, roughness: rough });
const darker = (color: string, k: number) => "#" + new THREE.Color(color).multiplyScalar(k).getHexString();

class Kit {
  readonly grp = new THREE.Group();
  readonly mat: THREE.MeshStandardMaterial;
  readonly under: THREE.MeshStandardMaterial;
  constructor(readonly color: string, rough = 0.42) { this.mat = hairMat(color, rough); this.under = hairMat(darker(color, 0.7), 0.6); }
  strand(pts: THREE.Vector3[], o: StrandOpts, m = this.mat) {
    const mesh = new THREE.Mesh(strandGeo(pts, o), m); mesh.castShadow = true; mesh.receiveShadow = true; this.grp.add(mesh); return mesh;
  }
  /** the smooth scalp layer: a lathe just outside the head. Full circle above `yAll`; below it down to `yBack`, only
   *  the back and sides (the face is left open between -open..+open degrees). */
  scalp(yAll = 0.92, yBack = 0.4, open = 62, out = 0.035) {
    const prof = (y0: number, y1: number) => {
      const p: THREE.Vector2[] = [];
      for (let k = 0; k <= 14; k++) { const y = y0 + ((y1 - y0) * k) / 14; p.push(new THREE.Vector2(headR(Math.min(y, 1.2)) + out, Math.min(y + (y > 1.15 ? out * 0.8 : 0), 1.2 + out))); }
      p.push(new THREE.Vector2(0, 1.2 + out));
      return p;
    };
    const m = this.under.clone(); m.vertexColors = false;
    const top = new THREE.Mesh(new THREE.LatheGeometry(prof(yAll, 1.2), 40), m); top.castShadow = true; this.grp.add(top);
    if (yBack < yAll) {
      const p: THREE.Vector2[] = []; for (let k = 0; k <= 10; k++) { const y = yBack + ((yAll - yBack) * k) / 10; p.push(new THREE.Vector2(headR(y) + out, y)); }
      const back = new THREE.Mesh(new THREE.LatheGeometry(p, 32, open * D, (360 - 2 * open) * D), m); back.castShadow = true; this.grp.add(back);
    }
  }
  add(geo: THREE.BufferGeometry, m: THREE.Material, p: [number, number, number], rot: [number, number, number] = [0, 0, 0], s: [number, number, number] = [1, 1, 1]) {
    const mesh = new THREE.Mesh(geo, m); mesh.position.set(...p); mesh.rotation.set(...rot); mesh.scale.set(...s); mesh.castShadow = true; this.grp.add(mesh); return mesh;
  }
}

// ------------------------------------------------------------------------------------------------ routing helpers
type Fall = {
  /** where it starts: on a part line (x offset of the part, z from front 0.45 to crown -0.3) or at the crown */
  root: THREE.Vector3;
  a: number; // angle round the head it falls past
  bottom: number; // height of the tip
  vol?: number; // how far it stands off the head
  wave?: number; wavelen?: number; phase?: number; // side-to-side waves below the ears
  curlEnd?: number; // the tip flicks outward (+) or under (-)
  front?: boolean; // goes in front of the shoulder instead of behind
  spreadX?: number; // how wide the hair hangs behind the back (max |x|)
};
/** the path of a long strand: from its root over the head, down past angle a, then behind the back (or over the chest) */
const fallPath = (f: Fall) => {
  const vol = f.vol ?? 0.08, pts: THREE.Vector3[] = [f.root];
  const sA = Math.sin(f.a * D);
  pts.push(S(f.a, 1.1, vol * 1.0 + 0.03), S(f.a, 0.92, vol * 1.1), S(f.a, 0.62, vol * 1.15));
  if (f.bottom >= 0.4) { pts.push(S(f.a, f.bottom, vol * 1.25)); return pts; }
  const spread = f.spreadX ?? 0.82;
  const lowX = f.front ? Math.sign(sA || 1) * (0.48 + Math.min(0.3, Math.abs(sA) * 0.25)) : THREE.MathUtils.clamp(sA * 1.05, -1, 1) * spread;
  const lowZ = f.front ? 0.64 + vol * 0.4 : -0.64 - vol * 0.5 - Math.max(0, Math.cos(f.a * D) + 0.3) * 0.0;
  // ease from beside the head to behind the back (or in front of the chest) above the shoulder line
  const mid = S(f.a, 0.34, vol * 1.25);
  pts.push(V((mid.x * 0.6 + lowX * 0.4), 0.34, f.front ? Math.max(mid.z, 0.3) : Math.min(mid.z, -0.1) * 0.5 + lowZ * 0.5));
  pts.push(V(lowX, 0.14, lowZ));
  const wave = f.wave ?? 0, wl = f.wavelen ?? 0.55, ph = f.phase ?? 0, n = Math.max(2, Math.ceil((0.14 - f.bottom) / 0.18));
  for (let k = 1; k <= n; k++) {
    const y = 0.14 - ((0.14 - f.bottom) * k) / n, w = Math.sin(((0.14 - y) / wl) * Math.PI * 2 + ph) * wave;
    const flick = k === n && f.curlEnd ? f.curlEnd : 0;
    const x = lowX + w * (f.front ? 0.6 : 1) + Math.sign(lowX || 1) * flick * 0.6;
    const z = lowZ + (f.front ? 1 : -1) * (Math.abs(w) * 0.25 + flick * 0.5) + (f.front ? 0.02 : -0.02) * k;
    pts.push(V(x, y, z));
  }
  return pts;
};
/** root on a part line: `partX` = x of the part; t 0 = front hairline, 1 = crown */
const partRoot = (partX: number, t: number, side: number) => V(partX + side * 0.03, 1.2 - t * 0.04 + 0.03, 0.42 - t * 0.72);

// ------------------------------------------------------------------------------------------------ the styles
export const buildHair3 = (style: Hair3Style, color: string): THREE.Group => {
  const k = new Kit(color);
  switch (style) {
    case "wavyLayers": { // long, soft waves to mid-back, middle part, face-framing layers over the front of the shoulders
      k.scalp(0.9, 0.3);
      longLayered(k, { partX: 0, bottom: -1.05, wave: 0.09, wavelen: 0.6, vol: 0.09, frontLocks: 2, frontBottom: -0.55, layers: true });
      break;
    }
    case "sideSwept": { // deep side part, long straight hair, a big sweep of bangs across the forehead
      k.scalp(0.9, 0.3);
      longLayered(k, { partX: 0.26, bottom: -1.25, wave: 0.03, wavelen: 0.9, vol: 0.07, frontLocks: 1, frontBottom: -0.8, layers: false });
      // the sweep: long locks from the part, over the forehead above the brows, round past the far temple and down
      for (let i = 0; i < 7; i++) {
        const o = 0.05 + i * 0.012, lift = i * 0.03;
        k.strand([V(0.26, 1.23, 0.36 - i * 0.1), S(28 - i * 6, 1.12 + lift * 0.5, o), S(-8 - i * 4, 0.98 + lift, o + 0.02), S(-45 - i * 6, 0.93 + lift, o + 0.04),
          S(-75 - i * 8, 0.78 + lift, o + 0.07), S(-90 - i * 10, 0.5, 0.1 + i * 0.01)], { w0: 0.26, w1: 0.24, thick: 0.34, tip: 0.3 });
      }
      break;
    }
    case "curlyBun": { // hair pulled up into a big curly bun on top, curly tendrils at the temples and nape
      k.scalp(0.98, 0.25, 58, 0.03);
      // smooth pulled-up strands from the hairline to the bun
      const bun = V(0, 1.48, -0.16);
      for (let i = 0; i < 22; i++) {
        const a = -180 + (i / 22) * 360 + 8;
        if (Math.abs(a) < 50) { // front: from the hairline straight up
          k.strand([S(a, 1.03, 0.02), S(a, 1.14, 0.045), bun.clone().add(V(Math.sin(a * D) * 0.12, -0.05, 0.1))], { w0: 0.26, w1: 0.2, thick: 0.25, tip: 0.15, dark: 0.1 });
        } else k.strand([S(a, 0.45, 0.03), S(a, 0.8, 0.045), S(a, 1.08, 0.05), bun.clone().add(V(Math.sin(a * D) * 0.14, -0.06, Math.cos(a * D) * 0.1))], { w0: 0.3, w1: 0.22, thick: 0.25, tip: 0.15 });
      }
      k.add(new THREE.TorusGeometry(0.2, 0.05, 8, 20), solid(darker(color, 0.5)), [0, 1.36, -0.13], [Math.PI / 2 + 0.25, 0, 0]);
      // the bun: a cloud of looped curls
      for (let i = 0; i < 34; i++) {
        const u = (i + 0.5) / 34, ph = Math.acos(1 - 2 * u) * 0.75, th = i * 2.399;
        const c = bun.clone().add(V(Math.sin(ph) * Math.cos(th) * 0.4, Math.cos(ph) * 0.3 + 0.12, Math.sin(ph) * Math.sin(th) * 0.38));
        curl(k, c, 0.12 + jit(i, 1) * 0.025, th, 0.095);
      }
      // tendrils: spiral ringlets in front of the ears and at the nape
      for (const sx of [-1, 1]) {
        ringlet(k, V(sx * 0.6, 1.0, 0.3), 0.5, 0.06, sx);
        ringlet(k, V(sx * 0.6, 0.9, 0.12), 0.42, 0.065, sx);
      }
      for (let i = 0; i < 4; i++) ringlet(k, V(-0.3 + i * 0.2, 0.42, -0.6), 0.32, 0.06, i % 2 ? 1 : -1);
      break;
    }
    case "crimpLong": { // big, long hair in tight zig-zag waves, lots of volume, middle part
      k.scalp(0.9, 0.3);
      longLayered(k, { partX: 0, bottom: -1.15, wave: 0.1, wavelen: 0.26, vol: 0.14, frontLocks: 2, frontBottom: -0.6, layers: true, sharp: true, spread: 0.95 });
      break;
    }
    case "softBob": { // chin-length bob, curled under at the ends, side part, a soft swoop over the forehead
      k.scalp(0.9, 0.22, 55);
      for (let i = 0; i < 34; i++) {
        const a = -180 + (i / 34) * 360 + 5;
        if (Math.abs(a) < 52) continue;
        const sideN = Math.sign(Math.sin(a * D)) || 1, t = Math.min(1, Math.abs(a) / 180);
        const root = partRoot(0.2, t, sideN);
        const back = Math.abs(a) > 110, vol = 0.075 + jit(i, 1) * 0.015;
        const end = back ? 0.16 : 0.22 + (1 - t) * 0.06;
        const p1 = S(a, 1.08, vol * 0.8), p2 = S(a, 0.8, vol * 1.1), p3 = S(a, 0.42, vol * 1.35), p4 = S(a, end, vol * 1.3);
        const under = S(a, end + 0.02, vol * 0.2);                         // curl the end under, toward the neck
        k.strand([root, p1, p2, p3, p4, V(under.x * 0.97, end + 0.03, under.z * 0.97)], { w0: 0.24, w1: 0.26, thick: 0.3, tip: 0.18 });
      }
      for (let i = 0; i < 5; i++) {                                           // the swoop
        const z0 = 0.38 - i * 0.1;
        k.strand([V(0.19, 1.22, z0), V(0.0, 1.15 - i * 0.015, 0.56 - i * 0.05), V(-0.3, 0.98 - i * 0.02, 0.6 - i * 0.08), V(-0.6, 0.82 - i * 0.04, 0.32 - i * 0.1)], { w0: 0.26, w1: 0.24, thick: 0.35, tip: 0.25 });
      }
      for (let i = 0; i < 3; i++) k.strand([V(0.21, 1.22, 0.36 - i * 0.12), S(55 + i * 10, 1.06, 0.1), S(60 + i * 8, 0.6, 0.13), S(58 + i * 8, 0.24, 0.12)], { w0: 0.26, w1: 0.28, thick: 0.32, tip: 0.2 });
      break;
    }
    case "bangsLong": { // long straight hair with full, slightly wispy bangs
      k.scalp(0.9, 0.3);
      longLayered(k, { partX: 0, bottom: -1.2, wave: 0.02, wavelen: 1, vol: 0.08, frontLocks: 1, frontBottom: -0.7, layers: false });
      for (let i = 0; i < 9; i++) {
        const x = -0.4 + i * 0.1, z0 = Math.sqrt(Math.max(0, 0.36 - x * x));
        k.strand([V(x * 0.3, 1.21, -0.05), V(x * 0.8, 1.17, 0.36), V(x * 1.02, 1.06, z0 + 0.06), V(x * 1.05 + jit(i, 2) * 0.03, 0.9 + jit(i, 3) * 0.03, z0 + 0.07)], { w0: 0.15, w1: 0.13, thick: 0.4, tip: 0.35 });
      }
      break;
    }

    // ---------------------------------------------------------------------------------------------- boys
    case "twists": { // short twists / starter locs falling all round, a little over the forehead
      k.scalp(0.9, 0.38, 60, 0.03);
      for (let ring = 0; ring < 3; ring++) {
        const n = [12, 16, 20][ring], y0 = [1.2, 1.12, 0.98][ring];
        for (let i = 0; i < n; i++) {
          const a = -180 + ((i + (ring % 2) * 0.5) / n) * 360;
          const frontish = Math.abs(a) < 55;
          const len = frontish ? 0.28 + jit(i, ring) * 0.06 : 0.42 + jit(i, ring + 3) * 0.08 + (Math.abs(a) > 120 ? 0.08 : 0);
          const r0 = ring === 0 ? S(a, 1.2, 0.02).multiply(V(0.5, 1, 0.5)).add(V(0, 0.02, 0)) : S(a, y0, 0.03);
          const dir = S(a, y0 - 0.2, 0.18 + ring * 0.02).sub(r0).normalize();
          const end = r0.clone().addScaledVector(dir, 0.12).add(V(0, -len, 0)).add(V(Math.sin(a * D) * 0.06, 0, Math.cos(a * D) * 0.06));
          if (frontish) end.y = Math.max(end.y, 0.9);
          twist(k, [r0, r0.clone().addScaledVector(dir, 0.14), end], 0.07);
        }
      }
      break;
    }
    case "animeMessy": { // full, messy layered hair: pointed clumps out at every angle, a choppy fringe
      k.scalp(0.86, 0.35, 58, 0.04);
      for (let i = 0; i < 30; i++) {
        const a = -180 + (i / 30) * 360 + jit(i, 1) * 8, ring = i % 3;
        if (Math.abs(a) < 40 && ring !== 2) continue;
        const y0 = 1.2 - ring * 0.08, root = S(a, y0, 0.03).multiplyScalar(ring === 0 ? 0.6 : 1); root.y = y0;
        const outP = S(a, 1.0 - ring * 0.12, 0.2 + jit(i, 2) * 0.08), tipP = S(a + jit(i, 3) * 25, 0.72 - ring * 0.14 + jit(i, 4) * 0.1, 0.24 + jit(i, 5) * 0.08);
        if (Math.abs(a) < 60) tipP.y = Math.max(tipP.y, 0.9);
        k.strand([root, outP, tipP], { w0: 0.3, w1: 0.24, thick: 0.4, tip: 0.55 });
      }
      fringe(k, 7, 0.86, 0.32, 0.9);
      break;
    }
    case "wolfMullet": { // shaggy, choppy crown, short at the sides, long pointed layers down the nape
      k.scalp(0.86, 0.2, 58, 0.04);
      for (let i = 0; i < 24; i++) {
        const a = -180 + (i / 24) * 360 + 7.5;
        if (Math.abs(a) < 48) continue;
        const back = Math.abs(a) > 115, root = S(a, 1.2, 0.02).multiply(V(0.4, 1, 0.4)); root.y = 1.22;
        const pts = [root, S(a, 1.1, 0.14), S(a, 0.86, 0.15)];
        if (back) pts.push(S(a, 0.45, 0.12), V(Math.sin(a * D) * 0.5, 0.1 + jit(i, 2) * 0.05, -0.62 - jit(i, 3) * 0.04));
        else pts.push(S(a + Math.sign(a) * 12, 0.62 + jit(i, 2) * 0.08, 0.2));
        k.strand(pts, { w0: 0.32, w1: 0.24, thick: 0.38, tip: 0.45 });
      }
      for (let i = 0; i < 8; i++) { const a = -150 + i * 43; k.strand([S(a, 1.2, 0.01).multiply(V(0.3, 1, 0.3)).add(V(0, 0.04, 0)), S(a, 1.28, 0.12), S(a + 20, 1.18, 0.26)], { w0: 0.26, w1: 0.2, thick: 0.4, tip: 0.6 }); }
      fringe(k, 6, 0.88, 0.3, 0.86);
      break;
    }
    case "spikyAnime": { // big gravity-defying spikes up and back, a few over the forehead
      k.scalp(0.86, 0.4, 58, 0.04);
      for (let i = 0; i < 16; i++) {
        const a = -180 + (i / 16) * 360 + 11, ring = i % 2;
        const root = S(a, 1.1 - ring * 0.12, 0.02);
        const tipP = S(a + jit(i, 1) * 20, 1.3 + (1 - ring) * 0.15 + jit(i, 2) * 0.1, 0.45 + jit(i, 3) * 0.12);
        k.strand([root, S(a, 1.18 - ring * 0.1, 0.16), tipP], { w0: 0.38, w1: 0.3, thick: 0.45, tip: 0.7 });
      }
      for (let i = 0; i < 5; i++) { const a = -50 + i * 25; k.strand([S(a, 1.18, 0.02), S(a, 1.36, 0.12), S(a + jit(i, 4) * 15, 1.56 + jit(i, 5) * 0.1, 0.12)], { w0: 0.38, w1: 0.3, thick: 0.45, tip: 0.7 }); }
      fringe(k, 5, 0.9, 0.3, 0.92);
      break;
    }
    case "slickSoft": { // slicked back but soft: smooth clumps combed back, a couple falling loose at the front
      k.scalp(0.84, 0.35, 58, 0.035);
      for (let i = 0; i < 11; i++) {
        const x = -0.5 + i * 0.1, zf = Math.sqrt(Math.max(0.02, 0.33 - x * x * 0.9));
        k.strand([V(x * 0.95, 0.97, zf + 0.04), V(x * 1.02, 1.18, zf * 0.6), V(x * 1.0, 1.28, -0.05), V(x * 1.02, 1.14, -0.5), V(x * 0.95, 0.85, -0.66)], { w0: 0.16, w1: 0.16, thick: 0.45, tip: 0.25 }, k.mat);
      }
      for (const sx of [-1, 1]) for (let i = 0; i < 3; i++) k.strand([S(sx * (62 + i * 12), 0.98, 0.04), S(sx * (90 + i * 15), 1.0, 0.07), S(sx * (125 + i * 12), 0.88, 0.07)], { w0: 0.18, w1: 0.16, thick: 0.4, tip: 0.3 });
      k.strand([V(0.12, 1.2, 0.3), V(0.16, 1.05, 0.62), V(0.2, 0.9, 0.66)], { w0: 0.1, thick: 0.5, tip: 0.5 });
      break;
    }
    case "middleWavy": { // middle part, curtains that fall in soft waves to the jaw, full at the back
      k.scalp(0.88, 0.25, 55, 0.04);
      for (let i = 0; i < 22; i++) {
        const a = -180 + (i / 22) * 360 + 8;
        if (Math.abs(a) < 30) continue;
        const sideN = Math.sign(Math.sin(a * D)) || 1, t = Math.min(1, Math.abs(a) / 180), root = partRoot(0, t, sideN);
        const vol = 0.11, back = Math.abs(a) > 110;
        const end = back ? 0.2 : (Math.abs(a) < 60 ? 0.55 : 0.32);
        const wv = (y: number) => Math.sin(y * 9 + i) * 0.03;
        const pts = [root, S(a, 1.1, vol * 0.8), S(a + sideN * (Math.abs(a) < 60 ? 22 : 0), 0.85, vol * 1.15)];
        pts.push(S(a + sideN * (Math.abs(a) < 60 ? 32 : 4) + wv(0.6) * 200, 0.6, vol * 1.3));
        pts.push(S(a + sideN * (Math.abs(a) < 60 ? 38 : 8), end, vol * 1.25 + 0.02));
        k.strand(pts, { w0: 0.26, w1: 0.24, thick: 0.35, tip: 0.35 });
      }
      break;
    }
    case "emoFringe": { // a long, heavy side fringe sweeping down across one eye, choppy layers, short at the nape
      k.scalp(0.86, 0.3, 58, 0.04);
      for (let i = 0; i < 20; i++) {
        const a = -180 + (i / 20) * 360 + 9;
        if (Math.abs(a) < 50) continue;
        const root = S(a, 1.2, 0.02).multiply(V(0.45, 1, 0.45)); root.y = 1.22;
        k.strand([root, S(a, 1.08, 0.13), S(a, 0.82, 0.14), S(a + Math.sign(a) * 10, 0.5 + jit(i, 1) * 0.08, 0.12)], { w0: 0.3, w1: 0.24, thick: 0.36, tip: 0.45 });
      }
      for (let i = 0; i < 7; i++) {
        const z0 = 0.35 - i * 0.1;
        k.strand([V(-0.2, 1.22, z0), V(0.0, 1.14 - i * 0.01, 0.56 - i * 0.04), V(0.22, 0.92 - i * 0.03, 0.66 - i * 0.04), V(0.42 + i * 0.03, 0.66 - i * 0.02, 0.5 - i * 0.07)], { w0: 0.22, w1: 0.2, thick: 0.4, tip: 0.4 });
      }
      break;
    }
  }
  return k.grp;
};

// ------------------------------------------------------------------------------------------------ style parts
type Long = { partX: number; bottom: number; wave: number; wavelen: number; vol: number; frontLocks: number; frontBottom: number; layers: boolean; sharp?: boolean; spread?: number };
/** long hair from a part: an under layer and an outer layer of clumps all round the back and sides, plus face-framing
 *  locks that fall in front of the shoulders */
const longLayered = (k: Kit, o: Long) => {
  const n = 22;
  for (const layer of o.layers ? [0, 1] : [1]) {
    for (let i = 0; i < n; i++) {
      const a = -180 + ((i + layer * 0.5) / n) * 360;
      if (Math.abs(a) < 58) continue; // the face
      const sideN = Math.sign(Math.sin(a * D)) || 1, t = Math.min(1, Math.abs(a) / 180);
      const root = layer ? partRoot(o.partX, t, sideN) : S(a, 1.0, 0.02);
      // V-shaped hem: longest at the centre back, shorter at the sides; the under layer is a little shorter
      const hem = o.bottom + (1 - t) * 0.35 - (layer ? 0 : -0.12) + jit(i, layer + 7) * 0.08;
      const path = fallPath({ root, a, bottom: hem, vol: o.vol * (layer ? 1 : 0.55), wave: o.wave, wavelen: o.wavelen, phase: i * 1.3 + layer, curlEnd: 0.05, spreadX: o.spread });
      k.strand(path, { w0: layer ? 0.3 : 0.32, w1: 0.26, thick: 0.34, tip: 0.3, seg: o.sharp ? 70 : undefined, dark: layer ? 0.55 : 0.4 }, layer ? k.mat : k.under);
    }
  }
  // face-framing locks: from the part, past the cheek (outside the face), then in front of the shoulder
  for (const sx of [-1, 1]) for (let j = 0; j < o.frontLocks; j++) {
    const a = sx * (64 + j * 10);
    const root = partRoot(o.partX, 0.06 + j * 0.06, sx);
    k.strand(fallPath({ root, a, bottom: o.frontBottom - j * 0.15, vol: o.vol * 1.05, wave: o.wave * 0.8, wavelen: o.wavelen, phase: j, front: true, curlEnd: 0.04 }), { w0: 0.28, w1: 0.24, thick: 0.34, tip: 0.35 });
  }
};
/** one looped curl (a short helix) centred at c */
const curl = (k: Kit, c: THREE.Vector3, r: number, rot: number, w: number) => {
  const pts: THREE.Vector3[] = [];
  for (let s = 0; s <= 10; s++) { const t = (s / 10) * Math.PI * 1.7 + rot; pts.push(c.clone().add(V(Math.cos(t) * r, Math.sin(t) * r * 0.8, Math.sin(t * 0.5) * r * 0.5))); }
  k.strand(pts, { w0: w, w1: w * 0.9, thick: 0.6, tip: 0.3, flat: false });
};
/** a hanging spiral ringlet from `top`, `len` long */
const ringlet = (k: Kit, top: THREE.Vector3, len: number, r: number, sx: number) => {
  const pts: THREE.Vector3[] = [];
  for (let s = 0; s <= 16; s++) { const t = s / 16, ang = t * Math.PI * 5; pts.push(top.clone().add(V(Math.cos(ang) * r * sx * 0.8 + sx * t * 0.02, -t * len, Math.sin(ang) * r * 0.8))); }
  k.strand(pts, { w0: 0.08, w1: 0.06, thick: 0.7, tip: 0.25, flat: false, seg: 60 });
};
/** a twist / starter loc: a rope with a spiral groove, slightly thicker at the tip */
const twist = (k: Kit, pts: THREE.Vector3[], r: number) => {
  const curve = new THREE.CatmullRomCurve3(pts), N = 24, M = 8, pos: number[] = [], col: number[] = [], idx: number[] = [];
  const fr = curve.computeFrenetFrames(N, false);
  for (let i = 0; i <= N; i++) {
    const t = i / N, p = curve.getPointAt(t);
    const rad = r * (0.8 + t * 0.25) * (t > 0.92 ? 0.6 + ((1 - t) / 0.08) * 0.4 : 1);
    for (let j = 0; j < M; j++) {
      const a = (j / M) * Math.PI * 2, groove = 1 - 0.18 * Math.max(0, Math.cos(a * 2 - t * 26));
      const q = p.clone().addScaledVector(fr.normals[i], Math.cos(a) * rad * groove).addScaledVector(fr.binormals[i], Math.sin(a) * rad * groove);
      pos.push(q.x, q.y, q.z); const sh = (0.7 + 0.3 * Math.min(1, t / 0.3)) * (0.85 + 0.15 * groove); col.push(sh, sh, sh);
    }
  }
  for (let i = 0; i < N; i++) for (let j = 0; j < M; j++) { const a = i * M + j, b = i * M + ((j + 1) % M), c = (i + 1) * M + j, d = (i + 1) * M + ((j + 1) % M); idx.push(a, c, b, b, c, d); }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(col, 3)); g.setIndex(idx); g.computeVertexNormals();
  const m = new THREE.Mesh(g, k.mat); m.castShadow = true; k.grp.add(m);
};
/** a choppy fringe of pointed clumps over the forehead, ending at `low` (keep >= 0.86 to stay above the eyes) */
const fringe = (k: Kit, n: number, low: number, span: number, out: number) => {
  for (let i = 0; i < n; i++) {
    const x = -span + (i / (n - 1)) * span * 2, zf = Math.sqrt(Math.max(0, 0.36 - x * x));
    const tipY = low + Math.abs(jit(i, 9)) * 0.08;
    k.strand([V(x * 0.4, 1.22, 0.0), V(x * 0.85, 1.2, zf * 0.75), V(x * 1.05, 1.06, zf + 0.09), V(x * 1.1 + jit(i, 8) * 0.06, tipY, zf + 0.05 + (out - 0.86) * 0.1)], { w0: 0.22, w1: 0.2, thick: 0.4, tip: 0.5 });
  }
};
