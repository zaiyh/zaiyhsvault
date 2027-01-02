import React from "react";
import { Composition } from "remotion";
import { BlenderFinal, type BlenderFinalProps } from "./remotion/Final";

export const Root: React.FC = () => (
  <>
    {/* The finished video: python scripts/final_render.py <out.mp4> projects/<name>/blender_final.json */}
    <Composition
      id="BlenderFinal" component={BlenderFinal} fps={30} width={1080} height={1920} durationInFrames={30}
      defaultProps={{ frames: "blender/sample", count: 30, captions: [] } as BlenderFinalProps}
      calculateMetadata={({ props }) => ({ durationInFrames: props.count })}
    />
  </>
);
