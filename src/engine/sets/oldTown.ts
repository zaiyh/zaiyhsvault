// "oldTown" (added 2026-12-04 for "shadows"): a densely dressed small-town street, built for close inspection.
// Layout (exterior, the far scenery at -Z): a paved sidewalk for the actors (clear for about 7 studs around the origin),
// a stone kerb with gutter and drains, a cobbled road with puddles that catch the lamps, a far sidewalk, then a row of
// narrow two- and three-storey houses (plaster or brick, framed windows, sills, shutters, flower boxes, drainpipes,
// tiled roofs, chimneys), a bakery and a bus stop. Behind: the church tower, rooftops, and the hill.
// Params: night, seed, porch (the actors stand on Dex's porch instead: a house front right behind them, porch roof,
// steps, rail and lamp), hill (default true), church (default true), wet (0..1 puddles, default 0.5),
// clouds (number of fluffy cumulus clouds over the rooftops in daylight, default 6; none at night).
// Street lamps are not part of the set: place them with the "streetLamps" effect so the story can switch them off.
import * as THREE from "three";
import { makeRng, type Rng } from "../tex/pocRng";

export type OldTownParams = { night?: boolean; seed?: number; porch?: boolean; hill?: boolean; church?: boolean; wet?: number; clouds?: number };

// ---------------------------------------------------------------- kit
const geo = new Map<string, THREE.BoxGeometry>();
const BOX = (w: number, h: number, d: number) => { const k = `${w},${h},${d}`; let g = geo.get(k); if (!g) geo.set(k, (g = new THREE.BoxGeometry(w, h, d))); return g; };
const M = (color: string, rough = 0.85, metal = 0) => new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: metal });
const shade = (hex: string, k: number) => "#" + new THREE.Color(hex).multiplyScalar(k).getHexString();
/** box with its base at y */
const box = (p: THREE.Object3D, w: number, h: number, d: number, m: THREE.Material | THREE.Material[], x: number, y: number, z: number, ry = 0) => {
  const o = new THREE.Mesh(BOX(w, h, d), m); o.position.set(x, y + h / 2, z); o.rotation.y = ry; o.castShadow = true; o.receiveShadow = true; p.add(o); return o;
};
const cyl = (p: THREE.Object3D, r0: number, r1: number, h: number, m: THREE.Material, x: number, y: number, z: number, seg = 10) => {
  const o = new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), m); o.position.set(x, y + h / 2, z); o.castShadow = true; o.receiveShadow = true; p.add(o); return o;
};
const group = (p: THREE.Object3D, x = 0, z = 0, ry = 0) => { const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = ry; p.add(g); return g; };
const mk = (w: number, h: number) => { const c = document.createElement("canvas"); c.width = w; c.height = h; return { c, g: c.getContext("2d")! }; };
const tex = (c: HTMLCanvasElement, repeat: [number, number], srgb = true) => {
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...repeat); t.anisotropy = 8;
  if (srgb) t.colorSpace = THREE.SRGBColorSpace; return t;
};
const jitter = (hex: string, r: Rng, amt: number) => shade(hex, 1 - amt + r() * amt * 2);
const speck = (g: CanvasRenderingContext2D, w: number, h: number, r: Rng, n: number, a: number) => {
  for (let i = 0; i < n; i++) { g.fillStyle = r() < 0.55 ? `rgba(0,0,0,${a * (0.5 + r())})` : `rgba(255,255,255,${a * 0.7 * r()})`; const s = 1 + r() * 2.5; g.fillRect(r() * w, r() * h, s, s); }
};
const blot = (g: CanvasRenderingContext2D, x: number, y: number, rx: number, ry: number, color: string) => {
  const gr = g.createRadialGradient(x, y, 0, x, y, Math.max(rx, ry)); gr.addColorStop(0, color); gr.addColorStop(1, "rgba(0,0,0,0)");
  g.fillStyle = gr; g.save(); g.translate(x, y); g.scale(1, ry / rx); g.beginPath(); g.arc(0, 0, rx, 0, Math.PI * 2); g.restore(); g.fill();
};
const crack = (g: CanvasRenderingContext2D, x: number, y: number, len: number, r: Rng) => {
  g.beginPath(); g.moveTo(x, y); let a = r() * Math.PI * 2;
  for (let i = 0; i < 6; i++) { a += (r() - 0.5) * 1.2; x += Math.cos(a) * len / 6; y += Math.sin(a) * len / 6; g.lineTo(x, y); }
  g.stroke();
};
/** colour, bump and roughness canvases drawn together, so joints are dark, low and rough at the same place */
type Layers = { col: CanvasRenderingContext2D; bump: CanvasRenderingContext2D; rough: CanvasRenderingContext2D; cc: HTMLCanvasElement; bc: HTMLCanvasElement; rc: HTMLCanvasElement };
const layers = (S: number): Layers => {
  const a = mk(S, S), b = mk(S, S), c = mk(S, S);
  return { col: a.g, bump: b.g, rough: c.g, cc: a.c, bc: b.c, rc: c.c };
};
const material = (L: Layers, repeat: [number, number], bumpScale: number) => new THREE.MeshStandardMaterial({
  map: tex(L.cc, repeat), bumpMap: tex(L.bc, repeat, false), bumpScale, roughnessMap: tex(L.rc, repeat, false), roughness: 1,
});

// ---------------------------------------------------------------- surfaces
/** sidewalk slabs (one canvas = 8 x 8 studs): running bond, worn, cracked, grimy joints, moss, gum, fallen leaves */
const paversMat = (seed: number) => {
  const S = 1024, L = layers(S), r = makeRng(seed), u = S / 8;
  L.col.fillStyle = "#4a4640"; L.col.fillRect(0, 0, S, S);
  L.bump.fillStyle = "#202020"; L.bump.fillRect(0, 0, S, S);
  L.rough.fillStyle = "#f0f0f0"; L.rough.fillRect(0, 0, S, S);
  for (let row = 0; row < 4; row++) {
    const off = row % 2 ? u : 0;
    for (let k = -1; k < 4; k++) {
      const x = k * 2 * u + off, y = row * 2 * u, j = 5;
      const base = jitter("#aaa59b", r, 0.07);
      L.col.fillStyle = base; L.col.fillRect(x + j, y + j, 2 * u - 2 * j, 2 * u - 2 * j);
      const sh = L.col.createLinearGradient(x, y, x + 2 * u, y + 2 * u); sh.addColorStop(0, "rgba(255,255,255,0.07)"); sh.addColorStop(1, "rgba(0,0,0,0.08)");
      L.col.fillStyle = sh; L.col.fillRect(x + j, y + j, 2 * u - 2 * j, 2 * u - 2 * j);
      L.bump.fillStyle = `rgb(${200 + r() * 30 | 0},${200 + r() * 30 | 0},${200 + r() * 30 | 0})`; L.bump.fillRect(x + j, y + j, 2 * u - 2 * j, 2 * u - 2 * j);
      // chipped corners
      if (r() < 0.35) { const cx = x + j + (r() < 0.5 ? 0 : 2 * u - 2 * j), cy = y + j + (r() < 0.5 ? 0 : 2 * u - 2 * j); L.col.fillStyle = "#5a554c"; L.col.beginPath(); L.col.arc(cx, cy, 8 + r() * 10, 0, Math.PI * 2); L.col.fill(); L.bump.fillStyle = "#606060"; L.bump.beginPath(); L.bump.arc(cx, cy, 8 + r() * 10, 0, Math.PI * 2); L.bump.fill(); }
      for (let i = 0; i < 4; i++) blot(L.col, x + r() * 2 * u, y + r() * 2 * u, 20 + r() * 50, 14 + r() * 30, `rgba(40,34,28,${0.05 + r() * 0.08})`);
      if (r() < 0.3) { L.col.strokeStyle = "rgba(40,36,30,0.55)"; L.col.lineWidth = 1.6; L.bump.strokeStyle = "#404040"; L.bump.lineWidth = 2.5; const cx = x + u * (0.3 + r() * 1.4), cy = y + u * (0.3 + r() * 1.4), len = 60 + r() * 120; const s = r(); crack(L.col, cx, cy, len, makeRng(seed + Math.floor(s * 1e6))); crack(L.bump, cx, cy, len, makeRng(seed + Math.floor(s * 1e6))); }
    }
  }
  // moss in some joints, chewing gum, leaves and a few grit specks
  for (let i = 0; i < 140; i++) { const onRow = r() < 0.5, p = r() * S, q = Math.round(r() * 4) * 2 * u; L.col.fillStyle = `rgba(${70 + r() * 30 | 0},${96 + r() * 30 | 0},${48 + r() * 20 | 0},0.75)`; L.col.fillRect(onRow ? p : q - 4, onRow ? q - 4 : p, onRow ? 10 + r() * 30 : 8, onRow ? 8 : 10 + r() * 30); }
  for (let i = 0; i < 22; i++) { L.col.fillStyle = "rgba(60,58,56,0.5)"; L.col.beginPath(); L.col.arc(r() * S, r() * S, 3 + r() * 4, 0, Math.PI * 2); L.col.fill(); }
  for (let i = 0; i < 26; i++) {
    const x = r() * S, y = r() * S, a = r() * 6.28, c = ["#a8562a", "#c8822e", "#7a4a26", "#b89a3a"][Math.floor(r() * 4)];
    L.col.save(); L.col.translate(x, y); L.col.rotate(a); L.col.fillStyle = c; L.col.beginPath(); L.col.ellipse(0, 0, 9 + r() * 6, 5 + r() * 3, 0, 0, Math.PI * 2); L.col.fill();
    L.col.strokeStyle = "rgba(60,30,10,0.6)"; L.col.lineWidth = 1; L.col.beginPath(); L.col.moveTo(-10, 0); L.col.lineTo(10, 0); L.col.stroke(); L.col.restore();
    L.bump.fillStyle = "#e8e8e8"; L.bump.beginPath(); L.bump.arc(x, y, 6, 0, Math.PI * 2); L.bump.fill();
  }
  speck(L.col, S, S, r, 9000, 0.06);
  return material(L, [1, 1], 0.06);
};

