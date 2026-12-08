// Preview sheets for authoring a video: they work with any cast (pass { cast } as props, or the default cast is used).
//   sheet.cast  — every character in a row, turning 12 degrees per frame
//   sheet.faces — every expression on the first character
//   sheet.clips — every clip on the first character, all starting at frame 0
import * as THREE from "three";
import defaultCast from "../../../data/cast.json";
import { castFile } from "../../schema/cast";
import { clips, evalClip } from "../anim/clips";
import { makeFigure, type Figure } from "../avatar/figure";
import { EXPRESSIONS } from "../avatar/faces";
import { dayRig, programs, type Engine } from "../Engine";

const castOf = (props: Record<string, unknown>) => castFile.parse(props.cast ?? defaultCast);
/** lay items out in rows facing the camera and frame them all */
const grid = (e: Engine, n: number, perRow: number, dx: number, dz: number, place: (i: number, x: number, z: number) => void) => {
  const rows = Math.ceil(n / perRow);
  for (let i = 0; i < n; i++) place(i, ((i % perRow) - (Math.min(n, perRow) - 1) / 2) * dx, -Math.floor(i / perRow) * dz);
  const w = Math.min(n, perRow) * dx, depth = rows * dz;
  const dist = Math.max(w / (2 * Math.tan((47 * Math.PI) / 360) * (e.width / e.height)), 12) + depth * 0.6;
  e.camera.position.set(0, 6 + rows * 2.2, dist);
  e.camera.lookAt(0, 2.2, -depth * 0.4);
};

programs.add("sheet.cast", (e, props) => {
  dayRig(e.scene, 30);
  const cast = castOf(props), ids = Object.keys(cast);
  const avatars: Figure[] = [];
  const gap = Number(props.spacing ?? 6.0); // props.spacing (added 2026-12-05, knights): a wider gap for big horses
  grid(e, ids.length, 5, gap, 6.5, // 6 studs apart: a comfortable gap even while turning (user rule)
    (i, x, z) => {
    const a = makeFigure(cast[ids[i]], "neutralTalk");
    a.root.position.set(x, 0, z);
    e.scene.add(a.root);
    avatars.push(a);
  });
  return (frame) => avatars.forEach((a) => (a.root.rotation.y = THREE.MathUtils.degToRad(frame * 12)));
});

programs.add("sheet.faces", (e, props) => {
  dayRig(e.scene, 30);
  const cast = castOf(props), def = cast[Object.keys(cast)[0]], names = Object.keys(EXPRESSIONS);
  // heads only, close enough to read every drawing; order matches Object.keys(EXPRESSIONS): left to right, top to bottom
  names.forEach((n, i) => {
    const a = makeFigure(def, n);
    a.showOnlyHead();
    a.root.position.set(((i % 6) - 2.5) * 1.9, -Math.floor(i / 6) * 1.9, 0);
    e.scene.add(a.root);
  });
  const rows = Math.ceil(names.length / 6), cy = 4.55 - ((rows - 1) * 1.9) / 2;
  e.camera.fov = 30;
  e.camera.updateProjectionMatrix();
  e.camera.position.set(0, cy, Math.max(17.5, (rows * 1.9 + 1.2) / (2 * Math.tan((15 * Math.PI) / 180)))); // back off so every row fits
  e.camera.lookAt(0, cy, 0);
  return () => {};
});

programs.add("sheet.clips", (e, props) => {
  dayRig(e.scene, 30);
  const cast = castOf(props), def = cast[Object.keys(cast)[0]], ids = clips.ids().filter((c) => c !== "rest");
  const avatars: { a: Figure; clip: string }[] = [];
  grid(e, ids.length, 4, 7.0, 7.5, (i, x, z) => {
    const a = makeFigure(def, "neutralTalk");
    a.root.position.set(x, 0, z);
    a.root.rotation.y = 0.35;
    e.scene.add(a.root);
    avatars.push({ a, clip: ids[i] });
  });
  return (frame) => avatars.forEach(({ a, clip }) => a.setPose(evalClip(clip, frame)));
});

// added 2026-12-05 ("pirate"): the cast at eye level, close enough to read hats, faces and clothing detail.
// Frame f turns everyone by props.turn degrees per frame (default 0: frame 0 is the front, use --frame to pick).
programs.add("sheet.portrait", (e, props) => {
  dayRig(e.scene, 30);
  const cast = castOf(props), ids = Object.keys(cast), dx = 4.6, avatars: Figure[] = [];
  const faces = (props.faces ?? {}) as Record<string, string>; // a resting face per character (default neutralTalk)
  ids.forEach((id, i) => {
    const a = makeFigure(cast[id], faces[id] ?? "neutralTalk");
    a.root.position.set((i - (ids.length - 1) / 2) * dx, 0, 0);
    e.scene.add(a.root); avatars.push(a);
  });
  e.camera.fov = 30; e.camera.updateProjectionMatrix();
  const w = ids.length * dx, dist = Math.max(w / (2 * Math.tan((30 * Math.PI) / 360) * (e.width / e.height)), 13);
  e.camera.position.set(0, 4.2, dist); e.camera.lookAt(0, 3.0, 0);
  const turn = Number(props.turn ?? 0);
  return (frame) => avatars.forEach((a) => (a.root.rotation.y = THREE.MathUtils.degToRad(frame * turn)));
});

// added 2026-12-08 (flowing hair): head-and-shoulders close-ups to judge hair. One column per character, one row per
// view angle (props.angles, default front, three-quarter and back); props.cast as for the other sheets.
programs.add("sheet.hair", (e, props) => {
  dayRig(e.scene, 30);
  const cast = castOf(props), ids = Object.keys(cast), angles = (props.angles ?? [0, 40, 180]) as number[];
  const dx = 4.3, dy = 3.4, R = angles.length;
  // legs hidden: each row is a head over a torso (3.2 tall); the lowest torso stands on the ground
  angles.forEach((ang, r) => ids.forEach((id, i) => {
    const a = makeFigure(cast[id], "neutralTalk");
    if ("hideLegs" in a) a.hideLegs();
    a.root.position.set((i - (ids.length - 1) / 2) * dx, -2 + (R - 1 - r) * dy, 0);
    a.root.rotation.y = THREE.MathUtils.degToRad(ang);
    e.scene.add(a.root);
  }));
  e.camera.fov = 24; e.camera.updateProjectionMatrix();
  const top = -2 + (R - 1) * dy + 5.4, w = ids.length * dx, cy = top / 2;
  const t = Math.tan((12 * Math.PI) / 180), dist = Math.max(top / (2 * t), w / (2 * t * (e.width / e.height))) * 1.04;
  e.camera.position.set(0, cy, dist); e.camera.lookAt(0, cy, 0);
  return () => {};
});
