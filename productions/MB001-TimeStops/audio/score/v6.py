# MB001 V6, 60 s. Everything here is synthesised by cartoon.py: original, no samples. Audience 16-40: dry and precise, no slide whistles.
# Scenes that keep an older clock are scored in that clock: on('S3') reads v6/edit.json, the same table the picture is cut from. on(None) = film time.
E_ = json.load(open('productions/MB001-TimeStops/v6/edit.json')) if 'json' in globals() else __import__('json').load(open('productions/MB001-TimeStops/v6/edit.json'))
CK = [None]
def on(name, k=0): CK[0] = None if name is None else [s[2] for s in E_['shots'] if s[1] == name][k]
def ft(s):
    if CK[0] is None: return s
    a = np.array(CK[0]); i = int(np.clip(np.searchsorted(a[:, 1], s, 'right') - 1, 0, len(a) - 2)); (f0, c0), (f1, c1) = a[i], a[i + 1]; return f0 + (s - c0) * (f1 - f0) / (c1 - c0)
M = Mix(60); TF = 1.80; q = lambda bus: (lambda x, t, g=-14, pan=0., rev=.12: M.put(x, ft(t), g, pan, rev, bus)); A, F, V, I, T, X, U = map(q, ('ambience', 'foley', 'movement', 'impacts', 'transitions', 'science', 'music'))
WALK = [(36, (76, None)), (43, (None, 79)), (40, (81, 79)), (43, (None, 76)), (45, (74, None)), (40, (76, 72)), (43, (None, 74)), (47, (71, None)), (36, (72, 76)), (43, (None, 79)), (41, (81, None)), (45, (84, 81)), (43, (79, None))]
def alarm(t0, t1, g=-27):
    i = 0
    while t0 + i * .32 < t1:
        for j in range(3):
            u = t0 + i * .32 + j * .075
            if u < t1 - .02: M.put(beep()[:int(min(.09, t1 - u) * SR)], u, g, .15, .05, 'foley')
        i += 1
    M.put(rattle(t1 - t0), t0, g - 6, .15, .05, 'foley')