/** cobbles (one canvas = 8 x 8 studs): rounded setts in courses, worn shiny tops, dark gaps; puddles are smooth */
const cobblesMat = (seed: number, wet: number, night: boolean) => {
  const S = 1024, L = layers(S), r = makeRng(seed), n = 16, cw = S / n;
  L.col.fillStyle = "#1e1c1a"; L.col.fillRect(0, 0, S, S);
  L.bump.fillStyle = "#000"; L.bump.fillRect(0, 0, S, S);
  L.rough.fillStyle = "#f4f4f4"; L.rough.fillRect(0, 0, S, S);
  for (let row = 0; row < n; row++) {
    const off = (row % 2) * cw / 2;
    for (let k = -1; k <= n; k++) {
      const x = k * cw + off + cw / 2 + (r() - 0.5) * 6, y = row * cw + cw / 2 + (r() - 0.5) * 5, rx = cw * (0.42 + r() * 0.06), ry = cw * (0.4 + r() * 0.06);
      const c = new THREE.Color(jitter(["#7a746a", "#6a665e", "#857a6a", "#5e5a56", "#8a8478"][Math.floor(r() * 5)], r, 0.1));
      const gr = L.col.createRadialGradient(x - rx * 0.3, y - ry * 0.35, 1, x, y, rx * 1.05);
      gr.addColorStop(0, "#" + c.clone().multiplyScalar(1.25).getHexString()); gr.addColorStop(0.7, "#" + c.getHexString()); gr.addColorStop(1, "#" + c.clone().multiplyScalar(0.55).getHexString());
      L.col.fillStyle = gr; L.col.beginPath(); L.col.ellipse(x, y, rx, ry, (r() - 0.5) * 0.3, 0, Math.PI * 2); L.col.fill();
      const gb = L.bump.createRadialGradient(x, y, 1, x, y, rx); gb.addColorStop(0, "#fff"); gb.addColorStop(0.75, "#b0b0b0"); gb.addColorStop(1, "#202020");
      L.bump.fillStyle = gb; L.bump.beginPath(); L.bump.ellipse(x, y, rx, ry, 0, 0, Math.PI * 2); L.bump.fill();
      // polished crowns are a little shinier
      L.rough.fillStyle = "#b8b8b8"; L.rough.beginPath(); L.rough.ellipse(x, y, rx * 0.55, ry * 0.5, 0, 0, Math.PI * 2); L.rough.fill();
    }
  }
  speck(L.col, S, S, r, 7000, 0.07);
  for (let i = 0; i < 14; i++) blot(L.col, r() * S, r() * S, 60 + r() * 120, 30 + r() * 60, `rgba(20,16,12,${0.08 + r() * 0.1})`);
  // puddles: darker, mirror-smooth, flat
  const puddles = Math.round(wet * 6);
  for (let i = 0; i < puddles; i++) {
    const x = r() * S, y = r() * S, rx = 60 + r() * 110, ry = 30 + r() * 50;
    for (let k = 0; k < 4; k++) {
      const px = x + (r() - 0.5) * rx, py = y + (r() - 0.5) * ry, qx = rx * (0.5 + r() * 0.5), qy = ry * (0.5 + r() * 0.5);
      L.rough.fillStyle = "#141414"; L.rough.beginPath(); L.rough.ellipse(px, py, qx, qy, 0, 0, Math.PI * 2); L.rough.fill();
      L.col.fillStyle = night ? "rgba(14,16,24,0.55)" : "rgba(40,48,60,0.45)"; L.col.beginPath(); L.col.ellipse(px, py, qx, qy, 0, 0, Math.PI * 2); L.col.fill();
      L.bump.fillStyle = "rgba(128,128,128,0.85)"; L.bump.beginPath(); L.bump.ellipse(px, py, qx, qy, 0, 0, Math.PI * 2); L.bump.fill();
    }
  }
  return material(L, [1, 1], 0.12);
};

/** wall finishes (one canvas = 8 x 8 studs) */
const plasterMat = (color: string, seed: number) => {
  const S = 512, L = layers(S), r = makeRng(seed);
  L.col.fillStyle = color; L.col.fillRect(0, 0, S, S); L.bump.fillStyle = "#808080"; L.bump.fillRect(0, 0, S, S); L.rough.fillStyle = "#e8e8e8"; L.rough.fillRect(0, 0, S, S);
  for (let i = 0; i < 60; i++) blot(L.col, r() * S, r() * S, 20 + r() * 70, 20 + r() * 70, r() < 0.5 ? `rgba(0,0,0,${0.03 + r() * 0.05})` : `rgba(255,255,255,${0.03 + r() * 0.05})`);
  // a few patches where the plaster fell off and the brick shows
  for (let i = 0; i < 2; i++) {
    const x = r() * S, y = r() * S, w = 50 + r() * 60, h = 30 + r() * 40;
    L.col.fillStyle = "#8a5a44"; L.col.fillRect(x, y, w, h); L.bump.fillStyle = "#505050"; L.bump.fillRect(x, y, w, h);
    L.col.fillStyle = "#c8b8a8"; for (let yy = y; yy < y + h; yy += 10) L.col.fillRect(x, yy, w, 2);
    L.col.strokeStyle = shade(color, 0.6); L.col.lineWidth = 2; L.col.strokeRect(x, y, w, h);
  }
  L.col.strokeStyle = "rgba(0,0,0,0.25)"; L.col.lineWidth = 1; for (let i = 0; i < 5; i++) crack(L.col, r() * S, r() * S, 40 + r() * 60, r);
  for (let i = 0; i < 4000; i++) { const v = 100 + r() * 60 | 0; L.bump.fillStyle = `rgb(${v},${v},${v})`; L.bump.fillRect(r() * S, r() * S, 2, 2); }
  speck(L.col, S, S, r, 3000, 0.05);
  return material(L, [1, 1], 0.03);
};
const brickMat = (color: string, seed: number) => {
  const S = 512, L = layers(S), r = makeRng(seed), bh = S / 24, bw = S / 6;
  L.col.fillStyle = "#b0a898"; L.col.fillRect(0, 0, S, S); L.bump.fillStyle = "#303030"; L.bump.fillRect(0, 0, S, S); L.rough.fillStyle = "#f0f0f0"; L.rough.fillRect(0, 0, S, S);
  for (let row = 0; row < 24; row++) for (let k = -1; k < 7; k++) {
    const x = k * bw + (row % 2) * bw / 2, y = row * bh;
    L.col.fillStyle = jitter(color, r, 0.16); L.col.fillRect(x + 2, y + 2, bw - 4, bh - 4);
    if (r() < 0.12) { L.col.fillStyle = "rgba(0,0,0,0.25)"; L.col.fillRect(x + 2, y + 2, bw - 4, bh - 4); }
    L.bump.fillStyle = `rgb(${190 + r() * 50 | 0},0,0)`.replace(",0,0", `,${190},${190}`); L.bump.fillRect(x + 2, y + 2, bw - 4, bh - 4);
  }
  for (let i = 0; i < 20; i++) blot(L.col, r() * S, r() * S, 30 + r() * 60, 30 + r() * 60, `rgba(30,20,15,${0.05 + r() * 0.08})`);
  speck(L.col, S, S, r, 4000, 0.07);
  return material(L, [1, 1], 0.05);
};
const roofMat = (color: string, seed: number) => {
  const S = 512, L = layers(S), r = makeRng(seed), th = S / 16, tw = S / 10;
  L.col.fillStyle = shade(color, 0.4); L.col.fillRect(0, 0, S, S); L.bump.fillStyle = "#000"; L.bump.fillRect(0, 0, S, S); L.rough.fillStyle = "#e0e0e0"; L.rough.fillRect(0, 0, S, S);
  for (let row = 0; row < 16; row++) for (let k = -1; k < 11; k++) {
    const x = k * tw + (row % 2) * tw / 2, y = row * th;
    L.col.fillStyle = jitter(color, r, 0.14); L.col.beginPath(); L.col.moveTo(x + 1, y); L.col.lineTo(x + tw - 1, y); L.col.lineTo(x + tw - 1, y + th * 0.7); L.col.quadraticCurveTo(x + tw / 2, y + th * 1.15, x + 1, y + th * 0.7); L.col.closePath(); L.col.fill();
    const gb = L.bump.createLinearGradient(0, y, 0, y + th); gb.addColorStop(0, "#404040"); gb.addColorStop(1, "#f0f0f0"); L.bump.fillStyle = gb; L.bump.fillRect(x + 1, y, tw - 2, th);
    if (r() < 0.08) { L.col.fillStyle = "rgba(90,110,60,0.6)"; L.col.fillRect(x + 2, y + th * 0.5, tw * 0.5, th * 0.3); } // moss
  }
  speck(L.col, S, S, r, 2500, 0.06);
  return material(L, [1, 1], 0.08);
};
/** set the UVs of a box's faces to world-size repeats, so one canvas (8 studs) keeps the same scale on every box */
const worldUV = (g: THREE.BufferGeometry, w: number, h: number, d: number, studs = 8) => {
  const uv = g.getAttribute("uv"), n = g.getAttribute("normal");
  for (let i = 0; i < uv.count; i++) {
    const ax = Math.abs(n.getX(i)), ay = Math.abs(n.getY(i));
    const sx = ax > 0.5 ? d : w, sy = ay > 0.5 ? d : h;
    uv.setXY(i, uv.getX(i) * sx / studs, uv.getY(i) * sy / studs);
  }
  uv.needsUpdate = true; return g;
};
const wbox = (p: THREE.Object3D, w: number, h: number, d: number, m: THREE.Material, x: number, y: number, z: number) => {
  const o = new THREE.Mesh(worldUV(new THREE.BoxGeometry(w, h, d), w, h, d), m); o.position.set(x, y + h / 2, z); o.castShadow = true; o.receiveShadow = true; p.add(o); return o;
};

