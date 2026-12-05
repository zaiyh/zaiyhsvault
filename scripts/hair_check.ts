// Clipping check for hair pack 3: every hair vertex against the face, the torso and the arms (rest pose), head-local.
// usage: npx tsx scripts/hair_check.ts [style ...]
import * as THREE from "three";
import { buildHair3, HAIR3_STYLES, headR } from "../src/engine/avatar/hair2";
const styles = process.argv.slice(2).length ? process.argv.slice(2) : [...HAIR3_STYLES];
let bad = 0;
for (const st of styles) {
  const g = buildHair3(st as any, "#1a1412"); g.updateMatrixWorld(true);
  const hits: Record<string, number> = {}; const ex: Record<string, string> = {};
  const v = new THREE.Vector3();
  g.traverse((o) => {
    const m = o as THREE.Mesh; if (!m.isMesh) return;
    const p = m.geometry.getAttribute("position");
    for (let i = 0; i < p.count; i++) {
      v.fromBufferAttribute(p, i).applyMatrix4(m.matrixWorld);
      const r = Math.hypot(v.x, v.z), ang = Math.atan2(v.x, v.z) * 180 / Math.PI;
      let k = "";
      if (v.y < 0.06 && Math.abs(v.x) < 1.02 && Math.abs(v.z) < 0.52) k = "torso";
      else if (v.y < 0.06 && Math.abs(v.x) >= 1.02 && Math.abs(v.x) < 2.02 && Math.abs(v.z) < 0.52) k = "arm";
      else if (v.y > 0.05 && v.y < 0.86 && Math.abs(ang) < 38 && r > headR(v.y) - 0.05) k = "face";
      else if (v.y > 0.02 && v.y < 1.18 && r < headR(v.y) - 0.04 && !(v.y > 1.0)) k = "insideHead";
      if (k) { hits[k] = (hits[k] ?? 0) + 1; ex[k] ??= `(${v.x.toFixed(2)},${v.y.toFixed(2)},${v.z.toFixed(2)})`; }
    }
  });
  const box = new THREE.Box3().setFromObject(g);
  const ks = Object.keys(hits).filter((k) => k !== "insideHead");
  if (ks.length) bad++;
  console.log((ks.length ? "FAIL " : "ok   ") + st.padEnd(12), Object.entries(hits).map(([k, n]) => `${k}:${n} e.g.${ex[k]}`).join("  "), " bbox y", box.min.y.toFixed(2), box.max.y.toFixed(2));
}
process.exit(bad ? 1 : 0);
