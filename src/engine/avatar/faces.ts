// Flat hand-drawn face decals. Coordinates are (u, v) in the head's front bounding square (0..1, origin top-left),
// measured on the reference: eye centres (0.33, 0.44) / (0.67, 0.44), eye radius 0.115, mouth centre (0.5, 0.85),
// line width 0.022. A face is a combination of eyes + brows + mouth (+ overlays); expressions are named combinations.
// 2026-12-03 (faces pack): new eyes (star, heart, spiral, wink, wide, sleepy, squint, teary), brows (raised, flat,
// skeptic, sad), mouths (grin, tongue, pout, cat, lopsided, gasp, cry, bite), overlays (tears, stream, sweat, blush,
// gloom, vein, sparkles), per-character face features (lashes, freckles, iris colour, resting brows, nose, mole) and
// an animation phase so overlays and special eyes move from frame to frame.
export type Eyes = "open" | "closedWavy" | "arcs" | "hollow" | "halfLid" | "chevron" | "dots" | "lines"
  | "star" | "heart" | "spiral" | "wink" | "wide" | "sleepy" | "squint" | "teary";
export type Brows = "none" | "angry" | "worried" | "oneArch" | "raised" | "flat" | "skeptic" | "sad";
export type Mouth = "smallD" | "bigD" | "frown" | "dash" | "smirk" | "grit" | "teethGrid" | "zigzag" | "smileU" | "wideU" | "o" | "scream" | "wavy"
  | "grin" | "tongue" | "pout" | "cat" | "lopsided" | "gasp" | "cry" | "bite";
export type Overlay = "tears" | "stream" | "sweat" | "blush" | "gloom" | "vein" | "sparkles";
export type FaceSpec = { eyes: Eyes; brows?: Brows; mouth: Mouth; look?: [number, number]; cheeks?: boolean; fx?: Overlay[] };
/** what makes one character's face differ from another's (cast.json "face"); all optional */
export type FaceFeatures = {
  lashes?: boolean; freckles?: string; iris?: string; brows?: "none" | "soft" | "thick" | "bushy";
  nose?: "curve" | "dot" | "button" | "none"; mole?: boolean; blush?: boolean; skull?: string;
  // face proportions (2026-12-06, pig-pet: "everyone should not have the same exact face", zaiyh)
  eyeSize?: number; eyeGap?: number; eyeY?: number; eyeShape?: "round" | "tall" | "wide"; lid?: boolean;
  mouthWidth?: number; mouthY?: number;
};
/** per-frame changes laid over an expression: a talking mouth, a blink, where the eyes look, animation phase (0..7),
 *  extra overlays, one-eye wink, forced eyes or mouth (face animations) */
export type FaceOpts = {
  mouth?: Mouth; blink?: boolean; look?: [number, number]; phase?: number; fx?: Overlay[]; wink?: boolean;
  eyes?: Eyes; forceMouth?: Mouth; feat?: FaceFeatures;
  /** skin turning blue (liars-blue): n = nose patch, e = ear patches, a = all of the head, 0..1 each; c = the blue */
  blue?: { n: number; e: number; a: number; c: string };
};
const LOCKED_MOUTHS: Mouth[] = ["scream", "grit", "teethGrid", "zigzag", "cry", "tongue", "cat", "bite"]; // too specific to be replaced by a talking mouth
const BLINKABLE: Eyes[] = ["open", "halfLid", "hollow", "dots", "wide", "teary", "sleepy"];
/** eyes that move by themselves when given a phase */
export const ANIMATED_EYES: Eyes[] = ["star", "heart", "spiral", "teary"];
export const faceKey = (name: string, o?: FaceOpts) => name + (o ? JSON.stringify(o) : "");

