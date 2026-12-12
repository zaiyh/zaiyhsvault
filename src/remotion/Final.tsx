// The finished video: 3D reel + captions + audio. Layer order as measured: render (with shake and motion blur) →
// captions on top → encode. The audio is one pre-mixed file (voice + music bed), which stops dead where the mix ends.
import React from "react";
import { AbsoluteFill, Audio, Img, staticFile, useCurrentFrame } from "remotion";
import { CanvasHost } from "./CanvasHost";
import { CAPTION_OLD_SOULS, Captions, type Caption } from "./Captions";

export type FinalProps = { shots: Record<string, unknown>; captions: Caption[]; audio?: string; scale?: number };

export const Final: React.FC<FinalProps> = ({ shots, captions, audio, scale }) => (
  <AbsoluteFill style={{ background: "#000" }}>
    <CanvasHost program="reel" props={shots} scale={scale} />
    <Captions captions={captions} />
    {audio ? <Audio src={staticFile(audio)} /> : null}
  </AbsoluteFill>
);

/** The Blender engine's video: its rendered frames (public/<frames>/<frame 0000>.jpg, scripts/blender/render_video.py)
 *  under the same captions and pre-mixed audio as Final. */
export type BlenderFinalProps = { frames: string; count: number; captions: Caption[]; audio?: string; captionStyle?: "oldsouls" };
export const BlenderFinal: React.FC<BlenderFinalProps> = ({ frames, captions, audio, captionStyle }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <Img src={staticFile(`${frames}/${String(f).padStart(4, "0")}.jpg`)} style={{ width: "100%", height: "100%" }} />
      <Captions captions={captions} tune={captionStyle === "oldsouls" ? CAPTION_OLD_SOULS : undefined} />
      {audio ? <Audio src={staticFile(audio)} /> : null}
    </AbsoluteFill>
  );
};

/** a single caption over a plain frame or a still: used to check the caption style against the reference */
export const CaptionTest: React.FC<{ word: string; background?: string }> = ({ word, background }) => (
  <AbsoluteFill style={{ background: "#5a5560" }}>
    {background ? <img src={staticFile(background)} style={{ position: "absolute", width: "100%", height: "100%" }} /> : null}
    <Captions captions={[{ w: word, f: 0 }]} />
  </AbsoluteFill>
);
