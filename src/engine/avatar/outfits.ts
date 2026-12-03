// Clothing is flat print on the boxes: canvas textures for the torso front, torso sides/back, sleeves and legs.
import * as THREE from "three";
import { drawFace, EXPRESSIONS, faceKey, type FaceOpts } from "./faces";

import type { CharacterDef } from "../../schema/cast";
export type TorsoPrint = CharacterDef["outfit"]["torso"];
export type Outfit = CharacterDef["outfit"];

const cache = new Map<string, THREE.Texture>();
const tex = (key: string, w: number, h: number, draw: (g: CanvasRenderingContext2D) => void) => {
  let t = cache.get(key);
  if (!t) {
    const c = document.createElement("canvas");
    c.width = w; c.height = h;
    draw(c.getContext("2d")!);
    t = new THREE.CanvasTexture(c);
    t.colorSpace = THREE.SRGBColorSpace;
    t.anisotropy = 8;
    cache.set(key, t);
  }
  return t;
};

// ---------------------------------------------------------------- fabric detail (2026-12-03)
// Every garment gets a weave grain, soft fold shading and stitched seams, so a shirt reads as cloth, not paint.
let seedN = 1;
const rnd = () => { seedN = (seedN * 16807) % 2147483647; return seedN / 2147483647; };
const DARK = (a: number) => `rgba(0,0,0,${a})`, LIGHT = (a: number) => `rgba(255,255,255,${a})`;
const fabric = (g: CanvasRenderingContext2D, w: number, h: number, key: string, o: { folds?: boolean; edges?: boolean } = {}) => {
  seedN = 1 + [...key].reduce((s, c) => (s * 31 + c.charCodeAt(0)) % 100000, 7);
  // weave grain: tiny dark and light specks
  for (let i = 0; i < (w * h) / 60; i++) { g.fillStyle = rnd() < 0.5 ? DARK(0.05) : LIGHT(0.04); g.fillRect(rnd() * w, rnd() * h, 2, 2); }
  if (o.folds !== false) for (let i = 0; i < 4; i++) {
    // soft vertical folds: a dark and a light streak side by side
    const x = (0.12 + rnd() * 0.76) * w, len = (0.25 + rnd() * 0.4) * h, y = h - len - rnd() * 0.1 * h, fw = 0.05 * w;
    const gd = g.createLinearGradient(x - fw, 0, x + fw, 0);
    gd.addColorStop(0, DARK(0)); gd.addColorStop(0.45, DARK(0.07)); gd.addColorStop(0.55, LIGHT(0.05)); gd.addColorStop(1, LIGHT(0));
    g.fillStyle = gd; g.fillRect(x - fw, y, fw * 2, len);
  }
  if (o.edges !== false) {
    // ambient darkening toward the box edges so the faces have shape
    for (const [x0, x1] of [[0, 0.1], [1, 0.9]] as const) { const gd = g.createLinearGradient(x0 * w, 0, x1 * w, 0); gd.addColorStop(0, DARK(0.12)); gd.addColorStop(1, DARK(0)); g.fillStyle = gd; g.fillRect(Math.min(x0, x1) * w, 0, 0.1 * w, h); }
  }
};
/** a dashed stitch line */
const stitch = (g: CanvasRenderingContext2D, pts: [number, number][], color = "rgba(0,0,0,0.3)", width = 2, dash = [6, 5]) => {
  g.save(); g.setLineDash(dash); g.strokeStyle = color; g.lineWidth = width; g.beginPath();
  pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.stroke(); g.restore();
};
/** ribbed band (hems, cuffs, collars): vertical ribs */
const ribs = (g: CanvasRenderingContext2D, x: number, y: number, w: number, h: number, color: string) => {
  g.fillStyle = color; g.fillRect(x, y, w, h);
  for (let u = x; u < x + w; u += 6) { g.fillStyle = DARK(0.14); g.fillRect(u, y, 2, h); }
  g.fillStyle = DARK(0.18); g.fillRect(x, y, w, 2);
};
const zip = (g: CanvasRenderingContext2D, x: number, y0: number, y1: number, metal = "#c8c4bc") => {
  g.fillStyle = DARK(0.35); g.fillRect(x - 4, y0, 8, y1 - y0);
  g.fillStyle = metal; for (let y = y0; y < y1; y += 7) { g.fillRect(x - 5, y, 4, 3); g.fillRect(x + 1, y + 3, 4, 3); }
  g.fillRect(x - 6, y0 + 8, 12, 18); g.fillRect(x - 2, y0 + 26, 4, 12); // pull tab
};
const shade = (hex: string, k: number) => { const c = new THREE.Color(hex); c.multiplyScalar(k); return "#" + c.getHexString(); };

