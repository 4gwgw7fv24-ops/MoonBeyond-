/** MB001 concept C, "Paper Time". Yellow = time still running. The table goes cold when the clock stops; one figure keeps its colour. */
import React from "react";
import { AbsoluteFill, Img, random, staticFile, useCurrentFrame } from "remotion";
import { C, Captions, Chip, Clock, Cut, Draw, Grain, SANS, SERIF, Torn, Word, io, land, mix, out, seg, useT } from "./kit";
import words from "../public/words.json";
const TF = 2.62, P = 508 / 908, SQ = 1068 / 1068; const cast = ["lady", "man", "m2", "w2", "m3", "w3"];
const walker = (n: string, t: number, ph = 0, rate = 9) => `${n}${Math.floor(Math.min(t, TF) * rate + ph) % 8}`;
const World: React.FC<{ x: number; y: number; z: number; children: React.ReactNode }> = ({ x, y, z, children }) => <div style={{ position: "absolute", left: 540, top: 960, transform: `scale(${z}) translate(${-x}px,${-y}px)`, transformOrigin: "0 0" }}>{children}</div>;
const Field: React.FC<{ c: string }> = ({ c }) => <AbsoluteFill style={{ background: c }} />;
const track = (t: number, K: number[][]) => { let v = K[0].slice(1); for (let i = 1; i < K.length; i++) { const [t1, ...b] = K[i], d = b.pop() as number; const p = seg(t, t1 - d, t1, io); v = v.map((a, k) => mix(a, b[k], p)); } return v; };

const Table: React.FC<{ t: number }> = ({ t }) => {
  const w = Math.min(t, TF), frozen = t >= TF, hit = seg(t, TF, TF + 0.3);
  const [x, y, z] = track(t, [[0, 540, 900, 1.12], [2.6, 540, 940, 1.02, 2.6], [3.66, 540, -1010, 1.0, 0.86], [4.66, 556, -1040, 1.05, 0.9], [5.34, 1760, -1010, 1.0, 0.62], [6.4, 1790, -1020, 1.05, 0.95]]);
  const kick = frozen ? (1 - hit) * 0.05 : 0; const d1 = land(t, 3.16, 90), d2 = land(t, 3.3, 90), d3 = land(t, 3.44, 90);
  const wave = seg(t, 5.2, 5.66, (n) => n), flat = seg(t, 5.7, 5.9);
  const wp = Array.from({ length: 160 }, (_, i) => { const u = i / 159, a = Math.exp(-(((u - 0.32) / 0.2) ** 2)) * 118 + 8; return `${i ? "L" : "M"}${1330 + u * 900},${-1330 + Math.sin(i * 1.33) * a * (0.55 + 0.45 * random("w" + i)) * (1 - flat)}`; }).join(" ");
  return <><Field c={frozen ? C.cold : C.warm} /><World x={x} y={y} z={z * (1 + kick)}>
    {/* street */}
    <Torn x={-60} y={150} w={1200} h={1010} seed="sky" fill={frozen ? "#8395A6" : "#D9B777"} r={-1.4} />
    <div style={{ position: "absolute", left: 60, top: 235, width: 960, height: 830, transform: "rotate(1.1deg)", overflow: "hidden", boxShadow: "8px 14px 0 rgba(15,15,20,.2)", border: `12px solid ${C.off}` }}><Img src={staticFile("cut/street.jpg")} style={{ width: 960, filter: frozen ? "brightness(.86)" : "sepia(.55) brightness(1.05)" }} /></div>
    <Clock x={540} y={585} R={330} min={-1.32 + Math.floor(w * 2) * 0.264} sec={Math.floor(w * 4) * 5 - 50} r={-3} face={frozen ? "#DDE3E6" : C.yellow} />
    <div style={{ position: "absolute", left: -200, top: 1330, width: 1500, height: 26, background: C.ink, transform: "rotate(-.4deg)" }} />
    <Cut src="bus" x={-330 + w * 330} y={1090} h={600} ar={1568 / 1168} r={Math.floor(w * 7) % 2 ? 0.4 : -0.3} />
    <Cut src={walker("m2", t, 3)} x={960 - w * 46} y={1080} h={560} ar={P} flip />
    <Cut src={walker("lady", t)} x={40 + w * 72} y={1140} h={640} ar={P} />
    <Cut src={walker("w3", t, 5)} x={1010 - w * 110} y={1150} h={650} ar={P} flip lift={1.3} />
    <Cut src={frozen ? "leap" : walker("man", t, 2, 12)} x={frozen ? 575 : 170 + w * 152} y={frozen ? 1085 : 1165} h={frozen ? 790 : 700} ar={frozen ? 1 : P} r={frozen ? -4 : 0} lift={frozen ? 2.6 : 1.4} />
    {/* rain on threads */}
    {[[250, -1230, 470, 700, d1, 0], [770, -1390, 640, 560, d2, 4], [500, -880, 380, 1080, d3, -5]].map(([cx, cy, h, l, d, r], i) => { const q = d as ReturnType<typeof land>; return q.on ? <React.Fragment key={i}><div style={{ position: "absolute", left: (cx as number) - 2, top: (cy as number) - (l as number) - 700 - q.dy, width: 4, height: (l as number) + 700 - (h as number) * 0.38, background: C.ink, opacity: 0.75 }} /><Cut src="drop" x={cx as number} y={(cy as number) - q.dy} h={h as number} ar={1} r={(r as number) + q.dr} lift={q.lift + 0.6} /></React.Fragment> : null; })}
    <svg style={{ position: "absolute", left: 0, top: 0, overflow: "visible", zIndex: 30 }}><Draw d="M 250 -1010 L 250 -690" len={330} p={seg(t, 3.62, 3.9)} w={12} /><Draw d="M 205 -752 L 250 -686 L 295 -752" len={170} p={seg(t, 3.82, 3.98)} w={12} /><Draw d="M 164 -920 L 336 -790" len={220} p={seg(t, 4.14, 4.28)} c={C.ink} w={16} /></svg>
    <Chip t={t} at={4.18} x={330} y={-680} size={62}>FALLING SPEED: 0</Chip>
    {/* traffic without sound */}
    <Torn x={1270} y={-1520} w={1010} h={380} seed="graph" fill={C.off} r={0.8} edge="#FFFDF6" />
    <svg style={{ position: "absolute", left: 0, top: 0, overflow: "visible", zIndex: 20 }}><path d="M1310 -1330 H2240" stroke={C.ink} strokeWidth={3} opacity={0.35} /><Draw d={wp} len={9000} p={flat > 0 ? 1 : wave * 0.92} c={flat > 0.5 ? C.ink : C.red} w={8} /></svg>
    <Cut src="bus" x={1890} y={-900} h={1000} ar={1568 / 1168} r={1} /><Cut src="car" x={1660} y={-690} h={640} ar={1568 / 968} r={-1.5} lift={1.6} />
    <Chip t={t} at={5.02} x={1300} y={-1560} size={40}>CAR HORN</Chip>
    <Chip t={t} at={5.72} x={1500} y={-1235} size={58} serif bg="transparent" fg={C.ink} r={0}>sound is air, moving</Chip>
  </World></>;
};

