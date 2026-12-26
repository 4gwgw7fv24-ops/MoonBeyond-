# Invisible wall V2, 9.5 s. Everything speeds up to one dead stop at 2.42
M = Mix(9.5); H = 2.42; q = lambda bus: (lambda x, t, g=-14, pan=0., rev=.12: M.put(x, t, g, pan, rev, bus)); F, V, I, T, X, U = map(q, ('foley', 'movement', 'impacts', 'transitions', 'science', 'music'))
M.tone(0, 9.5, (86, 93), -52); [U(pizz(n, .4), .05 + i * .19, -17 + i * .4, -.1) for i, n in enumerate((36, 36, 43, 36, 37, 37, 44, 37, 38, 38, 45, 46))]
V(cloth(.14), .12, -25); V(cloth(.14), .36, -26); V(scuff(), .55, -23); T(whoosh(.14, 300, 3000), .86, -17); I(thud(120), .92, -16); V(blip(500, 380, .12), 1.02, -25); T(whoosh(.12, 300, 3000), 1.3, -19)
V(scuff(.2), 1.36, -14); F(rattle(.12), 1.46, -27); V(squeak(.1, 900, 760, 60), 1.58, -24); [V(step(1.1 + .04 * i), 1.68 + i * .098, -17 + i * .6, -.4 + i * .1) for i in range(8)]; T(whoosh(.72, 200, 6000), 1.68, -14)
I(slap(), H, -7, 0, .2); I(boom(1.8), H, -9, 0, .2); I(bonk(300), H + .01, -12, .1); F(glass(2600), H + .05, -30, .3); V(cloth(.2), H + .04, -20); [F(chime((88 + i % 2 * 3,), .3), H + .25 + i * .12, -28, .3 - .15 * i) for i in range(5)]; V(squeak(.4, 520, 430, 26), 2.9, -29)
# the diagram: a light bed, things sliding past each other, then nothing sliding at all
T(whoosh(.3, 200, 3200), 3.34, -16); M.tone(3.5, 6.1, (48, 55, 64), -34, .3, .3, 'science'); [X(pop(420 + 90 * (i * 5 % 7)), 3.7 + i * .085, -29, -.6 + (i * 3 % 8) * .17) for i in range(15)]; T(whoosh(.24, 200, 2600), 4.34, -19); X(powerdown(.3), 4.4, -25)
X(bonk(520), 4.84, -14, .1); X(tick(), 4.84, -13); X(pop(700), 4.95, -20); [X(tick(), 5.2 + i * .28, -25) for i in range(3)]; T(whoosh(.2, 200, 2600, False), 5.95, -19)
V(squeak(.14, 420, 760, 70), 6.12, -22); T(whoosh(.36, 160, 1500, False), 6.22, -20); I(thud(80), 6.62, -10, -.2); V(cloth(.2), 6.63, -19); V(cloth(.24), 6.86, -22); V(step(), 7.08, -20)
[(F(glass(2300 + 260 * i), t, -13, .3, .35), I(tick(), t, -16, .3)) for i, t in enumerate((7.66, 7.98))]; V(blip(620, 340, .1), 8.26, -22); V(cloth(.12), 8.44, -24); U(clar(43, .22), 8.6, -23); U(clar(38, .55), 8.86, -22)
