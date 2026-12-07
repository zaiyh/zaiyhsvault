// Cinematic detail kit (added after studying the user's example shorts, 2026-12-03):
//   shaft        a visible beam of light (window, lamp, moon) with drifting dust
//   motes        dust specks floating in the air, glinting where the light is
//   mist         low layered haze that drifts over the ground and separates foreground from background
//   stringLights a sagging wire of glowing bulbs (fairs, sheds, taverns, bedrooms)
//   dress        set dressing: shelves filled with jars and books, crates, barrels, sacks, pots, candles, plants,
//                posters, rugs, papers, firewood... one entry per piece, all built from blocks
//   stains       grime, damp and soot patches on walls and floors (breaks up clean surfaces)
// Like every effect, each one is a pure function of the frame and its seed.
import * as THREE from "three";
import { rng } from "../core/rng";
import { softDiscTexture } from "../tex/textures";
import { vfx } from "./index";

type V3 = [number, number, number];
const v3 = (p: unknown, d: V3): V3 => (Array.isArray(p) && p.length === 3 ? (p as V3) : d);

// ---------------------------------------------------------------- shaft
// A soft cone of light from `from` to `to`. Brightest near the source, fading along its length and at its edges
// (it is a glow, not a solid). Pair it with a spot light (shot "lights") aimed the same way so the floor gets the pool.
const SHAFT_VS = /* glsl */ `
  varying float vAlong; varying vec3 vN; varying vec3 vView; varying vec3 vWorld;
  void main() {
    vAlong = uv.y;
    vec4 w = modelMatrix * vec4(position, 1.0);
    vWorld = w.xyz;
    vN = normalize(mat3(modelMatrix) * normal);
    vView = normalize(cameraPosition - w.xyz);
    gl_Position = projectionMatrix * viewMatrix * w;
  }`;
const SHAFT_FS = /* glsl */ `
  uniform vec3 uColor; uniform float uOpacity; uniform float uTime;
  varying float vAlong; varying vec3 vN; varying vec3 vView; varying vec3 vWorld;
  float h(vec3 p) { return fract(sin(dot(p, vec3(12.9898, 78.233, 37.719))) * 43758.5453); }
  float n3(vec3 p) { vec3 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
    return mix(mix(mix(h(i), h(i + vec3(1,0,0)), f.x), mix(h(i + vec3(0,1,0)), h(i + vec3(1,1,0)), f.x), f.y),
               mix(mix(h(i + vec3(0,0,1)), h(i + vec3(1,0,1)), f.x), mix(h(i + vec3(0,1,1)), h(i + vec3(1,1,1)), f.x), f.y), f.z); }
  void main() {
    // pow(0, y) is undefined in GLSL: on ANGLE it gave NaN at the shaft's foot, and bloom spread it into black frames (sneezes)
    float edge = pow(max(abs(dot(normalize(vN), normalize(vView))), 1e-4), 1.6);   // faces seen edge-on fade out: no hard silhouette
    float along = smoothstep(0.0, 0.12, vAlong) * pow(max(vAlong, 1e-4), 0.8);      // uv.y = 1 at the source
    float dust = 0.75 + 0.25 * n3(vWorld * 0.6 + vec3(0.0, -uTime * 0.01, uTime * 0.007));
    gl_FragColor = vec4(uColor * uOpacity * edge * along * dust, 1.0);
  }`;
vfx.add("shaft", (p) => {
  const from = new THREE.Vector3(...v3(p.from, [0, 10, -6])), to = new THREE.Vector3(...v3(p.to, [0, 0, 0]));
  const len = from.distanceTo(to), r0 = p.radiusTop ?? 1.2, r1 = p.radius ?? 3.2;
  // CylinderGeometry: +y end = radiusTop. uv.y runs 0 (bottom) .. 1 (top), so the source is at the top
  const geo = new THREE.CylinderGeometry(r0, r1, len, 32, 1, true);
  const mat = new THREE.ShaderMaterial({
    uniforms: { uColor: { value: new THREE.Color(p.color ?? "#ffe2b0") }, uOpacity: { value: p.opacity ?? 0.35 }, uTime: { value: 0 } },
    vertexShader: SHAFT_VS, fragmentShader: SHAFT_FS,
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
  });
  const m = new THREE.Mesh(geo, mat);
  m.position.copy(from).add(to).multiplyScalar(0.5);
  m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), from.clone().sub(to).normalize());
  m.renderOrder = 5;
  return { object: m, update: (f) => { mat.uniforms.uTime.value = f; } };
});

