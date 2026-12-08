// Hairstyles made in Blender (zaiyh, 2026-12-08: "make the hairstyles in Blender, keep our engine the same").
// scripts/blender/hair_samples.py grows the strands and writes public/hair/<style>.bin; CanvasHost loads them before
// the engine starts, and buildFlowHair uses them in place of the code-built hair for those styles. Until they are
// loaded (or for a style with no file), the engine's own FlowHair is used, so nothing else changes.
// Strands are drawn as thin three-sided tubes in engine head space, coloured root to tip from the cast's hair colour.
import * as THREE from "three";

type Strands = { counts: Uint16Array; pos: Int16Array; rad: Uint8Array; shade: Uint8Array; scalp?: { cols: number; rows: number; pos: Int16Array } };
const CACHE = new Map<string, Strands>();
let loading: Promise<void> | null = null;

const parse = (buf: ArrayBuffer): Strands => {
  const dv = new DataView(buf);
  if (String.fromCharCode(dv.getUint8(0), dv.getUint8(1), dv.getUint8(2), dv.getUint8(3)) !== "RIH1") throw new Error("not a hair file");
  const ns = dv.getUint32(4, true), np = dv.getUint32(8, true);
  let o = 12;
  const counts = new Uint16Array(buf.slice(o, o + ns * 2)); o += ns * 2;
  const pos = new Int16Array(buf.slice(o, o + np * 6)); o += np * 6;
  const rad = new Uint8Array(buf, o, np); o += np;
  const shade = new Uint8Array(buf, o, ns); o += ns;
  if (o % 2) o++;
  let scalp: Strands["scalp"];
  if (o + 4 <= buf.byteLength) {
    const cols = dv.getUint16(o, true), rows = dv.getUint16(o + 2, true); o += 4;
    scalp = { cols, rows, pos: new Int16Array(buf.slice(o, o + cols * rows * 6)) };
  }
  return { counts, pos, rad, shade, scalp };
};

/** load every Blender hairstyle listed in <base>/index.json (once; later calls share the same promise) */
export const loadBlenderHair = (base: string): Promise<void> => {
  loading ??= (async () => {
    const res = await fetch(`${base}/index.json`);
    if (!res.ok) return;
    const { styles } = (await res.json()) as { styles: string[] };
    await Promise.all(styles.map(async (s) => {
      const r = await fetch(`${base}/${s}.bin`);
      if (r.ok) CACHE.set(s, parse(await r.arrayBuffer()));
    }));
  })().catch((e) => { console.error("[hair] Blender hair not loaded:", e); });
  return loading;
};

export const hasBlenderHair = (style: string) => CACHE.has(style);

const GEO = new Map<string, THREE.BufferGeometry>();

/** add the scalp under the roots, in the roots' colour, so no skin shows between strands */
const withScalp = (g: THREE.BufferGeometry, sc: NonNullable<Strands["scalp"]>, color: THREE.Color) => {
  const s = new THREE.BufferGeometry(), n = sc.cols * sc.rows, p = new Float32Array(n * 3), c = new Float32Array(n * 3), idx: number[] = [];
  for (let i = 0; i < n * 3; i++) p[i] = sc.pos[i] / 8000;
  for (let i = 0; i < n; i++) { c[i * 3] = color.r * 0.85; c[i * 3 + 1] = color.g * 0.85; c[i * 3 + 2] = color.b * 0.85; }
  for (let j = 0; j < sc.cols; j++) for (let k = 0; k < sc.rows - 1; k++) {
    const j2 = (j + 1) % sc.cols, a = j * sc.rows + k, b = j2 * sc.rows + k;
    idx.push(a, b, b + 1, a, b + 1, a + 1);
  }
  s.setAttribute("position", new THREE.BufferAttribute(p, 3));
  s.setAttribute("color", new THREE.BufferAttribute(c, 3));
  s.setIndex(idx);
  s.computeVertexNormals();
  const off = g.getAttribute("position").count, gi = g.getIndex()!.array as Uint32Array, si = s.getIndex()!.array;
  const m = new THREE.BufferGeometry();
  for (const name of ["position", "normal", "color"]) {
    const A = g.getAttribute(name).array as Float32Array, B = s.getAttribute(name).array as Float32Array, C = new Float32Array(A.length + B.length);
    C.set(A); C.set(B, A.length); m.setAttribute(name, new THREE.BufferAttribute(C, 3));
  }
  const I = new Uint32Array(gi.length + si.length);
  I.set(gi); for (let i = 0; i < si.length; i++) I[gi.length + i] = si[i] + off;
  m.setIndex(new THREE.BufferAttribute(I, 1));
  return m;
};

