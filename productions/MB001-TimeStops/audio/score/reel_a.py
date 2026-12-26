# V3 reel A, 12 s: turntable, high and low camera, cap, hands. No voice.
M = Mix(12); q = lambda bus: (lambda x, t, g=-14, pan=0., rev=.12: M.put(x, t, g, pan, rev, bus)); F, V, I, T, X, U, A = map(q, ("foley", "movement", "impacts", "transitions", "science", "music", "ambience"))
W = [(36, (76, None)), (43, (None, 79)), (40, (81, 79)), (43, (None, 76)), (45, (74, None)), (40, (76, 72)), (43, (None, 74)), (47, (71, None)), (36, (72, 76)), (43, (None, 79)), (41, (81, None)), (45, (84, 81)), (43, (79, None)), (47, (None, 74)), (36, (72, None)), (43, (76, 79))]
M.bed(0, 12, 120, 900, -50, .2, .3); M.tune(0, .3, W * 4, -13, t1=11.8)
T(whoosh(.5, 200, 1500), .3, -24); [F(tick(), .25 + i * .3375, -27) for i in range(9)]; T(whoosh(.22, 300, 3000), 3.02, -19)
V(cloth(.24), 3.14, -21); T(whoosh(.18, 300, 2600), 3.84, -20); V(cloth(.2), 3.7, -23); F(pop(300), 3.95, -20); T(whoosh(.18, 300, 2600), 4.6, -20)
F, V, T, X = [(lambda x, t, g=-14, pan=0., rev=.12, b=b: M.put(x, t + 1.6, g, pan, rev, b)) for b in ("foley", "movement", "transitions", "science")]   # everything after the camera beat
[V(cloth(.2), t, -24) for t in (3.35, 4.0, 4.3)]; V(cloth(.24), 4.75, -21); F(scuff(.12), 5.28, -21); F(pop(300), 5.34, -16); V(slide(420, 700, .3, 0), 5.7, -27); V(cloth(.2), 6.5, -22); F(thud(120), 7.12, -20); F(pop(240), 7.13, -17)
T(whoosh(.2, 300, 3000), 7.24, -19); [V(whoosh(.16, 400, 2600), t, -25, p) for t, p in ((7.42, -.2), (7.98, .2), (8.34, 0), (8.66, .2))]; F(snap(), 8.52, -17); F(pop(520), 8.92, -17); V(slide(900, 500, .34, 0), 9.06, -24); F(slap(), 9.46, -17); F(glass(900), 9.47, -23); V(cloth(.2), 9.75, -23); X(chime((79, 84), .8), 10.0, -24)
