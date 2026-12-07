// Effects library. Every effect is stateless: what it shows at frame f is computed from f and a seed only, so frames
// can be rendered in any order and sub-frame samples (motion blur) just work. Sizes are studs, times are frames at 30 fps.
// Looks and timings follow the measurements in reconstruction report D, section 5, and were tuned by eye against
// reference frames on the effects sheet (data/fx_tests.json, scripts/fxsheet.sh).
import * as THREE from "three";
import { Registry } from "../core/registry";
import { hash01, rng } from "../core/rng";
import { softDiscTexture } from "../tex/textures";
import { buildMirrors } from "./mirror";

export type Vfx = { object: THREE.Object3D; update: (f: number, camera: THREE.PerspectiveCamera) => void };
export type VfxBuilder = (params: Record<string, any>, seed: number) => Vfx;
export const vfx = new Registry<VfxBuilder>("vfx");

const hdr = (hex: string, k: number) => new THREE.Color(hex).multiplyScalar(k);
let DISC: THREE.Texture | null = null;
const disc = () => (DISC ??= softDiscTexture(128, 0.05));

/** irregular starburst: a soft core with uneven rays (the reference fireballs and hand fire read as spiky stars) */
const starTextures: THREE.Texture[] = [];
const star = (variant: number) => {
  const v = variant % 4;
  if (starTextures[v]) return starTextures[v];
  const S = 256, c = document.createElement("canvas");
  c.width = c.height = S;
  const g = c.getContext("2d")!, r = rng(1234 + v * 17);
  const core = g.createRadialGradient(S / 2, S / 2, 0, S / 2, S / 2, S * 0.3);
  core.addColorStop(0, "rgba(255,255,255,1)"); core.addColorStop(0.45, "rgba(255,255,255,0.75)"); core.addColorStop(1, "rgba(255,255,255,0)");
  g.fillStyle = core; g.fillRect(0, 0, S, S);
  g.translate(S / 2, S / 2);
  const rays = 11 + Math.floor(r() * 5);
  for (let i = 0; i < rays; i++) {
    const a = (i / rays) * Math.PI * 2 + (r() - 0.5) * 0.5, len = S * (0.26 + r() * 0.22), w = S * (0.035 + r() * 0.04);
    const grd = g.createLinearGradient(0, 0, Math.cos(a) * len, Math.sin(a) * len);
    grd.addColorStop(0, "rgba(255,255,255,0.9)"); grd.addColorStop(1, "rgba(255,255,255,0)");
    g.fillStyle = grd;
    g.beginPath(); g.moveTo(Math.cos(a + 1.57) * w, Math.sin(a + 1.57) * w); g.lineTo(Math.cos(a) * len, Math.sin(a) * len); g.lineTo(Math.cos(a - 1.57) * w, Math.sin(a - 1.57) * w); g.closePath(); g.fill();
  }
  const t = new THREE.CanvasTexture(c);
  return (starTextures[v] = t);
};
const additive = (map: THREE.Texture, color: THREE.Color) => new THREE.SpriteMaterial({ map, color, blending: THREE.AdditiveBlending, depthWrite: false, fog: false, transparent: true });

// ---------------------------------------------------------------- embers
// Rising sparks in a box that wraps around its centre: an endless field with no state. On the reference they are
// bright yellow teardrops, 4-14 px far away and soft ovals up to ~100 px close to the lens.
vfx.add("embers", (p, seed) => {
  const n = p.count ?? 450, box: [number, number, number] = p.box ?? [60, 30, 60], centre: [number, number, number] = p.centre ?? [0, 12, 0];
  const r = rng(seed), base = new Float32Array(n * 3), rnd = new Float32Array(n * 4);
  for (let i = 0; i < n; i++) {
    base.set([r(), r(), r()], i * 3);
    rnd.set([r(), r(), r(), r()], i * 4);
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute("position", new THREE.BufferAttribute(base, 3));
  geo.setAttribute("aRnd", new THREE.BufferAttribute(rnd, 4));
  const mat = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false,
    uniforms: {
      uT: { value: 0 }, uBox: { value: new THREE.Vector3(...box) }, uCentre: { value: new THREE.Vector3(...centre) },
      uRise: { value: p.rise ?? 2.6 }, uWind: { value: new THREE.Vector2(...(p.wind ?? [1.2, 0.3])) },
      uSize: { value: p.size ?? 0.34 }, uPx: { value: 1920 }, uHot: { value: hdr(p.hot ?? "#fff3b4", p.gain ?? 2.2) }, uCool: { value: hdr(p.cool ?? "#f08a2c", p.gain ?? 2.2) },
    },
    vertexShader: /* glsl */ `
      attribute vec4 aRnd; uniform float uT, uRise, uSize, uPx; uniform vec3 uBox, uCentre; uniform vec2 uWind;
      varying float vK; varying float vNear;
      void main() {
        float sp = 0.6 + aRnd.x * 0.9;
        vec3 q = position;
        q.y = fract(q.y + uT * uRise * sp / uBox.y);
        q.x = fract(q.x + uT * uWind.x * sp / uBox.x + sin(uT * (0.6 + aRnd.y) + aRnd.z * 6.28) * 0.5 / uBox.x);
        q.z = fract(q.z + uT * uWind.y * sp / uBox.z + cos(uT * (0.5 + aRnd.z) + aRnd.w * 6.28) * 0.5 / uBox.z);
        vec4 mv = modelViewMatrix * vec4(uCentre + (q - 0.5) * uBox, 1.0);
        gl_Position = projectionMatrix * mv;
        float d = max(0.5, -mv.z);
        vNear = smoothstep(12.0, 3.0, d);
        gl_PointSize = min(220.0, uPx * 0.5 * uSize * (0.5 + aRnd.w) * (1.0 + vNear * 1.5) * projectionMatrix[1][1] / d);
        vK = (0.55 + 0.45 * aRnd.y) * (0.8 + 0.2 * sin(uT * 9.0 + aRnd.x * 40.0)) * smoothstep(0.0, 0.08, q.y) * smoothstep(1.0, 0.85, q.y);
      }`,
    fragmentShader: /* glsl */ `
      uniform vec3 uHot, uCool; varying float vK; varying float vNear;
      void main() {
        vec2 c = gl_PointCoord - 0.5;
        c.x *= 1.7;                              // taller than wide
        c.y += 0.12 * (1.0 - 4.0 * c.x * c.x);   // pointed top, round bottom: a teardrop
        float r = length(c) * 2.0;
        float a = smoothstep(1.0, mix(0.55, 0.25, vNear), r);
        gl_FragColor = vec4(mix(uCool, uHot, smoothstep(0.85, 0.2, r)) * a * vK, 1.0);
      }`,
  });
  const pts = new THREE.Points(geo, mat);
  pts.frustumCulled = false;
  return { object: pts, update: (f) => { mat.uniforms.uT.value = f / 30; } };
});

const FLAME_PALETTES: Record<string, { core: string; mid: string; tip: string; burst: string; light: string }> = {
  fire: { core: "#fefea2", mid: "#f08a3c", tip: "#c04848", burst: "#ffe9a0", light: "#ff9a3c" },
  red: { core: "#ffe6c8", mid: "#ff5a36", tip: "#b8201a", burst: "#ffc8a8", light: "#ff6a40" },
  blue: { core: "#e8f6ff", mid: "#3c9cff", tip: "#1c3ac8", burst: "#c8e6ff", light: "#5aa8ff" },
  gold: { core: "#fffbd8", mid: "#ffc42e", tip: "#e0820e", burst: "#fff0b0", light: "#ffc050" },
};

