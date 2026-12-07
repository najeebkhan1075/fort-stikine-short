import React from "react";
import { Composition } from "remotion";
import { FortStikineShort, FORTSTIKINE_FRAMES } from "./videos/fortstikine/Bridge";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="FortStikineShort" component={FortStikineShort} durationInFrames={FORTSTIKINE_FRAMES} fps={30} width={1080} height={1920} />
  </>
);
