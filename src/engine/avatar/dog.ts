// A blocky dog (added 2026-12-04 for "shadows": Mrs. Odell's dog and the dog shadow that jumps back onto it).
// It has the same interface as the human Avatar (root, setPose, setExpression, makeSilhouette, handAnchor), so an actor
// can be a dog: walking, following, mimic, silhouette, lift and path all work. Cast entry: { "species": "dog", ... }.
// Units are studs, feet at y = 0, facing +Z. About 2.7 studs tall at the ears and 3.3 long with the tail (size 1).
// Pose channels: the human walk drives the legs (front legs = shoulderPitch, back legs = hipPitch, so the walk clip's
// diagonal pairs give a trot), headPitch / headYaw / rootY work as on people, "tail" (degrees, a wag) and "jaw" (0..1).
import * as THREE from "three";
import type { DogDef } from "../../schema/cast";
import type { Pose } from "../anim/clips";
import { faceKey, type FaceOpts } from "./faces";
import { applySilhouette, shadowEyes, type SilhouetteOpts } from "./silhouette";

const d2r = Math.PI / 180;
const mat = (color: string) => new THREE.MeshStandardMaterial({ color, roughness: 0.9 });
type EyeShape = ReturnType<typeof shadowEyes>;

/** the dog's face plate: fur, two eyes with a shine, brows for angry and sad. Also used for its shadow (eyes pale) */
const faceCache = new Map<string, THREE.CanvasTexture>();
export const dogFace = (fur: string, eye: string, shape: EyeShape, look: [number, number], shadow: boolean) => {
  const key = [fur, eye, shape, look.join(","), shadow].join("|");
  let t = faceCache.get(key);
  if (t) return t;
  const S = 256, c = document.createElement("canvas");
  c.width = c.height = S;
  const g = c.getContext("2d")!;
  g.fillStyle = fur; g.fillRect(0, 0, S, S);
  const dx = look[0] * S * 1.4, dy = look[1] * S * 1.4;
  for (const side of [-1, 1]) {
    const cx = S / 2 + side * S * 0.24 + dx, cy = S * 0.46 + dy, r = S * 0.1;
    g.fillStyle = eye; g.strokeStyle = eye; g.lineCap = "round"; g.lineWidth = S * 0.045;
    if (shape === "arcs") { g.beginPath(); g.arc(cx, cy + r * 0.5, r, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); continue; }
    if (shape === "line") { g.beginPath(); g.moveTo(cx - r, cy); g.lineTo(cx + r, cy); g.stroke(); continue; }
    const rr = shape === "wide" ? r * 1.25 : r;
    g.beginPath(); g.ellipse(cx, cy, rr * 0.9, rr, 0, 0, Math.PI * 2); g.fill();
    if (!shadow) { g.fillStyle = "#ffffff"; g.beginPath(); g.arc(cx - rr * 0.3, cy - rr * 0.35, rr * 0.28, 0, Math.PI * 2); g.fill(); }
    if (shape === "half") { g.fillStyle = fur; g.fillRect(cx - rr, cy - rr * 1.1, rr * 2, rr); }
    if (shape === "angry" || shape === "sad") {
      const inner = shape === "angry" ? 1 : -1;
      g.fillStyle = fur; g.beginPath();
      g.moveTo(cx - side * inner * rr * 1.4, cy - rr * 1.3); g.lineTo(cx - side * inner * rr * 1.4, cy - rr * 0.1); g.lineTo(cx + side * inner * rr * 1.4, cy - rr * 1.3);
      g.closePath(); g.fill();
    }
    if (shape === "tear" && !shadow) { g.fillStyle = "#8ac8f0"; g.beginPath(); g.ellipse(cx, cy + r * 1.6, r * 0.25, r * 0.4, 0, 0, Math.PI * 2); g.fill(); }
  }
  t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  faceCache.set(key, t);
  return t;
};

export class Dog {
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

