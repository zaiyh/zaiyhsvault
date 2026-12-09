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
    // clothing draws at twice the resolution (2026-12-07, gnomes: "more detailed"); drawing code keeps its 1x coordinates
    const R = key.startsWith("hd") ? 1 : 2, c = document.createElement("canvas");
    c.width = w * R; c.height = h * R;
    const g = c.getContext("2d")!; g.scale(R, R);
    draw(g);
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
  for (let i = 0; i < (w * h) / 40; i++) { g.fillStyle = rnd() < 0.5 ? DARK(0.08) : LIGHT(0.06); g.fillRect(rnd() * w, rnd() * h, 2, 2); }
  if (o.folds !== false) for (let i = 0; i < 6; i++) {
    // soft vertical folds: a dark and a light streak side by side (stronger since final-circle: "skins look plain", zaiyh)
    const x = (0.12 + rnd() * 0.76) * w, len = (0.25 + rnd() * 0.45) * h, y = h - len - rnd() * 0.1 * h, fw = 0.1 * w; // wider since gnomes: at 0.06 they read as scratches on light cloth
    const gd = g.createLinearGradient(x - fw, 0, x + fw, 0);
    gd.addColorStop(0, DARK(0)); gd.addColorStop(0.45, DARK(0.19)); gd.addColorStop(0.55, LIGHT(0.13)); gd.addColorStop(1, LIGHT(0)); // stronger again 2026-12-06 (pig-pet, zaiyh)
    g.fillStyle = gd; g.fillRect(x - fw, y, fw * 2, len);
  }
  // 2026-12-07 (gnomes, zaiyh: "all the clothing needs to be more detailed and better shading"): woven threads and
  // compression wrinkles where cloth bunches (elbows, knees, cuffs, waist, under the arms)
  for (let y = 0; y < h; y += 3) { g.fillStyle = DARK(0.035); g.fillRect(0, y, w, 1); }
  for (let x = 0; x < w; x += 3) { g.fillStyle = LIGHT(0.025); g.fillRect(x, 0, 1, h); }
  const kind = key.slice(0, 2), lw = Math.max(2, w / 70);
  const crease = (y: number, x0 = 0.08, x1 = 0.92, a = 0.22) => {
    const xa = (x0 + (rnd() - 0.5) * 0.08) * w, xb = (x1 + (rnd() - 0.5) * 0.08) * w, sag = (rnd() - 0.35) * 0.05 * w, yy = y + (rnd() - 0.5) * 6;
    g.lineCap = "round";
    g.strokeStyle = DARK(a); g.lineWidth = lw * 1.4; g.beginPath(); g.moveTo(xa, yy); g.quadraticCurveTo((xa + xb) / 2, yy + sag, xb, yy); g.stroke();
    g.strokeStyle = LIGHT(a * 0.6); g.lineWidth = lw; g.beginPath(); g.moveTo(xa, yy - lw * 1.6); g.quadraticCurveTo((xa + xb) / 2, yy + sag - lw * 1.6, xb, yy - lw * 1.6); g.stroke();
  };
  if (kind === "as" || kind === "ls") { // limbs: h = the sleeve or trouser length (a full limb is 256 tall)
    if (h > 180) for (let i = 0; i < 3; i++) crease(0.48 * 256 + i * 9, 0.1 + rnd() * 0.15, 0.6 + rnd() * 0.3);   // elbow / knee
    for (let i = 0; i < 2; i++) crease(h - (h > 180 ? 34 : 14) - i * 9, 0.05, 0.95, 0.16);                      // bunching at the cuff or hem
  } else if (kind === "tf") {
    for (let i = 0; i < 3; i++) crease((0.8 + i * 0.045) * h, 0.12 + rnd() * 0.1, 0.78 + rnd() * 0.1, 0.16);      // waist
    for (const sx of [0, 1]) for (let i = 0; i < 2; i++) { // diagonal pulls from under the arms toward the chest
      const x0 = sx ? 0.97 * w : 0.03 * w, y0 = (0.16 + i * 0.07) * h, x1 = sx ? 0.8 * w : 0.2 * w, y1 = y0 + 0.08 * h;
      g.strokeStyle = DARK(0.16); g.lineWidth = lw * 1.3; g.beginPath(); g.moveTo(x0, y0); g.quadraticCurveTo((x0 + x1) / 2, y0 + 0.01 * h, x1, y1); g.stroke();
    }
  } else if (kind === "ts") for (let i = 0; i < 2; i++) crease((0.82 + i * 0.05) * h, 0.1, 0.9, 0.14);
  shadeForm(g, w, h, o.edges !== false);
};
/** form shading over a whole box face: lit from above (light top, darker bottom), and optionally darker toward the side edges */
const shadeForm = (g: CanvasRenderingContext2D, w: number, h: number, edges = true, k = 1) => {
  // 2026-12-06 (pig-pet, zaiyh: "better lighting and shading to the clothing"): deeper top-to-bottom falloff and wider edge roll-off
  // 2026-12-07 (gnomes, zaiyh): deeper again, plus a soft lit band across the upper third (cloth catching the key)
  const v = g.createLinearGradient(0, 0, 0, h); v.addColorStop(0, LIGHT(0.18 * k)); v.addColorStop(0.3, LIGHT(0)); v.addColorStop(1, DARK(0.34 * k));
  g.fillStyle = v; g.fillRect(0, 0, w, h);
  const hl = g.createLinearGradient(0, 0.12 * h, 0, 0.42 * h); hl.addColorStop(0, LIGHT(0)); hl.addColorStop(0.5, LIGHT(0.07 * k)); hl.addColorStop(1, LIGHT(0));
  g.fillStyle = hl; g.fillRect(0, 0.12 * h, w, 0.3 * h);
  if (edges) for (const [x0, x1] of [[0, 0.2], [1, 0.8]] as const) { const gd = g.createLinearGradient(x0 * w, 0, x1 * w, 0); gd.addColorStop(0, DARK(0.36 * k)); gd.addColorStop(1, DARK(0)); g.fillStyle = gd; g.fillRect(Math.min(x0, x1) * w, 0, 0.2 * w, h); }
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
  // ---- outfit pack 2 (2026-12-03)
  if (p.kind === "denim") twill(g, S, S);
  if (p.kind === "dress") pattern(g, S, S, p.pattern ?? "plain", p.color2 ?? "#f2efe8");
  if (p.kind === "jersey") { // mesh dots and side panels
    for (let y = 4; y < S; y += 10) for (let x = (y / 10) % 2 ? 5 : 0; x < S; x += 10) { g.fillStyle = DARK(0.07); g.fillRect(x, y, 3, 3); }
  }
  if (p.kind === "tracksuit") { const gd = g.createLinearGradient(0, 0, S, 0); gd.addColorStop(0, LIGHT(0.0)); gd.addColorStop(0.3, LIGHT(0.08)); gd.addColorStop(0.5, LIGHT(0)); g.fillStyle = gd; g.fillRect(0, 0, S, S); } // a nylon sheen
  if (p.kind === "cardigan") knit(g, S, S, p.color);
  if (p.kind === "windbreaker") { const gd = g.createLinearGradient(0, 0, S, S); gd.addColorStop(0, LIGHT(0.12)); gd.addColorStop(0.5, LIGHT(0)); gd.addColorStop(1, DARK(0.08)); g.fillStyle = gd; g.fillRect(0, 0, S, S); } // crisp nylon sheen
  if (p.kind === "bomber") { const gd = g.createLinearGradient(0, 0, S, S); gd.addColorStop(0, LIGHT(0.14)); gd.addColorStop(0.4, LIGHT(0)); gd.addColorStop(0.7, LIGHT(0.1)); gd.addColorStop(1, DARK(0.1)); g.fillStyle = gd; g.fillRect(0, 0, S, S); } // satin sheen
};
/** one long bone down a limb face (w x h, length len of h): shaft with knobbed ends, split at the joint */
const limbBones = (g: CanvasRenderingContext2D, w: number, h: number, c: string) => {
  g.fillStyle = c;
  for (const [a, b] of [[0.04, 0.46], [0.54, 0.95]]) {
    g.fillRect(w * 0.4, h * a, w * 0.2, h * (b - a));
    for (const v of [a, b]) for (const sx of [-1, 1]) { g.beginPath(); g.arc(w * (0.5 + sx * 0.11), h * v, w * 0.13, 0, Math.PI * 2); g.fill(); }
  }
};
/** denim twill: fine diagonal lines and a faded middle */
const twill = (g: CanvasRenderingContext2D, w: number, h: number) => {
  for (let y = -w; y < h; y += 4) { g.strokeStyle = LIGHT(0.06); g.lineWidth = 1; g.beginPath(); g.moveTo(0, y); g.lineTo(w, y + w); g.stroke(); }
  const fade = g.createRadialGradient(w / 2, h * 0.55, 4, w / 2, h * 0.55, w * 0.5); fade.addColorStop(0, LIGHT(0.12)); fade.addColorStop(1, LIGHT(0)); g.fillStyle = fade; g.fillRect(0, 0, w, h);
};
/** printed fabric patterns */
const pattern = (g: CanvasRenderingContext2D, w: number, h: number, kind: string, c2: string) => {
  if (kind === "dots") { g.fillStyle = c2; for (let y = 0; y < h + 20; y += 0.1 * w) for (let x = ((y / (0.1 * w)) % 2) * 0.05 * w; x < w; x += 0.1 * w) { g.beginPath(); g.arc(x, y, 0.016 * w, 0, Math.PI * 2); g.fill(); } }
  if (kind === "gingham") { g.globalAlpha = 0.45; g.fillStyle = c2; for (let i = 0; i < 12; i++) { g.fillRect((i / 6) * w, 0, w / 12, h); g.fillRect(0, (i / 6) * h, w, h / 12); } g.globalAlpha = 1; }
  if (kind === "flowers") for (let y = 0.06 * h; y < h; y += 0.16 * h) for (let x = ((y / (0.16 * h)) % 2) * 0.08 * w + 0.04 * w; x < w; x += 0.16 * w) {
    // 2026-12-07 (gnomes): petals with gaps, a contrasting centre and two leaves (the yellow centre on yellow petals read as blobs)
    const r = 0.024 * w, spin = (x * 7 + y * 3) % 6;
    g.fillStyle = DARK(0.3); for (const s of [-1, 1]) { g.beginPath(); g.ellipse(x + s * r * 1.5, y + r * 1.3, r * 0.75, r * 0.3, s * 0.6, 0, Math.PI * 2); g.fill(); }
    g.fillStyle = c2; for (let k = 0; k < 5; k++) { const a = (k / 5) * Math.PI * 2 + spin; g.beginPath(); g.ellipse(x + Math.cos(a) * r, y + Math.sin(a) * r, r * 0.72, r * 0.42, a, 0, Math.PI * 2); g.fill(); }
    g.fillStyle = shade(c2, 0.5); g.beginPath(); g.arc(x, y, r * 0.45, 0, Math.PI * 2); g.fill();
    g.fillStyle = LIGHT(0.5); g.beginPath(); g.arc(x - r * 0.12, y - r * 0.12, r * 0.15, 0, Math.PI * 2); g.fill();
  }
};
const button = (g: CanvasRenderingContext2D, x: number, y: number, r: number, color: string) => {
  g.fillStyle = color; g.beginPath(); g.arc(x, y, r, 0, Math.PI * 2); g.fill();
  g.fillStyle = DARK(0.35); g.beginPath(); g.arc(x, y + r * 0.2, r * 0.9, 0, Math.PI); g.fill();
  g.fillStyle = color; g.beginPath(); g.arc(x, y - r * 0.08, r * 0.8, 0, Math.PI * 2); g.fill();
  g.fillStyle = DARK(0.5); for (const [dx, dy] of [[-0.3, -0.3], [0.3, -0.3], [-0.3, 0.3], [0.3, 0.3]]) g.fillRect(x + dx * r - 1, y + dy * r - 1, 2, 2);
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
    if (p.kind === "bomber") {
      const tr = p.trim ?? shade(p.color, 0.6);
      g.fillStyle = p.inner ?? "#1a1a1e"; g.beginPath(); g.moveTo(0.38 * S, 0); g.lineTo(0.62 * S, 0); g.lineTo(0.5 * S, 0.12 * S); g.closePath(); g.fill();
      zip(g, 0.5 * S, 0.1 * S, 0.88 * S, "#d8d4cc");
      for (const u of [0.12, 0.88]) { g.strokeStyle = DARK(0.4); g.lineWidth = 6; g.beginPath(); g.moveTo(u * S, 0.55 * S); g.lineTo(u * S + (u < 0.5 ? 0.1 : -0.1) * S, 0.75 * S); g.stroke(); g.strokeStyle = LIGHT(0.15); g.lineWidth = 2; g.stroke(); } // welt pockets
      // round chest patch with a stitched edge and a simple emblem
      const pc = p.patch ?? "#e8c84a"; g.fillStyle = pc; g.beginPath(); g.arc(0.25 * S, 0.27 * S, 0.075 * S, 0, Math.PI * 2); g.fill();
      stitch(g, Array.from({ length: 25 }, (_, i) => [0.25 * S + Math.cos(i / 24 * Math.PI * 2) * 0.065 * S, 0.27 * S + Math.sin(i / 24 * Math.PI * 2) * 0.065 * S] as [number, number]), DARK(0.4), 2, [4, 3]);
      g.fillStyle = shade(pc, 0.55); g.beginPath(); for (const [x, y] of [[0, -0.04], [0.035, 0.03], [-0.035, 0.03]]) g.lineTo((0.25 + x) * S, (0.27 + y) * S); g.closePath(); g.fill();
      ribs(g, 0, 0.88 * S, S, 0.12 * S, tr);
      for (let y = 0.9 * S; y < S; y += 16) { g.fillStyle = shade(tr, 1.35); g.fillRect(0, y + 6, S, 3); } // striped rib
    }
    if (p.kind === "denim") {
      const st = "#d8902a", col = p.collar ?? "#efe4d0";
      g.fillStyle = p.inner ?? "#e8e4dc"; g.beginPath(); g.moveTo(0.36 * S, 0); g.lineTo(0.64 * S, 0); g.lineTo(0.5 * S, 0.2 * S); g.closePath(); g.fill();
      g.fillStyle = shade(col, 0.9); for (const sx of [-1, 1]) { g.beginPath(); g.moveTo((0.5 + sx * 0.14) * S, 0); g.lineTo((0.5 + sx * 0.03) * S, 0.2 * S); g.lineTo((0.5 + sx * 0.24) * S, 0.02 * S); g.closePath(); g.fill(); }
      stitch(g, [[0, 0.3 * S], [0.35 * S, 0.34 * S], [0.5 * S, 0.24 * S]], st, 3); stitch(g, [[S, 0.3 * S], [0.65 * S, 0.34 * S], [0.5 * S, 0.24 * S]], st, 3); // yoke
      stitch(g, [[0.5 * S, 0.22 * S], [0.5 * S, S]], st, 3); stitch(g, [[0.53 * S, 0.22 * S], [0.53 * S, S]], st, 3);
      for (const u of [0.15, 0.65]) { // flap pockets with a button
        g.strokeStyle = DARK(0.3); g.lineWidth = 3; g.strokeRect(u * S, 0.36 * S, 0.2 * S, 0.17 * S);
        g.fillStyle = shade(p.color, 0.85); g.beginPath(); g.moveTo(u * S, 0.36 * S); g.lineTo((u + 0.2) * S, 0.36 * S); g.lineTo((u + 0.2) * S, 0.42 * S); g.lineTo((u + 0.1) * S, 0.45 * S); g.lineTo(u * S, 0.42 * S); g.closePath(); g.fill();
        stitch(g, [[u * S + 4, 0.37 * S], [u * S + 4, 0.53 * S - 4], [(u + 0.2) * S - 4, 0.53 * S - 4], [(u + 0.2) * S - 4, 0.37 * S]], st, 2);
        button(g, (u + 0.1) * S, 0.43 * S, 0.02 * S, "#b8783a");
      }
      for (const v of [0.3, 0.5, 0.7, 0.86]) button(g, 0.555 * S, v * S, 0.018 * S, "#b8783a");
      g.fillStyle = shade(p.color, 0.85); g.fillRect(0, 0.88 * S, S, 0.12 * S); stitch(g, [[0, 0.9 * S], [S, 0.9 * S]], st, 3); stitch(g, [[0, 0.98 * S], [S, 0.98 * S]], st, 3); // waistband
      for (const u of [0.08, 0.88]) button(g, u * S, 0.94 * S, 0.015 * S, "#b8783a");
    }
    if (p.kind === "dress") {
      const sash = p.sash ?? shade(p.color, 0.7);
      g.fillStyle = DARK(0.2); g.beginPath(); g.ellipse(0.5 * S, 0, 0.2 * S, 0.12 * S, 0, 0, Math.PI); g.fill();                         // scoop neck shadow
      g.strokeStyle = shade(p.color, 0.7); g.lineWidth = 8; g.beginPath(); g.ellipse(0.5 * S, 0, 0.2 * S, 0.12 * S, 0, 0, Math.PI); g.stroke();
      for (const u of [0.35, 0.65]) stitch(g, [[u * S, 0.15 * S], [(u + (u < 0.5 ? 0.04 : -0.04)) * S, 0.78 * S]], DARK(0.25), 2);       // darts
      g.fillStyle = sash; g.fillRect(0, 0.8 * S, S, 0.12 * S);                                                                           // sash
      g.fillStyle = shade(sash, 0.8); g.beginPath(); g.ellipse(0.38 * S, 0.86 * S, 0.06 * S, 0.045 * S, -0.3, 0, Math.PI * 2); g.fill(); g.beginPath(); g.ellipse(0.62 * S, 0.86 * S, 0.06 * S, 0.045 * S, 0.3, 0, Math.PI * 2); g.fill();
      g.fillStyle = sash; g.fillRect(0.47 * S, 0.82 * S, 0.06 * S, 0.08 * S);                                                            // bow knot
      g.fillStyle = shade(p.color, 0.95); g.fillRect(0, 0.92 * S, S, 0.08 * S);
    }
    if (p.kind === "blazer") {
      const tr = p.trim ?? "#e8c84a";
      g.fillStyle = p.shirt; g.beginPath(); g.moveTo(0.33 * S, 0); g.lineTo(0.67 * S, 0); g.lineTo(0.5 * S, 0.46 * S); g.closePath(); g.fill();
      // striped tie
      g.save(); g.beginPath(); g.moveTo(0.46 * S, 0.02 * S); g.lineTo(0.54 * S, 0.02 * S); g.lineTo(0.52 * S, 0.08 * S); g.lineTo(0.56 * S, 0.4 * S); g.lineTo(0.5 * S, 0.46 * S); g.lineTo(0.44 * S, 0.4 * S); g.lineTo(0.48 * S, 0.08 * S); g.closePath(); g.fillStyle = p.tie; g.fill(); g.clip();
      g.fillStyle = p.tie2 ?? "#e8c84a"; for (let y = -0.1; y < 0.5; y += 0.07) { g.beginPath(); g.moveTo(0.4 * S, y * S); g.lineTo(0.6 * S, (y - 0.08) * S); g.lineTo(0.6 * S, (y - 0.06) * S); g.lineTo(0.4 * S, (y + 0.02) * S); g.closePath(); g.fill(); } g.restore();
      const lap = shade(p.color, 0.85);
      for (const sx of [-1, 1]) { g.fillStyle = lap; g.beginPath(); g.moveTo((0.5 - sx * 0.17) * S, 0); g.lineTo((0.5 - sx * 0.27) * S, 0.12 * S); g.lineTo((0.5 - sx * 0.22) * S, 0.16 * S); g.lineTo(0.5 * S, 0.5 * S); g.lineTo((0.5 - sx * 0.11) * S, 0.05 * S); g.closePath(); g.fill();
        g.strokeStyle = tr; g.lineWidth = 4; g.stroke(); }                                                                                // piped lapels
      g.strokeStyle = tr; g.lineWidth = 4; g.beginPath(); g.moveTo(0.5 * S, 0.5 * S); g.lineTo(0.5 * S, S); g.stroke();
      for (const v of [0.58, 0.72]) button(g, 0.54 * S, v * S, 0.02 * S, tr);
      g.fillStyle = shade(p.color, 0.8); g.fillRect(0.66 * S, 0.26 * S, 0.22 * S, 0.22 * S); g.strokeStyle = tr; g.lineWidth = 3; g.strokeRect(0.66 * S, 0.26 * S, 0.22 * S, 0.22 * S); // breast pocket
      // crest: a shield with a star
      const cr = p.crest ?? "#c83a2a"; g.fillStyle = tr; g.beginPath(); g.moveTo(0.7 * S, 0.29 * S); g.lineTo(0.84 * S, 0.29 * S); g.lineTo(0.84 * S, 0.37 * S); g.quadraticCurveTo(0.84 * S, 0.44 * S, 0.77 * S, 0.46 * S); g.quadraticCurveTo(0.7 * S, 0.44 * S, 0.7 * S, 0.37 * S); g.closePath(); g.fill();
      g.fillStyle = cr; g.beginPath(); g.moveTo(0.715 * S, 0.30 * S); g.lineTo(0.825 * S, 0.30 * S); g.lineTo(0.825 * S, 0.37 * S); g.quadraticCurveTo(0.825 * S, 0.43 * S, 0.77 * S, 0.445 * S); g.quadraticCurveTo(0.715 * S, 0.43 * S, 0.715 * S, 0.37 * S); g.closePath(); g.fill();
      g.fillStyle = tr; g.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + (i * Math.PI) / 5, rr = i % 2 ? 0.012 : 0.028; g.lineTo((0.77 + Math.cos(a) * rr) * S, (0.37 + Math.sin(a) * rr) * S); } g.fill();
      for (const u of [0.08, 0.68]) { g.fillStyle = DARK(0.3); g.fillRect(u * S, 0.74 * S, 0.24 * S, 0.03 * S); g.fillStyle = tr; g.fillRect(u * S, 0.735 * S, 0.24 * S, 4); }
    }
    if (p.kind === "jersey") {
      g.fillStyle = p.color2; g.fillRect(0, 0, 0.12 * S, S); g.fillRect(0.88 * S, 0, 0.12 * S, S);                                       // side panels
      g.fillStyle = p.color2; g.beginPath(); g.moveTo(0.36 * S, 0); g.lineTo(0.64 * S, 0); g.lineTo(0.5 * S, 0.2 * S); g.closePath(); g.fill(); // V-neck trim
      g.fillStyle = DARK(0.45); g.beginPath(); g.moveTo(0.4 * S, 0); g.lineTo(0.6 * S, 0); g.lineTo(0.5 * S, 0.14 * S); g.closePath(); g.fill();
      const n = String(p.number ?? 10);
      g.font = `bold ${Math.round(0.42 * S)}px sans-serif`; g.textAlign = "center"; g.textBaseline = "middle";
      g.lineWidth = 14; g.strokeStyle = p.color2; g.strokeText(n, 0.5 * S, 0.58 * S); g.fillStyle = "#f8f6f0"; g.fillText(n, 0.5 * S, 0.58 * S);
      stitch(g, [[0.12 * S, 0], [0.12 * S, S]], DARK(0.3)); stitch(g, [[0.88 * S, 0], [0.88 * S, S]], DARK(0.3));
    }
    if (p.kind === "labCoat") {
      g.fillStyle = p.inner; g.beginPath(); g.moveTo(0.34 * S, 0); g.lineTo(0.66 * S, 0); g.lineTo(0.5 * S, 0.42 * S); g.closePath(); g.fill();
      const lap = shade(p.color, 0.9);
      for (const sx of [-1, 1]) { g.fillStyle = lap; g.beginPath(); g.moveTo((0.5 - sx * 0.17) * S, 0); g.lineTo((0.5 - sx * 0.3) * S, 0.14 * S); g.lineTo((0.5 - sx * 0.24) * S, 0.18 * S); g.lineTo(0.5 * S, 0.46 * S); g.lineTo((0.5 - sx * 0.1) * S, 0.04 * S); g.closePath(); g.fill(); g.strokeStyle = DARK(0.18); g.lineWidth = 3; g.stroke(); }
      g.strokeStyle = DARK(0.25); g.lineWidth = 4; g.beginPath(); g.moveTo(0.5 * S, 0.46 * S); g.lineTo(0.5 * S, S); g.stroke();
      for (const v of [0.55, 0.7, 0.85]) button(g, 0.54 * S, v * S, 0.016 * S, "#e8e8e8");
      g.fillStyle = DARK(0.12); g.fillRect(0.66 * S, 0.3 * S, 0.22 * S, 0.2 * S); stitch(g, [[0.66 * S, 0.3 * S], [0.88 * S, 0.3 * S]], DARK(0.3));  // chest pocket with pens
      for (const [u, c] of [[0.7, "#2a4ac8"], [0.75, "#c82a2a"], [0.8, "#1a1a1a"]] as const) { g.fillStyle = c; g.fillRect(u * S, 0.24 * S, 0.025 * S, 0.1 * S); g.fillStyle = "#c8c8c8"; g.fillRect(u * S, 0.24 * S, 0.025 * S, 0.02 * S); }
      for (const u of [0.08, 0.66]) { g.fillStyle = DARK(0.1); g.fillRect(u * S, 0.7 * S, 0.25 * S, 0.24 * S); stitch(g, [[u * S, 0.7 * S], [(u + 0.25) * S, 0.7 * S]], DARK(0.3)); }
    }
    if (p.kind === "tunic") {
      const tr = p.trim, belt = p.belt ?? "#4a3020";
      g.fillStyle = DARK(0.35); g.beginPath(); g.moveTo(0.42 * S, 0); g.lineTo(0.58 * S, 0); g.lineTo(0.5 * S, 0.24 * S); g.closePath(); g.fill(); // laced slit
      g.strokeStyle = "#d8c8a0"; g.lineWidth = 4; for (let k = 0; k < 3; k++) { const y = (0.04 + k * 0.06) * S, w = (0.07 - k * 0.018) * S; g.beginPath(); g.moveTo(0.5 * S - w, y); g.lineTo(0.5 * S + w, y + 0.05 * S); g.moveTo(0.5 * S + w, y); g.lineTo(0.5 * S - w, y + 0.05 * S); g.stroke(); }
      g.fillStyle = tr; g.fillRect(0.3 * S, 0, 0.4 * S, 0.035 * S);                                                                        // neck trim
      for (let x = 0.3; x < 0.7; x += 0.05) { g.fillStyle = shade(tr, 0.7); g.fillRect(x * S, 0.01 * S, 0.02 * S, 0.015 * S); }
      g.fillStyle = belt; g.fillRect(0, 0.72 * S, S, 0.1 * S);                                                                             // wide belt
      g.fillStyle = "#c8b070"; g.fillRect(0.44 * S, 0.715 * S, 0.12 * S, 0.11 * S); g.fillStyle = belt; g.fillRect(0.47 * S, 0.74 * S, 0.06 * S, 0.06 * S);
      g.fillStyle = shade(belt, 1.2); g.fillRect(0.12 * S, 0.8 * S, 0.16 * S, 0.14 * S); g.fillStyle = shade(belt, 0.8); g.fillRect(0.12 * S, 0.8 * S, 0.16 * S, 0.05 * S); // pouch
      stitch(g, [[0, 0.9 * S], [S, 0.9 * S]], tr, 4, [10, 6]);
    }
    if (p.kind === "waistcoat") {
      g.fillStyle = p.shirt; g.beginPath(); g.moveTo(0.28 * S, 0); g.lineTo(0.72 * S, 0); g.lineTo(0.5 * S, 0.42 * S); g.closePath(); g.fill();
      stitch(g, [[0.5 * S, 0.05 * S], [0.5 * S, 0.4 * S]], DARK(0.2), 2);
      g.fillStyle = shade(p.color, 0.8); for (const sx of [-1, 1]) { g.beginPath(); g.moveTo((0.5 + sx * 0.22) * S, 0); g.lineTo(0.5 * S, 0.42 * S); g.lineTo((0.5 + sx * 0.05) * S, 0.44 * S); g.lineTo((0.5 + sx * 0.25) * S, 0.04 * S); g.closePath(); g.fill(); }
      for (const v of [0.5, 0.62, 0.74, 0.86]) button(g, 0.5 * S, v * S, 0.018 * S, "#c8b070");
      g.strokeStyle = DARK(0.3); g.lineWidth = 3; g.beginPath(); g.moveTo(0.5 * S, 0.42 * S); g.lineTo(0.5 * S, 0.92 * S); g.lineTo(0.42 * S, S); g.moveTo(0.5 * S, 0.92 * S); g.lineTo(0.58 * S, S); g.stroke(); // pointed front
      for (const u of [0.12, 0.66]) { g.fillStyle = DARK(0.3); g.fillRect(u * S, 0.62 * S, 0.2 * S, 0.025 * S); }
      // pocket-watch chain in a swag from a button to the pocket
      g.strokeStyle = p.chain ?? "#e0c060"; g.lineWidth = 4; g.setLineDash([5, 3]); g.beginPath(); g.moveTo(0.5 * S, 0.62 * S); g.quadraticCurveTo(0.6 * S, 0.74 * S, 0.7 * S, 0.62 * S); g.stroke(); g.setLineDash([]);
    }
    if (p.kind === "tracksuit") {
      g.fillStyle = shade(p.color, 0.85); g.fillRect(0.32 * S, 0, 0.36 * S, 0.1 * S);
      zip(g, 0.5 * S, 0, 0.92 * S, "#e8e4dc");
      for (const u of [0.18, 0.82]) { g.fillStyle = p.stripe; g.fillRect(u * S - 0.06 * S, 0, 0.035 * S, 0.88 * S); g.fillRect(u * S + 0.02 * S, 0, 0.035 * S, 0.88 * S); }
      for (const u of [0.12, 0.88]) { g.strokeStyle = DARK(0.4); g.lineWidth = 5; g.beginPath(); g.moveTo(u * S + (u < 0.5 ? 0.15 : -0.15) * S, 0.62 * S); g.lineTo(u * S + (u < 0.5 ? 0.15 : -0.15) * S, 0.82 * S); g.stroke(); }
      ribs(g, 0, 0.92 * S, S, 0.08 * S, shade(p.color, 0.8));
    }
    if (p.kind === "cardigan") { // V-neck showing the shirt, a button band, two patch pockets with knit tops
      g.fillStyle = p.inner; g.beginPath(); g.moveTo(0.3 * S, 0); g.lineTo(0.7 * S, 0); g.lineTo(0.5 * S, 0.42 * S); g.closePath(); g.fill();
      g.strokeStyle = DARK(0.18); g.lineWidth = 3; g.beginPath(); g.moveTo(0.42 * S, 0); g.lineTo(0.5 * S, 0.1 * S); g.lineTo(0.58 * S, 0); g.stroke(); // shirt collar points
      ribs(g, 0.455 * S, 0.42 * S, 0.09 * S, 0.5 * S, shade(p.color, 0.86));
      for (const [a, b] of [[0.3, 0.5], [0.7, 0.5]]) { g.strokeStyle = shade(p.color, 0.8); g.lineWidth = 0.05 * S; g.beginPath(); g.moveTo(a * S, 0); g.lineTo(b * S, 0.43 * S); g.stroke(); } // ribbed V edges
      for (const v of [0.5, 0.62, 0.74, 0.86]) button(g, 0.5 * S, v * S, 0.022 * S, p.buttons ?? "#6a4a30");
      for (const u of [0.1, 0.66]) { g.fillStyle = shade(p.color, 0.93); g.fillRect(u * S, 0.6 * S, 0.24 * S, 0.22 * S); ribs(g, u * S, 0.6 * S, 0.24 * S, 0.04 * S, shade(p.color, 0.82)); stitch(g, [[u * S, 0.6 * S], [u * S, 0.82 * S], [(u + 0.24) * S, 0.82 * S], [(u + 0.24) * S, 0.6 * S]], DARK(0.3), 2, [4, 3]); }
      ribs(g, 0, 0.9 * S, S, 0.1 * S, shade(p.color, 0.86));
    }
    if (p.kind === "windbreaker") { // half zip, chest band with piping, a zipped chest pocket
      g.fillStyle = p.band; g.fillRect(0, 0.3 * S, S, 0.16 * S);
      g.fillStyle = p.piping ?? "#e8e8e0"; for (const v of [0.29, 0.455]) g.fillRect(0, v * S, S, 0.012 * S);
      zip(g, 0.5 * S, 0, 0.5 * S, "#e8e4dc");
      g.fillStyle = DARK(0.25); g.fillRect(0.62 * S, 0.16 * S, 0.2 * S, 0.012 * S); g.fillStyle = "#d8d4cc"; g.fillRect(0.8 * S, 0.15 * S, 0.02 * S, 0.05 * S); // pocket zip and pull
      for (const u of [0.15, 0.85]) { g.strokeStyle = DARK(0.22); g.lineWidth = 3; g.beginPath(); g.moveTo(u * S, 0.55 * S); g.quadraticCurveTo(u * S + (u < 0.5 ? 0.06 : -0.06) * S, 0.7 * S, u * S, 0.85 * S); g.stroke(); } // wind folds
      g.fillStyle = shade(p.color, 0.8); g.fillRect(0, 0.93 * S, S, 0.07 * S); // elastic hem
      stitch(g, [[0, 0.92 * S], [S, 0.92 * S]]);
    }
    if (p.kind === "racerJacket") { // shoulder yoke, two stripes from the shoulders to the hem, offset zip, chequered patch, badge
      g.fillStyle = p.color2; g.beginPath(); g.moveTo(0, 0); g.lineTo(S, 0); g.lineTo(S, 0.2 * S); g.lineTo(0.62 * S, 0.26 * S); g.lineTo(0.38 * S, 0.26 * S); g.lineTo(0, 0.2 * S); g.closePath(); g.fill();
      g.fillStyle = p.stripe; for (const u of [0.22, 0.31]) g.fillRect(u * S, 0, 0.055 * S, S); 
      stitch(g, [[0, 0.2 * S], [0.38 * S, 0.26 * S], [0.62 * S, 0.26 * S], [S, 0.2 * S]], DARK(0.35), 2, [4, 3]);
      zip(g, 0.6 * S, 0.02 * S, S, "#d8d4cc");
      // chequered flag patch on the left chest (viewer's right)
      const px = 0.68 * S, py = 0.34 * S, cs = 0.035 * S; for (let i = 0; i < 6; i++) for (let j = 0; j < 4; j++) { g.fillStyle = (i + j) % 2 ? "#1a1a1a" : "#f2f2ee"; g.fillRect(px + i * cs, py + j * cs, cs, cs); }
      stitch(g, [[px, py], [px + 6 * cs, py], [px + 6 * cs, py + 4 * cs], [px, py + 4 * cs], [px, py]], DARK(0.4), 2, [3, 3]);
      // round badge on the other side, ribbed hem
      g.fillStyle = p.badge ?? "#f2c83a"; g.beginPath(); g.arc(0.12 * S, 0.42 * S, 0.06 * S, 0, Math.PI * 2); g.fill(); g.fillStyle = DARK(0.3); g.beginPath(); g.arc(0.12 * S, 0.42 * S, 0.03 * S, 0, Math.PI * 2); g.fill();
      g.fillStyle = shade(p.color, 0.7); g.fillRect(0, 0.9 * S, S, 0.1 * S); g.fillStyle = DARK(0.15); for (let x = 0; x < S; x += 8) g.fillRect(x, 0.9 * S, 3, 0.1 * S);
    }
    if (p.kind === "frockCoat") { // open coat over a waistcoat: braided edges, two rows of brass buttons, a jabot at the neck
      const br = p.buttons ?? "#d8b048";
      g.fillStyle = p.inner; g.fillRect(0.3 * S, 0, 0.4 * S, S);                                                    // waistcoat (or bare chest)
      if (p.bare) { g.strokeStyle = shade(p.inner, 0.82); g.lineWidth = 3; g.beginPath(); g.moveTo(0.5 * S, 0.12 * S); g.lineTo(0.5 * S, 0.7 * S); g.moveTo(0.34 * S, 0.3 * S); g.quadraticCurveTo(0.42 * S, 0.36 * S, 0.5 * S, 0.3 * S); g.quadraticCurveTo(0.58 * S, 0.36 * S, 0.66 * S, 0.3 * S); for (const v of [0.46, 0.56]) { g.moveTo(0.42 * S, v * S); g.lineTo(0.58 * S, v * S); } g.stroke(); 
        if (p.scar) { for (const w of [16, 9]) { g.strokeStyle = w > 10 ? shade(p.inner, 0.62) : shade(p.inner, 1.12); g.lineWidth = w; g.lineCap = "round"; g.beginPath(); g.moveTo(0.36 * S, 0.2 * S); g.lineTo(0.64 * S, 0.52 * S); g.moveTo(0.64 * S, 0.2 * S); g.lineTo(0.36 * S, 0.52 * S); g.stroke(); }
          g.strokeStyle = shade(p.inner, 0.55); g.lineWidth = 3; for (let k = 0; k < 7; k++) { const t = 0.1 + k * 0.13; for (const dir of [1, -1]) { const x = (0.5 + dir * (t - 0.5) * 0.28 * 2) * S, y = (0.2 + t * 0.32) * S; g.beginPath(); g.moveTo(x - 7, y + 7 * dir); g.lineTo(x + 7, y - 7 * dir); g.stroke(); } } } // stitch marks
      }
      else {
      g.fillStyle = shade(p.inner, 0.8); for (let y = 0; y < S; y += 10) g.fillRect(0.3 * S, y, 0.4 * S, 2);        // brocade grain
      for (let k = 0; k < 9; k++) { const y = (0.08 + k * 0.1) * S; g.fillStyle = shade(p.inner, 1.25); g.beginPath(); g.arc(0.4 * S, y, 0.02 * S, 0, Math.PI * 2); g.arc(0.6 * S, y + 0.05 * S, 0.02 * S, 0, Math.PI * 2); g.fill(); }
      for (const v of [0.34, 0.46, 0.58, 0.7]) button(g, 0.5 * S, v * S, 0.016 * S, br);                              // waistcoat buttons
      g.strokeStyle = DARK(0.3); g.lineWidth = 3; g.beginPath(); g.moveTo(0.5 * S, 0.28 * S); g.lineTo(0.5 * S, 0.8 * S); g.lineTo(0.42 * S, 0.88 * S); g.moveTo(0.5 * S, 0.8 * S); g.lineTo(0.58 * S, 0.88 * S); g.stroke();
      g.fillStyle = "#f2eee4"; g.beginPath(); g.moveTo(0.4 * S, 0); g.lineTo(0.6 * S, 0); g.lineTo(0.5 * S, 0.3 * S); g.closePath(); g.fill(); // jabot
      g.strokeStyle = "rgba(120,110,100,0.5)"; g.lineWidth = 2; for (let k = 1; k < 6; k++) { g.beginPath(); g.moveTo((0.5 - 0.1 + k * 0.012) * S, k * 0.05 * S); g.lineTo((0.5 + 0.1 - k * 0.012) * S, k * 0.05 * S); g.stroke(); }
      }
      for (const sx of [-1, 1]) {
        const e = (0.5 + sx * 0.2) * S;
        g.fillStyle = p.trim; g.fillRect(e - (sx > 0 ? 0 : 0.045 * S), 0, 0.045 * S, S);                             // braided front edge
        g.fillStyle = DARK(0.25); for (let y = 0; y < S; y += 12) g.fillRect(e - (sx > 0 ? 0 : 0.045 * S), y, 0.045 * S, 3);
        for (const v of [0.4, 0.52, 0.64, 0.76]) button(g, e + sx * 0.08 * S, v * S, 0.022 * S, br);                  // coat buttons
        for (const v of [0.4, 0.52, 0.64, 0.76]) { g.fillStyle = p.trim; g.fillRect(Math.min(e + sx * 0.02 * S, e + sx * 0.08 * S), v * S - 3, 0.06 * S, 6); } // frogging to each button
        const u = (0.5 + sx * 0.36) * S; g.fillStyle = DARK(0.22); g.fillRect(u - 0.1 * S, 0.84 * S, 0.2 * S, 0.06 * S);   // pocket flap
        g.fillStyle = p.trim; g.fillRect(u - 0.1 * S, 0.895 * S, 0.2 * S, 0.012 * S);
      }
      hem(g, S, p.trim);
    }
    if (p.kind === "pirateShirt") { // loose shirt: laced V-neck, billowing folds, optional open vest and a sash at the waist
      g.fillStyle = shade(p.color, 0.55); g.beginPath(); g.moveTo(0.38 * S, 0); g.lineTo(0.62 * S, 0); g.lineTo(0.5 * S, 0.34 * S); g.closePath(); g.fill(); // the open V
      g.strokeStyle = "#5a3a22"; g.lineWidth = 4; for (let k = 0; k < 4; k++) { const y = (0.05 + k * 0.065) * S, w = (0.1 - k * 0.02) * S; g.beginPath(); g.moveTo(0.5 * S - w, y); g.lineTo(0.5 * S + w, y + 0.05 * S); g.moveTo(0.5 * S + w, y); g.lineTo(0.5 * S - w, y + 0.05 * S); g.stroke(); }
      for (let k = 0; k < 7; k++) { const u = (0.08 + k * 0.14) * S, gd = g.createLinearGradient(u - 30, 0, u + 30, 0); gd.addColorStop(0, DARK(0)); gd.addColorStop(0.5, DARK(0.13)); gd.addColorStop(0.7, LIGHT(0.12)); gd.addColorStop(1, DARK(0)); g.fillStyle = gd; g.fillRect(u - 30, 0.3 * S, 60, 0.7 * S); }
      if (p.vest) for (const sx of [-1, 1]) {
        g.fillStyle = p.vest; g.beginPath(); g.moveTo((0.5 + sx * 0.5) * S, 0); g.lineTo((0.5 + sx * 0.2) * S, 0); g.lineTo((0.5 + sx * 0.16) * S, S); g.lineTo((0.5 + sx * 0.5) * S, S); g.closePath(); g.fill();
        g.strokeStyle = shade(p.vest, 0.6); g.lineWidth = 5; g.beginPath(); g.moveTo((0.5 + sx * 0.2) * S, 0); g.lineTo((0.5 + sx * 0.16) * S, S); g.stroke();
        stitch(g, [[(0.5 + sx * 0.23) * S, 0], [(0.5 + sx * 0.19) * S, S]], "rgba(255,240,200,0.35)", 2);
      }
      if (p.sash) {
        g.fillStyle = p.sash; g.fillRect(0, 0.74 * S, S, 0.13 * S);
        g.fillStyle = DARK(0.18); for (const v of [0.77, 0.81]) g.fillRect(0, v * S, S, 3);
        g.fillStyle = shade(p.sash, 0.8); g.beginPath(); g.ellipse(0.82 * S, 0.8 * S, 0.06 * S, 0.075 * S, 0, 0, Math.PI * 2); g.fill(); // knot
      }
    }
    if (p.kind === "chef") {
      const bt = p.buttons ?? "#2a2a2e";
      // double-breasted: the right panel crosses over, two columns of buttons
      g.fillStyle = DARK(0.06); g.beginPath(); g.moveTo(0.3 * S, 0); g.lineTo(0.72 * S, 0.06 * S); g.lineTo(0.72 * S, S); g.lineTo(0.3 * S, S); g.closePath(); g.fill();
      g.strokeStyle = DARK(0.22); g.lineWidth = 3; g.beginPath(); g.moveTo(0.3 * S, 0.04 * S); g.quadraticCurveTo(0.28 * S, 0.12 * S, 0.3 * S, 0.2 * S); g.lineTo(0.3 * S, S); g.stroke();
      for (const v of [0.3, 0.48, 0.66, 0.84]) for (const u of [0.38, 0.64]) button(g, u * S, v * S, 0.022 * S, bt);
      g.fillStyle = DARK(0.1); g.fillRect(0.1 * S, 0.2 * S, 0.12 * S, 0.14 * S); for (const [u, c] of [[0.13, "#c8c8c8"], [0.17, "#2a4ac8"]] as const) { g.fillStyle = c; g.fillRect(u * S, 0.15 * S, 0.02 * S, 0.08 * S); } // sleeve-pen pocket
    }
    if (p.kind === "skeleton") { // collarbones, sternum, four pairs of ribs, lumbar spine, pelvis
      g.fillStyle = p.bone; g.strokeStyle = p.bone; g.lineCap = "round";
      g.lineWidth = 0.05 * S; g.beginPath(); g.moveTo(0.1 * S, 0.06 * S); g.quadraticCurveTo(0.3 * S, 0.12 * S, 0.47 * S, 0.08 * S); g.moveTo(0.9 * S, 0.06 * S); g.quadraticCurveTo(0.7 * S, 0.12 * S, 0.53 * S, 0.08 * S); g.stroke();
      g.fillRect(0.46 * S, 0.1 * S, 0.08 * S, 0.3 * S);
      g.lineWidth = 0.042 * S;
      for (let k = 0; k < 4; k++) { const y = 0.16 + k * 0.075, wd = 0.36 - k * 0.025; for (const sx of [-1, 1]) { g.beginPath(); g.moveTo(0.5 * S + sx * 0.06 * S, y * S); g.quadraticCurveTo(0.5 * S + sx * wd * S, (y - 0.02) * S, 0.5 * S + sx * (wd - 0.04) * S, (y + 0.07) * S); g.stroke(); } }
      for (let k = 0; k < 3; k++) g.fillRect(0.45 * S, (0.5 + k * 0.07) * S, 0.1 * S, 0.05 * S);
      g.beginPath(); g.moveTo(0.22 * S, 0.74 * S); g.quadraticCurveTo(0.5 * S, 0.68 * S, 0.78 * S, 0.74 * S); g.lineTo(0.62 * S, 0.96 * S); g.lineTo(0.5 * S, 0.86 * S); g.lineTo(0.38 * S, 0.96 * S); g.closePath(); g.fill();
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
    if (p.kind === "bomber") ribs(g, 0, 0.88 * 256, 256, 0.12 * 256, p.trim ?? shade(p.color, 0.6));
    if (p.kind === "denim") { g.fillStyle = shade(p.color, 0.85); g.fillRect(0, 0.88 * 256, 256, 0.12 * 256); stitch(g, [[0, 0.3 * 256], [256, 0.3 * 256]], "#d8902a", 2); }
    if (p.kind === "dress") { g.fillStyle = p.sash ?? shade(p.color, 0.7); g.fillRect(0, 0.8 * 256, 256, 0.12 * 256); }
    if (p.kind === "jersey") { g.fillStyle = p.color2; g.fillRect(0.4 * 256, 0, 0.2 * 256, 256); } // side panel (a back stripe from behind)
    if (p.kind === "tunic") { g.fillStyle = p.belt ?? "#4a3020"; g.fillRect(0, 0.72 * 256, 256, 0.1 * 256); }
    if (p.kind === "tracksuit") ribs(g, 0, 0.92 * 256, 256, 0.08 * 256, shade(p.color, 0.8));
    if (p.kind === "cardigan") ribs(g, 0, 0.9 * 256, 256, 0.1 * 256, shade(p.color, 0.86));
    if (p.kind === "windbreaker") { g.fillStyle = p.band; g.fillRect(0, 0.3 * 256, 256, 0.16 * 256); g.fillStyle = p.piping ?? "#e8e8e0"; for (const v of [0.29, 0.455]) g.fillRect(0, v * 256, 256, 0.012 * 256); g.fillStyle = shade(p.color, 0.8); g.fillRect(0, 0.93 * 256, 256, 0.07 * 256); }
    if (p.kind === "waistcoat") { g.fillStyle = shade(p.color, 0.7); g.fillRect(0, 0, 256, 256); } // satin back
    if (p.kind === "racerJacket") { g.fillStyle = p.color2; g.fillRect(0, 0, 256, 0.2 * 256); g.fillStyle = p.stripe; g.fillRect(0.42 * 256, 0, 0.16 * 256, 256); g.fillStyle = shade(p.color, 0.7); g.fillRect(0, 0.9 * 256, 256, 0.1 * 256); }
    if (p.kind === "frockCoat") { g.fillStyle = p.trim; g.fillRect(0, 0.93 * 256, 256, 0.07 * 256); g.fillStyle = DARK(0.2); g.fillRect(0.45 * 256, 0.3 * 256, 0.1 * 256, 0.7 * 256); } // side seam and hem braid
    if (p.kind === "pirateShirt") { if (p.vest) { g.fillStyle = p.vest; g.fillRect(0, 0, 256, 256); } if (p.sash) { g.fillStyle = p.sash; g.fillRect(0, 0.74 * 256, 256, 0.13 * 256); } }
    if (p.kind === "skeleton") { g.fillStyle = p.bone; for (let k = 0; k < 9; k++) g.fillRect(0.44 * 256, (0.04 + k * 0.105) * 256, 0.12 * 256, 0.07 * 256); } // spine (seen from behind)
    if (detail) fabric(g, 256, 256, "ts" + p.kind + p.color, { folds: false });
  });

