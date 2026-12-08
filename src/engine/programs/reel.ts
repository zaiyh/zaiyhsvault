// The reel program: renders a list of shots (shots.json) back to back. Each shot gets its own stage (scene, camera,
// post chain), built the first time one of its frames is requested. Everything is a pure function of the frame.
import * as THREE from "three";
import cast from "../../../data/cast.json";
import { castFile } from "../../schema/cast";
import { shotsFile, type ShotSpec } from "../../schema/shots";
import { evalClip, clips, type Pose } from "../anim/clips";
import { makeFigure } from "../avatar/figure";
import { isDog, isHorse, isPig } from "../../schema/cast";
import { EXPRESSIONS } from "../avatar/faces";
import { cameraSpeed, evalCamera } from "../camera/eval";
import { evalStep } from "../core/ease";
import { programs, type Engine, type Stage } from "../Engine";
import { applyLook, contactShadow, looks } from "../looks";
import { sets } from "../sets";
import { buildCrowd } from "../avatar/crowd";
import { vfx } from "../vfx";
import { hash01 } from "../core/rng";
import { ANIMATED_EYES, evalFaceFx, TALK_STYLES, type FaceOpts } from "../avatar/faces";
import { buildLantern, HANG, lanternSmoke, VENT } from "../props/lantern";
import { buildUmbrella } from "../props/umbrella";
import { buildObject, addCargo, scaleAt } from "../props/objects";

/** a number, or keys [{ f, v }] interpolated linearly (held before the first and after the last key) */
const numOrKeys = (v: number | { f: number; v: number }[] | undefined, f: number, dflt: number) => {
  if (v === undefined) return dflt;
  if (typeof v === "number") return v;
  if (!v.length) return dflt;
  if (f <= v[0].f) return v[0].v;
  for (let i = 1; i < v.length; i++) if (f <= v[i].f) { const p = v[i - 1], q = v[i], t = (f - p.f) / Math.max(1e-6, q.f - p.f); return p.v + (q.v - p.v) * t; }
  return v[v.length - 1].v;
};
const evalLift = (keys: { f: number; y: number }[], f: number) => numOrKeys(keys.map((k) => ({ f: k.f, v: k.y })), f, 0);
import type { Vfx } from "../vfx";
import "../vfx/cine";
import "../vfx/weather";
import "../vfx/shadows";
import "../vfx/tv";
import { buildPracticals } from "../looks/practicals";
import type { PostParams } from "../post/pipeline";

const STRIDE: Record<string, number> = { walk: 4.6, runLeaning: 5.0 }; // studs covered by one loop of the clip

const SAMPLES = 8; // the reference smears into about 8 discrete ghost copies
const BLUR_DEG = 0.45, BLUR_MOVE = 0.35; // per-frame camera turn (deg) / travel (studs) above which a frame is blurred

/** what a shot is made of, for checks that need to tell the set, the actors and the effects apart (programs/collide.ts) */
export type ShotParts = {
  setRoots: THREE.Object3D[];
  actors: { root: THREE.Object3D; extra: THREE.Object3D[]; a: ShotSpec["actors"][number] }[];
  fx: { type: string; object: THREE.Object3D }[];
  crowds: THREE.Object3D[];
};
export type Built = { stage: Stage; spec: ShotSpec; start: number; update: (local: number) => void; seed: number; parts: ShotParts };