const hem = (g: CanvasRenderingContext2D, S: number, trim: string, u0 = 0, u1 = 1) => {
  g.fillStyle = trim;
  g.fillRect(u0 * S, 0.935 * S, (u1 - u0) * S, 0.012 * S);
  g.fillRect(u0 * S, 0.968 * S, (u1 - u0) * S, 0.012 * S);
};

const knit = (g: CanvasRenderingContext2D, w: number, h: number, color: string) => {
  // cable knit: columns of twisted ropes between purl channels
  const col = 0.16 * w;
  for (let x = 0; x < w; x += col) {
    g.fillStyle = DARK(0.12); g.fillRect(x, 0, col * 0.18, h);
    for (let y = 0; y < h; y += col * 0.7) {
      g.strokeStyle = LIGHT(0.16); g.lineWidth = 3;
      g.beginPath(); g.ellipse(x + col * 0.58, y + col * 0.35, col * 0.28, col * 0.32, 0.6, 0, Math.PI * 2); g.stroke();
      g.strokeStyle = DARK(0.18); g.beginPath(); g.ellipse(x + col * 0.62, y + col * 0.38, col * 0.28, col * 0.32, 0.6, 0.2, Math.PI); g.stroke();
    }
  }
};
const quilt = (g: CanvasRenderingContext2D, w: number, h: number, bands = 5) => {
  // puffer: each band bulges (light in the middle, dark seam lines)
  for (let i = 0; i < bands; i++) {
    const y = (i / bands) * h, bh = h / bands, gd = g.createLinearGradient(0, y, 0, y + bh);
    gd.addColorStop(0, DARK(0.22)); gd.addColorStop(0.45, LIGHT(0.12)); gd.addColorStop(1, DARK(0.25));
    g.fillStyle = gd; g.fillRect(0, y, w, bh);
  }
};
const graphic = (g: CanvasRenderingContext2D, S: number, kind: string, color: string, n?: number) => {
  g.save(); g.translate(0.5 * S, 0.47 * S); g.fillStyle = color; g.strokeStyle = color; g.lineWidth = 0.03 * S;
  const r = 0.17 * S;
  if (kind === "star") { g.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + (i * Math.PI) / 5, rr = i % 2 ? r * 0.45 : r; g.lineTo(Math.cos(a) * rr, Math.sin(a) * rr); } g.closePath(); g.fill(); }
  if (kind === "heart") { g.beginPath(); g.moveTo(0, r * 0.9); g.bezierCurveTo(-r * 1.4, -r * 0.1, -r * 0.6, -r * 1.1, 0, -r * 0.4); g.bezierCurveTo(r * 0.6, -r * 1.1, r * 1.4, -r * 0.1, 0, r * 0.9); g.fill(); }
  if (kind === "bolt") { g.beginPath(); for (const [x, y] of [[0.2, -1], [-0.45, 0.1], [0, 0.1], [-0.2, 1], [0.45, -0.15], [0, -0.15]]) g.lineTo(x * r, y * r); g.closePath(); g.fill(); }
  if (kind === "planet") { g.beginPath(); g.arc(0, 0, r * 0.6, 0, Math.PI * 2); g.fill(); g.beginPath(); g.ellipse(0, 0, r * 1.15, r * 0.32, -0.35, 0, Math.PI * 2); g.stroke(); }
  if (kind === "wave") for (let k = 0; k < 3; k++) { g.beginPath(); for (let x = -r; x <= r; x += 4) g.lineTo(x, (k - 1) * r * 0.5 + Math.sin((x / r) * Math.PI * 2) * r * 0.15); g.stroke(); }
  if (kind === "number") { g.font = `bold ${Math.round(r * 1.9)}px sans-serif`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(String(n ?? 7), 0, 0); }
  g.restore();
  // printed ink is slightly worn
  for (let i = 0; i < 160; i++) { g.fillStyle = "rgba(0,0,0,0.08)"; g.fillRect(0.3 * S + rnd() * 0.4 * S, 0.27 * S + rnd() * 0.4 * S, 2, 2); }
};