// ---------------------------------------------------------------- motes
let DISC: THREE.Texture | null = null;
vfx.add("motes", (p, seed) => {
  const area = (p.area ?? [-6, 0, -6, 6, 8, 6]) as number[]; // x0, y0, z0, x1, y1, z1
  const n = Math.min(3000, p.count ?? 260);
  const base = new Float32Array(n * 3), pos = new Float32Array(n * 3);
  const r = rng(seed + 77);
  for (let i = 0; i < n; i++) { base[i * 3] = r(); base[i * 3 + 1] = r(); base[i * 3 + 2] = r(); }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute("position", new THREE.BufferAttribute(pos, 3));
  const mat = new THREE.PointsMaterial({
    map: (DISC ??= softDiscTexture(64, 0.1)), color: new THREE.Color(p.color ?? "#fff0d0").multiplyScalar(p.glow ?? 1.4),
    size: p.size ?? 0.09, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: p.opacity ?? 0.8,
  });
  const pts = new THREE.Points(geo, mat);
  pts.frustumCulled = false;
  const [x0, y0, z0, x1, y1, z1] = area;
  const update = (f: number) => {
    for (let i = 0; i < n; i++) {
      const ph = base[i * 3] * 6.28;
      // slow wander that wraps inside the box (endless, stateless)
      const u = (base[i * 3] + Math.sin(f * 0.006 + ph) * 0.03 + f * 0.0004) % 1;
      const v = (base[i * 3 + 1] + f * (0.0006 + base[i * 3 + 2] * 0.0006)) % 1;
      const w = (base[i * 3 + 2] + Math.cos(f * 0.005 + ph) * 0.03 + 1) % 1;
      pos[i * 3] = x0 + (x1 - x0) * u; pos[i * 3 + 1] = y0 + (y1 - y0) * v; pos[i * 3 + 2] = z0 + (z1 - z0) * w;
    }
    geo.attributes.position.needsUpdate = true;
  };
  update(0);
  return { object: pts, update: (f) => update(f) };
});

// ---------------------------------------------------------------- mist
const mistTex = (seed: number) => {
  const S = 256, c = document.createElement("canvas");
  c.width = c.height = S;
  const g = c.getContext("2d")!, r = rng(seed);
  g.clearRect(0, 0, S, S);
  for (let i = 0; i < 90; i++) {
    const x = r() * S, y = r() * S, rad = 20 + r() * 60, a = 0.05 + r() * 0.1;
    for (const [dx, dy] of [[0, 0], [S, 0], [-S, 0], [0, S], [0, -S]]) {
      const grd = g.createRadialGradient(x + dx, y + dy, 0, x + dx, y + dy, rad);
      grd.addColorStop(0, `rgba(255,255,255,${a})`); grd.addColorStop(1, "rgba(255,255,255,0)");
      g.fillStyle = grd; g.fillRect(x + dx - rad, y + dy - rad, rad * 2, rad * 2);
    }
  }
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  return t;
};
vfx.add("mist", (p, seed) => {
  const area = (p.area ?? [-30, -30, 30, 30]) as number[]; // x0, z0, x1, z1
  const layers = p.layers ?? 4, height = p.height ?? 2.2;
  const g = new THREE.Group(), mats: THREE.MeshBasicMaterial[] = [];
  const w = area[2] - area[0], d = area[3] - area[1];
  for (let i = 0; i < layers; i++) {
    const t = mistTex(seed + i * 13);
    t.repeat.set(w / 18, d / 18);
    const m = new THREE.MeshBasicMaterial({ map: t, color: p.color ?? "#b8c4d8", transparent: true, opacity: (p.opacity ?? 0.5) / Math.sqrt(layers), depthWrite: false, fog: true });
    const mesh = new THREE.Mesh(new THREE.PlaneGeometry(w, d), m);
    mesh.rotation.x = -Math.PI / 2;
    mesh.position.set((area[0] + area[2]) / 2, 0.2 + (height * (i + 0.5)) / layers, (area[1] + area[3]) / 2);
    mesh.renderOrder = 4;
    g.add(mesh); mats.push(m);
  }
  return {
    object: g,
    update: (f) => mats.forEach((m, i) => { m.map!.offset.set(f * 0.0007 * (i % 2 ? 1 : -0.7) * (p.speed ?? 1), f * 0.0004 * (p.speed ?? 1)); }),
  };
});

