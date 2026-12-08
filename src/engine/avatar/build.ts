// The blocky avatar: six rigid parts, measured on the reference (reconstruction report B, section 1).
// Units are studs. Feet at y = 0, facing +Z. "L" = the left of the character = +X.
//   legs 1x2x1 (y 0..2), torso 2x2x1 (y 2..4), arms 1x2x1 hanging from the torso top corners,
//   head = rounded cylinder r 0.6, 1.2 tall, sitting on the torso with no neck. Box edges are hard (no bevel).
import * as THREE from "three";
import type { CharacterDef } from "../../schema/cast";
import type { Pose } from "../anim/clips";
import { faceKey, type FaceOpts } from "./faces";
import { buildHair } from "./hair";
import { BODY_W } from "./body";
import { buildFlowHair, isFlowStyle } from "./flowStyles";
import { buildHeadJewelry, buildTorsoJewelry } from "./jewelry";
import { armSide, headTexture, legSide, sleeveBase, torsoFront, torsoSide } from "./outfits";
import { applySilhouette, shadowEyes, shadowHeadTexture, type SilhouetteOpts } from "./silhouette";
import { buildArmGear, buildBodyGear, buildHeadGear, buildLegGear, buildSkirt, hoodUp } from "./gear";

const HEAD_PROFILE: [number, number][] = [[0, 0], [0.36, 0], [0.52, 0.06], [0.59, 0.18], [0.6, 0.3], [0.6, 0.92], [0.57, 1.06], [0.48, 1.16], [0.32, 1.2], [0, 1.2]];
let HEAD: THREE.BufferGeometry | null = null;
export const headGeometry = () => {
  if (HEAD) return HEAD;
  // phiStart = -PI puts u = 0.5 at the front (+Z); v is remapped to be linear in height
  HEAD = new THREE.LatheGeometry(HEAD_PROFILE.map(([r, y]) => new THREE.Vector2(r, y)), 40, -Math.PI, Math.PI * 2);
  const pos = HEAD.getAttribute("position"), uv = HEAD.getAttribute("uv");
  for (let i = 0; i < uv.count; i++) uv.setY(i, pos.getY(i) / 1.2);
  HEAD.computeVertexNormals();
  return HEAD;
};
const LIMB = new THREE.BoxGeometry(1, 2, 1);
const LEG = new THREE.BoxGeometry(0.975, 2, 1); // the two legs touch; a hairline gap reads as the seam
const TORSO = new THREE.BoxGeometry(2, 2, 1);
const ROUGH = 0.85; // avatars are matte: no visible specular in the reference
const baseMat = (o: THREE.MeshStandardMaterialParameters) => new THREE.MeshStandardMaterial({ roughness: ROUGH, metalness: 0, ...o });
const d2r = Math.PI / 180;

export class Avatar {
  readonly root = new THREE.Group(); // place and yaw this
  private lean = new THREE.Group(); // torsoPitch + rootY
  private head = new THREE.Group();
  private shoulder: Record<"L" | "R", THREE.Group> = { L: new THREE.Group(), R: new THREE.Group() };
  private hip: Record<"L" | "R", THREE.Group> = { L: new THREE.Group(), R: new THREE.Group() };
  private headMat: THREE.MeshStandardMaterial;
  private headMesh!: THREE.Mesh;
  private expression = "";
  private limbs!: Record<"armM" | "armIn" | "armOut" | "legM" | "legIn" | "legOut", THREE.MeshPhysicalMaterial> & { hand: THREE.Material };
  private bodySkin = "";
  /** set by makeSilhouette: the avatar is drawn as a living shadow */
  private sil: { o: SilhouetteOpts; mat: THREE.MeshBasicMaterial } | null = null;