// ---------------------------------------------------------------- pieces
const glassCache = new Map<string, THREE.Material>();
/** window glass: lit (warm, a curtain or a figure-free room glow) or dark (cool reflection) */
const glass = (lit: boolean, night: boolean, k: number) => {
  const key = `${lit}${night}${k % 3}`;
  let m = glassCache.get(key);
  if (m) return m;
  const { c, g } = mk(64, 96);
  if (lit) {
    const gr = g.createLinearGradient(0, 0, 0, 96); gr.addColorStop(0, "#ffcf8a"); gr.addColorStop(1, "#e8944a"); g.fillStyle = gr; g.fillRect(0, 0, 64, 96);
    g.fillStyle = ["#a8423a", "#3a6a5a", "#d8c8a0"][k % 3]; g.fillRect(0, 0, 14, 96); g.fillRect(50, 0, 14, 96);   // curtains
    g.fillStyle = "rgba(60,30,10,0.35)"; g.fillRect(0, 70, 64, 26);                                             // a sill shadow
  } else {
    const gr = g.createLinearGradient(0, 0, 64, 96); gr.addColorStop(0, night ? "#1a2236" : "#8aa8c8"); gr.addColorStop(0.5, night ? "#0c101c" : "#4a6280"); gr.addColorStop(1, night ? "#161c2c" : "#7a98b8");
    g.fillStyle = gr; g.fillRect(0, 0, 64, 96); g.fillStyle = "rgba(255,255,255,0.12)"; g.beginPath(); g.moveTo(10, 0); g.lineTo(30, 0); g.lineTo(0, 40); g.lineTo(0, 20); g.fill();
    if (k % 2) { g.fillStyle = "rgba(220,210,190,0.35)"; g.fillRect(4, 4, 56, 30); }                            // a half-drawn blind
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  m = lit ? new THREE.MeshStandardMaterial({ map: t, emissive: new THREE.Color("#ffffff"), emissiveMap: t, emissiveIntensity: night ? 1.1 : 0.25, roughness: 0.4 })
    : new THREE.MeshStandardMaterial({ map: t, roughness: 0.08, metalness: 0.3 });
  glassCache.set(key, m);
  return m;
};
const flowers = (p: THREE.Object3D, w: number, x: number, y: number, z: number, r: Rng) => {
  box(p, w, 0.6, 0.7, M("#6a4a2e", 0.9), x, y, z);
  const cols = ["#e84a6a", "#f2d04a", "#f2f2ee", "#8a6ae8", "#e8743a"];
  for (let i = 0; i < Math.round(w * 4); i++) {
    const f = new THREE.Mesh(new THREE.IcosahedronGeometry(0.16 + r() * 0.08, 0), M(r() < 0.35 ? "#4a7a3a" : cols[Math.floor(r() * cols.length)], 0.7));
    f.position.set(x - w / 2 + 0.15 + r() * (w - 0.3), y + 0.65 + r() * 0.3, z + (r() - 0.5) * 0.4); p.add(f);
  }
};
/** a framed window facing +Z, its bottom at y: frame, glazing bars, stone sill and lintel, maybe shutters / flowers */
const windowAt = (p: THREE.Object3D, x: number, y: number, w: number, h: number, o: { night: boolean; lit: boolean; frame: string; shutter?: string; flowers?: boolean; k: number; r: Rng }) => {
  const g = group(p, x, 0.02);
  const recess = 0.35;
  const pane = new THREE.Mesh(new THREE.PlaneGeometry(w, h), glass(o.lit, o.night, o.k)); pane.position.set(0, y + h / 2, -recess); g.add(pane);
  const reveal = M("#2a2622", 0.9);
  box(g, 0.12, h, recess, reveal, -w / 2 - 0.06, y, -recess / 2); box(g, 0.12, h, recess, reveal, w / 2 + 0.06, y, -recess / 2); box(g, w, 0.12, recess, reveal, 0, y + h - 0.06, -recess / 2);
  const fm = M(o.frame, 0.55);
  box(g, w + 0.36, 0.18, 0.18, fm, 0, y - 0.09, -recess + 0.1); box(g, w + 0.36, 0.18, 0.18, fm, 0, y + h - 0.09, -recess + 0.1);
  for (const sx of [-1, 1]) box(g, 0.18, h, 0.18, fm, sx * (w / 2 + 0.09), y, -recess + 0.1);
  box(g, 0.1, h, 0.1, fm, 0, y, -recess + 0.08); box(g, w, 0.1, 0.1, fm, 0, y + h * 0.55, -recess + 0.08);   // glazing bars
  const stone = M("#c8c0b0", 0.9);
  box(g, w + 0.9, 0.22, 0.6, stone, 0, y - 0.3, 0.2);            // sill
  box(g, w + 0.7, 0.4, 0.25, stone, 0, y + h + 0.02, 0.05);      // lintel
  if (o.shutter) for (const sx of [-1, 1]) {
    const sh = group(g, sx * (w / 2 + 0.55), 0.12), sm = M(o.shutter, 0.7);
    box(sh, 0.9, h + 0.1, 0.1, sm, 0, y - 0.05, 0);
    for (let k = 0; k < Math.floor(h / 0.35); k++) box(sh, 0.8, 0.06, 0.06, M(shade(o.shutter, 0.7), 0.7), 0, y + 0.15 + k * 0.35, 0.07);   // louvres
  }
  if (o.flowers) flowers(g, w + 0.4, 0, y - 0.1, 0.65, o.r);
};
/** a front door facing +Z with frame, transom light, step, number, knocker and a pot or two */
const doorAt = (p: THREE.Object3D, x: number, color: string, o: { night: boolean; k: number; r: Rng; lamp?: boolean; num: number }) => {
  const g = group(p, x, 0.02), dw = 2.3, dh = 4.8;
  box(g, dw, dh, 0.15, M(color, 0.55), 0, 0.5, -0.4);
  for (const [a, b] of [[0.9, 0.6], [0.9, 2.6]]) { box(g, 0.8, 1.6, 0.06, M(shade(color, 0.8), 0.55), -0.5, b, -0.3); box(g, 0.8, 1.6, 0.06, M(shade(color, 0.8), 0.55), 0.5, b, -0.3); void a; }  // panels
  cyl(g, 0.09, 0.09, 0.15, M("#c8a050", 0.3, 0.8), 0.8, 2.8, -0.25);
  const trans = new THREE.Mesh(new THREE.PlaneGeometry(dw, 0.8), glass(o.night && o.r() < 0.7, o.night, o.k)); trans.position.set(0, dh + 0.95, -0.42); g.add(trans);
  const fr = M("#ece6da", 0.6);
  box(g, 0.35, dh + 1.5, 0.3, fr, -dw / 2 - 0.17, 0.5, -0.1); box(g, 0.35, dh + 1.5, 0.3, fr, dw / 2 + 0.17, 0.5, -0.1); box(g, dw + 1.1, 0.45, 0.45, fr, 0, dh + 1.9, -0.05);
  box(g, dw + 1.4, 0.25, 1.2, M("#9a9488", 0.9), 0, 0, 0.4); box(g, dw + 1, 0.25, 0.9, M("#a8a296", 0.9), 0, 0.25, 0.1);   // steps
  const plate = mk(64, 40); plate.g.fillStyle = "#1e2a4a"; plate.g.fillRect(0, 0, 64, 40); plate.g.fillStyle = "#f2efe8"; plate.g.font = "bold 28px sans-serif"; plate.g.textAlign = "center"; plate.g.fillText(String(o.num), 32, 30);
  const pm = new THREE.Mesh(new THREE.PlaneGeometry(0.6, 0.38), new THREE.MeshStandardMaterial({ map: new THREE.CanvasTexture(plate.c), roughness: 0.5 })); pm.position.set(dw / 2 + 0.9, 4.4, 0.03); g.add(pm);
  if (o.r() < 0.7) { const pot = group(g, -dw / 2 - 1.1, 0.5); cyl(pot, 0.45, 0.35, 0.8, M("#a85a3a", 0.8), 0, 0, 0); const bush = new THREE.Mesh(new THREE.IcosahedronGeometry(0.6, 0), M("#3a6a32", 0.9)); bush.position.y = 1.2; bush.castShadow = true; pot.add(bush); }
  if (o.lamp) {
    // a small wall lantern beside the door
    const l = group(g, dw / 2 + 0.9, 0.1); box(l, 0.12, 0.6, 0.4, M("#1c1c20", 0.5, 0.4), 0, 5.4, 0);
    box(l, 0.5, 0.7, 0.5, o.night ? new THREE.MeshStandardMaterial({ color: "#ffdca0", emissive: new THREE.Color("#ffc070"), emissiveIntensity: 2.2 }) : M("#e8e0c8", 0.3), 0, 5.2, 0.35);
    box(l, 0.6, 0.12, 0.6, M("#1c1c20", 0.5, 0.4), 0, 5.9, 0.35);
  }
};
/** a pitched roof (ridge along X) over a w x d footprint at height y, with tiles, ridge cap, gutter and chimneys */
const roofAt = (p: THREE.Object3D, w: number, d: number, y: number, rise: number, color: string, seed: number, r: Rng) => {
  const sh = new THREE.Shape(); sh.moveTo(-d / 2 - 0.5, 0); sh.lineTo(d / 2 + 0.5, 0); sh.lineTo(0, rise); sh.closePath();
  const g = new THREE.ExtrudeGeometry(sh, { depth: w + 0.6, bevelEnabled: false });
  // UVs on the slopes: tile rows along the slope, one canvas = 8 studs
  const pos = g.getAttribute("position"), uv = g.getAttribute("uv");
  for (let i = 0; i < uv.count; i++) uv.setXY(i, pos.getZ(i) / 8, (pos.getY(i) + Math.abs(pos.getX(i)) * 0.3) / 8 * 2.2);
  const m = new THREE.Mesh(g, roofMat(color, seed)); m.rotation.y = Math.PI / 2; m.position.set(-w / 2 - 0.3, y, 0);
  m.castShadow = true; m.receiveShadow = true; p.add(m);
  // gable ends are walls: cover them with the wall colour's darker strip is enough at street distance
  box(p, w + 0.7, 0.35, 0.35, M("#3a3a40", 0.4, 0.5), 0, y - 0.1, d / 2 + 0.55);                 // gutter
  box(p, w + 0.8, 0.3, 0.5, M(shade(color, 0.6), 0.8), 0, y + rise - 0.15, 0);                   // ridge cap
  const nCh = 1 + Math.floor(r() * 2);
  for (let k = 0; k < nCh; k++) {
    const cx = (r() - 0.5) * (w - 3), cz = -d / 4 + (r() - 0.5) * 2, ch = group(p, cx, cz);
    wbox(ch, 1.5, rise + 2.4, 1.3, brickMat("#8a4a36", seed + k), 0, y + rise * 0.4, 0);
    box(ch, 1.8, 0.3, 1.6, M("#5a5650", 0.9), 0, y + rise * 0.4 + rise + 2.4, 0);
    for (const px of [-0.35, 0.35]) cyl(ch, 0.22, 0.26, 0.8, M("#a8603a", 0.8), px, y + rise * 0.4 + rise + 2.7, 0);
  }
  if (r() < 0.4) {                                                                               // a TV aerial
    const a = group(p, (r() - 0.5) * (w - 2), 0), am = M("#5a5a60", 0.4, 0.6);
    cyl(a, 0.05, 0.05, 3, am, 0, y + rise - 0.2, 0, 5);
    for (let k = 0; k < 4; k++) { const bar = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 1.6 - k * 0.25, 4), am); bar.rotation.z = Math.PI / 2; bar.position.set(0, y + rise + 1.6 + k * 0.32, 0); a.add(bar); }
  }
};