// ---------------------------------------------------------------- stringLights
vfx.add("stringLights", (p, seed) => {
  const pts = (p.points ?? [[-8, 8, 0], [8, 8, 0]]) as V3[];
  const sag = p.sag ?? 0.8, spacing = p.spacing ?? 1.1, glow = p.glow ?? 3;
  const colors = (p.colors ?? [p.color ?? "#ffcf7a"]) as string[];
  const g = new THREE.Group();
  const wire = new THREE.MeshStandardMaterial({ color: "#1c1a18", roughness: 0.8 });
  const bulbMats = colors.map((c) => new THREE.MeshStandardMaterial({ color: c, emissive: new THREE.Color(c), emissiveIntensity: glow, roughness: 0.4 }));
  const bulbGeo = new THREE.SphereGeometry(p.bulb ?? 0.13, 10, 8);
  let k = 0;
  for (let s = 1; s < pts.length; s++) {
    const a = new THREE.Vector3(...pts[s - 1]), b = new THREE.Vector3(...pts[s]);
    const len = a.distanceTo(b), n = Math.max(2, Math.round(len / spacing));
    const at = (u: number) => a.clone().lerp(b, u).add(new THREE.Vector3(0, -sag * 4 * u * (1 - u) * (len / 10), 0));
    let prev = at(0);
    for (let i = 1; i <= n; i++) {
      const cur = at(i / n), mid = prev.clone().add(cur).multiplyScalar(0.5), dl = prev.distanceTo(cur);
      const seg = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, dl, 4), wire);
      seg.position.copy(mid);
      seg.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), cur.clone().sub(prev).normalize());
      g.add(seg);
      const bulb = new THREE.Mesh(bulbGeo, bulbMats[(k++) % bulbMats.length]);
      bulb.position.copy(cur).add(new THREE.Vector3(0, -0.16, 0));
      g.add(bulb);
      prev = cur;
    }
  }
  // a few real lights along the string so it lights its surroundings (cheap: no shadows)
  const lights = p.lights ?? 2;
  for (let i = 0; i < lights; i++) {
    const s = Math.min(pts.length - 1, 1 + Math.floor(((i + 0.5) / lights) * (pts.length - 1)));
    const a = new THREE.Vector3(...pts[s - 1]), b = new THREE.Vector3(...pts[s]);
    const l = new THREE.PointLight(colors[0], p.lightIntensity ?? 12, p.lightDistance ?? 12, 1.6);
    l.position.copy(a.lerp(b, 0.5)).add(new THREE.Vector3(0, -0.6, 0));
    g.add(l);
  }
  const mats = bulbMats;
  return {
    object: g,
    update: (f) => { if (p.twinkle) mats.forEach((m, i) => (m.emissiveIntensity = glow * (0.75 + 0.25 * Math.sin(f * 0.2 + i * 2.1 + seed)))); },
  };
});