/** the colour of the sleeves when the cast does not say (a waistcoat shows the shirt's sleeves) */
export const sleeveBase = (t: TorsoPrint) => (t.kind === "waistcoat" ? t.shirt : t.kind === "overalls" ? t.color : t.color);

const SLEEVE_DEFAULT: Partial<Record<TorsoPrint["kind"], number>> = { tee: 0.32, overalls: 0.32, jersey: 0.36, dress: 0.2 };
/** one arm side face (1x2 studs, v = 0 at the shoulder) */
export const armSide = (o: Outfit, skin: string, outer = false) => {
  const t = o.torso;
  const base = sleeveBase(t);
  const s = { color: base, length: SLEEVE_DEFAULT[t.kind] ?? 1, ...o.sleeves };
  const detail = o.detail !== false;
  return tex("as" + JSON.stringify(s) + skin + JSON.stringify(t) + detail + outer, 128, 256, (g) => {
    const len = s.length ?? 1;
    g.fillStyle = skin; g.fillRect(0, 0, 128, 256);
    if (detail) { shadeForm(g, 128, 256, true, 1.6); g.fillStyle = DARK(0.12); g.fillRect(0, 256 * 0.5, 128, 3); } // bare arms get form and an elbow crease
    g.fillStyle = s.color; g.fillRect(0, 0, 128, 256 * len);
    if (t.kind === "sweater" && detail) { g.save(); g.beginPath(); g.rect(0, 0, 128, 256 * len); g.clip(); knit(g, 128, 256 * len, s.color); g.restore(); }
    if (t.kind === "raincoat") {
      const gd = g.createLinearGradient(0.25 * 128, 0, 0.55 * 128, 0); gd.addColorStop(0, "rgba(255,255,255,0)"); gd.addColorStop(0.5, "rgba(255,255,255,0.2)"); gd.addColorStop(1, "rgba(255,255,255,0)");
      g.fillStyle = gd; g.fillRect(0.25 * 128, 0, 0.3 * 128, 256 * len);
      if (len >= 0.95 && !s.cuff) { g.fillStyle = t.trim ?? shade(s.color, 0.72); g.fillRect(0, 256 * 0.88, 128, 256 * 0.08); }
    }
    if (t.kind === "puffer" && detail) { g.save(); g.beginPath(); g.rect(0, 0, 128, 256 * len); g.clip(); quilt(g, 128, 256 * len, 4); g.restore(); }
    // ---- outfit pack 2
    if (t.kind === "denim" && detail) { g.save(); g.beginPath(); g.rect(0, 0, 128, 256 * len); g.clip(); twill(g, 128, 256 * len); g.restore(); stitch(g, [[64, 0], [64, 256 * len]], "#d8902a", 2); }
    if (t.kind === "dress") { g.save(); g.beginPath(); g.rect(0, 0, 128, 256 * len); g.clip(); pattern(g, 128, 256, t.pattern ?? "plain", t.color2 ?? "#f2efe8"); g.restore(); }
    if (t.kind === "bomber") {
      g.fillStyle = t.trim ?? shade(t.color, 0.6); g.fillRect(0, 256 * 0.86, 128, 256 * 0.14);
      if (outer) { g.fillStyle = shade(t.color, 0.85); g.fillRect(30, 40, 64, 46); zip(g, 62, 44, 84, "#d8d4cc"); stitch(g, [[30, 40], [94, 40], [94, 86], [30, 86], [30, 40]], DARK(0.4), 2, [4, 3]); } // sleeve pocket
    }
    if (t.kind === "cardigan" && detail) {
      g.save(); g.beginPath(); g.rect(0, 0, 128, 256 * len); g.clip(); knit(g, 128, 256 * len, s.color); g.restore();
      if (len >= 0.6) { g.fillStyle = t.patches ?? shade(s.color, 0.62); g.beginPath(); g.ellipse(64, 256 * 0.55, 30, 40, 0, 0, Math.PI * 2); g.fill(); stitch(g, [[34, 256 * 0.55], [64, 256 * 0.55 - 40], [94, 256 * 0.55], [64, 256 * 0.55 + 40], [34, 256 * 0.55]], DARK(0.35), 2, [3, 3]); } // elbow patch
    }
    if (t.kind === "windbreaker") { g.fillStyle = t.band; g.fillRect(0, 256 * 0.18, 128, 256 * 0.08); g.fillStyle = t.piping ?? "#e8e8e0"; g.fillRect(0, 256 * 0.175, 128, 3); g.fillRect(0, 256 * 0.26, 128, 3); if (len >= 0.95) { g.fillStyle = shade(s.color, 0.8); g.fillRect(0, 256 * 0.9, 128, 256 * 0.1); } }
    if (t.kind === "racerJacket") { g.fillStyle = t.color2; g.fillRect(0, 0, 128, 256 * 0.2); if (outer) { g.fillStyle = t.stripe; g.fillRect(52, 0, 24, 256 * len); } if (len >= 0.95) { g.fillStyle = shade(t.color, 0.7); g.fillRect(0, 256 * 0.9, 128, 256 * 0.1); } }
    if (t.kind === "frockCoat") { g.fillStyle = DARK(0.12); for (let k = 0; k < 4; k++) g.fillRect(0, 256 * (0.2 + k * 0.14), 128, 3); }   // creases (the cuff is 3D)
    if (t.kind === "pirateShirt" && detail) { for (let k = 0; k < 3; k++) { const u = 20 + k * 44, gd = g.createLinearGradient(u - 18, 0, u + 18, 0); gd.addColorStop(0, DARK(0)); gd.addColorStop(0.5, DARK(0.16)); gd.addColorStop(1, LIGHT(0.1)); g.fillStyle = gd; g.fillRect(u - 18, 0, 36, 256 * len); } g.fillStyle = shade(s.color, 0.82); g.fillRect(0, 256 * 0.84, 128, 256 * 0.06); } // billowing sleeve gathered at the wrist
    if (t.kind === "tracksuit" && outer) { g.fillStyle = t.stripe; g.fillRect(40, 0, 14, 256 * 0.86); g.fillRect(74, 0, 14, 256 * 0.86); }
    if (t.kind === "jersey") { g.fillStyle = t.color2; g.fillRect(0, 256 * len - 26, 128, 12); }
    if (t.kind === "tunic" && len >= 0.95) { g.fillStyle = t.trim; g.fillRect(0, 256 * 0.86, 128, 256 * 0.06); }
    if (t.kind === "waistcoat" && detail && len >= 0.95) { g.fillStyle = DARK(0.12); for (let y = 256 * 0.55; y < 256 * 0.62; y += 6) g.fillRect(0, y, 128, 3); }  // rolled-up crease
    if (t.kind === "skeleton") limbBones(g, 128, 256 * len, t.bone);
    if (t.kind === "labCoat" && len >= 0.95) { g.fillStyle = DARK(0.08); g.fillRect(0, 256 * 0.86, 128, 256 * 0.1); stitch(g, [[0, 256 * 0.86], [128, 256 * 0.86]]); }
    if (s.cuff) {
      g.fillStyle = s.cuff; g.fillRect(0, 256 * 0.87, 128, 256 * 0.13);
      g.fillStyle = s.color; g.fillRect(0, 256 * 0.905, 128, 4); g.fillRect(0, 256 * 0.95, 128, 4);
    } else if (detail && len >= 0.95 && ["hoodie", "sweater", "jacket", "puffer", "tracksuit", "cardigan"].includes(t.kind)) ribs(g, 0, 256 * 0.86, 128, 256 * 0.09, shade(s.color, 0.88));
    else if (detail && len >= 0.95 && (t.kind === "suit" || t.kind === "blazer")) { g.fillStyle = t.shirt; g.fillRect(0, 256 * 0.86, 128, 256 * 0.05); }
    if (detail) {
      g.save(); g.beginPath(); g.rect(0, 0, 128, 256 * len); g.clip();
      fabric(g, 128, 256 * len, "as" + s.color, { edges: true });
      g.restore();
      if (len < 0.95) { g.fillStyle = DARK(0.25); g.fillRect(0, 256 * len - 4, 128, 4); stitch(g, [[0, 256 * len - 10], [128, 256 * len - 10]]); } // short-sleeve hem
    }
  });
};

