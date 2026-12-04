// Living shadows (added 2026-12-04 for "shadows"): an avatar drawn as a flat, unlit silhouette with two pale eyes.
// The body keeps the owner's exact shape (hair, gear, hat brim and all), so a shadow reads as *someone's* shadow.
// The eyes carry the acting: every expression in faces.ts maps to an eye shape (wide when scared, arcs when happy...).
import * as THREE from "three";
import { EXPRESSIONS } from "./faces";
import type { FaceOpts } from "./faces";

export type SilhouetteOpts = {
  /** body colour (default a blue-black, so it still reads against a black night) */
  color?: string;
  /** 0..1 (default 1). Below 1 the parts overlap visibly; keep 1 unless it is a ghostly moment */
  opacity?: number;
  /** pale eyes on the face (default true) */
  eyes?: boolean;
  eyeColor?: string;
  /** lie flat on the ground like a real cast shadow (feet at the actor's position, body along `flatDir`) */
  flat?: boolean;
  /** with flat: direction the body lies in, degrees (0 = +Z, like yaw). Default: the actor's heading + 180 */
  flatDir?: number;
  /** with flat: length multiplier (a low lamp stretches a shadow), default 1.6 */
  stretch?: number;
  /** a black eye on the character's left ("L") or right ("R") eye: a swollen bruise ring, the eye half shut.
   *  On a shadow it is very hard to see, which is the joke (added for "shadows") */
  blackEye?: "L" | "R";
};

type EyeShape = "open" | "wide" | "arcs" | "line" | "half" | "angry" | "sad" | "tear";

/** pick the shadow's eye shape from a normal expression */
export const shadowEyes = (expression: string, o?: FaceOpts): EyeShape => {
  if (o?.blink) return "line";
  const s = EXPRESSIONS[expression];
  if (!s) return "open";
  const e = o?.eyes ?? s.eyes, b = s.brows;
  if (e === "wide" || e === "hollow" || e === "spiral" || e === "dots") return "wide";
  if (e === "arcs" || e === "closedWavy" || e === "chevron" || e === "star" || e === "heart") return "arcs";
  if (e === "lines" || e === "squint" || e === "wink") return "line";
  if (e === "halfLid" || e === "sleepy") return "half";
  if (e === "teary") return "tear";
  if (b === "angry") return "angry";
  if (b === "sad" || b === "worried") return "sad";
  if (/shock|surprise|scream|scared|fear/i.test(expression)) return "wide";
  return "open";
};

const cache = new Map<string, THREE.CanvasTexture>();

