// Animation clips as keyframe data (degrees, frames at 30 fps) and a seekable evaluator.
// Conventions: shoulderPitch 0 = arm down, 90 = forward, 180 = up; shoulderRoll 0 = against body, 90 = straight out;
// hipPitch + = leg forward; headYaw + = to the left of the character; headPitch + = down; torsoPitch + = lean forward.
// Timings measured on the reference (reconstruction report D, section 8); rig-space angles are estimates.
import { evalTrack, Key } from "../core/ease";
import { Registry } from "../core/registry";

export type Pose = Record<string, number>;
export type Clip = { loop?: boolean; period?: number; tracks: Record<string, Key[]> };

export const clips = new Registry<Clip>("clip");
const both = (name: string, keys: Key[]) => ({ ["L." + name]: keys, ["R." + name]: keys });

clips.add("rest", { tracks: {} });
clips.add("shrugOut", { tracks: both("shoulderRoll", [{ f: 0, v: 0 }, { f: 2, v: 40, ease: "backOut" }, { f: 3, v: 42 }, { f: 15, v: 35, ease: "settle" }]) });
clips.add("wave", {
  tracks: {
    "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 3, v: 165, ease: "snap" }, { f: 26, v: 165 }, { f: 28, v: 0, ease: "snap" }],
    "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 3, v: 72, ease: "snap" }, { f: 8.75, v: 24, ease: "sine" }, { f: 14.5, v: 72, ease: "sine" }, { f: 20.25, v: 24, ease: "sine" }, { f: 26, v: 72, ease: "sine" }, { f: 28, v: 0, ease: "snap" }],
  },
});
clips.add("handUpQuick", { tracks: { "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 2, v: 120, ease: "snap" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 2, v: 15, ease: "snap" }] } });
clips.add("pointUp", {
  tracks: {
    "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 2, v: 135, ease: "snap" }, { f: 3, v: 145, ease: "backOut" }, { f: 5, v: 140 }, { f: 18, v: 140 }, { f: 20, v: 0, ease: "snap" }],
    "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 3, v: 20, ease: "snap" }, { f: 18, v: 20 }, { f: 20, v: 0, ease: "snap" }],
  },
});
/** slipping off something (added 2026-12-04, "mirror"): arms windmill out of step, legs kick up and forward as the
 *  feet go out, then the arms reach out for the catch. Pair it with the actor's pitch/lift keys for the fall itself. */
clips.add("slipFall", { tracks: {
  "L.shoulderPitch": [{ f: 0, v: 0 }, { f: 3, v: 150, ease: "backOut" }, { f: 6, v: 70, ease: "sine" }, { f: 9, v: 165, ease: "sine" }, { f: 12, v: 80, ease: "sine" }, { f: 16, v: 120, ease: "sine" }],
  "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 3, v: 80, ease: "backOut" }, { f: 6, v: 160, ease: "sine" }, { f: 9, v: 70, ease: "sine" }, { f: 12, v: 155, ease: "sine" }, { f: 16, v: 120, ease: "sine" }],
  ...both("shoulderRoll", [{ f: 0, v: 0 }, { f: 3, v: 35, ease: "snap" }, { f: 16, v: 25, ease: "sine" }]),
  "L.hipPitch": [{ f: 0, v: 0 }, { f: 3, v: 55, ease: "backOut" }, { f: 9, v: 35, ease: "sine" }, { f: 16, v: 70, ease: "sine" }],
  "R.hipPitch": [{ f: 0, v: 0 }, { f: 3, v: 30, ease: "backOut" }, { f: 9, v: 60, ease: "sine" }, { f: 16, v: 70, ease: "sine" }],
  headPitch: [{ f: 0, v: 0 }, { f: 3, v: -14, ease: "snap" }, { f: 16, v: 6, ease: "sine" }],
} });
clips.add("armsUp", { tracks: { ...both("shoulderPitch", [{ f: 0, v: 0 }, { f: 2, v: 160, ease: "backOut" }]), ...both("shoulderRoll", [{ f: 0, v: 0 }, { f: 2, v: 20, ease: "snap" }]) } });
clips.add("castForward", { tracks: { "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 7, v: 95, ease: "snap" }, { f: 9, v: 90 }], torsoPitch: [{ f: 0, v: 0 }, { f: 9, v: 0 }, { f: 11, v: -10, ease: "snap" }] } });
clips.add("castUpBoth", { tracks: { ...both("shoulderPitch", [{ f: 0, v: 0 }, { f: 4, v: 150, ease: "snap" }]), ...both("shoulderRoll", [{ f: 0, v: 0 }, { f: 4, v: 25, ease: "snap" }]) } });
clips.add("reachForward", { tracks: { "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 3, v: 62, ease: "snap" }] } }); // arm held forward and down, as in S24
clips.add("presentPlate", { tracks: { "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 14, v: 80, ease: "smooth" }] } });
clips.add("cheerLoop", {
  loop: true, period: 12,
  tracks: {
    "L.shoulderPitch": [{ f: 0, v: 150 }, { f: 6, v: 175, ease: "sine" }, { f: 12, v: 150, ease: "sine" }],
    "R.shoulderPitch": [{ f: 0, v: 175 }, { f: 6, v: 150, ease: "sine" }, { f: 12, v: 175, ease: "sine" }],
    ...both("shoulderRoll", [{ f: 0, v: 20 }]),
    rootY: [{ f: 0, v: 0 }, { f: 3, v: 0.15, ease: "sine" }, { f: 6, v: 0, ease: "sine" }, { f: 9, v: 0.15, ease: "sine" }, { f: 12, v: 0, ease: "sine" }],
  },
});
// 2026-12-05 ("pirate", zaiyh: "a more fluid, better looking walk that flows with the scene"). A relaxed, natural gait:
// legs swing with a quick passing and a soft settle at each contact, the arms swing opposite and trail a frame behind
// the legs (overlapping action), the body dips at each contact and rises through the passing pose (two bobs a stride),
// the torso leans a touch into the walk, the head steadies against the bob and sways gently from foot to foot.
// The reel also fades the whole cycle in and out with the walker's speed, so starts and stops ease instead of popping.
/** keys every 1.25 frames over a 20-frame loop, sampled from a function of the phase (0..1) */
const cyc = (fn: (ph: number) => number) => Array.from({ length: 17 }, (_, k) => ({ f: k * 1.25, v: fn(k / 16), ...(k ? { ease: "sine" } : {}) }));
const TAU = Math.PI * 2;
/** leg swing: quick through the passing pose, easing out toward each contact */
const leg = (ph: number) => 30 * Math.cos(TAU * ph) * (1 - 0.18 * Math.sin(TAU * ph) ** 2);
clips.add("walk", {
  loop: true, period: 20,
  tracks: {
    "L.hipPitch": cyc((p) => leg(p)),
    "R.hipPitch": cyc((p) => leg(p + 0.5)),
    // arms opposite the legs and a little behind them (overlapping action); a touch more swing back than forward
    "L.shoulderPitch": cyc((p) => { const a = -21 * Math.cos(TAU * (p - 0.06)); return a < 0 ? a * 1.15 : a; }),
    "R.shoulderPitch": cyc((p) => { const a = 21 * Math.cos(TAU * (p - 0.06)); return a < 0 ? a * 1.15 : a; }),
    ...both("shoulderRoll", [{ f: 0, v: 4 }]),
    // the body dips at each contact and rises through each passing pose: two bobs a stride
    rootY: cyc((p) => 0.065 * (1 - Math.cos(TAU * 2 * p))),
    torsoPitch: cyc((p) => 3 + Math.cos(TAU * 2 * p)),
    headPitch: cyc((p) => -1.2 * (1 - Math.cos(TAU * 2 * p))),
    headRoll: cyc((p) => 2.2 * Math.cos(TAU * p)),
  },
});
// 2026-12-05 ("sheriff", zaiyh): quicker and more fluid. Same pose (lean, arms swept back), but now the arms pump a little
// behind the back against the legs, the body bobs twice a stride, the head steadies against the bob, and the cadence is faster.
clips.add("runLeaning", {
  loop: true, period: 10,
  tracks: {
    torsoPitch: [{ f: 0, v: 26 }, { f: 2.5, v: 31, ease: "sine" }, { f: 5, v: 26, ease: "sine" }, { f: 7.5, v: 31, ease: "sine" }, { f: 10, v: 26, ease: "sine" }],
    headPitch: [{ f: 0, v: -22 }, { f: 2.5, v: -27, ease: "sine" }, { f: 5, v: -22, ease: "sine" }, { f: 7.5, v: -27, ease: "sine" }, { f: 10, v: -22, ease: "sine" }],
    rootY: [{ f: 0, v: 0.04 }, { f: 2.5, v: 0.26, ease: "sine" }, { f: 5, v: 0.04, ease: "sine" }, { f: 7.5, v: 0.26, ease: "sine" }, { f: 10, v: 0.04, ease: "sine" }],
    "L.shoulderPitch": [{ f: 0, v: -36 }, { f: 5, v: -54, ease: "sine" }, { f: 10, v: -36, ease: "sine" }],
    "R.shoulderPitch": [{ f: 0, v: -54 }, { f: 5, v: -36, ease: "sine" }, { f: 10, v: -54, ease: "sine" }],
    ...both("shoulderRoll", [{ f: 0, v: 8 }, { f: 2.5, v: 13, ease: "sine" }, { f: 5, v: 8, ease: "sine" }, { f: 7.5, v: 13, ease: "sine" }, { f: 10, v: 8, ease: "sine" }]),
    "L.hipPitch": [{ f: 0, v: 60 }, { f: 5, v: -58, ease: "sine" }, { f: 10, v: 60, ease: "sine" }],
    "R.hipPitch": [{ f: 0, v: -58 }, { f: 5, v: 60, ease: "sine" }, { f: 10, v: -58, ease: "sine" }],
  },
});

// Sitting (added for "kings-taster"). No knees, so the legs point straight forward like a toy figure.
// "sit": on a seat whose top is 1.5 studs high (stand the actor where the seat is, facing away from the backrest).
// "sitFloor": on the ground. "sitLap": on a seat, hands resting forward on the lap.
const SIT = { ...both("hipPitch", [{ f: 0, v: 0 }, { f: 3, v: 90, ease: "snap" }]) };
clips.add("sit", { tracks: { ...SIT, rootY: [{ f: 0, v: 0 }, { f: 3, v: 0, ease: "snap" }], ...both("shoulderPitch", [{ f: 0, v: 0 }, { f: 3, v: 8, ease: "snap" }]) } });
clips.add("sitLap", { tracks: { ...SIT, rootY: [{ f: 0, v: 0 }, { f: 3, v: 0, ease: "snap" }], ...both("shoulderPitch", [{ f: 0, v: 0 }, { f: 3, v: 45, ease: "snap" }]) } });
// stand up from "sit" (layer it after the sit clip; move the actor forward off the seat over the same frames)
clips.add("standUp", { tracks: { ...both("hipPitch", [{ f: 0, v: 90 }, { f: 4, v: 0, ease: "snap" }]), rootY: [{ f: 0, v: 0 }], ...both("shoulderPitch", [{ f: 0, v: 8 }, { f: 4, v: 0, ease: "snap" }]) } });
// a pat on the head of someone seated beside you: the right arm lifts over to 140 degrees and pats twice
clips.add("patHead", { tracks: { "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 4, v: 140, ease: "snap" }, { f: 9, v: 133, ease: "sine" }, { f: 14, v: 140, ease: "sine" }, { f: 19, v: 133, ease: "sine" }, { f: 24, v: 140, ease: "sine" }] } });
clips.add("sitFloor", { tracks: { ...SIT, rootY: [{ f: 0, v: 0 }, { f: 3, v: -1.5, ease: "snap" }], ...both("shoulderPitch", [{ f: 0, v: 0 }, { f: 3, v: 20, ease: "snap" }]) } });

// added 2026-12-04 (shadows): a scared shadow and the moments it acts out
/** hunched and small, arms up around the head, peeking down */
clips.add("cower", { tracks: { ...both("shoulderPitch", [{ f: 0, v: 0 }, { f: 3, v: 150, ease: "snap" }]), ...both("shoulderRoll", [{ f: 0, v: 0 }, { f: 3, v: -12, ease: "snap" }]), torsoPitch: [{ f: 0, v: 0 }, { f: 3, v: 22, ease: "snap" }], headPitch: [{ f: 0, v: 0 }, { f: 3, v: 14, ease: "snap" }], rootY: [{ f: 0, v: 0 }, { f: 3, v: -0.35, ease: "snap" }] } });
/** leans out to one side and looks past (behind someone, or around a corner) */
clips.add("peek", { tracks: { torsoPitch: [{ f: 0, v: 0 }, { f: 4, v: 12, ease: "settle" }], headRoll: [{ f: 0, v: 0 }, { f: 4, v: 18, ease: "settle" }], headYaw: [{ f: 0, v: 0 }, { f: 4, v: 20, ease: "settle" }], "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 4, v: 55, ease: "settle" }] } });
/** both arms straight out ahead and leaning into it: pulling toward something */
clips.add("tugForward", { loop: true, period: 16, tracks: { ...both("shoulderPitch", [{ f: 0, v: 88 }, { f: 8, v: 96, ease: "sine" }, { f: 16, v: 88, ease: "sine" }]), torsoPitch: [{ f: 0, v: 18 }, { f: 8, v: 24, ease: "sine" }, { f: 16, v: 18, ease: "sine" }], "L.hipPitch": [{ f: 0, v: -14 }], "R.hipPitch": [{ f: 0, v: 18 }] } });
/** a tight hug: both arms forward and wrapped in, head tipped down */
clips.add("hug", { tracks: { ...both("shoulderPitch", [{ f: 0, v: 0 }, { f: 4, v: 78, ease: "settle" }]), ...both("shoulderRoll", [{ f: 0, v: 0 }, { f: 4, v: -28, ease: "settle" }]), headPitch: [{ f: 0, v: 0 }, { f: 4, v: 12, ease: "settle" }] } });
/** a slow head shake, no and no again */
clips.add("headShake", { loop: true, period: 20, tracks: { headYaw: [{ f: 0, v: 0 }, { f: 5, v: 22, ease: "sine" }, { f: 15, v: -22, ease: "sine" }, { f: 20, v: 0, ease: "sine" }] } });
/** dozing at a desk (final-circle, vidIQ "frame 0 must move"): the head droops, then jerks back up; already mid-droop on f0 */
clips.add("dozeNod", { loop: true, period: 22, tracks: { headPitch: [{ f: 0, v: 10 }, { f: 9, v: 24, ease: "sine" }, { f: 12, v: 2, ease: "snap" }, { f: 22, v: 10, ease: "sine" }], headRoll: [{ f: 0, v: 4 }, { f: 9, v: 9, ease: "sine" }, { f: 12, v: 0, ease: "snap" }, { f: 22, v: 4, ease: "sine" }] } });

// ---- added 2026-12-04 for "shadows". bodyPitch / bodyLift tip and raise the whole body at the feet (programs/reel.ts);
// L./R.armLen shortens an arm (1 = full length), which stands in for a bent elbow on a rigid block arm.
/** push-ups, looping: hands planted under the shoulders, toes on the ground, the body dips and rises (arms shorten
 *  like bending elbows). Numbers solved so the hands and toes stay on the ground: top pitch 67.4, bottom 75 */
clips.add("pushUp", { loop: true, period: 36, tracks: (() => {
  const k = (top: number, bot: number) => [{ f: 0, v: top }, { f: 18, v: bot, ease: "sine" }, { f: 36, v: top, ease: "sine" }];
  return { bodyPitch: k(67.4, 75), bodyLift: k(0.462, 0.483), ...both("shoulderPitch", k(67.4, 75)), ...both("armLen", k(1, 0.76)), headPitch: k(-28, -22) };
})() });
/** lying on the back on the ground, one arm holding something up over the face (a donut) */
clips.add("lieBack", { tracks: { bodyPitch: [{ f: 0, v: -90 }], bodyLift: [{ f: 0, v: 0.62 }], "R.shoulderPitch": [{ f: 0, v: 40 }], "R.shoulderRoll": [{ f: 0, v: -14 }], "L.shoulderRoll": [{ f: 0, v: 3 }], headPitch: [{ f: 0, v: -6 }] } });
/** a high front kick that snaps out and holds: guard up, leaning back */
clips.add("karateKick", { tracks: { "R.hipPitch": [{ f: 0, v: 0 }, { f: 4, v: 100, ease: "snap" }, { f: 14, v: 96 }], "L.hipPitch": [{ f: 0, v: 0 }, { f: 4, v: -8, ease: "snap" }],
  torsoPitch: [{ f: 0, v: 0 }, { f: 4, v: 14, ease: "snap" }], "L.shoulderPitch": [{ f: 0, v: 0 }, { f: 4, v: 80, ease: "snap" }], "L.shoulderRoll": [{ f: 0, v: 0 }, { f: 4, v: -20, ease: "snap" }],
  "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 4, v: 30, ease: "snap" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 4, v: 30, ease: "snap" }], headPitch: [{ f: 0, v: 0 }, { f: 4, v: 8, ease: "snap" }] } });
/** holding hands with someone standing to the left (holdHandL) or right (holdHandR): that arm reaches down and out */
// two people 4.4 studs apart (centre to centre) with these clips: the hands meet side by side without crossing
clips.add("holdHandL", { tracks: { "L.shoulderPitch": [{ f: 0, v: 0 }, { f: 4, v: 6, ease: "settle" }], "L.shoulderRoll": [{ f: 0, v: 0 }, { f: 4, v: 9, ease: "settle" }] } });
clips.add("holdHandR", { tracks: { "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 4, v: 6, ease: "settle" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 4, v: 9, ease: "settle" }] } });
/** sitting very still, hands on the knees, head up: keeping watch (layer over sit) */
clips.add("watchStill", { tracks: { headPitch: [{ f: 0, v: -6 }], ...both("shoulderPitch", [{ f: 0, v: 62 }]) } });

/** dogs: a happy tail wag (loop), and a bark (jaw snaps open twice, head jerks up); "tail" and "jaw" only move dogs */
// final-circle (2026-12-05): the bad chicken dance. Arms flap out from the sides, head pecks, a little bounce.
clips.add("chickenDance", {
  loop: true, period: 10,
  tracks: {
    ...both("shoulderPitch", [{ f: 0, v: 25 }]),
    ...both("shoulderRoll", [{ f: 0, v: 12 }, { f: 2.5, v: 75, ease: "snap" }, { f: 5, v: 12, ease: "snap" }, { f: 7.5, v: 75, ease: "snap" }, { f: 10, v: 12, ease: "snap" }]),
    headPitch: [{ f: 0, v: 0 }, { f: 5, v: 14, ease: "snap" }, { f: 7, v: 0, ease: "settle" }],
    rootY: [{ f: 0, v: 0 }, { f: 2.5, v: 0.18, ease: "sine" }, { f: 5, v: 0, ease: "sine" }, { f: 7.5, v: 0.18, ease: "sine" }, { f: 10, v: 0, ease: "sine" }],
  },
});
clips.add("wag",{ loop: true, period: 8, tracks: { tail: [{ f: 0, v: -32 }, { f: 4, v: 32, ease: "sine" }, { f: 8, v: -32, ease: "sine" }] } });
clips.add("bark", { loop: true, period: 14, tracks: { jaw: [{ f: 0, v: 0 }, { f: 2, v: 1, ease: "snap" }, { f: 5, v: 0.1 }, { f: 7, v: 1, ease: "snap" }, { f: 10, v: 0 }],
  headPitch: [{ f: 0, v: 0 }, { f: 2, v: -12, ease: "snap" }, { f: 5, v: -2 }, { f: 7, v: -12, ease: "snap" }, { f: 12, v: 0 }] } });

/** pose of a clip at local frame f (frames since the clip started). Pure and seekable. */
export const evalClip = (id: string, f: number): Pose => {
  const c = clips.get(id);
  const lf = c.loop && c.period ? ((f % c.period) + c.period) % c.period : f;
  const pose: Pose = {};
  for (const [name, keys] of Object.entries(c.tracks)) pose[name] = evalTrack(keys, lf);
  return pose;
};

// ---- added 2026-12-03 for "umbrella": holding an umbrella, hanging from one in the wind, pulling people down
/** umbrella held in front at the waist: the shaft rises past the face to the canopy over the head */
clips.add("holdUmbrella", { tracks: { "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 4, v: 38, ease: "smooth" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 4, v: 6, ease: "smooth" }] } });
/** a tiny umbrella held up in front of the face (the teacup) */
clips.add("holdTiny", { tracks: { "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 4, v: 60, ease: "smooth" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 4, v: -90, ease: "smooth" }] } }); // with shaft 1.3 the canopy sits in front of the nose
/** hanging from an umbrella overhead in the wind: right arm straight up, left arm flailing, legs kicking */
clips.add("hangOn", {
  loop: true, period: 24,
  tracks: {
    "R.shoulderPitch": [{ f: 0, v: 178 }],
    "L.shoulderPitch": [{ f: 0, v: 120 }, { f: 12, v: 160, ease: "sine" }, { f: 24, v: 120, ease: "sine" }],
    "L.shoulderRoll": [{ f: 0, v: 40 }, { f: 12, v: 25, ease: "sine" }, { f: 24, v: 40, ease: "sine" }],
    "L.hipPitch": [{ f: 0, v: 25 }, { f: 12, v: -20, ease: "sine" }, { f: 24, v: 25, ease: "sine" }],
    "R.hipPitch": [{ f: 0, v: -20 }, { f: 12, v: 25, ease: "sine" }, { f: 24, v: -20, ease: "sine" }],
    headPitch: [{ f: 0, v: 8 }],
  },
});
/** hanging on with both hands up (holding the boots of the person above), legs swinging */
clips.add("hangBoth", {
  loop: true, period: 28,
  tracks: {
    ...both("shoulderPitch", [{ f: 0, v: 176 }]), ...both("shoulderRoll", [{ f: 0, v: 6 }]),
    "L.hipPitch": [{ f: 0, v: 18 }, { f: 14, v: -14, ease: "sine" }, { f: 28, v: 18, ease: "sine" }],
    "R.hipPitch": [{ f: 0, v: -14 }, { f: 14, v: 18, ease: "sine" }, { f: 28, v: -14, ease: "sine" }],
    headPitch: [{ f: 0, v: -10 }],
  },
});
/** both arms up and leaning back: pulling something down from above */
clips.add("pullDown", {
  loop: true, period: 16,
  tracks: {
    ...both("shoulderPitch", [{ f: 0, v: 165 }, { f: 8, v: 140, ease: "sine" }, { f: 16, v: 165, ease: "sine" }]),
    torsoPitch: [{ f: 0, v: -6 }, { f: 8, v: -16, ease: "sine" }, { f: 16, v: -6, ease: "sine" }],
    rootY: [{ f: 0, v: 0 }, { f: 8, v: -0.15, ease: "sine" }, { f: 16, v: 0, ease: "sine" }],
    headPitch: [{ f: 0, v: -18 }],
  },
});
/** bracing against the wind: lean forward, an arm up to shield the face */
clips.add("braceWind", { tracks: { torsoPitch: [{ f: 0, v: 0 }, { f: 5, v: 14, ease: "smooth" }], "L.shoulderPitch": [{ f: 0, v: 0 }, { f: 5, v: 110, ease: "smooth" }], "L.shoulderRoll": [{ f: 0, v: 0 }, { f: 5, v: -20, ease: "smooth" }] } });

// ---- added 2026-12-03 for "bikes": riding no-handed (the bike rides itself), and holding something out to someone
/** riding with no hands: arms resting down by the sides, a little forward (layer it on a rider) */
clips.add("noHands", { tracks: { ...both("shoulderPitch", [{ f: 0, v: 50 }, { f: 6, v: 14, ease: "smooth" }]), ...both("shoulderRoll", [{ f: 0, v: 0 }, { f: 6, v: 8, ease: "smooth" }]) } });
/** holding something out at chest height with the right hand (a map, a note) */
clips.add("handOver", { tracks: { "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 8, v: 75, ease: "smooth" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 8, v: -8, ease: "smooth" }] } });

// ---- added 2026-12-04 for "mirror"
/** a baby crawling on hands and toes: the body tipped nearly flat, arms planted under the shoulders and stepping in turn,
 *  legs trailing and pushing. Loop; drive it with a path (the stride follows the distance). */
clips.add("crawl", { loop: true, period: 24, tracks: {
  bodyPitch: [{ f: 0, v: 78 }], bodyLift: [{ f: 0, v: 1.6 }, { f: 6, v: 1.68, ease: "sine" }, { f: 12, v: 1.6, ease: "sine" }, { f: 18, v: 1.68, ease: "sine" }, { f: 24, v: 1.6, ease: "sine" }],
  "L.shoulderPitch": [{ f: 0, v: 64 }, { f: 12, v: 92, ease: "sine" }, { f: 24, v: 64, ease: "sine" }],
  "R.shoulderPitch": [{ f: 0, v: 92 }, { f: 12, v: 64, ease: "sine" }, { f: 24, v: 92, ease: "sine" }],
  "L.hipPitch": [{ f: 0, v: 62 }, { f: 12, v: 82, ease: "sine" }, { f: 24, v: 62, ease: "sine" }],
  "R.hipPitch": [{ f: 0, v: 82 }, { f: 12, v: 62, ease: "sine" }, { f: 24, v: 82, ease: "sine" }],
  headPitch: [{ f: 0, v: -55 }],
} });
/** diving forward with both arms out (to catch something): the body tips forward and lifts off the ground, arms reach */
clips.add("diveCatch", { tracks: {
  bodyPitch: [{ f: 0, v: 0 }, { f: 8, v: 62, ease: "easeOutCubic" }, { f: 16, v: 84, ease: "sine" }],
  bodyLift: [{ f: 0, v: 0 }, { f: 8, v: 1.6, ease: "easeOutCubic" }, { f: 16, v: 0.9, ease: "sine" }],
  ...both("shoulderPitch", [{ f: 0, v: 20 }, { f: 6, v: 160, ease: "easeOutCubic" }]),
  ...both("shoulderRoll", [{ f: 0, v: 0 }, { f: 6, v: 10, ease: "easeOutCubic" }]),
  headPitch: [{ f: 0, v: 0 }, { f: 8, v: -40, ease: "sine" }],
} });
/** pointing hard to one side with the right arm, held (a reflection pointing toward home) */
clips.add("pointSide", { tracks: { "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 6, v: 25, ease: "easeOutCubic" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 6, v: 80, ease: "easeOutCubic" }], headYaw: [{ f: 0, v: 0 }, { f: 6, v: -25, ease: "sine" }] } });
/** crying: hands up to the face, shoulders shaking */
clips.add("cry", { loop: true, period: 16, tracks: { ...both("shoulderPitch", [{ f: 0, v: 128 }, { f: 8, v: 136, ease: "sine" }, { f: 16, v: 128, ease: "sine" }]), ...both("shoulderRoll", [{ f: 0, v: -14 }]), headPitch: [{ f: 0, v: 14 }, { f: 8, v: 18, ease: "sine" }, { f: 16, v: 14, ease: "sine" }] } });

// ---- knights (2026-12-05): animal clips for the horses (also fine on dogs and pigs)
/** grazing: head down to the ground, chewing (jaw) and a slow bob; loops */
clips.add("graze", { loop: true, period: 24, tracks: {
  headPitch: [{ f: 0, v: 70 }, { f: 12, v: 78, ease: "sine" }, { f: 24, v: 70, ease: "sine" }],
  jaw: [{ f: 0, v: 0 }, { f: 4, v: 0.8, ease: "sine" }, { f: 8, v: 0 }, { f: 12, v: 0.8, ease: "sine" }, { f: 16, v: 0 }, { f: 20, v: 0.8, ease: "sine" }, { f: 24, v: 0 }],
  tail: [{ f: 0, v: -20 }, { f: 12, v: 25, ease: "sine" }, { f: 24, v: -20, ease: "sine" }] } });
/** a big sneeze: head pulls up (ah... ah...), then snaps down with the mouth open (CHOO) at frame 14, and settles */
clips.add("sneeze", { tracks: {
  headPitch: [{ f: 0, v: 0 }, { f: 6, v: -28, ease: "sine" }, { f: 12, v: -34, ease: "sine" }, { f: 14, v: 30, ease: "snap" }, { f: 24, v: 8, ease: "sine" }],
  jaw: [{ f: 0, v: 0 }, { f: 10, v: 0.6 }, { f: 13, v: 0.2 }, { f: 14, v: 1, ease: "snap" }, { f: 22, v: 0 }],
  rootY: [{ f: 0, v: 0 }, { f: 14, v: -0.25, ease: "snap" }, { f: 24, v: 0, ease: "sine" }] } });
// ---- sneezes (2026-12-07): people sneezing the weather
/** a person's sneeze: leans back with the hands rising to the face (ah... ah...), then CHOO at frame 14: the body
 *  snaps forward and dips, the head drops, the arms fly back down; settles by 26. Start it 14 frames before the burst. */
clips.add("sneezeKid", { tracks: {
  torsoPitch: [{ f: 0, v: 0 }, { f: 6, v: -10, ease: "sine" }, { f: 12, v: -15, ease: "sine" }, { f: 14, v: 22, ease: "snap" }, { f: 26, v: 4, ease: "sine" }],
  headPitch: [{ f: 0, v: 0 }, { f: 6, v: -16, ease: "sine" }, { f: 12, v: -24, ease: "sine" }, { f: 14, v: 20, ease: "snap" }, { f: 26, v: 2, ease: "sine" }],
  ...both("shoulderPitch", [{ f: 0, v: 0 }, { f: 8, v: 55, ease: "sine" }, { f: 12, v: 62 }, { f: 14, v: 25, ease: "snap" }, { f: 26, v: 6, ease: "sine" }]),
  ...both("shoulderRoll", [{ f: 0, v: 0 }, { f: 8, v: -14, ease: "sine" }, { f: 14, v: 22, ease: "snap" }, { f: 26, v: 4, ease: "sine" }]),
  rootY: [{ f: 0, v: 0 }, { f: 14, v: -0.25, ease: "snap" }, { f: 26, v: 0, ease: "sine" }] } });
/** a trumpet to the lips (hold a bandTrumpet item): right arm up and in, left hand on the valves; held, with a small sway */
clips.add("playTrumpet", { loop: true, period: 30, tracks: {
  "R.shoulderPitch": [{ f: 0, v: 92 }], "R.shoulderRoll": [{ f: 0, v: -26 }], "R.armLen": [{ f: 0, v: 0.72 }],
  "L.shoulderPitch": [{ f: 0, v: 80 }], "L.shoulderRoll": [{ f: 0, v: -30 }], "L.armLen": [{ f: 0, v: 0.8 }],
  torsoPitch: [{ f: 0, v: -4 }, { f: 15, v: -8, ease: "sine" }, { f: 30, v: -4, ease: "sine" }] } });
/** shaking something held in the right hand (a pepper shaker over the face): fast up-down loop */
clips.add("shakeItem", { loop: true, period: 8, tracks: {
  "R.shoulderPitch": [{ f: 0, v: 105 }, { f: 4, v: 128, ease: "sine" }, { f: 8, v: 105, ease: "sine" }], "R.shoulderRoll": [{ f: 0, v: -18 }], headPitch: [{ f: 0, v: -14 }] } });
/** a hard stop: front legs braced forward, rump dropped, head thrown up (the horse "stopped dead") */
clips.add("skidStop", { tracks: {
  ...both("shoulderPitch", [{ f: 0, v: 0 }, { f: 3, v: 45, ease: "snap" }]), ...both("hipPitch", [{ f: 0, v: 0 }, { f: 3, v: -35, ease: "snap" }]),
  headPitch: [{ f: 0, v: 0 }, { f: 3, v: -30, ease: "snap" }, { f: 14, v: -12, ease: "sine" }], rootY: [{ f: 0, v: 0 }, { f: 3, v: -0.6, ease: "snap" }] } });
/** a two-handed overhead swing (the noodle): wind up behind the head, then down and across in 6 frames */
clips.add("swingOver", { tracks: {
  "R.shoulderPitch": [{ f: 0, v: 20 }, { f: 6, v: 175, ease: "sine" }, { f: 10, v: 180 }, { f: 16, v: 70, ease: "snap" }, { f: 24, v: 80, ease: "sine" }],
  "L.shoulderPitch": [{ f: 0, v: 20 }, { f: 6, v: 160, ease: "sine" }, { f: 10, v: 165 }, { f: 16, v: 60, ease: "snap" }, { f: 24, v: 70, ease: "sine" }],
  torsoPitch: [{ f: 0, v: 0 }, { f: 8, v: -10, ease: "sine" }, { f: 16, v: 16, ease: "snap" }, { f: 24, v: 10, ease: "sine" }] } });
/** couching a lance: right arm forward and down, so a held lance points ahead */
clips.add("couch", { tracks: { "R.shoulderPitch": [{ f: 0, v: 20 }, { f: 6, v: 80, ease: "sine" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 6, v: 8 }], torsoPitch: [{ f: 0, v: 0 }, { f: 6, v: 12 }] } });

// ---- gnomes (2026-12-07)
/** standing on one leg like a flamingo: the right leg lifted back and out, arms out for balance, a slow small sway */
const ONE_LEG = { "R.hipPitch": [{ f: 0, v: -50 }], "R.hipRoll": [{ f: 0, v: 32 }] };   // constant: a looped clip restarts every period
/** lifting the leg into the one-leg pose (play once, then oneLeg from frame 6) */
clips.add("liftLeg", { tracks: { "R.hipPitch": [{ f: 0, v: 0 }, { f: 6, v: -50, ease: "easeOutCubic" }], "R.hipRoll": [{ f: 0, v: 0 }, { f: 6, v: 32, ease: "easeOutCubic" }],
  "L.shoulderRoll": [{ f: 0, v: 0 }, { f: 6, v: 72, ease: "easeOutCubic" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 6, v: 80, ease: "easeOutCubic" }], torsoPitch: [{ f: 0, v: 0 }, { f: 6, v: 6 }] } });
clips.add("oneLeg", { loop: true, period: 48, tracks: { ...ONE_LEG,
  "L.shoulderRoll": [{ f: 0, v: 72 }, { f: 24, v: 80, ease: "sine" }, { f: 48, v: 72, ease: "sine" }], "R.shoulderRoll": [{ f: 0, v: 80 }, { f: 24, v: 72, ease: "sine" }, { f: 48, v: 80, ease: "sine" }],
  torsoPitch: [{ f: 0, v: 6 }, { f: 24, v: 9, ease: "sine" }, { f: 48, v: 6, ease: "sine" }] } });
/** one leg, and the standing leg shakes (tired): fast jitter in the hip and the body, arms twitch */
clips.add("oneLegShake", { loop: true, period: 4, tracks: { "R.hipPitch": [{ f: 0, v: -48 }], "R.hipRoll": [{ f: 0, v: 30 }],
  "L.hipPitch": [{ f: 0, v: -3 }, { f: 1, v: 4 }, { f: 2, v: -4 }, { f: 3, v: 3 }, { f: 4, v: -3 }], rootY: [{ f: 0, v: 0 }, { f: 1, v: -0.05 }, { f: 2, v: 0.02 }, { f: 3, v: -0.06 }, { f: 4, v: 0 }],
  "L.shoulderRoll": [{ f: 0, v: 78 }, { f: 2, v: 86 }, { f: 4, v: 78 }], "R.shoulderRoll": [{ f: 0, v: 84 }, { f: 2, v: 74 }, { f: 4, v: 84 }], torsoPitch: [{ f: 0, v: 8 }, { f: 2, v: 11 }, { f: 4, v: 8 }] } });
/** a big wobble on one leg: arms windmill, the body pitches (add the actor's roll keys for the side-to-side lean) */
clips.add("wobble", { loop: true, period: 16, tracks: { "R.hipPitch": [{ f: 0, v: -50 }, { f: 8, v: -70, ease: "sine" }, { f: 16, v: -50, ease: "sine" }], "R.hipRoll": [{ f: 0, v: 10 }, { f: 8, v: 26, ease: "sine" }, { f: 16, v: 10, ease: "sine" }],
  "L.shoulderRoll": [{ f: 0, v: 50 }, { f: 8, v: 120, ease: "sine" }, { f: 16, v: 50, ease: "sine" }], "R.shoulderRoll": [{ f: 0, v: 120 }, { f: 8, v: 50, ease: "sine" }, { f: 16, v: 120, ease: "sine" }],
  torsoPitch: [{ f: 0, v: 14 }, { f: 8, v: -6, ease: "sine" }, { f: 16, v: 14, ease: "sine" }], headRoll: [{ f: 0, v: -8 }, { f: 8, v: 8, ease: "sine" }, { f: 16, v: -8, ease: "sine" }] } });
/** blowing an air horn (hold an airHorn item): the right hand snaps up in front of the face, a recoil on the blast */
clips.add("blowHorn", { tracks: { "R.shoulderPitch": [{ f: 0, v: 20 }, { f: 3, v: 112, ease: "snap" }, { f: 6, v: 104 }, { f: 9, v: 110, ease: "sine" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 3, v: -24, ease: "snap" }],
  "R.armLen": [{ f: 0, v: 1 }, { f: 3, v: 0.8 }], torsoPitch: [{ f: 0, v: 0 }, { f: 3, v: -8, ease: "snap" }, { f: 6, v: -14 }, { f: 14, v: -9, ease: "sine" }],
  "L.shoulderRoll": [{ f: 0, v: 0 }, { f: 4, v: 40, ease: "snap" }], headPitch: [{ f: 0, v: 0 }, { f: 4, v: -10, ease: "snap" }] } });
/** an overhand throw with the right arm: wind back, whip over at frame 7, follow through */
clips.add("throwOver", { tracks: { "R.shoulderPitch": [{ f: 0, v: 20 }, { f: 4, v: 190, ease: "sine" }, { f: 7, v: 60, ease: "snap" }, { f: 14, v: 40, ease: "sine" }],
  torsoPitch: [{ f: 0, v: 0 }, { f: 4, v: -12, ease: "sine" }, { f: 7, v: 16, ease: "snap" }, { f: 14, v: 6, ease: "sine" }], "L.shoulderPitch": [{ f: 0, v: 0 }, { f: 4, v: 60, ease: "sine" }, { f: 9, v: 20 }] } });
/** holding a hose with both hands, aimed forward, a little side to side */
clips.add("sprayHose", { loop: true, period: 30, tracks: { "R.shoulderPitch": [{ f: 0, v: 72 }, { f: 15, v: 80, ease: "sine" }, { f: 30, v: 72, ease: "sine" }], "R.shoulderRoll": [{ f: 0, v: -12 }],
  "L.shoulderPitch": [{ f: 0, v: 66 }, { f: 15, v: 74, ease: "sine" }, { f: 30, v: 66, ease: "sine" }], "L.shoulderRoll": [{ f: 0, v: -30 }], "L.armLen": [{ f: 0, v: 0.85 }], torsoPitch: [{ f: 0, v: 6 }] } });
/** singing a lullaby: arms open, swaying, head rocking */
clips.add("singArms", { loop: true, period: 36, tracks: { ...both("shoulderPitch", [{ f: 0, v: 38 }, { f: 18, v: 52, ease: "sine" }, { f: 36, v: 38, ease: "sine" }]), ...both("shoulderRoll", [{ f: 0, v: 48 }]),
  headRoll: [{ f: 0, v: -10 }, { f: 18, v: 10, ease: "sine" }, { f: 36, v: -10, ease: "sine" }], torsoPitch: [{ f: 0, v: -4 }] } });
/** a sword (gnomeSword item) raised straight up, dramatically */
clips.add("swordRaise", { tracks: { "R.shoulderPitch": [{ f: 0, v: 10 }, { f: 4, v: 178, ease: "snap" }, { f: 7, v: 170, ease: "sine" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 4, v: -6 }],
  torsoPitch: [{ f: 0, v: 0 }, { f: 4, v: -8, ease: "snap" }], headPitch: [{ f: 0, v: 0 }, { f: 4, v: -12, ease: "snap" }], "L.shoulderRoll": [{ f: 0, v: 0 }, { f: 5, v: 35, ease: "snap" }] } });
/** digging with a shovel (shovel item): both arms push down and lift, the body bends */
clips.add("dig", { loop: true, period: 18, tracks: { ...both("shoulderPitch", [{ f: 0, v: 30 }, { f: 6, v: 62, ease: "snap" }, { f: 18, v: 30, ease: "sine" }]),
  "L.shoulderRoll": [{ f: 0, v: -20 }], torsoPitch: [{ f: 0, v: 8 }, { f: 6, v: 28, ease: "snap" }, { f: 18, v: 8, ease: "sine" }] } });
/** climbing up onto something (pair with lift keys): arms reach up, pull down, one knee comes up */
clips.add("climbUp", { tracks: { ...both("shoulderPitch", [{ f: 0, v: 20 }, { f: 4, v: 150, ease: "sine" }, { f: 12, v: 40, ease: "sine" }, { f: 18, v: 10, ease: "sine" }]),
  "R.hipPitch": [{ f: 0, v: 0 }, { f: 6, v: 75, ease: "sine" }, { f: 14, v: 10, ease: "sine" }, { f: 18, v: 0 }], torsoPitch: [{ f: 0, v: 0 }, { f: 8, v: 22, ease: "sine" }, { f: 18, v: 0, ease: "sine" }] } });
/** slow head turns (the gnomes turning to look): about 0.8 s to 70 degrees */
clips.add("turnHeadLeft", { tracks: { headYaw: [{ f: 0, v: 0 }, { f: 26, v: 70, ease: "sine" }] } });
clips.add("turnHeadRight", { tracks: { headYaw: [{ f: 0, v: 0 }, { f: 26, v: -70, ease: "sine" }] } });
/** a big yawn and stretch: arms up and out, back arched, then down by frame 40 */
clips.add("yawnStretch", { tracks: { ...both("shoulderPitch", [{ f: 0, v: 0 }, { f: 10, v: 165, ease: "sine" }, { f: 30, v: 160 }, { f: 40, v: 10, ease: "sine" }]),
  ...both("shoulderRoll", [{ f: 0, v: 0 }, { f: 10, v: 25, ease: "sine" }]), torsoPitch: [{ f: 0, v: 0 }, { f: 10, v: -10, ease: "sine" }, { f: 40, v: 0, ease: "sine" }],
  headPitch: [{ f: 0, v: 0 }, { f: 10, v: -18, ease: "sine" }, { f: 40, v: 0, ease: "sine" }] } });

// ---- knights noodle swing v2 (zaiyh: "more fluid, make it last the frame ... an actual swing, not just holding")
/** a big two-handed swing that fills about 2 s: slow wind-up behind the head (0-20), a nervous hold at the top (20-28),
 *  a smooth arc down and across (28-44), then follow-through low (44-60) */
clips.add("noodleSwing", { tracks: {
  "R.shoulderPitch": [{ f: 0, v: 25 }, { f: 20, v: 185, ease: "sine" }, { f: 24, v: 180 }, { f: 28, v: 188 }, { f: 44, v: 55, ease: "sine" }, { f: 60, v: 70, ease: "sine" }],
  "L.shoulderPitch": [{ f: 0, v: 25 }, { f: 20, v: 170, ease: "sine" }, { f: 24, v: 166 }, { f: 28, v: 172 }, { f: 44, v: 45, ease: "sine" }, { f: 60, v: 60, ease: "sine" }],
  "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 20, v: -10, ease: "sine" }, { f: 44, v: 18, ease: "sine" }, { f: 60, v: 10, ease: "sine" }],
  "L.shoulderRoll": [{ f: 0, v: 0 }, { f: 20, v: 10, ease: "sine" }, { f: 44, v: -6, ease: "sine" }, { f: 60, v: -2, ease: "sine" }],
  torsoPitch: [{ f: 0, v: 2 }, { f: 20, v: -12, ease: "sine" }, { f: 28, v: -14 }, { f: 44, v: 18, ease: "sine" }, { f: 60, v: 12, ease: "sine" }],
  headYaw: [{ f: 0, v: 0 }, { f: 20, v: -8, ease: "sine" }, { f: 44, v: 12, ease: "sine" }, { f: 60, v: 8, ease: "sine" }] } });
/** the follow-through as the noodle folds: arms keep sweeping down and across, a small wobble at the end */
clips.add("noodleFollow", { tracks: {
  "R.shoulderPitch": [{ f: 0, v: 80 }, { f: 10, v: 50, ease: "sine" }, { f: 16, v: 58, ease: "sine" }, { f: 24, v: 52, ease: "sine" }],
  "L.shoulderPitch": [{ f: 0, v: 70 }, { f: 10, v: 42, ease: "sine" }, { f: 16, v: 50, ease: "sine" }, { f: 24, v: 44, ease: "sine" }],
  "R.shoulderRoll": [{ f: 0, v: 14 }, { f: 12, v: 24, ease: "sine" }, { f: 24, v: 20 }],
  torsoPitch: [{ f: 0, v: 14 }, { f: 10, v: 20, ease: "sine" }, { f: 24, v: 16, ease: "sine" }],
  headYaw: [{ f: 0, v: 8 }, { f: 12, v: 14, ease: "sine" }, { f: 24, v: 12, ease: "sine" }] } });

/** a rooster's crow (sunrise, 2026-12-08): head thrown back, beak open, wings flapping, tail fanned; then back down */
clips.add("crow", { tracks: { headPitch: [{ f: 0, v: 0 }, { f: 4, v: -35, ease: "snap" }, { f: 30, v: -38 }, { f: 35, v: 0, ease: "sine" }],
  jaw: [{ f: 0, v: 0 }, { f: 4, v: 1, ease: "snap" }, { f: 30, v: 1 }, { f: 33, v: 0 }], tail: [{ f: 0, v: 0 }, { f: 5, v: 30, ease: "snap" }, { f: 32, v: 30 }, { f: 36, v: 0 }],
  ...both("shoulderPitch", [{ f: 0, v: 0 }, { f: 4, v: -60, ease: "snap" }, { f: 8, v: -10 }, { f: 12, v: -60 }, { f: 16, v: -10 }, { f: 20, v: -60 }, { f: 24, v: 0 }]) } });   // the rooster: arms up (negative) = wings out
/** a rooster giving up: head sinks, tail droops */
clips.add("slump", { tracks: { headPitch: [{ f: 0, v: 0 }, { f: 14, v: 42, ease: "sine" }], tail: [{ f: 0, v: 0 }, { f: 14, v: -20, ease: "sine" }], rootY: [{ f: 0, v: 0 }, { f: 14, v: -0.25, ease: "sine" }] } });
