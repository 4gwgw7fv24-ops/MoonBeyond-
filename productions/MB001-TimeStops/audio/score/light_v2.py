# Light and vision V2, 10 s. One pitch for sunlight, one for the apple's light, both gone at 4.72
M = Mix(10); Z = 4.72; q = lambda bus: (lambda x, t, g=-14, pan=0., rev=.12: M.put(x, t, g, pan, rev, bus)); F, V, I, T, X, U = map(q, ('foley', 'movement', 'impacts', 'transitions', 'science', 'music'))
M.bed(0, 2.4, 200, 1800, -47, .15, .2); M.tone(.05, Z, (60, 64, 67, 74), -29, .5, .006, 'music'); [U(pizz(n, .45), .1 + i * .3, -20, -.1) for i, n in enumerate((48, 55, 60, 55, 52, 59, 64, 59, 53, 60, 65, 60, 55, 62, 67))]
F(pop(420), .06, -22); X(slide(1400, 2100, .8, 9, .01), .12, -29, .3); X(pop(520), 1.0, -18, .2); X(slide(900, 1300, .4, 9, .01), 1.12, -27); X(chime((84, 91), .6), 1.5, -21, -.2); V(blip(500, 820, .1), 1.62, -22)
T(whoosh(.46, 200, 4200), 1.98, -14); I(thud(110), 2.4, -20); X(chime((79, 84, 88), .9), 3.1, -23, .1); [X(pop(f_), t, -19, p_) for f_, t, p_ in ((560, 3.0, .3), (640, 3.34, .2), (740, 3.66, 0))]; X(marimba(91), 3.55, -20, -.3); T(whoosh(.34, 250, 1800), 4.4, -21)
X(tick(), Z, -9, 0, .3); I(slap(), Z, -14); X(powerdown(.9), Z + .02, -19, 0, .3); M.tone(Z + .3, 7.4, (38, 45), -32, .5, .02, 'music'); F(pop(340), 4.98, -19); [X(zap(1.1), 5.1 + i * .42, -33, .3) for i in range(5)]; X(blip(260, 170, .22), 5.92, -19, .3)
# dark: the bed goes with the picture. A torch, two clicks, a shake
I(boom(1.2), 7.42, -19); M.tone(7.5, 10, (29,), -40, .4, .4); [V(blip(1500, 1300, .03), t, -29, p_) for t, p_ in ((7.72, -.4), (7.92, .4), (8.1, .1))]; V(cloth(.12), 7.94, -27)
[F(tick(), t, -12, .2, .25) for t in (8.26, 8.46)]; [F(rattle(.07), 8.72 + i * .08, -20, .2 * (-1) ** i) for i in range(4)]; F(tick(), 9.06, -17, .2); U(clar(43, .2), 9.2, -24); U(clar(37, .5), 9.42, -23)
