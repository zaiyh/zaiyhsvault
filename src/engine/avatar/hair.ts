// Plain hats worn as a hair style (rainHat, beanie, cap, capBack, bentBrimHat) and bald. Every other style is flowing hair
// built from smooth tapered locks in flowStyles.ts (2026-12-08); the old faceted block styles were replaced there under the
// same names. Head: radius 0.6, height 1.2, origin at the chin.
import * as THREE from "three";

import { HAIR_STYLES } from "../../schema/cast";
import { hairUnderHat } from "./flowStyles";
export type HairStyle = (typeof HAIR_STYLES)[number];

const cap = (r: number, h: number, seg = 9) => {
  // faceted dome covering the top of the head
  const g = new THREE.SphereGeometry(r, seg, 4, 0, Math.PI * 2, 0, Math.PI / 2);
  g.scale(1, h / r, 1);
  return g;
};
const add = (grp: THREE.Group, geo: THREE.BufferGeometry, mat: THREE.Material, p: [number, number, number], rot: [number, number, number] = [0, 0, 0], s: [number, number, number] = [1, 1, 1]) => {
  const m = new THREE.Mesh(geo, mat);
  m.position.set(...p); m.rotation.set(...rot); m.scale.set(...s);
  m.castShadow = true;
  grp.add(m);
  return m;
};

export const buildHair = (style: HairStyle, color: string) => {
  const grp = new THREE.Group();
  if (style === "bald") return grp;
  const mat = new THREE.MeshStandardMaterial({ color, roughness: 0.75, flatShading: true });
  const R = 0.66;
  switch (style) {
    case "rainHat": // a domed hat with a wide brim, lower at the back
      mat.flatShading = false;
      add(grp, cap(R + 0.04, 0.6, 20), mat, [0, 0.8, 0]);
      add(grp, new THREE.CylinderGeometry(R + 0.42, R + 0.5, 0.09, 24), mat, [0, 0.82, -0.06], [-0.12, 0, 0]);
      break;
    // ------------------------------------------------ added 2026-12-03: chunky, layered styles
    case "cap": case "capBack": { // baseball cap (colour = the cap), short hair showing at the sides and back
      const back = style === "capBack" ? Math.PI : 0;
      const capM = new THREE.MeshStandardMaterial({ color, roughness: 0.7 });
      const hairM = new THREE.MeshStandardMaterial({ color: "#2e221a", roughness: 0.8, flatShading: true });
      add(grp, cap(R + 0.04, 0.5, 20), capM, [0, 0.88, 0]);
      add(grp, new THREE.CylinderGeometry(R + 0.05, R + 0.05, 0.12, 20), new THREE.MeshStandardMaterial({ color: new THREE.Color(color).multiplyScalar(0.8), roughness: 0.7 }), [0, 0.9, 0]);
      const brim = new THREE.Group(); brim.rotation.y = back; grp.add(brim);
      add(brim as THREE.Group, new THREE.CylinderGeometry(0.5, 0.5, 0.06, 20, 1, false, -Math.PI / 2, Math.PI), new THREE.MeshStandardMaterial({ color: new THREE.Color(color).multiplyScalar(0.85), roughness: 0.7 }), [0, 0.92, 0.55], [0.12, 0, 0], [1.1, 1, 1]);
      add(grp, new THREE.SphereGeometry(0.07, 8, 6), capM, [0, 1.38, 0]);
      grp.add(hairUnderHat("#" + hairM.color.getHexString(), style === "capBack")); // flowing hair at the nape (2026-12-08)
      break;
    }
    case "bentBrimHat": { // added 2026-12-04 (shadows): a felt hat sitting on the brow, its brim bent down at the front
      // The hat is built around the head, never through it: the head is radius 0.6 up to y 0.92, then rounds to 0.32 at
      // y 1.2. The crown is wider than the head at its base, the brim is a ring starting outside the head, and the front
      // half tilts down about the side-to-side axis, which keeps its inner edge outside the face.
      const hatM = new THREE.MeshStandardMaterial({ color, roughness: 0.85 });
      const band = new THREE.MeshStandardMaterial({ color: new THREE.Color(color).multiplyScalar(0.45), roughness: 0.7 });
      const brimM = new THREE.MeshStandardMaterial({ color: new THREE.Color(color).multiplyScalar(0.9), roughness: 0.85, side: THREE.DoubleSide });
      const hairM = new THREE.MeshStandardMaterial({ color: "#2e221a", roughness: 0.8, flatShading: true });
      grp.add(hairUnderHat("#" + hairM.color.getHexString()));                                                          // hair at the nape
      const Y = 0.98;                                                                                          // brow line
      add(grp, new THREE.CylinderGeometry(0.6, 0.68, 0.66, 24), hatM, [0, Y + 0.33, 0]);                      // crown
      add(grp, new THREE.BoxGeometry(0.42, 0.1, 0.95), band, [0, Y + 0.64, 0]);                                // the pinch on top
      add(grp, new THREE.CylinderGeometry(0.69, 0.69, 0.16, 24), band, [0, Y + 0.09, 0]);                     // band
      const ring = (a0: number) => new THREE.LatheGeometry([new THREE.Vector2(0.66, 0), new THREE.Vector2(1.12, 0), new THREE.Vector2(1.12, 0.05), new THREE.Vector2(0.66, 0.05)], 16, a0, Math.PI);
      add(grp, ring(Math.PI * 0.5), brimM, [0, Y, 0]);                                                        // back half, flat
      const bent = new THREE.Group(); bent.position.set(0, Y, 0); bent.rotation.set(0.22, 0, 0); grp.add(bent);
      add(bent, ring(-Math.PI * 0.5), brimM, [0, 0, 0]);                                                      // front half, drooping
      break;
    }
    case "beanie": // H11
      mat.flatShading = false;
      add(grp, cap(R + 0.03, 0.62, 20), mat, [0, 0.78, 0]);
      add(grp, new THREE.CylinderGeometry(R + 0.06, R + 0.06, 0.2, 20), mat, [0, 0.82, 0]);
      break;
  }
  return grp;
};