/** 8 billion, one sheet. Zooms out from a few to a crowd, then back in on the only one still walking. */
const COLS = 17, ROWS = 15, HX = 9, HY = 7;
const Crowd: React.FC<{ t: number }> = ({ t }) => {
  const [x, y, z] = track(t, [[6.3, 150, 330, 1.7], [7.5, 0, 0, 0.42, 1.2], [8.5, 0, 0, 0.4, 1.0], [9.36, 1 * 190, 60, 1.42, 0.72]]); const ring = seg(t, 8.56, 8.86), you = t >= 8.56;
  return <><Field c={C.cold} /><World x={x} y={y} z={z}>
    {Array.from({ length: ROWS * COLS }, (_, i) => { const r = Math.floor(i / COLS), c = i % COLS, me = r === HY && c === HX; const px = (c - 8) * 190 + (r % 2 ? 60 : -30) + (random("x" + i) - 0.5) * 46, py = (r - 7) * 300 + (random("y" + i) - 0.5) * 50; const k = Math.floor(random("k" + i) * 6), ph = Math.floor(random("p" + i) * 8);
      if (Math.abs(px - x) * z > 720 || Math.abs(py - y) * z > 1230) return null;
      if (you && !me && Math.abs(px - 190) < 215 && Math.abs(py - 60) < 330) return null;
      return me && you ? <Cut key={i} src={`hero${Math.floor(t * 9) % 8}`} x={190} y={60} h={520} ar={P} lift={2} z={900} /> : <Cut key={i} src={`${cast[k]}${ph}`} x={px} y={py} h={500} ar={P} flip={random("f" + i) > 0.5} z={r + 1} />; })}
    <svg style={{ position: "absolute", left: 0, top: 0, overflow: "visible", zIndex: 950 }}><Draw d="M 40 -250 C 250 -330 400 -160 395 70 C 390 310 190 400 60 330 C -70 250 -80 -120 90 -262" len={1900} p={ring} c={C.yellow} w={26} /></svg>
  </World>
    {t >= 6.6 && t < 8.5 && <div style={{ position: "absolute", left: 0, right: 0, top: 640, zIndex: 60, display: "flex", justifyContent: "center" }}><div style={{ position: "relative", width: 1000, height: 270 }}><Torn x={0} y={0} w={1000} h={270} seed="num" fill={C.off} r={-1.5} edge="#FFFDF6" /><div style={{ position: "absolute", inset: 0, textAlign: "center", transform: "rotate(-1.5deg)" }}><div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 122, letterSpacing: -5, color: C.ink, lineHeight: 1, paddingTop: 38 }}>{Math.round(8e9 * seg(t, 6.6, 7.1)).toLocaleString("en-GB")}</div><div style={{ fontFamily: SERIF, fontStyle: "italic", fontWeight: 500, fontSize: 56, color: C.ink, opacity: t > 7.4 ? 1 : 0, marginTop: 14 }}>people, all mid-step</div></div></div></div>}
  </>;
};

