// Old box TVs with a live screen (added 2026-12-08, liars-blue). The screen shows what a second camera sees: put the
// mayor (any actor) in the shot far off the set, at a `studio`, and every TV pointing at that studio shows him live,
// talking with his own `talk` and faces. TVs that share a studio share one picture.
// vfx { type: "tv", studio?: { pos: [x, z] (default [400, 0]), color, banner (colour of the wall stripe) },
//   items: [{ pos: [x, z] or [x, y, z], yaw (deg; 0 = the screen faces +Z), scale, stand: "legs" (default) | "cart" | "none",
//     color (cabinet), drop (default true): the tiny blue drop stamped on the back and in the screen's corner,
//     offAt: frame the screen switches off (collapses to a line), on: false (dark from the start),
//     open: keys [{ f, v }] 0..3 for the back: 0-1 the four screws back out, 1-2 the panel comes off, 2-3 the hatch swings open,
//     inside: true = the glass tub of glowing blue goo with the taped list (shown once the hatch opens),
//     names: string[] for the list (default 41 made-up names, Grandma's halfway, the school last),
//     glow: the goo light's intensity (default 7), bow: ribbon colour (a gift-wrapped TV) }] }
// The studio actor stands at studio.pos facing +Z; the screen camera looks at his head from 7 studs in front.
import * as THREE from "three";
import { vfx } from "./index";
import { hash01 } from "../core/rng";

type V3 = [number, number, number];
const M = (color: string, rough = 0.6, metal = 0) => new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: metal });
const box = (p: THREE.Object3D, s: V3, m: THREE.Material, pos: V3, rot: V3 = [0, 0, 0]) => {
  const b = new THREE.Mesh(new THREE.BoxGeometry(...s), m); b.position.set(...pos); b.rotation.set(...rot); b.castShadow = b.receiveShadow = true; p.add(b); return b;
};
const cyl = (p: THREE.Object3D, r: number, h: number, m: THREE.Material, pos: V3, rot: V3 = [0, 0, 0], seg = 16) => {
  const c = new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, seg), m); c.position.set(...pos); c.rotation.set(...rot); c.castShadow = c.receiveShadow = true; p.add(c); return c;
};
const canvasTex = (w: number, h: number, draw: (g: CanvasRenderingContext2D) => void) => {
  const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d")!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
};
const smooth = (u: number) => { const x = Math.min(1, Math.max(0, u)); return x * x * (3 - 2 * x); };
const keysAt = (k: { f: number; v: number }[] | number | undefined, f: number) => {
  if (typeof k === "number") return k; if (!k?.length) return 0; if (f <= k[0].f) return k[0].v;
  for (let i = 1; i < k.length; i++) if (f <= k[i].f) return k[i - 1].v + (k[i].v - k[i - 1].v) * smooth((f - k[i - 1].f) / (k[i].f - k[i - 1].f || 1));
  return k[k.length - 1].v;
};

/** the blue drop: a teardrop on a round cream sticker (sticker = false: the drop alone, for the screen corner) */
const drawDrop = (g: CanvasRenderingContext2D, S: number, sticker: boolean) => {
  if (sticker) { g.fillStyle = "#efe8d6"; g.beginPath(); g.arc(S / 2, S / 2, S * 0.47, 0, Math.PI * 2); g.fill(); g.strokeStyle = "#c8bea6"; g.lineWidth = S * 0.03; g.stroke(); }
  const cx = S / 2, top = S * 0.16, cy = S * 0.6, r = S * 0.22;
  g.fillStyle = "#2f6ae0"; g.beginPath(); g.moveTo(cx, top);
  g.bezierCurveTo(cx + r * 0.4, top + r * 0.9, cx + r, cy - r * 0.6, cx + r, cy); g.arc(cx, cy, r, 0, Math.PI); g.bezierCurveTo(cx - r, cy - r * 0.6, cx - r * 0.4, top + r * 0.9, cx, top); g.fill();
  g.fillStyle = "rgba(255,255,255,0.75)"; g.beginPath(); g.ellipse(cx - r * 0.4, cy - r * 0.15, r * 0.14, r * 0.26, 0.4, 0, Math.PI * 2); g.fill();
};
let DROP: THREE.Texture | null = null, DROP_BARE: THREE.Texture | null = null;
const dropTex = (sticker: boolean) => sticker ? (DROP ??= canvasTex(128, 128, (g) => drawDrop(g, 128, true))) : (DROP_BARE ??= canvasTex(128, 128, (g) => drawDrop(g, 128, false)));
const decal = (p: THREE.Object3D, size: number, t: THREE.Texture, pos: V3, rotY = 0) => {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(size, size), new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: 0.5 }));
  m.position.set(...pos); m.rotation.y = rotY; p.add(m); return m;
};