/** head texture for a shadow: the body colour all round, two eyes at the front (same layout as faces.ts heads) */
export const shadowHeadTexture = (color: string, eyeColor: string, shape: EyeShape, look: [number, number] = [0, 0], showEyes = true, blackEye?: "L" | "R") => {
  const key = [color, eyeColor, shape, look[0].toFixed(3), look[1].toFixed(3), showEyes, blackEye ?? ""].join("|");
  let t = cache.get(key);
  if (t) return t;
  const F = 512, face = document.createElement("canvas");
  face.width = face.height = F;
  const g = face.getContext("2d")!;
  g.fillStyle = color; g.fillRect(0, 0, F, F);
  if (showEyes) {
    const dx = look[0] * F * 1.6, dy = look[1] * F * 1.6;
    for (const side of [-1, 1]) {
      const cx = F / 2 + side * F * 0.15 + dx, cy = F * 0.47 + dy;
      // the character's left eye is on the viewer's right (+x on the canvas)
      const bruised = blackEye !== undefined && (blackEye === "L" ? side === 1 : side === -1);
      if (bruised) {
        // a swollen ring just a shade off the body colour: there, but hard to see
        const ring = new THREE.Color(color).lerp(new THREE.Color("#3a1f4a"), 0.55).getStyle();
        g.fillStyle = ring; g.beginPath(); g.ellipse(F / 2 + side * F * 0.15, F * 0.47, F * 0.12, F * 0.13, 0, 0, Math.PI * 2); g.fill();
        g.fillStyle = color; g.beginPath(); g.ellipse(F / 2 + side * F * 0.15, F * 0.47, F * 0.085, F * 0.095, 0, 0, Math.PI * 2); g.fill();
        g.fillStyle = ring; g.beginPath(); g.ellipse(F / 2 + side * F * 0.15 + F * 0.03, F * 0.52, F * 0.05, F * 0.035, 0.4, 0, Math.PI * 2); g.fill();
      }
      g.fillStyle = eyeColor; g.strokeStyle = eyeColor; g.lineCap = "round";
      const ell = (rx: number, ry: number) => { g.beginPath(); g.ellipse(cx, cy, rx, ry, 0, 0, Math.PI * 2); g.fill(); };
      if (shape === "open" || shape === "tear" || shape === "angry" || shape === "sad") ell(F * 0.055, F * 0.08);
      if (shape === "wide") {
        ell(F * 0.085, F * 0.095);
        g.fillStyle = color; g.beginPath(); g.arc(cx + dx * 0.15, cy + dy * 0.15, F * 0.022, 0, Math.PI * 2); g.fill();
      }
      if (shape === "arcs") { g.lineWidth = F * 0.035; g.beginPath(); g.arc(cx, cy + F * 0.03, F * 0.055, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); }
      if (shape === "line") { g.lineWidth = F * 0.03; g.beginPath(); g.moveTo(cx - F * 0.055, cy); g.lineTo(cx + F * 0.055, cy); g.stroke(); }
      if (shape === "half") { g.beginPath(); g.ellipse(cx, cy, F * 0.055, F * 0.06, 0, 0, Math.PI); g.fill(); }
      if (shape === "angry" || shape === "sad") {
        // a lid cut across the top: angry slopes down to the nose, sad slopes down to the outside
        const inner = shape === "angry" ? 1 : -1;
        g.fillStyle = color; g.beginPath();
        g.moveTo(cx - side * inner * F * 0.09, cy - F * 0.1);
        g.lineTo(cx - side * inner * F * 0.09, cy - F * 0.0);
        g.lineTo(cx + side * inner * F * 0.09, cy - F * 0.1);
        g.closePath(); g.fill();
      }
      if (bruised && shape !== "line" && shape !== "arcs") { g.fillStyle = color; g.fillRect(cx - F * 0.1, cy - F * 0.11, F * 0.2, F * 0.085); }
      if (shape === "tear") { g.fillStyle = eyeColor; g.beginPath(); g.ellipse(cx + side * F * 0.02, cy + F * 0.12, F * 0.014, F * 0.024, 0, 0, Math.PI * 2); g.fill(); }
    }
  }
  const c = document.createElement("canvas");
  c.width = 1024; c.height = 512;
  const h = c.getContext("2d")!;
  h.fillStyle = color; h.fillRect(0, 0, 1024, 512);
  // the same column mapping as the normal heads: the face covers -80..80 degrees around the front
  for (let x = 0; x < 1024; x++) {
    const ang = (x / 1024 - 0.5) * Math.PI * 2;
    if (Math.abs(ang) > 1.4) continue;
    const sx = (0.5 + Math.sin(ang) / 2) * F;
    h.drawImage(face, sx, 0, 1, F, x, 0, 1, 512);
  }
  t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 8;
  cache.set(key, t);
  return t;
};

/** turn every mesh under `root` into the silhouette material; returns the head material (gets the eye texture) */
export const applySilhouette = (root: THREE.Object3D, headMesh: THREE.Mesh, o: SilhouetteOpts) => {
  const color = o.color ?? "#0a0b12", opacity = o.opacity ?? 1;
  const body = new THREE.MeshBasicMaterial({ color, transparent: opacity < 1, opacity, depthWrite: opacity >= 1 });
  if (o.flat) { body.polygonOffset = true; body.polygonOffsetFactor = -2; body.polygonOffsetUnits = -2; }
  root.traverse((x) => {
    const m = x as THREE.Mesh;
    if (!m.isMesh) return;
    m.castShadow = false; m.receiveShadow = false;
    if (m !== headMesh) m.material = body;
  });
  const head = new THREE.MeshBasicMaterial({ transparent: opacity < 1, opacity, depthWrite: opacity >= 1 });
  if (o.flat) { head.polygonOffset = true; head.polygonOffsetFactor = -3; head.polygonOffsetUnits = -3; }
  headMesh.material = head;
  return head;
};
