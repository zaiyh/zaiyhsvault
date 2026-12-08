// The sun as the story's meter (added 2026-12-08, "sunrise"): it rises only while the town sings and sinks back when it
// stops. Like the real sun it is infinitely far: it stays in one direction from the camera, so the hills in the set hide
// it exactly as they would; `horizon` says where the hill line is from THIS camera, in degrees above level.
//   { "type": "sun", "h": 0.5 }  or  "h": [{ "f": 0, "v": 0.1 }, { "f": 40, "v": 0.6 }]
// h (0..1, keyed): 0 = hidden below the hill (only the pink line shows), 0.5 = half the disc over the hill, 1 = cleared
//   (the disc's bottom just above the hill). Values over 1 keep climbing.
// horizon (deg, default 1.5): the hill line's angle seen from the camera. On choirHill looking -z about 1.5; from the
//   rooftops or the lane looking up at Choir Hill measure it on a still (rooftops about 11, hillLane about 20).
// azimuth (deg, default 0 = toward -z; + = toward +x), size (the disc's angular radius in degrees, default 4.5: a big
//   storybook sun), line (0..1, keyed, default 0.6: the pink line along the horizon; "the pink line got thinner" = keys
//   down), glow (0..1, keyed, default follows h: the halo round the disc), light (default 2.6: a warm key from the sun's
//   direction that grows with h, so faces turn gold as it clears; 0 = none).
import * as THREE from "three";
import { vfx } from "./index";

type Keys = number | { f: number; v: number }[] | undefined;
const key = (k: Keys, f: number, d: number) => {
  if (k === undefined) return d;
  if (typeof k === "number") return k;
  if (!k.length) return d;
  if (f <= k[0].f) return k[0].v;
  for (let i = 1; i < k.length; i++) if (f <= k[i].f) { const a = k[i - 1], b = k[i], u = (f - a.f) / Math.max(1e-6, b.f - a.f); const s = u * u * (3 - 2 * u); return a.v + (b.v - a.v) * s; }
  return k[k.length - 1].v;
};
const radial = (stops: [number, string][]) => {
  const c = document.createElement("canvas"); c.width = c.height = 256; const g = c.getContext("2d")!;
  const grd = g.createRadialGradient(128, 128, 0, 128, 128, 128); for (const [o, col] of stops) grd.addColorStop(o, col);
  g.fillStyle = grd; g.fillRect(0, 0, 256, 256); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
};
/** a soft horizontal band: bright in the middle row, fading up and down and toward the ends */
const band = () => {
  const c = document.createElement("canvas"); c.width = 512; c.height = 64; const g = c.getContext("2d")!;
  for (let y = 0; y < 64; y++) { const v = Math.exp(-(((y - 40) / 9) ** 2)) + 0.35 * Math.exp(-(((y - 40) / 22) ** 2)); g.fillStyle = `rgba(255,255,255,${Math.min(1, v)})`; g.fillRect(0, y, 512, 1); }
  g.globalCompositeOperation = "destination-in"; const fade = g.createLinearGradient(0, 0, 512, 0); fade.addColorStop(0, "rgba(0,0,0,0)"); fade.addColorStop(0.2, "rgba(0,0,0,1)"); fade.addColorStop(0.8, "rgba(0,0,0,1)"); fade.addColorStop(1, "rgba(0,0,0,0)");
  g.fillStyle = fade; g.fillRect(0, 0, 512, 64); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
};

vfx.add("sun", (p) => {
  const root = new THREE.Group(), D = 12000;
  const add = (o: THREE.Mesh) => { o.frustumCulled = false; (o.material as THREE.MeshBasicMaterial).fog = false; root.add(o); return o; };
  // the disc: a golden face with a paler centre (kept below white so bloom keeps it gold, lessons: sneezes)
  const disc = add(new THREE.Mesh(new THREE.CircleGeometry(1, 48), new THREE.MeshBasicMaterial({ map: radial([[0, "#fff2c8"], [0.55, "#ffd070"], [0.92, "#ffb040"], [1, "#ff9830"]]), toneMapped: false })));
  const halo = add(new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: radial([[0, "rgba(255,200,120,0.9)"], [0.25, "rgba(255,160,110,0.45)"], [0.6, "rgba(255,120,140,0.12)"], [1, "rgba(255,120,140,0)"]]), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false })));
  const line = add(new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: band(), color: "#ff7aa0", transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false })));
  disc.renderOrder = -900; halo.renderOrder = -899; line.renderOrder = -898;   // just in front of the sky dome, behind everything with depth
  const light = new THREE.DirectionalLight("#ffc890", 0); root.add(light, light.target);
  const dir = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0);
  const d2r = Math.PI / 180, size = (p.size ?? 4.5) * d2r, az = (p.azimuth ?? 0) * d2r, hor = (p.horizon ?? 1.5) * d2r;
  return {
    object: root,
    update: (f, cam) => {
      const h = key(p.h, f, 0.5), el = hor + (h * 2 - 1) * size * 1.25;
      const g = key(p.glow, f, 0.25 + 0.75 * Math.min(1, Math.max(0, h))), ln = key(p.line, f, 0.6);
      dir.set(Math.sin(az) * Math.cos(el), Math.sin(el), -Math.cos(az) * Math.cos(el));
      // the disc and halo sit far out along `dir`, turned to face the camera
      disc.position.copy(cam.position).addScaledVector(dir, D); disc.scale.setScalar(Math.tan(size) * D); disc.lookAt(cam.position);
      halo.position.copy(cam.position).addScaledVector(dir, D * 1.01); halo.scale.setScalar(Math.tan(size) * D * 9 * (0.5 + g)); halo.lookAt(cam.position);
      (halo.material as THREE.MeshBasicMaterial).opacity = g;
      // the pink line: along the horizon, centred under the sun, a little behind the disc so the disc covers it
      const ld = new THREE.Vector3(Math.sin(az) * Math.cos(hor), Math.sin(hor), -Math.cos(az) * Math.cos(hor));
      line.position.copy(cam.position).addScaledVector(ld, D * 1.02); line.lookAt(cam.position); line.up.copy(up);
      line.scale.set(D * 2.4, Math.tan(size) * D * 2.2 * (0.25 + ln), 1); line.position.y += Math.tan(size) * D * 0.25 * (0.25 + ln);
      (line.material as THREE.MeshBasicMaterial).opacity = Math.min(1, ln * 1.3);
      // a warm key from the sun, only once it is up (from below the hill it lights nothing)
      const lift = Math.min(1, Math.max(0, (h - 0.35) / 0.65));
      light.intensity = (p.light ?? 2.6) * lift;
      light.position.copy(cam.position).addScaledVector(dir, 60); light.target.position.copy(cam.position);
    },
  };
});