type House = { w: number; storeys: number; wall: "plaster" | "brick"; color: string; roof: string; frame: string; shutter?: string; door: string; shop?: { name: string; color: string } };

/** one house, front face at local z = 0, facing +Z */
const house = (p: THREE.Object3D, x: number, z: number, h: House, night: boolean, seed: number, num: number) => {
  const r = makeRng(seed), g = group(p, x, z), sh = 5.2, H = h.storeys * sh + 1.2, D = 10;
  const wall = h.wall === "brick" ? brickMat(h.color, seed) : plasterMat(h.color, seed);
  // the wall face sits 0.45 behind the front line, so glass, doors and frames are set into it, not hidden behind it
  const F = -0.45;
  wbox(g, h.w, H, D, wall, 0, 0, -D / 2 + F);
  wbox(g, h.w + 0.2, 1.3, 0.6, M("#6e6a62", 0.95), 0, 0, -0.2);                                  // stone plinth
  for (let s = 1; s < h.storeys; s++) box(g, h.w + 0.3, 0.32, 0.5, M(shade(h.color, 0.82), 0.85), 0, s * sh + 0.6, -0.25);  // string course
  box(g, h.w + 0.5, 0.55, 0.9, M(shade(h.color, 0.75), 0.8), 0, H - 0.2, 0);                    // cornice
  // grime rising from the pavement
  const grime = mk(8, 64), gg = grime.g.createLinearGradient(0, 64, 0, 0); gg.addColorStop(0, "rgba(20,16,12,0.55)"); gg.addColorStop(1, "rgba(20,16,12,0)");
  grime.g.fillStyle = gg; grime.g.fillRect(0, 0, 8, 64);
  const gm = new THREE.Mesh(new THREE.PlaneGeometry(h.w, 3.5), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(grime.c), transparent: true, depthWrite: false }));
  gm.position.set(0, 3.0, F + 0.02); g.add(gm);
  // ground storey: a shop front, or a door and a window
  const lit = () => night && r() < 0.55;
  if (h.shop) {
    const sw = h.w - 3.4;
    const pane = new THREE.Mesh(new THREE.PlaneGeometry(sw, 3.6), glass(night, night, 0)); pane.position.set(-1.2, 3.1, -0.4); g.add(pane);
    box(g, sw + 0.4, 0.3, 0.6, M(h.shop.color, 0.6), -1.2, 1.1, 0.1);
    for (let k = 0; k <= 3; k++) box(g, 0.2, 3.8, 0.3, M(h.shop.color, 0.6), -1.2 - sw / 2 + (k * sw) / 3, 1.2, 0.05);
    // shelves of loaves seen through the glass
    for (let k = 0; k < 10; k++) { const loaf = new THREE.Mesh(new THREE.CapsuleGeometry(0.22, 0.5, 3, 6), M(["#c8843a", "#a8642a", "#e0a858"][k % 3], 0.7)); loaf.rotation.z = Math.PI / 2; loaf.position.set(-1.2 - sw / 2 + 0.8 + (k % 5) * (sw - 1.6) / 4, 2.0 + Math.floor(k / 5) * 1.2, -0.3); g.add(loaf); }
    box(g, 2.3, 4.8, 0.15, M(h.shop.color, 0.5), h.w / 2 - 1.4, 0.4, -0.25);
    // awning and fascia board
    const aw = mk(128, 16); for (let k = 0; k < 8; k++) { aw.g.fillStyle = k % 2 ? "#f2efe8" : h.shop.color; aw.g.fillRect(k * 16, 0, 16, 16); }
    const awn = new THREE.Mesh(BOX(sw + 1, 0.15, 2.6), new THREE.MeshStandardMaterial({ map: new THREE.CanvasTexture(aw.c), roughness: 0.85 })); awn.position.set(-1.2, 4.35, 1.35); awn.rotation.x = 0.34; awn.castShadow = true; g.add(awn);
    const fb = mk(1024, 80); fb.g.fillStyle = "#1e2420"; fb.g.fillRect(0, 0, 1024, 80); fb.g.fillStyle = "#e8c870"; fb.g.font = "bold 66px serif"; fb.g.textAlign = "center"; fb.g.fillText(h.shop.name.split("").join(" "), 512, 64);
    fb.g.strokeStyle = "#e8c870"; fb.g.lineWidth = 3; fb.g.strokeRect(6, 6, 1012, 68);
    const fbT = new THREE.CanvasTexture(fb.c); fbT.colorSpace = THREE.SRGBColorSpace;
    const fbm = new THREE.Mesh(new THREE.PlaneGeometry(sw + 0.4, (sw + 0.4) * 80 / 1024), new THREE.MeshStandardMaterial({ map: fbT, roughness: 0.5, emissive: new THREE.Color(night ? "#ffffff" : "#000000"), emissiveMap: fbT, emissiveIntensity: night ? 0.5 : 0 }));
    // the fascia sits between the shop window and the first-floor string course, above the awning, clear of the door
    fbm.position.set(-1.2, 5.3, 0.38); g.add(fbm);
    // a hanging sign on a bracket: a loaf on a board
    const br = group(g, h.w / 2 - 0.4, 0.4); box(br, 0.12, 0.12, 2, M("#1c1c20", 0.5, 0.5), 0, 8.4, 0.9);
    const hs = mk(128, 128); hs.g.fillStyle = "#1e2420"; hs.g.fillRect(0, 0, 128, 128); hs.g.fillStyle = "#e8b060"; hs.g.beginPath(); hs.g.ellipse(64, 70, 44, 26, 0, 0, Math.PI * 2); hs.g.fill(); hs.g.strokeStyle = "#8a5a2a"; hs.g.lineWidth = 5; for (const xx of [44, 64, 84]) { hs.g.beginPath(); hs.g.moveTo(xx - 6, 56); hs.g.lineTo(xx + 6, 80); hs.g.stroke(); }
    const hsT = new THREE.CanvasTexture(hs.c); hsT.colorSpace = THREE.SRGBColorSpace;
    const sign = new THREE.Mesh(BOX(0.1, 1.6, 1.6), new THREE.MeshStandardMaterial({ map: hsT, roughness: 0.6 })); sign.position.set(0, 7.4, 1.5); sign.castShadow = true; br.add(sign);
  } else {
    doorAt(g, h.w / 2 - 2.2, h.door, { night, k: num, r, lamp: r() < 0.6, num });
    windowAt(g, -h.w / 2 + 2.6, 1.8, 2.4, 3.2, { night, lit: lit(), frame: h.frame, shutter: h.shutter, flowers: r() < 0.4, k: num, r });
  }
  // upper storeys: evenly spaced windows
  const n = Math.max(1, Math.floor((h.w - 1) / 3.6));
  for (let s = 1; s < h.storeys; s++) for (let k = 0; k < n; k++) {
    const wx = -h.w / 2 + (h.w / n) * (k + 0.5);
    windowAt(g, wx, s * sh + 1.5, 2.0, 2.9, { night, lit: lit(), frame: h.frame, shutter: h.shutter && r() < 0.8 ? h.shutter : undefined, flowers: r() < 0.3, k: num * 7 + s * 3 + k, r });
  }
  // drainpipe down one side, with a hopper head and brackets
  const px = (r() < 0.5 ? -1 : 1) * (h.w / 2 - 0.3), pm = M("#2e3034", 0.45, 0.5);
  cyl(g, 0.14, 0.14, H, pm, px, 0, -0.2, 8); box(g, 0.5, 0.5, 0.5, pm, px, H - 0.9, -0.15);
  for (let y = 1.5; y < H; y += 2.6) box(g, 0.36, 0.1, 0.36, pm, px, y, -0.25);
  roofAt(group(g, 0, -D / 2 + F), h.w, D, H, 2.6 + r() * 1.6, h.roof, seed + 5, r);
  return H;
};

