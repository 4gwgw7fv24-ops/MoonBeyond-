"""MB001 street: a frozen morning. facade = shop row seen square on; ground = the pavement and road from above (the film re-projects it row by row)."""
def seven(P, x, z, r, y):                                    # every clock in town agrees: one second to seven
    P.disc(x, z, r, '#2B2430', y - 6, y, bevel=2); P.disc(x, z, r * .86, '#FFF8E6', y - 9, y - 5); 
    with P.one():
        for i in range(12): a = math.tau * i / 12; P.disc(x + r * .7 * math.sin(a), z + r * .7 * math.cos(a), r * .05, '#2B2430', y - 11, y - 8, 10)
    for a, L, w, c in ((.583, .46, .1, '#2B2430'), (.9972, .66, .07, '#2B2430'), (.983, .74, .03, '#D8402E')):
        t = a * math.tau; s, k = math.sin(t), math.cos(t); W = r * w; L *= r; P.poly([(x - k * W, z + s * W), (x + k * W, z - s * W), (x + s * L + k * W * .5, z + k * L - s * W * .5), (x + s * L - k * W * .5, z + k * L + s * W * .5)], c, y - 13, y - 9)
def window(P, x, z, w, h, o, frame='#FFF1D6', y=0):
    P.box(x - 9, x + w + 9, z - 9, z + h + 9, frame, y - 9, y + 4, 2); g = P.mat('#6FAFC9', rough=.3); P.box(x, x + w, z, z + h, g, y - 1 + 6, y + 9) if 0 else P.box(x, x + w, z, z + h, g, y - 11, y - 8)
    if o == 'curtain':
        for e in (0, 1): P.poly([(x + 3 if not e else x + w - 3, z + h - 3), (x + w * (.42 if not e else .58), z + h - 3), (x + w * (.2 if not e else .8), z + h * .45), (x + w * (.26 if not e else .74), z + 3), (x + 3 if not e else x + w - 3, z + 3)], '#F3DDC4', y - 13, y - 11)
    if o == 'blind': P.box(x + 2, x + w - 2, z + h * .42, z + h - 2, '#F0E0B8', y - 13, y - 11)
    if o == 'cat': P.poly([(x + w * .3, z + 2), (x + w * .28, z + 34), (x + w * .36, z + 52), (x + w * .35, z + 72), (x + w * .43, z + 62), (x + w * .53, z + 62), (x + w * .6, z + 72), (x + w * .6, z + 52), (x + w * .7, z + 30), (x + w * .74, z + 2)], '#332A33', y - 13, y - 11)
    with P.one(): P.poly([(x + w * .08, z + h * .4), (x + w * .08, z + h * .66), (x + w * .44, z + h * .95), (x + w * .72, z + h * .95)], '#B9E2EE', y - 12.2, y - 11.4) if o not in ('curtain', 'blind') else None
    P.box(x + w / 2 - 3, x + w / 2 + 3, z, z + h, frame, y - 17, y - 8); P.box(x, x + w, z + h * .56, z + h * .56 + 6, frame, y - 16, y - 8); P.box(x - 17, x + w + 17, z - 22, z - 7, frame, y - 28, y, 2)
def flowers(P, x, z, w, y):
    P.box(x, x + w, z, z + 22, '#8B5A3C', y - 26, y, 2)
    for i in range(int(w / 13)): P.ball(x + 7 + i * 13, y - 15 - 4 * (i % 2), z + 26 + 7 * (i * 7 % 3), 11, ['#4F8A4C', '#5E9C55', '#4F8A4C'][i % 3]); 
    for i in range(int(w / 19)): P.ball(x + 10 + i * 19, y - 25, z + 34 + 6 * (i * 5 % 3), 6, ['#F26D5B', '#FFD25E', '#F6F0E6'][i % 3])
def awning(P, x, w, z, a, b, d=92, h=70):
    n = max(6, round(w / 58)); q = w / n
    for i in range(n):
        c = b if i % 2 else a; X = x + i * q; P.mesh([(X, 0, z), (X + q, 0, z), (X + q, -d, z - h), (X, -d, z - h), (X, 0, z - 4), (X + q, 0, z - 4), (X + q, -d, z - h - 4), (X, -d, z - h - 4)], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (3, 7, 6, 2), (0, 4, 7, 3), (1, 2, 6, 5)], c)
        P.poly([(X, z - h), (X + q, z - h), (X + q, z - h - 18)] + [(X + q / 2 + q / 2 * math.cos(t), z - h - 18 - 14 * math.sin(t)) for t in [math.pi * j / 8 for j in range(9)]] + [(X, z - h - 18)], c, -d - 3, -d)
