/** MoonBeyond editorial kit: reusable paper-collage parts. Graphics are sampled "on twos" (15 poses a second); captions run on ones. */
import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, random, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont } from "@remotion/fonts";

loadFont({ family: "Libre Franklin", url: staticFile("librefranklin.ttf"), weight: "100 900" });
loadFont({ family: "Newsreader", url: staticFile("newsreader-italic.ttf"), weight: "200 800", style: "italic" });
export const C = { ink: "#17171A", paper: "#EFEBE0", off: "#F7F4EB", warm: "#E6D9BE", cold: "#A9B7C4", dark: "#1B2632", yellow: "#FFC91F", red: "#C8453C", black: "#111214" };
export const SANS = "Libre Franklin", SERIF = "Newsreader";
export const out = Easing.bezier(0.16, 1, 0.3, 1), io = Easing.bezier(0.7, 0, 0.2, 1);
/** seconds, held for two frames */
export const useT = (hold = 2) => { const f = useCurrentFrame(), { fps } = useVideoConfig(); return (Math.floor(f / hold) * hold) / fps; };
export const seg = (t: number, a: number, b: number, e: (n: number) => number = out) => interpolate(t, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
export const mix = (a: number, b: number, p: number) => a + (b - a) * p;

/** A printed cut-out with a baked contact + soft shadow. x,y = centre; h = height in px; lift = distance from the table. */
export const Cut: React.FC<{ src: string; x: number; y: number; h: number; ar: number; r?: number; lift?: number; flip?: boolean; o?: number; z?: number }> = ({ src, x, y, h, ar, r = 0, lift = 1, flip, o = 1, z }) => {
  const w = h * ar, base: React.CSSProperties = { position: "absolute", left: 0, top: 0, width: w, height: h };
  return <div style={{ position: "absolute", left: x - w / 2, top: y - h / 2, width: w, height: h, transform: `rotate(${r}deg)`, opacity: o, zIndex: z }}>
    <Img src={staticFile(`cut/${src}.sh.png`)} style={{ ...base, transform: `translate(${7 * lift}px,${13 * lift}px) scale(${flip ? -1 : 1},1)`, opacity: 0.5 / (0.7 + 0.3 * lift) }} />
    <Img src={staticFile(`cut/${src}.png`)} style={{ ...base, transform: flip ? "scale(-1,1)" : undefined }} />
  </div>;
};
/** paper drop-in: 6 frames, no overshoot */
export const land = (t: number, at: number, dy = 70, dr = 3) => { const p = seg(t, at, at + 0.24); return { on: t >= at - 0.001, dy: (1 - p) * dy, dr: (1 - p) * dr, lift: 1 + (1 - p) * 3 }; };

/** screen-locked paper grain that changes state every 8 frames */
export const Grain: React.FC = () => { const f = useCurrentFrame(), i = Math.floor(f / 8) % 3; return <AbsoluteFill style={{ mixBlendMode: "multiply", opacity: 0.62 }}>{[0, 1, 2].map((k) => <Img key={k} src={staticFile(`cut/paper${k}.jpg`)} style={{ position: "absolute", width: 1080, height: 1920, visibility: k === i ? "visible" : "hidden", filter: "brightness(1.22)" }} />)}</AbsoluteFill>; };

/** label chip: strip wipes on from its left edge, text follows */
export const Chip: React.FC<{ t: number; at: number; x: number; y: number; size?: number; bg?: string; fg?: string; r?: number; children: string; serif?: boolean }> = ({ t, at, x, y, size = 38, bg = C.ink, fg = C.off, r = -1.2, children, serif }) => {
  if (t < at) return null; const p = seg(t, at, at + 0.36), q = t > at + 0.26 ? 1 : 0;
  return <div style={{ position: "absolute", left: x, top: y, transform: `rotate(${r}deg)`, clipPath: `inset(-20px ${(1 - p) * 100}% -20px -20px)`, zIndex: 40 }}><div style={{ background: bg, color: fg, padding: serif ? "2px 20px 10px" : "10px 20px 11px", fontFamily: serif ? SERIF : SANS, fontStyle: serif ? "italic" : "normal", fontWeight: serif ? 500 : 800, fontSize: size, letterSpacing: serif ? 0 : size * 0.03, lineHeight: 1.05, whiteSpace: "nowrap", boxShadow: bg === "transparent" ? "none" : "4px 7px 0 rgba(20,20,25,.22)" }}><span style={{ opacity: q }}>{children}</span></div></div>;
};
/** jagged torn edge polygon, deterministic per seed */
export const torn = (w: number, h: number, seed: string, step = 26, amp = 9) => {
  const P: string[] = [], j = (k: string) => (random(seed + k) - 0.5) * 2 * amp; const nx = Math.ceil(w / step), ny = Math.ceil(h / step);
  for (let i = 0; i <= nx; i++) P.push(`${(i / nx) * w},${j("t" + i)}`); for (let i = 1; i <= ny; i++) P.push(`${w + j("r" + i)},${(i / ny) * h}`);
  for (let i = nx - 1; i >= 0; i--) P.push(`${(i / nx) * w},${h + j("b" + i)}`); for (let i = ny - 1; i > 0; i--) P.push(`${j("l" + i)},${(i / ny) * h}`); return P.join(" ");
};
export const Torn: React.FC<{ x: number; y: number; w: number; h: number; seed: string; fill: string; r?: number; lift?: number; edge?: string; z?: number; amp?: number }> = ({ x, y, w, h, seed, fill, r = 0, lift = 1, edge = C.off, z, amp = 9 }) =>
  <svg style={{ position: "absolute", left: x, top: y, overflow: "visible", transform: `rotate(${r}deg)`, zIndex: z }} width={w} height={h}><polygon points={torn(w, h, seed, 26, amp)} fill="rgba(15,15,20,.26)" transform={`translate(${8 * lift},${14 * lift})`} /><polygon points={torn(w, h, seed + "e", 22, amp + 5)} fill={edge} /><polygon points={torn(w, h, seed, 26, amp)} fill={fill} /></svg>;

export type Word = { w: string; s: number; e: number; line: number };
/** word-synced captions: ink strip, spoken word sits in a yellow box. Runs on ones. */
export const Captions: React.FC<{ words: Word[]; y?: number; size?: number }> = ({ words, y = 1470, size = 74 }) => {
  const f = useCurrentFrame(), { fps } = useVideoConfig(), t = f / fps; const G: Word[][] = [];
  words.forEach((w, i) => { const p = words[i - 1], g = G[G.length - 1]; if (!g || p.line !== w.line || g.length >= 4 || (g.map((q) => q.w).join(" ") + w.w).length > 17 || /[.,?!]$/.test(p.w)) G.push([w]); else g.push(w); });
  const i = G.findIndex((g, k) => t >= (k ? g[0].s - 0.04 : -1) && t < Math.min(g[g.length - 1].e + 0.3, G[k + 1] ? G[k + 1][0].s - 0.04 : 99)); if (i < 0) return null; const g = G[i];
  return <div style={{ position: "absolute", left: 0, right: 0, top: y, display: "flex", justifyContent: "center", zIndex: 100 }}><div style={{ background: C.ink, padding: "10px 16px", display: "flex", fontFamily: SANS, fontWeight: 800, fontSize: size, lineHeight: 1.12, letterSpacing: -1 }}>
    {g.map((w, k) => { const on = t >= w.s - 0.03 && t < (g[k + 1] ? g[k + 1].s - 0.03 : w.e + 0.05); return <span key={k} style={{ padding: "0 12px 4px", background: on ? C.yellow : "transparent", color: on ? C.ink : t >= w.s - 0.03 ? C.off : "#9A9A98" }}>{w.w}</span>; })}
  </div></div>;
};
/** paper clock. mins = minutes to midnight as a float */
export const Clock: React.FC<{ x: number; y: number; R: number; min: number; sec?: number; r?: number; face?: string }> = ({ x, y, R, min, sec, r = 0, face = C.off }) => {
  const hand = (deg: number, l: number, w: number, c: string, tail = 0.18) => <polygon points={`${-w},${R * tail} ${w},${R * tail} ${w * 0.62},${-R * l} ${-w * 0.62},${-R * l}`} fill={c} transform={`rotate(${deg})`} />;
  const wob = (k: number, q: number) => Array.from({ length: 64 }, (_, i) => { const a = (i / 64) * Math.PI * 2, d = q + (random("c" + k + i) - 0.5) * 5; return `${Math.cos(a) * d},${Math.sin(a) * d}`; }).join(" ");
  return <svg style={{ position: "absolute", left: x - R * 1.2, top: y - R * 1.2, transform: `rotate(${r}deg)`, overflow: "visible" }} width={R * 2.4} height={R * 2.4} viewBox={`${-R * 1.2} ${-R * 1.2} ${R * 2.4} ${R * 2.4}`}>
    <polygon points={wob(1, R * 1.1)} fill="rgba(15,15,20,.26)" transform={`translate(${R * 0.03},${R * 0.05})`} /><polygon points={wob(1, R * 1.1)} fill={C.off} /><polygon points={wob(2, R * 1.05)} fill={C.ink} /><polygon points={wob(3, R * 0.97)} fill={face} />
    {Array.from({ length: 60 }, (_, i) => <rect key={i} x={i % 5 ? -R * 0.007 : -R * 0.017} y={-R * 0.93} width={i % 5 ? R * 0.014 : R * 0.034} height={i % 5 ? R * 0.045 : R * 0.11} fill={C.ink} transform={`rotate(${i * 6})`} />)}
    {["XII", "I", "II", "III", "IIII", "V", "VI", "VII", "VIII", "IX", "X", "XI"].map((n, i) => <text key={n} transform={`rotate(${i * 30}) translate(0,${-R * 0.64})`} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={R * 0.17} fill={C.ink}>{n}</text>)}
    <g transform={`translate(${R * 0.012},${R * 0.024})`} opacity={0.25}>{hand((min / 60) * 30, 0.5, R * 0.034, C.ink)}{hand(min * 6, 0.8, R * 0.024, C.ink)}</g>
    {hand((min / 60) * 30, 0.5, R * 0.034, C.ink)}{hand(min * 6, 0.8, R * 0.024, C.ink)}{sec !== undefined && hand(sec * 6, 0.86, R * 0.01, C.red, 0.22)}<circle r={R * 0.05} fill={C.ink} /><circle r={R * 0.018} fill={C.off} /></svg>;
};
/** hand-cut arrow / line that draws head-first */
export const Draw: React.FC<{ d: string; len: number; p: number; c?: string; w?: number; dash?: string }> = ({ d, len, p, c = C.red, w = 9 }) => <path d={d} fill="none" stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={len} strokeDashoffset={len * (1 - p)} />;
