// Post chain: scene (HDR, linear, MSAA x4) -> selective bloom -> tone map + sRGB -> display-space grade.
// Optional cinematic layer (added for the "moody" looks): depth of field, vignette, a lens mask (binoculars, scope,
// peephole), film grain and split toning. All default to off, so the calibrated looks render exactly as before.
import * as THREE from "three";
import { BokehPass } from "three/examples/jsm/postprocessing/BokehPass.js";
import { EffectComposer } from "three/examples/jsm/postprocessing/EffectComposer.js";
import { RenderPass } from "three/examples/jsm/postprocessing/RenderPass.js";
import { UnrealBloomPass } from "three/examples/jsm/postprocessing/UnrealBloomPass.js";
import { OutputPass } from "three/examples/jsm/postprocessing/OutputPass.js";
import { ShaderPass } from "three/examples/jsm/postprocessing/ShaderPass.js";
import { GTAOPass } from "three/examples/jsm/postprocessing/GTAOPass.js";
export interface PostParams {
  /** "none" | "aces" | "agx" | "neutral" | "reinhard" */
  toneMapping: string;
  exposure: number;
  bloom: { strength: number; radius: number; threshold: number };
  /** ambient occlusion (contact darkening in creases and under feet). radius in studs; omit or intensity 0 = off */
  ao?: { radius: number; intensity: number };
  /** Display-space grade applied after tone mapping + sRGB encoding (like a video grade). */
  grade: {
    saturation: number;
    contrast: number;
    /** screen-blended into RGB (0..1 display units): lifts blacks / tints shadows */
    lift: [number, number, number];
    /** multiplies RGB: tints highlights */
    gain: [number, number, number];
    gamma: number;
    vignette: number;
    /** split toning: tint added to the shadows / to the highlights (display units, e.g. [0, 0.02, 0.06] = teal shadows) */
    shadowTint?: [number, number, number];
    highlightTint?: [number, number, number];
    /** film grain strength (0.02 to 0.05 reads as filmic; 0 = off). Seeded by the frame, so renders stay deterministic */
    grain?: number;
    /** lens mask: "binoculars" | "scope" | "peephole" | "none" */
    mask?: string;
  };
  /** depth of field. `focus` = distance from the camera to the sharp plane (studs); the reel sets it every frame from
   *  the shot's `dof.target`. aperture ~0.0008 (gentle) .. 0.003 (strong close-up blur); maxblur ~0.01 */
  dof?: { focus: number; aperture: number; maxblur: number };
  /** set by the program each frame: drives grain and the focus distance */
  live?: { frame: number; focus?: number };
}

const TONE: Record<string, THREE.ToneMapping> = {
  none: THREE.NoToneMapping,
  aces: THREE.ACESFilmicToneMapping,
  agx: THREE.AgXToneMapping,
  neutral: THREE.NeutralToneMapping,
  reinhard: THREE.ReinhardToneMapping,
};