/** one leg side face (1x2 studs, v = 0 at the hip) */
export const legSide = (o: Outfit, skin: string, outer = false) =>
  tex("ls" + JSON.stringify(o.legs) + skin + (o.detail !== false) + outer, 128, 256, (g) => {
    const style = o.legs.style ?? "plain", detail = o.detail !== false;
    const len = o.legs.length ?? (style === "shorts" ? 0.42 : style === "pleated" ? 0.05 : 1);
    g.fillStyle = skin; g.fillRect(0, 0, 128, 256);
    if (detail) shadeForm(g, 128, 256);
    g.fillStyle = o.legs.color; g.fillRect(0, 0, 128, 256 * len);
    if (detail) {
      g.save(); g.beginPath(); g.rect(0, 0, 128, 256 * len); g.clip();
      if (style === "jeans") {
        for (let y = -128; y < 256; y += 5) { g.strokeStyle = LIGHT(0.05); g.lineWidth = 1; g.beginPath(); g.moveTo(0, y); g.lineTo(128, y + 128); g.stroke(); }      // twill
        const kn = g.createRadialGradient(64, 256 * 0.5, 4, 64, 256 * 0.5, 50); kn.addColorStop(0, LIGHT(0.2)); kn.addColorStop(1, LIGHT(0)); g.fillStyle = kn; g.fillRect(0, 60, 128, 140); // faded knee
        stitch(g, [[10, 0], [10, 256]], "#d8902a", 2); stitch(g, [[118, 0], [118, 256]], "#d8902a", 2);
        g.strokeStyle = "#d8902a"; g.setLineDash([5, 4]); g.lineWidth = 2; g.beginPath(); g.arc(128, 0, 50, Math.PI / 2, Math.PI); g.stroke(); g.setLineDash([]); // pocket curve
      }
      if (style === "check") { g.fillStyle = o.legs.stripe ?? "#1a1a1e"; for (let y = 0; y < 256; y += 16) for (let x = (y / 16) % 2 ? 8 : 0; x < 128; x += 16) g.fillRect(x, y, 8, 8); }  // chef's check
      if (style === "shorts") { const gd = g.createLinearGradient(0, 0, 0, 256 * len); gd.addColorStop(0, DARK(0)); gd.addColorStop(1, DARK(0.15)); g.fillStyle = gd; g.fillRect(0, 0, 128, 256 * len); }
      fabric(g, 128, 256 * len, "ls" + o.legs.color);
      g.restore();
      if (style === "shorts") { g.fillStyle = shade(o.legs.color, 0.75); g.fillRect(0, 256 * len - 10, 128, 10); }
      stitch(g, [[0, 6], [128, 6]]); // waistband
      const cs = g.createLinearGradient(0, 0, 0, 256 * 0.14); cs.addColorStop(0, DARK(0.38)); cs.addColorStop(1, DARK(0)); // contact shadow under the shirt hem
      g.fillStyle = cs; g.fillRect(0, 0, 128, 256 * 0.14);
    }
    if (style === "track" && outer) { g.fillStyle = o.legs.stripe ?? "#f2efe8"; g.fillRect(40, 0, 14, 256 * len); g.fillRect(74, 0, 14, 256 * len); }
    if (style === "bones") limbBones(g, 128, 256 * 0.88, o.legs.stripe ?? "#ece6d6");
    if (style === "track") { g.fillStyle = shade(o.legs.color, 0.8); g.fillRect(0, 256 * 0.84, 128, 256 * 0.06); } // cuffed ankle
    if (o.legs.socks) { // knee socks with a striped top
      g.fillStyle = o.legs.socks; g.fillRect(0, 256 * 0.48, 128, 256 * 0.47);
      g.fillStyle = shade(o.legs.socks, 0.75); g.fillRect(0, 256 * 0.48, 128, 8); g.fillRect(0, 256 * 0.48 + 14, 128, 6);
      for (let x = 0; x < 128; x += 8) { g.fillStyle = DARK(0.08); g.fillRect(x, 256 * 0.48, 3, 256 * 0.47); }
    }
    if (o.legs.shoeStyle === "sandal") { g.fillStyle = o.legs.shoes ?? "#8a5a3a"; g.fillRect(0, 256 * 0.86, 128, 10); g.fillRect(0, 256 * 0.95, 128, 256 * 0.05); }
    else if ((o.legs.shoeStyle ?? "flat") === "flat") { g.fillStyle = o.legs.shoes ?? "#0c0a0e"; g.fillRect(0, 256 * 0.9, 128, 256 * 0.1); }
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
    const bl = opts?.blue;
    g.fillStyle = bl?.a ? "#" + new THREE.Color(skin).lerp(new THREE.Color(bl.c), bl.a).getHexString() : skin; g.fillRect(0, 0, 1024, 512);
    // blue patches (liars-blue): soft spots on the nose (front) and the ears (the sides, +-90 degrees)
    const spot = (x: number, y: number, rx: number, ry: number, k: number) => {
      if (k <= 0) return;
      const c = new THREE.Color(bl!.c), rgb = `${Math.round(c.r * 255)},${Math.round(c.g * 255)},${Math.round(c.b * 255)}`;
      const gr = g.createRadialGradient(x, y, 0, x, y, rx); gr.addColorStop(0, `rgba(${rgb},${k})`); gr.addColorStop(0.65, `rgba(${rgb},${k})`); gr.addColorStop(1, `rgba(${rgb},0)`);
      g.save(); g.translate(x, y); g.scale(1, ry / rx); g.translate(-x, -y); g.fillStyle = gr; g.fillRect(x - rx, y - rx, rx * 2, rx * 2); g.restore();
    };
    if (bl) { spot(512, 285, 70, 60, bl.n); spot(256, 255, 62, 85, bl.e); spot(768, 255, 62, 85, bl.e); }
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
