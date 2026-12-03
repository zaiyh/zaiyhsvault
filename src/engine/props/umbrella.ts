// Umbrellas for the "umbrella" story (added 2026-12-03): one builder for the umbrella an actor holds, and for the
// far-off umbrellas that float in the sky ("skyUmbrellas" effect). The handle (a J hook) is at y = 0 and the shaft
// runs up +Y to the canopy. `size` is the canopy radius in studs: 0.45 = the teacup, 2.2 = a normal umbrella,
// 4 = a circus tent. `setOpen(0..1)` folds the canopy; `setFlip(0..1)` blows it inside out.
import * as THREE from "three";

export type UmbrellaOpts = { size: number; color: string; color2?: string; shaft?: number; panels?: number; trim?: string };

const panelTex = new Map<string, THREE.CanvasTexture>();
const panelsTexture = (n: number, c1: string, c2: string, trim: string) => {
  const key = [n, c1, c2, trim].join();
  if (panelTex.has(key)) return panelTex.get(key)!;
  const cv = document.createElement("canvas"); cv.width = 512; cv.height = 128;
  const g = cv.getContext("2d")!;
  const w = 512 / n;
  for (let i = 0; i < n; i++) {
    g.fillStyle = i % 2 ? c2 : c1; g.fillRect(i * w, 0, w + 1, 128);
    // each panel bulges a little between its ribs: lighter in the middle, darker at the seams
    const gd = g.createLinearGradient(i * w, 0, (i + 1) * w, 0);
    gd.addColorStop(0, "rgba(0,0,0,0.22)"); gd.addColorStop(0.5, "rgba(255,255,255,0.10)"); gd.addColorStop(1, "rgba(0,0,0,0.22)");
    g.fillStyle = gd; g.fillRect(i * w, 0, w + 1, 128);
    g.fillStyle = "rgba(0,0,0,0.35)"; g.fillRect(i * w, 0, 2, 128);          // seam
  }
  // a trim band along the rim (v = 1 is the rim on a cone)
  g.fillStyle = trim; g.fillRect(0, 112, 512, 16);
  // fabric grain
  for (let i = 0; i < 2500; i++) { g.fillStyle = `rgba(0,0,0,${0.03 + (i % 4) * 0.015})`; g.fillRect((i * 97) % 512, (i * 53) % 128, 2, 1); }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace;
  panelTex.set(key, t);
  return t;
};

export const buildUmbrella = (o: UmbrellaOpts) => {
  const R = o.size, n = o.panels ?? 8, c2 = o.color2 ?? o.color, trim = o.trim ?? new THREE.Color(o.color).multiplyScalar(0.7).getStyle();
  const shaftLen = o.shaft ?? Math.max(0.5, Math.min(4.2, 1.2 + R * 0.9));
  const thick = Math.max(0.035, Math.min(0.11, R * 0.03));
  const root = new THREE.Group();
  const metal = new THREE.MeshStandardMaterial({ color: "#c8ccd2", roughness: 0.35, metalness: 0.7 });
  const handleM = new THREE.MeshStandardMaterial({ color: "#5a3a22", roughness: 0.55 });
  const put = (geo: THREE.BufferGeometry, m: THREE.Material, p: [number, number, number], parent: THREE.Object3D = root) => {
    const mesh = new THREE.Mesh(geo, m); mesh.position.set(...p); mesh.castShadow = true; mesh.receiveShadow = true; parent.add(mesh); return mesh;
  };
  // J-hook handle, then the shaft
  const hk = Math.max(0.09, thick * 2.2);
  const hook = put(new THREE.TorusGeometry(hk, thick * 1.3, 6, 10, Math.PI), handleM, [hk, 0, 0]);
  hook.rotation.z = Math.PI;
  put(new THREE.CylinderGeometry(thick * 1.4, thick * 1.4, Math.min(0.5, shaftLen * 0.2), 8), handleM, [0, Math.min(0.25, shaftLen * 0.1), 0]);
  put(new THREE.CylinderGeometry(thick, thick, shaftLen, 6), metal, [0, shaftLen / 2, 0]);
  // canopy: a shallow faceted cone with panels; ribs underneath; a finial on top
  const canopy = new THREE.Group();
  canopy.position.y = shaftLen;
  root.add(canopy);
  const H = R * 0.42;
  const cone = new THREE.ConeGeometry(R, H, n, 1, true).translate(0, -H / 2, 0);
  const cloth = new THREE.MeshStandardMaterial({ map: panelsTexture(n, o.color, c2, trim), roughness: 0.6, side: THREE.DoubleSide, flatShading: true });
  const shell = put(cone, cloth, [0, H, 0], canopy);
  shell.rotation.y = Math.PI / n;
  const ribM = new THREE.MeshStandardMaterial({ color: "#2a2a2e", roughness: 0.5, metalness: 0.5 });
  const ribLen = Math.hypot(R, H);
  for (let i = 0; i < n; i++) {
    const a = (i / n) * Math.PI * 2;
    const piv = new THREE.Group(); piv.position.y = H - 0.02; piv.rotation.y = a; canopy.add(piv);
    const rib = put(new THREE.BoxGeometry(thick * 0.7, thick * 0.7, ribLen), ribM, [0, 0, 0], piv);
    rib.geometry.translate(0, 0, ribLen / 2);
    rib.rotation.x = Math.atan2(H, R);
    put(new THREE.SphereGeometry(thick * 1.3, 6, 4), ribM, [0, -H + 0.01, R], piv);    // tip at the rim
  }
  put(new THREE.CylinderGeometry(thick * 0.6, thick * 1.2, Math.max(0.12, R * 0.12), 6), ribM, [0, H + Math.max(0.06, R * 0.06), 0], canopy); // finial
  return {
    object: root,
    shaftLen,
    /** 1 = open, 0 = folded along the shaft */
    setOpen(v: number) { const k = 0.12 + 0.88 * Math.max(0, Math.min(1, v)); canopy.scale.x = canopy.scale.z = k; canopy.scale.y = canopy.scale.y < 0 ? -(1 + (1 - k) * 1.6) : 1 + (1 - k) * 1.6; },
    /** 0 = normal, 1 = blown inside out (the cone points down) */
    setFlip(v: number) { const s = Math.abs(canopy.scale.y) || 1; canopy.scale.y = s * (1 - 2 * Math.max(0, Math.min(1, v))); },
  };
};