// ---------------------------------------------------------------- background
const churchAt = (p: THREE.Object3D, x: number, z: number, night: boolean, seed: number) => {
  const g = group(p, x, z), stone = plasterMat("#a8a090", seed), W = 8;
  wbox(g, W, 26, W, stone, 0, 0, 0);
  wbox(g, W + 0.8, 1.2, W + 0.8, M("#8a8274", 0.9), 0, 26, 0);
  for (const sx of [-1, 1]) for (let y = 4; y < 22; y += 7) box(g, 0.6, 5, 0.6, M("#8a8274", 0.9), sx * (W / 2 + 0.1), y, W / 2 + 0.1);   // buttress lines
  // belfry openings and the clock
  for (const ox of [-1.6, 1.6]) { const o = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 3.6), M("#0a0a0e", 1)); o.position.set(ox, 22.6, W / 2 + 0.02); g.add(o); }
  const clk = mk(128, 128); clk.g.fillStyle = "#f2ead2"; clk.g.beginPath(); clk.g.arc(64, 64, 60, 0, Math.PI * 2); clk.g.fill(); clk.g.strokeStyle = "#2a2a2e"; clk.g.lineWidth = 5; clk.g.stroke();
  clk.g.fillStyle = "#2a2a2e"; for (let k = 0; k < 12; k++) { const a = (k / 12) * Math.PI * 2; clk.g.fillRect(64 + Math.cos(a) * 48 - 3, 64 + Math.sin(a) * 48 - 3, 6, 6); }
  clk.g.lineWidth = 6; clk.g.beginPath(); clk.g.moveTo(64, 64); clk.g.lineTo(64 + 26 * Math.cos(-1.1), 64 + 26 * Math.sin(-1.1)); clk.g.moveTo(64, 64); clk.g.lineTo(64 + 42 * Math.cos(-0.25 - Math.PI / 2 + 0.5), 64 - 42); clk.g.stroke();   // ten to eight, roughly
  const ct = new THREE.CanvasTexture(clk.c); ct.colorSpace = THREE.SRGBColorSpace;
  const cm = new THREE.Mesh(new THREE.CircleGeometry(2.2, 32), new THREE.MeshStandardMaterial({ map: ct, emissive: new THREE.Color(night ? "#ffe8b8" : "#000"), emissiveMap: ct, emissiveIntensity: night ? 0.8 : 0, roughness: 0.6 }));
  cm.position.set(0, 16.5, W / 2 + 0.03); g.add(cm);
  const spire = new THREE.Mesh(new THREE.ConeGeometry(W * 0.62, 14, 4), roofMat("#4a5258", seed + 2)); spire.rotation.y = Math.PI / 4; spire.position.y = 27.2 + 7; spire.castShadow = true; g.add(spire);
  const cross = M("#c8a050", 0.3, 0.8); box(g, 0.25, 2.4, 0.25, cross, 0, 41.2, 0); box(g, 1.2, 0.25, 0.25, cross, 0, 42.4, 0);
  // the nave behind
  wbox(g, 10, 12, 20, stone, 0, 0, -14); roofAt(group(g, 0, -14, Math.PI / 2), 20, 10, 12, 5, "#4a5258", seed + 3, makeRng(seed));
};
/** the hill the Dark comes down: rolling terrain with a forest, a meadow, a winding path and a pond at its foot */
const hillAt = (p: THREE.Object3D, night: boolean, seed: number) => {
  const r = makeRng(seed), N = night ? 0.32 : 1;
  // the hill ignores the scene fog (it washed the forest out to a pale grey); a little haze is mixed in by hand instead
  const HAZE = new THREE.Color("#b8cce4");
  const tint = (hex: string) => { const c = new THREE.Color(hex).multiplyScalar(N); if (night) c.b += 0.03; else c.lerp(HAZE, 0.14); return c; };
  const POND: [number, number] = [-22, -116];
  // height field: the main hill, a lower shoulder to the left, soft ripples, flattened round the pond
  const H = (x: number, z: number) => {
    const g = (cx: number, cz: number, sx: number, sz: number, h: number) => h * Math.exp(-(((x - cx) / sx) ** 2 + ((z - cz) / sz) ** 2));
    let h = g(10, -178, 62, 34, 38) + g(-72, -165, 40, 26, 22) + g(78, -160, 36, 24, 16) - 3;
    h += Math.sin(x * 0.09 + z * 0.05) * 0.9 + Math.sin(x * 0.033 - z * 0.11) * 1.3;
    const dp = Math.hypot((x - POND[0]) / 1.5, z - POND[1]);
    if (dp < 16) h = h * smooth01(dp / 16) - 1.2 * (1 - smooth01(dp / 16));
    return h;
  };
  // the path: from the end of town up the hill in S-bends
  const pathX = (z: number) => 14 + Math.sin((z + 100) * 0.06) * 12 + (z + 100) * -0.08;
  const onPath = (x: number, z: number) => z < -96 && z > -190 && Math.abs(x - pathX(z)) < 2.2;
  const W = 300, D = 150, gx = 120, gz = 60;
  const geo = new THREE.PlaneGeometry(W, D, gx, gz); geo.rotateX(-Math.PI / 2);
  const pos = geo.getAttribute("position"), cols = new Float32Array(pos.count * 3);
  const grass = tint("#6aa84a"), dark = tint("#2e6a2e"), dry = tint("#a8b45a"), dirt = tint("#a8804e"), c = new THREE.Color();
  for (let k = 0; k < pos.count; k++) {
    const x = pos.getX(k), z = pos.getZ(k) - 165, h = H(x, z);
    pos.setY(k, h); pos.setZ(k, z);
    const forest = h > 10 || Math.abs(x + 72) < 30;
    c.copy(forest ? dark : grass).lerp(dry, Math.max(0, Math.sin(x * 0.07) * Math.sin(z * 0.09)) * 0.5);
    if (onPath(x, z)) c.copy(dirt);
    cols.set([c.r, c.g, c.b], k * 3);
  }
  geo.setAttribute("color", new THREE.BufferAttribute(cols, 3)); geo.computeVertexNormals();
  // a grass texture under the vertex colours: pale blades and specks that the colours tint (one tile = 5 studs)
  const gt = mk(512, 512), gr = makeRng(seed + 1);
  gt.g.fillStyle = "#d8d8d8"; gt.g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 9000; i++) {
    const x = gr() * 512, y = gr() * 512, v = 150 + gr() * 105 | 0;
    gt.g.strokeStyle = `rgb(${v},${Math.min(255, v + 12)},${v - 20})`; gt.g.lineWidth = 1 + gr() * 1.5;
    gt.g.beginPath(); gt.g.moveTo(x, y); gt.g.lineTo(x + (gr() - 0.5) * 5, y - 5 - gr() * 9); gt.g.stroke();
  }
  for (let i = 0; i < 260; i++) blot(gt.g, gr() * 512, gr() * 512, 10 + gr() * 26, 8 + gr() * 18, `rgba(60,70,40,${0.08 + gr() * 0.1})`);
  const landMat = new THREE.MeshStandardMaterial({ map: tex(gt.c, [W / 5, D / 5]), vertexColors: true, roughness: 1, flatShading: true, fog: false });
  const land = new THREE.Mesh(geo, landMat); land.receiveShadow = true; p.add(land);
  // trees, instanced: pines (two cones on a trunk), round trees (a lumpy ball), poplars (a tall narrow box)
  const trunks: THREE.Matrix4[] = [], cones: [THREE.Matrix4, THREE.Color][] = [], balls: [THREE.Matrix4, THREE.Color][] = [], tall: [THREE.Matrix4, THREE.Color][] = [];
  const m4 = (x: number, y: number, z: number, sx: number, sy: number, sz: number, ry = 0) => new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, ry, 0)), new THREE.Vector3(sx, sy, sz));
  const greens = ["#2a6a2a", "#3a7a2e", "#4a8a34", "#25583a", "#5a8e36", "#1f4f2c"].map(tint), autumn = ["#d07a22", "#c0482a", "#e0b02a"].map(tint);
  for (let i = 0; i < 2600 && trunks.length < 1100; i++) {
    const x = (r() - 0.5) * W * 0.95, z = -100 - r() * 135, h = H(x, z);
    const forest = h > 8 || Math.abs(x + 72) < 30 || Math.abs(x - 78) < 22;
    if (!forest && r() < 0.85) continue;                              // the lower slopes are meadow with scattered trees
    if (onPath(x, z) || Math.hypot((x - POND[0]) / 1.5, z - POND[1]) < 19) continue;
    const kind = r(), s = 0.8 + r() * 0.7, ry = r() * 6;
    trunks.push(m4(x, h + 1.2 * s, z, 0.5 * s, 2.4 * s, 0.5 * s, ry));
    if (kind < 0.55) { const col = greens[Math.floor(r() * greens.length)]; cones.push([m4(x, h + 4.2 * s, z, 3 * s, 5 * s, 3 * s, ry), col]); cones.push([m4(x, h + 6.8 * s, z, 2.1 * s, 4 * s, 2.1 * s, ry), col]); }
    else if (kind < 0.88) balls.push([m4(x, h + 4.6 * s, z, 3.2 * s, 2.9 * s, 3.2 * s, ry), r() < 0.12 ? autumn[Math.floor(r() * 3)] : greens[Math.floor(r() * greens.length)]]);
    else tall.push([m4(x, h + 5 * s, z, 1.6 * s, 7 * s, 1.6 * s, ry), greens[Math.floor(r() * greens.length)]]);
  }
  const inst = (g: THREE.BufferGeometry, items: [THREE.Matrix4, THREE.Color][] | THREE.Matrix4[], color?: string) => {
    const mesh = new THREE.InstancedMesh(g, new THREE.MeshStandardMaterial({ color: color ? tint(color) : "#ffffff", roughness: 0.95, flatShading: true, fog: false }), items.length);
    items.forEach((it, k) => { if (Array.isArray(it)) { mesh.setMatrixAt(k, it[0]); mesh.setColorAt(k, it[1]); } else mesh.setMatrixAt(k, it); });
    mesh.castShadow = true; mesh.receiveShadow = true; p.add(mesh);
  };
  inst(new THREE.CylinderGeometry(0.5, 0.6, 1, 6), trunks, "#5a3e28");
  inst(new THREE.ConeGeometry(1, 1, 7), cones);
  inst(new THREE.IcosahedronGeometry(1, 1), balls);
  inst(new THREE.IcosahedronGeometry(1, 1), tall);   // poplars: tall narrow ovals
  // ground cover: grass tufts everywhere, ferns and bushes under the trees, wildflowers in the meadow, a few rocks
  const tuft = (() => {                                       // five thin blades fanned out, merged into one mesh
    const parts: THREE.BufferGeometry[] = [];
    for (let k = 0; k < 5; k++) { const b = new THREE.ConeGeometry(0.09, 1, 3); b.translate(0, 0.5, 0); b.rotateZ((k - 2) * 0.28); b.rotateY(k * 1.3); parts.push(b); }
    const g = new THREE.BufferGeometry(), pos: number[] = [];
    for (const q of parts) { const n = q.toNonIndexed().getAttribute("position"); for (let i = 0; i < n.count; i++) pos.push(n.getX(i), n.getY(i), n.getZ(i)); }
    g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.computeVertexNormals(); return g;
  })();
  const tufts: [THREE.Matrix4, THREE.Color][] = [], ferns: [THREE.Matrix4, THREE.Color][] = [], bushes: [THREE.Matrix4, THREE.Color][] = [], blooms: [THREE.Matrix4, THREE.Color][] = [], stems: THREE.Matrix4[] = [], rocks: [THREE.Matrix4, THREE.Color][] = [];
  const grassC = ["#5a9a3a", "#6aaa42", "#4a8a34", "#7ab04a", "#8ab454"].map(tint), fernC = ["#2e6a2a", "#3a7a30", "#24582a"].map(tint);
  const flowerC = ["#f2f2ee", "#f2d04a", "#e84a6a", "#9a6ae8", "#f2903a", "#5a9ae8"].map(tint), rockC = ["#8a8880", "#7a786e", "#9a968a"].map(tint);
  for (let i = 0; i < 9000; i++) {
    const x = (r() - 0.5) * W * 0.95, z = -96 - r() * 140, h = H(x, z);
    if (onPath(x, z) || Math.hypot((x - POND[0]) / 1.5, z - POND[1]) < 16) continue;
    const forest = h > 8 || Math.abs(x + 72) < 30 || Math.abs(x - 78) < 22, ry = r() * 6, s = 0.6 + r() * 0.9;
    const u = r();
    if (u < 0.62) tufts.push([m4(x, h - 0.1, z, s * 1.3, s * (forest ? 1.1 : 1.6), s * 1.3, ry), grassC[Math.floor(r() * grassC.length)]]);
    else if (forest && u < 0.8) ferns.push([m4(x, h - 0.1, z, s * 2.2, s * 1.3, s * 2.2, ry), fernC[Math.floor(r() * fernC.length)]]);
    else if (u < 0.88) bushes.push([m4(x, h + 0.4 * s, z, s * 1.4, s * 1.0, s * 1.4, ry), grassC[Math.floor(r() * 3)]]);
    else if (!forest || r() < 0.25) {
      // wildflowers come in little patches of one colour
      const col = flowerC[Math.floor(r() * flowerC.length)];
      for (let k = 0; k < 6; k++) { const fx = x + (r() - 0.5) * 2.4, fz = z + (r() - 0.5) * 2.4, fh = H(fx, fz) + 0.7 + r() * 0.5;
        stems.push(m4(fx, fh - 0.45, fz, 0.06, 0.9, 0.06)); blooms.push([m4(fx, fh, fz, 0.22, 0.16, 0.22, r() * 6), col]); }
    } else if (u > 0.985) rocks.push([m4(x, h, z, s * 1.6, s * 0.9, s * 1.3, ry), rockC[Math.floor(r() * 3)]]);
  }
  inst(tuft, tufts);
  inst(new THREE.ConeGeometry(1, 1, 6, 1, true), ferns);
  inst(new THREE.IcosahedronGeometry(1, 1), bushes);
  inst(new THREE.CylinderGeometry(1, 1, 1, 4), stems, "#4a7a34");
  inst(new THREE.IcosahedronGeometry(1, 0), blooms);
  inst(new THREE.DodecahedronGeometry(1, 0), rocks);
  // the pond: still water, a ring of stones, reeds, lily pads and a little wooden jetty
  const pond = new THREE.Mesh(new THREE.CircleGeometry(1, 40), new THREE.MeshStandardMaterial({ color: night ? "#0c1624" : "#3a7aa8", roughness: 0.04, metalness: 0.35 }));
  pond.rotation.x = -Math.PI / 2; pond.scale.set(15, 9, 1); pond.position.set(POND[0], -0.9, POND[1]); p.add(pond);
  for (let i = 0; i < 34; i++) {
    const a = (i / 34) * Math.PI * 2 + r() * 0.1, rk = new THREE.Mesh(new THREE.DodecahedronGeometry(0.7 + r() * 0.9, 0), M(night ? "#3a3c40" : "#9a988e", 0.9));
    rk.position.set(POND[0] + Math.cos(a) * 15.6, -0.6, POND[1] + Math.sin(a) * 9.6); rk.scale.y = 0.55; rk.rotation.y = r() * 6; rk.castShadow = true; p.add(rk);
  }
  const reedM = M(night ? "#1e2a1a" : "#5a7a3a", 0.9), headM = M(night ? "#2a1e14" : "#6a4a2a", 0.9);
  for (let i = 0; i < 70; i++) {
    const a = Math.PI * (0.65 + r() * 0.9), rr = 0.82 + r() * 0.2, x = POND[0] + Math.cos(a) * 15 * rr, z = POND[1] + Math.sin(a) * 9 * rr;
    const reed = new THREE.Mesh(BOX(0.12, 2.4 + r() * 1.4, 0.12), reedM); reed.position.set(x, 0.4, z); reed.rotation.z = (r() - 0.5) * 0.25; p.add(reed);
    if (r() < 0.4) { const hd = new THREE.Mesh(new THREE.CapsuleGeometry(0.14, 0.5, 2, 6), headM); hd.position.set(x, 1.8, z); p.add(hd); }
  }
  for (let i = 0; i < 12; i++) {
    const pad = new THREE.Mesh(new THREE.CircleGeometry(0.7 + r() * 0.5, 12, 0.3, Math.PI * 1.85), M(night ? "#18301c" : "#4a8a3a", 0.7));
    pad.rotation.x = -Math.PI / 2; pad.rotation.z = r() * 6; pad.position.set(POND[0] + (r() - 0.2) * 18, -0.85, POND[1] + (r() - 0.5) * 10); p.add(pad);
    if (r() < 0.3) { const fl = new THREE.Mesh(new THREE.IcosahedronGeometry(0.22, 0), M("#f2c8d8", 0.6)); fl.position.set(pad.position.x, -0.65, pad.position.z); p.add(fl); }
  }
  const jetty = group(p, POND[0] + 9, POND[1] + 5, -0.5), wood = M(night ? "#3a2c20" : "#8a6a48", 0.85);
  for (let k = 0; k < 7; k++) box(jetty, 2.6, 0.18, 0.55, wood, 0, -0.35, -k * 0.62);
  for (const [a, b] of [[-1.2, 0], [1.2, 0], [-1.2, -3.7], [1.2, -3.7]]) cyl(jetty, 0.14, 0.14, 1.8, wood, a, -1.6, b, 6);
  // a fence along the edge of the meadow
  for (let x = -60; x < 40; x += 3.2) { const z = -100 - Math.sin(x * 0.05) * 3, h = H(x, z); if (Math.hypot((x - POND[0]) / 1.5, z - POND[1]) < 17) continue; box(p, 0.25, 1.6, 0.25, wood, x, h - 0.2, z); box(p, 3.2, 0.18, 0.12, wood, x + 1.6, h + 0.8, z); box(p, 3.2, 0.18, 0.12, wood, x + 1.6, h + 0.25, z); }
};
const smooth01 = (t: number) => { const u = Math.min(1, Math.max(0, t)); return u * u * (3 - 2 * u); };
/** the ground between the house row and the hill: back gardens, lanes, hedges, sheds and garden trees */
const backTown = (p: THREE.Object3D, night: boolean, seed: number) => {
  const r = makeRng(seed), S = 1024, { c, g } = mk(S, S);
  g.fillStyle = night ? "#1c2a1e" : "#6a9a4a"; g.fillRect(0, 0, S, S);
  // garden plots in rows, each a slightly different green, some with a vegetable bed or a paved patio
  for (let y = 0; y < S; y += 64) for (let x = 0; x < S; x += 48 + Math.floor(r() * 40)) {
    const w = 44 + r() * 30;
    g.fillStyle = night ? jitter("#22341f", r, 0.15) : jitter("#6aa04a", r, 0.12); g.fillRect(x + 2, y + 6, w, 52);
    if (r() < 0.3) { g.fillStyle = night ? "#2a2018" : "#7a5a3a"; for (let k = 0; k < 4; k++) g.fillRect(x + 6, y + 12 + k * 10, w - 12, 5); }
    else if (r() < 0.3) { g.fillStyle = night ? "#3a3a3c" : "#b8b0a0"; g.fillRect(x + 4, y + 8, w * 0.5, 20); }
    g.fillStyle = night ? "#12201a" : "#3e6e30"; g.fillRect(x, y + 4, 3, 56);                       // hedge lines between plots
  }
  g.fillStyle = night ? "#3a3836" : "#a89c88"; for (let y = 0; y < S; y += 64) g.fillRect(0, y, S, 5);   // lanes
  speck(g, S, S, r, 6000, 0.05);
  const t = tex(c, [6, 2]);
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(300, 80), new THREE.MeshStandardMaterial({ map: t, roughness: 1 }));
  ground.rotation.x = -Math.PI / 2; ground.position.set(0, -0.02, -25 - 40); ground.receiveShadow = true; p.add(ground);
  // sheds and garden trees in the gaps
  const wood = M(night ? "#2a2420" : "#8a6a4a", 0.9), roofM = M(night ? "#1e2224" : "#4a5058", 0.8);
  for (let i = 0; i < 22; i++) { const sh = group(p, -130 + r() * 260, -38 - r() * 50, r() * 6); box(sh, 3, 2.4, 2.4, wood, 0, 0, 0); box(sh, 3.4, 0.25, 2.8, roofM, 0, 2.4, 0); }
  const trunkM = M("#5a3e28", 0.9), leaf = ["#3a7a2e", "#4a8a34", "#2e6a2e", "#5a8e36"].map((h) => M(night ? shade(h, 0.32) : h, 0.95));
  for (let i = 0; i < 90; i++) {
    const x = -140 + r() * 280, z = -34 - r() * 60, s = 0.8 + r() * 0.8;
    cyl(p, 0.3 * s, 0.4 * s, 2.6 * s, trunkM, x, 0, z, 6);
    const b = new THREE.Mesh(new THREE.IcosahedronGeometry(2.4 * s, 1), leaf[i % 4]); b.position.set(x, 4.2 * s, z); b.scale.y = 0.9; b.castShadow = true; p.add(b);
  }
};
const rooftops = (p: THREE.Object3D, night: boolean, seed: number) => {
  const r = makeRng(seed);
  // like the hill, these skip the scene fog and get a little haze mixed in, so the background reads crisp but distant
  const fm = (hex: string) => { const c = new THREE.Color(hex); if (night) c.multiplyScalar(0.35); else c.lerp(new THREE.Color("#b8cce4"), 0.2); return new THREE.MeshStandardMaterial({ color: c, roughness: 0.9, fog: false }); };
  for (let i = 0; i < 26; i++) {
    const w = 8 + r() * 8, h = 10 + r() * 10, x = -110 + i * 9 + r() * 4, z = -58 - r() * 30, g = group(p, x, z);
    const wallC = ["#c8a888", "#a8705a", "#d8c8a0", "#8a9aa8", "#b8846a"][i % 5];
    box(g, w, h, 8, fm(wallC), 0, 0, 0);
    const sh = new THREE.Shape(); sh.moveTo(-4.4, 0); sh.lineTo(4.4, 0); sh.lineTo(0, 3 + r() * 2); sh.closePath();
    const roof = new THREE.Mesh(new THREE.ExtrudeGeometry(sh, { depth: w + 0.4, bevelEnabled: false }), fm(["#8a3a2a", "#4a5058", "#6a3a2e"][i % 3])); roof.rotation.y = Math.PI / 2; roof.position.set(-w / 2 - 0.2, h, 0); g.add(roof);
    for (let k = 0; k < 6; k++) { const wnd = new THREE.Mesh(new THREE.PlaneGeometry(1, 1.4), night && r() < 0.45 ? new THREE.MeshBasicMaterial({ color: "#ffc070" }) : M("#2a3040", 0.3)); wnd.position.set(-w / 2 + 1.5 + (k % 3) * (w - 3) / 2, 3 + Math.floor(k / 3) * 4.5, 4.02); g.add(wnd); }
    if (r() < 0.6) box(g, 1.2, 3, 1.2, fm("#8a4a3a"), (r() - 0.5) * w * 0.6, h + 1, -1);
  }
};
/** overhead wires sagging between poles along the far side and across the street */
const wires = (p: THREE.Object3D, night: boolean) => {
  const wm = new THREE.MeshBasicMaterial({ color: night ? "#05060a" : "#26282c" });
  const span = (a: THREE.Vector3, b: THREE.Vector3, sag: number) => {
    const pts = Array.from({ length: 16 }, (_, i) => { const t = i / 15; return a.clone().lerp(b, t).add(new THREE.Vector3(0, -sag * 4 * t * (1 - t), 0)); });
    const m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 24, 0.05, 4), wm); p.add(m);
  };
  const poles = [-60, -30, 0, 30, 60];
  for (const x of poles) { const g = group(p, x + 13, -20.5); cyl(g, 0.22, 0.28, 18, M("#4a3a2c", 0.9), 0, 0, 0); box(g, 3.2, 0.25, 0.25, M("#4a3a2c", 0.9), 0, 16.8, 0); for (const sx of [-1.3, 0, 1.3]) cyl(g, 0.1, 0.1, 0.35, M("#d8d0c0", 0.5), sx, 17.05, 0, 6); }
  for (let i = 0; i < poles.length - 1; i++) for (const sx of [-1.3, 0, 1.3]) span(new THREE.Vector3(poles[i] + 13 + sx, 17.4, -20.5), new THREE.Vector3(poles[i + 1] + 13 + sx, 17.4, -20.5), 1.2);
  // service drops to the houses and one wire across the street, high over the actors
  span(new THREE.Vector3(13, 17.4, -20.5), new THREE.Vector3(-30, 19, 40), 2.5);
  span(new THREE.Vector3(43, 17.4, -20.5), new THREE.Vector3(30, 12, -24.5), 1);
};

