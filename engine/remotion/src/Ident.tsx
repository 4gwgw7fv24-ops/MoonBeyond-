/** 2.6 s MoonBeyond ident: the moon is a clock; one amber second is still running. Built with the remotion-motion-graphics skill (theme.ts, springs, five-layer stack). */
import React from "react"; import { AbsoluteFill, interpolate, random, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion"; import { loadFont } from "@remotion/fonts"; import { theme as T } from "./theme";
loadFont({ family: "Bricolage Grotesque", url: staticFile("bricolage.ttf"), weight: "200 800" });
export const Ident: React.FC = () => {
  const f = useCurrentFrame(), { fps } = useVideoConfig(), t = f / fps, cl = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
  const rise = spring({ frame: f, fps, config: T.spring.smooth }), sweep = interpolate(t, [0.25, 1.5], [0, 1], { ...cl, easing: T.ease.inOut }), out = interpolate(t, [2.3, 2.6], [1, 0], { ...cl, easing: T.ease.in }), R = 250, a = sweep * Math.PI * 2 - Math.PI / 2;
  return <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 42%, ${T.colors.bgAlt}, ${T.colors.bg} 68%)`, opacity: out }}>
    <svg width={1080} height={1920} style={{ position: "absolute" }}>
      {Array.from({ length: 130 }, (_, i) => <circle key={i} cx={random("x" + i) * 1080} cy={random("y" + i) * 1920} r={0.8 + random("r" + i) * 1.8} fill={T.colors.accent} opacity={(0.2 + 0.6 * random("o" + i)) * (0.75 + 0.25 * Math.sin(t * 3 + i)) * rise} />)}
      <defs><radialGradient id="m" cx="38%" cy="34%" r="75%"><stop offset="0" stopColor="#EAF6FF" /><stop offset=".55" stopColor={T.colors.accent} /><stop offset="1" stopColor="#2F6386" /></radialGradient><radialGradient id="g"><stop offset="0" stopColor={T.colors.glow} /><stop offset="1" stopColor="rgba(255,169,31,0)" /></radialGradient></defs>
      <g transform={`translate(540,${780 + (1 - rise) * 260}) scale(${0.8 + 0.2 * rise})`} opacity={Math.min(1, rise * 1.4)}><circle r={R * 1.9} fill="url(#g)" opacity={sweep * 0.5} /><circle r={R} fill="url(#m)" />
        {[[-90, -60, 46], [70, 40, 62], [-30, 110, 34], [110, -110, 28], [-140, 60, 22]].map(([x, y, r], i) => <circle key={i} cx={x} cy={y} r={r} fill="#4C86AB" opacity={0.28} />)}
        {Array.from({ length: 12 }, (_, i) => { const s = spring({ frame: f - 6 - i * 3, fps, config: T.spring.snappy }), lit = sweep * 12 > i + 0.02 && sweep > 0; return <rect key={i} x={-5} y={-R - 62} width={10} height={i % 3 ? 26 : 42} rx={3} fill={lit ? T.colors.primary : T.colors.accent} opacity={s} transform={`rotate(${i * 30}) translate(0,${(1 - s) * 40})`} />; })}
        <circle cx={Math.cos(a) * (R + 84)} cy={Math.sin(a) * (R + 84)} r={13} fill={T.colors.primary} opacity={sweep > 0 ? 1 : 0} /></g></svg>
    <div style={{ position: "absolute", top: 1200, width: "100%", display: "flex", justifyContent: "center", fontFamily: T.fonts.display, fontWeight: 800, fontSize: 142, letterSpacing: -4 }}>{"MoonBeyond".split("").map((c, i) => { const s = spring({ frame: f - 14 - i * 2, fps, config: T.spring.snappy }); return <span key={i} style={{ color: i < 4 ? T.colors.text : T.colors.primary, opacity: Math.min(1, s), transform: `translateY(${(1 - s) * 70}px) scale(${0.8 + 0.2 * s})` }}>{c}</span>; })}</div>
    <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 45%, transparent 55%, rgba(0,0,0,.5))" }} />
  </AbsoluteFill>;
};