def party(d=.55): t = tm(d); fr = 330 * (1 + .35 * np.minimum(t / .12, 1)) * (1 - .1 * np.maximum(0, t - .4) / .15); p = sweep(fr); return ed(nrm(np.tanh(2.6 * np.sin(p) + 1.1 * np.sin(2 * p) + .5 * np.sin(3 * p)) * (1 + .3 * np.sin(TAU * 31 * t))), .015, .06)
def breath(d, up=True): t = tm(d); return nrm(f(noise(len(t)), 600, 3800) * (t / d if up else 1 - t / d) ** .8 * np.minimum(1, (d - t) / .05))
def purr(d, a, b): t = tm(d); return ed(nrm(np.tanh(2 * np.sin(sweep(a * (b / a) ** (t / d)))) + .5 * f(noise(len(t)), 60, 1400)), .15, .1)
def fly(t0, n=5, g=-24, pan=.4): [V(cloth(.09), t0 + i * .105, g - i * 1.6, pan + i * .08, .2) for i in range(n)]
def freeze(d=1.6): t = tm(d); fr = 1400 * np.exp(-t * 3.2) + 46; return ed(nrm(np.sin(sweep(fr)) * np.exp(-t * 1.6) + .35 * f(noise(len(t)), 200, 5200) * np.exp(-t * 5)), .002, .3)       # everything runs down at once
# 0 bedroom: a machine that wakes everything except him. Then nothing makes a sound but him.
alarm(0, TF - .01); M.bed(0, TF, 120, 900, -46, .05, .008); [F(tick(), .12 + i * .515, -27, -.35) for i in range(4)]; [F(glass(1700 + 160 * i), .75 + i * .17, -32 + i * 2, .5) for i in range(5)]; V(cloth(.3), 1.02, -22, -.3); V(cloth(.24), 1.34, -21)
I(slap(), TF, -8, .1, .18); I(boom(1.5), TF, -12, 0, .2); X(freeze(), TF, -15, 0, .35); T(whoosh(.62, 250, 6500, False), TF, -19, .2, .3); M.tone(TF + .5, 4.55, (48, 55, 64), -34, .6, .3, 'music')
on('S1'); V(cloth(.4), 2.6, -20, -.2); V(whoosh(.26, 300, 2200), 4.1, -20, -.2); F(cloth(.3), 4.2, -22, -.4); F(pop(520), 4.62, -23, -.5); V(cloth(.3), 4.68, -19); F(thud(110), 4.84, -22)
# 1 street: he is the only rhythm in town
on(None); T(whoosh(.5, 180, 2600), 4.3, -18); M.bed(4.5, 9.0, 200, 1800, -48, .1, .3); M.tune(4.52, .325, WALK, -13, slow=(7.75, 8.7)); [V(step(1 + .06 * (i % 2)), 4.6 + .35 * i, -23, -.2 + .05 * i) for i in range(6)]
on('S2'); F(glass(1500), 5.75, -27, .3, .3); F(pop(300), 6.95, -27, .4); V(whoosh(.2, 300, 1500), 7.72, -24); F(pop(680), 8.0, -18, -.2); F(scuff(.12), 8.42, -13, -.1); F(pop(260), 8.46, -20); [F(scuff(.07), 8.62 + i * .19, -27, 0, .02) for i in range(4)]
# silence from here to the slam, except the thing falling
T(whoosh(.36, 90, 1400), 10.55, -16); S_ = ft(11.05); on(None)
I(boom(), S_, -4.5, 0, .22); I(slap(), S_, -13); [I(thud(150 - 9 * i), S_ + (i * 5 % 7) * .012, -18, -.6 + i * .2) for i in range(7)]; [I(bonk(210 + 26 * i), S_ + .15 + (i * 5 % 7) * .012, -29, -.6 + i * .2) for i in range(7)]; X(powerdown(.8), S_ + .03, -26)
# 2 poke, photons, dark
on('S3'); M.tone(ft(11.97), ft(14.2), (86, 93), -53); [U(pizz(n, .4), 12.0 + i * .31, -19, -.1) for i, n in enumerate((36, 43, 39, 43, 36, 42, 37))]; [F(tick(), t, -14, .4, .3) for t in (12.45, 12.87)]; [V(whoosh(.13, 400, 2200), t, -27, .3) for t in (13.46, 13.63, 13.8)]
[X(glass(2400 + 170 * (i * 7 % 9)), 14.32 + i * .024, -31, -.7 + (i * 3 % 8) * .2, .3) for i in range(8)]; X(powerdown(1.1), 14.75, -17); M.tone(ft(14.5), ft(15.95), (31, 38), -29, .3, .06, 'science')
F(party(), 16.02, -17, .1, .2); [F(pop(500 + 90 * (i * 5 % 7)), 16.04 + i * .035, -27, -.6 + i * .17) for i in range(8)]; [V(cloth(.16), t, -27, p) for t, p in ((16.72, .3), (17.06, -.3), (17.4, .2))]; F(thud(210), 17.6, -26, .2); [F(tick(), t, -9, .2, .15) for t in (18.2, 18.36)]; X(glass(900), 18.4, -24, .2, .3)
# 3 light
on(None); T(whoosh(.3, 300, 3400), 15.4, -18); LT = [(48, (72, 76)), (55, (79, None)), (52, (76, 79)), (55, (84, None)), (53, (77, 81)), (57, (84, None)), (55, (83, 79)), (59, (74, None)), (48, (76, None)), (55, (79, 84)), (53, (81, None)), (57, (77, 81)), (55, (79, None)), (59, (83, None)), (48, (84, None)), (55, (79, 76)), (53, (77, None)), (57, (81, 84)), (55, (83, None)), (59, (86, None)), (48, (88, None)), (55, (84, None)), (52, (79, None))]; M.tune(15.55, .31, LT, -18, t1=22.45)
V(cloth(.2), 16.05, -23, .2); X(glass(1250), 16.3, -26, .3, .3); T(whoosh(.4, 300, 2400), 16.95, -24, .3); X(chime((88, 91, 96), .6), 17.58, -23, .2)
[X(glass(2600 + 110 * i), 18.66 + i * .09, -35, -.4 + i * .1) for i in range(6)]; I(pop(240), 19.3, -19, .3); [X(glass(3000 - 90 * i), 19.36 + i * .1, -35, .3 - i * .08) for i in range(5)]; T(whoosh(.36, 200, 5000), 20.4, -17); I(pop(200), 20.75, -21); [X(pop(480 + 80 * i), 21.1 + i * .22, -26, .2) for i in range(4)]
T(whoosh(.18, 200, 2600), 22.36, -19); X(freeze(1.2), 22.95, -19, .2, .3); M.tone(22.7, 25.2, (44, 51, 56), -31, .3, .2, 'music'); [U(pizz(n, .5), 23.2 + i * .42, -20) for i, n in enumerate((44, 39, 44, 38, 43))]; F(tick(), 24.0, -26, .3)
# 4 air: the music stops when he does
T(whoosh(.2, 300, 3000), 25.14, -20); [U(clar(n, d), t, -26, .1, .3) for n, t, d in ((67, 25.3, .4), (72, 25.7, .4), (76, 26.1, .8))]; on('S5', 0); F(breath(1.0), 25.75, -19); I(thud(140), 26.8, -15); X(bonk(520), 26.8, -20); X(tick(), 26.8, -16); V(squeak(.16, 300, 420, 50), 28.08, -28)
on(None); T(whoosh(.22, 300, 2800), 28.75, -19); M.tone(28.9, 31.9, (45, 52, 57, 64), -31, .3, .15, 'music'); [U(pizz(n, .5), 28.95 + i * .37, -20) for i, n in enumerate((45, 52, 57, 52, 41, 48, 53, 48))]; X(chime((76, 81), .5), 29.6, -24); X(pop(300), 30.44, -21); X(thud(170), 31.08, -13); X(glass(1100), 31.09, -21, 0, .3); X(chime((81, 85, 88), .6), 31.12, -24)
T(whoosh(.2, 250, 3200), 31.84, -18); [U(pizz(n, .4), 32.0 + i * .26, -20 if i % 2 else -17, -.1) for i, n in enumerate((36, 48, 36, 48, 34, 46, 34, 46, 32, 44, 31))]; on('S5', 1); [F(breath(.8, i % 2 == 0), 28.95 + i * .87, -29, -.6) for i in range(3)]; F(pop(620), 30.4, -21, .5); [V(squeak(.13, 420, 660, 60), 30.62 + i * .698, -25, .5) for i in range(2)]
# 5 the wall
on(None); W0 = 34.9; [U(pizz(n, .4), W0 + .1 + i * (.24 - .009 * i), -17 + i * .45, -.1) for i, n in enumerate((36, 36, 43, 36, 37, 37, 44, 37, 38, 45))]; V(cloth(.14), W0 + .15, -25); [F(bonk(900), W0 + t, -32, -.1) for t in (.2, .33)]; V(scuff(.2), W0 + .7, -16); T(whoosh(.9, 200, 6000), W0 + 1.1, -15); [V(step(1.05 + .05 * i), W0 + .91 + i * .145, -17 + i * .6, -.4 + i * .1) for i in range(8)]
H = W0 + 2.05; I(slap(), H, -5.5, 0, .2); I(boom(1.8), H, -8, 0, .2); I(bonk(300), H + .01, -13, .1); F(glass(2600), H + .05, -30, .3)        # then nothing at all for most of a second
V(squeak(.22, 560, 500, 30), W0 + 2.6, -27, .1, .1); V(squeak(.4, 620, 470, 26), W0 + 3.08, -23, .1, .1); V(squeak(.56, 540, 330, 22), W0 + 3.62, -22, .1, .1); V(squeak(.14, 380, 760, 70), W0 + 4.2, -20); F(pop(330), W0 + 4.32, -14); V(step(), W0 + 4.48, -22); [V(cloth(.12), W0 + t, -22, p) for t, p in ((4.74, -.3), (5.02, .3))]; F(pop(720), W0 + 5.42, -15, .2)   # slip, slip, longer slip, off
V(cloth(.2), W0 + 5.55, -21); F(pop(200), W0 + 5.86, -20)
[U(clar(n, d, .01), t, -26, .15, .3) for n, t, d in ((60, W0 + 6.05, .2), (63, W0 + 6.25, .2), (65, W0 + 6.45, .24))]; W = W0 + 6.72; X(chime((72, 79, 84, 88), .7, .03), W, -18, 0, .3); T(whoosh(.5, 200, 4000, False), W, -17, .3); fly(W + .06); I(thud(70), W + .44, -7); I(slap(), W + .44, -15); F(glass(700), W + .6, -26, .4)
# 6 flight
on('S7deck', 0); T(whoosh(.2, 300, 3000), 41.0, -19); M.bed(ft(41.1), ft(42.36), 50, 260, -33, .05, .02, .05); [F(blip(900 + 300 * (i % 3), 1200, .05), 41.2 + i * .31, -33, .4) for i in range(4)]; [U(pizz(n, .4), 41.2 + i * .3, -19) for i, n in enumerate((38, 39, 40, 41))]; V(cloth(.2), 41.75, -24)
B_ = ft(42.32); on(None); I(pop(150), B_, -10); F(tick(), B_, -11); I(boom(2.2), B_ + .14, -9); T(purr(1.4, 48, 190), B_ + .1, -18, 0, .1); M.bed(B_, 45.0, 40, 1100, -26, .1, .03, .15); T(whoosh(1.3, 120, 5200), B_ + .15, -16); [X(beep(.14, 880 if i % 2 == 0 else 660), B_ + .3 + i * .2, -26, .4) for i in range(5)]; [F(thud(230 + 60 * i), B_ + .58 + i * .07, -20, -.4 + .4 * i) for i in range(3)]
T(whoosh(.16, 400, 5000, False), 44.97, -17); PER = .36; [X(marimba(84 if i % 2 else 79), 45.0 + (i + 1) * PER, -20, .25, .3) for i in range(10)]; [X(bonk(330 if i % 2 else 392), 45.0 + (i + 1) * PER * 10.01, -15, -.25, .3) for i in range(1)]; M.tone(45.0, 48.9, (41, 48, 53, 60), -29, .2, .2, 'music'); [U(pizz(n, .5), 45.0 + i * PER, -20) for i, n in enumerate((41, 48, 53, 48, 39, 46, 51, 46, 41, 48))]; X(chime((77, 81, 84), .7), 47.65, -23)
# the airliner: engine drone, seat belt chime, a very accurate tick
T(whoosh(.18, 250, 2600), 48.85, -20); M.bed(48.95, 51.3, 70, 700, -34, .06, .05, .04); X(chime((76, 72), .9, .28), 49.0, -21, -.2, .3); [F(tick(), 49.2 + i * .5, -20, -.5, .05) for i in range(4)]; F(thud(90), 50.42, -19); F(glass(1500), 50.52, -30, -.5); [U(pizz(n, .5), 49.0 + i * .29, -20) for i, n in enumerate((43, 50, 46, 50, 41, 48, 45, 48))]
T(whoosh(.16, 300, 3000), 51.22, -20); M.bed(51.3, 52.25, 50, 240, -36, .05, .05); on('S7deck', 1); F(breath(.3), 48.1, -21); F(breath(.4, False), 48.42, -16)
on(None); T(whoosh(.24, 200, 4000), 52.12, -17); [F(tick(), 52.3 + 1.05 * (i / 26) ** .8, -21 - (i % 2) * 3, -.4 + .8 * (i % 2)) for i in range(26)]; [U(marimba(n), 52.3 + i * .066, -20, .2, .2) for i, n in enumerate((60, 64, 67, 72, 62, 65, 69, 74, 64, 67, 71, 76, 65, 69, 72, 77))]; I(thud(120), 53.35, -13); X(chime((79, 84), .8), 53.36, -19)
# 7 home, eventually
on('S8'); F(squeak(.5, 300, 240, 18), 51.52, -27, .4); M.bed(54.4, 59.0, 100, 700, -45, .2, .1); [V(step(.8), t, -22) for t in (51.6, 51.95)]; F(squeak(.18, 700, 900, 24), 52.4, -27, .5); [F(squeak(.1, 800, 620, 30), t, -27, .5) for t in (53.76, 53.95, 54.14)]
on(None); [(U(pizz(b, .7), 54.5 + i * .3, -20, -.1), [U(marimba(n - 12, .8), 54.5 + i * .3 + j * .15, -24, .2, .35) for j, n in enumerate(m) if n]) for i, (b, m) in enumerate([(36, (76, None)), (43, (None, 79)), (40, (81, None)), (43, (79, None))])]; U(pizz(36, .8), 56.05, -15)
M.tune(56.72, .3, [(41, (77, 81)), (45, (84, None)), (43, (83, 79)), (47, (86, None)), (36, (84, 88)), (43, (91, None)), (36, (96, None)), (43, (None, None))], -16, t1=58.96); on('S8'); F(cloth(.3), 55.9, -26); F(slap(), 56.55, -16); F(pop(300), 56.56, -20)
on(None); alarm(59.0, 60.0, -26); I(bonk(500), 59.0, -21); V(step(1.3), 59.12, -20); T(whoosh(.3, 200, 4200), 59.12, -17); T(whoosh(.35, 250, 6500, False), 59.4, -15, 0, .3); X(chime((84, 88, 91, 96), .6), 59.41, -23, 0, .3)