// ---------------------------------------------------------------- stains
const stainTex = (seed: number, drip: boolean) => {
  const S = 256, c = document.createElement("canvas");
  c.width = c.height = S;
  const g = c.getContext("2d")!, r = rng(seed);
  for (let i = 0; i < 40; i++) {
    const x = S * (0.2 + r() * 0.6), y = drip ? S * (0.05 + r() * 0.35) : S * (0.2 + r() * 0.6), rad = 14 + r() * 50;
    const grd = g.createRadialGradient(x, y, 0, x, y, rad);
    grd.addColorStop(0, `rgba(255,255,255,${0.12 + r() * 0.2})`); grd.addColorStop(1, "rgba(255,255,255,0)");
    g.fillStyle = grd; g.fillRect(0, 0, S, S);
  }
  if (drip) for (let i = 0; i < 14; i++) {
    const x = S * (0.15 + r() * 0.7), y0 = S * (0.1 + r() * 0.3), len = S * (0.25 + r() * 0.5), wd = 2 + r() * 5;
    const grd = g.createLinearGradient(0, y0, 0, y0 + len);
    grd.addColorStop(0, "rgba(255,255,255,0.35)"); grd.addColorStop(1, "rgba(255,255,255,0)");
    g.fillStyle = grd; g.fillRect(x, y0, wd, len);
  }
  // fade the borders so the patch has no edge
  g.globalCompositeOperation = "destination-in";
  const e = g.createRadialGradient(S / 2, S / 2, S * 0.25, S / 2, S / 2, S * 0.5);
  e.addColorStop(0, "rgba(0,0,0,1)"); e.addColorStop(1, "rgba(0,0,0,0)");
  g.fillStyle = e; g.fillRect(0, 0, S, S);
  return new THREE.CanvasTexture(c);
};
vfx.add("stains", (p, seed) => {
  // items: [{ pos, face: "x+"|"x-"|"z+"|"z-"|"y", size: [w, h], color, opacity, drip }]
  const g = new THREE.Group();
  ((p.items ?? []) as any[]).forEach((it, i) => {
    const size = (it.size ?? [4, 3]) as [number, number];
    const m = new THREE.MeshStandardMaterial({
      color: it.color ?? "#2a2018", alphaMap: stainTex(seed + i * 31, it.drip ?? it.face !== "y"), transparent: true,
      opacity: it.opacity ?? 0.8, depthWrite: false, roughness: 1, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2,
    });
    const mesh = new THREE.Mesh(new THREE.PlaneGeometry(size[0], size[1]), m);
    mesh.position.set(...v3(it.pos, [0, 2, 0]));
    const face = it.face ?? "z+";
    if (face === "y") mesh.rotation.x = -Math.PI / 2;
    else if (face === "z-") mesh.rotation.y = Math.PI;
    else if (face === "x+") mesh.rotation.y = Math.PI / 2;
    else if (face === "x-") mesh.rotation.y = -Math.PI / 2;
    mesh.receiveShadow = true;
    mesh.renderOrder = 2;
    g.add(mesh);
  });
  return { object: g, update: () => {} };
});

// ---------------------------------------------------------------- dress (set dressing)
const matCache = new Map<string, THREE.MeshStandardMaterial>();
const mat = (color: string, o: { glow?: number; rough?: number; metal?: number } = {}) => {
  const key = `${color}|${o.glow ?? 0}|${o.rough ?? 0.85}|${o.metal ?? 0}`;
  let m = matCache.get(key);
  if (!m) {
    m = new THREE.MeshStandardMaterial({ color, roughness: o.rough ?? 0.85, metalness: o.metal ?? 0, emissive: o.glow ? new THREE.Color(color) : new THREE.Color(0), emissiveIntensity: o.glow ?? 0 });
    matCache.set(key, m);
  }
  return m;
};
const jitter = (hex: string, r: () => number, amt = 0.08) => {
  const c = new THREE.Color(hex), hsl = { h: 0, s: 0, l: 0 };
  c.getHSL(hsl);
  c.setHSL(hsl.h + (r() - 0.5) * amt * 0.3, Math.min(1, Math.max(0, hsl.s + (r() - 0.5) * amt)), Math.min(1, Math.max(0, hsl.l + (r() - 0.5) * amt)));
  return "#" + c.getHexString();
};
type Add = (g: THREE.Group, r: () => number, it: any) => void;
const box = (g: THREE.Object3D, pos: V3, size: V3, m: THREE.Material, rotY = 0, rotZ = 0) => {
  const b = new THREE.Mesh(new THREE.BoxGeometry(...size), m);
  b.position.set(...pos); b.rotation.y = rotY; b.rotation.z = rotZ;
  b.castShadow = b.receiveShadow = true; g.add(b); return b;
};
const cyl = (g: THREE.Object3D, pos: V3, r0: number, h: number, m: THREE.Material, r1 = r0, seg = 14) => {
  const c = new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, seg), m);
  c.position.set(...pos); c.castShadow = c.receiveShadow = true; g.add(c); return c;
};
const JAR = ["#7a9a6a", "#a8643a", "#d8c8a0", "#5a6e8a", "#8a3a2a", "#c89a3a", "#e0dcd0", "#4a5a3a"];
const BOOK = ["#7a2a24", "#2a4a6a", "#3a5a32", "#8a6a2a", "#5a3a5a", "#2a2a2a", "#a8885a", "#6a2a3a"];