/** the strands as one mesh of three-sided tubes; colours: roots darker, tips lighter (or the cast's tip colour) */
export const blenderHairMesh = (style: string, color: string, tips?: string): THREE.Mesh => {
  const d = CACHE.get(style)!;
  const key = `${style}|${color}|${tips ?? ""}`;
  let g = GEO.get(key);
  if (!g) {
    const base = new THREE.Color(color), root = base.clone().multiplyScalar(0.62);
    const tip = tips ? new THREE.Color(tips) : base.clone().lerp(new THREE.Color("#ffffff"), 0.08).multiplyScalar(1.12);
    const np = d.rad.length, pos = new Float32Array(np * 9), nor = new Float32Array(np * 9), col = new Float32Array(np * 9);
    const idx: number[] = [];
    const P = (i: number) => new THREE.Vector3(d.pos[i * 3] / 8000, d.pos[i * 3 + 1] / 8000, d.pos[i * 3 + 2] / 8000);
    const t = new THREE.Vector3(), n = new THREE.Vector3(), bn = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0), c = new THREE.Color();
    let p0 = 0;
    for (let s = 0; s < d.counts.length; s++) {
      const cnt = d.counts[s], sh = 0.82 + (d.shade[s] / 255) * 0.36;
      n.set(0, 0, 0);
      for (let k = 0; k < cnt; k++) {
        const i = p0 + k, p = P(i);
        t.copy(P(Math.min(i + 1, p0 + cnt - 1))).sub(P(Math.max(i - 1, p0))).normalize();
        if (k === 0) { n.crossVectors(t, Math.abs(t.y) > 0.9 ? new THREE.Vector3(1, 0, 0) : up).normalize(); }
        else { n.addScaledVector(t, -n.dot(t)).normalize(); } // parallel transport keeps the tube from twisting
        bn.crossVectors(t, n);
        const r = d.rad[i] / 20000, f = k / (cnt - 1);
        c.copy(root).lerp(tip, Math.min(1, Math.pow(f, 0.8) * 1.15)).multiplyScalar(sh);
        for (let j = 0; j < 3; j++) {
          const a = (j / 3) * Math.PI * 2, ca = Math.cos(a), sa = Math.sin(a), v = (i * 3 + j) * 3;
          const ox = n.x * ca + bn.x * sa, oy = n.y * ca + bn.y * sa, oz = n.z * ca + bn.z * sa;
          pos[v] = p.x + ox * r; pos[v + 1] = p.y + oy * r; pos[v + 2] = p.z + oz * r;
          nor[v] = ox; nor[v + 1] = oy; nor[v + 2] = oz;
          col[v] = c.r; col[v + 1] = c.g; col[v + 2] = c.b;
          if (k < cnt - 1) {
            const a0 = i * 3 + j, a1 = i * 3 + (j + 1) % 3, b0 = a0 + 3, b1 = a1 + 3;
            idx.push(a0, b0, a1, a1, b0, b1);
          }
        }
      }
      p0 += cnt;
    }
    g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.BufferAttribute(pos, 3));
    g.setAttribute("normal", new THREE.BufferAttribute(nor, 3));
    g.setAttribute("color", new THREE.BufferAttribute(col, 3));
    g.setIndex(new THREE.BufferAttribute(new Uint32Array(idx), 1));
    if (d.scalp && d.scalp.cols > 0) g = withScalp(g, d.scalp, root);
    g.computeBoundingSphere();
    GEO.set(key, g);
  }
  const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.5, metalness: 0, side: THREE.DoubleSide }));
  m.castShadow = true; m.receiveShadow = true;
  m.userData.flowHair = true;
  m.userData.blenderHair = style;
  return m;
};