const body = (g: CanvasRenderingContext2D, S: number, p: TorsoPrint) => {
  g.fillStyle = p.color; g.fillRect(0, 0, S, S);
  if (p.kind === "stripes") {
    const n = p.bands ?? 7; g.fillStyle = p.color2;
    for (let i = 0; i < n; i++) g.fillRect(0, ((i * 2 + 1) / (n * 2)) * S, S, S / (n * 2));
  }
  if (p.kind === "plaid") {
    g.fillStyle = p.color2; g.globalAlpha = 0.55;
    for (let i = 0; i < 4; i++) { g.fillRect(((i * 2 + 1) / 8) * S, 0, S / 8, S); g.fillRect(0, ((i * 2 + 1) / 8) * S, S, S / 8); }
    g.globalAlpha = 1;
  }
  if (p.kind === "sweater") knit(g, S, S, p.color);
  if (p.kind === "puffer") quilt(g, S, S);
  if (p.kind === "overalls") { g.fillStyle = p.denim; g.fillRect(0, 0.55 * S, S, 0.45 * S); }
};

/** torso front (2x2 studs). Varsity layout measured on the reference hero (report B 1.6). */
export const torsoFront = (p: TorsoPrint, detail = true) =>
  tex("tf" + JSON.stringify(p) + detail, 512, 512, (g) => {
    const S = 512;
    body(g, S, p);
    if (p.kind === "varsity") {
      const trim = p.trim ?? "#f2efec";
      g.fillStyle = p.strip; g.fillRect(0.38 * S, 0, 0.205 * S, S);
      g.fillStyle = trim;
      for (const v of [0.09, 0.27, 0.45, 0.62, 0.79, 0.96]) { g.beginPath(); g.arc(0.36 * S, v * S, 0.015 * S, 0, Math.PI * 2); g.fill(); }
      for (const [u, lean] of [[0.17, 1], [0.87, -1]] as const) {
        g.save(); g.translate(u * S, 0.72 * S); g.rotate((lean * 6 * Math.PI) / 180); g.fillRect(-0.01 * S, -0.15 * S, 0.02 * S, 0.3 * S); g.restore();
      }
      hem(g, S, trim, 0, 0.33); hem(g, S, trim, 0.64, 1);
    }
    if (p.kind === "coat") {
      const dark = "rgba(0,0,0,0.28)", light = "rgba(255,255,255,0.16)";
      g.fillStyle = light; g.beginPath(); g.moveTo(0.5 * S, 0.3 * S); g.lineTo(0.2 * S, 0); g.lineTo(0.5 * S, 0); g.closePath(); g.fill();        // collar, two lapels
      g.beginPath(); g.moveTo(0.5 * S, 0.3 * S); g.lineTo(0.8 * S, 0); g.lineTo(0.5 * S, 0); g.closePath(); g.fill();
      g.strokeStyle = dark; g.lineWidth = 0.014 * S; g.beginPath(); g.moveTo(0.2 * S, 0); g.lineTo(0.5 * S, 0.3 * S); g.lineTo(0.8 * S, 0); g.stroke();
      g.beginPath(); g.moveTo(0.5 * S, 0.3 * S); g.lineTo(0.5 * S, S); g.stroke();                                                                   // front seam
      g.fillStyle = p.trim; for (const v of [0.4, 0.52, 0.76, 0.88]) { g.beginPath(); g.arc(0.56 * S, v * S, 0.024 * S, 0, Math.PI * 2); g.fill(); } // buttons
      g.fillStyle = dark; g.fillRect(0, 0.6 * S, S, 0.085 * S);                                                                                       // belt
      g.fillStyle = p.trim; g.fillRect(0.44 * S, 0.59 * S, 0.12 * S, 0.105 * S); g.fillStyle = p.color; g.fillRect(0.465 * S, 0.615 * S, 0.07 * S, 0.055 * S);
      g.strokeStyle = dark; for (const u of [0.1, 0.68]) g.strokeRect(u * S, 0.76 * S, 0.22 * S, 0.16 * S);                                           // pockets
      g.fillStyle = light; for (const u of [0.1, 0.68]) g.fillRect(u * S, 0.76 * S, 0.22 * S, 0.045 * S);
    }
    if (p.kind === "hoodie") {
      if (p.zip) { g.fillStyle = p.inner ?? "#e8e4dc"; g.beginPath(); g.moveTo(0.4 * S, 0); g.lineTo(0.6 * S, 0); g.lineTo(0.5 * S, 0.14 * S); g.closePath(); g.fill(); }
      else { g.fillStyle = DARK(0.3); g.beginPath(); g.ellipse(0.5 * S, 0, 0.17 * S, 0.08 * S, 0, 0, Math.PI); g.fill(); }  // neck opening
      const sc = p.strings ?? "#f2efe8";
      for (const u of [0.43, 0.57]) { g.fillStyle = sc; g.fillRect(u * S - 4, 0.04 * S, 8, 0.26 * S); g.fillStyle = shade(sc, 0.7); g.fillRect(u * S - 6, 0.3 * S, 12, 0.04 * S); }
      // kangaroo pocket: trapezoid with stitched edges and dark openings
      const pk: [number, number][] = [[0.22 * S, 0.88 * S], [0.3 * S, 0.62 * S], [0.7 * S, 0.62 * S], [0.78 * S, 0.88 * S]];
      g.fillStyle = shade(p.color, 0.92); g.beginPath(); pk.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); g.fill();
      stitch(g, [...pk, pk[0]], "rgba(0,0,0,0.35)", 3);
      g.strokeStyle = DARK(0.4); g.lineWidth = 5; for (const [a, b] of [[pk[0], pk[1]], [pk[3], pk[2]]]) { g.beginPath(); g.moveTo(a[0], a[1]); g.lineTo(b[0], b[1]); g.stroke(); }
      if (p.zip) zip(g, 0.5 * S, 0.14 * S, 0.9 * S);
      ribs(g, 0, 0.9 * S, S, 0.1 * S, shade(p.color, 0.9));
    }
    if (p.kind === "jacket") {
      const trim = p.trim ?? shade(p.color, 0.75);
      g.fillStyle = p.inner; g.fillRect(0.36 * S, 0, 0.28 * S, S);
      g.fillStyle = DARK(0.25); g.fillRect(0.355 * S, 0, 10, S); g.fillRect(0.645 * S - 10, 0, 10, S);  // the jacket's edges cast onto the tee
      zip(g, 0.34 * S, 0.05 * S, 0.92 * S); zip(g, 0.66 * S, 0.05 * S, 0.92 * S);
      g.fillStyle = trim; g.fillRect(0.08 * S, 0.22 * S, 0.2 * S, 0.05 * S);                           // chest pocket flap
      stitch(g, [[0.08 * S, 0.27 * S], [0.08 * S, 0.42 * S], [0.28 * S, 0.42 * S], [0.28 * S, 0.27 * S]]);
      for (const u of [0.12, 0.88]) { g.strokeStyle = DARK(0.35); g.lineWidth = 5; g.beginPath(); g.moveTo(u * S, 0.6 * S); g.lineTo(u * S + (u < 0.5 ? 0.12 : -0.12) * S, 0.8 * S); g.stroke(); } // slash pockets
      stitch(g, [[0.15 * S, 0], [0.18 * S, 0.5 * S]]); stitch(g, [[0.85 * S, 0], [0.82 * S, 0.5 * S]]);
      ribs(g, 0, 0.92 * S, 0.34 * S, 0.08 * S, trim); ribs(g, 0.66 * S, 0.92 * S, 0.34 * S, 0.08 * S, trim);
    }
    if (p.kind === "suit") {
      g.fillStyle = p.shirt; g.beginPath(); g.moveTo(0.33 * S, 0); g.lineTo(0.67 * S, 0); g.lineTo(0.5 * S, 0.5 * S); g.closePath(); g.fill();
      g.fillStyle = p.tie; g.beginPath(); g.moveTo(0.46 * S, 0.02 * S); g.lineTo(0.54 * S, 0.02 * S); g.lineTo(0.52 * S, 0.08 * S); g.lineTo(0.56 * S, 0.42 * S); g.lineTo(0.5 * S, 0.5 * S); g.lineTo(0.44 * S, 0.42 * S); g.lineTo(0.48 * S, 0.08 * S); g.closePath(); g.fill();
      g.fillStyle = DARK(0.2); g.fillRect(0.47 * S, 0.02 * S, 0.06 * S, 0.06 * S);
      const lap = shade(p.color, 0.8);
      for (const sx of [-1, 1]) {   // lapels with a notch
        g.fillStyle = lap; g.beginPath(); g.moveTo((0.5 - sx * 0.17) * S, 0); g.lineTo((0.5 - sx * 0.27) * S, 0.12 * S); g.lineTo((0.5 - sx * 0.22) * S, 0.16 * S); g.lineTo(0.5 * S, 0.5 * S); g.lineTo((0.5 - sx * 0.11) * S, 0.05 * S); g.closePath(); g.fill();
      }
      g.strokeStyle = DARK(0.4); g.lineWidth = 3; g.beginPath(); g.moveTo(0.5 * S, 0.5 * S); g.lineTo(0.5 * S, S); g.stroke();
      g.fillStyle = shade(p.color, 0.6); for (const v of [0.6, 0.74]) { g.beginPath(); g.arc(0.53 * S, v * S, 0.018 * S, 0, Math.PI * 2); g.fill(); }
      g.fillStyle = DARK(0.3); g.fillRect(0.08 * S, 0.72 * S, 0.24 * S, 0.03 * S); g.fillRect(0.68 * S, 0.72 * S, 0.24 * S, 0.03 * S); // flap pockets
      g.fillRect(0.68 * S, 0.27 * S, 0.18 * S, 0.02 * S);                                                                                  // breast pocket
      g.fillStyle = p.shirt; g.fillRect(0.7 * S, 0.24 * S, 0.06 * S, 0.03 * S);                                                          // pocket square
    }
    if (p.kind === "sweater") {
      if (p.color2) { g.fillStyle = p.color2; g.fillRect(0, 0.18 * S, S, 0.12 * S); g.fillStyle = p.color; for (let x = 0; x < S; x += 0.08 * S) { g.beginPath(); g.moveTo(x, 0.24 * S); g.lineTo(x + 0.04 * S, 0.19 * S); g.lineTo(x + 0.08 * S, 0.24 * S); g.lineTo(x + 0.04 * S, 0.29 * S); g.closePath(); g.fill(); } }
      ribs(g, 0.3 * S, 0, 0.4 * S, 0.06 * S, shade(p.color, 0.88));
      ribs(g, 0, 0.88 * S, S, 0.12 * S, shade(p.color, 0.88));
    }
    if (p.kind === "tee") {
      g.strokeStyle = shade(p.color, 0.75); g.lineWidth = 12; g.beginPath(); g.ellipse(0.5 * S, 0, 0.17 * S, 0.09 * S, 0, 0, Math.PI); g.stroke();
      if ((p.print ?? "star") !== "none") graphic(g, S, p.print ?? "star", p.printColor ?? "#f2efe8", p.number);
      stitch(g, [[0, 0.96 * S], [S, 0.96 * S]]);
    }
    if (p.kind === "overalls") {
      g.fillStyle = p.denim; g.fillRect(0.22 * S, 0.22 * S, 0.56 * S, 0.4 * S);               // bib
      stitch(g, [[0.25 * S, 0.25 * S], [0.75 * S, 0.25 * S], [0.75 * S, 0.62 * S]], "#d8902a", 3);
      stitch(g, [[0.25 * S, 0.25 * S], [0.25 * S, 0.62 * S]], "#d8902a", 3);
      g.strokeStyle = "#d8902a"; g.setLineDash([6, 5]); g.lineWidth = 3; g.strokeRect(0.36 * S, 0.33 * S, 0.28 * S, 0.18 * S); g.setLineDash([]);  // bib pocket
      for (const u of [0.28, 0.72]) {
        g.fillStyle = p.denim; g.fillRect(u * S - 0.06 * S, 0, 0.12 * S, 0.24 * S);              // straps
        g.fillStyle = "#c8b070"; g.beginPath(); g.arc(u * S, 0.25 * S, 0.03 * S, 0, Math.PI * 2); g.fill(); // buttons
      }
      stitch(g, [[0.5 * S, 0.62 * S], [0.5 * S, S]], "#d8902a", 3);
    }
    if (p.kind === "raincoat") {
      // glossy rubberised cloth: soft vertical highlights, a placket with toggles, big flap pockets
      for (const [u, w, a] of [[0.12, 0.08, 0.22], [0.3, 0.04, 0.14], [0.78, 0.06, 0.18]] as const) {
        const gd = g.createLinearGradient(u * S, 0, (u + w) * S, 0);
        gd.addColorStop(0, "rgba(255,255,255,0)"); gd.addColorStop(0.5, `rgba(255,255,255,${a})`); gd.addColorStop(1, "rgba(255,255,255,0)");
        g.fillStyle = gd; g.fillRect(u * S, 0, w * S, S);
      }
      const tr = p.trim ?? shade(p.color, 0.72), tog = p.toggles ?? "#efe6d2";
      g.fillStyle = shade(p.color, 0.82); g.fillRect(0.46 * S, 0, 0.1 * S, S);                         // placket
      stitch(g, [[0.46 * S, 0], [0.46 * S, S]], "rgba(0,0,0,0.35)", 3); stitch(g, [[0.56 * S, 0], [0.56 * S, S]], "rgba(0,0,0,0.35)", 3);
      for (const v of [0.2, 0.42, 0.64, 0.86]) {
        g.fillStyle = "#3a2a1e"; g.fillRect(0.4 * S, v * S - 3, 0.22 * S, 6);                          // cord loop
        g.fillStyle = tog; g.beginPath(); g.roundRect(0.47 * S, v * S - 0.025 * S, 0.08 * S, 0.05 * S, 8); g.fill();  // toggle
        g.fillStyle = "rgba(0,0,0,0.25)"; g.fillRect(0.47 * S, v * S + 0.012 * S, 0.08 * S, 4);
      }
      for (const u of [0.08, 0.66]) {
        g.fillStyle = shade(p.color, 0.9); g.fillRect(u * S, 0.6 * S, 0.26 * S, 0.26 * S);              // pocket
        g.fillStyle = tr; g.fillRect(u * S - 4, 0.58 * S, 0.26 * S + 8, 0.07 * S);                     // flap
        g.fillStyle = "rgba(0,0,0,0.3)"; g.fillRect(u * S - 4, 0.65 * S, 0.26 * S + 8, 4);
        stitch(g, [[u * S, 0.86 * S], [u * S + 0.26 * S, 0.86 * S]], "rgba(0,0,0,0.3)", 3);
      }
      g.fillStyle = tr; g.fillRect(0, 0.95 * S, S, 0.05 * S);                                            // hem band
    }
    if (p.kind === "puffer") {
      zip(g, 0.5 * S, 0, S);
      g.fillStyle = shade(p.trim ?? p.color, 0.85); g.fillRect(0.3 * S, 0, 0.4 * S, 0.1 * S);      // high collar
      for (const u of [0.14, 0.86]) { g.strokeStyle = DARK(0.4); g.lineWidth = 5; g.beginPath(); g.moveTo(u * S, 0.66 * S); g.lineTo(u * S, 0.86 * S); g.stroke(); }
    }
    if (detail) {
      fabric(g, S, S, "tf" + p.kind + p.color);
      stitch(g, [[0.02 * S, 0], [0.02 * S, S]]); stitch(g, [[0.98 * S, 0], [0.98 * S, S]]); // side seams
    }
  });