/** small things on a shelf board or table top: jars, bottles, books, pots, boxes */
const fillTop = (g: THREE.Group, r: () => number, x0: number, x1: number, y: number, z: number, depth: number, density = 1) => {
  let x = x0 + 0.1 + r() * 0.3;
  while (x < x1 - 0.3) {
    const k = r();
    if (r() > 0.85 * density) { x += 0.4 + r() * 0.6; continue; }          // gaps make it read as used, not stocked
    if (k < 0.3) {                                                          // jar with a lid
      const rad = 0.16 + r() * 0.14, h = 0.4 + r() * 0.5;
      cyl(g, [x + rad, y + h / 2, z], rad, h, mat(jitter(JAR[Math.floor(r() * JAR.length)], r), { rough: 0.35 }));
      cyl(g, [x + rad, y + h + 0.05, z], rad * 0.85, 0.1, mat("#5a4632"));
      x += rad * 2 + 0.08;
    } else if (k < 0.55) {                                                  // a run of books, the last may lean
      const n = 2 + Math.floor(r() * 6);
      for (let i = 0; i < n && x < x1 - 0.2; i++) {
        const w = 0.12 + r() * 0.12, h = 0.6 + r() * 0.45, lean = i === n - 1 && r() < 0.4 ? 0.35 : 0;
        box(g, [x + w / 2 + lean * 0.3, y + h / 2 - lean * 0.05, z], [w, h, Math.min(depth * 0.8, 0.7)], mat(jitter(BOOK[Math.floor(r() * BOOK.length)], r)), 0, -lean);
        x += w + 0.01;
      }
      x += 0.1;
    } else if (k < 0.72) {                                                  // bottle
      const rad = 0.1 + r() * 0.06, h = 0.5 + r() * 0.3, c = jitter(["#3a5a2a", "#5a2a1a", "#2a3a4a", "#8a7a3a"][Math.floor(r() * 4)], r);
      cyl(g, [x + rad, y + h / 2, z], rad, h, mat(c, { rough: 0.2 }));
      cyl(g, [x + rad, y + h + 0.12, z], rad * 0.4, 0.24, mat(c, { rough: 0.2 }));
      x += rad * 2 + 0.08;
    } else if (k < 0.87) {                                                  // clay pot
      const rad = 0.22 + r() * 0.16, h = 0.35 + r() * 0.3;
      cyl(g, [x + rad, y + h / 2, z], rad * 0.8, h, mat(jitter("#a8643a", r, 0.15)), rad);
      x += rad * 2 + 0.08;
    } else {                                                                // small box / tin
      const w = 0.35 + r() * 0.4, h = 0.25 + r() * 0.3;
      box(g, [x + w / 2, y + h / 2, z], [w, h, Math.min(depth * 0.8, 0.5)], mat(jitter(["#8a6a4a", "#5a6a7a", "#9a8a6a"][Math.floor(r() * 3)], r)), (r() - 0.5) * 0.3);
      x += w + 0.08;
    }
  }
};