  constructor(readonly def: DogDef, expression = "neutralTalk") {
    const fur = mat(def.fur), fur2 = mat(def.fur2 ?? new THREE.Color(def.fur).multiplyScalar(0.7).getStyle()), dark = mat("#1a1414");
    const B = (p: THREE.Object3D, w: number, h: number, d: number, m: THREE.Material, x: number, y: number, z: number) => {
      const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; p.add(o); return o;
    };
    this.root.add(this.body);
    this.root.scale.setScalar(def.size ?? 1);
    // body, with a lighter chest at the front
    B(this.body, 0.95, 0.85, 2.3, fur, 0, 1.36, 0);
    B(this.body, 0.8, 0.55, 0.12, fur2, 0, 1.3, 1.16);
    // legs hang from hips and shoulders at y 1.0; paws in the second colour
    const leg = (x: number, z: number) => {
      const g = new THREE.Group(); g.position.set(x, 1.0, z);
      B(g, 0.4, 0.86, 0.4, fur, 0, -0.43, 0); B(g, 0.42, 0.14, 0.46, fur2, 0, -0.93, 0.02);
      this.body.add(g); return g;
    };
    this.legs = { FL: leg(0.3, 0.82), FR: leg(-0.3, 0.82), BL: leg(0.3, -0.82), BR: leg(-0.3, -0.82) };
    // head: pivot at the top front of the body
    this.head.position.set(0, 1.62, 1.02);
    this.body.add(this.head);
    B(this.head, 0.9, 0.82, 0.8, fur, 0, 0.42, 0.22);
    // face plate on the front of the head (the drawn eyes live here)
    this.faceMat = new THREE.MeshStandardMaterial({ roughness: 0.85 });
    this.faceMesh = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 0.82), this.faceMat);
    this.faceMesh.position.set(0, 0.42, 0.621);
    this.head.add(this.faceMesh);
    // snout, nose, and a jaw that opens for a bark
    B(this.head, 0.5, 0.3, 0.46, fur2, 0, 0.2, 0.84);
    B(this.head, 0.2, 0.14, 0.1, dark, 0, 0.32, 1.08);
    this.jaw.position.set(0, 0.06, 0.62);
    B(this.jaw, 0.44, 0.1, 0.42, fur2, 0, 0, 0.2);
    B(this.jaw, 0.3, 0.04, 0.3, mat("#c85a6a"), 0, 0.06, 0.2);
    this.head.add(this.jaw);
    // ears: floppy (hang at the sides) or pricked (stand up)
    for (const sx of [-1, 1]) {
      if ((def.ears ?? "flop") === "flop") {
        const e = B(this.head, 0.14, 0.56, 0.36, fur2, sx * 0.5, 0.42, 0.12);
        e.rotation.z = sx * 0.18;
      } else {
        const e = new THREE.Mesh(new THREE.ConeGeometry(0.2, 0.42, 4), fur2);
        e.position.set(sx * 0.28, 0.98, 0.12); e.rotation.y = Math.PI / 4; e.castShadow = true; this.head.add(e);
      }
    }
    // collar with a tag
    if (def.collar) {
      B(this.head, 0.98, 0.14, 0.88, mat(def.collar), 0, 0.02, 0.18);
      const tag = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.08, 0.03, 10), new THREE.MeshStandardMaterial({ color: "#e8c040", metalness: 0.6, roughness: 0.35 }));
      tag.rotation.x = Math.PI / 2; tag.position.set(0, -0.1, 0.63); this.head.add(tag);
    }
    // tail: pivot at the back top, points up and back; "tail" wags it side to side
    this.tail.position.set(0, 1.68, -1.12);
    const t = B(this.tail, 0.16, 0.16, 0.7, fur, 0, 0.22, -0.26);
    t.rotation.x = -0.75;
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
    this.faceMat.map = dogFace(this.def.fur, "#1a1410", shape, look, false);
    this.faceMat.needsUpdate = true;
  }

  setPose(p: Pose) {
    const v = (k: string) => p[k] ?? 0;
    this.legs.FL.rotation.x = -v("L.shoulderPitch") * d2r * 0.8;
    this.legs.FR.rotation.x = -v("R.shoulderPitch") * d2r * 0.8;
    this.legs.BL.rotation.x = -v("L.hipPitch") * d2r;
    this.legs.BR.rotation.x = -v("R.hipPitch") * d2r;
    this.head.rotation.set(v("headPitch") * d2r, v("headYaw") * d2r, v("headRoll") * d2r, "YXZ");
    this.tail.rotation.y = v("tail") * d2r;
    this.jaw.rotation.x = Math.min(1, Math.max(0, v("jaw"))) * 0.55;
    this.body.position.y = v("rootY");
  }

  /** where a carried thing goes: in the mouth */
  handAnchor(_s: "L" | "R") {
    const a = new THREE.Object3D();
    a.position.set(0, 0.1, 1.0);
    this.head.add(a);
    return a;
  }
}