export const torsoSide = (p: TorsoPrint, detail = true) =>
  tex("ts" + JSON.stringify(p) + detail, 256, 256, (g) => {
    body(g, 256, p);
    if (p.kind === "varsity") hem(g, 256, p.trim ?? "#f2efec");
    if (p.kind === "coat") { g.fillStyle = "rgba(0,0,0,0.28)"; g.fillRect(0, 0.6 * 256, 256, 0.085 * 256); }
    if (p.kind === "hoodie") ribs(g, 0, 0.9 * 256, 256, 0.1 * 256, shade(p.color, 0.9));
    if (p.kind === "jacket") ribs(g, 0, 0.92 * 256, 256, 0.08 * 256, p.trim ?? shade(p.color, 0.75));
    if (p.kind === "sweater") ribs(g, 0, 0.88 * 256, 256, 0.12 * 256, shade(p.color, 0.88));
    if (p.kind === "overalls") { g.fillStyle = p.denim; g.fillRect(0.4 * 256, 0, 0.2 * 256, 0.55 * 256); }
    if (p.kind === "raincoat") {
      const gd = g.createLinearGradient(0.3 * 256, 0, 0.5 * 256, 0); gd.addColorStop(0, "rgba(255,255,255,0)"); gd.addColorStop(0.5, "rgba(255,255,255,0.2)"); gd.addColorStop(1, "rgba(255,255,255,0)");
      g.fillStyle = gd; g.fillRect(0.3 * 256, 0, 0.2 * 256, 256);
      g.fillStyle = p.trim ?? shade(p.color, 0.72); g.fillRect(0, 0.95 * 256, 256, 0.05 * 256);
    }
    if (detail) fabric(g, 256, 256, "ts" + p.kind + p.color, { folds: false });
  });