const Power: React.FC<{ t: number }> = ({ t }) => {
  const rot = Math.floor(t * 7.5) * 1.6, pose = t < 9.8 ? 0 : t < 9.94 ? 1 : t < 10.1 ? 2 : 3, up = seg(t, 9.74, 10.2), z = mix(1, 1.09, seg(t, 9.4, 11.2, (n) => n));
  const F: [string, number, number, number, number, number][] = [["drop", 170, 420, 190, 1, 9.5], ["leap", 880, 360, 420, 1, 9.62], ["car", 210, 1150, 330, 1568 / 968, 9.74], ["lady2", 940, 1030, 470, P, 9.86], ["drop", 860, 700, 120, 1, 9.98], ["m33", 130, 760, 420, P, 10.1]];
  return <><Field c={C.yellow} /><AbsoluteFill style={{ transform: `scale(${z})` }}>
    <svg width={1080} height={1920} style={{ position: "absolute" }}><g transform={`translate(540,860) rotate(${rot})`}>{Array.from({ length: 14 }, (_, i) => <polygon key={i} points={`0,0 ${1500 * Math.cos(0.12)},${-1500 * Math.sin(0.12)} ${1500 * Math.cos(0.12)},${1500 * Math.sin(0.12)}`} fill="#F3A712" transform={`rotate(${(i * 360) / 14})`} />)}</g></svg>
    <Clock x={540} y={790} R={350} min={0} sec={0} r={4} face="#DDE3E6" />
    {F.map(([s, x, y, h, ar, at], i) => { const d = land(t, at, 60, i % 2 ? 4 : -4); return d.on ? <Cut key={i} src={s} x={x} y={y - up * 26 * (1 + (i % 3)) - d.dy} h={h} ar={ar} r={(i % 2 ? 7 : -6) + d.dr} lift={d.lift + 1} /> : null; })}
    <Cut src={`arms${pose}`} x={540} y={930 - up * 40} h={1060} ar={1} lift={2.4} />
  </AbsoluteFill></>;
};

