// Flowing hairstyles (added 2026-12-08), modelled on licensed marketplace hair zaiyh picked (IMG_6213):
//   fluffyBoy   - "Fluffy Messy Smirk Boy Hair": soft layered volume, a pointed fringe down to the brows, tips flicking out
//   animeMessy  - "Cute messy anime hair" (black with blue tips): the same cut, spikier and stiffer; use `tips`
//   wolfLong    - "Fluffy Mox Wolfcut": fluffy top, long layered tails to the shoulders, face-framing strands
//   summerWaves - "Blonde & Blue Summer Waves" / "Brown Summer Waves": long waves to the chest, middle part, curtain bangs
//   wavyBangs   - "Kawaii Girl Wavy Hair w Bangs": long soft waves with a full wispy fringe
//   wispyBun    - "Wispy Cute Bun": a high messy bun, wispy bangs, two long face-framing strands
//   curlyPigtails - "Long Black Anime Curly Pigtails": bangs, two tails tied low at the sides ending in ringlets
// `tips` (optional) is a second colour the locks fade into toward their ends.
import * as THREE from "three";
import { A_SIDE, FlowHair, jit, spread, surf } from "./flowHair";

export const FLOW_STYLES = ["fluffyBoy", "animeMessy", "wolfLong", "summerWaves", "wavyBangs", "wispyBun", "curlyPigtails"] as const;
export type FlowStyle = (typeof FLOW_STYLES)[number];
export const isFlowStyle = (s: string): s is FlowStyle => (FLOW_STYLES as readonly string[]).includes(s);

const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
/** the cap reaches the brows at the front, past the ears at the sides and to the nape at the back */
const shortEdge = (deg: number) => A_SIDE + 0.06 + 0.32 * Math.min(1, Math.abs(deg) / 75);
const longEdge = (deg: number) => A_SIDE + 0.04 + 0.5 * Math.min(1, Math.abs(deg) / 70);

/** the fluffy layered short cut shared by fluffyBoy, animeMessy and the top of wolfLong */
const fluffyTop = (h: FlowHair, stiff: number, spiky: number, fringeSweep = 18) => {
  const w = 0.36 - spiky * 0.08, th = 0.5 - spiky * 0.1;
  // under-layer at the back and sides, falling to the nape and over the ears
  spread(h, 20, 55, 305, (deg, i) => ({ deg, a: A_SIDE - 0.22 + jit(i, 1) * 0.1, len: 0.6 + jit(i, 2) * 0.14, w: w + 0.04, thick: th,
    sweep: jit(i, 3) * 24, lift: 0.04, grav: 1.4 - stiff * 0.4, flick: 0.06 + spiky * 0.08, out: 0.03, shade: 0.82 }));
  // middle layer: covers the top of the head, falling over the under-layer
  spread(h, 18, 35, 325, (deg, i) => ({ deg, a: 0.3 + jit(i, 4) * 0.12, len: 0.72 + jit(i, 5) * 0.14, w: w + 0.02, thick: th,
    sweep: jit(i, 6) * 30, lift: 0.12 + stiff * 0.2, grav: 1.4 - stiff * 0.5, flick: 0.06 + spiky * 0.1, out: 0.07 }));
  // crown volume: short soft locks that rise a little, then fall outward
  spread(h, 12, 0, 330, (deg, i) => ({ deg, a: 0.05 + jit(i, 7) * 0.06, len: 0.5 + jit(i, 8) * 0.12 + spiky * 0.08, w, thick: th,
    sweep: jit(i, 9) * 40, lift: 0.3 + stiff * 0.5, grav: 1.5 - stiff * 0.7, flick: 0.04, out: 0.11 }));
  // the fringe: pointed locks over the forehead, swept a little to one side, ending at the brows
  spread(h, 9, -52, 52, (deg, i) => ({ deg, a: 0.18 + jit(i, 10) * 0.08, len: 0.72 + jit(i, 11) * 0.1, w: w - 0.03, thick: th - 0.05,
    sweep: fringeSweep + deg * 0.25 + jit(i, 12) * 12, lift: 0.18 + stiff * 0.2, grav: 1.3 - stiff * 0.3, flick: -0.02, out: 0.1 }));
  // sideburn locks in front of the ears
  for (const sx of [-1, 1]) spread(h, 3, sx * 60, sx * 82, (deg, i) => ({ deg, a: A_SIDE - 0.06, len: 0.42 + jit(i, 13) * 0.08,
    w: 0.24, thick: th, sweep: -sx * 8, lift: 0.02, grav: 1.4, out: 0.05 }));
};