/** a few fluffy cumulus clouds high over the rooftops (daylight only): lumpy clusters, white on top, grey underneath */
const cloudsAt = (p: THREE.Object3D, n: number, seed: number) => {
  const r = makeRng(seed);
  const top = new THREE.MeshLambertMaterial({ color: "#ffffff", emissive: new THREE.Color("#dfe8f4"), emissiveIntensity: 0.55, fog: false });
  const under = new THREE.MeshLambertMaterial({ color: "#c8d2e2", emissive: new THREE.Color("#a8b6cc"), emissiveIntensity: 0.45, fog: false });
  const ball = new THREE.IcosahedronGeometry(1, 2);
  for (let i = 0; i < n; i++) {
    const g = group(p, -150 + (i + r() * 0.6) * (300 / n), -150 - r() * 70), y = 62 + r() * 30, len = 16 + r() * 18;
    const puffs = 7 + Math.floor(r() * 6);
    for (let k = 0; k < puffs; k++) {
      const t = k / (puffs - 1), x = (t - 0.5) * len, hump = Math.sin(t * Math.PI), rad = 3.5 + hump * (4 + r() * 3);
      const m = new THREE.Mesh(ball, top); m.position.set(x + (r() - 0.5) * 2, y + hump * 3 + r() * 1.5, (r() - 0.5) * 4); m.scale.set(rad, rad * 0.8, rad * 0.8); g.add(m);
    }
    const base = new THREE.Mesh(ball, under); base.position.set(0, y - 1.5, 0); base.scale.set(len * 0.62, 2.6, 5); g.add(base);   // flat grey underside
  }
};