const SLEEVE_DEFAULT: Partial<Record<TorsoPrint["kind"], number>> = { tee: 0.32, overalls: 0.32 };
/** one arm side face (1x2 studs, v = 0 at the shoulder) */
export const armSide = (o: Outfit, skin: string) => {
  const t = o.torso;
  const base = t.kind === "overalls" ? t.color : t.color;
  const s = { color: base, length: SLEEVE_DEFAULT[t.kind] ?? 1, ...o.sleeves };
  const detail = o.detail !== false;
  return tex("as" + JSON.stringify(s) + skin + t.kind + detail, 128, 256, (g) => {
    const len = s.length ?? 1;
    g.fillStyle = skin; g.fillRect(0, 0, 128, 256);
    g.fillStyle = s.color; g.fillRect(0, 0, 128, 256 * len);
    if (t.kind === "sweater" && detail) { g.save(); g.beginPath(); g.rect(0, 0, 128, 256 * len); g.clip(); knit(g, 128, 256 * len, s.color); g.restore(); }
    if (t.kind === "raincoat") {
      const gd = g.createLinearGradient(0.25 * 128, 0, 0.55 * 128, 0); gd.addColorStop(0, "rgba(255,255,255,0)"); gd.addColorStop(0.5, "rgba(255,255,255,0.2)"); gd.addColorStop(1, "rgba(255,255,255,0)");
      g.fillStyle = gd; g.fillRect(0.25 * 128, 0, 0.3 * 128, 256 * len);
      if (len >= 0.95 && !s.cuff) { g.fillStyle = t.trim ?? shade(s.color, 0.72); g.fillRect(0, 256 * 0.88, 128, 256 * 0.08); }
    }
    if (t.kind === "puffer" && detail) { g.save(); g.beginPath(); g.rect(0, 0, 128, 256 * len); g.clip(); quilt(g, 128, 256 * len, 4); g.restore(); }
    if (s.cuff) {
      g.fillStyle = s.cuff; g.fillRect(0, 256 * 0.87, 128, 256 * 0.13);
      g.fillStyle = s.color; g.fillRect(0, 256 * 0.905, 128, 4); g.fillRect(0, 256 * 0.95, 128, 4);
    } else if (detail && len >= 0.95 && ["hoodie", "sweater", "jacket", "puffer"].includes(t.kind)) ribs(g, 0, 256 * 0.86, 128, 256 * 0.09, shade(s.color, 0.88));
    else if (detail && len >= 0.95 && t.kind === "suit") { g.fillStyle = t.shirt; g.fillRect(0, 256 * 0.86, 128, 256 * 0.05); }
    if (detail) {
      g.save(); g.beginPath(); g.rect(0, 0, 128, 256 * len); g.clip();
      fabric(g, 128, 256 * len, "as" + s.color, { edges: true });
      g.restore();
      if (len < 0.95) { g.fillStyle = DARK(0.25); g.fillRect(0, 256 * len - 4, 128, 4); stitch(g, [[0, 256 * len - 10], [128, 256 * len - 10]]); } // short-sleeve hem
    }
  });
};