/** long locks all round: back, sides and (optionally) in front of the shoulders */
const longFall = (h: FlowHair, len: number, wave: number, opts: { front?: boolean; layered?: boolean } = {}) => {
  spread(h, 22, 92, 268, (deg, i) => ({ deg, a: A_SIDE - 0.34 + jit(i, 20) * 0.2, len: len + jit(i, 21) * 0.25 - (opts.layered ? (i % 3) * 0.25 : 0),
    w: 0.44, thick: 0.38, sweep: jit(i, 22) * 10, lift: 0.04, grav: 1.6, wave, waves: 1.6, flick: opts.layered ? 0.12 : 0.03, out: 0.05 + (i % 2) * 0.04,
    shade: i % 2 ? 1 : 0.86 }));
  for (const sx of [-1, 1]) {
    spread(h, 6, sx * 58, sx * 100, (deg, i) => ({ deg, a: A_SIDE - 0.34 + jit(i, 23) * 0.1, len: len * 0.92 + jit(i, 24) * 0.2,
      w: 0.4, thick: 0.38, sweep: jit(i, 25) * 8, lift: 0.04, grav: 1.6, wave, waves: 1.6, flick: 0.03, out: 0.08 }));
    if (opts.front) spread(h, 3, sx * 42, sx * 56, (deg, i) => ({ deg, a: A_SIDE - 0.24, len: len * 0.85 + jit(i, 26) * 0.15,
      w: 0.32, thick: 0.4, sweep: -sx * 4, lift: 0.04, grav: 1.6, wave, waves: 1.5, out: 0.09 }));
  }
};