// ---------------------------------------------------------------- street furniture
const busStop = (p: THREE.Object3D, x: number, z: number, night: boolean) => {
  const g = group(p, x, z), steel = M("#3a4048", 0.4, 0.6), pane = new THREE.MeshStandardMaterial({ color: "#a8c0d0", roughness: 0.05, metalness: 0.2, transparent: true, opacity: 0.35 });
  for (const sx of [-3, 3]) box(g, 0.2, 6.5, 0.2, steel, sx, 0, -1.4);
  box(g, 6.6, 0.25, 3.2, steel, 0, 6.5, -0.2);
  const back = new THREE.Mesh(new THREE.PlaneGeometry(6, 4.8), pane); back.position.set(0, 3.6, -1.45); g.add(back);
  box(g, 5, 0.18, 0.9, M("#5a6a7a", 0.5, 0.3), 0, 1.8, -0.9); for (const sx of [-2, 2]) box(g, 0.15, 1.8, 0.6, steel, sx, 0, -0.9);
  const sg = mk(64, 64); sg.g.fillStyle = "#1e5a9a"; sg.g.beginPath(); sg.g.arc(32, 32, 30, 0, Math.PI * 2); sg.g.fill(); sg.g.fillStyle = "#fff"; sg.g.font = "bold 22px sans-serif"; sg.g.textAlign = "center"; sg.g.fillText("BUS", 32, 40);
  const st = new THREE.CanvasTexture(sg.c); st.colorSpace = THREE.SRGBColorSpace;
  cyl(g, 0.09, 0.09, 7.5, steel, 3.8, 0, 0.6); const disc = new THREE.Mesh(new THREE.CircleGeometry(0.8, 24), new THREE.MeshStandardMaterial({ map: st, roughness: 0.5 })); disc.position.set(3.8, 7.2, 0.7); g.add(disc);
  // a timetable panel, lit at night
  const tt = mk(64, 96); tt.g.fillStyle = "#f2efe8"; tt.g.fillRect(0, 0, 64, 96); tt.g.fillStyle = "#2a2a2e"; for (let y = 12; y < 90; y += 8) tt.g.fillRect(6, y, 20 + (y * 7) % 30, 3);
  const ttT = new THREE.CanvasTexture(tt.c); ttT.colorSpace = THREE.SRGBColorSpace;
  const tm = new THREE.Mesh(new THREE.PlaneGeometry(1.3, 2), new THREE.MeshStandardMaterial({ map: ttT, emissive: new THREE.Color(night ? "#ffffff" : "#000"), emissiveMap: ttT, emissiveIntensity: night ? 0.6 : 0 })); tm.position.set(-2.4, 3.6, -1.4); g.add(tm);
};
const dressing = (p: THREE.Object3D, night: boolean, r: Rng) => {
  const iron = M("#24262a", 0.5, 0.5);
  // bollards along the kerb, leaving the middle clear
  for (const x of [-30, -24, -18, -12, 12, 18, 24]) { const b = group(p, x, -3.2); cyl(b, 0.28, 0.32, 2.2, iron, 0, 0, 0); cyl(b, 0.36, 0.36, 0.2, M("#c8a050", 0.4, 0.7), 0, 1.7, 0); }
  // drain grates in the gutter
  const grate = mk(64, 32); grate.g.fillStyle = "#101012"; grate.g.fillRect(0, 0, 64, 32); grate.g.fillStyle = "#3a3c40"; for (let k = 0; k < 64; k += 8) grate.g.fillRect(k, 0, 4, 32);
  const gT = new THREE.CanvasTexture(grate.c);
  for (const x of [-40, -8, 26, 56]) { const gr = new THREE.Mesh(new THREE.PlaneGeometry(2, 1), new THREE.MeshStandardMaterial({ map: gT, roughness: 0.5, metalness: 0.4 })); gr.rotation.x = -Math.PI / 2; gr.position.set(x, -0.27, -4.9); p.add(gr); }
  // a manhole cover in the road
  const mh = mk(128, 128); mh.g.fillStyle = "#3a3a3e"; mh.g.beginPath(); mh.g.arc(64, 64, 62, 0, Math.PI * 2); mh.g.fill(); mh.g.strokeStyle = "#26262a"; mh.g.lineWidth = 4; for (let k = 16; k < 62; k += 11) { mh.g.beginPath(); mh.g.arc(64, 64, k, 0, Math.PI * 2); mh.g.stroke(); }
  const mhm = new THREE.Mesh(new THREE.CircleGeometry(1.4, 28), new THREE.MeshStandardMaterial({ map: new THREE.CanvasTexture(mh.c), roughness: 0.4, metalness: 0.5 })); mhm.rotation.x = -Math.PI / 2; mhm.position.set(-6, -0.27, -11); p.add(mhm);
  // a post box, a bin, a bench and a bike rack on the far sidewalk; a bin and a planter on the near one
  const pb = group(p, -20, -22); cyl(pb, 0.75, 0.75, 3.2, M("#c8241e", 0.45), 0, 0, 0); const cap = new THREE.Mesh(new THREE.SphereGeometry(0.8, 14, 8, 0, Math.PI * 2, 0, Math.PI / 2), M("#c8241e", 0.45)); cap.position.y = 3.2; pb.add(cap); box(pb, 0.9, 0.12, 0.2, M("#101010"), 0, 2.5, 0.72);
  const bin = group(p, 15, -2.8); cyl(bin, 0.7, 0.62, 2.2, M("#2e4a3a", 0.6, 0.2), 0, 0, 0); cyl(bin, 0.78, 0.78, 0.18, M("#1e2e26", 0.6, 0.2), 0, 2.2, 0);
  const bench = group(p, 36, -21.5); const bw = M("#7a5232", 0.75); for (const sx of [-2.4, 2.4]) box(bench, 0.25, 1.8, 1.5, iron, sx, 0, 0); for (let k = 0; k < 3; k++) box(bench, 5.4, 0.16, 0.42, bw, 0, 1.8, -0.5 + k * 0.5); for (let k = 0; k < 2; k++) box(bench, 5.4, 0.36, 0.16, bw, 0, 2.5 + k * 0.55, -0.75);
  const rack = group(p, 6, -22); for (let k = 0; k < 4; k++) { const hoop = new THREE.Mesh(new THREE.TorusGeometry(0.9, 0.08, 6, 16, Math.PI), iron); hoop.position.set(k * 1.2, 0, 0); hoop.rotation.y = Math.PI / 2; rack.add(hoop); }
  for (const x of [-16, 10]) { const pl = group(p, x, 6.5); box(pl, 2.4, 1.2, 2.4, M("#8a8478", 0.9), 0, 0, 0); for (let k = 0; k < 6; k++) { const b = new THREE.Mesh(new THREE.IcosahedronGeometry(0.5 + r() * 0.3, 0), M(["#3a6a32", "#4a7a3a"][k % 2], 0.9)); b.position.set((r() - 0.5) * 1.6, 1.5 + r() * 0.6, (r() - 0.5) * 1.6); b.castShadow = true; pl.add(b); } }
  // a parked car, nose out of frame, on the far side of the road
  const car = group(p, 46, -15.5), cc = M("#7a2a2a", 0.35, 0.3);
  box(car, 9, 2, 4, cc, 0, 0.4, 0); box(car, 5, 1.9, 3.7, cc, -0.5, 2.4, 0);
  for (const sx of [-1, 1]) { const w = new THREE.Mesh(new THREE.PlaneGeometry(4.5, 1.5), M(night ? "#0c1018" : "#8aa8c0", 0.05, 0.5)); w.position.set(-0.5, 3.25, sx * 1.86); w.rotation.y = sx < 0 ? Math.PI : 0; car.add(w); }
  for (const a of [-3, 3]) for (const b of [-2, 2]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(0.85, 0.85, 0.6, 14), M("#141416", 0.8)); w.rotation.x = Math.PI / 2; w.position.set(a, 0.55, b); w.castShadow = true; car.add(w); }
  car.position.y = -0.3;
  void night;
};

