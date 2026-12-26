"""CONAN'S HOME: his permanent bedroom, reusable in every MoonBeyond episode. A set for engine/blender/plate.py.
   home(P) = today. home10(P) = the same room ten years later (dust, sun-bleach, one poster giving up). Everything that moves lives in home.js, at the anchors listed there.
   Canvas pixels, z = -y. Wall meets floor at y 1668. Left to right: bed and fossils | window, telescope | chess | guitar and amp | robotics bench."""
from mathutils import Vector
OLD = LAB = 0
def lum(c, k, d='#C2B59B'):
    a, b = [[int(q[i:i + 2], 16) for i in (1, 3, 5)] for q in (c, d)]; return '#%02X%02X%02X' % tuple(round(x + (y - x) * k) for x, y in zip(a, b))
def build(P, old=0):
    A = (lambda c: lum(c, .34)) if old else (lambda c: c)
    B = lambda x, y, w, h, m, d0=-10, d1=0, b=0: P.box(x, x + w, -y - h, -y, A(m) if isinstance(m, str) else m, d0, d1, b)
    poly = lambda pts, m, d0, d1, b=0: P.poly([(x, -y) for x, y in pts], A(m) if isinstance(m, str) else m, d0, d1, b)
    disc = lambda x, y, r, m, d0, d1, **k: P.disc(x, -y, r, A(m) if isinstance(m, str) else m, d0, d1, **k)
    ball = lambda x, d, y, r, m, sz=1: P.ball(x, d, -y, r, A(m), sz); lathe = lambda x, d, pr, m: P.lathe(x, d, [(r, -y) for r, y in pr], A(m) if isinstance(m, str) else m)
    tube = lambda pts, r, m: P.tube([(x, d, -y) for x, d, y in pts], r, A(m)); text = lambda s, x, y, z, m, d, w=None, rot=0: P.text(s, x, -y, z, A(m), d, 2, w, rot)
    def cyl(a, b, r0, r1, c, d=-90):
        q = Vector((b[0] - a[0], 0, -b[1] + a[1])); q.normalize(); n = Vector((-q.z, 0, q.x)); u = Vector((0, 1, 0)); v = [Vector((p[0], d, -p[1])) + (n * math.cos(t) + u * math.sin(t)) * r for p, r in ((a, r0), (b, r1)) for t in [math.tau * i / 28 for i in range(28)]]; o = P.mesh([tuple(k) for k in v], [(i, (i + 1) % 28, 28 + (i + 1) % 28, 28 + i) for i in range(28)] + [tuple(range(28))[::-1], tuple(range(28, 56))], A(c)); [setattr(f, 'use_smooth', len(f.vertices) == 4) for f in o.data.polygons]
    def frame(x, y, w, h, c='#6E4632', bg='#FFFDF5', t=14): B(x, y, w, h, c, -26, 0, 4); B(x + t, y + t, w - 2 * t, h - 2 * t, bg, -28, -20)
    def books(x, y, hs, d=-64, seed=0, lean=0):
        cs = ['#D8503E', '#2F6E8C', '#F2B63C', '#6B4C86', '#4F8A4C', '#E8DCC0', '#C96F4A']
        for i, (w, h) in enumerate(hs): B(x, y - h, w, h, cs[(i * 3 + seed) % 7], d, d + 50, 2); P.hold += 1; B(x + 2, y - h * .8, w - 4, 6, '#FFF1D6', d - 1.5, d); B(x + 2, y - h * .26, w - 4, 4, '#FFF1D6', d - 1.5, d); P.hold -= 1; x += w + 2
        return x
    def shelf(x, y, w, d=-92): B(x, y, w, 20, '#A9683F', d, 0, 4); [B(X, y + 20, 12, 34, '#8A5A3C', -60, 0) for X in (x + 36, x + w - 48)]
    P.sun = (.75, 1., -.8) if not old else (.95, 1., -.62); P.energy = 2.5 if not old else 2.1; P.sky = ('#FFE9CF', .95) if not old else ('#EBD9BC', .74)
    wall, stripe, low = '#93C7C6', '#7FB6B8', '#EFE0BC'; wx, wy, ww, wh = 580, 250, 400, 600
    for a in ((-320, -320, wx + 320, 2020), (wx + ww, -320, 2540 - wx - ww, 2020), (wx, -320, ww, wy + 320), (wx, wy + wh, ww, 2020 - 320 - wy - wh)):
        P.i += 0; P.hold += 1; P.quiet(); B(*a, wall, 0, 30); P.quiet(0); P.hold -= 1
    # a star map painted straight on the wall, his own work
    P.quiet(); P.hold += 1
    stars = [(-250, 40), (-150, -40), (-30, 10), (60, -90), (180, -60), (330, 90), (1060, 20), (1180, -70), (1290, 10), (1400, -40), (1420, 90), (1300, 130), (1620, 60), (1730, -60), (1860, 10), (1960, -80), (2080, 0), (2200, 80), (2330, 20), (2450, -60)]
    for i, (x, y) in enumerate(stars): disc(x, y, 8 + 4 * (i % 3), '#FFF6DA', -3, 0, n=8)
    for a, b in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 8), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19)): p, q = stars[a], stars[b]; l = math.hypot(q[0] - p[0], q[1] - p[1]); n = (-(q[1] - p[1]) / l * 1.8, (q[0] - p[0]) / l * 1.8); poly([(p[0] + n[0], p[1] + n[1]), (q[0] + n[0], q[1] + n[1]), (q[0] - n[0], q[1] - n[1]), (p[0] - n[0], p[1] - n[1])], '#C9E8E2', -2, 0)
    P.hold -= 1; P.i += 1; P.quiet(0)
    B(-320, 1240, 2860, 26, '#FFF6E2', -16, 0, 3); B(-320, 1266, 2860, 400, low, -8, 0); [B(x, 1300, 170, 300, '#F6EACB', -14, -6, 4) for x in range(-310, 2500, 200)]; B(-320, 1610, 2860, 60, '#FFF6E2', -20, 0, 3)
    for a in ((wx - 26, wy - 26, 26, wh + 52), (wx + ww, wy - 26, 26, wh + 52), (wx - 26, wy - 26, ww + 52, 26), (wx + ww / 2 - 7, wy, 14, wh), (wx, wy + wh * .48, ww, 12)): B(*a, '#FFF6E2', -26, 20, 3)
    B(wx - 60, wy + wh, ww + 120, 28, '#FFF6E2', -96, 0, 5)
    # ---- left wall: moon print, eclipse diagram, fossil shelf
    frame(-270, 300, 250, 330, bg='#1C2A48'); disc(-145, 430, 74, '#F3EBD2', -32, -26); [disc(-145 + a, 430 - b, r, '#D9CDAE', -34, -30) for a, b, r in ((-24, 22, 17), (26, -16, 22), (-14, -34, 11), (32, 32, 9))]; text('MOONBEYOND', -145, 566, 50, '#F2B63C', -30, 186)
    frame(30, 330, 330, 210, '#8A5A3C', '#FFFDF5'); disc(94, 424, 38, '#F2B63C', -34, -28); disc(212, 424, 15, '#8C93A8', -34, -28); disc(310, 424, 27, '#4E93B8', -34, -28); P.quiet(); poly([(94, 386), (212, 409), (310, 414), (310, 434), (212, 439), (94, 462)], '#FFE9A8', -30, -27.5); P.quiet(0); text('ECLIPSE: SOMEBODY IS STANDING IN MY LIGHT', 195, 508, 20, '#3A2F38', -30, 290)
    frame(60, 575, 270, 130, '#3A3F4E', '#FFFDF5', 10); text('DEAR HUMAN,', 195, 606, 24, '#2F5D86', -30, 200); text('PLEASE STOP CALLING.', 195, 640, 24, '#3A2F38', -30, 230); text('- SPACE', 240, 674, 22, '#3A2F38', -30, 100)
    shelf(-270, 860, 760); c = '#D9A878'                                      # ammonite, trilobite, dinosaur skull, moon rock
    P.hold += 1; P.i += 1
    for k in range(14): t0 = k * .9; tube([(-206 + (8 + 3.1 * t) * math.cos(t), -50, 806 - (8 + 3.1 * t) * math.sin(t)) for t in [t0 + j * .3 for j in range(4)]], 6 + k * .55, [c, '#C08E60'][k % 2])
    P.hold -= 1; P.i += 1; B(-262, 850, 112, 10, '#3A3F4E', -80, -20, 2)
    P.hold += 1; ball(-86, -50, 812, 34, '#8E8A86', 1.1); [tube([(-118 + 1 * abs(i), -84, 794 + i * 9), (-86, -92, 788 + i * 9), (-54, -84, 794 + i * 9)], 4, '#6E6A68') for i in range(-1, 6)]; P.hold -= 1; P.i += 1; B(-128, 850, 84, 10, '#3A3F4E', -80, -20, 2)
    sk = [(0, 846), (6, 800), (-2, 772), (20, 742), (74, 728), (138, 742), (196, 772), (206, 800), (196, 812), (120, 806), (72, 812), (92, 826), (184, 826), (188, 842), (100, 852), (40, 850)]; poly(sk, '#F0E3C4', -84, -44, 6); [disc(x, y, r, '#5A4632', -87, -80) for x, y, r in ((62, 768, 15), (112, 776, 11), (178, 780, 6))]; [poly([(x, 806), (x + 10, 806), (x + 5, 823)], '#FFFDF5', -80, -72) for x in range(110, 190, 14)]
    tube([(30, -60, 742), (60, -64, 708), (104, -60, 736)], 7, '#D8302E'); ball(26, -62, 752, 15, '#2B2430'); ball(110, -84, 744, 15, '#2B2430')      # it likes the headphones
    e = books(226, 860, [(24, 104), (30, 122), (18, 92), (34, 112), (26, 98), (30, 126)] if not old else [(24, 104), (30, 122), (18, 92)]); P.quiet(); text('STARS', 226 + 12, 806, 20, '#FFF1D6', -66, 80, math.pi / 2); P.quiet(0)
    if old: B(330, 836, 126, 24, '#D8503E', -66, -10, 2); B(344, 814, 118, 22, '#6B4C86', -66, -10, 2)
    # ---- low shelf under the window: cradle and hourglass stand here
    shelf(620, 1092, 420, -96)
    # ---- wall clock: case only, the pendulum is alive
    B(1086, 300, 150, 470, '#6E4632', -44, 0, 8); B(1102, 470, 118, 284, '#3A2530', -46, -40, 4); poly([(1076, 304), (1161, 252), (1246, 304)], '#8A5A3C', -52, 0, 4); disc(1161, 386, 64, '#2B2430', -52, -40, bevel=2); disc(1161, 386, 55, '#FFF8E6', -56, -48)
    P.hold += 1; [disc(1161 + 44 * math.sin(math.tau * i / 12), 386 - 44 * math.cos(math.tau * i / 12), 3.4, '#2B2430', -58, -54, n=10) for i in range(12)]; P.hold -= 1; P.i += 1
    # ---- telescope, looking out of the window
    if not LAB:
     for x in (1090, 1168, 1250): tube([(1168, -150, 1000), (x, -150 - 40 * (x == 1168), 1668 + 20 * (x == 1168))], 9, '#8A5A3C')
     tube([(1128, -150, 1330), (1212, -150, 1330)], 5, '#6E4632'); ball(1168, -150, 990, 24, '#3A3F4E'); cyl((1260, 1050), (1050, 904), 27, 36, '#F4F1E8', -150); cyl((1072, 920), (1010, 876), 45, 45, '#2F6E8C', -150); cyl((1300, 1078), (1256, 1047), 14, 19, '#2F6E8C', -150); cyl((1226, 1000), (1140, 940), 10, 10, '#D8503E', -190)
    # ---- the bed, side on, head at the left. Frame, mattress and pillow; the duvet and the owner are alive
    w = P.mat(A('#A9683F'), 'wood', sc=1.6); w2 = P.mat(A('#8F5636'), 'wood', sc=1.6)
    F = lambda x, w=0: 550 - x - w                              # head at the right, next to the bedside table
    B(F(-214, 60), 1010, 60, 650, w, -330, 0, 12); B(F(-230, 92), 994, 92, 34, '#8F5636', -340, 0, 8); [B(F(-206, 44), 1080 + i * 90, 44, 60, '#8F5636', -336, -320, 6) for i in range(5)]; B(F(-160, 900), 1420, 900, 130, w2, -330, -20, 6); [B(F(-120 + i * 290, 250), 1446, 250, 78, '#A9683F', -338, -326, 6) for i in range(3)]; B(F(716, 48), 1250, 48, 410, w, -330, 0, 10); B(F(704, 72), 1236, 72, 30, '#8F5636', -340, 0, 8); [ball(F(20 + i * 290), -340, 1484, 9, '#F2C14E') for i in range(3)]
    B(F(-156, 874), 1300, 874, 124, '#F4F1E8', -322, -20, 26); poly([(F(x), y) for x, y in [(-150, 1210), (-120, 1180), (40, 1176), (104, 1206), (112, 1270), (90, 1306), (-130, 1310), (-152, 1280)]][::-1], '#FFFDF5', -316, -90, 26)
    # ---- bedside table
    B(792, 1262, 270, 34, w, -230, -30, 8); B(812, 1296, 230, 360, w2, -210, -40, 4); [B(830, 1318 + i * 164, 194, 140, w, -222, -206, 6) and ball(927, -232, 1388 + i * 164, 14, '#F2C14E') for i in range(2)]; [B(818 + i * 206, 1650, 16, 30, '#6E4632', -206, -60) for i in range(2)]
    # ---- chess: him against the robot
    lathe(1420, -170, [(150, 1262), (156, 1270), (150, 1284), (40, 1292), (22, 1310), (20, 1500), (30, 1600), (96, 1650), (104, 1672)], '#A9683F'); B(1290, 1238, 260, 24, '#6E4632', -290, -50, 3); P.quiet(); [B(1296 + i * 31, 1241, 31, 18, ['#F3E6C8', '#8A5A3C'][i % 2], -292, -288) for i in range(8)]; P.quiet(0)
    pw = [(11, 1238), (13, 1230), (6, 1222), (5, 1206), (9, 1202), (4, 1198), (8, 1190), (5, 1182), (1, 1180)]; king = [(14, 1238), (16, 1228), (8, 1218), (6, 1184), (12, 1178), (8, 1172), (13, 1154), (3, 1150), (3, 1140), (1, 1138)]
    for x, pr, k in ((1316, king, 0), (1346, pw, 0), (1376, pw, 0), (1440, pw, 1), (1500, pw, 1), (1530, king, 1)): lathe(x, -210 - (x % 3) * 20, pr, ['#FFF6E2', '#3A2F38'][k])
    poly([(1462, 1238), (1464, 1226), (1474, 1212), (1460, 1204), (1452, 1192), (1470, 1170), (1482, 1160), (1486, 1172), (1492, 1190), (1488, 1226), (1490, 1238)], '#3A2F38', -230, -212, 3)
    lathe(1240, -150, [(58, 1470), (62, 1480), (56, 1494), (14, 1500), (12, 1600), (52, 1660), (56, 1672)], '#2F6E8C')
    # ---- wall over the chess table: periodic table, rocket plans
    frame(1300, 330, 420, 270, '#3A3F4E', '#FFFDF5'); P.quiet(); P.hold += 1; cs = ['#F2B63C', '#E2745F', '#7FB6D8', '#8CC08A', '#C9A2D8', '#F2D7A0']
    for r_, row in enumerate(['X................X', 'XX..........XXXXXX', 'XX..........XXXXXX', 'XXXXXXXXXXXXXXXXXX', 'XXXXXXXXXXXXXXXXXX', 'XXXXXXXXXXXXXXXXXX']):
        for c_, q in enumerate(row):
            if q == 'X': B(1322 + c_ * 21, 384 + r_ * 24, 18, 21, cs[0 if c_ < 1 else 1 if c_ < 2 else 2 if c_ < 12 else 3 if c_ < 16 else 4 if c_ < 17 else 5], -31, -28)
    P.hold -= 1; P.i += 1; text('EVERYTHING IS MADE OF THIS', 1510, 362, 24, '#3A2F38', -30, 340); text('(except homework)', 1510, 558, 20, '#D8503E', -30, 200); P.quiet(0)
    # ---- guitar and amplifier
    B(1622, 1380, 250, 280, '#2B2430', -200, -20, 14); B(1642, 1436, 210, 204, '#5A4F5C', -206, -196, 6); P.quiet(); [B(1646, 1444 + i * 13, 202, 5, '#463C48', -208, -205) for i in range(15)]; P.quiet(0); B(1642, 1394, 210, 34, '#C9B98C', -206, -196, 4); [ball(1712 + i * 30, -208, 1411, 9, '#2B2430') for i in range(4)]; tube([(1700, -110, 1382), (1747, -110, 1360), (1794, -110, 1382)], 7, '#2B2430'); text('GOES TO 11', 1747, 1612, 24, '#F2C14E', -210, 130)
    gb = [(1790, 1500), (1766, 1440), (1772, 1392), (1800, 1376), (1826, 1396), (1850, 1398), (1876, 1372), (1904, 1382), (1910, 1430), (1896, 1470), (1908, 1530), (1896, 1590), (1850, 1612), (1804, 1596), (1784, 1550)]; poly(gb, '#D8402E', -262, -236, 8); poly([(1826, 1404), (1870, 1404), (1884, 1470), (1886, 1560), (1846, 1580), (1816, 1500)], '#FFF6E2', -266, -260, 2); B(1840, 1040, 22, 420, '#8A5A3C', -274, -256, 3); P.quiet(); [B(1840, 1060 + i * 26, 22, 3, '#E8DCC0', -276, -273) for i in range(14)]; P.quiet(0); poly([(1836, 1044), (1832, 960), (1846, 944), (1872, 962), (1866, 1044)], '#A9683F', -274, -254, 3); [ball(1828, -264, 966 + i * 16, 5, '#D9DEE6') for i in range(5)]; [B(1828, 1450 + i * 50, 50, 14, '#2B2430', -272, -262, 2) for i in range(2)]
    if not old: [tube([(1845 + i * 4, -278, 1000), (1845 + i * 4, -278, 1560)], .9, '#D9DEE6') for i in range(4)]
    else: tube([(1846, -278, 1000), (1846, -278, 1560)], .9, '#D9DEE6'); tube([(1854, -278, 1000), (1870, -290, 1060), (1910, -290, 1040), (1920, -290, 1090)], 1.1, '#D9DEE6')
    tube([(1800, -230, 1600), (1786, -250, 1668)], 6, '#2B2430'); tube([(1890, -230, 1600), (1906, -250, 1668)], 6, '#2B2430')
    # ---- memorabilia shelf: meteorite under glass, rocket, sextant, first-flight sock puppet of science: a brass orrery base
    shelf(1610, 830, 300); lathe(1676, -56, [(44, 830), (46, 818), (40, 816)], '#6E4632'); ball(1676, -56, 796, 22, '#5A5560', .9); P.quiet(); text('METEORITE', 1676, 824, 13, '#F2C14E', -104, 70); P.quiet(0)
    lathe(1780, -56, [(26, 830), (22, 782), (9, 726), (1, 700)], '#E8E4DA'); lathe(1780, -56, [(13, 738), (9, 722), (1, 696)], '#D8503E'); poly([(1750, 830), (1766, 792), (1766, 830)], '#D8503E', -62, -50); poly([(1810, 830), (1794, 792), (1794, 830)], '#D8503E', -62, -50); disc(1780, 778, 8, '#7EC2DE', -84, -76)
    ball(1864, -50, 790, 38, '#4E93B8'); tube([(1864 + 46 * math.cos(t), -50, 790 - 46 * math.sin(t)) for t in [math.pi * (-.4 + i * .09) for i in range(12)]], 4, '#F2C14E'); lathe(1864, -50, [(24, 830), (8, 824), (5, 834)], '#8A5A3C')
    # ---- robotics bench
    B(1950, 400, 540, 420, '#C9A26A', -14, 0, 4); P.quiet(); P.hold += 1; [disc(1972 + i * 33, 424 + j * 33, 3.4, '#8A6A42', -15.5, -13, n=8) for i in range(16) for j in range(12)]; P.hold -= 1; P.i += 1; P.quiet(0)
    tube([(2000, -26, 470), (2000, -26, 600)], 8, '#D8503E'); tube([(2000, -26, 600), (2000, -26, 650)], 5, '#AEB9C6'); tube([(2050, -26, 470), (2050, -26, 640)], 9, '#7E93AC'); disc(2050, 470, 20, '#7E93AC', -30, -18); disc(2050, 466, 10, '#C9A26A', -32, -17); poly([(2090, 470), (2190, 470), (2190, 490), (2110, 520), (2090, 520)], '#AEB9C6', -26, -20); B(2182, 462, 50, 34, '#F2B63C', -32, -18, 6); [disc(2290 + i * 56, 500, r, '#8C93A8', -28, -18, bevel=2) or disc(2290 + i * 56, 500, r * .4, '#C9A26A', -30, -18) for i, r in enumerate((26, 20, 14))]
    frame(2080, 556, 230, 170, '#2F5D86', '#2F6E8C', 8); P.quiet(); [tube([(2100, -31, 580 + i * 30), (2290, -31, 580 + i * 30)], .8, '#8FC7E0') for i in range(5)]; poly([(2140, 700), (2170, 610), (2196, 580), (2222, 610), (2250, 700), (2236, 700), (2214, 640), (2178, 640), (2154, 700)], '#DCEFF8', -33, -30); P.quiet(0); text('ROBOT v47', 2196, 712, 18, '#FFFFFF', -34, 120)
    B(2350, 580, 116, 150, '#FFFDF5', -22, -14); text('DO NOT', 2408, 612, 26, '#D8302E', -24, 96); text('TOUCH', 2408, 644, 26, '#D8302E', -24, 96); text('(me included)', 2408, 690, 17, '#3A2F38', -24, 96)
    B(1920, 1180, 620, 34, w, -220, 0, 6); B(1950, 1214, 560, 110, w2, -196, 0, 4); [B(1970 + i * 180, 1232, 164, 74, '#A9683F', -204, -194, 6) and ball(2052 + i * 180, -212, 1268, 10, '#F2C14E') for i in range(3)]; [B(x, 1324, 34, 344, '#8F5636', -190, -130, 3) for x in (1950, 2476)]
    B(2010, 1500, 420, 150, '#7E93AC', -170, -40, 6); P.quiet(); text('SPARE ARMS', 2130, 1576, 30, '#FFFFFF', -174, 170); text('SPARE LEGS', 2330, 1576, 30, '#FFFFFF', -174, 170); P.quiet(0)
    B(1986, 1144, 110, 36, '#3A3F4E', -170, -60, 8)                                                                                              # robot arm base
    B(2232, 1016, 190, 164, '#D5DCE4', -170, -40, 12); B(2248, 1034, 112, 100, '#12324A', -174, -168, 6); [disc(2392, 1052 + i * 34, 11, ['#D8503E', '#2F6E8C', '#F2B63C'][i], -182, -168, bevel=2) for i in range(3)]; P.quiet(); text('SCIENCE-O-SCOPE', 2310, 1156, 18, '#3A3F4E', -174, 130); P.quiet(0)
    lathe(2478, -110, [(46, 1180), (48, 1164), (34, 1140), (20, 1134)], '#3A2F38')                                                               # plasma globe foot
    # ---- rug: his solar system, and the floor
    P.mesh([(-400, -900, -1910), (2600, -900, -1910), (2600, 0, -1668), (-400, 0, -1668)], [(0, 1, 2, 3)], P.mat(A('#C98A56'), 'wood', sc=.7))
    s = (1910 - 1668) / 900; rg = lambda cx, cy, a, b, m, e, n=60: P.mesh([(cx + a * math.cos(t), -(cy - 1668 + b * math.sin(t)) / s - e, -(cy + b * math.sin(t)) + e * .3 + e) for t in [math.tau * i / n for i in range(n)]], [tuple(range(n))[::-1]], A(m)); P.hold += 1
    for i, (a, m) in enumerate(((520, '#24466A'), (500, '#2F5D86'), (400, '#F6E3B0'), (394, '#2F5D86'), (280, '#F6E3B0'), (274, '#2F5D86'), (150, '#F6E3B0'), (144, '#2F5D86'), (62, '#F2B63C'))): rg(1130, 1800, a, a * .165, m, 1 + i * .5)
    [rg(1130 + a * math.cos(t), 1800 + a * .165 * math.sin(t), r, r * .3, m, 7) for a, t, r, m in ((397, .5, 30, '#D8503E'), (277, 2.6, 24, '#7FD0C4'), (397, 3.6, 34, '#E8B25A'), (147, 5.2, 16, '#E2745F'))]; P.hold -= 1
    return -320, 2540, -1900, 320, 1.15
def home(P): return build(P, 0)
def home10(P): return build(P, 1)
def near(P, old): build(P, old); return 470, 1130, -1660, -700, 2.1                                                   # the corner by the pillow, sharp enough for close-ups
def homenear(P): return near(P, 0)
def homenear10(P): return near(P, 1)
def homelab(P):
    global LAB; LAB = 1; build(P, 0); return 740, 1760, -1890, -320, 1.5                                                  # chess table with the telescope moved aside: a clear wall for demonstrations