export const EXPRESSIONS: Record<string, FaceSpec> = {
  neutralTalk: { eyes: "open", mouth: "smallD" }, // E01
  laugh: { eyes: "closedWavy", mouth: "bigD" }, // E02
  bigHappy: { eyes: "open", mouth: "bigD" }, // E03
  angryTalk: { eyes: "open", brows: "angry", mouth: "smallD" }, // E04
  angryFrown: { eyes: "open", brows: "angry", mouth: "frown" }, // E05
  smug: { eyes: "halfLid", brows: "oneArch", mouth: "smirk" }, // E06
  hollowShock: { eyes: "hollow", mouth: "grit" }, // E07
  deadpan: { eyes: "lines", mouth: "wavy" }, // E08
  blank: { eyes: "open", mouth: "dash" }, // E09
  worried: { eyes: "open", brows: "worried", mouth: "frown", look: [0.03, 0] }, // E10
  disgust: { eyes: "chevron", mouth: "o", cheeks: true }, // E11
  scream: { eyes: "open", mouth: "scream" }, // E12
  nervous: { eyes: "open", brows: "worried", mouth: "zigzag" }, // E13
  grittedAngry: { eyes: "open", brows: "angry", mouth: "teethGrid" }, // E14
  happyArcs: { eyes: "arcs", mouth: "smileU" }, // E15
  dotSmile: { eyes: "dots", mouth: "wideU" }, // E16
  eyesClosedTalk: { eyes: "lines", mouth: "smallD" },
  mouthSmall: { eyes: "open", mouth: "o" },
  // ---------------------------------------------------------------- faces pack (2026-12-03)
  starstruck: { eyes: "star", mouth: "bigD", fx: ["sparkles"] },
  inLove: { eyes: "heart", mouth: "smileU", fx: ["blush"] },
  dizzy: { eyes: "spiral", mouth: "wavy" },
  wink: { eyes: "wink", brows: "raised", mouth: "grin" },
  cheeky: { eyes: "wink", mouth: "tongue" },
  grin: { eyes: "open", mouth: "grin" },
  crying: { eyes: "teary", brows: "sad", mouth: "cry", fx: ["tears"] },
  sobbing: { eyes: "closedWavy", brows: "sad", mouth: "cry", fx: ["stream"] },
  holdingTears: { eyes: "teary", brows: "sad", mouth: "bite" },
  sleepy: { eyes: "sleepy", mouth: "o" },
  sweatSmile: { eyes: "arcs", mouth: "lopsided", fx: ["sweat"] },
  pout: { eyes: "open", brows: "sad", mouth: "pout", fx: ["blush"] },
  determined: { eyes: "open", brows: "flat", mouth: "grit" },
  suspicious: { eyes: "halfLid", brows: "skeptic", mouth: "dash", look: [0.04, 0] },
  shocked: { eyes: "wide", brows: "raised", mouth: "gasp" },
  surprised: { eyes: "open", brows: "raised", mouth: "o" },
  embarrassed: { eyes: "squint", mouth: "wavy", fx: ["blush", "sweat"] },
  gloomy: { eyes: "halfLid", brows: "sad", mouth: "frown", fx: ["gloom"] },
  fuming: { eyes: "open", brows: "angry", mouth: "teethGrid", fx: ["vein"] },
  catSmile: { eyes: "arcs", mouth: "cat" },
  thinking: { eyes: "open", brows: "skeptic", mouth: "pout", look: [0.03, -0.04] },
  squeeze: { eyes: "squint", brows: "angry", mouth: "grit" },
  proud: { eyes: "lines", brows: "raised", mouth: "grin" },
  awkward: { eyes: "open", brows: "sad", mouth: "lopsided", fx: ["sweat"], look: [-0.03, 0] },
  // added 2026-12-05 ("pirate"): a hard, unsmiling resting face (the swordsman)
  stern: { eyes: "halfLid", brows: "flat", mouth: "dash" },
  sternTalk: { eyes: "halfLid", brows: "flat", mouth: "smallD" },
  // added 2026-12-07 (retention: swing between good and bad feelings every few seconds, zaiyh). Good:
  excited: { eyes: "wide", brows: "raised", mouth: "bigD", fx: ["sparkles"] },
  relieved: { eyes: "closedWavy", brows: "worried", mouth: "smileU", fx: ["sweat"] },
  hopeful: { eyes: "open", brows: "worried", mouth: "smileU", look: [0, -0.04] },
  touched: { eyes: "teary", brows: "worried", mouth: "smileU", fx: ["blush"] },
  triumphant: { eyes: "arcs", brows: "raised", mouth: "grin", fx: ["sparkles"] },
  mischief: { eyes: "halfLid", brows: "angry", mouth: "grin" },
  // bad:
  terrified: { eyes: "wide", brows: "worried", mouth: "scream", fx: ["sweat"] },
  panicked: { eyes: "wide", brows: "worried", mouth: "zigzag", fx: ["sweat"] },
  heartbroken: { eyes: "teary", brows: "sad", mouth: "frown", fx: ["tears"] },
  betrayed: { eyes: "wide", brows: "angry", mouth: "gasp" },
  jealous: { eyes: "halfLid", brows: "angry", mouth: "pout", fx: ["gloom"], look: [0.04, 0] },
  confused: { eyes: "open", brows: "skeptic", mouth: "wavy", look: [-0.03, -0.03] },
  // added 2026-12-07 ("gnomes"): sound asleep (a small snoring mouth) and a huge yawn
  asleep: { eyes: "lines", mouth: "o" },
  yawn: { eyes: "squint", brows: "raised", mouth: "gasp" },
};

const INK = "#0b0b0b", TEAR = "#8fd0ff", TEAR_D = "#4aa4e8", PINK = "#e88aa0";

/** small seeded jitter for freckles */
const fr = (i: number, k: number) => { const x = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453; return x - Math.floor(x); };