def shop(P, x, w, name, a, sign, goods, door='#7A4A34', aw=True, tc='#FFF0CE'):
    P.box(x + 14, x + w - 14, 0, 372, P.mat('#4A3A3C', 'wood'), -14, 0, 2); P.box(x + 14, x + w - 14, 0, 58, sign, -20, 0, 2); g = P.mat('#A9D6DE', rough=.3); wx0, wx1 = x + 40, x + w * .64
    P.box(wx0, wx1, 70, 282, '#F7D9A0', -16, -12); goods(P, wx0, wx1, 70); 
    with P.one(): P.poly([(wx0 + 12, 170), (wx0 + 12, 230), (wx0 + 60, 276), (wx0 + 120, 276)], '#FFF6DE', -46, -45.6)
    for z in (62, 280): P.box(wx0 - 8, wx1 + 8, z, z + 12, sign, -52, -12, 2)
    for X in (wx0 - 8, (wx0 + wx1) / 2 - 5, wx1 - 4): P.box(X, X + 11, 62, 290, sign, -50, -40, 2)
    dx = x + w * .7; dw = w * .22; P.box(dx - 8, dx + dw + 8, 0, 296, sign, -24, -10, 2); P.box(dx, dx + dw, 8, 286, door, -28, -20, 2); P.box(dx + 14, dx + dw - 14, 118, 268, g, -31, -26, 2); P.box(dx + dw - 20, dx + dw - 11, 84, 128, '#F2C14E', -36, -28, 2); P.box(dx - 14, dx + dw + 14, 0, 9, '#C9BBA6', -60, 0, 2)
    P.box(x + 8, x + w - 8, 372, 458, sign, -26, 0, 3); P.box(x + 2, x + w - 2, 456, 470, '#FFF1D6', -36, 0, 2); P.text(name, x + w / 2, 414, 74, tc, -30, 8, w - 70)
    if aw: awning(P, x + 22, w - 44, 372, a, '#FFF6E4')
    for e in (.16, .84): P.tube([(x + w * e, -20, 486), (x + w * e, -62, 500), (x + w * e, -66, 474)], 4, '#3A2F38'); P.lathe(x + w * e, -66, [(20, 456), (13, 474), (4, 480)], '#3A2F38')
def G_books(P, a, b, z): [P.box(a + 14 + i * 15, a + 26 + i * 15, z + 4, z + 56 + 22 * (i * 7 % 4) / 3, ['#D8503E', '#3F7E8C', '#F2B63C', '#6B4C86', '#4F8A4C'][i % 5], -34, -18) for i in range(int((b - a - 30) / 15))]; [P.box(a + 14 + i * 40, a + 44 + i * 40, z + 104, z + 148, ['#F2B63C', '#D8503E', '#3F7E8C'][i % 3], -26, -18, 1) for i in range(int((b - a - 24) / 40))]; P.box(a, b, z + 92, z + 100, '#8B5A3C', -34, -14)
def G_cups(P, a, b, z): [P.lathe(a + 34 + i * 48, -30, [(12, z + 4), (17, z + 38), (15, z + 38), (4, z + 34)], ['#FFFFFF', '#D8503E'][i % 2]) for i in range(int((b - a - 30) / 48))]; P.text('FRESH', (a + b) / 2, z + 140, 44, '#C94F3D', -20, 3, b - a - 40); P.text('since 6:59', (a + b) / 2, z + 98, 30, '#7A4A34', -20, 3, b - a - 40)
def G_clocks(P, a, b, z):
    w = b - a; [seven(P, a + w * u, z + v, r, -20) for u, v, r in ((.2, 146, 42), (.56, 158, 32), (.84, 138, 38), (.38, 62, 40), (.7, 56, 36))]
    P.box(a + 14, a + 52, z + 4, z + 88, '#8B5A3C', -34, -18, 2); seven(P, a + 33, z + 66, 15, -34)
def G_bread(P, a, b, z):
    for i in range(int((b - a - 20) / 56)): P.ball(a + 36 + i * 56, -32, z + 20, 25, '#D9964A', .7)
    P.box(a, b, z + 82, z + 90, '#8B5A3C', -36, -14); [P.disc(a + 34 + i * 50, z + 112, 20, ['#F3B7C6', '#7A4A34', '#F2D7A0'][i % 3], -32, -24, bevel=4) for i in range(int((b - a - 20) / 50))]