const KIT: Record<string, Add> = {
  /** shelf unit: { w, h, d, boards, wood, density } — filled with jars, books, bottles, pots */
  shelf: (g, r, it) => {
    const w = it.w ?? 4, h = it.h ?? 6, d = it.d ?? 0.9, n = it.boards ?? 4, wood = mat(it.wood ?? "#6a4a30"), dark = mat(it.dark ?? "#4a3220");
    for (const sx of [-1, 1]) box(g, [sx * (w / 2 - 0.08), h / 2, 0], [0.16, h, d], dark);
    box(g, [0, h / 2, -d / 2 + 0.04], [w, h, 0.08], mat(it.back ?? "#3a2a1c"));
    for (let i = 0; i < n; i++) {
      const y = 0.25 + (i * (h - 0.4)) / (n - 0.5);
      box(g, [0, y, 0], [w - 0.2, 0.12, d], wood);
      if (i < n) fillTop(g, r, -w / 2 + 0.2, w / 2 - 0.2, y + 0.06, 0.05, d, it.density ?? 1);
    }
  },
  /** table or counter top with clutter: { w, h, d, wood } */
  counter: (g, r, it) => {
    const w = it.w ?? 5, h = it.h ?? 2.6, d = it.d ?? 1.8;
    box(g, [0, h - 0.1, 0], [w, 0.2, d], mat(it.wood ?? "#7a5638"));
    box(g, [0, (h - 0.2) / 2, 0], [w - 0.2, h - 0.2, d - 0.3], mat(it.dark ?? "#5a3e28"));
    fillTop(g, r, -w / 2 + 0.2, w / 2 - 0.2, h, -d * 0.15, d * 0.6, it.density ?? 0.8);
  },
  crate: (g, r, it) => {
    const s = it.size ?? 1.6, c = jitter(it.color ?? "#9a7448", r);
    const body = mat(c), slat = mat(jitter("#6a4a2a", r));
    box(g, [0, s / 2, 0], [s, s, s], body, (r() - 0.5) * 0.2);
    for (const y of [0.15, s - 0.15]) box(g, [0, y, 0], [s + 0.06, 0.14, s + 0.06], slat);
    box(g, [0, s / 2, s / 2 + 0.03], [0.14, s, 0.06], slat, 0, 0.78);
  },
  /** a stack of crates: { n } */
  crates: (g, r, it) => {
    const n = it.n ?? 3;
    for (let i = 0; i < n; i++) {
      const s = 1.3 + r() * 0.5, sub = new THREE.Group();
      KIT.crate(sub, r, { size: s, color: it.color });
      sub.position.set(i < 2 ? (i - 0.5) * 1.8 : (r() - 0.5) * 0.6, i < 2 ? 0 : 1.6, (r() - 0.5) * 0.4);
      sub.rotation.y = (r() - 0.5) * 0.4;
      g.add(sub);
    }
  },
  barrel: (g, r, it) => {
    const h = it.h ?? 2.2, rad = it.r ?? 0.85;
    cyl(g, [0, h / 2, 0], rad * 0.88, h, mat(jitter(it.color ?? "#7a5232", r)), rad * 0.88, 16);
    cyl(g, [0, h / 2, 0], rad, h * 0.5, mat(jitter(it.color ?? "#7a5232", r)), rad, 16);
    for (const y of [0.25, h / 2 - 0.4, h / 2 + 0.4, h - 0.25]) cyl(g, [0, y, 0], rad * (y === 0.25 || y > h - 0.3 ? 0.9 : 1.01), 0.1, mat("#2e2a26", { metal: 0.5, rough: 0.5 }), undefined, 16);
  },
  sack: (g, r, it) => {
    const s = it.size ?? 1, c = mat(jitter(it.color ?? "#c8b088", r));
    box(g, [0, 0.55 * s, 0], [1.2 * s, 1.1 * s, 0.9 * s], c, (r() - 0.5) * 0.5, (r() - 0.5) * 0.15);
    box(g, [0, 1.2 * s, 0], [0.6 * s, 0.3 * s, 0.5 * s], c);
  },
  /** cooking pot / cauldron: { r } */
  pot: (g, r, it) => {
    const rad = it.r ?? 0.7;
    cyl(g, [0, rad * 0.7, 0], rad, rad * 1.3, mat(it.color ?? "#3a3634", { metal: 0.4, rough: 0.5 }), rad * 0.8, 16);
    cyl(g, [0, rad * 1.36, 0], rad * 1.05, 0.08, mat(it.color ?? "#3a3634", { metal: 0.4, rough: 0.5 }), undefined, 16);
  },
  /** cluster of candles with glowing flames: { n, glow } — add a flickering point light in "lights" for the real glow */
  candles: (g, r, it) => {
    const n = it.n ?? 4;
    for (let i = 0; i < n; i++) {
      const h = 0.4 + r() * 0.8, x = (r() - 0.5) * 0.9, z = (r() - 0.5) * 0.6;
      cyl(g, [x, h / 2, z], 0.11, h, mat("#efe4cc"));
      cyl(g, [x, h + 0.13, z], 0.05, 0.2, mat("#ffc070", { glow: it.glow ?? 4 }), 0.08);
    }
  },
  /** potted plant made of leaf blocks */
  plant: (g, r, it) => {
    const s = it.size ?? 1;
    cyl(g, [0, 0.4 * s, 0], 0.45 * s, 0.8 * s, mat(jitter("#a8643a", r)), 0.35 * s);
    for (let i = 0; i < 9; i++) {
      const a = r() * 6.28, up = 0.9 + r() * 1.1;
      box(g, [Math.cos(a) * 0.35 * s, (0.8 + up * 0.5) * s, Math.sin(a) * 0.35 * s], [0.5 * s, 0.1 * s, 0.28 * s], mat(jitter(it.color ?? "#3f7a3a", r, 0.2)), a, 0.6 + r() * 0.5);
    }
  },
  /** flat poster/painting on a wall: { w, h, color, frame } (faces +Z; use yaw to turn it) */
  poster: (g, r, it) => {
    const w = it.w ?? 1.6, h = it.h ?? 2.2;
    if (it.frame !== false) box(g, [0, 0, 0.04], [w + 0.2, h + 0.2, 0.08], mat(it.frameColor ?? "#3a2a1c"));
    box(g, [0, 0, 0.09], [w, h, 0.04], mat(jitter(it.color ?? "#d8c8a0", r)));
    // a few blocks of "print" so it reads as an image, not a blank card
    for (let i = 0; i < 3; i++) box(g, [(r() - 0.5) * w * 0.5, (0.3 - i * 0.3) * h, 0.12], [w * (0.3 + r() * 0.4), h * 0.12, 0.02], mat(jitter(BOOK[Math.floor(r() * BOOK.length)], r)));
  },
  /** rug on the floor: { w, d, color, border } */
  rug: (g, r, it) => {
    const w = it.w ?? 6, d = it.d ?? 4;
    box(g, [0, 0.03, 0], [w, 0.05, d], mat(it.border ?? "#c8a060"));
    box(g, [0, 0.06, 0], [w - 0.6, 0.03, d - 0.6], mat(it.color ?? "#8a2a24"));
    box(g, [0, 0.08, 0], [w * 0.35, 0.02, d * 0.35], mat(it.border ?? "#c8a060"), 0.785);
  },
  /** loose papers / leaves / straw on the floor: { area: [w, d], n, color } */
  scatter: (g, r, it) => {
    const [w, d] = it.area ?? [6, 4], n = it.n ?? 24;
    for (let i = 0; i < n; i++) box(g, [(r() - 0.5) * w, 0.03 + i * 0.002, (r() - 0.5) * d], [0.3 + r() * 0.4, 0.02, 0.4 + r() * 0.3], mat(jitter(it.color ?? "#e8e0cc", r, 0.1)), r() * 6.28);
  },
  /** stacked firewood: { n } */
  firewood: (g, r, it) => {
    const n = it.n ?? 12;
    for (let i = 0; i < n; i++) {
      const row = Math.floor(i / 5), col = i % 5;
      const c = cyl(g, [(col - 2) * 0.42 + (row % 2) * 0.2, 0.2 + row * 0.36, 0], 0.18 + r() * 0.04, 2 + r() * 0.4, mat(jitter("#6a4a2e", r, 0.15)), undefined, 7);
      c.rotation.x = Math.PI / 2;
    }
  },
  /** wall lamp / sconce with a glowing shade (pair with a point light in "lights"): { color } */
  sconce: (g, r, it) => {
    box(g, [0, 0, 0.1], [0.3, 0.6, 0.2], mat("#2a2624", { metal: 0.5, rough: 0.5 }));
    box(g, [0, 0, 0.4], [0.12, 0.12, 0.5], mat("#2a2624", { metal: 0.5, rough: 0.5 }));
    cyl(g, [0, 0.3, 0.65], 0.22, 0.5, mat(it.color ?? "#ffd08a", { glow: it.glow ?? 3 }), 0.3);
  },
  /** hanging pendant lamp (pair with a point light): { drop, color } */
  pendant: (g, r, it) => {
    const drop = it.drop ?? 3;
    box(g, [0, -drop / 2, 0], [0.06, drop, 0.06], mat("#1c1a18"));
    cyl(g, [0, -drop - 0.25, 0], 0.25, 0.5, mat("#2a2624", { metal: 0.4 }), 0.8);
    cyl(g, [0, -drop - 0.45, 0], 0.18, 0.12, mat(it.color ?? "#ffe0a0", { glow: it.glow ?? 5 }));
  },
  /** cables or pipes running along a wall: { length, n, color } (runs along x) */
  pipes: (g, r, it) => {
    const L = it.length ?? 10, n = it.n ?? 3;
    for (let i = 0; i < n; i++) {
      const c = cyl(g, [0, i * 0.35, 0], 0.08 + r() * 0.08, L, mat(jitter(it.color ?? "#4a4642", r), { metal: 0.3, rough: 0.6 }), undefined, 8);
      c.rotation.z = Math.PI / 2;
      for (let x = -L / 2 + 1; x < L / 2; x += 2.5) box(g, [x, i * 0.35, -0.08], [0.12, 0.3, 0.12], mat("#2a2826"));
    }
  },
  /** bench: { w } */
  bench: (g, r, it) => {
    const w = it.w ?? 4, wood = mat(jitter(it.color ?? "#7a5638", r));
    box(g, [0, 1.3, 0], [w, 0.2, 1.0], wood);
    for (const sx of [-1, 1]) box(g, [sx * (w / 2 - 0.3), 0.6, 0], [0.25, 1.2, 0.9], wood);
  },
};

