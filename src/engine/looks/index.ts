// Look presets: sky + fog + light rig + post chain. One look per shot. Values are tuned by the comparison loop.
import * as THREE from "three";
import { Registry } from "../core/registry";
import type { PostParams } from "../post/pipeline";
import { buildSky, type SkyParams } from "./sky";

export type LookPreset = {
  sky: SkyParams;
  fog: { color: string; density: number };
  lights: {
    hemi: { sky: string; ground: string; intensity: number };
    /** direction the key light comes FROM */
    key: { color: string; intensity: number; from: [number, number, number]; shadow?: boolean };
  };
  post: PostParams;
};
export const looks = new Registry<LookPreset>("look");

/** DAY_COOL as calibrated on reference frame f00490 (overcast-cool variant: soft key, strong sky fill). */
looks.add("DAY_COOL", {
  sky: { top: "#cfdef7", horizon: "#c2d2ec", gradientHeight: 0.35, haze: "#c2d2ec", hazeHeight: 0.02, cloudLight: "#ffffff", cloudDark: "#c0c8d8", cloudCover: 0, cloudScale: 1, cloudSeed: 0 },
  fog: { color: "#c0cae4", density: 0.0045 },
  lights: { hemi: { sky: "#f1eef6", ground: "#9a959e", intensity: 1.42 }, key: { color: "#ffffff", intensity: 0.86, from: [-0.3, 1, 0.8], shadow: true } },
  post: { toneMapping: "none", exposure: 1, bloom: { strength: 0.25, radius: 0.6, threshold: 0.9 }, grade: { saturation: 1, contrast: 1, lift: [0, 0, 0], gain: [1, 1, 1], gamma: 1, vignette: 0 } },
});