/** one leg side face (1x2 studs, v = 0 at the hip) */
export const legSide = (o: Outfit, skin: string) =>
  tex("ls" + JSON.stringify(o.legs) + skin + (o.detail !== false), 128, 256, (g) => {
    const len = o.legs.length ?? 1, detail = o.detail !== false, style = o.legs.style ?? "plain";
    g.fillStyle = skin; g.fillRect(0, 0, 128, 256);
    g.fillStyle = o.legs.color; g.fillRect(0, 0, 128, 256 * len);
    if (detail) {
      g.save(); g.beginPath(); g.rect(0, 0, 128, 256 * len); g.clip();
      if (style === "jeans") {
        for (let y = -128; y < 256; y += 5) { g.strokeStyle = LIGHT(0.05); g.lineWidth = 1; g.beginPath(); g.moveTo(0, y); g.lineTo(128, y + 128); g.stroke(); }      // twill
        const kn = g.createRadialGradient(64, 256 * 0.5, 4, 64, 256 * 0.5, 50); kn.addColorStop(0, LIGHT(0.2)); kn.addColorStop(1, LIGHT(0)); g.fillStyle = kn; g.fillRect(0, 60, 128, 140); // faded knee
        stitch(g, [[10, 0], [10, 256]], "#d8902a", 2); stitch(g, [[118, 0], [118, 256]], "#d8902a", 2);
        g.strokeStyle = "#d8902a"; g.setLineDash([5, 4]); g.lineWidth = 2; g.beginPath(); g.arc(128, 0, 50, Math.PI / 2, Math.PI); g.stroke(); g.setLineDash([]); // pocket curve
      }
      fabric(g, 128, 256 * len, "ls" + o.legs.color);
      g.restore();
      stitch(g, [[0, 6], [128, 6]]); // waistband
    }
    if ((o.legs.shoeStyle ?? "flat") === "flat") { g.fillStyle = o.legs.shoes ?? "#0c0a0e"; g.fillRect(0, 256 * 0.9, 128, 256 * 0.1); }
    else { g.fillStyle = o.legs.shoes ?? "#0c0a0e"; g.fillRect(0, 256 * 0.93, 128, 256 * 0.07); }
  });

