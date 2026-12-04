// Effects for "shadows" (added 2026-12-04): street lamps that go out, and the Dark - a towering mass of black blocks
// that rolls in, leans over people, and at the end comes apart into hundreds of small shadow figures running home.
// Stateless like every effect: everything is computed from the frame and the seed.
import * as THREE from "three";
import { hash01, rng } from "../core/rng";
import { softDiscTexture } from "../tex/textures";
import { vfx } from "./index";

type Keys = number | { f: number; v: number }[] | undefined;
const keyed = (v: Keys, f: number, dflt: number) => {
  if (v === undefined) return dflt;
  if (typeof v === "number") return v;
  if (!v.length) return dflt;
  if (f <= v[0].f) return v[0].v;
  for (let i = 1; i < v.length; i++) if (f <= v[i].f) {
    const p = v[i - 1], q = v[i], t = (f - p.f) / Math.max(1e-6, q.f - p.f), s = t * t * (3 - 2 * t);   // smoothstep between keys
    return p.v + (q.v - p.v) * s;
  }
  return v[v.length - 1].v;
};
const smooth = (a: number, b: number, x: number) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

// ---------------------------------------------------------------- streetLamps
// Iron lamp posts with a glowing lantern head and a real light under it. Each lamp can switch on (onAt) and go out
// (outAt) with a short stutter, so "the lamp on Bell Street went out" is one key.
//   lamps: [{ pos: [x, z], yaw?, height? (7), onAt?, outAt? }], color, intensity (light, default 45), distance (20),
//   glow (head brightness, default 3), shadow (false: the lamp light casts shadows; costly, use on one lamp per shot)
vfx.add("streetLamps", (p, seed) => {
  const g = new THREE.Group(), color = new THREE.Color(p.color ?? "#ffc27a");
  const iron = new THREE.MeshStandardMaterial({ color: "#1c1d22", roughness: 0.55, metalness: 0.4 });
  const lamps = (p.lamps ?? [{ pos: [0, 0] }]).map((l: any, k: number) => {
    const h = l.height ?? 7, o = new THREE.Group();
    o.position.set(l.pos[0], 0, l.pos[1]); o.rotation.y = THREE.MathUtils.degToRad(l.yaw ?? 0);
    const part = (geo: THREE.BufferGeometry, m: THREE.Material, x: number, y: number, z = 0) => { const s = new THREE.Mesh(geo, m); s.position.set(x, y, z); s.castShadow = true; o.add(s); return s; };
    part(new THREE.BoxGeometry(0.7, 0.5, 0.7), iron, 0, 0.25);                       // foot
    part(new THREE.CylinderGeometry(0.14, 0.18, h, 8), iron, 0, h / 2);              // post
    part(new THREE.BoxGeometry(0.16, 0.16, 1.5), iron, 0, h - 0.1, 0.65);            // arm
    part(new THREE.BoxGeometry(0.9, 0.18, 0.9), iron, 0, h - 0.25, 1.3);             // cap
    const glass = new THREE.MeshStandardMaterial({ color: "#2a2418", emissive: color, emissiveIntensity: 0, roughness: 0.3 });
    part(new THREE.BoxGeometry(0.62, 0.8, 0.62), glass, 0, h - 0.75, 1.3);           // lantern
    part(new THREE.BoxGeometry(0.75, 0.12, 0.75), iron, 0, h - 1.2, 1.3);            // base of the lantern
    const light = new THREE.PointLight(color, 0, p.distance ?? 20, 2);
    light.position.set(0, h - 1.3, 1.3);
    if (p.shadow && k === 0) { light.castShadow = true; light.shadow.mapSize.set(1024, 1024); light.shadow.bias = -0.002; light.shadow.radius = 4; }
    o.add(light);
    g.add(o);
    return { l, glass, light, k };
  });
  const I = p.intensity ?? 45, glow = p.glow ?? 3;
  return {
    object: g,
    update: (f) => {
      for (const { l, glass, light, k } of lamps) {
        let on = 1;
        // a stutter: a few hashed blinks over ~14 frames, then the new state
        if (l.onAt !== undefined) on = f < l.onAt ? 0 : f < l.onAt + 10 ? (hash01(Math.floor(f / 2) * 13 + k, seed) > 0.45 ? 1 : 0.15) : 1;
        if (l.outAt !== undefined && f >= l.outAt) on = f < l.outAt + 14 ? (hash01(Math.floor(f / 2) * 17 + k, seed) > 0.5 ? 0.8 : 0.05) * (1 - (f - l.outAt) / 14) : 0;
        light.intensity = I * on;
        glass.emissiveIntensity = glow * on;
      }
    },
  };
});