const FIRST = ["Mabel", "Otis", "June", "Hector", "Ida", "Walt", "Pearl", "Gus", "Edna", "Lou", "Vera", "Mort", "Hazel", "Abe", "Opal", "Clem", "Ruth", "Ned", "Fay", "Saul"];
const LAST = ["Pike", "Moss", "Albee", "Crane", "Dorsey", "Fitch", "Gale", "Hume", "Ives", "Kemp", "Lark", "Nye", "Pratt", "Quill", "Rook", "Stroud", "Tate", "Voss", "Wren", "Yates"];
export const DEFAULT_NAMES = Array.from({ length: 41 }, (_, i) =>
  i === 20 ? "Grandma Rosa Bell  -  Elm Row 9" : i === 40 ? "Elm Street School, Room 4" : `${FIRST[i % 20]} ${LAST[(i * 7 + Math.floor(i / 20) * 3) % 20]}  -  Elm Row ${1 + ((i * 5) % 30)}`);

/** the list taped to the tub: typewritten names on a long slip (front +Z), 0.46 x 0.9 studs, goo visible beside it */
const listMesh = (names: string[]) => {
  const W = 512, H = 2048, t = canvasTex(W, H, (g) => {
    g.fillStyle = "#f4f0e4"; g.fillRect(0, 0, W, H);
    g.fillStyle = "#1c1c26"; g.font = "bold 64px Courier New, monospace"; g.fillText("VIEWERS", 36, 92);
    g.fillRect(36, 112, W - 72, 5);
    const lh = (H - 170) / names.length; g.font = `bold ${Math.floor(lh * 0.62)}px Courier New, monospace`;
    names.forEach((n, i) => { g.fillStyle = "#23232e"; g.fillText(`${String(i + 1).padStart(2, "0")}. ${n}`, 30, 170 + lh * (i + 0.72), W - 50); });
  });
  t.anisotropy = 16;
  const m = new THREE.Mesh(new THREE.PlaneGeometry(0.46, 0.9, 8, 1), new THREE.MeshStandardMaterial({ map: t, roughness: 0.85 }));
  // curved around the tub (radius 0.5)
  const pa = m.geometry.attributes.position as THREE.BufferAttribute;
  for (let i = 0; i < pa.count; i++) { const x = pa.getX(i), a = x / 0.5; pa.setX(i, Math.sin(a) * 0.5); pa.setZ(i, Math.cos(a) * 0.5 - 0.5); }
  m.geometry.computeVertexNormals();
  const tape = M("#e8e0b0", 0.4); tape.transparent = true; tape.opacity = 0.8;
  for (const y of [0.42, -0.42]) box(m, [0.26, 0.09, 0.005], tape, [0, y, 0.004]);
  return m;
};

