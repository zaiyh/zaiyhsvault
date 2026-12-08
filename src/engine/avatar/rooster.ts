// A blocky rooster (added 2026-12-08 for "sunrise": the town's roosters that wait for the first note, give up on day
// three and crow when the sun clears the hill). Same interface as the pig and the dog (root, setPose, setExpression,
// makeSilhouette, handAnchor), so an actor can be a rooster: walk (a strut from the walk clip), path, lift and look work.
// Cast entry: { "species": "rooster", "feathers": "#c8501e", "tail": "#1a3a2a", "comb": "#d8201e", "size": 1 }.
// Units are studs, feet at y = 0, facing +Z. About 2.3 studs tall to the comb (size 1): toy-sized so it reads beside a
// 5-stud person. Pose channels: legs = L/R.hipPitch, wings = L/R.shoulderPitch (a flap), headPitch / headYaw / headRoll,
// rootY, "tail" (degrees, fans it up) and "jaw" (0..1, the beak opens: a crow). Crow = headPitch -35 + jaw 1.
import * as THREE from "three";
import type { RoosterDef } from "../../schema/cast";
import type { Pose } from "../anim/clips";
import { faceKey, type FaceOpts } from "./faces";
import { applySilhouette, shadowEyes, type SilhouetteOpts } from "./silhouette";
import { dogFace } from "./dog";

const d2r = Math.PI / 180;
const mat = (color: string, rough = 0.8) => new THREE.MeshStandardMaterial({ color, roughness: rough });
const shade = (hex: string, k: number) => "#" + new THREE.Color(hex).multiplyScalar(k).getHexString();

export class Rooster {
  readonly root = new THREE.Group();
  private body = new THREE.Group();
  private head = new THREE.Group();
  private beakLow = new THREE.Group();
  private tail = new THREE.Group();
  private legs: Record<"L" | "R", THREE.Group>;
  private wings: Record<"L" | "R", THREE.Group>;
  private faceMesh: THREE.Mesh;
  private faceMat: THREE.MeshStandardMaterial;
  private expression = "";
  private sil: { o: SilhouetteOpts; mat: THREE.MeshBasicMaterial } | null = null;