/** draw a face on a square canvas of side S (transparent background) */
export const drawFace = (g: CanvasRenderingContext2D, S: number, base: FaceSpec, opts: FaceOpts = {}) => {
  const spec: FaceSpec = { ...base };
  const feat = opts.feat ?? {};
  if (opts.mouth && !LOCKED_MOUTHS.includes(spec.mouth)) spec.mouth = opts.mouth;
  if (opts.forceMouth) spec.mouth = opts.forceMouth;
  if (opts.eyes) spec.eyes = opts.eyes;
  if (opts.blink && BLINKABLE.includes(spec.eyes)) spec.eyes = "lines";
  if (opts.look) spec.look = opts.look;
  const fx = [...(spec.fx ?? []), ...(opts.fx ?? [])];
  const ph = opts.phase ?? 0, t = (ph % 8) / 8; // 0..1 around a loop
  const P = (u: number) => u * S;
  // soft depth under the drawing: blush on the cheeks and a small nose shadow (round 3: faces read flat without them)
  if (feat.blush !== false) for (const cx of [0.2, 0.8]) { const bl = g.createRadialGradient(P(cx), P(0.68), 0, P(cx), P(0.68), P(0.12)); bl.addColorStop(0, "rgba(232,96,96,0.30)"); bl.addColorStop(1, "rgba(232,96,96,0)"); g.fillStyle = bl; g.fillRect(P(cx - 0.13), P(0.55), P(0.26), P(0.26)); }
  g.lineCap = "round";
  const nose = feat.nose ?? "curve";
  if (nose === "curve") { g.strokeStyle = "rgba(90,45,30,0.45)"; g.lineWidth = 0.02 * S; g.beginPath(); g.moveTo(P(0.47), P(0.645)); g.quadraticCurveTo(P(0.5), P(0.67), P(0.53), P(0.645)); g.stroke(); }
  if (nose === "dot") { g.fillStyle = "rgba(90,45,30,0.5)"; g.beginPath(); g.ellipse(P(0.5), P(0.645), P(0.018), P(0.013), 0, 0, Math.PI * 2); g.fill(); }
  if (nose === "button") {
    const nb = g.createRadialGradient(P(0.5), P(0.63), 0, P(0.5), P(0.63), P(0.05)); nb.addColorStop(0, "rgba(255,255,255,0.25)"); nb.addColorStop(1, "rgba(120,50,40,0.18)");
    g.fillStyle = nb; g.beginPath(); g.ellipse(P(0.5), P(0.635), P(0.05), P(0.04), 0, 0, Math.PI * 2); g.fill();
    g.fillStyle = "rgba(90,45,30,0.55)"; for (const sx of [-1, 1]) { g.beginPath(); g.arc(P(0.5 + sx * 0.02), P(0.655), P(0.008), 0, Math.PI * 2); g.fill(); }
  }
  if (feat.freckles) {
    g.fillStyle = feat.freckles; g.globalAlpha = 0.75;
    for (const cx of [0.22, 0.78]) for (let i = 0; i < 7; i++) { g.beginPath(); g.arc(P(cx + (fr(i, cx * 10) - 0.5) * 0.16), P(0.6 + fr(i, 3 + cx) * 0.08), P(0.008 + fr(i, 9) * 0.005), 0, Math.PI * 2); g.fill(); }
    for (let i = 0; i < 4; i++) { g.beginPath(); g.arc(P(0.44 + fr(i, 5) * 0.12), P(0.6 + fr(i, 6) * 0.03), P(0.007), 0, Math.PI * 2); g.fill(); }
    g.globalAlpha = 1;
  }
  if (feat.mole) { g.fillStyle = "#3a2018"; g.beginPath(); g.arc(P(0.66), P(0.76), P(0.011), 0, Math.PI * 2); g.fill(); }
  if (feat.skull) { // painted skull: sockets under the eyes (eyes still draw, blink and look), a nose hole, a stitched jaw
    g.fillStyle = feat.skull;
    for (const cx of [0.33, 0.67]) { g.beginPath(); g.ellipse(P(cx), P(0.45), P(0.18), P(0.165), 0, 0, Math.PI * 2); g.fill(); }
    g.beginPath(); g.moveTo(P(0.5), P(0.585)); g.lineTo(P(0.465), P(0.655)); g.lineTo(P(0.535), P(0.655)); g.closePath(); g.fill();
    g.strokeStyle = feat.skull; g.lineWidth = 0.014 * S;
    g.beginPath(); g.moveTo(P(0.3), P(0.875)); g.quadraticCurveTo(P(0.5), P(0.9), P(0.7), P(0.875)); g.stroke();
    for (let i = 0; i <= 6; i++) { const x = 0.33 + i * 0.057; g.beginPath(); g.moveTo(P(x), P(0.85)); g.lineTo(P(x), P(0.92)); g.stroke(); }
  }

  // gloom: dark vertical lines and a shadow over the forehead (under everything else)
  if (fx.includes("gloom")) {
    // (kept below the hairline, which sits at about v = 0.2 on most styles)
    const gd = g.createLinearGradient(0, P(0.15), 0, P(0.55)); gd.addColorStop(0, "rgba(50,40,110,0.6)"); gd.addColorStop(1, "rgba(50,40,110,0)");
    g.fillStyle = gd; g.fillRect(0, P(0.15), S, P(0.4));
    g.strokeStyle = "rgba(40,30,90,0.8)"; g.lineWidth = 0.016 * S;
    for (let i = 0; i < 9; i++) { const x = 0.14 + i * 0.09, len = 0.07 + ((i * 37) % 5) * 0.012 + Math.sin(ph + i) * 0.01; g.beginPath(); g.moveTo(P(x), P(0.18)); g.lineTo(P(x), P(0.18 + len)); g.stroke(); }
  }

  const lw = 0.03 * S; // bolder than the 0.022 first measured: thin lines vanished in medium and wide shots
  g.lineCap = "round"; g.lineJoin = "round"; g.lineWidth = lw; g.strokeStyle = INK; g.fillStyle = INK;
  const gap = feat.eyeGap ?? 0, ex = [0.33 - gap, 0.67 + gap], ey = 0.44 + (feat.eyeY ?? 0), er = 0.128;
  const es = feat.eyeSize ?? 1, [esx, esy] = feat.eyeShape === "tall" ? [0.86, 1.14] : feat.eyeShape === "wide" ? [1.14, 0.86] : [1, 1];
  const SCLERA = feat.skull ? "#25222b" : "#fff"; // a skull's open eyes are dark holes with pale pupils (iris)
  const [lx, ly] = spec.look ?? [0, 0];
  const line = (pts: [number, number][]) => { g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(P(x), P(y)) : g.moveTo(P(x), P(y)))); g.stroke(); };
  /** pupil, with a coloured iris when the character has one */
  const pupil = (x: number, y: number, r: number) => {
    if (feat.iris) { g.fillStyle = feat.iris; g.beginPath(); g.arc(P(x), P(y), P(r * 1.45), 0, Math.PI * 2); g.fill(); g.fillStyle = INK; g.beginPath(); g.arc(P(x), P(y), P(r * 0.75), 0, Math.PI * 2); g.fill(); }
    else { g.fillStyle = INK; g.beginPath(); g.arc(P(x), P(y), P(r), 0, Math.PI * 2); g.fill(); }
    g.fillStyle = "#fff"; g.beginPath(); g.arc(P(x - r * 0.35), P(y - r * 0.4), P(r * 0.33), 0, Math.PI * 2); g.fill(); g.fillStyle = INK;
  };
  const star = (cx: number, cy: number, r: number, rot: number, inner = 0.45) => { g.beginPath(); for (let i = 0; i < 10; i++) { const a = rot - Math.PI / 2 + (i * Math.PI) / 5, rr = i % 2 ? r * inner : r; g.lineTo(P(cx + Math.cos(a) * rr), P(cy + Math.sin(a) * rr)); } g.closePath(); };
  const heart = (cx: number, cy: number, r: number) => { g.beginPath(); g.moveTo(P(cx), P(cy + r * 0.9)); g.bezierCurveTo(P(cx - r * 1.5), P(cy - r * 0.1), P(cx - r * 0.6), P(cy - r * 1.2), P(cx), P(cy - r * 0.4)); g.bezierCurveTo(P(cx + r * 0.6), P(cy - r * 1.2), P(cx + r * 1.5), P(cy - r * 0.1), P(cx), P(cy + r * 0.9)); g.closePath(); };
  const closedArc = (cx: number) => { g.beginPath(); g.moveTo(P(cx - 0.1), P(ey + 0.03)); g.quadraticCurveTo(P(cx), P(ey - 0.1), P(cx + 0.1), P(ey + 0.03)); g.stroke(); };
  /** lashes: short flicks at the outer upper corner of an open eye, or at the outer end of a closed one */
  const lashes = (cx: number, side: number, closed: boolean, r = er) => {
    if (!feat.lashes) return;
    g.lineWidth = lw * 0.75;
    if (closed) { line([[cx + side * 0.095, ey + 0.0], [cx + side * 0.14, ey - 0.03]]); line([[cx + side * 0.07, ey - 0.02], [cx + side * 0.1, ey - 0.06]]); }
    else for (let k = 0; k < 3; k++) { const a = -Math.PI / 2 + side * (0.55 + k * 0.32), x0 = cx + Math.cos(a) * r, y0 = ey + Math.sin(a) * r; line([[x0, y0], [x0 + Math.cos(a) * 0.045, y0 + Math.sin(a) * 0.045]]); }
    g.lineWidth = lw;
  };

  ex.forEach((cx, i) => {
    const side = i === 0 ? -1 : 1; // -1 = viewer's left eye
    let eyes = spec.eyes;
    if (eyes === "wink") eyes = i === 1 ? "arcs" : "open";
    if (opts.wink && i === 1) eyes = "arcs";
    g.save(); g.translate(P(cx), P(ey)); g.scale(es * esx, es * esy); g.translate(-P(cx), -P(ey)); // this character's eye size and shape
    switch (eyes) {
      case "open":
        if (feat.lid) { // a heavy upper lid: the top of the eye is cut off by a straight lid line
          const ly0 = ey - er * 0.3;
          g.save(); g.beginPath(); g.moveTo(P(cx - er - 0.03), P(ly0 - side * 0.03)); g.lineTo(P(cx + er + 0.03), P(ly0 + side * 0.03)); g.lineTo(P(cx + er + 0.03), P(ey + er + 0.03)); g.lineTo(P(cx - er - 0.03), P(ey + er + 0.03)); g.closePath(); g.clip();
          g.fillStyle = SCLERA; g.beginPath(); g.arc(P(cx), P(ey), P(er), 0, Math.PI * 2); g.fill(); g.stroke();
          pupil(cx + lx, ey + ly + 0.015, 0.046); g.restore();
          g.lineWidth = lw * 1.4; line([[cx - er * 0.98, ly0 - side * 0.03 * 0.9], [cx + er * 0.98, ly0 + side * 0.03 * 0.9]]); g.lineWidth = lw;
          lashes(cx, side, false);
          break;
        }
        g.fillStyle = SCLERA; g.beginPath(); g.arc(P(cx), P(ey), P(er), 0, Math.PI * 2); g.fill(); g.stroke();
        pupil(cx + lx, ey + ly, 0.046); lashes(cx, side, false);
        break;
      case "wide":
        g.fillStyle = SCLERA; g.beginPath(); g.arc(P(cx), P(ey), P(er * 1.15), 0, Math.PI * 2); g.fill(); g.stroke();
        g.fillStyle = feat.skull ? feat.iris ?? "#fff" : INK; g.beginPath(); g.arc(P(cx + lx * 0.6), P(ey + ly * 0.6), P(0.02), 0, Math.PI * 2); g.fill(); lashes(cx, side, false, er * 1.15);
        break;
      case "teary": {
        g.fillStyle = SCLERA; g.beginPath(); g.arc(P(cx), P(ey), P(er), 0, Math.PI * 2); g.fill(); g.stroke();
        const wob = Math.sin(t * Math.PI * 2) * 0.004;
        g.fillStyle = feat.iris ?? "#1a1a24"; g.beginPath(); g.arc(P(cx + lx), P(ey + ly + 0.01), P(0.078), 0, Math.PI * 2); g.fill();
        g.fillStyle = "#fff"; g.beginPath(); g.arc(P(cx + lx - 0.03 + wob), P(ey + ly - 0.02), P(0.026), 0, Math.PI * 2); g.fill();
        g.beginPath(); g.arc(P(cx + lx + 0.028), P(ey + ly + 0.035 - wob), P(0.013), 0, Math.PI * 2); g.fill();
        // a wet line welling along the lower lid
        g.strokeStyle = TEAR; g.lineWidth = lw * 0.9; g.beginPath(); g.arc(P(cx), P(ey), P(er + 0.005), 0.15 * Math.PI, 0.85 * Math.PI); g.stroke(); g.strokeStyle = INK; g.lineWidth = lw; g.fillStyle = INK;
        lashes(cx, side, false);
        break;
      }
      case "hollow":
        g.fillStyle = INK; g.beginPath(); g.arc(P(cx), P(ey), P(0.16), 0, Math.PI * 2); g.fill();
        g.fillStyle = "#fff"; g.beginPath(); g.arc(P(cx + 0.02), P(ey - 0.02), P(0.025), 0, Math.PI * 2); g.fill(); g.fillStyle = INK;
        break;
      case "halfLid":
        g.fillStyle = SCLERA; g.beginPath(); g.arc(P(cx), P(ey), P(er), -0.05 * Math.PI, 1.05 * Math.PI); g.closePath(); g.fill(); g.stroke();
        if (feat.iris) { g.fillStyle = feat.iris; g.beginPath(); g.arc(P(cx + lx), P(ey + 0.04), P(0.06), 0, Math.PI); g.fill(); }
        g.fillStyle = INK; g.beginPath(); g.arc(P(cx + lx), P(ey + 0.04), P(feat.iris ? 0.03 : 0.042), 0, Math.PI * 2); g.fill();
        if (feat.lashes) { g.lineWidth = lw * 0.75; line([[cx + side * er, ey + 0.005], [cx + side * (er + 0.04), ey - 0.02]]); g.lineWidth = lw; }
        break;
      case "sleepy": {
        // heavy drooping lids: only the lower part of the eye shows, the lid line sags toward the outside
        g.save(); g.beginPath(); g.rect(P(cx - er - 0.02), P(ey + 0.035), P(er * 2 + 0.04), P(er)); g.clip();
        g.fillStyle = SCLERA; g.beginPath(); g.arc(P(cx), P(ey), P(er), 0, Math.PI * 2); g.fill(); g.stroke();
        g.fillStyle = INK; g.beginPath(); g.arc(P(cx + lx), P(ey + 0.075), P(0.04), 0, Math.PI * 2); g.fill(); g.restore();
        line([[cx - side * 0.12, ey + 0.03], [cx + side * 0.13, ey + 0.05]]);
        lashes(cx, side, true);
        break;
      }
      case "closedWavy":
        g.beginPath(); g.moveTo(P(cx - 0.1), P(ey)); g.quadraticCurveTo(P(cx - 0.04), P(ey - 0.05), P(cx), P(ey - 0.015));
        g.quadraticCurveTo(P(cx + 0.05), P(ey + 0.02), P(cx + 0.1), P(ey + 0.02 * -side)); g.stroke(); lashes(cx, side, true);
        break;
      case "lines":
        g.beginPath(); g.moveTo(P(cx - 0.08), P(ey)); g.quadraticCurveTo(P(cx), P(ey + 0.012), P(cx + 0.08), P(ey - 0.004)); g.stroke(); lashes(cx, side, true);
        break;
      case "arcs":
        closedArc(cx); lashes(cx, side, true);
        break;
      case "chevron": // viewer's left eye is "<", right eye is ">"  (points outward)
        g.strokeStyle = "#3a1f14";
        line([[cx - side * 0.08, ey - 0.07], [cx + side * 0.09, ey], [cx - side * 0.08, ey + 0.07]]);
        g.strokeStyle = INK;
        break;
      case "squint": // ">  <": screwed shut, pointing inward
        g.lineWidth = lw * 1.2;
        line([[cx + side * 0.09, ey - 0.065], [cx - side * 0.08, ey], [cx + side * 0.09, ey + 0.065]]);
        g.lineWidth = lw;
        break;
      case "dots":
        g.beginPath(); g.ellipse(P(cx), P(ey), P(0.034), P(0.052), 0, 0, Math.PI * 2); g.fill();
        g.fillStyle = "#fff"; g.beginPath(); g.arc(P(cx - 0.01), P(ey - 0.02), P(0.011), 0, Math.PI * 2); g.fill(); g.fillStyle = INK;
        break;
      case "star": { // gold stars that twinkle: they turn and pulse with the phase
        const r = er * (1.08 + 0.1 * Math.sin(t * Math.PI * 2)), rot = side * t * 0.6;
        g.fillStyle = "#ffd23a"; star(cx, ey, r, rot); g.fill(); g.lineWidth = lw * 0.8; g.stroke(); g.lineWidth = lw;
        g.fillStyle = "#fff"; star(cx - 0.025, ey - 0.03, r * 0.25, rot); g.fill(); g.fillStyle = INK;
        break;
      }
      case "heart": { // red hearts that beat
        const r = er * (0.92 + 0.14 * Math.max(0, Math.sin(t * Math.PI * 4)));
        g.fillStyle = "#e8344a"; heart(cx, ey + 0.01, r); g.fill(); g.lineWidth = lw * 0.8; g.stroke(); g.lineWidth = lw;
        g.fillStyle = "rgba(255,255,255,0.85)"; g.beginPath(); g.ellipse(P(cx - r * 0.45), P(ey - r * 0.25), P(r * 0.2), P(r * 0.13), -0.6, 0, Math.PI * 2); g.fill(); g.fillStyle = INK;
        break;
      }
      case "spiral": { // spinning spirals (dizzy)
        const rot = t * Math.PI * 2 * side;
        g.lineWidth = lw * 0.8; g.beginPath();
        for (let a = 0; a < Math.PI * 5.2; a += 0.15) { const rr = (a / (Math.PI * 5.2)) * er; g.lineTo(P(cx + Math.cos(a + rot) * rr), P(ey + Math.sin(a + rot) * rr)); }
        g.stroke(); g.lineWidth = lw;
        break;
      }
    }
    g.lineWidth = lw * 1.35;
    const browH = ey - er;
    switch (spec.brows) {
      case "angry": line([[cx + side * 0.12, browH - 0.07], [cx - side * 0.09, browH + 0.035]]); break;
      case "worried": line([[cx + side * 0.11, browH - 0.005], [cx - side * 0.07, browH - 0.07]]); break;
      case "sad": g.beginPath(); g.moveTo(P(cx + side * 0.11), P(browH - 0.01)); g.quadraticCurveTo(P(cx), P(browH - 0.04), P(cx - side * 0.09), P(browH - 0.08)); g.stroke(); break;
      case "oneArch":
        if (i === 1) { g.beginPath(); g.moveTo(P(cx - 0.09), P(browH - 0.05)); g.quadraticCurveTo(P(cx), P(browH - 0.13), P(cx + 0.09), P(browH - 0.06)); g.stroke(); }
        break;
      case "raised": g.beginPath(); g.moveTo(P(cx - 0.09), P(browH - 0.07)); g.quadraticCurveTo(P(cx), P(browH - 0.15), P(cx + 0.09), P(browH - 0.07)); g.stroke(); break;
      case "flat": g.lineWidth = lw * 1.8; line([[cx + side * 0.1, browH - 0.05], [cx - side * 0.09, browH - 0.02]]); break;
      case "skeptic":
        if (i === 0) { g.lineWidth = lw * 1.6; line([[cx - 0.1, browH - 0.02], [cx + 0.09, browH - 0.01]]); }
        else { g.beginPath(); g.moveTo(P(cx - 0.09), P(browH - 0.06)); g.quadraticCurveTo(P(cx), P(browH - 0.15), P(cx + 0.1), P(browH - 0.07)); g.stroke(); }
        break;
      default: {
        // resting brows: a character feature drawn when the expression has none of its own
        const rb = feat.brows ?? "none";
        if (rb !== "none" && spec.brows !== "none" && !["star", "heart", "spiral"].includes(spec.eyes)) {
          g.lineWidth = lw * (rb === "soft" ? 1.0 : rb === "thick" ? 1.8 : 2.4);
          g.beginPath(); g.moveTo(P(cx - side * 0.08), P(browH - 0.035)); g.quadraticCurveTo(P(cx), P(browH - 0.075), P(cx + side * 0.1), P(browH - 0.045)); g.stroke();
          if (rb === "bushy") { g.lineWidth = lw * 0.6; for (let k = 0; k < 4; k++) line([[cx - side * 0.07 + side * k * 0.05, browH - 0.06], [cx - side * 0.06 + side * k * 0.05, browH - 0.09]]); }
        }
      }
    }
    g.restore();
    g.lineWidth = lw;
  });

  const mx = 0.5, my = 0.85 + (feat.mouthY ?? 0), mw = feat.mouthWidth ?? 1;
  g.save(); g.translate(P(mx), P(my)); g.scale(mw, 1); g.translate(-P(mx), -P(my)); // this character's mouth width
  const openD = (w: number, h: number, cx = mx, cy = my, tilt = 0) => {
    g.save(); g.translate(P(cx), P(cy)); g.rotate(tilt); g.translate(-P(cx), -P(cy));
    g.fillStyle = INK; g.beginPath(); g.moveTo(P(cx - w / 2), P(cy - h / 2));
    g.lineTo(P(cx + w / 2), P(cy - h / 2));
    g.quadraticCurveTo(P(cx + w / 2), P(cy + h * 0.75), P(cx), P(cy + h * 0.62));
    g.quadraticCurveTo(P(cx - w / 2), P(cy + h * 0.75), P(cx - w / 2), P(cy - h / 2)); g.closePath(); g.fill(); g.stroke();
    g.clip();
    g.fillStyle = "#fff"; g.fillRect(P(cx - w / 2), P(cy - h / 2), P(w), P(h * 0.33));
    g.fillStyle = PINK; g.beginPath(); g.ellipse(P(cx), P(cy + h * 0.62), P(w * 0.3), P(h * 0.3), 0, 0, Math.PI * 2); g.fill();
    g.restore(); g.fillStyle = INK; g.strokeStyle = INK; g.lineWidth = lw;
  };
  switch (spec.mouth) {
    case "smallD": openD(0.24, 0.14); break;
    case "bigD": openD(0.38, 0.22); break;
    case "frown": g.beginPath(); g.moveTo(P(mx - 0.08), P(my + 0.03)); g.quadraticCurveTo(P(mx), P(my - 0.05), P(mx + 0.08), P(my + 0.03)); g.stroke(); break;
    case "dash": line([[mx - 0.05, my], [mx + 0.05, my]]); break;
    case "wavy": g.beginPath(); g.moveTo(P(mx), P(my)); g.quadraticCurveTo(P(mx + 0.03), P(my - 0.02), P(mx + 0.05), P(my)); g.quadraticCurveTo(P(mx + 0.08), P(my + 0.02), P(mx + 0.1), P(my)); g.stroke(); break;
    case "smirk": g.beginPath(); g.moveTo(P(mx - 0.07), P(my + 0.01)); g.quadraticCurveTo(P(mx + 0.02), P(my + 0.04), P(mx + 0.09), P(my - 0.035)); g.stroke(); break;
    case "grit":
      g.fillStyle = "#fff"; g.beginPath(); g.roundRect(P(mx - 0.07), P(my - 0.035), P(0.14), P(0.07), P(0.02)); g.fill(); g.stroke();
      g.beginPath(); g.moveTo(P(mx - 0.06), P(my)); g.quadraticCurveTo(P(mx - 0.02), P(my - 0.015), P(mx + 0.02), P(my + 0.005)); g.quadraticCurveTo(P(mx + 0.045), P(my + 0.012), P(mx + 0.06), P(my)); g.stroke();
      g.fillStyle = INK; break;
    case "teethGrid":
      g.fillStyle = "#fff"; g.beginPath(); g.roundRect(P(mx - 0.1), P(my - 0.05), P(0.2), P(0.1), P(0.025)); g.fill(); g.stroke();
      line([[mx - 0.1, my], [mx + 0.1, my]]);
      for (let k = -1.5; k <= 1.5; k++) line([[mx + k * 0.04, my - 0.05], [mx + k * 0.04, my + 0.05]]);
      g.fillStyle = INK; break;
    case "zigzag": line([[mx - 0.06, my], [mx - 0.03, my - 0.025], [mx, my + 0.015], [mx + 0.03, my - 0.025], [mx + 0.06, my]]); break;
    case "smileU": g.beginPath(); g.moveTo(P(mx - 0.07), P(my - 0.02)); g.quadraticCurveTo(P(mx), P(my + 0.06), P(mx + 0.07), P(my - 0.02)); g.stroke(); break;
    case "wideU": g.beginPath(); g.moveTo(P(mx - 0.12), P(my - 0.03)); g.quadraticCurveTo(P(mx), P(my + 0.09), P(mx + 0.12), P(my - 0.03)); g.stroke(); break;
    case "o": g.beginPath(); g.ellipse(P(mx), P(my), P(0.045), P(0.055), 0, 0, Math.PI * 2); g.fill(); g.fillStyle = PINK; g.beginPath(); g.ellipse(P(mx), P(my + 0.02), P(0.025), P(0.022), 0, 0, Math.PI * 2); g.fill(); g.fillStyle = INK; break;
    case "gasp": g.beginPath(); g.ellipse(P(mx), P(my - 0.01), P(0.06), P(0.095), 0, 0, Math.PI * 2); g.fill(); g.stroke(); g.fillStyle = PINK; g.beginPath(); g.ellipse(P(mx), P(my + 0.05), P(0.04), P(0.03), 0, 0, Math.PI * 2); g.fill(); g.fillStyle = INK; break;
    case "grin": { // a wide toothy smile: a curved slice full of teeth
      g.fillStyle = "#fff"; g.beginPath(); g.moveTo(P(mx - 0.17), P(my - 0.05)); g.quadraticCurveTo(P(mx), P(my - 0.02), P(mx + 0.17), P(my - 0.05));
      g.quadraticCurveTo(P(mx + 0.12), P(my + 0.11), P(mx), P(my + 0.1)); g.quadraticCurveTo(P(mx - 0.12), P(my + 0.11), P(mx - 0.17), P(my - 0.05)); g.closePath(); g.fill(); g.stroke();
      g.lineWidth = lw * 0.6; g.beginPath(); g.moveTo(P(mx - 0.15), P(my + 0.0)); g.quadraticCurveTo(P(mx), P(my + 0.04), P(mx + 0.15), P(my + 0.0)); g.stroke();
      for (const k of [-0.08, 0, 0.08]) line([[mx + k, my - 0.035], [mx + k * 1.05, my + 0.025]]);
      g.lineWidth = lw; g.fillStyle = INK; break;
    }
    case "tongue": // a smile with the tongue poking out at one side
      g.fillStyle = PINK; g.beginPath(); g.roundRect(P(mx + 0.0), P(my - 0.005), P(0.075), P(0.09), [0, 0, P(0.04), P(0.04)]); g.fill(); g.stroke();
      line([[mx + 0.037, my + 0.01], [mx + 0.037, my + 0.05]]);
      g.beginPath(); g.moveTo(P(mx - 0.1), P(my - 0.02)); g.quadraticCurveTo(P(mx), P(my + 0.04), P(mx + 0.11), P(my - 0.02)); g.stroke(); g.fillStyle = INK; break;
    case "pout": // pushed-out lips
      g.fillStyle = "#d86a7a"; g.beginPath(); g.ellipse(P(mx), P(my), P(0.05), P(0.035), 0, 0, Math.PI * 2); g.fill(); g.stroke();
      g.lineWidth = lw * 0.7; line([[mx - 0.03, my], [mx + 0.03, my]]); g.lineWidth = lw; g.fillStyle = INK; break;
    case "cat": // ":3"
      g.beginPath(); g.moveTo(P(mx - 0.1), P(my - 0.02)); g.quadraticCurveTo(P(mx - 0.05), P(my + 0.05), P(mx), P(my - 0.01));
      g.quadraticCurveTo(P(mx + 0.05), P(my + 0.05), P(mx + 0.1), P(my - 0.02)); g.stroke(); break;
    case "lopsided": openD(0.24, 0.12, mx + 0.03, my, -0.22); break;
    case "cry": { // an open mouth turned down, wobbling with the phase
      const w = 0.24, h = 0.13, wob = Math.sin(t * Math.PI * 4) * 0.008;
      g.fillStyle = INK; g.beginPath(); g.moveTo(P(mx - w / 2), P(my + h / 2 + wob));
      g.quadraticCurveTo(P(mx - w / 2), P(my - h * 0.8), P(mx), P(my - h * 0.7 - wob)); g.quadraticCurveTo(P(mx + w / 2), P(my - h * 0.8), P(mx + w / 2), P(my + h / 2 - wob)); g.closePath(); g.fill(); g.stroke();
      g.save(); g.clip(); g.fillStyle = PINK; g.beginPath(); g.ellipse(P(mx), P(my + h * 0.5), P(w * 0.3), P(h * 0.35), 0, 0, Math.PI * 2); g.fill(); g.restore(); g.fillStyle = INK;
      break;
    }
    case "bite": // biting the lower lip: a flat line with two front teeth
      line([[mx - 0.08, my], [mx + 0.08, my + 0.005]]);
      g.fillStyle = "#fff"; g.beginPath(); g.rect(P(mx - 0.035), P(my), P(0.07), P(0.04)); g.fill(); g.lineWidth = lw * 0.7; g.stroke(); line([[mx, my], [mx, my + 0.04]]); g.lineWidth = lw; g.fillStyle = INK; break;
    case "scream": {
      const w = 0.5, h = 0.42, y0 = my - 0.22;
      g.fillStyle = INK; g.beginPath(); g.moveTo(P(mx - w * 0.36), P(y0)); g.lineTo(P(mx + w * 0.36), P(y0));
      g.quadraticCurveTo(P(mx + w * 0.56), P(y0 + h * 0.5), P(mx + w / 2), P(y0 + h)); g.lineTo(P(mx - w / 2), P(y0 + h));
      g.quadraticCurveTo(P(mx - w * 0.56), P(y0 + h * 0.5), P(mx - w * 0.36), P(y0)); g.closePath(); g.fill(); g.stroke();
      g.fillStyle = PINK; g.beginPath(); g.ellipse(P(mx), P(y0 + h * 0.86), P(w * 0.24), P(h * 0.16), 0, 0, Math.PI * 2); g.fill();
      g.fillStyle = "#fff";
      for (let k = -2; k <= 2; k++) {
        g.fillRect(P(mx + k * 0.062 - 0.026), P(y0 + 0.012), P(0.052), P(0.06));
        g.fillRect(P(mx + k * 0.078 - 0.03), P(y0 + h - 0.062), P(0.06), P(0.05));
      }
      g.fillStyle = INK; break;
    }
  }
  g.restore();
  if (spec.cheeks) {
    g.beginPath(); g.arc(P(0.3), P(0.8), P(0.035), Math.PI * 0.6, Math.PI * 1.4); g.stroke();
    g.beginPath(); g.arc(P(0.7), P(0.8), P(0.035), -Math.PI * 0.4, Math.PI * 0.4); g.stroke();
  }

  // ---------------------------------------------------------------- overlays (animated by the phase)
  if (fx.includes("blush")) {
    const a = 0.55 + 0.2 * Math.sin(t * Math.PI * 2);
    for (const cx of [0.19, 0.81]) {
      g.fillStyle = `rgba(240,90,110,${a.toFixed(2)})`; g.beginPath(); g.ellipse(P(cx), P(0.66), P(0.1), P(0.045), 0, 0, Math.PI * 2); g.fill();
      g.strokeStyle = `rgba(200,40,70,${(a * 0.9).toFixed(2)})`; g.lineWidth = lw * 0.55;
      for (let k = -1; k <= 1; k++) line([[cx + k * 0.04 - 0.012, 0.685], [cx + k * 0.04 + 0.012, 0.635]]);
    }
    g.strokeStyle = INK; g.lineWidth = lw;
  }
  const drop = (x: number, y: number, r: number) => {
    g.fillStyle = TEAR; g.strokeStyle = TEAR_D; g.lineWidth = lw * 0.45;
    g.beginPath(); g.moveTo(P(x), P(y - r * 1.8)); g.quadraticCurveTo(P(x + r * 1.1), P(y - r * 0.2), P(x), P(y + r)); g.quadraticCurveTo(P(x - r * 1.1), P(y - r * 0.2), P(x), P(y - r * 1.8)); g.fill(); g.stroke();
    g.fillStyle = "rgba(255,255,255,0.9)"; g.beginPath(); g.arc(P(x - r * 0.3), P(y - r * 0.2), P(r * 0.28), 0, Math.PI * 2); g.fill();
    g.strokeStyle = INK; g.fillStyle = INK; g.lineWidth = lw;
  };
  if (fx.includes("tears")) for (const [k, cx] of [[0, 0.27], [1, 0.73]] as const) {
    // a tear wells at the outer corner and runs down the cheek, then a new one starts
    const u = (t + k * 0.4) % 1;
    drop(cx + (k ? 0.04 : -0.04), 0.58 + u * 0.3, 0.024 + u * 0.01);
  }
  if (fx.includes("stream")) for (const cx of [0.3, 0.7]) {
    // two rivers of tears from the lower lids to the chin, with blobs travelling down them
    g.fillStyle = "rgba(143,208,255,0.85)"; g.beginPath(); g.moveTo(P(cx - 0.04), P(0.5)); g.lineTo(P(cx + 0.04), P(0.5)); g.lineTo(P(cx + 0.05), P(1)); g.lineTo(P(cx - 0.05), P(1)); g.closePath(); g.fill();
    g.strokeStyle = TEAR_D; g.lineWidth = lw * 0.4; g.stroke();
    for (let k = 0; k < 3; k++) { const v = 0.52 + (((t + k / 3) % 1) * 0.46); g.fillStyle = "rgba(255,255,255,0.8)"; g.beginPath(); g.ellipse(P(cx - 0.01), P(v), P(0.012), P(0.025), 0, 0, Math.PI * 2); g.fill(); }
    g.strokeStyle = INK; g.lineWidth = lw; g.fillStyle = INK;
  }
  if (fx.includes("sweat")) drop(0.88, 0.34 + t * 0.16, 0.034);
  if (fx.includes("vein")) { // the cross-shaped anger mark, pulsing
    const s = 0.04 * (1 + 0.18 * Math.sin(t * Math.PI * 4)), cx = 0.87, cy = 0.27;
    g.strokeStyle = "#d8202a"; g.lineWidth = lw * 1.1;
    for (let q = 0; q < 4; q++) { const a = (q * Math.PI) / 2 + Math.PI / 4; g.beginPath(); g.arc(P(cx + Math.cos(a) * s * 1.25), P(cy + Math.sin(a) * s * 1.25), P(s * 0.75), a + Math.PI * 0.75, a + Math.PI * 1.25); g.stroke(); }
    g.strokeStyle = INK; g.lineWidth = lw;
  }
  if (fx.includes("sparkles")) for (const [k, x, y] of [[0, 0.1, 0.28], [1, 0.9, 0.3], [2, 0.14, 0.64], [3, 0.87, 0.62]] as const) {
    const s = 0.04 * Math.max(0.25, Math.abs(Math.sin((t + k * 0.27) * Math.PI * 2)));
    g.fillStyle = "#fff6c0"; star(x, y, s, 0, 0.3); g.fill(); g.strokeStyle = "#d8a020"; g.lineWidth = lw * 0.35; g.stroke();
    g.strokeStyle = INK; g.lineWidth = lw; g.fillStyle = INK;
  }
};

