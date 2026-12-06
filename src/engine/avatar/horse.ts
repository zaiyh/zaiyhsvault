// A blocky horse (added 2026-12-05 for "sheriff": Big Boots Bart's horse and the gang's horses).
// Same interface as the dog and the human Avatar (root, setPose, setExpression, makeSilhouette, handAnchor), so an actor
// can be a horse: walking (a trot from the walk clip), path, lift and look all work. Cast entry: { "species": "horse", ... }.
// Units are studs, hooves at y = 0, facing +Z. About 7.6 studs tall at the ears and 5.4 long (size 1), beside a 5.3-stud
// person. Pose channels as on the dog: front legs = shoulderPitch, back legs = hipPitch, headPitch / headYaw, rootY,
// "tail" (degrees, a swish) and "jaw" (0..1, a whinny). The face plate is the front of the forehead, as on the dog.
import * as THREE from "three";
import type { HorseDef } from "../../schema/cast";
import type { Pose } from "../anim/clips";
import { faceKey, type FaceOpts } from "./faces";
import { applySilhouette, shadowEyes, type SilhouetteOpts } from "./silhouette";
import { dogFace } from "./dog";
import { caparison } from "./knightGear";

const d2r = Math.PI / 180;
const mat = (color: string, rough = 0.85) => new THREE.MeshStandardMaterial({ color, roughness: rough });

export class Horse {
  readonly root = new THREE.Group();
  private body = new THREE.Group();
  private neck = new THREE.Group();
  private head = new THREE.Group();
  private jaw = new THREE.Group();
  private tail = new THREE.Group();
  private legs: Record<"FL" | "FR" | "BL" | "BR", THREE.Group>;
  private faceMesh: THREE.Mesh;
  private faceMat: THREE.MeshStandardMaterial;
  private expression = "";
  private sil: { o: SilhouetteOpts; mat: THREE.MeshBasicMaterial } | null = null;