  constructor(readonly def: RoosterDef, expression = "neutralTalk") {
    const fe = mat(def.feathers), fe2 = mat(def.neck ?? shade(def.feathers, 1.25)), tailM = mat(def.tail ?? "#1a3a2a", 0.4);
    const comb = mat(def.comb ?? "#d8201e", 0.55), beakM = mat("#f2b830", 0.5), legM = mat("#e8a030", 0.6), wingM = mat(shade(def.feathers, 0.78));
    const B = (p: THREE.Object3D, w: number, h: number, d: number, m: THREE.Material, x: number, y: number, z: number, rx = 0) => {
      const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y, z); o.rotation.x = rx; o.castShadow = o.receiveShadow = true; p.add(o); return o;
    };
    this.root.add(this.body);
    this.root.scale.setScalar(def.size ?? 1);
    // a plump body tipped up at the chest, a fluffy breast
    B(this.body, 1.0, 0.95, 1.45, fe, 0, 1.25, -0.05, -0.18);
    const breast = new THREE.Mesh(new THREE.SphereGeometry(0.5, 12, 8), mat(shade(def.feathers, 0.7)));
    breast.scale.set(0.95, 0.95, 0.75); breast.position.set(0, 1.25, 0.5); breast.castShadow = true; this.body.add(breast);
    const rump = new THREE.Mesh(new THREE.SphereGeometry(0.52, 12, 8), fe); rump.scale.set(0.95, 0.85, 1); rump.position.set(0, 1.35, -0.6); rump.castShadow = true; this.body.add(rump);
    // thin orange legs with three toes
    const leg = (x: number) => {
      const g = new THREE.Group(); g.position.set(x, 0.8, 0);
      B(g, 0.14, 0.8, 0.14, legM, 0, -0.4, 0);
      for (const a of [-0.45, 0, 0.45]) { const t = B(g, 0.08, 0.06, 0.38, legM, Math.sin(a) * 0.12, -0.77, 0.15); t.rotation.y = a; }
      this.body.add(g); return g;
    };
    this.legs = { L: leg(0.24), R: leg(-0.24) };
    // folded wings on the sides, pivot at the shoulder
    const wing = (sx: number) => {
      const g = new THREE.Group(); g.position.set(sx * 0.52, 1.55, 0.3);
      B(g, 0.12, 0.6, 1.1, wingM, 0, -0.25, -0.35);
      this.body.add(g); return g;
    };
    this.wings = { L: wing(1), R: wing(-1) };
    // the head on a neck: pivot at the top of the breast
    this.head.position.set(0, 1.75, 0.6);
    this.body.add(this.head);
    B(this.head, 0.46, 0.6, 0.4, fe2, 0, -0.18, -0.1, 0.35);         // neck hackles
    B(this.head, 0.52, 0.5, 0.5, fe2, 0, 0.3, 0.05);                  // head
    this.faceMat = new THREE.MeshStandardMaterial({ roughness: 0.8 });
    this.faceMesh = new THREE.Mesh(new THREE.PlaneGeometry(0.5, 0.3), this.faceMat);
    this.faceMesh.position.set(0, 0.42, 0.302);
    this.head.add(this.faceMesh);
    // beak: upper half fixed, lower half on the jaw; a red comb on top and wattles below
    const up = new THREE.Mesh(new THREE.ConeGeometry(0.11, 0.3, 4), beakM); up.rotation.set(Math.PI / 2, Math.PI / 4, 0); up.scale.set(1.2, 1, 0.6); up.position.set(0, 0.27, 0.42); up.castShadow = true; this.head.add(up);
    this.beakLow.position.set(0, 0.22, 0.32); this.head.add(this.beakLow);
    const lo = new THREE.Mesh(new THREE.ConeGeometry(0.08, 0.2, 4), beakM); lo.rotation.set(Math.PI / 2, Math.PI / 4, 0); lo.scale.set(1.2, 1, 0.5); lo.position.set(0, 0, 0.08); this.beakLow.add(lo);
    for (let k = 0; k < 4; k++) B(this.head, 0.1, 0.2 + (k % 2) * 0.1, 0.13, comb, 0, 0.6 + (k % 2) * 0.05, 0.22 - k * 0.15);
    for (const sx of [-1, 1]) B(this.head, 0.09, 0.2, 0.1, comb, sx * 0.05, 0.02, 0.32);
    // a tall sickle tail: arching feathers fanned at the rump
    this.tail.position.set(0, 1.45, -0.72);
    for (let k = 0; k < 5; k++) {
      const f = new THREE.Mesh(new THREE.TorusGeometry(0.55 - k * 0.04, 0.06, 5, 10, Math.PI * 0.9), tailM);
      f.rotation.set(0, Math.PI / 2, 0); f.position.set((k - 2) * 0.09, 0.45, -0.1); f.rotation.z = (k - 2) * 0.08; f.castShadow = true; this.tail.add(f);
    }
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
    this.faceMat.map = dogFace(this.def.neck ?? shade(this.def.feathers, 1.25), "#1a1410", shape, look, false);
    this.faceMat.needsUpdate = true;
  }

  setPose(p: Pose) {
    const v = (k: string) => p[k] ?? 0;
    this.legs.L.rotation.x = -v("L.hipPitch") * d2r * 0.8;
    this.legs.R.rotation.x = -v("R.hipPitch") * d2r * 0.8;
    this.wings.L.rotation.z = Math.max(0, -v("L.shoulderPitch")) * d2r * 0.5;   // arms up = wings out
    this.wings.R.rotation.z = -Math.max(0, -v("R.shoulderPitch")) * d2r * 0.5;
    this.head.rotation.set(v("headPitch") * d2r, v("headYaw") * d2r, v("headRoll") * d2r, "YXZ");
    this.tail.rotation.x = -v("tail") * d2r * 0.5;
    this.beakLow.rotation.x = Math.min(1, Math.max(0, v("jaw"))) * 0.6;
    this.body.position.y = v("rootY");
  }

  /** where a carried thing goes: in the beak */
  handAnchor(_s: "L" | "R") {
    const a = new THREE.Object3D();
    a.position.set(0, 0.22, 0.5);
    this.head.add(a);
    return a;
  }
}