// ---------------------------------------------------------------- flame (braziers, torches, hand fire)
// A camera-facing teardrop of scrolling noise with a hot core, plus a small starburst and a modest halo and light.
const FLAME_FRAG = /* glsl */ `
  uniform float uT, uSeed; uniform vec3 uCore, uMid, uTip; varying vec2 vUv;
  float h(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
  float n(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
    return mix(mix(h(i), h(i + vec2(1, 0)), f.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), f.x), f.y); }
  void main() {
    vec2 u = vUv; float y = u.y;
    float x = (u.x - 0.5) * 2.0;
    float wob = (n(vec2(u.x * 3.0 + uSeed, y * 2.5 - uT * 3.7)) - 0.5) * 0.7 * y;
    float w = mix(0.85, 0.0, pow(y, 0.7)) * (0.9 + 0.2 * sin(uT * 23.5 + uSeed));
    float d = abs(x + wob) / max(w, 0.001);
    float body = smoothstep(1.0, 0.25, d) * smoothstep(0.0, 0.08, y);
    float fl = n(vec2(u.x * 5.0 + uSeed * 3.0, y * 4.0 - uT * 6.0));
    body *= 0.75 + 0.5 * fl;
    vec3 col = mix(uTip, uMid, smoothstep(0.95, 0.35, y + d * 0.3));
    col = mix(col, uCore, smoothstep(0.75, 0.1, d + y * 0.9));
    gl_FragColor = vec4(col * body, 1.0);
  }`;
const QUAD_VERT = /* glsl */ `varying vec2 vUv; void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`;
vfx.add("flame", (p, seed) => {
  const size = p.size ?? 1.2, gain = p.gain ?? 1.5;
  // colors: "red" | "blue" | "gold" (the lantern flames of the "lanterns" story); default = the reference's orange fire
  const pal = FLAME_PALETTES[p.colors as string] ?? FLAME_PALETTES.fire;
  const g = new THREE.Group();
  g.position.set(...((p.pos ?? [0, 0, 0]) as [number, number, number]));
  const mat = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, side: THREE.DoubleSide,
    uniforms: { uT: { value: 0 }, uSeed: { value: (seed % 97) * 0.37 }, uCore: { value: hdr(pal.core, gain / Math.sqrt(Math.max(1, size / 1.6))) }, uMid: { value: hdr(pal.mid, gain * 0.8) }, uTip: { value: hdr(pal.tip, gain * 0.5) } },
    vertexShader: QUAD_VERT, fragmentShader: FLAME_FRAG,
  });
  const quad = new THREE.Mesh(new THREE.PlaneGeometry(size, size * 1.7), mat);
  quad.position.y = size * 0.8;
  const big = Math.max(1, size / 1.6); // large flames: smaller, dimmer starburst and halo, so the flame shape survives the bloom
  const burst = new THREE.Sprite(additive(star(seed), hdr(pal.burst, (gain * 0.55) / big)));
  burst.scale.setScalar((size * 1.5) / Math.sqrt(big));
  burst.position.y = size * 0.45;
  const halo = new THREE.Sprite(additive(disc(), hdr(pal.light, (p.halo ?? 0.16) / big)));
  halo.scale.setScalar(size * 3);
  halo.position.y = size * 0.6;
  const light = new THREE.PointLight(pal.light, p.light ?? 9, p.reach ?? 14, 2);
  light.visible = light.intensity > 0;
  light.position.y = size * 0.8;
  g.add(quad, burst, halo, light);
  const base = light.intensity;
  return {
    object: g,
    update: (f, cam) => {
      mat.uniforms.uT.value = f / 30;
      quad.quaternion.copy(cam.quaternion);
      const k = 0.85 + 0.15 * Math.sin((f / 8) * Math.PI * 2 + seed) * Math.sin(f * 0.37 + seed * 1.7); // ~8-frame flicker
      light.intensity = base * k;
      burst.material.rotation = Math.floor(f / 2) * 1.3 + seed; // the rays re-arrange every other frame
      burst.scale.setScalar(((size * 1.5) / Math.sqrt(big)) * (0.85 + 0.3 * k));
    },
  };
});

// ---------------------------------------------------------------- flame jet (flamethrower from a hand)
// Measured: grows from 57 to 557 px in 15 frames, pale-yellow core, orange edge, red tip. A row of additive puffs
// along the direction, widening with distance and re-jittered every frame.
vfx.add("jet", (p, seed) => {
  const from: [number, number, number] = p.from ?? [0, 3, 0], dir = new THREE.Vector3(...((p.dir ?? [-1, 0, 0]) as [number, number, number])).normalize();
  const length = p.length ?? 10, start = p.start ?? 0, N = 26, g = new THREE.Group();
  const puffs = Array.from({ length: N }, (_, i) => { const s = new THREE.Sprite(additive(i % 3 ? disc() : star(i), new THREE.Color())); g.add(s); return s; });
  const core = new THREE.Color("#fffbd0"), mid = new THREE.Color("#f6a040"), tip = new THREE.Color("#c04848"), c = new THREE.Color();
  const light = new THREE.PointLight("#ffb347", 0, 26, 2);
  g.add(light);
  return {
    object: g,
    update: (f) => {
      const grow = Math.min(1, Math.max(0, (f - start) / 15)), reach = length * (0.1 + 0.9 * grow), k = Math.floor(f);
      light.intensity = f >= start ? 30 * grow : 0;
      light.position.set(from[0] + dir.x * reach * 0.4, from[1] + 1, from[2] + dir.z * reach * 0.4);
      puffs.forEach((s, i) => {
        const u = (i + hash01(i + k * 31, seed)) / N;
        s.visible = f >= start;
        const w = 0.9 + u * 3.6;
        s.position.set(from[0] + dir.x * reach * u, from[1] + dir.y * reach * u + (hash01(i * 3 + k * 17, seed) - 0.5) * w * 0.7, from[2] + dir.z * reach * u + (hash01(i * 5 + k * 13, seed) - 0.5) * w * 0.7);
        s.scale.setScalar(w * (0.8 + 0.5 * hash01(i + k * 7, seed)));
        if (u < 0.45) c.copy(core).lerp(mid, u / 0.45); else c.copy(mid).lerp(tip, (u - 0.45) / 0.55);
        s.material.color.copy(c).multiplyScalar(1.25 * (1 - u * 0.6));
        s.material.rotation = hash01(i + k, seed) * 6.28;
      });
    },
  };
});

