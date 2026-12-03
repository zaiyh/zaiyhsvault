// Practical lights: the lamps, candles, windows and rim lights a shot places in its set (shot "lights").
// The examples the user picked get their depth from these: a dark room with warm pools of light, a cool night with a
// lit window, a figure outlined by a rim light. Everything is a pure function of the frame (flicker is hashed).
import * as THREE from "three";
import { hash01 } from "../core/rng";

export type PracticalSpec = {
  kind: "point" | "spot" | "rim";
  pos?: [number, number, number]; target?: [number, number, number]; from?: [number, number, number];
  color?: string; intensity?: number; distance?: number; angle?: number; penumbra?: number;
  shadow?: boolean; flicker?: number; gobo?: "blinds" | "window" | "leaves";
};

/** projected patterns for spot lights (white = light passes) */
const goboTexture = (kind: string, seed: number) => {
  const c = document.createElement("canvas");
  c.width = c.height = 256;
  const g = c.getContext("2d")!;
  g.fillStyle = "#000";
  g.fillRect(0, 0, 256, 256);
  g.fillStyle = "#fff";
  if (kind === "blinds") {
    for (let y = 18; y < 238; y += 22) g.fillRect(28, y, 200, 13);
  } else if (kind === "window") {
    const m = 10;
    for (const [x, y] of [[40, 40], [130, 40], [40, 130], [130, 130]]) g.fillRect(x + m / 2, y + m / 2, 86 - m, 86 - m);
  } else {
    // dappled light through leaves: soft blobs
    g.fillStyle = "#fff";
    g.fillRect(0, 0, 256, 256);
    g.fillStyle = "#000";
    for (let i = 0; i < 70; i++) {
      const x = hash01(i * 3 + 1, seed) * 256, y = hash01(i * 3 + 2, seed) * 256, r = 10 + hash01(i * 3 + 3, seed) * 26;
      g.beginPath(); g.arc(x, y, r, 0, Math.PI * 2); g.fill();
    }
    g.filter = "blur(6px)";
    g.drawImage(c, 0, 0);
  }
  // soft round edge so the cone never shows a hard square
  const grd = g.createRadialGradient(128, 128, 90, 128, 128, 128);
  grd.addColorStop(0, "rgba(0,0,0,0)");
  grd.addColorStop(1, "rgba(0,0,0,1)");
  g.filter = "none";
  g.fillStyle = grd;
  g.fillRect(0, 0, 256, 256);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
};

export const buildPracticals = (scene: THREE.Scene, specs: PracticalSpec[], seed: number) => {
  const live: { light: THREE.Light; base: number; flicker: number; k: number }[] = [];
  specs.forEach((p, k) => {
    const color = new THREE.Color(p.color ?? "#ffb46a");
    let light: THREE.Light;
    if (p.kind === "point") {
      const l = new THREE.PointLight(color, p.intensity ?? 30, p.distance ?? 0, 2);
      l.position.set(...(p.pos ?? [0, 6, 0]));
      if (p.shadow) { l.castShadow = true; l.shadow.mapSize.set(1024, 1024); l.shadow.bias = -0.002; l.shadow.radius = 6; }
      light = l;
    } else if (p.kind === "spot") {
      const l = new THREE.SpotLight(color, p.intensity ?? 120, p.distance ?? 40, THREE.MathUtils.degToRad(p.angle ?? 25), p.penumbra ?? 0.5, 2);
      l.position.set(...(p.pos ?? [0, 12, 0]));
      l.target.position.set(...(p.target ?? [0, 0, 0]));
      if (p.shadow || p.gobo) { l.castShadow = true; l.shadow.mapSize.set(2048, 2048); l.shadow.bias = -0.0008; l.shadow.radius = 3; }
      if (p.gobo) l.map = goboTexture(p.gobo, seed + k);
      scene.add(l.target);
      light = l;
    } else {
      // rim: a directional light from behind/above the subjects. No shadow, so it only adds an outline
      const l = new THREE.DirectionalLight(color, p.intensity ?? 2.5);
      const from = new THREE.Vector3(...(p.from ?? [0.3, 0.6, -1])).normalize();
      const at = new THREE.Vector3(...(p.target ?? [0, 3, 0]));
      l.position.copy(at).addScaledVector(from, 40);
      l.target.position.copy(at);
      scene.add(l.target);
      light = l;
    }
    scene.add(light);
    live.push({ light, base: light.intensity, flicker: p.flicker ?? 0, k });
  });
  return {
    update: (f: number) => {
      for (const l of live) if (l.flicker > 0) {
        // two hashed noise rates blended smoothly between whole frames: a candle wobble, not a strobe
        const n = Math.floor(f / 2), u = f / 2 - n;
        const a = hash01(n * 7 + l.k, seed), b = hash01((n + 1) * 7 + l.k, seed);
        const slow = Math.sin(f * 0.13 + l.k * 1.7) * 0.5 + 0.5;
        const v = (a + (b - a) * u) * 0.6 + slow * 0.4;
        l.light.intensity = l.base * (1 - l.flicker * 0.45 + l.flicker * 0.45 * 2 * v * 0.85);
      }
    },
  };
};