export const buildFlowHair = (style: FlowStyle, color: string, tips?: string, opts: { underHat?: boolean; detail?: number } = {}) => {
  const h = new FlowHair(color, tips, opts.underHat, opts.detail ?? 1);
  switch (style) {
    case "fluffyBoy":
      h.cap(shortEdge); fluffyTop(h, 0.2, 0.2); break;
    case "animeMessy":
      h.cap(shortEdge); fluffyTop(h, 0.75, 1, 10); break;
    case "wolfLong":
      h.cap(longEdge); fluffyTop(h, 0.3, 0.4, 0);
      // long layered tails at the back, flicking out at the shoulders
      spread(h, 11, 110, 250, (deg, i) => ({ deg, a: A_SIDE - 0.15 + jit(i, 30) * 0.1, len: 1.25 + jit(i, 31) * 0.3, w: 0.36, thick: 0.42,
        sweep: jit(i, 32) * 20, lift: 0.12, grav: 1.1, flick: 0.18, out: 0.09 }));
      for (const sx of [-1, 1]) spread(h, 3, sx * 48, sx * 70, (deg, i) => ({ deg, a: A_SIDE - 0.18, len: 1.0 + jit(i, 33) * 0.2,
        w: 0.3, thick: 0.42, sweep: -sx * 6, lift: 0.1, grav: 1.2, flick: 0.1, out: 0.09 }));
      break;
    case "summerWaves":
    case "wavyBangs": {
      h.cap(longEdge);
      const bangs = style === "wavyBangs";
      // the top: locks from the middle part sweeping down to each side
      for (const sx of [-1, 1]) spread(h, 8, sx * 8, sx * 170, (deg, i) => ({ deg, a: 0.1 + jit(i, 40) * 0.05, len: 0.9 + jit(i, 41) * 0.15,
        w: 0.4, thick: 0.4, sweep: bangs ? jit(i, 42) * 10 : sx * 30, lift: 0.2, grav: 1.1, out: 0.08, shade: 1.02 }));
      longFall(h, 3.0, 0.07, { front: true });
      if (bangs) spread(h, 9, -48, 48, (deg, i) => ({ deg, a: 0.22 + jit(i, 43) * 0.05, len: 0.62 + jit(i, 44) * 0.1, w: 0.28, thick: 0.38,
        sweep: deg * 0.2 + jit(i, 45) * 10, lift: 0.3, grav: 1.1, out: 0.1 }));
      else for (const sx of [-1, 1]) spread(h, 3, sx * 8, sx * 40, (deg, i) => ({ deg, a: 0.25, len: 0.95 + jit(i, 46) * 0.1, w: 0.24, thick: 0.4,
        sweep: sx * 55, lift: 0.3, grav: 1.1, wave: 0.03, out: 0.1 }));  // curtain bangs parting at the middle
      break;
    }
    case "wispyBun": {
      h.cap((deg) => shortEdge(deg) - 0.05, 0.85);
      const bun = V(0, 1.44, -0.2);
      // swept up from all round to the bun
      spread(h, 24, 0, 345, (deg, i) => {
        const { p } = surf(deg, shortEdge(deg) - 0.12, 0.03), mid = surf(deg, 0.5, 0.08).p;
        h.path({ pts: [p, mid, bun.clone().add(V(jit(i, 50) * 0.1, -0.05, jit(i, 51) * 0.1))], w: 0.32, thick: 0.35, shade: 0.95 });
        return null;
      });
      // the bun: curled locks wound around a centre
      for (let i = 0; i < 9; i++) {
        const a0 = (i / 9) * Math.PI * 2, pts: THREE.Vector3[] = [];
        for (let k = 0; k <= 6; k++) {
          const a = a0 + k * 0.75, r = 0.3 - k * 0.012, y = (k - 3) * 0.05 + jit(i, 52) * 0.06;
          pts.push(bun.clone().add(V(Math.cos(a) * r, y + Math.sin(a * 0.5) * 0.08, Math.sin(a) * r)));
        }
        h.path({ pts, w: 0.3, thick: 0.6 });
      }
      // wispy bangs and face-framing strands
      spread(h, 7, -42, 42, (deg, i) => ({ deg, a: 0.24, len: 0.6 + jit(i, 53) * 0.12, w: 0.2, thick: 0.35, sweep: deg * 0.3 + jit(i, 54) * 20, lift: 0.3, grav: 1.1, out: 0.08 }));
      for (const sx of [-1, 1]) h.lock({ deg: sx * 52, a: A_SIDE - 0.04, len: 1.0, w: 0.16, thick: 0.4, sweep: -sx * 4, lift: 0, grav: 2.2, wave: 0.04, waves: 2, out: 0.06 });
      break;
    }
    case "curlyPigtails": {
      h.cap(longEdge, 0.85);
      // full bangs
      spread(h, 9, -50, 50, (deg, i) => ({ deg, a: 0.22 + jit(i, 60) * 0.05, len: 0.64 + jit(i, 61) * 0.08, w: 0.3, thick: 0.38, sweep: deg * 0.15, lift: 0.3, grav: 1.1, out: 0.09 }));
      for (const sx of [-1, 1]) {
        const tie = V(sx * 0.66, 0.78, -0.22);
        // the top half combed toward the tie
        spread(h, 9, sx * 30, sx * 175, (deg, i) => {
          h.path({ pts: [surf(deg, 0.08 + jit(i, 62) * 0.05, 0.05).p, surf(deg, 0.45, 0.07).p, tie.clone().add(V(0, jit(i, 63) * 0.06, jit(i, 64) * 0.06))], w: 0.38, thick: 0.35, shade: 0.97 });
          return null;
        });
        // the tail: ringlets falling from the tie, past the shoulder at the back
        for (let k = 0; k < 7; k++) {
          const o = V(sx * (0.06 + jit(k, 65) * 0.1), 0, jit(k, 66) * 0.12), L = 2.0 + jit(k, 67) * 0.4;
          h.path({ pts: [tie.clone().add(o.clone().multiplyScalar(0.3)), tie.clone().add(V(sx * 0.18, -0.25, -0.1)).add(o),
            V(sx * 0.85, 0.05, -0.62).add(o), V(sx * 0.9, -L * 0.6, -0.66).add(o)], w: 0.3, thick: 0.6, curl: 0.09, waves: 3.5, phase: k * 0.9 });
        }
        h.path({ pts: [tie.clone().add(V(-sx * 0.02, 0.06, 0)), tie.clone().add(V(0, 0, 0.08)), tie.clone().add(V(0, -0.06, 0))], w: 0.22, thick: 1, shade: 0.4 }); // the tie
      }
      // back of the head under the tails
      spread(h, 8, 120, 240, (deg, i) => ({ deg, a: A_SIDE - 0.2, len: 0.6, w: 0.3, thick: 0.4, sweep: jit(i, 68) * 10, lift: 0.08, grav: 1.2, out: 0.04, shade: 0.9 }));
      break;
    }
  }
  const g = new THREE.Group();
  g.add(h.mesh());
  return g;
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
    spread(h, n, from, to, (deg, i) => ({ deg, a: aAt(0.3) + 0.24 + Math.abs(deg) * 0.0008, len: len + jit(i, 70) * 0.08, w, thick: 0.6,
      sweep: -deg * 0.4, lift: 0.25, grav: 1.2, flick: 0.02, out: 0.04, coverFace: true }));
  if (style === "full") {
    // along the jaw from the ears to the corners of the mouth, then the chin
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
    for (let k = 0; k < 11; k++) {
      const x = (k / 10 - 0.5) * 0.95, z = 0.62 - Math.abs(x) * 0.25;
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
  h.cap(shortEdge); fluffyTop(h, 0.2, 0.2);
  return (CROWD = h.mesh().geometry);
};