// ---------------------------------------------------------------- fireballs with trails
// Each ball flies a straight line on a seeded launch schedule; its trail is the same path sampled at earlier frames.
// Measured look: saturated pale-yellow core, spiky rays, orange halo to about twice the core, grainy orange trail.
vfx.add("fireballs", (p, seed) => {
  const count = p.count ?? 6, from: [number, number, number] = p.from ?? [60, 26, -40], vel: [number, number, number] = p.velocity ?? [-1.6, -0.12, 0.25];
  const every = p.every ?? 14, spread: [number, number, number] = p.spread ?? [10, 10, 30], size = p.size ?? 3.2, life = p.life ?? 90, TRAIL = 22;
  const g = new THREE.Group();
  const balls = Array.from({ length: count }, (_, i) => {
    const core = new THREE.Sprite(additive(disc(), hdr("#ffe89a", 1.5)));
    core.scale.setScalar(size * 1.15);
    const rays = new THREE.Sprite(additive(star(i), hdr("#ffd27a", 1.1)));
    const halo = new THREE.Sprite(additive(disc(), hdr("#f7882c", 0.55)));
    halo.scale.setScalar(size * 3.4);
    const trail = Array.from({ length: TRAIL }, () => {
      const s = new THREE.Sprite(additive(disc(), new THREE.Color()));
      g.add(s);
      return s;
    });
    const light = new THREE.PointLight("#ffb347", 25, 34, 2);
    g.add(halo, rays, core, light);
    return { core, rays, halo, trail, light, i };
  });
  const hot = new THREE.Color("#ffd27a"), mid = new THREE.Color("#e0723b"), end = new THREE.Color("#3a1a12");
  const posAt = (i: number, f: number, out: THREE.Vector3) => {
    // launch k of ball i happens at frame k * every * count + i * every (+ jitter); position restarts at each launch
    const cycle = every * count, t0 = i * every + hash01(i, seed) * every * 0.6;
    const k = Math.floor((f - t0) / cycle), age = f - t0 - k * cycle;
    const j = (a: number) => (hash01(i * 31 + k * 7 + a, seed) - 0.5) * 2;
    out.set(from[0] + j(1) * spread[0] + vel[0] * age, from[1] + j(2) * spread[1] + vel[1] * age, from[2] + j(3) * spread[2] + vel[2] * age);
    return age;
  };
  const v = new THREE.Vector3(), c = new THREE.Color();
  return {
    object: g,
    update: (f) => {
      for (const b of balls) {
        const age = posAt(b.i, f, v);
        const alive = age >= 0 && age < life;
        b.core.visible = b.rays.visible = b.halo.visible = alive;
        b.light.intensity = alive ? 25 : 0;
        for (const o of [b.core, b.rays, b.halo, b.light]) o.position.copy(v);
        const fl = 0.85 + 0.3 * hash01(Math.floor(f) + b.i * 13, seed);
        b.rays.scale.setScalar(size * 2.3 * fl);
        b.rays.material.rotation = Math.floor(f / 2) * 0.9 + b.i;
        b.trail.forEach((s, n) => {
          const u = (n + 1) / TRAIL, back = (n + 1) * 1.4, a2 = posAt(b.i, f - back, v);
          s.visible = alive && a2 >= 0;
          s.position.copy(v);
          // grainy: each puff is offset and sized by a hash, and drifts up as it ages
          s.position.y += u * u * 1.5 + (hash01(n * 7 + b.i * 50, seed) - 0.5) * size * 0.5 * (0.3 + u);
          s.position.z += (hash01(n * 11 + b.i * 50, seed) - 0.5) * size * 0.4;
          s.scale.setScalar(size * (0.45 + u * 0.9) * (0.7 + 0.6 * hash01(n + b.i * 91, seed)));
          if (u < 0.35) c.copy(hot).lerp(mid, u / 0.35); else c.copy(mid).lerp(end, (u - 0.35) / 0.65);
          s.material.color.copy(c).multiplyScalar(0.5 * (1 - u));
        });
      }
    },
  };
});

