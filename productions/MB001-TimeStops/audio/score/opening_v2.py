# Opening V2, 15 s. Times are picture times; TF is the slap. Buses: which stem each sound lands on
M = Mix(15); TF = 1.78; WALK = [(36, (76, None)), (43, (None, 79)), (40, (81, 79)), (43, (None, 76)), (45, (74, None)), (40, (76, 72)), (43, (None, 74)), (47, (71, None)), (36, (72, 76)), (43, (None, 79)), (41, (81, None)), (45, (84, 81)), (43, (79, None)), (47, (None, 74)), (36, (72, None)), (43, (76, 79)), (45, (81, None)), (40, (None, 79)), (41, (77, 76)), (43, (74, None)), (36, (72, None)), (43, (None, 76))]
q = lambda bus: (lambda x, t, g=-14, pan=0., rev=.12: M.put(x, t, g, pan, rev, bus)); A, F, V, I, T, X = map(q, ('ambience', 'foley', 'movement', 'impacts', 'transitions', 'science'))
# bedroom: dawn, alarm, buzz, glass walking off the edge; all of it cut dead by the slap
M.bed(0, TF, 120, 900, -46, .05, .008); [A(blip(3300 + 500 * (i % 3), 4300, .07), .2 + i * .31, -33 - i % 3 * 3, .6 - i * .3, .3) for i in range(5)]
for i in range(6): [F(beep()[:int(max(0, TF - .01 - (.02 + i * .32 + j * .075)) * SR)] if .02 + i * .32 + j * .075 < TF - .02 else beep(.001), .02 + i * .32 + j * .075, -28, .1, .05) for j in range(3)]
F(rattle(TF - .02), 0, -34, .1, .05); [F(glass(1700 + 160 * i), .8 + i * .16, -33 + i * 2, .4) for i in range(4)]; V(cloth(.3), 1.3, -22, -.3)
I(slap(), TF, -8, .1, .18); I(boom(1.4), TF, -13, 0, .2); T(whoosh(.62, 250, 6500, False), TF, -17, .2, .3); M.tone(TF + .5, 12.9, (86, 93), -52)
V(blip(420, 640, .08), 2.44, -20, -.3); V(blip(520, 760, .08), 2.84, -21, -.2); V(slide(520, 880, .32, 7, .01), 2.98, -27, -.2)
V(cloth(.36), 3.42, -17, -.2); T(whoosh(.34, 200, 1800), 3.44, -21); V(cloth(.14), 4.1, -23); F(pop(620), 4.52, -17, .1); I(thud(150), 4.53, -20, .1); F(blip(900, 260, .24), 4.6, -25, -.1); T(whoosh(.7, 180, 2600), 4.98, -13, 0, .2)
# street: the only moving thing is him, so his shoes are the rhythm section
M.tune(5.33, .325, WALK, -12.5, slow=(10.72, 12.15)); [V(step(1 + .06 * (i % 2)), 5.4 + .325 * i, -21, -.3 + .06 * i, .1) for i in range(9)]
F(glass(2100), 5.72, -25, .3, .3); V(whoosh(.24, 300, 1500), 5.9, -24); V(cloth(.16), 6.0, -24); F(pop(360), 6.72, -22, .2); V(scuff(), 6.9, -24); F(glass(1500), 7.56, -26, .3, .3); V(whoosh(.2, 300, 1700), 7.6, -25)
F(chime((84, 88, 91), .8), 9.35, -23, .3); V(cloth(.12), 9.3, -26); V(blip(300, 230, .16), 11.5, -25); V(blip(340, 420, .1), 12.0, -25)
# the letters
T(whoosh(.6, 90, 1400), 12.42, -15); I(boom(), 13.0, -4.5, 0, .22); I(slap(), 13.0, -14); [I(thud(150 - 9 * i), 13.0 + (i * 5 % 7) * .012, -19, -.6 + i * .2) for i in range(7)]; [I(bonk(210 + 26 * i), 13.17 + (i * 5 % 7) * .012, -29, -.6 + i * .2) for i in range(7)]
X(powerdown(.8), 13.04, -26); V(cloth(.2), 13.1, -24); V(step(1.4), 13.72, -21); V(blip(420, 520, .07), 14.1, -25, -.3); F(pop(500), 14.0, -21); q('music')(pizz(36, .8), 14.6, -15); M.tone(13.2, 15, (29, 36), -30, .3, .5, 'music')
