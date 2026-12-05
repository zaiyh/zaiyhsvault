// A blocky pig (added 2026-12-05 for "knights": the pigs in the pen Sir Bruno lands in).
// Same interface as the dog and the human Avatar (root, setPose, setExpression, makeSilhouette, handAnchor), so an actor
// can be a pig: walking (a trot from the walk clip), path, lift and look all work. Cast entry: { "species": "pig", ... }.
// Units are studs, feet at y = 0, facing +Z. About 2.4 studs tall and 3 long (size 1). Pose channels as on the dog:
// front legs = shoulderPitch, back legs = hipPitch, headPitch / headYaw, rootY, "tail" (degrees) and "jaw" (0..1, a squeal).
import * as THREE from "three";
import type { PigDef } from "../../schema/cast";
import type { Pose } from "../anim/clips";
import { faceKey, type FaceOpts } from "./faces";
import { applySilhouette, shadowEyes, type SilhouetteOpts } from "./silhouette";
import { dogFace } from "./dog";

const d2r = Math.PI / 180;
const mat = (color: string, rough = 0.85) => new THREE.MeshStandardMaterial({ color, roughness: rough });
const shade = (hex: string, k: number) => new THREE.Color(hex).multiplyScalar(k).getStyle();

export class Pig {
  readonly root = new THREE.Group();
  private body = new THREE.Group();
  private head = new THREE.Group();
  private jaw = new THREE.Group();
  private tail = new THREE.Group();
  private legs: Record<"FL" | "FR" | "BL" | "BR", THREE.Group>;
  private faceMesh: THREE.Mesh;
  private faceMat: THREE.MeshStandardMaterial;
  private expression = "";
  private sil: { o: SilhouetteOpts; mat: THREE.MeshBasicMaterial } | null = null;