vfx.add("dress", (p, seed) => {
  matCache.clear(); // a shot's materials are freed when the shot is released: never share them across shots
  const g = new THREE.Group();
  ((p.items ?? []) as any[]).forEach((it, i) => {
    const add = KIT[it.kind];
    if (!add) throw new Error(`dress: unknown kind "${it.kind}". Known: ${Object.keys(KIT).join(", ")}`);
    const sub = new THREE.Group(), r = rng(seed * 13 + i * 977 + (it.seed ?? 0));
    add(sub, r, it);
    sub.position.set(...v3(it.pos, [0, 0, 0]));
    sub.rotation.y = THREE.MathUtils.degToRad(it.yaw ?? 0);
    sub.scale.setScalar(it.scale ?? 1);
    g.add(sub);
  });
  return { object: g, update: () => {} };
});

export const DRESS_KINDS = Object.keys(KIT);

// ---------------------------------------------------------------- leaves (added 2026-12-03, video 5)
// Leaves, petals or paper scraps drifting down and tumbling through a box, endlessly (stateless: position from the frame).
// { area: [x0, y0, z0, x1, y1, z1], count, colors: [..], size, wind: [x, z] studs per second, kind: "leaf" | "petal" | "paper" }
vfx.add("leaves", (p, seed) => {
  const area = (p.area ?? [-12, 0, -10, 12, 12, 8]) as number[];
  const n = Math.min(600, p.count ?? 70), size = p.size ?? 0.35, wind = (p.wind ?? [0.6, 0.2]) as number[];
  const cols = ((p.colors as string[] | undefined) ?? (p.kind === "petal" ? ["#f2b8c8", "#f8d8e0", "#f2f2ee"] : p.kind === "paper" ? ["#f2f0e8", "#e8e2d0", "#d8e8f2"] : ["#d8742a", "#e8a83a", "#c84a2a", "#a8b83a"])).map((c) => new THREE.Color(c));
  const geo = p.kind === "paper" ? new THREE.PlaneGeometry(size * 1.4, size) : new THREE.CircleGeometry(size * 0.6, 5);
  if (p.kind !== "paper") geo.scale(0.6, 1.1, 1);
  const mat = new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, roughness: 0.8 });
  const mesh = new THREE.InstancedMesh(geo, mat, n); mesh.frustumCulled = false; mesh.castShadow = false;
  const r = rng(seed + 311), base = Array.from({ length: n }, () => [r(), r(), r(), r(), 0.6 + r() * 0.8]);
  base.forEach((b, i) => mesh.setColorAt(i, cols[i % cols.length]));
  const [x0, y0, z0, x1, y1, z1] = area, m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), one = new THREE.Vector3(1, 1, 1);
  const wrap = (t: number) => ((t % 1) + 1) % 1;
  const update = (f: number) => {
    const t = f / 30;
    base.forEach(([a, b, c, d, sp], i) => {
      const fall = t * 0.09 * sp;                                   // fraction of the box height per second
      const u = wrap(a + (t * wind[0]) / (x1 - x0) + Math.sin(t * 1.3 * sp + d * 9) * 0.01);
      const w = wrap(c + (t * wind[1]) / (z1 - z0) + Math.cos(t * 1.1 * sp + d * 7) * 0.01);
      const h = wrap(b - fall);
      v.set(x0 + (x1 - x0) * u + Math.sin(t * 2 * sp + d * 6) * 0.4, y0 + (y1 - y0) * h, z0 + (z1 - z0) * w);
      e.set(t * 2.6 * sp + d * 6, t * 1.7 + a * 6, Math.sin(t * 3 * sp + c * 6) * 0.9); q.setFromEuler(e);
      mesh.setMatrixAt(i, m.compose(v, q, one));
    });
    mesh.instanceMatrix.needsUpdate = true;
  };
  update(0);
  return { object: mesh, update };
});