/**
 * Head texture: wraps the full 360 degrees (u = 0.5 is the front), skin colour with the face decal projected onto the
 * front half so that it looks like the flat drawing when seen from the front (x_projected = sin(angle)).
 */
export const headTexture = (skin: string, expression: string, opts?: FaceOpts) =>
  tex("hd" + skin + faceKey(expression, opts), 1024, 512, (g) => {
    const spec = EXPRESSIONS[expression];
    if (!spec) throw new Error(`unknown expression "${expression}". Known: ${Object.keys(EXPRESSIONS).join(", ")}`);
    g.fillStyle = skin; g.fillRect(0, 0, 1024, 512);
    // depth painted into the skin: darker toward the sides and back, a shadow under the hairline and under the chin
    for (let x = 0; x < 1024; x += 4) { const ang = Math.abs((x / 1024 - 0.5) * Math.PI * 2), k = Math.min(1, Math.max(0, (ang - 0.75) / 1.3)); g.fillStyle = `rgba(70,30,22,${(0.3 * k * k).toFixed(3)})`; g.fillRect(x, 0, 4, 512); }
    const top = g.createLinearGradient(0, 0, 0, 150); top.addColorStop(0, "rgba(60,25,18,0.34)"); top.addColorStop(1, "rgba(60,25,18,0)"); g.fillStyle = top; g.fillRect(0, 0, 1024, 150);
    const chin = g.createLinearGradient(0, 430, 0, 512); chin.addColorStop(0, "rgba(60,25,18,0)"); chin.addColorStop(1, "rgba(60,25,18,0.36)"); g.fillStyle = chin; g.fillRect(0, 430, 1024, 82);
    const F = 512, face = document.createElement("canvas");
    face.width = face.height = F;
    drawFace(face.getContext("2d")!, F, spec, opts);
    // columns covering angles -80..80 degrees around the front
    for (let x = 0; x < 1024; x++) {
      const ang = (x / 1024 - 0.5) * Math.PI * 2;
      if (Math.abs(ang) > 1.4) continue;
      const sx = (0.5 + Math.sin(ang) / 2) * F;
      g.drawImage(face, sx, 0, 1, F, x, 0, 1, 512);
    }
  });