/** Dex's porch: a house front right behind the actors, with a porch roof on posts, steps, a rail and the porch lamp */
const porch = (p: THREE.Object3D, night: boolean, seed: number) => {
  const r = makeRng(seed), g = group(p, 0, -5);
  const wall = new THREE.MeshStandardMaterial({ map: tex(boardsCanvas("#7a9ab0", seed), [3, 2]), roughness: 0.85 });
  wbox(g, 30, 14, 10, wall, 0, 0, -5.45);
  const deck = new THREE.MeshStandardMaterial({ map: tex(boardsCanvas("#8a6a4a", seed + 1), [4, 1.2]), roughness: 0.8 });
  wbox(g, 18, 0.6, 7, deck, 0, -0.6, 3.5);                                                    // deck (the actors stand on it at y 0)
  for (const [x, z] of [[-8.6, 6.6], [8.6, 6.6]]) box(g, 0.5, 7.6, 0.5, M("#ece6da", 0.7), x, 0, z);
  box(g, 18.4, 0.5, 7.6, M("#ece6da", 0.7), 0, 7.6, 3.4);
  roofAt(group(g, 0, 3.6), 18.4, 6.6, 8.1, 1.4, "#5a3a30", seed, r);
  for (const sx of [-1, 1]) { for (let k = 0; k < 9; k++) box(g, 0.14, 2.2, 0.14, M("#ece6da", 0.7), sx * (3.4 + k * 0.6), 0, 6.8); box(g, 5.6, 0.2, 0.3, M("#ece6da", 0.7), sx * 5.9, 2.2, 6.8); }
  for (let k = 0; k < 3; k++) box(g, 6, 0.3, 1, M("#8a6a4a", 0.8), 0, -0.6 - k * 0.3, 7.4 + k);   // steps down to the path
  doorAt(g, 0, "#2a3a4a", { night, k: 3, r, num: 7 });
  for (const sx of [-1, 1]) windowAt(g, sx * 5.6, 2.0, 2.6, 3.4, { night, lit: night, frame: "#ece6da", shutter: "#2a3a4a", k: sx + 5, r });
  for (const sx of [-1, 1]) windowAt(g, sx * 6, 8.8, 2.2, 2.8, { night, lit: night && sx > 0, frame: "#ece6da", k: sx + 8, r });
  // the porch lamp: a lantern hanging from the porch roof just in front of the door. Its light comes from a
  // streetLamps effect or a practical light the shot places (so the story can control it); this is the fixture only
  const l = group(g, 2.6, 3.2); box(l, 0.08, 1.2, 0.08, M("#1c1c20", 0.5, 0.5), 0, 6.4, 0);
  box(l, 0.7, 0.9, 0.7, night ? new THREE.MeshStandardMaterial({ color: "#ffdca0", emissive: new THREE.Color("#ffc070"), emissiveIntensity: 1.3 }) : M("#e8e0c8", 0.3), 0, 5.5, 0);
  box(l, 0.9, 0.14, 0.9, M("#1c1c20", 0.5, 0.5), 0, 6.4, 0); box(l, 0.8, 0.1, 0.8, M("#1c1c20", 0.5, 0.5), 0, 5.4, 0);
  // a chair, a doormat, a pair of boots
  const ch = group(g, -5.5, 3.5, 0.3); for (const [a, b] of [[-0.8, -0.8], [0.8, -0.8], [-0.8, 0.8], [0.8, 0.8]]) box(ch, 0.16, 1.8, 0.16, M("#5a4030", 0.8), a, 0, b); box(ch, 1.9, 0.2, 1.9, M("#6a4a36", 0.8), 0, 1.8, 0); for (let k = 0; k < 4; k++) box(ch, 0.25, 2.2, 0.15, M("#6a4a36", 0.8), -0.75 + k * 0.5, 2, -0.85);
  box(g, 3, 0.05, 1.6, M("#8a3a2a", 0.95), 0, 0.01, 1.2);
  for (const bx of [3.6, 4.4]) box(g, 0.6, 1, 1.1, M("#3a2a1e", 0.7), bx, 0, 0.9);
};
const boardsCanvas = (color: string, seed: number) => {
  const { c, g } = mk(256, 256), r = makeRng(seed); g.fillStyle = color; g.fillRect(0, 0, 256, 256);
  for (let row = 0; row < 16; row++) { g.fillStyle = jitter(color, r, 0.07); g.fillRect(0, row * 16 + 1, 256, 14); g.fillStyle = "rgba(0,0,0,0.35)"; g.fillRect(0, row * 16, 256, 2); if (r() < 0.5) { g.fillStyle = "rgba(0,0,0,0.25)"; g.fillRect(r() * 256, row * 16, 2, 16); } }
  for (let i = 0; i < 1800; i++) { g.fillStyle = r() < 0.5 ? "rgba(0,0,0,0.05)" : "rgba(255,255,255,0.05)"; g.fillRect(r() * 256, r() * 256, 3, 1); }
  return c;
};

// ---------------------------------------------------------------- the set
const HOUSES: House[] = [
  { w: 10, storeys: 3, wall: "plaster", color: "#d8c8a8", roof: "#7a3a2e", frame: "#f2efe8", shutter: "#3a5a4a", door: "#2a4a3a" },
  { w: 11, storeys: 2, wall: "brick", color: "#9a4a36", roof: "#4a4a52", frame: "#ece6da", door: "#6a2a2a" },
  { w: 9, storeys: 3, wall: "plaster", color: "#a8b8c0", roof: "#5a3a30", frame: "#f2efe8", shutter: "#2a3a5a", door: "#c8a03a" },
  { w: 14, storeys: 2, wall: "plaster", color: "#e8d8b8", roof: "#7a3a2e", frame: "#2a2a2e", door: "#1e2420", shop: { name: "BAKERY", color: "#2e4a3a" } },
  { w: 10, storeys: 3, wall: "brick", color: "#8a5a44", roof: "#4a4a52", frame: "#f2efe8", shutter: "#5a2a2a", door: "#1e2a4a" },
  { w: 9, storeys: 2, wall: "plaster", color: "#c8a8a0", roof: "#6a3a2e", frame: "#f2efe8", shutter: "#4a5a6a", door: "#3a5a3a" },
  { w: 11, storeys: 3, wall: "plaster", color: "#b8c8a8", roof: "#5a3a30", frame: "#ece6da", door: "#6a3a5a" },
  { w: 10, storeys: 2, wall: "brick", color: "#7a4a3a", roof: "#4a4a52", frame: "#ece6da", shutter: "#2a4a3a", door: "#c8643a" },
  { w: 12, storeys: 3, wall: "plaster", color: "#d8b890", roof: "#7a3a2e", frame: "#f2efe8", shutter: "#3a3a5a", door: "#2a2a2e" },
];

export const buildOldTown = (scene: THREE.Scene, p: OldTownParams) => {
  const night = !!p.night, s = p.seed ?? 31, r = makeRng(s), wet = p.wet ?? 0.5;
  const root = new THREE.Group(); scene.add(root);
  if (p.porch) {
    porch(root, night, s + 400);
    // a front garden path and grass beyond the steps; the street lies far behind the camera
    const grass = new THREE.Mesh(new THREE.PlaneGeometry(200, 80), M(night ? "#1e2e1e" : "#5a8a3a", 1)); grass.rotation.x = -Math.PI / 2; grass.position.set(0, -1.5, 30); grass.receiveShadow = true; root.add(grass);
    const path = new THREE.Mesh(new THREE.PlaneGeometry(4, 40), paversMat(s)); path.rotation.x = -Math.PI / 2; path.position.set(0, -1.47, 24); path.receiveShadow = true; root.add(path);
    return;
  }
  // ground: near sidewalk, kerb, gutter, road, far kerb, far sidewalk
  const pav = paversMat(s); (pav.map as THREE.Texture).repeat.set(30, 4.25); (pav.bumpMap as THREE.Texture).repeat.set(30, 4.25); (pav.roughnessMap as THREE.Texture).repeat.set(30, 4.25);
  const near = new THREE.Mesh(new THREE.PlaneGeometry(240, 34), pav); near.rotation.x = -Math.PI / 2; near.position.set(0, 0, 13); near.receiveShadow = true; root.add(near);
  const cob = cobblesMat(s + 1, wet, night); for (const t of [cob.map, cob.bumpMap, cob.roughnessMap]) (t as THREE.Texture).repeat.set(30, 1.75);
  const road = new THREE.Mesh(new THREE.PlaneGeometry(240, 14), cob); road.rotation.x = -Math.PI / 2; road.position.set(0, -0.3, -11); road.receiveShadow = true; root.add(road);
  const far = paversMat(s + 2); for (const t of [far.map, far.bumpMap, far.roughnessMap]) (t as THREE.Texture).repeat.set(30, 0.85);
  const fw = new THREE.Mesh(new THREE.PlaneGeometry(240, 7), far); fw.rotation.x = -Math.PI / 2; fw.position.set(0, 0, -21.5); fw.receiveShadow = true; root.add(fw);
  // kerb stones: individual blocks with hairline gaps, and a darker gutter strip
  for (const z of [-4.1, -17.9]) for (let x = -120; x < 120; x += 2.4) box(root, 2.32, 0.3, 0.6, M(jitter("#9a968c", r, 0.06), 0.9), x, -0.3, z);
  const gut = new THREE.Mesh(new THREE.PlaneGeometry(240, 1), M("#2a2826", 0.5)); gut.rotation.x = -Math.PI / 2; gut.position.set(0, -0.28, -4.9); root.add(gut);
  // the row of houses along the far sidewalk, repeated with variations to fill a wide pan
  let x = -54;
  for (let i = 0; i < 14; i++) {
    const h = HOUSES[i % HOUSES.length], hh = { ...h, shop: i === 3 ? h.shop : undefined };
    house(root, x + h.w / 2, -25, hh, night, s * 13 + i * 101, 3 + i * 2);
    x += h.w + 0.05;
  }
  busStop(root, 22, -1.6, night);
  dressing(root, night, r);
  wires(root, night);
  backTown(root, night, s + 8);
  rooftops(root, night, s + 7);
  if (p.church !== false) churchAt(root, -16, -48, night, s + 9);
  if (p.hill !== false) hillAt(root, night, s + 11);
  if (!night) cloudsAt(root, p.clouds ?? 6, s + 13);
};
