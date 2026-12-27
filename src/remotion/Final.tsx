// The finished video: recorded Studio frames + captions + pre-mixed audio (voice + music), which stops where the mix ends.
// Props come from projects/<name>/blender_final.json (written by the project's make_captions.py; the name is historical).
import React from "react";
import { AbsoluteFill, Audio, Img, staticFile, useCurrentFrame } from "remotion";
import { CAPTION_OLD_SOULS, CAPTION_TUNE, Captions, type Caption } from "./Captions";

/** raised: frame ranges [first, last] whose picture needs the usual caption spot (a note to read): the word sits at the top there.
 *  frames: public/<frames>/<frame 0000>.jpg (from scripts/roblox/post_frames.py) */
export type BlenderFinalProps = { frames: string; count: number; captions: Caption[]; audio?: string; captionStyle?: "oldsouls"; raised?: [number, number][] };
export const BlenderFinal: React.FC<BlenderFinalProps> = ({ frames, captions, audio, captionStyle, raised }) => {
  const f = useCurrentFrame();
  const tune = captionStyle === "oldsouls" ? CAPTION_OLD_SOULS : undefined;
  const up = raised?.some(([a, b]) => f >= a && f <= b);
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <Img src={staticFile(`${frames}/${String(f).padStart(4, "0")}.jpg`)} style={{ width: "100%", height: "100%" }} />
      <Captions captions={captions} tune={up ? { ...(tune ?? CAPTION_TUNE), baseline: 118 } : tune} />
      {audio ? <Audio src={staticFile(audio)} /> : null}
    </AbsoluteFill>
  );
};
