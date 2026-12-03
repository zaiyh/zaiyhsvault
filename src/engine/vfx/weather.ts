// Wind effects (added 2026-12-03 for "umbrella"):
//   wind          streaks of air and leaves blown across the frame
//   skyUmbrellas  far-off umbrellas floating in the sky, each with a little blocky person dangling below
import * as THREE from "three";
import { vfx } from "./index";
import { hash01, rng } from "../core/rng";
import { buildUmbrella } from "../props/umbrella";

type V3 = [number, number, number];

// ---------------------------------------------------------------- wind: streaks + tumbling leaves
// params: dir [x, z] (where the wind blows to), speed (studs/frame), box [w, h, d], centre, streaks, leaves,
//         streakLength, color, leafColors, opacity
vfx.add("wind", (p, seed) => {
  const box: V3 = p.box ?? [50, 18, 30], centre: V3 = p.centre ?? [0, 6, -2];
  const dir = new THREE.Vector2(...((p.dir ?? [1, 0]) as [number, number])).normalize();
  const speed = p.speed ?? 1.4, nS = p.streaks ?? 90, nL = p.leaves ?? 40, L = p.streakLength ?? 6;
  const g = new THREE.Group();
  // streaks: thin quads stretched along the wind, fading at both ends
  const pos = new Float32Array(nS * 12), al = new Float32Array(nS * 4), idx = new Uint32Array(nS * 6), geo = new THREE.BufferGeometry();
  for (let i = 0; i < nS; i++) idx.set([i * 4, i * 4 + 1, i * 4 + 2, i * 4 + 2, i * 4 + 1, i * 4 + 3], i * 6);
  geo.setAttribute("position", new THREE.BufferAttribute(pos, 3));
  geo.setAttribute("aA", new THREE.BufferAttribute(al, 1));
  geo.setIndex(new THREE.BufferAttribute(idx, 1));
  const mat = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, fog: false, side: THREE.DoubleSide,
    uniforms: { uColor: { value: new THREE.Color(p.color ?? "#f4f6fa") }, uOpacity: { value: p.opacity ?? 0.35 } },
    vertexShader: `attribute float aA; varying float vA; void main(){ vA = aA; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }`,
    fragmentShader: `uniform vec3 uColor; uniform float uOpacity; varying float vA; void main(){ gl_FragColor = vec4(uColor, uOpacity * vA); }`,
  });
  const streaks = new THREE.Mesh(geo, mat); streaks.frustumCulled = false; g.add(streaks);
  // leaves: small flat tumbling quads
  const leafCols: string[] = p.leafColors ?? ["#c8902a", "#a8b040", "#d86a2a", "#8a6a3a"];
  const leaves = Array.from({ length: nL }, (_, i) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(0.35, 0.22), new THREE.MeshStandardMaterial({ color: leafCols[i % leafCols.length], side: THREE.DoubleSide, roughness: 0.8 }));
    m.castShadow = true; g.add(m); return m;
  });
  const wrap = (v: number, w: number) => ((v % w) + w) % w - w / 2;
  let last = NaN;
  const up = new THREE.Vector3();
  return {
    object: g,
    update: (f, cam) => {
      const k = Math.ceil(f); if (k === last) return; last = k;
      up.setFromMatrixColumn(cam.matrixWorld, 1);
      for (let i = 0; i < nS; i++) {
        const h = (a: number) => hash01(i * 5 + a, seed);
        const sp = speed * (0.8 + h(0) * 0.8), along = wrap(h(1) * box[0] + k * sp * 1.6, box[0] + L);
        const cx = centre[0] + dir.x * along + (-dir.y) * (h(2) - 0.5) * box[2];
        const cz = centre[2] + dir.y * along + dir.x * (h(2) - 0.5) * box[2];
        const cy = centre[1] + (h(3) - 0.5) * box[1] + Math.sin(k * 0.08 + i) * 0.3;
        const l = L * (0.5 + h(4)), w = 0.03 + h(4) * 0.03;
        const ax = cx - dir.x * l, az = cz - dir.y * l;
        pos.set([ax, cy - w, az, ax, cy + w, az, cx, cy - w, cz, cx, cy + w, cz], i * 12);
        const a = 0.4 + 0.6 * h(5);
        al.set([0, 0, a, a], i * 4);
      }
      geo.attributes.position.needsUpdate = true; geo.attributes.aA.needsUpdate = true;
      leaves.forEach((m, i) => {
        const h = (a: number) => hash01(i * 7 + a + 999, seed);
        const along = wrap(h(1) * box[0] + k * speed * (0.6 + h(0) * 0.6), box[0]);
        m.position.set(centre[0] + dir.x * along + (-dir.y) * (h(2) - 0.5) * box[2], centre[1] + (h(3) - 0.5) * box[1] + Math.sin(k * 0.2 + i) * 0.8, centre[2] + dir.y * along + dir.x * (h(2) - 0.5) * box[2]);
        m.rotation.set(k * 0.3 * (0.5 + h(4)), k * 0.21 + i, k * 0.17 * h(5));
      });
    },
  };
});