// ---------------------------------------------------------------- theDark
// A wall of black blocks, wider than a street and taller than the church, boiling slowly. It travels along `dir`
// (degrees, 0 = +Z) by `advance` studs (keys), leans its top forward by `lean` (0..1, keys) and comes apart with
// `apart` (0..1, keys): the blocks fly outward and shrink while small shadow figures run out of it in every direction.
//   pos [x, z] (the centre of its base at advance 0), width (34), height (28), depth (14), cubes (420), wisps (70),
//   eyes (pairs of pale eyes blinking inside it, default 0: a clue, use sparingly), runners (60), runRange (45)
vfx.add("theDark", (p, seed) => {
  const W = p.width ?? 34, H = p.height ?? 28, D = p.depth ?? 14, col = new THREE.Color(p.color ?? "#07070b");
  const eyeCol = new THREE.Color(p.eyeColor ?? "#f3efe2");
  const r = rng(seed), root = new THREE.Group(), body = new THREE.Group();
  root.add(body);
  const pos: [number, number] = p.pos ?? [0, -30];
  root.rotation.y = THREE.MathUtils.degToRad(p.dir ?? 0);
  // nearly black but lit, so the block edges catch a little moonlight and it reads as a mass, not a hole
  const dark = new THREE.MeshStandardMaterial({ color: col, roughness: 1, metalness: 0 });
  // the envelope: a dome, widest at the ground; y = the height available at x
  const top = (x: number) => H * Math.sqrt(Math.max(0, 1 - (2 * x / W) ** 2));

  // blocks: instanced, each with a home position, a size, a wobble and an outward direction for "apart"
  const N = p.cubes ?? 420, box = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), dark, N);
  box.frustumCulled = false;
  const cubes = Array.from({ length: N }, () => {
    const x = (r() - 0.5) * W * 0.95, yMax = top(x), y = yMax * Math.pow(r(), 0.75), z = (r() - 0.5) * D;
    const s = (3.2 + r() * 4.2) * (0.6 + 0.4 * (1 - y / H));
    const out = new THREE.Vector3(x / W, 0.25 + r() * 0.5, z / D + 0.3).add(new THREE.Vector3(r() - 0.5, 0, r() - 0.5).multiplyScalar(0.6)).normalize();
    return { home: new THREE.Vector3(x, y + s * 0.3, z), s, ph: r() * 6.28, sp: 0.6 + r() * 0.8, rot: new THREE.Euler(r() * 0.6, r() * 3, r() * 0.6), out, range: 18 + r() * 30 };
  });
  body.add(box);

  // soft dark wisps rising off the edges
  const disc = softDiscTexture(128, 0.1);
  const wisps = Array.from({ length: p.wisps ?? 70 }, () => {
    const m = new THREE.SpriteMaterial({ map: disc, color: col, transparent: true, depthWrite: false });
    const s = new THREE.Sprite(m), x = (r() - 0.5) * W;
    body.add(s);
    return { s, m, x, z: (r() - 0.5) * D, size: 3 + r() * 5, ph: r(), rate: 0.006 + r() * 0.008 };
  });

  // pale eye pairs on the front face, each blinking on its own clock
  const eyeGeo = new THREE.PlaneGeometry(0.32, 0.48), eyeMat = new THREE.MeshBasicMaterial({ color: eyeCol, fog: false, toneMapped: false });
  const eyes = Array.from({ length: p.eyes ?? 0 }, () => {
    const x = (r() - 0.5) * W * 0.7, y = 2 + r() * (top(x) - 4), pair = new THREE.Group();
    for (const sx of [-0.3, 0.3]) { const e = new THREE.Mesh(eyeGeo, eyeMat); e.position.x = sx; pair.add(e); }
    pair.position.set(x, Math.max(2, y), D / 2 + 2.6);
    pair.scale.setScalar(0.8 + r() * 0.7);
    body.add(pair);
    return { pair, base: pair.position.clone(), period: 50 + Math.floor(r() * 70), off: Math.floor(r() * 120), shown: r() };
  });

  // runners: little shadow people that pour out when it comes apart
  const run = new THREE.Group(); root.add(run);
  const runners = Array.from({ length: p.runners ?? 60 }, (_, i) => {
    const man = new THREE.Group(), legs: THREE.Object3D[] = [], arms: THREE.Object3D[] = [];
    const part = (w: number, h: number, d: number, x: number, y: number, parent: THREE.Object3D) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), dark); m.position.set(x, y, 0); parent.add(m); return m; };
    for (const sx of [-0.5, 0.5]) { const hip = new THREE.Group(); hip.position.set(sx, 2, 0); part(0.97, 2, 1, 0, -1, hip); man.add(hip); legs.push(hip); }
    part(2, 2, 1, 0, 3, man);
    for (const sx of [-1.5, 1.5]) { const sh = new THREE.Group(); sh.position.set(sx, 4, 0); part(1, 2, 1, 0, -1, sh); man.add(sh); arms.push(sh); }
    const head = part(1.2, 1.2, 1.2, 0, 4.6, man);
    for (const sx of [-0.25, 0.25]) { const e = new THREE.Mesh(eyeGeo, eyeMat); e.scale.setScalar(0.6); e.position.set(sx, 0.05, 0.61); head.add(e); }
    // some are dogs-sized or tall; a few wear hats
    const sc = 0.5 + r() * 0.5; man.scale.setScalar(sc);
    if (r() < 0.2) { part(1.9, 0.12, 1.9, 0, 5.25, man); part(1.2, 0.7, 1.2, 0, 5.6, man); }
    const a = (i / (p.runners ?? 60)) * Math.PI * 2 + (r() - 0.5) * 0.4;           // spread all round, more forward
    const dir = new THREE.Vector3(Math.sin(a), 0, Math.cos(a) * 0.7 + 0.45).normalize();
    const start = new THREE.Vector3((r() - 0.5) * W * 0.6, 0, (r() - 0.5) * D * 0.6);
    man.visible = false;
    run.add(man);
    return { man, legs, arms, dir, start, delay: r() * 0.35, range: (p.runRange ?? 45) * (0.5 + r() * 0.5), ph: r() * 6.28 };
  });

  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), v = new THREE.Vector3(), sv = new THREE.Vector3(), e = new THREE.Euler();
  return {
    object: root,
    update: (f, camera) => {
      const adv = keyed(p.advance, f, 0), lean = keyed(p.lean, f, 0), apart = keyed(p.apart, f, 0);
      const yaw = root.rotation.y;
      root.position.set(pos[0] + Math.sin(yaw) * adv, 0, pos[1] + Math.cos(yaw) * adv);
      const bend = (y: number) => lean * (y / H) ** 2;       // how far a point at height y leans forward
      cubes.forEach((c, i) => {
        const w = Math.sin(f * 0.045 * c.sp + c.ph);
        v.copy(c.home);
        v.x += Math.sin(f * 0.03 * c.sp + c.ph * 2) * 0.5; v.y += w * 0.6;
        const b = bend(v.y); v.z += b * H * 0.55; v.y -= b * H * 0.12;
        v.addScaledVector(c.out, apart * c.range);
        const s = c.s * (1 + w * 0.08) * Math.pow(Math.max(0, 1 - apart), 1.4);
        e.set(c.rot.x + f * 0.004 * c.sp, c.rot.y + f * 0.006 * c.sp, c.rot.z);
        m4.compose(v, q.setFromEuler(e), sv.set(s, s, s));
        box.setMatrixAt(i, m4);
      });
      box.instanceMatrix.needsUpdate = true;
      for (const w of wisps) {
        const t = (f * w.rate + w.ph) % 1, y0 = top(w.x) * (0.55 + 0.45 * hash01(Math.floor(f * w.rate + w.ph) * 7 + w.size * 10, seed));
        const y = y0 + t * 9, b = bend(y);
        w.s.position.set(w.x + Math.sin(t * 6 + w.ph * 9) * 1.2, y - b * H * 0.12, w.z + b * H * 0.55);
        w.s.scale.setScalar(w.size * (0.6 + t));
        w.m.opacity = 0.75 * Math.sin(t * Math.PI) * (1 - apart);
      }
      for (const ey of eyes) {
        const k = Math.floor(f), cyc = Math.floor((k + ey.off) / ey.period), blink = (k + ey.off) % ey.period < 3;
        // each pair is open for some cycles and gone for others, so the eyes seem to come and go in the dark
        const open = hash01(cyc * 31 + ey.off, seed) < 0.55 + ey.shown * 0.3;
        ey.pair.visible = open && !blink && apart < 0.15;
        const b = bend(ey.base.y);
        ey.pair.position.set(ey.base.x, ey.base.y - b * H * 0.12, ey.base.z + b * H * 0.55);
        ey.pair.lookAt(camera.position);
      }
      for (const rn of runners) {
        const t = smooth(rn.delay, rn.delay + 0.65, apart);
        rn.man.visible = apart > rn.delay && t < 1;
        if (!rn.man.visible) continue;
        const d = t * rn.range;
        rn.man.position.copy(rn.start).addScaledVector(rn.dir, d);
        rn.man.rotation.y = Math.atan2(rn.dir.x, rn.dir.z);
        const sw = Math.sin(d * 1.3 + rn.ph) * 0.9;
        rn.legs[0].rotation.x = sw; rn.legs[1].rotation.x = -sw;
        rn.arms[0].rotation.x = -sw * 0.8; rn.arms[1].rotation.x = sw * 0.8;
      }
    },
  };
});
