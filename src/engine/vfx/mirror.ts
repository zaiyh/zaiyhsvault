// Mirrors (added 2026-12-04 for "mirror"): real reflections rendered from a mirrored camera (three's Reflector).
// The mirror's camera sees layers 0 and 2: everything normal, plus reflections that live only in mirrors (actors with
// mirrorOnly), and not layer 1 (actors with inMirror: false, whose reflection misbehaves). So an actor can have a
// reflection that moves a second ahead of them: the owner is inMirror: false, a copy following them with a negative lag
// is mirrorOnly.
// items: [{ pos: [x, y, z] (centre), size: [w, h], rotY (deg; 0 = the glass faces +Z), rotX (deg; -90 = a puddle facing up),
//   kind: "wall" (framed, default) | "puddle" (no frame, dark water tint) | "window" (thin dark frame, blue-grey tint) | "lens",
//   frame: colour, tint: colour (the glass multiplies the reflection by it), sheet: { color, offAt?: frame } (a cloth
//   hanging over the glass; offAt: it is pulled down and off; onAt: it is thrown on) }]
// backdrops: [{ pos, size: [w, h], rotY (default 180 = facing -Z), color }] walls only the mirrors see (open sets)
import * as THREE from "three";
import { Reflector } from "three/examples/jsm/objects/Reflector.js";

class LayeredReflector extends Reflector {
  constructor(geo: THREE.BufferGeometry, opts: ConstructorParameters<typeof Reflector>[1]) {
    super(geo, opts);
    const self = this as any, base = self.getReflectionCamera.bind(this);
    self.getReflectionCamera = (camera: THREE.Camera) => { const c = base(camera) as THREE.Camera; c.layers.set(0); c.layers.enable(2); return c; };
  }
}

const TINT: Record<string, string> = { wall: "#c8ccd2", puddle: "#6a7484", window: "#7f8a98", lens: "#b8c0c8" };

export const buildMirrors = (p: any) => {
  const g = new THREE.Group();
  const sheets: { mesh: THREE.Mesh; offAt?: number; onAt?: number; y0: number; h: number }[] = [];
  for (const it of (p.items ?? []) as any[]) {
    const kind = it.kind ?? "wall", [w, h] = it.size ?? [3, 4];
    const holder = new THREE.Group();
    holder.position.set(...((it.pos ?? [0, 4, 0]) as [number, number, number]));
    holder.rotation.set(THREE.MathUtils.degToRad(it.rotX ?? 0), THREE.MathUtils.degToRad(it.rotY ?? 0), 0, "YXZ");
    const res = Math.min(1024, Math.max(256, Math.round(Math.max(w, h) * 160)));
    const glass = new LayeredReflector(new THREE.PlaneGeometry(w, h), {
      color: new THREE.Color(it.tint ?? TINT[kind] ?? TINT.wall), textureWidth: res, textureHeight: Math.round((res * h) / w), clipBias: 0.003,
    });
    holder.add(glass);
    if (kind === "wall" || kind === "window" || kind === "lens") {
      const fw = kind === "wall" ? 0.28 : kind === "lens" ? 0.05 : 0.18;
      const fm = new THREE.MeshStandardMaterial({ color: it.frame ?? (kind === "wall" ? "#7a5232" : "#2a2e34"), roughness: 0.6 });
      for (const [bw, bh, x, y] of [[w + fw * 2, fw, 0, h / 2 + fw / 2], [w + fw * 2, fw, 0, -h / 2 - fw / 2], [fw, h, -w / 2 - fw / 2, 0], [fw, h, w / 2 + fw / 2, 0]] as number[][]) {
        const b = new THREE.Mesh(new THREE.BoxGeometry(bw, bh, fw), fm); b.position.set(x, y, 0.02); b.castShadow = b.receiveShadow = true; holder.add(b);
      }
      // a backing board so the mirror has depth on the wall
      const back = new THREE.Mesh(new THREE.BoxGeometry(w + fw * 2, h + fw * 2, 0.08), fm); back.position.z = -0.06; holder.add(back);
    }
    if (it.sheet) {
      // a cloth draped over the glass, a little bigger than the frame, hanging slightly forward
      const m = new THREE.Mesh(new THREE.BoxGeometry(w + 0.9, h + 0.9, 0.08), new THREE.MeshStandardMaterial({ color: it.sheet.color ?? "#e8e2d4", roughness: 1 }));
      m.position.set(0, -0.15, 0.2); m.castShadow = m.receiveShadow = true; holder.add(m);
      sheets.push({ mesh: m, offAt: it.sheet.offAt, onAt: it.sheet.onAt, y0: -0.15, h });
    }
    g.add(holder);
  }
  // backdrops: walls seen only in mirrors (layer 2), to close a set that is open toward the camera
  for (const bd of (p.backdrops ?? []) as any[]) {
    const [w, h] = bd.size ?? [60, 20];
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ color: bd.color ?? "#e8d8c0", roughness: 0.95 }));
    m.position.set(...((bd.pos ?? [0, h / 2, 10]) as [number, number, number]));
    m.rotation.y = THREE.MathUtils.degToRad(bd.rotY ?? 180);
    m.layers.set(2);
    g.add(m);
  }
  return {
    object: g,
    update: (f: number) => {
      for (const s of sheets) {
        if (s.onAt !== undefined && s.offAt === undefined) {
          // thrown over the glass: drops in from above over 6 frames
          const u = Math.min(1, Math.max(0, (f - s.onAt) / 6)), e = 1 - (1 - u) * (1 - u);
          s.mesh.visible = f >= s.onAt; s.mesh.position.y = s.y0 + (1 - e) * (s.h * 0.8); s.mesh.position.z = 0.2 + (1 - e) * 0.6;
          continue;
        }
        if (s.offAt === undefined) continue;
        // pulled down and away over 10 frames
        const u = Math.min(1, Math.max(0, (f - s.offAt) / 10)), e = u * u * (3 - 2 * u);
        s.mesh.position.y = s.y0 - e * (s.h + 2); s.mesh.position.z = 0.2 + e * 1.2; s.mesh.rotation.x = e * 0.5;
        s.mesh.visible = u < 1;
      }
    },
  };
};