const Eye: React.FC<{ t: number }> = ({ t }) => {
  const z = mix(1, 1.08, seg(t, 11.15, 12.4, (n) => n)), stop = 11.78, go = seg(t, 11.13, stop, (n) => n), pupil = 92 + 46 * seg(t, 11.8, 12.3), S = [[-1, 0, 11.9], [1, 1, 12.02], [-1, 2, 12.16], [1, 3, 12.28], [-1, 4, 12.38]];
  const lid = "M 90 1010 C 250 760 470 690 600 700 C 780 712 930 860 1010 1040 C 860 1170 700 1240 540 1236 C 350 1230 190 1130 90 1010 Z";
  return <><Field c={C.cold} /><AbsoluteFill style={{ transform: `scale(${z})`, transformOrigin: "50% 52%" }}>
    <Torn x={-40} y={560} w={1180} h={860} seed="eye" fill="#CFC9BC" r={-1.5} />
    <svg width={1080} height={1920} style={{ position: "absolute", overflow: "visible" }}><defs><clipPath id="lid"><path d={lid} /></clipPath></defs>
      {Array.from({ length: 46 }, (_, i) => <path key={i} d={`M ${-20} ${600 + i * 18} C 260 ${520 + i * 19 - 90 * Math.exp(-(((i - 8) / 9) ** 2))} 800 ${520 + i * 19 - 90 * Math.exp(-(((i - 8) / 9) ** 2))} 1110 ${620 + i * 18}`} stroke={C.ink} strokeWidth={2 + 3.4 * Math.abs(Math.sin(i * 0.5))} fill="none" opacity={0.42} />)}
      <path d={lid} fill={C.off} stroke={C.ink} strokeWidth={15} /><g clipPath="url(#lid)"><circle cx={548} cy={955} r={236} fill={C.ink} /><circle cx={548} cy={955} r={222} fill={C.yellow} />
        {Array.from({ length: 90 }, (_, i) => <line key={i} x1={548 + Math.cos(i * 0.0698) * (pupil + 6)} y1={955 + Math.sin(i * 0.0698) * (pupil + 6)} x2={548 + Math.cos(i * 0.0698) * (178 + 42 * random("i" + i))} y2={955 + Math.sin(i * 0.0698) * (178 + 42 * random("i" + i))} stroke={i % 3 ? "#8A5A00" : C.ink} strokeWidth={i % 3 ? 4 : 3} />)}
        <circle cx={548} cy={955} r={pupil} fill={C.black} /><rect x={470} y={835} width={74} height={62} fill={C.off} transform="rotate(-12 500 860)" /><path d={lid} fill="none" stroke="rgba(20,20,25,.28)" strokeWidth={70} transform="translate(0,-14)" /></g>
      {Array.from({ length: 17 }, (_, i) => { const u = i / 16, x = 130 + u * 850, y = 955 - 262 * Math.sin(Math.PI * (0.08 + u * 0.86)) ** 0.8; return <path key={i} d={`M ${x} ${y} Q ${x + (u - 0.5) * 60} ${y - 66} ${x + (u - 0.5) * 190} ${y - 112 - 26 * Math.sin(u * 3.1)}`} stroke={C.ink} strokeWidth={13} strokeLinecap="round" fill="none" />; })}</svg>
    <svg width={1080} height={1920} style={{ position: "absolute", overflow: "visible" }}><g transform="translate(548,60)"><circle r={272} cx={9} cy={15} fill="rgba(15,15,20,.26)" /><circle r={272} fill={C.off} /><circle r={250} fill={C.ink} /><circle r={234} fill={t < 11.78 ? C.yellow : "#D5DBDF"} />{Array.from({ length: 9 }, (_, i) => <circle key={i} r={214 - i * 22} fill="none" stroke={C.ink} strokeWidth={1.5 + i * 0.5} opacity={0.35} />)}</g></svg>
    {/* strips of light: they arrive, then simply stop, short of the pupil */}
    <svg width={1080} height={1920} style={{ position: "absolute", overflow: "visible" }}>{Array.from({ length: 7 }, (_, i) => { const a = -Math.PI / 2 + (i - 3) * 0.15, R0 = 760, end = 290 + random("e" + i) * 70, head = mix(R0, end, go), dead = t >= stop; return <g key={i} transform={`translate(548,955) rotate(${(a * 180) / Math.PI})`}>{Array.from({ length: 12 }, (_, k) => head + k * 76 < 640 && head + k * 76 > 0 && <rect key={k} x={head + k * 76} y={-15} width={52} height={30} fill="rgba(15,15,20,.25)" transform="translate(5,9)" />)}{Array.from({ length: 12 }, (_, k) => head + k * 76 < 640 && head + k * 76 > 0 && <rect key={k + 20} x={head + k * 76} y={-15 + (random(`${i}-${k}`) - 0.5) * 5} width={52} height={30} fill={dead ? C.off : "#FFF3B8"} stroke={C.ink} strokeWidth={3} />)}</g>; })}</svg>
  </AbsoluteFill>
    <Chip t={t} at={11.44} x={290} y={1290} size={72}>NO NEW LIGHT</Chip>
    {S.map(([d, i, at]) => { const p = seg(t, at, at + 0.14); return t >= at ? <Torn key={i} x={(d as number) * (1 - p) * 1250 - 80} y={-60 + (i as number) * 390} w={1240} h={480} seed={"n" + i} fill={C.black} edge="#2A2C31" r={(i as number) % 2 ? 1.2 : -1} z={80 + (i as number)} /> : null; })}
  </>;
};

/** picture only: no captions, no sound */
export const MB001Opening: React.FC = () => {
  const f = useCurrentFrame(), t = useT(2), rt = f / 30;
  return <AbsoluteFill style={{ background: C.black }}>
    {rt < 6.4 ? <Table t={t} /> : rt < 9.36 ? <Crowd t={t} /> : rt < 11.13 ? <Power t={t} /> : rt < 12.54 ? <Eye t={t} /> : null}
    {rt < 12.54 && <Grain />}
    {rt < 12.54 && <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 46%, rgba(0,0,0,0) 62%, rgba(10,12,20,.22) 100%)" }} />}
  </AbsoluteFill>;
};
/** caption layer on its own, transparent: re-render this (not the picture) when the voice changes */
export const MB001Captions: React.FC = () => <AbsoluteFill><Captions words={words as Word[]} /></AbsoluteFill>;
void out;