/** a glass tub of glowing blue goo, base at y 0, 1.1 tall, radius 0.5; returns its frame update */
const gooTub = (p: THREE.Group, names: string[], seed: number) => {
  const glass = new THREE.MeshPhysicalMaterial({ color: "#d8f0ff", roughness: 0.05, transmission: 0.6, transparent: true, opacity: 0.35, thickness: 0.1 });
  const g = cyl(p, 0.5, 1.1, glass, [0, 0.55, 0], [0, 0, 0], 28); g.castShadow = false;
  cyl(p, 0.53, 0.1, M("#8a9098", 0.4, 0.6), [0, 1.12, 0], [0, 0, 0], 28); // lid ring
  cyl(p, 0.53, 0.08, M("#8a9098", 0.4, 0.6), [0, 0.04, 0], [0, 0, 0], 28);
  const goo = new THREE.MeshStandardMaterial({ color: "#3a8cff", emissive: "#2a6cff", emissiveIntensity: 0.9, roughness: 0.25 });
  cyl(p, 0.44, 0.62, goo, [0, 0.38, 0], [0, 0, 0], 24).castShadow = false;
  // blobs crawling up and around the inside of the glass (closed form in the frame)
  const blobs = Array.from({ length: 9 }, (_, i) => {
    const s = new THREE.Mesh(new THREE.SphereGeometry(0.11 + 0.07 * hash01(i, seed), 12, 10), goo); s.scale.set(1, 1.5, 0.55); p.add(s);
    return { s, a0: hash01(i * 3 + 1, seed) * Math.PI * 2, sp: (0.012 + 0.02 * hash01(i * 5 + 2, seed)) * (i % 2 ? 1 : -1), y0: 0.5 + 0.45 * hash01(i * 7 + 3, seed), ph: i };
  });
  const list = listMesh(names); list.position.set(0, 0.56, 0.535); p.add(list); // faces +Z out of the tub
  return (f: number) => {
    for (const b of blobs) {
      const a = b.a0 + b.sp * f, y = b.y0 + 0.12 * Math.sin(f * 0.05 + b.ph * 1.7);
      b.s.position.set(Math.sin(a) * 0.42, y, Math.cos(a) * 0.42); b.s.rotation.y = a; b.s.scale.y = 1.5 + 0.35 * Math.sin(f * 0.09 + b.ph);
    }
  };
};

/** the studio the screens show: a wall with a stripe, a desk and a flag, around studio.pos */
const studios = new Map<string, { cam: THREE.PerspectiveCamera; rt: THREE.WebGLRenderTarget; stamp: number }>();