  constructor(readonly def: PigDef, expression = "neutralTalk") {
    const skin = mat(def.skin), snoutM = mat(shade(def.skin, 0.82)), dark = mat("#3a1e22"), spot = def.spots ? mat(def.spots) : null;
    const mud = def.mud ? mat(def.mud, 1) : null;
    const B = (p: THREE.Object3D, w: number, h: number, d: number, m: THREE.Material, x: number, y: number, z: number) => {
      const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; p.add(o); return o;
    };
    this.root.add(this.body);
    this.root.scale.setScalar(def.size ?? 1);
    // a fat barrel of a body, slightly rounder at the middle
    B(this.body, 1.5, 1.25, 2.4, skin, 0, 1.25, 0);
    B(this.body, 1.62, 1.05, 1.6, skin, 0, 1.22, 0);
    if (spot) { B(this.body, 0.03, 0.6, 0.7, spot, 0.82, 1.4, -0.3); B(this.body, 0.03, 0.45, 0.5, spot, -0.82, 1.2, 0.4); B(this.body, 0.6, 0.03, 0.6, spot, 0.2, 1.88, -0.6); }
    // short legs from y 0.7; little dark trotters
    const leg = (x: number, z: number) => {
      const g = new THREE.Group(); g.position.set(x, 0.72, z);
      B(g, 0.42, 0.62, 0.42, skin, 0, -0.31, 0); B(g, 0.44, 0.14, 0.46, dark, 0, -0.65, 0.02);
      if (mud) B(g, 0.46, 0.34, 0.46, mud, 0, -0.5, 0);
      this.body.add(g); return g;
    };
    this.legs = { FL: leg(0.44, 0.8), FR: leg(-0.44, 0.8), BL: leg(0.44, -0.8), BR: leg(-0.44, -0.8) };
    // head: pivot at the front of the body
    this.head.position.set(0, 1.3, 1.2);
    this.body.add(this.head);
    B(this.head, 1.2, 1.05, 0.7, skin, 0, 0.15, 0.25);
    this.faceMat = new THREE.MeshStandardMaterial({ roughness: 0.85 });
    this.faceMesh = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 0.7), this.faceMat);
    this.faceMesh.position.set(0, 0.38, 0.601);
    this.head.add(this.faceMesh);
    // the flat round snout with two nostrils, and a jaw that drops for a squeal
    const sn = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.32, 0.26, 18), snoutM);
    sn.rotation.x = Math.PI / 2; sn.position.set(0, 0.0, 0.72); sn.castShadow = true; this.head.add(sn);
    for (const sx of [-1, 1]) B(this.head, 0.09, 0.14, 0.04, dark, sx * 0.11, 0.0, 0.86);
    this.jaw.position.set(0, -0.3, 0.45);
    B(this.jaw, 0.7, 0.12, 0.3, skin, 0, 0, 0.05);
    B(this.jaw, 0.5, 0.04, 0.24, mat("#b84a5a"), 0, 0.07, 0.05);
    this.head.add(this.jaw);
    // floppy triangular ears falling forward over the brow corners
    for (const sx of [-1, 1]) {
      const e = new THREE.Mesh(new THREE.ConeGeometry(0.26, 0.5, 3), skin);
      e.position.set(sx * 0.46, 0.78, 0.4); e.rotation.set(1.2, 0, sx * -0.35); e.castShadow = true; this.head.add(e);
    }
    if (mud) { B(this.body, 0.04, 0.4, 0.8, mud, 0.8, 0.85, 0.6); B(this.body, 0.04, 0.35, 0.6, mud, -0.8, 0.8, -0.7); }
    // a curly tail: a small torus coil at the top of the rump
    this.tail.position.set(0, 1.6, -1.22);
    const t = new THREE.Mesh(new THREE.TorusGeometry(0.13, 0.05, 6, 12, Math.PI * 1.7), skin);
    t.position.set(0, 0.1, -0.12); t.rotation.y = Math.PI / 2; t.castShadow = true; this.tail.add(t);
    this.body.add(this.tail);
    this.setExpression(expression);
  }

  showOnlyHead() { for (const c of this.body.children) c.visible = c === this.head; }

  makeSilhouette(o: SilhouetteOpts) {
    this.sil = { o, mat: applySilhouette(this.root, this.faceMesh, o) };
    this.expression = "";
    return this;
  }

  setExpression(name: string, opts?: FaceOpts) {
    const key = faceKey(name, opts);
    if (key === this.expression) return;
    this.expression = key;
    const shape = shadowEyes(name, opts), look = opts?.look ?? [0, 0];
    if (this.sil) {
      const { o, mat } = this.sil;
      mat.map = dogFace(o.color ?? "#0a0b12", o.eyeColor ?? "#f3efe2", shape, look, true);
      mat.needsUpdate = true;
      return;
    }
    this.faceMat.map = dogFace(this.def.skin, "#1a1410", shape, look, false);
    this.faceMat.needsUpdate = true;
  }

  setPose(p: Pose) {
    const v = (k: string) => p[k] ?? 0;
    this.legs.FL.rotation.x = -v("L.shoulderPitch") * d2r * 0.7;
    this.legs.FR.rotation.x = -v("R.shoulderPitch") * d2r * 0.7;
    this.legs.BL.rotation.x = -v("L.hipPitch") * d2r * 0.9;
    this.legs.BR.rotation.x = -v("R.hipPitch") * d2r * 0.9;
    this.head.rotation.set(v("headPitch") * d2r, v("headYaw") * d2r, v("headRoll") * d2r, "YXZ");
    this.tail.rotation.z = v("tail") * d2r;
    this.jaw.rotation.x = Math.min(1, Math.max(0, v("jaw"))) * 0.5;
    this.body.position.y = v("rootY");
  }

  /** where a carried thing goes: in the mouth */
  handAnchor(_s: "L" | "R") {
    const a = new THREE.Object3D();
    a.position.set(0, -0.2, 0.8);
    this.head.add(a);
    return a;
  }
}