/** NIGHT_EMBER as calibrated on reference frame f01779 (62.5 composite): warm key from the camera side, maroon sky, no tone curve. */
looks.add("NIGHT_EMBER", {"sky": {"top": "#241312", "horizon": "#6a372c", "gradientHeight": 0.5, "haze": "#70392c", "hazeHeight": 0.03, "cloudLight": "#6a372c", "cloudDark": "#2a1614", "cloudCover": 0.2, "cloudScale": 1, "cloudSeed": 3}, "fog": {"color": "#5a2a1e", "density": 0.004}, "lights": {"hemi": {"sky": "#8a5a50", "ground": "#2a1410", "intensity": 1.1}, "key": {"color": "#ffc49a", "intensity": 3.3, "from": [-0.35, 0.6, 0.8], "shadow": true}}, "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.6, "radius": 0.85, "threshold": 0.9}, "ao": {"radius": 1.5, "intensity": 1}, "grade": {"saturation": 1.05, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.05, 0.97, 0.9], "gamma": 1, "vignette": 0}}});

/** DAY_SUN: hard-sun daylight as calibrated on the aerial reference frame f00050 (strong key, very thin haze). */
looks.add("DAY_SUN", {"sky": {"top": "#9a9db4", "horizon": "#a7afc9", "gradientHeight": 0.25, "haze": "#d5dff1", "hazeHeight": 0.035, "cloudLight": "#c4c8d6", "cloudDark": "#8c8fa6", "cloudCover": 0.55, "cloudScale": 1.2, "cloudSeed": 3}, "fog": {"color": "#c5cee0", "density": 8e-05}, "lights": {"hemi": {"sky": "#dfe6ff", "ground": "#9a948c", "intensity": 0.9}, "key": {"color": "#fff4e6", "intensity": 3, "from": [-0.8, 0.75, 0.35], "shadow": true}}, "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.15, "radius": 0.6, "threshold": 0.95}, "grade": {"saturation": 1, "contrast": 1, "lift": [0, 0, 0], "gain": [1, 1, 1], "gamma": 1, "vignette": 0}}});

/** Starting values taken from the measured look data (reconstruction/data/lighting/looks.json). NOT yet calibrated
 *  against a reference frame: the two looks that were calibrated both needed large corrections from such values. */
looks.add("RAIN_OVERCAST", {"sky": {"top": "#868fa0", "horizon": "#9aa1b3", "gradientHeight": 0.5, "haze": "#9aa1b3", "hazeHeight": 0.03, "cloudLight": "#ffffff", "cloudDark": "#9aa1b3", "cloudCover": 0.0, "cloudScale": 1, "cloudSeed": 2}, "fog": {"color": "#8a93a4", "density": 0.02}, "lights": {"hemi": {"sky": "#aab4c6", "ground": "#70757f", "intensity": 1.6}, "key": {"color": "#dfe6f2", "intensity": 0.6, "from": [0.2, 1, 0.5], "shadow": false}}, "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.1, "radius": 0.5, "threshold": 1.0}, "ao": {"radius": 1.0, "intensity": 0.8}, "grade": {"saturation": 0.85, "contrast": 0.8, "lift": [0, 0, 0], "gain": [1, 1, 1], "gamma": 1, "vignette": 0}}});
looks.add("FIRE_WARM", {"sky": {"top": "#e8a590", "horizon": "#f2c8a8", "gradientHeight": 0.5, "haze": "#f2c8a8", "hazeHeight": 0.03, "cloudLight": "#ffffff", "cloudDark": "#f2c8a8", "cloudCover": 0.2, "cloudScale": 1, "cloudSeed": 2}, "fog": {"color": "#c98a78", "density": 0.004}, "lights": {"hemi": {"sky": "#e8a590", "ground": "#5a2a26", "intensity": 0.55}, "key": {"color": "#ffd9b8", "intensity": 1.7, "from": [0.4, 0.77, 0.5], "shadow": true}}, "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.45, "radius": 0.7, "threshold": 0.9}, "ao": {"radius": 1.5, "intensity": 1}, "grade": {"saturation": 1.15, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.12, 1.0, 0.88], "gamma": 1, "vignette": 0}}});
looks.add("PEACH_HIGHKEY", {"sky": {"top": "#f4c2a2", "horizon": "#fdeedd", "gradientHeight": 0.5, "haze": "#fdeedd", "hazeHeight": 0.03, "cloudLight": "#ffffff", "cloudDark": "#fbe2c5", "cloudCover": 0.15, "cloudScale": 1, "cloudSeed": 2}, "fog": {"color": "#f8dcc8", "density": 0.003}, "lights": {"hemi": {"sky": "#fff2e6", "ground": "#b89a8c", "intensity": 2.2}, "key": {"color": "#ffe2c4", "intensity": 3.0, "from": [-0.6, 0.5, 0.5], "shadow": true}}, "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.4, "radius": 0.9, "threshold": 0.92}, "ao": {"radius": 1.5, "intensity": 1}, "grade": {"saturation": 0.92, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.04, 1.0, 0.95], "gamma": 1, "vignette": 0}}});
looks.add("DUSK_MAGENTA", {"sky": {"top": "#b784a3", "horizon": "#cd91aa", "gradientHeight": 0.5, "haze": "#cd91aa", "hazeHeight": 0.03, "cloudLight": "#ffffff", "cloudDark": "#cd91aa", "cloudCover": 0.15, "cloudScale": 1, "cloudSeed": 2}, "fog": {"color": "#b88aa2", "density": 0.003}, "lights": {"hemi": {"sky": "#b98aa8", "ground": "#3a1c22", "intensity": 0.8}, "key": {"color": "#ffb49a", "intensity": 1.2, "from": [0.6, 0.21, 0.6], "shadow": true}}, "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 1.0}, "ao": {"radius": 1.5, "intensity": 1}, "grade": {"saturation": 1.1, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.0, 0.95, 0.98], "gamma": 1, "vignette": 0}}});
looks.add("INTERIOR_NEUTRAL", {"sky": {"top": "#cfd9e6", "horizon": "#e6ecf2", "gradientHeight": 0.5, "haze": "#e6ecf2", "hazeHeight": 0.03, "cloudLight": "#ffffff", "cloudDark": "#e6ecf2", "cloudCover": 0.0, "cloudScale": 1, "cloudSeed": 2}, "fog": {"color": "#d8d0c8", "density": 0.0005}, "lights": {"hemi": {"sky": "#cfc6bc", "ground": "#6b5a4c", "intensity": 0.9}, "key": {"color": "#fff0dc", "intensity": 2.5, "from": [-0.8, 0.64, 0.25], "shadow": true}}, "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.25, "radius": 0.6, "threshold": 1.0}, "ao": {"radius": 1.2, "intensity": 1.2}, "grade": {"saturation": 1.0, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.05, 1.0, 0.92], "gamma": 1, "vignette": 0}}});

// ---------------------------------------------------------------- dawn looks (added 2026-12-08, "sunrise")
// Three stages of the same morning; the "sun" effect adds the disc, the pink line and a warm key that grows as it rises.
/** PREDAWN: five o'clock, before anyone sings: deep indigo sky, a faint rose band low down, cool fill. Light faces with
 *  practicals (lamps, lit windows) or a FACEKEY. Also the "sky stayed black" days (with the sun's line at 0). */
looks.add("PREDAWN", {"sky": {"top": "#0a0e26", "horizon": "#3a2a52", "gradientHeight": 0.35, "haze": "#5a3a5e", "hazeHeight": 0.04, "cloudLight": "#4a3a62", "cloudDark": "#12142a", "cloudCover": 0.25, "cloudScale": 1.2, "cloudSeed": 11}, "fog": {"color": "#22203e", "density": 0.0042}, "lights": {"hemi": {"sky": "#5a6aa8", "ground": "#14121e", "intensity": 0.75}, "key": {"color": "#b8c0ff", "intensity": 1.3, "from": [0.4, 0.75, 0.55], "shadow": true}}, "post": {"toneMapping": "aces", "exposure": 1.15, "bloom": {"strength": 0.5, "radius": 0.6, "threshold": 0.8}, "ao": {"radius": 1.5, "intensity": 1.1}, "grade": {"saturation": 1.1, "contrast": 1.08, "lift": [0.01, 0.005, 0.03], "gain": [1.0, 0.97, 1.02], "gamma": 1, "vignette": 0.15}}});
/** DAWN_PINK: the sky already pink over the roof, the sun just under the hill: violet top, hot pink and peach horizon. */
looks.add("DAWN_PINK", {"sky": {"top": "#2a2a6a", "horizon": "#ff9ab0", "gradientHeight": 0.42, "haze": "#ffc0a8", "hazeHeight": 0.05, "cloudLight": "#ffb0c0", "cloudDark": "#5a3a7a", "cloudCover": 0.35, "cloudScale": 1.3, "cloudSeed": 12}, "fog": {"color": "#b87a9a", "density": 0.0035}, "lights": {"hemi": {"sky": "#c8a0d8", "ground": "#3a2632", "intensity": 1.05}, "key": {"color": "#ffb8b0", "intensity": 1.6, "from": [0.1, 0.35, -0.9], "shadow": true}}, "post": {"toneMapping": "agx", "exposure": 1.2, "bloom": {"strength": 0.5, "radius": 0.75, "threshold": 0.82}, "ao": {"radius": 1.5, "intensity": 1}, "grade": {"saturation": 1.15, "contrast": 1.05, "lift": [0.01, 0.0, 0.02], "gain": [1.05, 0.98, 1.0], "gamma": 1, "vignette": 0.1}}});
/** SUNRISE_GOLD: the sun has cleared the hill: warm gold light low from -z, blue-lilac shadows, a bright warm haze. */
looks.add("SUNRISE_GOLD", {"sky": {"top": "#4a6ab8", "horizon": "#ffc888", "gradientHeight": 0.5, "haze": "#ffe0b0", "hazeHeight": 0.06, "cloudLight": "#ffe0c0", "cloudDark": "#b88aa0", "cloudCover": 0.3, "cloudScale": 1.3, "cloudSeed": 12}, "fog": {"color": "#f0c8a0", "density": 0.003}, "lights": {"hemi": {"sky": "#b8c8f0", "ground": "#5a4038", "intensity": 1.1}, "key": {"color": "#ffd098", "intensity": 3.2, "from": [0.15, 0.3, -0.9], "shadow": true}}, "post": {"toneMapping": "agx", "exposure": 1.2, "bloom": {"strength": 0.5, "radius": 0.8, "threshold": 0.82}, "ao": {"radius": 1.5, "intensity": 1}, "grade": {"saturation": 1.15, "contrast": 1.06, "lift": [0.01, 0.0, 0.02], "gain": [1.06, 1.0, 0.95], "gamma": 1, "vignette": 0}}});

/** add sky, fog and lights to a scene. The shadow box is fitted once around `focus` (never per frame). */
export const applyLook = (scene: THREE.Scene, look: LookPreset, focus = new THREE.Vector3(0, 2, 0), shadowExtent = 14) => {
  scene.add(buildSky(look.sky));
  scene.fog = new THREE.FogExp2(look.fog.color, look.fog.density);
  const l = look.lights;
  scene.add(new THREE.HemisphereLight(l.hemi.sky, l.hemi.ground, l.hemi.intensity));
  const key = new THREE.DirectionalLight(l.key.color, l.key.intensity);
  key.position.copy(focus).addScaledVector(new THREE.Vector3(...l.key.from).normalize(), shadowExtent * 3);
  key.target.position.copy(focus);
  if (l.key.shadow !== false) {
    key.castShadow = true;
    key.shadow.mapSize.set(4096, 4096);
    Object.assign(key.shadow.camera, { left: -shadowExtent, right: shadowExtent, top: shadowExtent, bottom: -shadowExtent, near: 1, far: shadowExtent * 6 });
    key.shadow.bias = -0.0005;
    key.shadow.normalBias = shadowExtent * 0.002;
    key.shadow.radius = 4;
  }
  scene.add(key, key.target);
  return key;
};

/** soft dark blob under a character: the reference shows ground at luma ~9 directly under the feet */
export const contactShadow = (size = 3.2, opacity = 0.75) => {
  const c = document.createElement("canvas");
  c.width = c.height = 128;
  const g = c.getContext("2d")!;
  const grd = g.createRadialGradient(64, 64, 4, 64, 64, 64);
  grd.addColorStop(0, `rgba(0,0,0,${opacity})`);
  grd.addColorStop(0.55, `rgba(0,0,0,${opacity * 0.45})`);
  grd.addColorStop(1, "rgba(0,0,0,0)");
  g.fillStyle = grd;
  g.fillRect(0, 0, 128, 128);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(size, size * 0.62), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false }));
  m.rotation.x = -Math.PI / 2;
  m.position.y = 0.02;
  m.renderOrder = 1;
  return m;
};

/** DAY_FAIR: summer-fair daylight for the "lanterns" square, built from the lessons (lab/lessons.md): a blue sky with
 *  cumulus (cloudCover 0.35, bright cloudLight), haze (fog 0.004, pale blue), a warm key with visible shadows, bloom 0.3.
 *  Guess: not yet calibrated against a reference frame. */
looks.add("DAY_FAIR", {"sky": {"top": "#4f8fdc", "horizon": "#b9d4f0", "gradientHeight": 0.4, "haze": "#e2ecf7", "hazeHeight": 0.04, "cloudLight": "#ffffff", "cloudDark": "#b4c2d8", "cloudCover": 0.35, "cloudScale": 1.1, "cloudSeed": 5}, "fog": {"color": "#c9dbef", "density": 0.004}, "lights": {"hemi": {"sky": "#dbe6ff", "ground": "#9a8a76", "intensity": 1.05}, "key": {"color": "#fff0d6", "intensity": 3.0, "from": [-0.55, 0.7, 0.55], "shadow": true}}, "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.92}, "ao": {"radius": 1.5, "intensity": 1}, "grade": {"saturation": 1.05, "contrast": 1.02, "lift": [0, 0, 0], "gain": [1.02, 1.0, 0.97], "gamma": 1, "vignette": 0}}});

// ---------------------------------------------------------------- cinematic looks (2026-12-03)
// Built after studying the user's example shorts: low ambient light so the PRACTICAL lights (shot "lights": lamps,
// candles, windows, rims) make pools of light and shadow; haze so the background falls away; a filmic tone curve,
// vignette and split toning. Use them with practicals: on their own they are deliberately dark.
// Guesses tuned by eye on the lookdev stills, not calibrated against a reference frame.

/** NIGHT_MOODY: blue moonlit night. Cool key from high behind, deep blue haze, teal shadows. Add warm practicals
 *  (windows, lanterns, string lights) for the warm/cool contrast the examples use. */
looks.add("NIGHT_MOODY", {"sky": {"top": "#070b18", "horizon": "#26344f", "gradientHeight": 0.45, "haze": "#2c3b58", "hazeHeight": 0.05, "cloudLight": "#3a4a68", "cloudDark": "#0c1222", "cloudCover": 0.3, "cloudScale": 1.2, "cloudSeed": 7}, "fog": {"color": "#1a2640", "density": 0.0055}, "lights": {"hemi": {"sky": "#3c5080", "ground": "#0c0e14", "intensity": 0.6}, "key": {"color": "#a8c0ff", "intensity": 1.5, "from": [-0.45, 0.75, 0.55], "shadow": true}}, "post": {"toneMapping": "aces", "exposure": 1.1, "bloom": {"strength": 0.5, "radius": 0.6, "threshold": 0.8}, "ao": {"radius": 1.5, "intensity": 1.2}, "grade": {"saturation": 1.1, "contrast": 1.12, "lift": [0.0, 0.01, 0.03], "gain": [0.98, 1.0, 1.06], "gamma": 1.0, "vignette": 0.55, "shadowTint": [0, 0.012, 0.035], "highlightTint": [0.03, 0.015, 0], "grain": 0.025}}});

/** INTERIOR_CANDLE: a dark room lit by candles, fires and lamps. Very little ambient; the practicals do the work. */
looks.add("INTERIOR_CANDLE", {"sky": {"top": "#1a120c", "horizon": "#2a1c12", "gradientHeight": 0.5, "haze": "#2a1c12", "hazeHeight": 0.03, "cloudLight": "#2a1c12", "cloudDark": "#1a120c", "cloudCover": 0.0, "cloudScale": 1, "cloudSeed": 1}, "fog": {"color": "#140e0c", "density": 0.009}, "lights": {"hemi": {"sky": "#4a5878", "ground": "#140e0a", "intensity": 0.32}, "key": {"color": "#ffcf9a", "intensity": 0.35, "from": [-0.6, 0.7, 0.4], "shadow": true}}, "post": {"toneMapping": "aces", "exposure": 1.0, "bloom": {"strength": 0.45, "radius": 0.55, "threshold": 0.85}, "ao": {"radius": 1.4, "intensity": 1.3}, "grade": {"saturation": 1.1, "contrast": 1.12, "lift": [0.0, 0.004, 0.012], "gain": [1.03, 1.0, 0.95], "gamma": 1.0, "vignette": 0.75, "shadowTint": [0.0, 0.01, 0.03], "highlightTint": [0.025, 0.01, 0], "grain": 0.025}}});

/** GOLDEN_HOUR: low orange sun raking across the scene, long shadows, purple-blue fill, glowing haze. */
looks.add("GOLDEN_HOUR", {"sky": {"top": "#4a5a9a", "horizon": "#ffa860", "gradientHeight": 0.55, "haze": "#ffc890", "hazeHeight": 0.06, "cloudLight": "#ffd0a0", "cloudDark": "#8a5a7a", "cloudCover": 0.35, "cloudScale": 1.3, "cloudSeed": 4}, "fog": {"color": "#e0a080", "density": 0.006}, "lights": {"hemi": {"sky": "#8a90c8", "ground": "#4a3028", "intensity": 0.8}, "key": {"color": "#ffb070", "intensity": 3.6, "from": [-0.85, 0.28, -0.35], "shadow": true}}, "post": {"toneMapping": "agx", "exposure": 1.2, "bloom": {"strength": 0.55, "radius": 0.8, "threshold": 0.8}, "ao": {"radius": 1.5, "intensity": 1}, "grade": {"saturation": 1.18, "contrast": 1.08, "lift": [0.01, 0.0, 0.02], "gain": [1.06, 0.98, 0.9], "gamma": 1.0, "vignette": 0.4, "shadowTint": [0.01, 0.0, 0.03], "highlightTint": [0.04, 0.015, 0], "grain": 0.02}}});

/** INTERIOR_SUNBEAM: a daytime room lit through its windows: bright shafts and pools on the floor, the rest in soft
 *  warm shade. Add a "shaft" effect and a gobo spot light ("window" or "blinds") on the window. */
looks.add("INTERIOR_SUNBEAM", {"sky": {"top": "#cfe0f8", "horizon": "#f2ead8", "gradientHeight": 0.5, "haze": "#f2ead8", "hazeHeight": 0.03, "cloudLight": "#ffffff", "cloudDark": "#e6ecf2", "cloudCover": 0.0, "cloudScale": 1, "cloudSeed": 2}, "fog": {"color": "#8a7a68", "density": 0.006}, "lights": {"hemi": {"sky": "#d8cfc4", "ground": "#4a3a2c", "intensity": 0.7}, "key": {"color": "#fff0dc", "intensity": 0.8, "from": [-0.8, 0.64, 0.25], "shadow": true}}, "post": {"toneMapping": "agx", "exposure": 1.25, "bloom": {"strength": 0.5, "radius": 0.7, "threshold": 0.8}, "ao": {"radius": 1.3, "intensity": 1.3}, "grade": {"saturation": 1.08, "contrast": 1.08, "lift": [0.01, 0.005, 0.0], "gain": [1.05, 1.0, 0.93], "gamma": 1.0, "vignette": 0.4, "shadowTint": [0, 0.006, 0.016], "highlightTint": [0.03, 0.015, 0], "grain": 0.02}}});

/** WEST_DAY (added 2026-12-05, "sheriff"): hot desert afternoon. Deep blue sky fading to a dusty horizon, warm haze that
 *  pushes the mesas back without washing them out, a strong warm key from the camera side, warm bounce off the dirt. */
looks.add("WEST_DAY", {"sky": {"top": "#3f7fd0", "horizon": "#e8d2b0", "gradientHeight": 0.45, "haze": "#efd8b8", "hazeHeight": 0.05, "cloudLight": "#ffffff", "cloudDark": "#c8b8b0", "cloudCover": 0.3, "cloudScale": 1.2, "cloudSeed": 9}, "fog": {"color": "#e6cfae", "density": 0.0032}, "lights": {"hemi": {"sky": "#d8e4ff", "ground": "#b0805a", "intensity": 1.1}, "key": {"color": "#ffe2b8", "intensity": 3.2, "from": [-0.6, 0.62, 0.5], "shadow": true}}, "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.9}, "ao": {"radius": 1.5, "intensity": 1}, "grade": {"saturation": 1.1, "contrast": 1.05, "lift": [0.01, 0, 0], "gain": [1.05, 1.0, 0.93], "gamma": 1, "vignette": 0.15}}});