// ---------------------------------------------------------------- rain
// Dense long streaks in a box in front of the camera, re-randomised every whole frame (the reference streaks have no
// frame-to-frame correspondence). Thin camera-facing quads, so they keep their width under supersampling.
vfx.add("rain", (p, seed) => {
  const n = p.count ?? 3200, box: [number, number, number] = p.box ?? [44, 30, 34], centre: [number, number, number] = p.centre ?? [0, 13, -2], len = p.length ?? 5.5, w = p.width ?? 0.03;
  const pos = new Float32Array(n * 12), alpha = new Float32Array(n * 4), idx = new Uint32Array(n * 6), geo = new THREE.BufferGeometry();
  for (let i = 0; i < n; i++) idx.set([i * 4, i * 4 + 1, i * 4 + 2, i * 4 + 2, i * 4 + 1, i * 4 + 3], i * 6);
  geo.setAttribute("position", new THREE.BufferAttribute(pos, 3));
  geo.setAttribute("aA", new THREE.BufferAttribute(alpha, 1));
  geo.setIndex(new THREE.BufferAttribute(idx, 1));
  const mat = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, fog: false, side: THREE.DoubleSide,
    uniforms: { uColor: { value: new THREE.Color(p.color ?? "#f2f6fb") }, uOpacity: { value: p.opacity ?? 0.6 } },
    vertexShader: /* glsl */ `attribute float aA; varying float vA; void main() { vA = aA; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
    fragmentShader: /* glsl */ `uniform vec3 uColor; uniform float uOpacity; varying float vA; void main() { gl_FragColor = vec4(uColor, uOpacity * vA); }`,
  });
  const mesh = new THREE.Mesh(geo, mat);
  mesh.frustumCulled = false;
  let last = NaN;
  const right = new THREE.Vector3();
  return {
    object: mesh,
    update: (f, cam) => {
      const k = Math.ceil(f);
      if (k === last) return;
      last = k;
      right.setFromMatrixColumn(cam.matrixWorld, 0);
      for (let i = 0; i < n; i++) {
        const h = (a: number) => hash01(i * 4 + a + k * 7919, seed);
        const x = centre[0] + (h(0) - 0.5) * box[0], y = centre[1] + (h(1) - 0.5) * box[1], z = centre[2] + (h(2) - 0.5) * box[2];
        const l = len * (0.5 + h(3)), lean = (hash01(i, seed) - 0.5) * 0.12 * l, ww = w * (0.6 + hash01(i + 5, seed) * 0.9);
        const rx = right.x * ww, rz = right.z * ww;
        pos.set([x - rx, y, z - rz, x + rx, y, z + rz, x + lean - rx, y - l, z - rz, x + lean + rx, y - l, z + rz], i * 12);
        const a = 0.35 + 0.65 * hash01(i + 9, seed);
        alpha.set([a * 0.2, a * 0.2, a, a], i * 4); // fades toward its tail (the top)
      }
      geo.attributes.position.needsUpdate = true;
      geo.attributes.aA.needsUpdate = true;
    },
  };
});

// ---------------------------------------------------------------- steam / smoke puffs
vfx.add("steam", (p, seed) => {
  const n = p.count ?? 12, at: [number, number, number] = p.pos ?? [0, 0, 0], spread = p.spread ?? 4, rise = p.rise ?? 6, size = p.size ?? 6, period = p.period ?? 120;
  const g = new THREE.Group(), r = rng(seed);
  const puffs = Array.from({ length: n }, () => {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: disc(), color: p.color ?? "#e6e2de", transparent: true, depthWrite: false, opacity: 0 }));
    g.add(s);
    return { s, x: (r() - 0.5) * spread, z: (r() - 0.5) * spread, ph: r(), k: 0.7 + r() * 0.6 };
  });
  return {
    object: g,
    update: (f) => {
      for (const q of puffs) {
        const u = (((f / period) * q.k + q.ph) % 1 + 1) % 1;
        q.s.position.set(at[0] + q.x * (1 + u), at[1] + u * rise, at[2] + q.z * (1 + u));
        q.s.scale.setScalar(size * (0.5 + u));
        q.s.material.opacity = (p.opacity ?? 0.3) * Math.sin(Math.PI * u);
      }
    },
  };
});

// ---------------------------------------------------------------- water surface
// Stylised near-opaque water. The reference shows a bright lattice of ripple lines drifting over a flat colour
// (milky turquoise by day, dark green at night), with foam patches. The lattice is the edge pattern of two moving
// cell-noise layers.
vfx.add("water", (p) => {
  const size: [number, number] = p.size ?? [40, 400];
  const mat = new THREE.ShaderMaterial({
    fog: true,
    uniforms: THREE.UniformsUtils.merge([THREE.UniformsLib.fog, {
      uT: { value: 0 }, uDeep: { value: new THREE.Color(p.deep ?? "#58bcc6") }, uLight: { value: new THREE.Color(p.light ?? "#8fd6da") },
      uLine: { value: new THREE.Color(p.line ?? "#eafcff") }, uLineAmt: { value: p.lineAmount ?? 0.75 },
      uFoam: { value: new THREE.Color(p.foam ?? "#f2fbfc") }, uFoamAmt: { value: p.foamAmount ?? 0.12 },
      uGlint: { value: hdr(p.glint ?? "#ffffff", p.glintGain ?? 0) }, uScale: { value: p.scale ?? 0.42 }, uFlow: { value: p.flow ?? 0.5 },
    }]),
    vertexShader: /* glsl */ `
      #include <fog_pars_vertex>
      varying vec3 vW;
      void main() { vec4 w = modelMatrix * vec4(position, 1.0); vW = w.xyz; vec4 mvPosition = viewMatrix * w; gl_Position = projectionMatrix * mvPosition;
        #include <fog_vertex>
      }`,
    fragmentShader: /* glsl */ `
      #include <fog_pars_fragment>
      uniform float uT, uScale, uFlow, uLineAmt, uFoamAmt; uniform vec3 uDeep, uLight, uLine, uFoam, uGlint; varying vec3 vW;
      vec2 h2(vec2 p) { return fract(sin(vec2(dot(p, vec2(127.1, 311.7)), dot(p, vec2(269.5, 183.3)))) * 43758.5453); }
      float h(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
      float n(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
        return mix(mix(h(i), h(i + vec2(1, 0)), f.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), f.x), f.y); }
      // distance to the nearest cell edge: thin where two cells meet
      float cells(vec2 p, float t) {
        vec2 i = floor(p), f = fract(p); float d1 = 8.0, d2 = 8.0;
        for (int y = -1; y <= 1; y++) for (int x = -1; x <= 1; x++) {
          vec2 g = vec2(float(x), float(y)), o = h2(i + g);
          o = 0.5 + 0.42 * sin(t + 6.2831 * o);
          float d = length(g + o - f);
          if (d < d1) { d2 = d1; d1 = d; } else if (d < d2) d2 = d;
        }
        return d2 - d1;
      }
      void main() {
        vec2 q = vW.xz * uScale;
        // warp the lattice so the cells read as wavy ripples, not straight-edged polygons
        q += 0.35 * vec2(n(q * 1.7 + vec2(uT * 0.4, 0.0)), n(q * 1.7 + vec2(5.2, uT * 0.5))) ;
        float t = uT * 1.6;
        float e1 = cells(q * vec2(1.0, 0.7) + vec2(0.0, uT * uFlow), t);
        float e2 = cells(q * vec2(1.7, 1.2) + vec2(3.1, -uT * uFlow * 0.7), t * 1.3 + 2.0);
        float lines = smoothstep(0.09, 0.0, e1) * 0.8 + smoothstep(0.07, 0.0, e2) * 0.45;
        float tone = n(q * 0.6 + vec2(uT * 0.1, uT * uFlow * 0.4));
        vec3 col = mix(uDeep, uLight, tone);
        col = mix(col, uLine, clamp(lines, 0.0, 1.0) * uLineAmt);
        float foam = smoothstep(1.0 - uFoamAmt, 1.0, n(q * 1.3 + vec2(-uT * 0.15, uT * uFlow)) * 0.6 + lines * 0.5);
        col = mix(col, uFoam, foam);
        float g = smoothstep(0.985, 1.0, n(q * 7.0 + vec2(uT * 1.3, -uT * 2.1))) * lines;
        gl_FragColor = vec4(col + uGlint * g, 1.0);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
        #include <fog_fragment>
      }`,
  });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(size[0], size[1]), mat);
  m.rotation.x = -Math.PI / 2;
  m.position.set(...((p.pos ?? [0, 0, 0]) as [number, number, number]));
  return { object: m, update: (f) => { mat.uniforms.uT.value = f / 30; } };
});

// ---------------------------------------------------------------- cloud (a personal rain cloud)
// A matte lump of merged blobs that hangs over a spot, pops in, rains under itself and can pour itself out and vanish.
// size = width in studs (3.2 = pillow, 26 = barn). dark 0..1 goes from white to storm grey.
// appear: frame it pops in (default: already there). pour: frame the heavy rain starts. vanish: frame it starts to shrink away.
vfx.add("cloud", (p, seed) => {
  const at: [number, number, number] = p.pos ?? [0, 8, 0], size = p.size ?? 3.2, dark = p.dark ?? 0.25;
  const appear = p.appear ?? -1000, pour = p.pour ?? Infinity, vanish = p.vanish ?? Infinity, rainAmt = p.rain ?? 0.5;
  const g = new THREE.Group(), body = new THREE.Group(), r = rng(seed + 5);
  const top = new THREE.Color("#f4f6fa").lerp(new THREE.Color("#5b606c"), dark), under = new THREE.Color("#c9d0dc").lerp(new THREE.Color("#2c2f38"), dark);
  const glow = p.glow ?? 0; // a little self-light so the cloud still reads at night
  const mat = new THREE.MeshStandardMaterial({ color: top, roughness: 1, metalness: 0, emissive: top, emissiveIntensity: glow });
  const matUnder = new THREE.MeshStandardMaterial({ color: under, roughness: 1, emissive: under, emissiveIntensity: glow });
  const blobs = Math.round(7 + Math.min(14, size * 0.6)), depth = p.depth ?? size * 0.55, h = p.height ?? size * 0.34;
  for (let i = 0; i < blobs; i++) {
    const u = blobs === 1 ? 0.5 : i / (blobs - 1), edge = 1 - Math.abs(u - 0.5) * 1.3;
    const rad = h * (0.55 + 0.6 * edge) * (0.8 + 0.4 * r());
    const m = new THREE.Mesh(new THREE.IcosahedronGeometry(rad, 2), mat);
    m.position.set((u - 0.5) * size * 0.8 + (r() - 0.5) * size * 0.08, rad * 0.35 + (r() - 0.5) * h * 0.2, (r() - 0.5) * depth * 0.75);
    m.scale.set(1.25, 0.85, 1.1);
    m.castShadow = true;
    body.add(m);
  }
  const base = new THREE.Mesh(new THREE.SphereGeometry(0.5, 20, 12), matUnder); // flat dark belly
  base.scale.set(size * 0.92, h * 0.5, depth * 0.95);
  base.position.y = -h * 0.12;
  base.castShadow = true;
  body.add(base);
  g.add(body);
  g.position.set(...at);
  const fall = at[1] - h * 0.2, k = size / 3.2;
  const mk = (count: number, len: number, op: number, s: number) => {
    const v = vfx.get("rain")({ count, box: [size * 0.8, fall, depth * 0.8], centre: [at[0], fall / 2, at[2]], length: len, width: 0.02 + 0.002 * Math.min(6, k), opacity: op, color: p.rainColor ?? "#dfeaf6" }, s);
    return v;
  };
  const drizzle = rainAmt > 0 ? mk(Math.round(Math.min(420, 22 * rainAmt * k * k) + 6), Math.min(2.6, 0.7 + 0.22 * k), 0.6, seed + 1) : null;
  const heavy = Number.isFinite(pour) ? mk(Math.round(Math.min(1500, 160 * k * k)), Math.min(5, 1.6 + 0.5 * k), 0.55, seed + 2) : null;
  const holder = new THREE.Group();
  holder.add(g);
  if (drizzle) holder.add(drizzle.object);
  if (heavy) holder.add(heavy.object);
  return {
    object: holder,
    update: (f, cam) => {
      const a = Math.min(1, Math.max(0, (f - appear) / 5)), pop = a <= 0 ? 0 : 1 + 0.35 * Math.sin(a * Math.PI) * (1 - a) + (a - 1) * (a - 1) * -1 + 0; // overshoot then settle
      const v = Number.isFinite(vanish) ? Math.min(1, Math.max(0, (f - vanish) / 14)) : 0;
      const s = Math.max(0, (a <= 0 ? 0 : Math.min(1.12, a * 1.25) - Math.max(0, a - 0.8) * 0.6) * (1 - v));
      void pop;
      body.scale.setScalar(Math.max(0.0001, s));
      body.visible = s > 0.001;
      body.position.y = Math.sin(f * 0.07 + seed) * 0.06 * Math.sqrt(size);
      if (drizzle) { drizzle.object.visible = a >= 1 && f < pour && v <= 0; if (drizzle.object.visible) drizzle.update(f, cam); }
      if (heavy) { heavy.object.visible = f >= pour && v < 0.9; if (heavy.object.visible) heavy.update(f, cam); }
    },
  };
});

// ---------------------------------------------------------------- zone (battle-royale storm wall, after the user's reference)
// Kept plain on purpose (the user: "just a zone around it"): a see-through violet cylinder, a lid over everything outside it
// (so a top-down shot shows the safe circle cut out of the storm) and a thin white ring on the ground for the next circle.
// centre [x, z], radius, height, next (white ring radius, 0 = none), shrinkTo (radius) between shrinkFrom and shrinkUntil (local frames), opacity, color.
vfx.add("zone", (p) => {
  const [cx, cz] = p.centre ?? [0, 0], R = p.radius ?? 40, H = p.height ?? 60;
  const mat = new THREE.MeshBasicMaterial({ color: p.color ?? "#5a3cf0", transparent: true, opacity: p.opacity ?? 0.45, depthWrite: false, side: THREE.DoubleSide, fog: false });
  const g = new THREE.Group(), storm = new THREE.Group();
  const wall = new THREE.Mesh(new THREE.CylinderGeometry(R, R, H, 160, 1, true), mat);
  wall.position.y = H / 2;
  const lid = new THREE.Mesh(new THREE.RingGeometry(R, R * 40, 160, 1), mat);
  lid.rotation.x = -Math.PI / 2; lid.position.y = H;
  storm.add(wall, lid);
  g.add(storm);
  if (p.next) {
    const ring = new THREE.Mesh(new THREE.RingGeometry(p.next - 0.18, p.next + 0.18, 192), new THREE.MeshBasicMaterial({ color: "#ffffff", transparent: true, opacity: 0.9, fog: false }));
    ring.rotation.x = -Math.PI / 2; ring.position.y = 0.06;
    g.add(ring);
  }
  g.position.set(cx, 0, cz);
  const r1 = p.shrinkTo ?? R, f0 = p.shrinkFrom ?? 0, f1 = p.shrinkUntil ?? f0 + 1;
  return {
    object: g,
    update: (f) => {
      const t = Math.min(1, Math.max(0, (f - f0) / Math.max(1, f1 - f0))), k = (R + (r1 - R) * t * t * (3 - 2 * t)) / R;
      storm.scale.set(k, 1, k);
    },
  };
});

// ---------------------------------------------------------------- mirrors (see mirror.ts)
vfx.add("mirrors", (p) => buildMirrors(p));

// ---------------------------------------------------------------- props (simple matte primitives)
// items: [{ shape: "box" | "cyl", pos: [x, y, z] (centre), size: [w, h, d] or [radius, height], color, rotY, rotZ, glow,
//   appear (local frame it pops in, overshooting: builds), vanish (local frame it shrinks away in 3 frames: a bite), scaleX (number or keys [{f, v}]: a health bar draining towards its left end; unrotated items only) }]
vfx.add("props", (p) => {
  const g = new THREE.Group(), live: { m: THREE.Mesh; it: any; x: number; w: number }[] = [];
  for (const it of (p.items ?? []) as any[]) {
    const s = it.size ?? [1, 1, 1];
    const geo = it.shape === "cyl" ? new THREE.CylinderGeometry(s[0], s[2] ?? s[0], s[1], 20) : new THREE.BoxGeometry(s[0], s[1], s[2]);
    const mat = new THREE.MeshStandardMaterial({ color: it.color ?? "#8a7a6a", roughness: 0.9, emissive: it.glow ? new THREE.Color(it.color ?? "#ffffff") : new THREE.Color(0), emissiveIntensity: it.glow ?? 0 });
    const m = new THREE.Mesh(geo, mat);
    m.position.set(...((it.pos ?? [0, 0, 0]) as [number, number, number]));
    m.rotation.set(THREE.MathUtils.degToRad(it.rotX ?? 0), THREE.MathUtils.degToRad(it.rotY ?? 0), THREE.MathUtils.degToRad(it.rotZ ?? 0));
    m.castShadow = m.receiveShadow = true;
    g.add(m);
    if (it.appear !== undefined || it.scaleX !== undefined || it.vanish !== undefined) live.push({ m, it, x: m.position.x, w: s[0] });
  }
  return {
    object: g,
    update: (f) => {
      for (const { m, it, x, w } of live) {
        const a = it.appear === undefined ? 1 : Math.min(1, Math.max(0, (f - it.appear) / 4));
        const v = it.vanish === undefined ? 0 : Math.min(1, Math.max(0, (f - it.vanish) / 3)); // vanish: a bite, gone in 3 frames
        const pop = (a <= 0 ? 0 : a < 1 ? a * 1.15 : 1) * (1 - v); // grows 0 -> 1.15 over 4 frames, then snaps to 1
        const sx = keyNum(it.scaleX, f, 1);
        m.visible = pop > 0 && sx > 0.001;
        m.scale.set(Math.max(1e-4, pop * sx), Math.max(1e-4, pop), Math.max(1e-4, pop));
        m.position.x = x - (w * (1 - sx)) / 2; // drains from the right end towards the left
      }
    },
  };
});

// ---------------------------------------------------------------- keyed numbers and points
// A parameter may be a constant or keys [{ f, v }] (linear in between, held outside the keys).
type Keyed<T> = T | { f: number; v: T }[];
const keyNum = (k: Keyed<number> | undefined, f: number, dflt: number): number => {
  if (k === undefined) return dflt;
  if (typeof k === "number") return k;
  if (!k.length) return dflt;
  if (f <= k[0].f) return k[0].v;
  for (let i = 1; i < k.length; i++) if (f <= k[i].f) { const a = k[i - 1], b = k[i], u = b.f === a.f ? 1 : (f - a.f) / (b.f - a.f); return a.v + (b.v - a.v) * u; }
  return k[k.length - 1].v;
};
const keyVec = (k: Keyed<[number, number, number]> | undefined, f: number, dflt: [number, number, number], out: THREE.Vector3) => {
  if (k === undefined) return out.set(...dflt);
  if (!Array.isArray(k[0])) { const arr = k as { f: number; v: [number, number, number] }[]; if (typeof (arr[0] as any)?.f === "number") {
    if (f <= arr[0].f) return out.set(...arr[0].v);
    for (let i = 1; i < arr.length; i++) if (f <= arr[i].f) { const a = arr[i - 1], b = arr[i], u = b.f === a.f ? 1 : (f - a.f) / (b.f - a.f); return out.set(a.v[0] + (b.v[0] - a.v[0]) * u, a.v[1] + (b.v[1] - a.v[1]) * u, a.v[2] + (b.v[2] - a.v[2]) * u); }
    return out.set(...arr[arr.length - 1].v);
  } }
  return out.set(...(k as [number, number, number]));
};

// ---------------------------------------------------------------- smoke (the grey "sleepy" lantern smoke)
// Thick, soft, slow grey billows. Puffs are born on a fixed schedule (one every `every` frames), so what is on screen
// depends only on the frame. Each puff drifts with the wind, rises a little, curls and swells, then fades.
// pos: the vent (or the start of a ground roll). amount: 0..1 or keys [{ f, v }]: 0.3 = the thin trail that follows
// Chimney around, 1 = "opened all the way". ground: true makes the smoke roll low along the cobbles (the finale).
// The reel can move the vent with the carrier: it calls `setOrigin(fn)` with the vent's position at a given frame.
let PUFF: THREE.Texture | null = null;
const puffTexture = () => {
  if (PUFF) return PUFF;
  const S = 256, c = document.createElement("canvas");
  c.width = c.height = S;
  const g = c.getContext("2d")!, r = rng(77);
  // a cluster of soft round lobes, lit from above: the top of each lobe is paler than its underside
  for (let i = 0; i < 9; i++) {
    const a = r() * Math.PI * 2, d = r() * S * 0.17, x = S / 2 + Math.cos(a) * d, y = S / 2 + Math.sin(a) * d * 0.8, rad = S * (0.16 + r() * 0.12);
    const grd = g.createRadialGradient(x, y - rad * 0.35, rad * 0.1, x, y, rad);
    grd.addColorStop(0, "rgba(255,255,255,0.95)"); grd.addColorStop(0.55, "rgba(205,205,210,0.75)"); grd.addColorStop(1, "rgba(160,160,168,0)");
    g.fillStyle = grd; g.beginPath(); g.arc(x, y, rad, 0, Math.PI * 2); g.fill();
  }
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return (PUFF = t);
};
vfx.add("smoke", (p, seed) => {
  const at: [number, number, number] = p.pos ?? [0, 1.2, 0], every = p.every ?? 3, life = p.life ?? 100, ground = !!p.ground;
  const wind: [number, number] = p.wind ?? (ground ? [0, 3.5] : [0.3, 0]);     // studs per second along x, z
  const rise = p.rise ?? (ground ? 0.25 : 1.3), size = p.size ?? (ground ? 6 : 2.0), spread = p.spread ?? (ground ? 14 : 0.4);
  const color = new THREE.Color(p.color ?? "#a2a2a9"), opacity = p.opacity ?? 0.85;
  const N = Math.ceil(life / every) + 1, g = new THREE.Group();
  let origin = (_f: number, out: THREE.Vector3) => out.set(...at);
  const puffs = Array.from({ length: N }, () => {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: puffTexture(), color, transparent: true, depthWrite: false, opacity: 0, fog: true }));
    g.add(s);
    return s;
  });
  const o = new THREE.Vector3();
  const update = (f: number) => {
    const kLast = Math.floor(f / every);
    puffs.forEach((s, j) => {
      // slot j shows the newest puff k with k = j (mod N)
      const k = kLast - (((kLast - j) % N) + N) % N, b = k * every, age = f - b, u = age / life;
      const amt = keyNum(p.amount, b, 0.5), h = (a: number) => hash01(k * 13 + a, seed);
      if (u < 0 || u >= 1 || amt <= 0.01 || h(0) > 0.45 + amt * 0.8) { s.visible = false; return; }
      s.visible = true;
      origin(b, o);
      const t = age / 30, big = 0.55 + amt * 0.9;
      const curl = 0.5 + 0.6 * amt;
      o.x += wind[0] * t + (h(1) - 0.5) * spread * (ground ? 1 : 1 + u) + Math.sin(t * 1.3 + h(4) * 6.3) * curl * u;
      o.z += wind[1] * t + (h(2) - 0.5) * spread * (ground ? 0.5 : 1 + u) + Math.cos(t * 1.1 + h(5) * 6.3) * curl * u;
      o.y += rise * t * (1 - 0.35 * u) + (ground ? size * 0.22 * (0.6 + h(3)) : 0);
      s.position.copy(o);
      s.scale.setScalar(size * big * (0.6 + 1.2 * Math.sqrt(u)) * (0.8 + 0.4 * h(6)));
      s.material.rotation = h(7) * 6.28 + t * (h(8) - 0.5) * 0.4;
      s.material.opacity = opacity * Math.min(1, age / 6) * (1 - u) ** 1.2 * (0.75 + 0.25 * amt);
    });
  };
  return { object: g, update, setOrigin: (fn: (f: number, out: THREE.Vector3) => THREE.Vector3) => { origin = fn; } } as Vfx & { setOrigin: (fn: (f: number, out: THREE.Vector3) => THREE.Vector3) => void };
});

// ---------------------------------------------------------------- bees (the swarm from the gate tower)
// Hundreds to thousands of small blocky bees (striped body, black head, flapping wings), all a function of the frame.
//   centre: [x, y, z] or keys [{ f, v: [x, y, z] }]   where the swarm is (move it onto a victim to make it attack)
//   radius: [rx, ry, rz]                              size of the cloud; tighter = angrier, denser
//   buzz:   number or keys                            speed of the jitter and orbit (1 calm, 2.5 furious)
//   from, emitAt, emitFrames                          bees pour out of a point (the cracked roof) one after another
//   sleepAt, sleepFrom: [x, z], sleepSpeed            from sleepAt, bees slow down and drop asleep onto the cobbles,
//                                                     in a wave spreading from sleepFrom at sleepSpeed studs/frame
//   sleepRadius                                       only bees within this distance of sleepFrom fall asleep
//   asleep: true                                      all bees already lie asleep on the ground (inside radius)
// Far bees are drawn at least ~3 px big, so the swarm still reads as a dark cloud in a wide shot.
vfx.add("bees", (p, seed) => {
  const n = Math.min(4000, p.count ?? 900), size = p.size ?? 0.28, groundY = p.groundY ?? 0;
  const rad: [number, number, number] = typeof p.radius === "number" ? [p.radius, p.radius * 0.55, p.radius] : p.radius ?? [7, 4, 7];
  const emitAt = p.emitAt ?? -1e6, emitFrames = p.emitFrames ?? 45, from: [number, number, number] | null = p.from ?? null;
  const sleepAt = p.asleep ? -1e6 : p.sleepAt ?? Infinity, sleepFrom: [number, number] = p.sleepFrom ?? [0, 0], sleepSpeed = p.sleepSpeed ?? 0, sleepR = p.sleepRadius ?? Infinity;
  const r = rng(seed);
  const bees = Array.from({ length: n }, (_, i) => {
    // a point in the ellipsoid, denser towards the middle
    let x = 0, y = 0, z = 0;
    do { x = r() * 2 - 1; y = r() * 2 - 1; z = r() * 2 - 1; } while (x * x + y * y + z * z > 1);
    const k = 0.35 + 0.65 * Math.cbrt(r());
    return {
      off: [x * k, y * k, z * k], w: (0.025 + r() * 0.05) * (r() < 0.5 ? -1 : 1), ph: r() * 6.283, bob: r() * 6.283, jit: r() * 100,
      born: emitAt + (i / n) * emitFrames + r() * 6, gj: [(r() - 0.5) * 1.6, (r() - 0.5) * 1.6], lie: r() * 6.283, flap: r() * 6.283,
    };
  });
  // body: striped yellow box with a black head, built from boxes with vertex colours; wings separate (they flap)
  const part = (w: number, h: number, d: number, z: number, col: string, y = 0) => {
    const b = new THREE.BoxGeometry(w, h, d).translate(0, y, z), c = new THREE.Color(col), arr = new Float32Array(b.attributes.position.count * 3);
    for (let i = 0; i < arr.length; i += 3) arr.set([c.r, c.g, c.b], i);
    b.setAttribute("color", new THREE.BufferAttribute(arr, 3));
    return b;
  };
  const parts = [part(0.62, 0.56, 0.3, -0.33, "#f2b51c"), part(0.64, 0.58, 0.14, -0.12, "#1c1612"), part(0.62, 0.56, 0.2, 0.05, "#f6c22a"),
                 part(0.64, 0.58, 0.12, 0.2, "#1c1612"), part(0.46, 0.44, 0.24, 0.38, "#241c16"), part(0.1, 0.1, 0.12, -0.52, "#1c1612")];
  const merged = new THREE.BufferGeometry();
  { let count = 0; for (const q of parts) count += q.attributes.position.count;
    const pos = new Float32Array(count * 3), nor = new Float32Array(count * 3), col = new Float32Array(count * 3), idx: number[] = [];
    let o = 0;
    for (const q of parts) { pos.set(q.attributes.position.array as Float32Array, o * 3); nor.set(q.attributes.normal.array as Float32Array, o * 3); col.set(q.attributes.color.array as Float32Array, o * 3);
      for (const v of q.index!.array) idx.push(v + o); o += q.attributes.position.count; }
    merged.setAttribute("position", new THREE.BufferAttribute(pos, 3)); merged.setAttribute("normal", new THREE.BufferAttribute(nor, 3));
    merged.setAttribute("color", new THREE.BufferAttribute(col, 3)); merged.setIndex(idx); }
  const body = new THREE.InstancedMesh(merged, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6 }), n);
  const wingGeo = new THREE.PlaneGeometry(0.5, 0.36).rotateX(-Math.PI / 2).translate(0.27, 0.3, -0.05);
  const wings = new THREE.InstancedMesh(wingGeo, new THREE.MeshBasicMaterial({ color: "#eef6ff", transparent: true, opacity: 0.7, side: THREE.DoubleSide, depthWrite: false }), n * 2);
  body.castShadow = true; body.frustumCulled = wings.frustumCulled = false;
  const g = new THREE.Group();
  g.add(body, wings);
  const C = new THREE.Vector3(), P = new THREE.Vector3(), Q = new THREE.Vector3(), F = new THREE.Vector3(), cam = new THREE.Vector3();
  const M = new THREE.Matrix4(), W = new THREE.Matrix4(), S = new THREE.Matrix4(), look = new THREE.Matrix4(), up = new THREE.Vector3(0, 1, 0), q = new THREE.Quaternion();
  const SLOW = 45; // frames over which a bee slows down before it drops
  // flying position of bee b at (warped) time t
  const fly = (b: (typeof bees)[number], t: number, out: THREE.Vector3) => {
    keyVec(p.centre, t, [0, 10, 0], C);
    const bz = keyNum(p.buzz, t, 1), a = b.ph + b.w * t * bz, ca = Math.cos(a), sa = Math.sin(a);
    const ox = b.off[0] * ca - b.off[2] * sa, oz = b.off[0] * sa + b.off[2] * ca;
    const breathe = 1 + 0.08 * Math.sin(t * 0.05 + b.bob);
    const j = 0.18 * bz;
    return out.set(C.x + ox * rad[0] * breathe + Math.sin(t * 0.9 * bz + b.jit) * j * 2,
                   C.y + b.off[1] * rad[1] * breathe + Math.sin(t * 0.13 * bz + b.bob) * 0.6 + Math.sin(t * 1.3 * bz + b.jit * 2) * j,
                   C.z + oz * rad[2] * breathe + Math.cos(t * 1.1 * bz + b.jit * 3) * j * 2);
  };
  // the time a bee falls asleep (Infinity = never)
  const sleepTime = (b: (typeof bees)[number]) => {
    if (!Number.isFinite(sleepAt)) return Infinity;
    if (sleepAt < -1e5) return -1e6;
    fly(b, sleepAt, P);
    const d = Math.hypot(P.x - sleepFrom[0], P.z - sleepFrom[1]);
    if (d > sleepR) return Infinity;
    return sleepAt + (sleepSpeed > 0 ? d / sleepSpeed : 0);
  };
  const ts = bees.map(sleepTime);
  const pos = (i: number, f: number, out: THREE.Vector3) => {
    const b = bees[i], s = ts[i];
    // slow down over SLOW frames before sleeping: warp time so speed falls from 1 to 0.25
    let t = f;
    if (f > s - SLOW) { const x = Math.min(SLOW, f - (s - SLOW)); t = s - SLOW + x - (0.375 * x * x) / SLOW; }
    fly(b, t, out);
    const age = f - b.born;
    if (from && age < 30) { // pouring out: an arc from the opening to the bee's place in the cloud
      const u = Math.max(0, age) / 30, e = u * u * (3 - 2 * u);
      out.set(from[0] + b.gj[0] * 0.5 + (out.x - from[0]) * e, from[1] + (out.y - from[1]) * e + Math.sin(Math.PI * u) * 3, from[2] + b.gj[1] * 0.5 + (out.z - from[2]) * e);
    }
    return out;
  };
  const scaleFor = (o: THREE.Vector3, camera: THREE.PerspectiveCamera) => {
    const d = o.distanceTo(cam), px = (2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) / 960) * 3; // ~3 px at 960 px frame height
    return Math.max(size, d * px);
  };
  return {
    object: g,
    update: (f, camera) => {
      camera.getWorldPosition(cam);
      for (let i = 0; i < n; i++) {
        const b = bees[i], s = ts[i];
        if (f < b.born && from) { M.makeScale(0, 0, 0); body.setMatrixAt(i, M); wings.setMatrixAt(2 * i, M); wings.setMatrixAt(2 * i + 1, M); continue; }
        let flap = 0, sc = 1;
        if (f >= s) {
          // drop straight down from where it fell asleep, then lie on its side on the cobbles
          const fallFrom = s < -1e5 ? null : pos(i, s, P);
          const gx = fallFrom ? P.x + b.gj[0] : 0, gz = fallFrom ? P.z + b.gj[1] : 0;
          let x = gx, z = gz, y = groundY + 0.17 * size / 0.34, u = 1;
          if (!fallFrom) { // already asleep: scatter over the sleeping ground (sleepFrom, radius)
            const R = Number.isFinite(sleepR) ? sleepR : rad[0];
            x = sleepFrom[0] + b.off[0] * R * 1.1; z = sleepFrom[1] + b.off[2] * R * 1.1;
          } else { u = Math.min(1, (f - s) / 22); y = P.y + (y - P.y) * u * u; }
          P.set(x, y, z);
          const sc2 = scaleFor(P, camera);
          q.setFromEuler(new THREE.Euler(0, b.lie, (Math.PI / 2) * Math.min(1, u * 1.4)));
          M.compose(P, q, new THREE.Vector3(sc2, sc2, sc2));
          body.setMatrixAt(i, M);
          // folded wings
          W.makeRotationZ(0.15); S.multiplyMatrices(M, W); wings.setMatrixAt(2 * i, S);
          W.makeScale(-1, 1, 1).multiply(new THREE.Matrix4().makeRotationZ(0.15)); S.multiplyMatrices(M, W); wings.setMatrixAt(2 * i + 1, S);
          continue;
        }
        pos(i, f, P); pos(i, f + 0.5, Q);
        F.subVectors(Q, P);
        if (F.lengthSq() < 1e-6) F.set(0, 0, 1);
        look.lookAt(Q, P, up);                       // nose along the direction of flight
        sc = scaleFor(P, camera);
        M.makeScale(sc, sc, sc).premultiply(look).setPosition(P);
        body.setMatrixAt(i, M);
        const slow = f > s - SLOW ? 0.4 : 1;
        flap = Math.sin(f * 2.6 * slow + b.flap) * 0.9 * slow + 0.2;   // fast blur of a flap, re-sampled each frame
        W.makeRotationZ(flap); S.multiplyMatrices(M, W); wings.setMatrixAt(2 * i, S);
        W.makeScale(-1, 1, 1).multiply(new THREE.Matrix4().makeRotationZ(flap)); S.multiplyMatrices(M, W); wings.setMatrixAt(2 * i + 1, S);
      }
      body.instanceMatrix.needsUpdate = true;
      wings.instanceMatrix.needsUpdate = true;
    },
  };
});

// ---------------------------------------------------------------- spray (added 2026-12-07, "gnomes": the garden hose)
// A steady arcing stream of water drops from `from` along `dir` between local frames `start` and `end` (default: the whole
// shot). Fields: from, dir, speed (studs a frame, 0.9), rate (drops a frame, 8), spread (0.06), gravity (1 = 0.03 a frame^2),
// size (0.16), color, life (frames, 26), sweep (degrees a frame the aim turns about y: a hose waved around). Drops that
// reach the ground flatten into a splash. Everything is a function of (frame, seed).
vfx.add("spray", (p, seed) => {
  const from = new THREE.Vector3(...((p.from ?? [0, 3, 0]) as [number, number, number])), d0 = new THREE.Vector3(...((p.dir ?? [0, 0.3, 1]) as [number, number, number])).normalize();
  const speed = p.speed ?? 0.9, rate = p.rate ?? 16, life = p.life ?? 26, start = p.start ?? -1000, end = p.end ?? Infinity, grav = 0.03 * (p.gravity ?? 1), spread = p.spread ?? 0.06;
  const N = Math.ceil(rate * life), size = p.size ?? 0.09;
  const im = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 1), new THREE.MeshStandardMaterial({ color: p.color ?? "#bfe6ff", roughness: 0.05, metalness: 0.1, transparent: true, opacity: 0.8, emissive: "#6ab8f0", emissiveIntensity: 0.25 }), N);
  im.frustumCulled = false;
  const M = new THREE.Matrix4(), q = new THREE.Quaternion(), s = new THREE.Vector3(), pos = new THREE.Vector3(), v = new THREE.Vector3(), Y = new THREE.Vector3(0, 1, 0);
  return { object: im, update: (f: number) => {
    let n = 0;
    const first = Math.ceil((f - life) * rate);
    for (let e = first; e <= Math.floor(f * rate) && n < N; e++) {
      const t0 = e / rate, age = f - t0;
      if (t0 < start || t0 > end || age < 0) continue;
      const h = (k: number) => hash01(e * 7 + k, seed) - 0.5;
      v.copy(d0).applyAxisAngle(Y, THREE.MathUtils.degToRad((p.sweep ?? 0) * t0)).add(new THREE.Vector3(h(1), h(2), h(3)).multiplyScalar(spread * 2)).normalize().multiplyScalar(speed * (0.92 + h(4) * 0.16));
      pos.set(from.x + v.x * age, from.y + v.y * age - 0.5 * grav * age * age, from.z + v.z * age);
      const ground = pos.y < 0.06, k = size * (0.7 + h(5) * 0.6) * (1 + age / life * 0.6);
      if (ground) { pos.y = 0.04; s.set(k * 2.2, k * 0.25, k * 2.2); } else s.set(k, k * 1.4, k);
      M.compose(pos, q, s); im.setMatrixAt(n++, M);
    }
    im.count = n; im.instanceMatrix.needsUpdate = true;
  } };
});

// ---------------------------------------------------------------- burst (added 2026-12-05, "knights")
// A one-off spray of blobs thrown from pos at frame `at`: a mud splash (brown, gravity 1) or a sneeze (pale, gravity 0,
// drag high). Fields: pos [x, y, z], at (local frame), count (24), speed (studs a frame, 0.45), dir [x, y, z] (bias of the
// throw, default up), spread (0..1, 0.7), gravity (0.025 a frame^2 at 1), drag (0..1 a frame, 0.02), size (0.35),
// color, color2 (a second colour for some blobs), life (frames, 40), shape "blob" | "puff" (puff grows and fades).
vfx.add("burst", (p, seed) => {
  const n = p.count ?? 24, at = p.at ?? 0, life = p.life ?? 40, pos: [number, number, number] = p.pos ?? [0, 1, 0], puff = p.shape === "puff";
  const r = rng(seed), g = new THREE.Group(), dir = new THREE.Vector3(...((p.dir ?? [0, 1, 0]) as [number, number, number])).normalize();
  const mats = [p.color ?? "#5a3a1e", p.color2 ?? p.color ?? "#5a3a1e"].map((c) => new THREE.MeshStandardMaterial({ color: c, roughness: puff ? 1 : 0.3, transparent: puff, opacity: 1 }));
  const geo = puff ? new THREE.IcosahedronGeometry(1, 1) : new THREE.IcosahedronGeometry(1, 0);
  const bits = Array.from({ length: n }, (_, i) => {
    const v = new THREE.Vector3(r() - 0.5, r() - 0.5, r() - 0.5).multiplyScalar(2 * (p.spread ?? 0.7)).add(dir).normalize().multiplyScalar((p.speed ?? 0.45) * (0.5 + r()));
    const m = new THREE.Mesh(geo, mats[i % 3 === 0 ? 1 : 0].clone()); m.castShadow = !puff; m.visible = false; g.add(m);
    return { m, v, s: (p.size ?? 0.35) * (0.5 + r()), rot: new THREE.Vector3(r(), r(), r()).multiplyScalar(0.3) };
  });
  const grav = 0.025 * (p.gravity ?? 1), drag = p.drag ?? 0.02;
  return { object: g, update: (f: number) => {
    const t = f - at;
    for (const b of bits) {
      if (t < 0 || t > life) { b.m.visible = false; continue; }
      // closed form with drag: x = v (1 - k^t) / (1 - k), gravity added plainly
      const k = 1 - drag, s = drag > 0 ? (1 - Math.pow(k, t)) / drag : t;
      let y = pos[1] + b.v.y * s - 0.5 * grav * t * t;
      const ground = y < 0.08; if (ground) y = 0.08;
      b.m.position.set(pos[0] + b.v.x * s, y, pos[2] + b.v.z * s);
      const u = t / life;
      if (puff) { b.m.scale.setScalar(b.s * (0.6 + 1.8 * u)); (b.m.material as THREE.MeshStandardMaterial).opacity = Math.max(0, 0.85 * (1 - u * u)); }
      else { b.m.scale.set(b.s * (ground ? 1.6 : 1), b.s * (ground ? 0.25 : 1), b.s * (ground ? 1.6 : 1)); b.m.rotation.set(b.rot.x * t, b.rot.y * t, b.rot.z * t); }
      b.m.visible = true;
    }
  } };
});