// ---------------------------------------------------------------- skyUmbrellas: people blown up into the sky
// params: count, box [w, h, d], centre, sizes [min, max] (canopy radius), colors (list), drift [x, z] per frame, bob,
//         people (true = a blocky person hangs below each), scale
vfx.add("skyUmbrellas", (p, seed) => {
  const n = p.count ?? 14, box: V3 = p.box ?? [60, 14, 30], centre: V3 = p.centre ?? [0, 22, -30];
  const sizes: [number, number] = p.sizes ?? [1.6, 3.6], drift: number[] = p.drift ?? [0.05, 0], scale = p.scale ?? 1;
  // drift: [x, z] per frame, or [x, y, z] (a negative y floats them down: umbrellas arriving from the sky)
  const dv = drift.length === 3 ? drift : [drift[0], 0, drift[1]];
  const cols: string[] = p.colors ?? ["#d8343a", "#2a5ab8", "#e8b428", "#2a9a6a", "#8a3ab8", "#e86a2a", "#1a2a4a", "#f2efe8"];
  const skins = ["#f2c9a0", "#c8946a", "#8a5a3a", "#e8b890", "#5a3a28"];
  const r = rng(seed), g = new THREE.Group();
  const items = Array.from({ length: n }, (_, i) => {
    const c = cols[i % cols.length], c2 = r() < 0.5 ? "#f2efe8" : c;
    const u = buildUmbrella({ size: sizes[0] + r() * (sizes[1] - sizes[0]), color: c, color2: c2, panels: 8 });
    const it = new THREE.Group(); it.add(u.object);
    if (p.people !== false) {
      // a small blocky figure hanging from the handle: arm up, body below
      const shirt = cols[(i * 3 + 2) % cols.length], skin = skins[i % skins.length];
      const M = (col: string) => new THREE.MeshStandardMaterial({ color: col, roughness: 0.8 });
      const man = new THREE.Group();
      const part = (w: number, h: number, d: number, col: string, x: number, y: number) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), M(col)); m.position.set(x, y, 0); m.castShadow = true; man.add(m); };
      part(0.5, 1.9, 0.5, skin, 0, -0.95);             // the raised arm
      part(2, 2, 1, shirt, 0.75, -2.9);                // torso
      part(1.2, 1.2, 1.2, skin, 0.75, -1.4);           // head
      part(0.9, 2, 0.9, "#2a3240", 0.3, -4.9); part(0.9, 2, 0.9, "#2a3240", 1.2, -4.9);  // legs
      man.scale.setScalar(0.5);
      it.add(man);
    }
    it.scale.setScalar(scale * (0.8 + r() * 0.4));
    it.position.set(centre[0] + (r() - 0.5) * box[0], centre[1] + (r() - 0.5) * box[1], centre[2] + (r() - 0.5) * box[2]);
    g.add(it);
    return { it, base: it.position.clone(), ph: r() * 6.28, sp: 0.7 + r() * 0.6, tilt: (r() - 0.5) * 0.5 };
  });
  return {
    object: g,
    update: (f) => {
      for (const s of items) {
        s.it.position.set(s.base.x + dv[0] * f * s.sp, s.base.y + dv[1] * f + Math.sin(f * 0.05 * s.sp + s.ph) * (p.bob ?? 0.8), s.base.z + dv[2] * f * s.sp);
        s.it.rotation.set(Math.sin(f * 0.04 + s.ph) * 0.12, f * 0.01 * s.sp, s.tilt + Math.sin(f * 0.06 + s.ph) * 0.15);
      }
    },
  };
});