def G_bikes(P, a, b, z): c = (a + b) / 2; [P.disc(c + e * 58, z + 58, 44, '#3A2F38', -26, -20) and P.disc(c + e * 58, z + 58, 36, '#F7D9A0', -28, -22) for e in (-1, 1)]; [P.tube([(c + p[0], -32, z + p[1]), (c + q[0], -32, z + q[1])], 5, '#E0533F') for p, q in (((-58, 58), (-16, 112)), ((-16, 112), (42, 112)), ((42, 112), (0, 58)), ((0, 58), (-58, 58)), ((-16, 112), (0, 58)), ((42, 112), (58, 58)))]
def G_rec(P, a, b, z): [P.disc(a + 44 + i * 62, z + 48 + 86 * (i % 2), 38, '#2B2430', -26, -20) and P.disc(a + 44 + i * 62, z + 48 + 86 * (i % 2), 13, ['#F2B63C', '#D8503E', '#5AA7C4'][i % 3], -28, -24) for i in range(int((b - a - 20) / 62))]
def G_flow(P, a, b, z):
    for i in range(int((b - a - 20) / 52)): X = a + 36 + i * 52; P.lathe(X, -32, [(13, z + 4), (19, z + 40)], '#C96F4A'); P.ball(X, -32, z + 60, 23, '#4F8A4C'); [P.ball(X + dx, -52, z + 62 + dz, 7, ['#F26D5B', '#FFD25E', '#E9A6D0'][i % 3]) for dx, dz in ((-11, 6), (9, 12), (1, -8))]
