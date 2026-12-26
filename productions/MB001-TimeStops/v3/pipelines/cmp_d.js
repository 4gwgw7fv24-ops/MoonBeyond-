/* Pipeline D: V07, the same skeleton drawn by the toon engine. window.DUMP(t) hands the joints and the face to the Blender version. */
const T0 = 6.6, S2 = 2.72 / .95, FK_ = [[0, 'determined'], [8.2, 'suspicious'], [10.9, 'delighted'], [11.5, 'smug']];
const poseD = t => { const p = M3.clip('tourB', t, { yaw: PI / 2 }), s = { x: 540, y: 1600, s: S2, t, cam: { yaw: .32, pitch: .05, at: [p.root[0], 0, p.root[2]] }, face: face3(t, FK_, {}) }; return [p, s]; };
function render(t0) { const t = t0 + T0; screenSpace(); ctx.fillStyle = vgrad(0, H, '#8FB7CE', '#C9DEE6', '#E9E4D3'); ctx.fillRect(0, 0, W, H); const [p, s] = poseD(t); hero(p, s, { shadow: .3 }); tag3('D: V07, 3D-ASSISTED', 540, 1780, 62); }
window.DUMP = t0 => { const [p, s] = poseD(t0 + T0), X = RG3.solve(p); T3.draw(X, s); return { P: X.P, G: X.G, at: s.cam.at, face: FT.cv.toDataURL('image/png').split(',')[1] }; };