  constructor(readonly def: HorseDef, expression = "neutralTalk") {
    const coat = mat(def.coat), mane = mat(def.mane ?? new THREE.Color(def.coat).multiplyScalar(0.45).getStyle(), 0.95);
    const muzzle = mat(def.muzzle ?? new THREE.Color(def.coat).multiplyScalar(0.75).getStyle()), hoof = mat("#2a2420", 0.6);
    const B = (p: THREE.Object3D, w: number, h: number, d: number, m: THREE.Material, x: number, y: number, z: number) => {
      const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; p.add(o); return o;
    };
    this.root.add(this.body);
    this.root.scale.setScalar(def.size ?? 1);
    // barrel of the body, a rounder chest and rump
    B(this.body, 1.55, 1.7, 4.0, coat, 0, 4.2, 0);
    B(this.body, 1.45, 1.5, 0.5, coat, 0, 4.25, 2.15);
    B(this.body, 1.5, 1.6, 0.5, coat, 0, 4.3, -2.15);
    if (def.blaze) B(this.body, 0.9, 0.9, 0.06, mat(def.blaze), 0, 4.2, 2.42); // chest patch
    // legs hang from y 3.6; white socks and dark hooves
    const leg = (x: number, z: number) => {
      const g = new THREE.Group(); g.position.set(x, 3.6, z);
      B(g, 0.52, 3.2, 0.52, coat, 0, -1.6, 0);
      if (def.socks) B(g, 0.56, 0.7, 0.56, mat(def.socks), 0, -2.95, 0);
      B(g, 0.6, 0.3, 0.66, hoof, 0, -3.45, 0.03);
      this.body.add(g); return g;
    };
    this.legs = { FL: leg(0.5, 1.6), FR: leg(-0.5, 1.6), BL: leg(0.5, -1.6), BR: leg(-0.5, -1.6) };
    // neck: pivot at the top of the chest, leaning forward; mane along its back
    this.neck.position.set(0, 4.7, 1.75);
    this.neck.rotation.x = 0.55;
    this.body.add(this.neck);
    B(this.neck, 0.95, 2.6, 1.15, coat, 0, 1.2, 0);
    B(this.neck, 0.4, 2.8, 0.35, mane, 0, 1.3, -0.7);
    // head: at the top of the neck, upright again; forehead block with the face plate, muzzle reaching forward
    this.head.position.set(0, 2.55, 0.1);
    this.head.rotation.x = -0.55;
    this.neck.add(this.head);
    B(this.head, 1.1, 1.15, 1.1, coat, 0, 0.35, 0.25);
    this.faceMat = new THREE.MeshStandardMaterial({ roughness: 0.85 });
    this.faceMesh = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 0.8), this.faceMat);
    this.faceMesh.position.set(0, 0.5, 0.805);
    this.head.add(this.faceMesh);
    B(this.head, 0.85, 0.75, 1.3, muzzle, 0, -0.05, 1.3);
    for (const sx of [-1, 1]) B(this.head, 0.1, 0.12, 0.1, mat("#1a1414"), sx * 0.22, 0.12, 1.96); // nostrils
    if (def.blaze) B(this.head, 0.28, 0.06, 1.2, mat(def.blaze), 0, 0.34, 1.15); // stripe down the nose
    this.jaw.position.set(0, -0.42, 0.9);
    B(this.jaw, 0.75, 0.16, 1.0, muzzle, 0, 0, 0.35);
    B(this.jaw, 0.5, 0.04, 0.7, mat("#c85a6a"), 0, 0.09, 0.4);
    this.head.add(this.jaw);
    for (const sx of [-1, 1]) {
      const e = new THREE.Mesh(new THREE.ConeGeometry(0.2, 0.55, 4), coat);
      e.position.set(sx * 0.35, 1.15, 0.1); e.rotation.set(-0.15, Math.PI / 4, sx * -0.15); e.castShadow = true; this.head.add(e);
    }
    B(this.head, 0.36, 0.4, 0.5, mane, 0, 0.98, 0.55); // forelock
    // tack: bridle and saddle with a blanket
    if (def.bridle) {
      const bm = mat(def.bridle, 0.7);
      B(this.head, 0.9, 0.1, 0.1, bm, 0, -0.05, 1.98 - 0.02); B(this.head, 1.16, 0.1, 0.1, bm, 0, 0.0, 0.8);
      for (const sx of [-1, 1]) B(this.head, 0.06, 0.1, 1.2, bm, sx * 0.44, -0.0, 1.35);
    }
    if (def.saddle) {
      B(this.body, 1.7, 0.12, 1.8, mat(def.saddle.blanket ?? "#8a2a22", 0.95), 0, 5.08, 0.1);
      B(this.body, 1.2, 0.35, 1.4, mat(def.saddle.color, 0.6), 0, 5.3, 0.1);
      B(this.body, 0.4, 0.5, 0.3, mat(def.saddle.color, 0.6), 0, 5.55, 0.75); // horn
      for (const sx of [-1, 1]) B(this.body, 0.08, 1.4, 0.35, mat(def.saddle.color, 0.6), sx * 0.86, 4.5, 0.1); // stirrup straps
    }
    if (def.caparison) caparison(def.caparison, this.body, this.head, this.neck);
    if (def.pony) { // a tubby pony: a rounder belly, a shaggy fringe over the eyes' top and a thick mane
      B(this.body, 1.85, 1.2, 3.3, coat, 0, 3.75, 0);
      B(this.head, 0.9, 0.3, 0.4, mane, 0, 0.92, 0.7);
      B(this.neck, 0.55, 2.8, 0.5, mane, 0, 1.3, -0.62);
    }
    // tail: pivot at the top of the rump, hanging down and back; "tail" swishes it
    this.tail.position.set(0, 4.85, -2.42);
    const t = B(this.tail, 0.42, 2.8, 0.4, mane, 0, -1.3, -0.25); t.rotation.x = 0.2;
    this.body.add(this.tail);
    this.setExpression(expression);
  }

  showOnlyHead() { for (const c of this.body.children) c.visible = c === this.neck; }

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
    this.faceMat.map = dogFace(this.def.coat, "#1a1410", shape, look, false);
    this.faceMat.needsUpdate = true;
  }

  setPose(p: Pose) {
    const v = (k: string) => p[k] ?? 0;
    this.legs.FL.rotation.x = -v("L.shoulderPitch") * d2r * 0.6;
    this.legs.FR.rotation.x = -v("R.shoulderPitch") * d2r * 0.6;
    this.legs.BL.rotation.x = -v("L.hipPitch") * d2r * 0.8;
    this.legs.BR.rotation.x = -v("R.hipPitch") * d2r * 0.8;
    this.neck.rotation.x = 0.55 + v("headPitch") * d2r * 0.5;
    this.head.rotation.set(-0.55 + v("headPitch") * d2r * 0.5, v("headYaw") * d2r, v("headRoll") * d2r, "YXZ");
    this.tail.rotation.z = v("tail") * d2r * 0.5;
    this.jaw.rotation.x = Math.min(1, Math.max(0, v("jaw"))) * 0.45;
    this.body.position.y = v("rootY");
  }

  /** where a carried thing goes: in the mouth */
  handAnchor(_s: "L" | "R") {
    const a = new THREE.Object3D();
    a.position.set(0, -0.3, 1.9);
    this.head.add(a);
    return a;
  }
}