/** Final display-space grade: gain -> lift -> gamma -> contrast -> saturation -> vignette. */
const GradeShader = {
  uniforms: {
    tDiffuse: { value: null },
    uSaturation: { value: 1 },
    uContrast: { value: 1 },
    uLift: { value: new THREE.Vector3() },
    uGain: { value: new THREE.Vector3(1, 1, 1) },
    uGamma: { value: 1 },
    uVignette: { value: 0 },
    uShadowTint: { value: new THREE.Vector3() },
    uHighlightTint: { value: new THREE.Vector3() },
    uGrain: { value: 0 },
    uSeed: { value: 0 },
    uMask: { value: 0 },
    uAspect: { value: 9 / 16 },
  },
  vertexShader: /* glsl */ `
    varying vec2 vUv;
    void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
  fragmentShader: /* glsl */ `
    uniform sampler2D tDiffuse;
    uniform float uSaturation, uContrast, uGamma, uVignette, uGrain, uSeed, uMask, uAspect;
    uniform vec3 uLift, uGain, uShadowTint, uHighlightTint;
    varying vec2 vUv;
    float h(vec2 p) { return fract(sin(dot(p, vec2(12.9898, 78.233)) + uSeed * 0.6180339) * 43758.5453); }
    void main() {
      vec3 c = texture2D(tDiffuse, vUv).rgb;
      c = c * uGain + uLift * (1.0 - c);
      c = pow(max(c, 0.0), vec3(1.0 / uGamma));
      c = (c - 0.5) * uContrast + 0.5;
      float y = dot(c, vec3(0.2126, 0.7152, 0.0722));
      c = mix(vec3(y), c, uSaturation);
      float yy = dot(c, vec3(0.2126, 0.7152, 0.0722));
      c += uShadowTint * (1.0 - smoothstep(0.0, 0.55, yy)) + uHighlightTint * smoothstep(0.45, 1.0, yy);
      vec2 d = vUv - 0.5;
      c *= 1.0 - uVignette * dot(d, d) * 2.0;
      if (uGrain > 0.0) c += (h(floor(vUv * vec2(720.0, 1280.0))) - 0.5) * uGrain;
      // lens masks, measured in a frame with square units (x scaled by the aspect)
      vec2 q = vec2(d.x * uAspect, d.y);
      if (uMask > 0.5 && uMask < 1.5) {                        // binoculars: two overlapping circles
        float r = 0.34 * uAspect + 0.02;
        float m = min(length(q - vec2(-0.16 * uAspect, 0.0)), length(q - vec2(0.16 * uAspect, 0.0)));
        c *= 1.0 - smoothstep(r - 0.015, r + 0.005, m);
        c *= 1.0 - 0.35 * smoothstep(r * 0.6, r, m);
      } else if (uMask > 1.5 && uMask < 2.5) {                 // scope: one circle with a thin cross
        float r = 0.46 * uAspect, m = length(q);
        c *= 1.0 - smoothstep(r - 0.01, r + 0.004, m);
        c *= 1.0 - 0.3 * smoothstep(r * 0.65, r, m);
        float line = (1.0 - smoothstep(0.0012, 0.0028, abs(q.x))) + (1.0 - smoothstep(0.0012, 0.0028, abs(q.y)));
        c = mix(c, vec3(0.02), clamp(line, 0.0, 1.0) * step(m, r) * 0.85);
      } else if (uMask > 2.5) {                                // peephole: small circle, strong fish-eye darkening
        float r = 0.42 * uAspect, m = length(q);
        c *= 1.0 - smoothstep(r - 0.03, r + 0.01, m);
        c *= 1.0 - 0.6 * smoothstep(r * 0.4, r, m);
      }
      gl_FragColor = vec4(clamp(c, 0.0, 1.0), 1.0);
    }`,
};

/** tone mapping lives on the renderer, so it is re-applied whenever the active shot changes */
export function applyToneMapping(gl: THREE.WebGLRenderer, post: PostParams): void {
  gl.setPixelRatio(1);
  gl.outputColorSpace = THREE.SRGBColorSpace;
  gl.toneMapping = TONE[post.toneMapping] ?? THREE.NoToneMapping;
  gl.toneMappingExposure = post.exposure;
  gl.shadowMap.enabled = true;
  gl.shadowMap.type = THREE.PCFSoftShadowMap;
}

/**
 * Scene (HDR, linear, MSAA x4) -> bloom -> tone map + sRGB -> grade.
 * Returns a composer; call composer.render() once per frame.
 */
export function makePipeline(
  gl: THREE.WebGLRenderer,
  scene: THREE.Scene,
  camera: THREE.Camera,
  width: number,
  height: number,
  post: PostParams,
): EffectComposer {
  applyToneMapping(gl, post);

  const target = new THREE.WebGLRenderTarget(width, height, { type: THREE.HalfFloatType, samples: 4 });
  const composer = new EffectComposer(gl, target);
  composer.setPixelRatio(1);
  composer.setSize(width, height);
  composer.addPass(new RenderPass(scene, camera));
  if (post.ao && post.ao.intensity > 0) {
    // The pass builds its sampling-noise texture from Math.random, which differs in every render tab. Feed it a
    // seeded generator while it is constructed so every tab gets the same texture.
    const realRandom = Math.random;
    let s = 0x2f6e2b1;
    Math.random = () => {
      s = (s + 0x6d2b79f5) | 0;
      let t = Math.imul(s ^ (s >>> 15), 1 | s);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
    const ao = new GTAOPass(scene, camera, width, height);
    Math.random = realRandom;
    // The pass re-renders the scene with a normal material. Sprites, transparent objects and anything that does not
    // write depth (sky dome, glows, mist) must sit that out, or they occlude like solid walls.
    const hidden: THREE.Object3D[] = [];
    const pass = ao as unknown as { _overrideVisibility: () => void; _restoreVisibility: () => void };
    pass._overrideVisibility = () => {
      scene.traverse((o) => {
        const m = (o as THREE.Mesh).material as THREE.Material | THREE.Material[] | undefined;
        const mats = m ? (Array.isArray(m) ? m : [m]) : [];
        const skip = (o as THREE.Sprite).isSprite || (o as THREE.Points).isPoints || (o as THREE.Line).isLine || mats.some((x) => x.transparent || !x.depthWrite);
        if (skip && o.visible) { o.visible = false; hidden.push(o); }
      });
    };
    pass._restoreVisibility = () => { hidden.forEach((o) => (o.visible = true)); hidden.length = 0; };
    ao.updateGtaoMaterial({ radius: post.ao.radius, distanceExponent: 1, thickness: 1, scale: 1, samples: 16 });
    ao.blendIntensity = post.ao.intensity;
    composer.addPass(ao);
  }
  if (post.dof && post.dof.aperture > 0) {
    const bokeh = new BokehPass(scene, camera, { focus: post.dof.focus, aperture: post.dof.aperture, maxblur: post.dof.maxblur });
    // the depth pre-pass draws every object with a solid depth material: hide sprites, particles, glows and mist so
    // they do not read as solid walls (same rule as the AO pass)
    const hidden: THREE.Object3D[] = [];
    const baseRender = bokeh.render.bind(bokeh);
    bokeh.render = (r, w, rd, dt, mask) => {
      scene.traverse((o) => {
        const m = (o as THREE.Mesh).material as THREE.Material | THREE.Material[] | undefined;
        const mats = m ? (Array.isArray(m) ? m : [m]) : [];
        const skip = (o as THREE.Sprite).isSprite || (o as THREE.Points).isPoints || mats.some((x) => x.transparent || !x.depthWrite);
        if (skip && o.visible) { o.visible = false; hidden.push(o); }
      });
      // depth pass only sees solid geometry; the bokeh composite then uses the full colour buffer
      const origRender = r.render.bind(r);
      let first = true;
      r.render = (sc: THREE.Object3D, cam: THREE.Camera) => {
        origRender(sc, cam);
        if (first) { first = false; hidden.forEach((o) => (o.visible = true)); hidden.length = 0; }
      };
      if (post.live?.focus !== undefined) (bokeh.uniforms as any)["focus"].value = post.live.focus;
      try { baseRender(r, w, rd, dt, mask); } finally { r.render = origRender; hidden.forEach((o) => (o.visible = true)); hidden.length = 0; }
    };
    composer.addPass(bokeh);
  }
  if (post.bloom.strength > 0) {
    composer.addPass(
      new UnrealBloomPass(new THREE.Vector2(width, height), post.bloom.strength, post.bloom.radius, post.bloom.threshold),
    );
  }
  composer.addPass(new OutputPass());
  const grade = new ShaderPass(GradeShader);
  grade.uniforms.uSaturation.value = post.grade.saturation;
  grade.uniforms.uContrast.value = post.grade.contrast;
  grade.uniforms.uLift.value.set(...post.grade.lift);
  grade.uniforms.uGain.value.set(...post.grade.gain);
  grade.uniforms.uGamma.value = post.grade.gamma;
  grade.uniforms.uVignette.value = post.grade.vignette;
  grade.uniforms.uShadowTint.value.set(...(post.grade.shadowTint ?? [0, 0, 0]));
  grade.uniforms.uHighlightTint.value.set(...(post.grade.highlightTint ?? [0, 0, 0]));
  grade.uniforms.uGrain.value = post.grade.grain ?? 0;
  grade.uniforms.uMask.value = ({ binoculars: 1, scope: 2, peephole: 3 } as Record<string, number>)[post.grade.mask ?? "none"] ?? 0;
  grade.uniforms.uAspect.value = width / height;
  composer.addPass(grade);
  // per-frame values (grain seed) are read just before each render
  (composer as any).__beforeRender = () => { grade.uniforms.uSeed.value = Math.floor(post.live?.frame ?? 0) % 997; };
  return composer;
}