// ---------------------------------------------------------------- face animations (actor "faceFx" in a shot)
// Each entry runs from local frame f (default 0) to `to` (default the shot's end). The overlays loop on an 8-step phase
// (3 frames a step); the others move the eyes or the mouth. Textures are cached per step, so they stay cheap.
export const FACE_FX = ["tears", "stream", "sweat", "blush", "gloom", "vein", "sparkles",
  "eyeRoll", "glance", "lookAround", "shiver", "wink", "chatter", "sleepy"] as const;
export type FaceFx = (typeof FACE_FX)[number];
const OVERLAY_FX: string[] = ["tears", "stream", "sweat", "blush", "gloom", "vein", "sparkles"];

/** the face changes that a set of running animations make at local frame k */
export const evalFaceFx = (items: { type: FaceFx; f?: number; to?: number }[], k: number): FaceOpts => {
  const o: FaceOpts = {};
  for (const it of items) {
    const f0 = it.f ?? 0, f1 = it.to ?? Infinity;
    if (k < f0 || k >= f1) continue;
    const d = k - f0;
    if (OVERLAY_FX.includes(it.type)) { (o.fx ??= []).push(it.type as Overlay); continue; }
    switch (it.type) {
      case "eyeRoll": { // pupils sweep up and round over 24 frames, then rest
        const s = d % 48; if (s < 24) { const a = Math.PI * (1 + s / 24); o.look = [+(Math.cos(a) * 0.045).toFixed(3), +(Math.sin(a) * 0.045 - 0.005).toFixed(3)]; }
        break;
      }
      case "glance": { const s = Math.floor(d / 14) % 4; o.look = ([[0, 0], [-0.045, 0], [0, 0], [0.045, 0]] as [number, number][])[s]; break; }
      case "lookAround": { const s = Math.floor(d / 10) % 6; o.look = ([[-0.045, -0.01], [-0.02, -0.04], [0.02, -0.04], [0.045, -0.01], [0.03, 0.03], [-0.03, 0.03]] as [number, number][])[s]; break; }
      case "shiver": o.look = [d % 4 < 2 ? -0.012 : 0.012, 0]; break;
      case "wink": if (d % 60 < 7) o.wink = true; break;
      case "chatter": o.forceMouth = d % 4 < 2 ? "grit" : "zigzag"; break;
      case "sleepy": { const s = d % 70; o.eyes = s < 40 ? "sleepy" : s < 58 ? "lines" : "halfLid"; break; }
    }
  }
  return o;
};

/** talking mouth cycles: normal (default), shout, whisper, smile, nervous */
export const TALK_STYLES: Record<string, Mouth[]> = {
  normal: ["bigD", "smallD", "o", "smallD"],
  shout: ["bigD", "gasp", "bigD", "smallD"],
  whisper: ["o", "dash", "smallD", "dash"],
  smile: ["grin", "smallD", "bigD", "smileU"],
  nervous: ["lopsided", "zigzag", "o", "smallD"],
};