  constructor(readonly def: CharacterDef, expression = "neutralTalk") {
    const { skin, outfit } = def;
    this.root.add(this.lean);
    const shadow = (m: THREE.Mesh) => { m.castShadow = true; m.receiveShadow = true; return m; };

    // torso material order: +x, -x, +y, -y, +z (front), -z
    const detail = outfit.detail !== false;
    // gloss (final-circle, the gold player): a shinier skin and outfit with a little metal in it
    const gl = def.gloss ?? 0, mat = (o: THREE.MeshStandardMaterialParameters) => baseMat({ ...o, ...(gl ? { roughness: ROUGH - 0.55 * gl, metalness: 0.35 * gl } : {}) });
    // cloth (2026-12-06, pig-pet: "better lighting and shading on the clothing", zaiyh): the print doubles as a bump map, so
    // folds, seams, knit and quilting catch the key light, plus a soft fabric sheen at grazing angles. tint < white darkens a
    // face that sits in another body part's shadow (the inner sides of arms and legs)
    const cloth = (map: THREE.Texture | null, color?: string, tint = "#ffffff") => {
      const m = new THREE.MeshPhysicalMaterial({ roughness: gl ? ROUGH - 0.55 * gl : ROUGH, metalness: gl ? 0.35 * gl : 0,
        sheen: detail ? 0.3 : 0, sheenRoughness: 0.6, sheenColor: new THREE.Color("#6a6a6a"), color: tint }); // a white sheen at 0.45 washed colours to pastel
      if (map) { m.map = map; if (detail) { m.bumpMap = map; m.bumpScale = 3; } } else if (color) m.color.set(color).multiply(new THREE.Color(tint));
      return m;
    };
    const IN = "#c4c0bc"; // ambient occlusion on the hidden inner sides
    const side = cloth(torsoSide(outfit.torso, detail)), top = cloth(null, outfit.torso.color), under = cloth(null, outfit.torso.color, "#8a8680");
    const torso = shadow(new THREE.Mesh(TORSO, [side, side, top, under, cloth(torsoFront(outfit.torso, detail)), side]));
    torso.position.y = 3;
    // skinnier bodies (2026-12-08): the torso and everything worn on it sit in a group narrowed by BODY_W in x and z
    const body = new THREE.Group(); body.scale.set(BODY_W, 1, BODY_W); this.lean.add(body);
    body.add(torso);

    const armM = cloth(armSide(outfit, skin)), armIn = cloth(armSide(outfit, skin), undefined, IN), armTop = cloth(null, outfit.sleeves?.color ?? sleeveBase(outfit.torso)), hand = mat({ color: skin });
    const legM = cloth(legSide(outfit, skin)), legIn = cloth(legSide(outfit, skin), undefined, IN), legTop = cloth(null, outfit.legs.color), sole = mat({ color: outfit.legs.shoes ?? "#0c0a0e" });
    // the outer face of each limb can differ (track stripes, a sleeve pocket)
    const armOut = cloth(armSide(outfit, skin, true)), legOut = cloth(legSide(outfit, skin, true));
    this.limbs = { armM, armIn, armOut, legM, legIn, legOut, hand };
    for (const s of ["L", "R"] as const) {
      const sx = s === "L" ? 1 : -1;
      // shoulder pivot at the top corner of the torso; the arm box hangs outside it
      this.shoulder[s].position.set(sx * BODY_W, 4, 0);
      this.shoulder[s].rotation.order = "ZXY";
      // the arm and its gear are narrowed inside the shoulder pivot (scaled in the arm's own frame, so swings stay rigid)
      const armG = new THREE.Group(); armG.scale.set(BODY_W, 1, BODY_W); this.shoulder[s].add(armG);
      const arm = shadow(new THREE.Mesh(LIMB, [sx > 0 ? armOut : armIn, sx > 0 ? armIn : armOut, armTop, hand, armM, armM]));
      arm.position.set(sx * 0.5, -1, 0);
      armG.add(arm);
      const ag = buildArmGear(def, s); ag.position.set(sx * 0.5, -1, 0); armG.add(ag);
      this.lean.add(this.shoulder[s]);
      this.hip[s].position.set(sx * 0.5 * BODY_W, 2, 0);
      const legG = new THREE.Group(); legG.scale.set(BODY_W, 1, BODY_W); this.hip[s].add(legG);
      const leg = shadow(new THREE.Mesh(LEG, [sx > 0 ? legOut : legIn, sx > 0 ? legIn : legOut, legTop, sole, legM, legM]));
      leg.position.y = -1;
      legG.add(leg);
      legG.add(buildLegGear(def, s));
      this.lean.add(this.hip[s]);
    }

    this.head.position.set(0, 3.96, 0);
    this.headMat = mat({ roughness: 0.7 });
    this.headMesh = shadow(new THREE.Mesh(headGeometry(), this.headMat));
    this.head.add(this.headMesh);
    if (!hoodUp(def) && !def.gear?.knightHelmet) { // a knight's helm covers all the hair
      const hatted = !!(def.gear?.cowboyHat || def.gear?.bowler || def.gear?.bonnet || def.gear?.tricorn || def.gear?.bicorne || def.gear?.bandana || def.gear?.strawHat || def.gear?.heraldCap);
      const flow = isFlowStyle(def.hair.style);
      const hair = flow ? buildFlowHair(def.hair.style, def.hair.color, def.hair.tips, { underHat: hatted, hat: def.hair.hat }) : buildHair(def.hair.style, def.hair.color);
      // under a cowboy hat: drop every lock that sits wholly above the brim (the hat covers it), and press the rest
      // down so nothing pokes through the crown or floats between the head and the brim (added 2026-12-05, sheriff)
      if (hatted && !flow) { // (flowing hair handles hats itself)
        hair.updateMatrixWorld(true);
        const drop: THREE.Object3D[] = [];
        hair.traverse((o) => {
          if (!(o as THREE.Mesh).isMesh) return;
          const bb = new THREE.Box3().setFromObject(o);
          if (bb.min.y > 1.02) drop.push(o);
          else if (bb.max.y > 1.08) { o.scale.y *= Math.max(0.2, (1.08 - bb.min.y) / (bb.max.y - bb.min.y)); o.position.y -= (bb.max.y - 1.08) * 0.5; }
        });
        for (const o of drop) o.parent?.remove(o);
      }
      this.head.add(hair);
    }
    this.head.add(buildHeadJewelry(def.jewelry, def.hair.style));
    this.head.add(buildHeadGear(def));
    body.add(buildTorsoJewelry(def.jewelry));
    body.add(buildBodyGear(def));
    body.add(buildSkirt(def));
    this.lean.add(this.head);
    this.setExpression(expression);
  }

