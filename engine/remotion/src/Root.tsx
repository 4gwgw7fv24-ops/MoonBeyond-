import React from "react"; import { Composition } from "remotion"; import { MB001Captions, MB001Opening } from "./MB001Opening"; import { Ident } from "./Ident";
export const Root: React.FC = () => <>
  <Composition id="MB001-C-Opening" component={MB001Opening} width={1080} height={1920} fps={30} durationInFrames={405} />
  <Composition id="MB001-C-Captions" component={MB001Captions} width={1080} height={1920} fps={30} durationInFrames={405} />
  <Composition id="MoonBeyond-Ident" component={Ident} width={1080} height={1920} fps={30} durationInFrames={78} />
</>;
