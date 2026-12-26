# Time dilation, 15 s. Up and out, button, launch, then no engine at all: coasting is quiet. Two clocks: one tick against ten
M = Mix(15); q = lambda bus: (lambda x, t, g=-14, pan=0., rev=.12: M.put(x, t, g, pan, rev, bus)); F, V, I, T, X, U = map(q, ('foley', 'movement', 'impacts', 'transitions', 'science', 'music'))
M.tone(0, 1.6, (86, 93), -50, .1, .5); V(cloth(.14), .26, -24); T(whoosh(1.9, 120, 4200), .45, -13, 0, .3); M.tone(1.2, 4.3, (48, 55, 62, 69), -27, 1.2, .2, 'music'); [T(whoosh(.3, 300, 1800), 1.45 + i * .16, -27, -.5 + i * .3) for i in range(4)]; F(chime((79, 86, 91), 1.3), 2.35, -23, .1, .4)
# cabin: hum, a look, a finger
M.bed(2.95, 4.45, 60, 320, -40, .05, .05); T(thud(130), 2.95, -20); V(blip(420, 560, .08), 3.14, -23); V(blip(560, 400, .08), 3.44, -23); V(cloth(.2), 3.62, -21); V(blip(480, 700, .1), 3.66, -24); I(tick(), 4.2, -8, .1); I(thud(100), 4.2, -13); [F(beep(.1, 880), 4.24 + i * .2, -25, .2) for i in range(6)]
# engine from 4.45, cut dead at 6.2
I(boom(2.0), 4.45, -7, 0, .2); M.bed(4.45, 6.2, 40, 420, -27, .03, .006, .15); M.bed(4.45, 6.2, 500, 3500, -38, .2, .006, .2); T(slide(110, 520, 1.7, 5, .006), 4.48, -26); T(whoosh(.9, 200, 5000), 4.5, -18); [U(pizz(n, .3), 4.5 + i * .14, -18) for i, n in enumerate((36, 43, 48, 43, 38, 45, 50, 45, 40, 47, 52, 47))]; F(rattle(.9), 5.22, -31); X(powerdown(.5), 6.18, -24)
# weightless
M.tone(6.3, 9.5, (60, 67, 71, 76), -30, .7, .3, 'music'); [U(marimba(n, .8), 6.6 + i * .37, -23, .4 * (-1) ** i, .5) for i, n in enumerate((84, 79, 88, 83, 91, 86, 79))]; X(pop(500), 6.45, -20); X(pop(640), 6.95, -19); [F(pop(260 + 60 * i), 6.7 + i * .55, -30, .3) for i in range(4)]; V(slide(420, 620, .5, 6, .02), 7.72, -28); V(cloth(.16), 8.36, -23); V(pop(300), 8.6, -18); V(blip(420, 700, .09), 8.72, -24)
# two clocks. The hands are drawn from the same curve
T(whoosh(.34, 200, 3000), 9.4, -17); F(pop(520), 9.7, -20); TA, TB = 9.85, 13.55; at_ = lambda y: TA + (TB - TA) * y ** (1 / 1.12); M.tone(9.6, 13.6, (53, 60, 65), -31, .4, .05, 'music')
[X(tick(), at_(i / 40), -27 if i % 4 else -19, .3) for i in range(41)]; [X(marimba(72 + (0, 2, 4, 5, 7, 9, 11, 12, 14, 16)[i - 1], .4), at_(i / 10), -20, .25) for i in range(1, 11)]; [X(bonk(300), at_(i / 2), -21, -.3) for i in (1, 2)]; [F(scuff(.12), 10.1 + i * .36, -31, -.3) for i in range(9)]
I(thud(90), 13.56, -13); F(chime((72, 79, 84), 1.4), 13.58, -18, 0, .4); V(blip(600, 330, .12), 13.92, -23); U(clar(43, .22), 14.15, -24); U(clar(38, .5), 14.4, -23)