vfx.add("tv", (p, seed) => {
  const root = new THREE.Group(), ups: ((f: number) => void)[] = [];
  const st = p.studio ?? {}, [sx, sz] = (st.pos ?? [400, 0]) as number[];
  const key = `${sx},${sz}`;
  // the studio set (built once per effect; cheap)
  const sg = new THREE.Group(); sg.position.set(sx, 0, sz); root.add(sg);
  box(sg, [16, 12, 0.4], M(st.color ?? "#2c3a6a", 0.8), [0, 6, -3]);
  box(sg, [16, 1.2, 0.45], M(st.banner ?? "#e2b23a", 0.5), [0, 7.6, -2.95]);
  box(sg, [5, 2.2, 1.6], M("#6a1e2a", 0.6), [0, 1.1, 1.4]); box(sg, [5.2, 0.15, 1.8], M("#e2b23a", 0.4, 0.4), [0, 2.25, 1.4]);
  cyl(sg, 0.06, 5, M("#c8c8c8", 0.3, 0.7), [-3.5, 2.5, -1.8]);
  box(sg, [1.6, 1.0, 0.03], M("#e2b23a", 0.6), [-2.65, 4.4, -1.8]);
  const key1 = new THREE.PointLight("#fff2dc", 40, 22, 2); key1.position.set(2, 7, 7); sg.add(key1);
  let S = studios.get(key);
  if (!S) {
    const cam = new THREE.PerspectiveCamera(32, 4 / 3, 0.5, 80); cam.position.set(sx, 4.6, sz + 7.5); cam.lookAt(sx, 4.1, sz);
    S = { cam, rt: new THREE.WebGLRenderTarget(512, 384, { colorSpace: THREE.SRGBColorSpace } as any), stamp: -1 };
    studios.set(key, S);
  }
  const studio = S;
  let frame = 0;

  ((p.items ?? []) as any[]).forEach((it, i) => {
    const holder = new THREE.Group(), tv = new THREE.Group(); holder.add(tv); root.add(holder);
    const pos = it.pos ?? [0, 0]; holder.position.set(pos[0], pos.length === 3 ? pos[1] : 0, pos[pos.length - 1]);
    holder.rotation.y = THREE.MathUtils.degToRad(it.yaw ?? 0); holder.scale.setScalar(it.scale ?? 1);
    const wood = M(it.color ?? "#7a4a2a", 0.55), dark = M("#1a1a1c", 0.4), stand = it.stand ?? "legs";
    let y0 = 0;
    if (stand === "legs") { y0 = 1.1; for (const [x, z] of [[-1.3, 0.9], [1.3, 0.9], [-1.3, -0.9], [1.3, -0.9]]) cyl(tv, 0.09, 1.1, M("#3a2a1a", 0.5), [x, 0.55, z], [0, 0, 0], 8); }
    if (stand === "cart") {
      y0 = 3.0; const mt = M("#2a2c30", 0.5, 0.5);
      for (const y of [0.5, 1.8, 2.95]) box(tv, [3.6, 0.1, 2.6], mt, [0, y, 0]);
      for (const [x, z] of [[-1.7, 1.2], [1.7, 1.2], [-1.7, -1.2], [1.7, -1.2]]) { box(tv, [0.1, 2.6, 0.1], mt, [x, 1.75, z]); cyl(tv, 0.18, 0.12, dark, [x, 0.25, z], [0, 0, Math.PI / 2], 12); }
    }
    // cabinet: 3.2 wide, 2.6 tall, 2.4 deep; screen on the front (+Z), dials on the right, no switch anywhere
    // five sides, open at the back (the back panel closes it), so the hatch compartment can show
    box(tv, [3.2, 0.12, 2.4], wood, [0, y0 + 2.54, 0]); box(tv, [3.2, 0.12, 2.4], wood, [0, y0 + 0.06, 0]);
    for (const s of [-1, 1]) box(tv, [0.12, 2.6, 2.4], wood, [s * 1.54, y0 + 1.3, 0]);
    box(tv, [3.2, 2.6, 0.12], wood, [0, y0 + 1.3, 1.14]);
    box(tv, [2.5, 2.0, 0.1], dark, [-0.25, y0 + 1.35, 1.2]);
    for (const y of [1.85, 1.2]) cyl(tv, 0.14, 0.12, M("#d8c8a0", 0.4, 0.3), [1.28, y0 + y, 1.24], [Math.PI / 2, 0, 0], 14);
    box(tv, [0.36, 0.5, 0.02], M("#3a2a1e", 0.9), [1.28, y0 + 0.55, 1.21]); // speaker grille
    for (const s of [-1, 1]) cyl(tv, 0.03, 1.9, M("#c8c8c8", 0.3, 0.8), [s * 0.5, y0 + 3.3, -0.3], [0, 0, s * 0.5], 6); // rabbit ears
    cyl(tv, 0.18, 0.12, dark, [0, y0 + 2.64, -0.3], [0, 0, 0], 12);
    // screen: the live picture from the studio camera
    const scrM = new THREE.MeshBasicMaterial({ map: studio.rt.texture, toneMapped: false, color: "#d8dde8" });
    const off = new THREE.MeshStandardMaterial({ color: "#1c2228", roughness: 0.15, metalness: 0.3 });
    const scr = new THREE.Mesh(new THREE.PlaneGeometry(2.3, 1.72), it.on === false ? off : scrM); scr.position.set(-0.25, y0 + 1.35, 1.26); tv.add(scr);
    const glassOver = new THREE.Mesh(new THREE.PlaneGeometry(2.3, 1.72), new THREE.MeshStandardMaterial({ color: "#000000", roughness: 0.08, transparent: true, opacity: 0.12 })); glassOver.position.set(-0.25, y0 + 1.35, 1.265); tv.add(glassOver);
    const drop = it.drop !== false;
    if (drop) decal(tv, 0.26, dropTex(false), [0.72, y0 + 0.66, 1.27]); // the tiny drop in the screen's corner
    scr.onBeforeRender = (renderer, scene) => {
      if (scr.material !== scrM || studio.stamp === frame) return;
      studio.stamp = frame;
      const prev = renderer.getRenderTarget(), vis = scr.visible; scr.visible = false;
      renderer.setRenderTarget(studio.rt); renderer.clear(); renderer.render(scene, studio.cam); renderer.setRenderTarget(prev);
      scr.visible = vis;
    };
    if (it.offAt !== undefined) ups.push((f) => {
      const u = (f - it.offAt) / 4; // collapses to a bright line, then dark glass
      if (u < 0) { scr.material = scrM; scr.scale.set(1, 1, 1); return; }
      if (u < 1) { scr.material = scrM; scr.scale.set(1 - 0.2 * u, Math.max(0.02, 1 - u), 1); scrM.color.set("#ffffff"); return; }
      scr.material = off; scr.scale.set(1, 1, 1);
    });
    // back (-Z): a panel with the drop stamped in the middle and four screws; behind it the hatch, behind that the tub
    const back = new THREE.Group(); back.position.set(0, y0 + 1.3, -1.2); tv.add(back);
    const panel = new THREE.Group(); back.add(panel);
    box(panel, [2.7, 2.1, 0.08], M("#4a3a2c", 0.8), [0, 0, -0.04]);
    for (let k = 0; k < 14; k++) box(panel, [1.4, 0.05, 0.02], dark, [0.4, 0.8 - k * 0.04 * 3, -0.09]); // vent slots
    if (drop) decal(panel, 0.34, dropTex(true), [-0.6, 0.05, -0.09], Math.PI);
    const screws = [[-1.2, 0.9], [1.2, 0.9], [-1.2, -0.9], [1.2, -0.9]].map(([x, y]) => {
      const s = new THREE.Group(); s.position.set(x, y, -0.1); panel.add(s);
      cyl(s, 0.07, 0.04, M("#b8b8b8", 0.3, 0.9), [0, 0, 0], [Math.PI / 2, 0, 0], 12);
      box(s, [0.1, 0.02, 0.01], dark, [0, 0, -0.025]); cyl(s, 0.025, 0.3, M("#a8a8a8", 0.3, 0.9), [0, 0, 0.15], [Math.PI / 2, 0, 0], 8);
      return s;
    });
    const hatch = new THREE.Group(); hatch.position.set(-1.1, 0, 0.02); back.add(hatch); // hinged on its left edge (seen from behind)
    hatch.position.z = 0.08;
    box(hatch, [1.0, 1.1, 0.06], M("#5a6068", 0.5, 0.5), [0.5, 0, 0]);
    if (drop) decal(hatch, 0.3, dropTex(true), [0.5, 0, -0.035], Math.PI);
    // an inner metal plate just inside the back, with the hatch's hole in it, and the dark compartment behind the hole
    const plate = M("#6a7078", 0.55, 0.5);
    box(back, [0.4, 2.5, 0.04], plate, [-1.3, 0, 0.1]); box(back, [1.6, 2.5, 0.04], plate, [0.7, 0, 0.1]);
    for (const y of [0.9, -0.9]) box(back, [1.0, 0.7, 0.04], plate, [-0.6, y, 0.1]);
    const cav = new THREE.Mesh(new THREE.BoxGeometry(1.3, 1.4, 1.4), new THREE.MeshStandardMaterial({ color: "#16181c", roughness: 0.9, side: THREE.BackSide }));
    cav.position.set(-0.6, 0, 0.82); back.add(cav);
    let tub: ((f: number) => void) | null = null, light: THREE.PointLight | null = null, tubG: THREE.Group | null = null;
    if (it.inside) {
      tubG = new THREE.Group(); tubG.position.set(-0.6, -0.62, 0.75); tubG.rotation.y = Math.PI; back.add(tubG); // list faces the back
      tub = gooTub(tubG, it.names ?? DEFAULT_NAMES, seed + i);
      light = new THREE.PointLight("#3a7cff", 0, 9, 2); light.position.set(-0.6, 0, -0.6); back.add(light);
    }
    if (it.bow) {
      const rb = M(it.bow, 0.45);
      box(tv, [0.4, 2.64, 2.44], rb, [0, y0 + 1.3, 0]); box(tv, [3.24, 2.64, 0.4], rb, [0, y0 + 1.3, 0]);
      for (const s of [-1, 1]) box(tv, [0.9, 0.5, 0.25], rb, [s * 0.45, y0 + 2.85, 0], [0, 0, s * 0.5]);
      box(tv, [0.3, 0.3, 0.3], rb, [0, y0 + 2.78, 0]);
    }
    ups.push((f) => {
      const o = keysAt(it.open, f);
      screws.forEach((s, k) => { const u = smooth((o - k * 0.25) * 4); s.position.z = -0.1 - 0.35 * u; s.rotation.z = -u * Math.PI * 6; s.visible = o < 1.05; });
      const u2 = smooth(o - 1); panel.position.set(0.6 * u2, -1.2 * u2 * u2, -0.7 * u2); panel.rotation.x = 0.5 * u2; panel.visible = o < 2;
      hatch.rotation.y = smooth(o - 2) * 1.9; // swings out, away from the screen
      if (tub) tub(f); if (tubG) tubG.visible = o > 1.95;
      if (light) light.intensity = (it.glow ?? 7) * smooth((o - 2) * 1.5);
    });
  });
  return { object: root, update: (f: number) => { frame = f; for (const u of ups) u(f); } };
});