export const buildShot = (e: Engine, spec: ShotSpec, start: number, index: number, CAST: ReturnType<typeof castFile.parse>): Built => {
  const scene = new THREE.Scene();
  const camera = e.makeCamera(spec.camera.fov ?? 47);
  const look = { ...looks.get(spec.look), ...(spec.lookOverrides as object | undefined) } as ReturnType<typeof looks.get>;
  const focus = spec.actors[0] ? new THREE.Vector3(spec.actors[0].pos[0], 2, spec.actors[0].pos[1]) : new THREE.Vector3(0, 2, 0);
  applyLook(scene, look, spec.shadow ? new THREE.Vector3(...spec.shadow.focus) : focus, spec.shadow?.extent ?? 14);
  // each shot gets its own copy of the post settings: the cine options and the live frame/focus are per shot
  const cine = spec.cine ?? {};
  const post: PostParams = JSON.parse(JSON.stringify(look.post));
  post.grade = { ...post.grade };
  if (cine.vignette !== undefined) post.grade.vignette = cine.vignette;
  if (cine.grain !== undefined) post.grade.grain = cine.grain;
  if (cine.mask !== undefined) post.grade.mask = cine.mask;
  if (cine.contrast !== undefined) post.grade.contrast = cine.contrast;
  if (cine.saturation !== undefined) post.grade.saturation = cine.saturation;
  if (cine.exposure !== undefined) post.exposure = cine.exposure;
  if (cine.bloom !== undefined) post.bloom = { ...post.bloom, strength: cine.bloom };
  if (cine.dof) post.dof = { focus: 10, aperture: cine.dof.aperture ?? 0.0018, maxblur: cine.dof.maxblur ?? 0.012 };
  post.live = { frame: 0 };
  const practicals = buildPracticals(scene, spec.lights ?? [], index * 7919 + 13);
  const beforeSet = new Set(scene.children);
  const setFx = sets.get(spec.set)(scene, spec.setParams ?? {}, index * 7919 + 13) ?? [];
  const setRoots = scene.children.filter((c) => !beforeSet.has(c));
  const actors = spec.actors.map((a) => {
    const def = CAST[a.character];
    if (!def) throw new Error(`shot ${spec.id}: unknown character "${a.character}". Known: ${Object.keys(CAST).join(", ")}`);
    for (const c of a.clips ?? []) clips.get(c.clip); // fail early on unknown clips
    for (const f of a.faces ?? []) if (!EXPRESSIONS[f.v]) throw new Error(`shot ${spec.id}: unknown expression "${f.v}"`);
    const av = makeFigure(def, a.faces?.[0]?.v ?? "neutralTalk");
    const dogSize = isDog(def) ? def.size ?? 1 : isPig(def) ? (def.size ?? 1) * 1.1 : 0; // a pig walks and shadows like a big dog
    const horseSize = isHorse(def) ? def.size ?? 1 : 0;
    // an actor with no shadow at all (the dog that lost its shadow)
    if (a.castShadow === false) av.root.traverse((m) => { m.castShadow = false; });
    av.root.position.set(a.pos[0], 0, a.pos[1]);
    av.root.rotation.y = THREE.MathUtils.degToRad(a.yaw ?? 0);
    scene.add(av.root);
    if (a.silhouette) av.makeSilhouette(a.silhouette);
    if (a.prop === "spear") {
      // a pole standing on the ground beside the hand, with a small square flag (the arm stays down in the reference)
      const hand = av.handAnchor("R"), g = new THREE.Group();
      const wood = new THREE.MeshStandardMaterial({ color: "#6a4a32", roughness: 0.8 });
      const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.15, 9, 8), wood);
      pole.position.y = 2.5;
      const tip = new THREE.Mesh(new THREE.ConeGeometry(0.22, 0.9, 6), new THREE.MeshStandardMaterial({ color: "#2a2422", roughness: 0.5 }));
      tip.position.y = 7.45;
      const flag = new THREE.Mesh(new THREE.BoxGeometry(0.45, 1.2, 0.05), new THREE.MeshStandardMaterial({ color: a.propColor ?? "#c8201c", roughness: 0.8 }));
      flag.position.set(-0.38, 5.4, 0); // small narrow flag below the tip, as on f01779
      g.add(pole, tip, flag);
      g.position.set(-0.05, 0, 0.66); // measured on f01779: the pole stands 1.55 studs from the body centre, in front of the arm
      g.traverse((o) => { o.castShadow = true; });
      hand.add(g);
    }
    // a lantern hanging from the right hand: it swings with the arm but stays upright; a smoke lantern trails smoke
    let lantern: { object: THREE.Object3D; fx: Vfx[]; smoke: ReturnType<typeof lanternSmoke> | null } | null = null;
    if (a.prop === "lantern") {
      const kind = a.lantern?.flame ?? "gold", l = buildLantern(kind, index * 31 + spec.actors.indexOf(a) * 7, { light: a.lantern?.light ?? 2.5 });
      l.object.position.y = -HANG + 0.1;
      const pivot = new THREE.Group();
      pivot.add(l.object);
      av.handAnchor("R").add(pivot);
      // the trail drifts away from the body on the lantern's side (the right hand is at the character's -x), so it
      // does not cut through the torso
      const yaw = THREE.MathUtils.degToRad(a.yaw ?? 0);
      const smoke = kind === "smoke" ? lanternSmoke(a.lantern?.smoke, index * 31 + 5, { wind: [-Math.cos(yaw) * 0.55, Math.sin(yaw) * 0.55] }) : null;
      if (smoke) scene.add(smoke.object);
      lantern = { object: pivot, fx: l.fx, smoke };
    }
    // an umbrella held in the right hand: the shaft stays upright (or leans with the wind) whatever the arm does
    let umbrella: { pivot: THREE.Group; u: ReturnType<typeof buildUmbrella> } | null = null;
    if (a.prop === "umbrella") {
      const o = a.umbrella ?? { size: 2.2, color: a.propColor ?? "#2a3a6a" };
      const u = buildUmbrella({ size: o.size, color: o.color, color2: o.color2, trim: o.trim, shaft: o.shaft });
      const pivot = new THREE.Group();
      u.object.position.y = -0.15;          // the hand closes around the top of the handle
      pivot.add(u.object);
      av.handAnchor("R").add(pivot);
      umbrella = { pivot, u };
    }
    // an object (food, a toy) held upright in the right hand, just in front of the fist
    let item: THREE.Group | null = null;
    if (a.prop === "item" && a.item) {
      const g = buildObject(a.item.kind, { color: a.item.color, color2: a.item.color2, plate: false }, index * 31 + 3);
      g.scale.setScalar(a.item.scale ?? 1); g.position.set(0, -0.2, 0.45);
      item = new THREE.Group(); item.add(g); av.handAnchor("R").add(item);
    }
    // riding a bike (added 2026-12-03, video 4): the bike follows the actor; the rider is lifted onto the saddle and the
    // arms and legs are aimed at the grips and the cranks (worked out from the bike's own measurements)
    let ride: { holder: THREE.Group; wheels: THREE.Object3D[]; crank: THREE.Object3D | null; lift: number; shift: number; th: number; arm: number; leg: number; r: number } | null = null;
    if (a.ride) {
      const bg = buildObject(a.ride.kind, { color: a.ride.color, wide: true }, index * 31 + 9);
      const info = bg.userData.ride as { seat: [number, number]; grip: [number, number, number]; crank: [number, number]; r: number } | undefined;
      if (!info) throw new Error(`shot ${spec.id}: ride.kind "${a.ride.kind}" is not a bike that can be ridden`);
      const holder = new THREE.Group(); holder.add(bg); scene.add(holder);
      const wheels: THREE.Object3D[] = []; bg.traverse((x) => { if (x.userData.wheel) wheels.push(x); });
      const th = THREE.MathUtils.degToRad(a.ride.lean ?? 22), c = Math.cos(th), sn = Math.sin(th);
      const lift = info.seat[0] - 2 * c, shift = 2 * sn - info.seat[1];
      const toLean = (y: number, z: number) => [y * c + z * sn, -y * sn + z * c];   // root frame -> the leaning body's frame
      const [gy, gz] = toLean(info.grip[0] - lift, info.grip[1] + shift), [ky, kz] = toLean(info.crank[0] - lift, info.crank[1] + shift);
      const arm = THREE.MathUtils.radToDeg(Math.atan2(gz, 4 - gy)), leg = THREE.MathUtils.radToDeg(Math.atan2(kz, 2 - ky));
      ride = { holder, wheels, crank: bg.userData.crankSpin ?? null, lift, shift, th: THREE.MathUtils.radToDeg(th), arm, leg, r: info.r };
    }
    // driving a toy car (added 2026-12-03, video 5): the car follows the actor; the driver sits in the seat, hands on the wheel
    let drive: { holder: THREE.Group; wheels: THREE.Object3D[]; info: { seat: number[]; wheel: number[] } } | null = null;
    if (a.drive) {
      const cg = buildObject(a.drive.kind, { color: a.drive.color, color2: a.drive.color2, lights: a.drive.lights, len: a.drive.len }, index * 31 + 11);
      const info = cg.userData.drive as { seat: number[]; wheel: number[] } | undefined;
      if (!info) throw new Error(`shot ${spec.id}: drive.kind "${a.drive.kind}" is not a car that can be driven (kidCar, kidRacer, kidTruck)`);
      addCargo(cg, a.drive.cargo as any[], index * 31 + 13);
      const holder = new THREE.Group(); holder.add(cg); scene.add(holder);
      const wheels: THREE.Object3D[] = []; cg.traverse((x) => { if (x.userData.wheel) wheels.push(x); });
      drive = { holder, wheels, info };
    }
    const blob = contactShadow(dogSize ? 2.6 * dogSize : horseSize ? 5.2 * horseSize : 3.4, a.silhouette || a.castShadow === false || a.mirrorOnly ? 0 : a.contactShadow ?? 0.7);
    if (a.silhouette) blob.visible = false;
    blob.position.set(a.pos[0], 0.02, a.pos[1]);
    scene.add(blob);
    // where the actor is at local frame f, and how far they have travelled by then
    const path = a.path && a.path.length > 1 ? a.path : null;
    const at = (f: number): [number, number, number, number] => {   // x, z, distance so far, heading (radians)
      if (!path && a.mount) {
        const h = actors[a.mount.actor];
        if (!h || !h.horseSize) throw new Error(`shot ${spec.id}: mount.actor ${a.mount.actor} is not a horse`);
        const [hx, hz, hd, hh] = h.at(f), oz = (a.mount.seat ?? -0.3) * h.horseSize;   // behind the withers, clear of the neck
        return [hx + oz * Math.sin(hh), hz + oz * Math.cos(hh), hd, hh];
      }
      if (!path && a.follow) {
        const lead = actors[a.follow.actor];
        if (!lead || lead.a === a) throw new Error(`shot ${spec.id}: follow.actor ${a.follow.actor} is not another actor`);
        const [lx, lz, ld, lh] = lead.at(f - (a.follow.lag ?? 0)), [ox, oz] = a.follow.offset ?? [0, 0];
        // a reflection (added 2026-12-04, "mirror"): the lead seen in a mirror plane (x = at or z = at). A negative lag
        // puts the reflection ahead of its owner. The body is drawn mirrored (scale x -1), so left and right swap as in a mirror.
        const m = a.follow.mirror;
        if (m) {
          const yaw = a.yaw !== undefined ? THREE.MathUtils.degToRad(a.yaw) : null;
          return m.axis === "z" ? [lx + ox, 2 * m.at - lz + oz, ld, yaw ?? Math.PI - lh] : [2 * m.at - lx + ox, lz + oz, ld, yaw ?? -lh];
        }
        const c = Math.cos(lh), sn = Math.sin(lh);
        return [lx + ox * c + oz * sn, lz - ox * sn + oz * c, ld, a.yaw !== undefined ? THREE.MathUtils.degToRad(a.yaw) : lh];
      }
      if (!path) return [a.pos[0], a.pos[1], 0, THREE.MathUtils.degToRad(a.yaw ?? 0)];
      let dist = 0, x = path[0].pos[0], z = path[0].pos[1], head = THREE.MathUtils.degToRad(a.yaw ?? 0);
      for (let i = 1; i < path.length; i++) {
        const p = path[i - 1], q = path[i], dx = q.pos[0] - p.pos[0], dz = q.pos[1] - p.pos[1], len = Math.hypot(dx, dz);
        const u = q.f === p.f ? 1 : Math.min(1, Math.max(0, (f - p.f) / (q.f - p.f)));
        if (len > 0.001 && (u > 0 || i === 1)) head = Math.atan2(dx, dz);
        x = p.pos[0] + dx * u; z = p.pos[1] + dz * u; dist += len * u;
        if (u < 1) break;
      }
      return [x, z, dist, a.yaw !== undefined ? THREE.MathUtils.degToRad(a.yaw) : head];
    };
    if (lantern?.smoke) {
      // the vent's position at frame f: where the carrier is at f, plus the vent's current offset from the carrier
      // (guess: uses the pose of the frame being drawn, so a fast arm swing does not bend the trail)
      const vent = new THREE.Vector3(), rootPos = new THREE.Vector3();
      const ventNow = () => { av.root.updateMatrixWorld(true); lantern!.object.children[0].localToWorld(vent.set(0, VENT, 0)); av.root.getWorldPosition(rootPos); return vent.sub(rootPos); };
      const off = new THREE.Vector3();
      lantern.smoke.setOrigin((f, out) => { const [x, z] = at(f); return out.set(x, 0, z).add(off); });
      (lantern as any).refresh = () => off.copy(ventNow());
    }
    return { av, a, at, blob, path, lantern, umbrella, item, ride, dogSize, horseSize, drive };
  });
  const seed = index * 7919 + 13;
  const fx = (spec.vfx ?? []).map((v, k) => {
    const built = vfx.get(v.type)(v as Record<string, any>, seed + k * 101);
    scene.add(built.object);
    const q = v as Record<string, any>;   // "follow": index of the actor this effect travels with, "lag": frames it trails behind
    return { ...built, follow: typeof q.follow === "number" ? (q.follow as number) : -1, lag: (q.lag as number) ?? 0 };
  });
  const crowds = (spec.crowds ?? []).map((c, k) => {
    const built = buildCrowd({ ...c, seed: c.seed ?? seed + k });
    scene.add(built.object);
    return built;
  });
  const va = new THREE.Vector3(), qa = new THREE.Quaternion(), qb = new THREE.Quaternion(), Y = new THREE.Vector3(0, 1, 0);
  // the gestures of actor ai at local frame f: riding pose, then its clips layered in start order
  const clipPose = (ai: number, local: number): Pose => {
    const { a, at, path, ride, dogSize, horseSize, drive } = actors[ai];
    const [, , dist] = at(local);
    const pose: Pose = {};
    if (drive) {
      const s2 = typeof a.drive!.scale === "number" ? a.drive!.scale : a.drive!.scale?.length ? scaleAt(a.drive!.scale, local) : 1;
      // hands on the wheel: aim the arms from the shoulders (4 above the root) at the wheel rim
      const wy = drive.info.wheel[0] * s2 - (drive.info.seat[0] * s2 - 1.5), wz = (drive.info.wheel[1] - drive.info.seat[1]) * s2 + 0.35;
      const arm = Math.min(150, Math.max(10, THREE.MathUtils.radToDeg(Math.atan2(wz, 4 - wy))));
      const legs = a.drive!.legs ?? 90;
      Object.assign(pose, { "L.hipPitch": legs, "R.hipPitch": legs, "L.shoulderPitch": arm, "R.shoulderPitch": arm, "L.shoulderRoll": 8, "R.shoulderRoll": 8 });
    }
    if (a.mount) {
      // astride: thighs forward a little and spread over the horse's sides, hands forward on the reins
      // legs hang down the horse's sides: spread just enough that the feet clear its flank (or its cloth cover)
      const hd = CAST[actors[a.mount.actor].a.character] as any;
      const half = (hd?.caparison ? 0.9 : hd?.pony ? 0.95 : 0.8) * (actors[a.mount.actor].horseSize || 1);
      const lg = a.mount.legs ?? 18, sp = a.mount.spread ?? THREE.MathUtils.radToDeg(Math.asin(Math.min(0.85, (half + 0.1) / 2)));
      Object.assign(pose, { "L.hipPitch": lg, "R.hipPitch": lg, "L.hipRoll": sp, "R.hipRoll": sp, torsoPitch: 4, "L.shoulderPitch": 35, "R.shoulderPitch": 35 });
    }
    if (ride) {
      const ph = a.ride!.pedal === false ? 0 : dist * 0.55;
      Object.assign(pose, { torsoPitch: ride.th, headPitch: -ride.th * 0.85, "L.shoulderPitch": ride.arm, "R.shoulderPitch": ride.arm,
        "L.hipPitch": ride.leg + 13 * Math.sin(ph), "R.hipPitch": ride.leg - 13 * Math.sin(ph) });
    }
    for (const c of [...(a.clips ?? [])].sort((p, q) => p.at - q.at)) if (local >= c.at) {
      // a walker's steps follow the ground: the loop advances with the distance covered, not with time
      const stride = STRIDE[c.clip] ? STRIDE[c.clip] * (dogSize ? 0.5 * dogSize : horseSize ? 1.6 * horseSize : 1) : 0;   // a dog's legs are half as long
      const t = path && stride ? (dist / stride) * (clips.get(c.clip).period ?? 20) : local - c.at;
      const cp = evalClip(c.clip, t);
      // 2026-12-05 ("pirate"): the walk cycle fades in and out with the walker's speed (averaged over 7 frames), so a
      // walker eases into the first step and settles out of the last instead of freezing mid-stride
      if (c.clip === "walk" && path) {
        const speed = (at(local + 3)[2] - at(local - 3)[2]) / 6, amp = Math.min(1, Math.max(0, speed / 0.09));
        const k = amp * amp * (3 - 2 * amp);
        for (const key of Object.keys(cp)) cp[key] = key.endsWith("shoulderRoll") ? cp[key] : cp[key] * k;
      }
      Object.assign(pose, cp);
    }
    return pose;
  };
  // mirrors (added 2026-12-04, "mirror"): layer 1 = seen by the camera but not in mirrors (the owner of a reflection
  // that misbehaves), layer 2 = seen only in mirrors (that reflection). Shadow-casting lights also see layer 1.
  camera.layers.enable(1);
  scene.traverse((o) => { const l = o as THREE.Light & { shadow?: THREE.LightShadow }; if (l.isLight && l.shadow) l.shadow.camera.layers.enable(1); });
  actors.forEach(({ av, a, ride }) => {
    const layer = a.mirrorOnly ? 2 : a.inMirror === false ? 1 : 0;
    if (!layer) return;
    for (const r of [av.root, ...(ride ? [ride.holder] : [])]) r.traverse((o) => o.layers.set(layer));
  });
  const update = (local: number) => {
    actors.forEach(({ av, a, at, blob, path, ride, drive }, ai) => {
      const [x, z, dist, heading] = at(local);
      const dsc = drive ? (typeof a.drive!.scale === "number" ? a.drive!.scale : a.drive!.scale?.length ? scaleAt(a.drive!.scale, local) : 1) : 1;
      const bump = drive ? Math.abs(Math.sin(dist * 0.9)) * (a.drive!.bounce ?? 0.08) * dsc : 0;
      const mh = a.mount ? actors[a.mount.actor] : null;
      // the saddle top is 5.45 above the hooves at size 1, the hips 2 above the rider's feet; ride the horse's gait bob
      const mountY = mh ? 5.3 * mh.horseSize - 2 + ((clipPose(a.mount!.actor, local).rootY as number) ?? 0) * mh.horseSize : 0;
      const y = mountY + (a.lift?.length ? evalLift(a.lift, local) : 0) + (ride ? ride.lift : 0) + (drive ? drive.info.seat[0] * dsc - 1.5 + bump : 0);
      av.root.position.set(x, y, z); av.root.rotation.y = heading; blob.position.set(x, 0.02, z);
      // place the car / bike for this frame
      if (drive) {
        const fx = Math.sin(heading), fz = Math.cos(heading), sz = drive.info.seat[1] * dsc;
        drive.holder.position.set(x - fx * sz, bump * 0.5 + (a.lift?.length ? evalLift(a.lift, local) : 0), z - fz * sz); drive.holder.rotation.y = heading; drive.holder.scale.setScalar(dsc);
        for (const w of drive.wheels) w.rotation.x = dist / (w.userData.wheel * dsc);
      }
      if (ride) {
        const fx = Math.sin(heading), fz = Math.cos(heading);
        ride.holder.position.set(x + fx * ride.shift, 0, z + fz * ride.shift); ride.holder.rotation.y = heading;
        for (const w of ride.wheels) w.rotation.x = dist / w.userData.wheel;
        if (ride.crank) ride.crank.rotation.x = a.ride!.pedal === false ? 0 : dist * 0.55;
      }
      av.root.rotation.order = "YXZ";
      av.root.rotation.z = THREE.MathUtils.degToRad(numOrKeys(a.roll, local, 0));
      av.root.scale.setScalar(numOrKeys(a.scale, local, 1) * (actors[ai].horseSize || 1));   // a horse keeps its cast size (2026-12-05: it was reset to 1)
      if (a.follow?.mirror) av.root.scale.x *= -1;
      if (a.silhouette?.flat) {
        // lie on the ground: feet at the actor's spot, body along flatDir, face up, pressed thin
        const dir = a.silhouette.flatDir !== undefined ? THREE.MathUtils.degToRad(a.silhouette.flatDir) : heading + Math.PI;
        av.root.rotation.set(-Math.PI / 2, dir + Math.PI, 0, "YXZ");
        const sc = numOrKeys(a.scale, local, 1);
        av.root.scale.set(sc, sc * (a.silhouette.stretch ?? 1.6), 0.04);
        av.root.position.y = 0.04;
      }
      // the ground shadow fades as the character rises
      blob.visible = !a.mount && !a.silhouette && !a.mirrorOnly && a.castShadow !== false && !drive && y < 6; blob.scale.setScalar(1 / (1 + Math.max(0, y) * 0.12));
      const poseAt = (l: number): Pose => {
        let p: Pose = clipPose(ai, l);
        if (a.follow?.mimic && !path) p = { ...clipPose(a.follow.actor, l - (a.follow.lag ?? 0)), ...p };
        return p;
      };
      // fluid motion (added 2026-12-03, video 5): the pose is a short weighted average of the last few frames, so gestures
      // ease in and settle instead of snapping. smooth = frames looked back (default 3, 0 = off)
      const SM = a.smooth ?? 3;
      let pose: Pose = poseAt(local);
      if (SM > 0) {
        const acc: Record<string, number> = {}; let wsum = 0;
        for (let q = 0; q <= SM; q++) {
          const w = SM + 1 - q, pq = q === 0 ? pose : poseAt(local - q); wsum += w;
          for (const key of new Set([...Object.keys(acc), ...Object.keys(pq)])) acc[key] = (acc[key] ?? 0) + w * ((pq as Record<string, number>)[key] ?? 0);
        }
        pose = {}; for (const key of Object.keys(acc)) (pose as Record<string, number>)[key] = acc[key] / wsum;
      }
      // idle life (added 2026-12-03, video 5): slow breathing, a little sway of the shoulders and head, on each actor's own timing
      if (a.idle !== false && !a.silhouette?.flat) {
        const ph = hash01(ai * 41 + 7, seed) * 6.28, sp = 0.055 + hash01(ai * 13 + 5, seed) * 0.025, br = Math.sin(local * sp + ph);
        const P = pose as Record<string, number>;
        P.torsoPitch = (P.torsoPitch ?? 0) + br * 1.4;
        P.headPitch = (P.headPitch ?? 0) - br * 1.1 + Math.sin(local * sp * 0.53 + ph * 2) * 1.2;
        P.headYaw = (P.headYaw ?? 0) + Math.sin(local * sp * 0.37 + ph) * 3.0;
        P.headRoll = (P.headRoll ?? 0) + Math.sin(local * sp * 0.61 + ph * 3) * 1.5;
        for (const side of ["L", "R"]) P[`${side}.shoulderRoll`] = (P[`${side}.shoulderRoll`] ?? 0) + 2 + br * 1.5;
      }
      // whole-body channels (added 2026-12-04, "shadows"): tip the body over at the feet (push-ups, lying down) and raise it
      if (!a.silhouette?.flat) {
        const sc = av.root.scale.x;
        av.root.rotation.x = THREE.MathUtils.degToRad((pose.bodyPitch ?? 0) + numOrKeys(a.pitch, local, 0));
        av.root.position.y += (pose.bodyLift ?? 0) * sc;
      }
      const k = Math.ceil(local);                                   // faces change on whole frames
      const word = (a.talk ?? []).find(([f0, f1]) => k >= f0 && k < f1);
      const TALK = TALK_STYLES[a.talkStyle ?? "normal"];                // mouth shapes cycled while a word is spoken, 3 frames each
      const mouth = word ? TALK[(Math.floor((k - word[0]) / 3) + (word[1] - word[0] > 9 ? 0 : 1)) % TALK.length] : undefined;
      if (word && k - word[0] < 3) pose.headPitch = (pose.headPitch ?? 0) + 4;   // a small nod on each word
      const period = 78 + Math.floor(hash01(ai * 17 + 3, seed) * 44), off = Math.floor(hash01(ai * 29 + 11, seed) * period);
      const blink = a.blink !== false && ((k + off) % period) < 3;
      av.setPose(pose);
      const l = actors[ai].lantern;
      if (l) {
        // keep the lantern upright whatever the arm does
        av.root.updateMatrixWorld(true);
        l.object.parent!.getWorldQuaternion(qa);
        l.object.quaternion.copy(qa.invert()).multiply(qb.setFromAxisAngle(Y, heading + Math.sin(local * 0.11 + ai) * 0.15));
        l.object.rotation.z += Math.sin(local * 0.09 + ai * 2) * 0.06; // a gentle swing
        // a raised arm: hang the lantern in front of the arm instead of through it
        l.object.getWorldPosition(va);
        const raised = Math.min(1, Math.max(0, (va.y - 2.2) / 3));
        l.object.children[0].position.set(0, -HANG + 0.1, 0.9 * raised);
        (l as any).refresh?.();
        for (const v of l.fx) v.update(local, camera);
        l.smoke?.update(local, camera);
      }
      const um = actors[ai].umbrella;
      if (um) {
        av.root.updateMatrixWorld(true);
        um.pivot.parent!.getWorldQuaternion(qa);
        const lean = THREE.MathUtils.degToRad(numOrKeys(a.umbrella?.lean, local, 0));
        um.pivot.quaternion.copy(qa.invert()).multiply(qb.setFromAxisAngle(Y, heading)).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), lean));
        um.u.setOpen(numOrKeys(a.umbrella?.open, local, 1));
        um.u.setFlip(numOrKeys(a.umbrella?.flip, local, 0));
      }
      const it = actors[ai].item;
      if (it) { av.root.updateMatrixWorld(true); it.parent!.getWorldQuaternion(qa); it.quaternion.copy(qa.invert()).multiply(qb.setFromAxisAngle(Y, heading)); }
      const exprName = a.faces?.length ? evalStep(a.faces, k) : "neutralTalk", spec = EXPRESSIONS[exprName];
      const o: FaceOpts = { ...evalFaceFx(a.faceFx ?? [], k) };
      if (mouth) o.mouth = mouth;
      if (blink && !o.eyes && !o.wink) o.blink = true;
      if (a.look && !o.look) o.look = a.look;
      if (a.blue) { // liars-blue: tenths, so a slow fade makes at most 11 textures per part
        const q = (v: any) => Math.round(Math.min(1, Math.max(0, numOrKeys(v, local, 0))) * 10) / 10, c = a.blue.color ?? "#4a7ae0";
        o.blue = { n: q(a.blue.nose), e: q(a.blue.ears), a: q(a.blue.face), c };
        (av as any).setBodyBlue?.(q(a.blue.arms), c);
      }
      // overlays and special eyes (stars, hearts, spirals, teary) move on an 8-step loop, 3 frames a step
      if (o.fx?.length || spec.fx?.length || ANIMATED_EYES.includes(spec.eyes)) o.phase = Math.floor((k + ai * 5) / 3) % 8;
      av.setExpression(exprName, Object.keys(o).length ? o : undefined);
    });
    evalCamera(camera, spec.camera, local, seed);
    post.live!.frame = start + local;
    practicals.update(local);
    if (cine.dof) {
      // the focus point of a target (an actor index = that actor's head, or a point) at a frame
      const depthOf = (t: number | number[], l: number) => {
        if (typeof t === "number") {
          const who = actors[t];
          if (!who) throw new Error(`shot ${spec.id}: cine.dof.target ${t} is not an actor index`);
          const [x, z] = who.at(l);
          va.set(x, 4.3, z);                            // the head of a standing avatar (a seated one is close enough)
        } else va.set(t[0], t[1], t[2]);
        // the bokeh shader measures depth along the view axis, not the straight-line distance
        return Math.max(0.5, va.sub(camera.position).dot(camera.getWorldDirection(new THREE.Vector3())));
      };
      // rack focus (added 2026-12-03, video 5): "pulls": [{ f, target }] moves the focus to another target over 8 frames
      const pulls = (cine.dof as { pulls?: { f: number; target: number | number[] }[] }).pulls ?? [];
      let d = depthOf(cine.dof.target as number | number[], local);
      for (const pl of pulls) if (local >= pl.f) { const u = Math.min(1, (local - pl.f) / 8), e = u * u * (3 - 2 * u); d = d + (depthOf(pl.target, local) - d) * e; }
      post.live!.focus = d;
    }
    for (const c of crowds) c.update(local);
    for (const v of fx) {
      if (v.follow >= 0 && actors[v.follow]) {
        const who = actors[v.follow], [x, z] = who.at(local - v.lag);
        v.object.position.set(x - who.a.pos[0], 0, z - who.a.pos[1]);
      }
      v.update(local, camera);
    }
    for (const v of setFx) v.update(local, camera);
  };
  const parts: ShotParts = {
    setRoots,
    actors: actors.map((x) => ({ root: x.av.root, extra: x.ride ? [x.ride.holder] : [], a: x.a })),
    fx: fx.map((v, k) => ({ type: spec.vfx![k].type, object: v.object })),
    crowds: crowds.map((c) => c.object),
  };
  return { stage: { scene, camera, post }, spec, start, update, seed, parts };
};