  /** liars-blue: the skin of arms, hands and legs turns blue by k (0..1); textures are cached per colour */
  setBodyBlue(k: number, blue: string) {
    const skin = k > 0 ? "#" + new THREE.Color(this.def.skin).lerp(new THREE.Color(blue), k).getHexString() : this.def.skin;
    if (skin === this.bodySkin || this.sil) return;
    this.bodySkin = skin;
    const L = this.limbs, o = this.def.outfit, set = (m: THREE.MeshPhysicalMaterial, t: THREE.Texture) => { m.map = t; if (m.bumpMap) m.bumpMap = t; m.needsUpdate = true; };
    set(L.armM, armSide(o, skin)); set(L.armIn, armSide(o, skin)); set(L.armOut, armSide(o, skin, true));
    set(L.legM, legSide(o, skin)); set(L.legIn, legSide(o, skin)); set(L.legOut, legSide(o, skin, true));
    (L.hand as THREE.MeshStandardMaterial).color.set(skin);
  }

  /** hide the legs (used by the hair sheet, which stacks head-and-shoulders rows) */
  hideLegs() {
    for (const h of Object.values(this.hip)) h.visible = false;
  }

  /** hide everything but the head (used by the expression sheet) */
  showOnlyHead() {
    for (const c of this.lean.children) c.visible = c === this.head;
  }

  /** draw this avatar as a living shadow (silhouette.ts): flat dark body, eyes only. Call once, after building */
  makeSilhouette(o: SilhouetteOpts) {
    this.sil = { o, mat: applySilhouette(this.root, this.headMesh, o) };
    this.expression = "";
    return this;
  }

  /** swap the whole face decal (instant, as in the reference) */
  setExpression(name: string, opts?: FaceOpts) {
    const key = faceKey(name, opts);
    if (key === this.expression) return;
    this.expression = key;
    if (this.sil) {
      const { o, mat } = this.sil;
      mat.map = shadowHeadTexture(o.color ?? "#0a0b12", o.eyeColor ?? "#f3efe2", shadowEyes(name, opts), opts?.look ?? [0, 0], o.eyes !== false, o.blackEye);
      mat.needsUpdate = true;
      return;
    }
    // the character's own face features (lashes, freckles, iris...) go with every drawing
    this.headMat.map = headTexture(this.def.skin, name, this.def.face ? { ...opts, feat: this.def.face } : opts);
    this.headMat.needsUpdate = true;
  }

  /** apply a pose (degrees). Missing channels are 0 = rest. */
  setPose(p: Pose) {
    const v = (k: string) => p[k] ?? 0;
    for (const s of ["L", "R"] as const) {
      const sx = s === "L" ? 1 : -1;
      const pitch = v(`${s}.shoulderPitch`), roll = v(`${s}.shoulderRoll`);
      // roll always opens the arm outward, whether it hangs down or points up
      this.shoulder[s].rotation.set(-pitch * d2r, 0, sx * roll * d2r * (Math.cos(pitch * d2r) >= 0 ? 1 : -1));
      this.hip[s].rotation.set(-v(`${s}.hipPitch`) * d2r, 0, sx * v(`${s}.hipRoll`) * d2r, "ZXY"); // hipRoll + = leg out to the side (straddling a horse)
      this.shoulder[s].scale.y = p[`${s}.armLen`] ?? 1;
    }
    this.head.rotation.set(v("headPitch") * d2r, v("headYaw") * d2r, v("headRoll") * d2r, "YXZ");
    this.lean.rotation.x = v("torsoPitch") * d2r;
    this.lean.position.y = v("rootY");
  }

  /** attachment point at the end of an arm (for held props and hand VFX) */
  handAnchor(s: "L" | "R") {
    const a = new THREE.Object3D();
    a.position.set((s === "L" ? 1 : -1) * 0.5 * BODY_W, -2, 0); // the middle of the (narrowed) hand
    this.shoulder[s].add(a);
    return a;
  }
}