B = [(-760, 470, 1240, '#D98A63', 'brick', 'TOYS', '#5AA7C4', '#6B4C86', G_books), (-280, 500, 1080, '#F1C98F', 'paint', 'BOOKS', '#3F7E8C', '#2F6470', G_books), (260, 520, 1330, '#C96F54', 'brick', 'COFFEE', '#C94F3D', '#8E352B', G_cups), (820, 540, 1120, '#E8B7A0', 'paint', "MOONEY'S CLOCKS", '#2F5D86', '#24466A', G_clocks), (1400, 540, 1380, '#F3D58C', 'paint', 'BAKERY', '#5A8F63', '#3E6B47', G_bread), (1980, 540, 1150, '#D07C5E', 'brick', 'BIKES', '#D9962F', '#8A5418', G_bikes), (2560, 540, 1300, '#EFC5A0', 'paint', 'RECORDS', '#7A5390', '#583A6B', G_rec), (3140, 540, 1100, '#C9785A', 'brick', 'FLOWERS', '#3F7E8C', '#2F6470', G_flow)]
def facade(P):
    P.sun = (.62, 1., -.86); P.energy = 3.3; P.sky = ('#BFDDFF', .92); r = P.r; opts = ['', 'curtain', 'blind', '', 'curtain', '']
    for bi, (x, w, h, c, kind, n, a, sg, goods) in enumerate(B):
        m = P.mat(c, kind, c2='#8A5A4A' if kind == 'brick' else None); P.box(x, x + w, 0, h, m, 0, 200); shop(P, x, w, n, a, sg, goods)
        nx = 3; ny = int((h - 560) // 235); ww = 92; fr = '#FFF1D6'
        for j in range(ny):
            for i in range(nx):
                X = x + 58 + i * (w - 116 - ww) / (nx - 1); Z = 560 + j * 235; o = 'cat' if (bi, i, j) == (3, 2, 0) else opts[(i * 3 + j * 5 + bi) % 6]; window(P, X, Z, ww, 140, o, fr)
                if bi % 3 == 0: [P.box(X - 46 + e * (ww + 50), X - 6 + e * (ww + 50), Z - 6, Z + 146, sg, -14, 0, 2) for e in (0, 1)]; P.quiet(); [P.box(X - 41 + e * (ww + 50), X - 11 + e * (ww + 50), Z + 6 + q * 22, Z + 13 + q * 22, a, -17, -12) for e in (0, 1) for q in range(6)]; P.quiet(0)
                if bi % 3 == 1: P.poly([(X - 16, Z + 150), (X + ww + 16, Z + 150), (X + ww + 8, Z + 172), (X + ww / 2, Z + 194), (X - 8, Z + 172)], fr, -22, 0, 2)
                if bi % 3 == 2: P.box(X - 12, X + ww + 12, Z + 150, Z + 166, fr, -24, 0, 2)
                if (i + j + bi) % 4 == 0: flowers(P, X - 8, Z - 6, ww + 16, -26)
            if bi in (2, 4, 6) and j == 1:                       # balcony
                Z = 560 + j * 235 - 40; P.box(x + 40, x + w - 40, Z - 14, Z, '#DCC7A6', -92, 0, 3); [P.box(X, X + 6, Z, Z + 92, '#3A2F38', -88, -82) for X in range(int(x + 46), int(x + w - 44), 24)]; P.box(x + 40, x + w - 40, Z + 90, Z + 100, '#3A2F38', -92, -78, 2)
            P.box(x - 3, x + w + 3, 560 + j * 235 - 62, 560 + j * 235 - 50, fr, -14, 0, 2) if kind == 'paint' else None
        P.box(x - 10, x + w + 10, h - 46, h - 26, fr, -30, 0, 3); P.box(x - 18, x + w + 18, h - 26, h + 8, fr, -52, 0, 4); [P.box(X, X + 18, h - 78, h - 46, fr, -26, 0, 2) for X in range(int(x + 14), int(x + w - 20), 52)]
        P.tube([(x + w - 16, -14, 470), (x + w - 16, -14, h - 40)], 8, '#7E6A62'); P.box(x + 60, x + 118, h, h + 74, '#B5654A', 60, 120); P.lathe(x + 76, 90, [(12, h + 74), (12, h + 104)], '#8A5A4A'); P.lathe(x + 102, 90, [(12, h + 74), (12, h + 96)], '#8A5A4A')
    # blade signs and hidden jokes
    P.tube([(1376, -10, 640), (1376, -120, 640)], 5, '#3A2F38'); P.disc(1376, 560, 66, '#2F5D86', -92, -76, bevel=3); seven(P, 1376, 560, 56, -92)
    P.box(2508, 2514, 300, 470, '#3A2F38', -20, -10); P.text('sorry, back in 0:01', 2330, 300 - 70, 22, '#8E352B', -36, 2, 100)
    P.box(0, 6, 700, 706, '#3A2F38')
    return -760, 3680, -4, 1500, 1.0
def ground(P):
    P.top = True; P.sun = (.62, 1., -.86); P.energy = 3.2; P.sky = ('#CFE6FF', .9); r = P.r; s = ['#E3D2B6', '#DAC6A6', '#E9DBC2', '#D6C09E']; P.ink = 3.4
    def flat(x0, x1, y0, y1, z, m): return P.mesh([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(0, 1, 2, 3)], m)
    for j in range(4):
        for i in range(-1, 26): x = -900 + i * 185 + (j % 2) * 92; y = -40 - j * 128; flat(x, x + 185, y - 128, y, 12, s[(i * 5 + j * 3) % 4])
    flat(-900, 3900, -40, 60, 11, '#B79F80'); P.i += 1; flat(-900, 3900, -592, -552, 14, '#C9B796'); flat(-900, 3900, -625, -592, 2, '#8F8171'); flat(-900, 3900, -2600, -625, 0, P.mat('#6E7686', amt=.16, sc=2.))
    with P.one(): [flat(x, x + 190, -1010, -985, .4, '#F1E6CB') for x in range(-880, 3900, 330)]
    with P.one(): [flat(x, x + 78, -1420, -668, .5, '#F1E6CB') for x in range(1620, 2240, 140)]
    def blob(x, y, a, b, z, m, n=30, q=.12): P.mesh([(x + a * math.cos(t) * (1 + q * math.sin(3 * t + x)), y + b * math.sin(t) * (1 + q * math.cos(2 * t + y)), z) for t in [math.tau * i / n for i in range(n)]], [tuple(range(n))], m)
    w = P.mat('#8FC6DC', rough=.15); blob(1330, -770, 300, 70, .8, w); blob(560, -360, 120, 34, 12.8, w); blob(2700, -480, 150, 36, 12.8, w); P.disc
    [blob(x, -720, 46, 46, .7, '#4C5262', 24, 0) for x in (400, 2500)]; [blob(x, -720, 34, 34, .9, '#626A7C', 24, 0) for x in (400, 2500)]
    for i in range(46): blob(r.uniform(-700, 3600), r.uniform(-540, -60), r.uniform(4, 9), r.uniform(3, 6), 12.6, ['#C9803C', '#D9A33C', '#A9552E'][i % 3], 7, .3)
    P.i += 1; [flat(x, x + 60, -640, -628, 2.6, '#4C5262') for x in (980, 3000)]
    return -760, 3680, -1700, 0, .75