programs.add("reel", (e, props) => {
  const file = shotsFile.parse(props);
  const CAST = castFile.parse(file.cast ?? cast); // a video brings its own characters; data/cast.json is only the fallback
  const starts: number[] = [];
  let total = 0;
  for (const s of file.shots) { starts.push(total); total += s.frames; }
  const built = new Map<number, Built>();
  // a time t in (n-1, n] belongs to whole frame n, so sub-frame samples never cross a cut
  const at = (t: number) => {
    const n = Math.min(total - 1, Math.max(0, Math.ceil(t)));
    let i = starts.length - 1;
    while (i > 0 && starts[i] > n) i--;
    let b = built.get(i);
    if (!b) {
      // keep at most two shots alive (the one being drawn and its neighbour); a 100-shot video would otherwise exhaust the GPU
      for (const [k, old] of built) if (built.size >= 2 && k !== i) { e.release(old.stage); built.delete(k); }
      built.set(i, (b = buildShot(e, file.shots[i], starts[i], i, CAST)));
    }
    return b;
  };
  return {
    update: (t) => {
      const b = at(t);
      b.update(t - b.start + (b.spec.startAt ?? 0));
      e.setStage(b.stage);
    },
    samples: (frame) => {
      const b = at(frame), mb = b.spec.motionBlur ?? "auto", local = frame - b.start + (b.spec.startAt ?? 0);
      if (mb === "off") return 1;
      if (Array.isArray(mb)) return mb.some(([a, z]) => local >= a && local <= z) ? SAMPLES : 1;
      const sp = cameraSpeed(b.stage.camera, b.spec.camera, local, b.seed);
      return sp.deg > BLUR_DEG || sp.move > BLUR_MOVE ? SAMPLES : 1;
    },
  };
});
