# MB001 V10, the master. The V9 score on the new timing, with the wall re-scored: palms before the face, two hands pushing, the face letting go when it lets go. Original, synthesised by cartoon.py + kit7.py: no samples, no loops. Every time below is read from v10/cues.json, which is exported from the picture.
# The music has a story: play, run out of power, nothing, unease, a joke, a big sky, a cabin, a quiet fact, ten years, home.
import json
C_ = json.load(open('productions/MB001-TimeStops/v10/cues.json')); exec(open('engine/audio/kit7.py').read(), globals())
B, S1_, S1b, S2, S3, S4, S5, SH, S7, S8, S9, SX = (C_[k] for k in ('B', 'S1', 'S1b', 'S2', 'S3', 'S4', 'S5', 'SHIP', 'S7', 'S8', 'S9', 'S10')); TF, DUR = C_['TF'], C_['DUR']
M = Mix(DUR); q = lambda bus: (lambda x, t, g=-14, pan=0., rev=.12: M.put(x, t, g, pan, rev, bus)); A, F, V, I, T, X, U = map(q, ('ambience', 'foley', 'movement', 'impacts', 'transitions', 'science', 'music'))
def alarm(t0, t1, g=-32):
    i = 0
    while t0 + i * .36 < t1:
        for j in range(3):
            u = t0 + i * .36 + j * .08
            if u < t1 - .02: M.put(beep()[:int(min(.09, t1 - u) * SR)], u, g, .3, .06, 'foley')
        i += 1
    M.put(rattle(t1 - t0), t0, g - 8, .3, .05, 'foley')
def freeze(d=1.6): t = tm(d); fr = 900 * np.exp(-t * 3.2) + 44; return ed(nrm(np.sin(sweep(fr)) * np.exp(-t * 1.6) + .3 * f(noise(len(t)), 200, 4200) * np.exp(-t * 5)), .002, .3)
hush = lambda t0, t1, g=-52: M.bed(t0, t1, 60, 420, g, .15, .15)          # a frozen world is quiet, not a fault in the file

# 1. An alarm. A room full of small moving things. Then a hand's width too far away, nothing
alarm(0, TF - .01); M.bed(0, TF, 120, 1100, -45, .03, .006); [F(escape(), .1 + i * .5, -25, -.4) for i in range(2)]; [F(glass(1500 + 190 * i), .3 + i * .26, -33, .45) for i in range(3)]; V(fabric(.5), .05, -23, -.2); V(fabric(.38, 1.2), .52, -21, -.1); F(servo(.5), .3, -36, .6)
I(thud(74), TF, -9, .1, .2); X(freeze(), TF, -15, 0, .4); T(whoosh(.5, 220, 5200, False), TF, -22, .2, .35); hush(TF, S1b['A'])
groove(M, S1_['wB'] + .12, S1b['A'] - .02, .42, [(41, (57, 60, 64)), (38, (57, 60, 65)), (43, (58, 62, 65)), (36, (58, 60, 64))], -19, 'bchs', .5, lead=[(1, 72, 1), (1.5, 74, 1.4), (5, 72, .8), (5.5, 69, 1), (6.5, 67, 1.4), (9, 70, .6), (9.5, 74, 1.4)])
V(fabric(.7), B['sleep'] + .2, -22, -.2); V(fabric(.8, .7), B['sleep'] + .55, -25, .1); F(pop(300), B['dead'] + .6, -22, -.2); V(whoosh(.4, 260, 1500), B['dead'] + .6, -25, -.3); V(fabric(.9), B['late'] + .5, -22, .1)
# the brain: busy, then off
[X(blip(700 + 210 * (i * 5 % 7), 1500, .05), S1b['A'] + .05 + i * .075, -31, -.7 + (i * 3 % 8) * .2, .25) for i in range(11)]; X(powerdown(1.0), S1b['ST'], -19, 0, .25); M.tone(S1b['ST'] + .3, S1b['C'], (33, 40), -34, .2, .3, 'science'); U(ep(48, 1.6, .2), B['brain'] + .3, -21); F(switch(), S1b['X0'] + .1, -17, 0); X(ep(76, 1.2, .3), S1b['X0'] + .55, -22, .1, .35); X(ep(81, 1.6, .3), S1b['X0'] + .68, -23, .2, .35); V(fabric(.35), S1b['X0'] + .3, -25)

# 2. Light. Curiosity with a pulse
t2 = S2['A']; groove(M, t2 + .05, S2['IN'], .48, [(45, (60, 64, 67)), (41, (60, 64, 69)), (48, (59, 64, 67)), (43, (59, 62, 69))], -23, 'bch', .3, comp=(0, 2.5)); groove(M, S2['IN'], S2['FZ'], .48, [(45, (60, 64, 67, 72)), (41, (60, 65, 69, 72)), (50, (60, 65, 69, 74)), (43, (59, 65, 67, 74))], -23, 'bhk', .02, arp=.5)
M.bed(t2, S2['IN'], 90, 700, -47, .2, .2); V(fabric(.4), t2 + .3, -25); F(tick(), t2 + .35, -28, -.2); V(fabric(.5), B['see'] + .3, -25, .2); [X(glass(2300 + 140 * (i * 5 % 9)), S2['TB'] + i * .055, -34 + (i > 8) * -2, -.3 + i * .05, .35) for i in range(14)]
T(whoosh(.55, 180, 3600), S2['IN'] - .3, -21, .1, .25); [X(glass(2700 + 90 * i), S2['IN'] + .2 + i * .09, -36, .5 - i * .08, .3) for i in range(8)]; [X(zap(.6 + .1 * (i % 4)), B['elec'] + i * .13, -31, -.5 + .1 * i, .25) for i in range(9)]; [X(marimba(n, .8), B['pic'] - .35 + i * .13, -23, .1 * i, .3) for i, n in enumerate((69, 72, 76, 81))]
X(freeze(1.5), S2['FZ'], -16, .1, .35); hush(S2['FZ'], S2['DK']); I(boom(1.4), S2['PV'], -14, 0, .25)
# in the dark: a man, a room, and the furniture
hush(S2['DK'], S3['A'], -48); d = S2['DK']; V(fabric(.45), d + .15, -24, -.2); 

# 3. One note
V(fabric(.35), S3['A'] + .3, -26); F(tick(), S3['PL'], -27, .1); hush(S3['A'], S3['W_'], -50)        # he plucks it; the pick clicks against the string; that is all
w0, w1 = S3['W_'], S3['FZ']; T(whoosh(.3, 200, 2600), w0 - .15, -23); n_ = nrm(ks(45, w1 - w0 + 1.2, .45, .2, .9992) + .6 * ks(57, w1 - w0 + 1.2, .5, .3, .999)); n_ = n_[:int((w1 - w0) * SR)]; n_[-150:] *= np.linspace(1, 0, 150); X(body(n_), w0, -15, -.15, .0); [U(ep(n, 1.5, .2), w0 + .55 + i * .55, -26, .2) for i, n in enumerate((69, 64, 72, 69))]; X(thud(60), w1, -15); X(freeze(.5), w1, -27, 0, 0)
# the best solo of his life. From inside a body you hear a body: two heartbeats, sleeves
hush(w1, S3['SO'], -51); SILENT = (S3['SO'] + .12, S3['LG'] + .02)                                          # real silence: every bus but the voice is exactly zero until he lets go of the guitar (M.mute, last line). The taps make no sound either: that is the joke

# 4. Air
a4 = S3['LG'] + .06; F(exhale(1.0), a4 + .35, -20, 0, .06); [U(ep(n, 1.8, .25), a4 + .15 + i * .11, -20, -.2 + .13 * i, .35) for i, n in enumerate((53, 57, 60, 64))]; X(powerdown(.35), B['actually'] - .1, -25); U(bass(36, 1.), B['actually'], -17); V(fabric(.3), B['actually'] + .1, -25)
groove(M, S4['CH'], S4['UN'], .5, [(41, (57, 60, 64, 67)), (43, (59, 62, 65, 69)), (45, (60, 64, 67, 71)), (40, (59, 62, 67, 71))], -26, 'bch', .05, arp=1.)
F(exhale(1.5, True), B['down'] + .2, -22, -.05, .05); V(fabric(1.2, .6), B['down'], -29); F(exhale(1.2), B['flows'] + .55, -25, .05, .05); X(ep(69, 1.4, .2), B['pressure'], -24, .2, .3)
u4 = S4['UN']; I(thud(88), u4, -13); X(powerdown(.5), u4, -24); hush(u4, S5['A'], -49); M.tone(u4 + .1, S5['A'], (38, 45, 50), -33, .5, .2, 'music'); V(fabric(.4), S4['ST'] - .05, -25, .2); F(tick(), S4['ST'] + .62, -20, .1); [F(squeak(.2, 360, 560, 60), S4['ST'] + 1.2, -29, .1, .05) for i in range(1)]

# 5. A plan, and then a wall
s = S5['A']; HIT = S5['HIT']; GO = S5['GO']; V(fabric(.5), s + .1, -24); V(scuff(.2), s + .55, -24, -.2); V(shoe(.9), s + .7, -23, -.2);          # up, then down into the crouch
[U(bass(n, .2), GO - .45 + sum(.27 - .013 * k for k in range(i)), -18 + i * .45) for i, n in enumerate((33, 33, 34, 34, 35, 35, 36, 37, 38, 39)) if GO - .45 + sum(.27 - .013 * k for k in range(i)) < HIT - .08]
M.put(pad((45, 52, 58), HIT - GO, .9, .02, 1200), GO, -29, 0, .2, 'music'); V(scuff(.22), GO + .12, -19, -.3); ST = [t for t in C_['steps'] if t < HIT - .1]; [V(shoe(1.05 + .05 * i), t, -13 - 1.0 * (len(ST) - 1 - i) ** .8, -.35 + i * .08, .1) for i, t in enumerate(ST)]; [V(fabric(.2), t - .08, -25, -.2) for t in ST]; T(whoosh(1.1, 160, 5000), HIT - 1.12, -18)
I(slap(), HIT - .1, -23, -.08, .1); I(slap(), HIT - .065, -21, .08, .1); I(slap(), HIT, -9, 0, .16);          # palm, palm, face
I(boom(1.7), HIT, -11.5, 0, .2); I(thud(110), HIT + .014, -13); F(fabric(.3), HIT + .06, -25)                                 # then nothing at all
CS, C2 = S5['CS'], S5['C2']; SE = C2 - CS; [V(skid(d_, a_, b_), CS + SE * k, g_, .05, .08) for k, d_, a_, b_, g_ in ((.02, .4, 640, 540, -25), (.31, .55, 600, 420, -22), (.67, .8, 520, 300, -21))]; PO = S5['POP']; [I(slap(), C2 + o, -30, p_, .06) for o, p_ in ((.28, -.1), (.36, .1))]; V(fabric(.35), C2 + .2, -27); F(squeak(PO - C2 - .5, 230, 420, 26), C2 + .5, -29, 0, .06); F(pop(260), PO, -14, 0, .1); I(thud(150), PO + .01, -25); V(fabric(.4), PO + .03, -23); V(shoe(.9), PO + .2, -20); V(shoe(.85), PO + .48, -23, .1)          # hands on, a push, the skin holds on, and lets go

V(fabric(.55), C2 + 1.25, -25); F(fabric(.16, 1.4), C2 + 1.78, -28); V(fabric(.6), S5['PL'] - .7, -23, .1); F(pop(420), S5['PL'] + .12, -22, .1); F(fabric(.22, 1.4), S5['ON'] - .06, -18); V(shoe(.8), S5['ON'] + .55, -23); V(fabric(.5), S5['ON'] + .3, -25)
hush(HIT + .3, S5['AIR'], -49); U(bass(40, .5), C2 + 2.1, -21); [U(ep(n, .5, .5), S5['ON'] + .35 + i * .2, -23, .1, .25) for i, n in enumerate((60, 63, 65, 66, 67)) if S5['ON'] + .35 + i * .2 < S5['AIR'] - .1]
R_ = S5['AIR']; T(whoosh(.7, 160, 4200, False), R_ - .1, -23, .3, .35); M.bed(R_, SH['A'] + .06, 140, 2600, -34, .02, .05); [X(ep(n, 1.4, .4), B['fictEnd'] + .06 + i * .03, -21, -.3 + .15 * i, .4) for i, n in enumerate((60, 67, 72, 76))]; V(shoe(1.1), R_ + .5, -17, .15); V(shoe(.8), R_ + .16, -26); V(fabric(.3), R_ + .12, -25); V(whoosh(.4, 150, 900, False), R_ + .56, -22, .2)

# 6. The big sky
a = SH['A']; I(thud(84), a + .1, -9); F(switch(.8), a + .16, -22, -.1); V(fabric(.35), a + .12, -20); M.bed(a, SH['B'] + .05, 45, 260, -31, .1, .1, .06); A(hum(SH['PR'] - a, 58), a, -39); [F(blip(980 + 260 * (i % 3), 1240 + 200 * (i % 2), .05), a + .4 + i * .47, -35, .5 - .2 * (i % 3), .2) for i in range(4)]; M.put(pad((48, 55, 62), SH['PR'] - a + .1, .6, .1, 900), a + .1, -25, 0, .3, 'music')
[U(ep(n, 2., .3), B['futEnd'] + .08 + i * .09, -23, -.2 + .13 * i, .4) for i, n in enumerate((60, 64, 67, 74))]; P = SH['PR'];   # made up behind us, real from here: the key turns major on his question
F(switch(1.3), P, -13); I(boom(2.4), P + .1, -10.5); M.bed(P + .05, SH['B'] + .05, 38, 900, -28, .25, .05, .14); T(whoosh(1.7, 90, 4200), P + .05, -17); [F(thud(210 + 40 * i), P + .45 + i * .11, -24, -.4 + .4 * i) for i in range(3)]; M.put(pad((41, 48, 57, 60, 64), SH['B'] - P + 1.2, 1., .8, 2400), P + .1, -17, 0, .4, 'music'); V(fabric(.4), P - .6, -25)
# 7. The clock. Its tick is the beat, so the slower tick is heard as well as seen
t7 = S7['A']; TK = lambda t, g=-17, k=1., p=0.: (X(escape(k), t, g, p, .3), X(ep(76 if k == 1 else 69, .7, .3), t, g - 4, p, .35)); G_ = S7['GAP']; [TK(t) for t in S7['tickA'] + S7['tickB']]
U_ = lambda t0, t1, ns, g=-24, a_=.7: M.put(pad(ns, t1 - t0 + .5, a_, .5, 1700), t0, g, 0, .4, 'music'); U_(t7 + .3, S7['V1'], (45, 52, 60)); U_(S7['V1'], S7['V2'], (41, 53, 60, 64), -26); U_(S7['V2'], S7['CP'], (50, 57, 65, 69), -26); U_(S7['CP'], S7['TD'], (43, 55, 62, 65), -28); U_(S7['TD'], S7['Z'], (48, 55, 64, 67, 74), -24, .3)
M.bed(t7, S7['V1'], 45, 300, -44, .3, .2); M.bed(S7['V1'], S7['V2'], 45, 240, -35, .1, .1, .06); T(whoosh(.6, 120, 2200, False), S7['V2'] - .15, -21, .2, .3)
[TK(t, -17, .75) for t in S7['tickO']]
[TK(t, -19, 1., -.45) for t in S7['tickE']]; [TK(t, -19, .75, .45) for t in S7['tickS']]                      # two clocks side by side: each tick is the instant the light lands on screen
[U(ep(n, 1.2, .25), S7['V2'] + .2 + i * .46, -31, -.4 + .1 * (i % 9), .4) for i, n in enumerate((69, 74, 77, 74, 81, 77, 74, 69, 67, 74, 77, 74, 79, 77, 74, 71)) if S7['V2'] + .2 + i * .46 < S7['TD'] - .3]; I(boom(1.6), S7['TD'] - .12, -20, 0, .3); [X(ep(n, 1.8, .4), S7['TD'] - .1 + i * .05, -31, -.3 + .15 * i, .45) for i, n in enumerate((60, 67, 72, 76, 83))]
# the doughnut does not know about any of this
x = SH['X']; M.bed(x, SH['X1'], 45, 240, -35, .1, .1, .05); A(hum(SH['X1'] - x, 58), x, -42); groove(M, x + .1, SH['X1'] - .05, .46, [(43, (59, 62, 65)), (36, (58, 62, 64))], -20, 'bch', .12, comp=(1, 3)); V(fabric(.6), SH['BITE'] - 1., -24); F(bite(), SH['BITE'], -13, 0, .08); [F(bite(), SH['BITE'] + .55 + i * .38, -28, 0, .05) for i in range(3)]; V(fabric(.5), SH['BITE'] + .4, -26)
# 8. Clocks on an airliner
a8 = S8['A']; T(whoosh(.7, 140, 2200), a8 - .3, -22, -.2, .3); M.bed(a8, S8['RT'], 80, 800, -37, .3, .2, .1); groove(M, a8, S8['E5'], .44, [(45, (60, 64, 67)), (45, (59, 64, 67)), (41, (60, 64, 69)), (43, (59, 62, 67))], -23.5, 'bchs', .1, comp=(0, 1.5, 3), lead=[(4, 76, 1), (5.5, 74, .7), (6.25, 72, 1), (12, 79, 1), (13.5, 76, 1)]); [F(escape(1 + .06 * (i % 2)), a8 + .3 + i * .44, -29, -.3 + .6 * (i % 2)) for i in range(int((S8['RT'] - a8) / .44) - 1)]
I(thud(130), S8['RT'] + .3, -20); [X(blip(900 + 120 * i, 1000 + 120 * i, .045), S8['Q1'] + i * .1, -30, -.3 + .08 * i) for i in range(4)]; [X(blip(1200 + 120 * i, 1300 + 120 * i, .045), S8['Q2'] + i * .07, -30, .3) for i in range(6)]
e = S8['E5']; M.bed(e, S9['A'] + .02, 60, 620, -29, .06, .05, .04); A(hum(S9['A'] - e, 86), e, -40); X(chime((76, 72), .9, .3), e + .15, -22, -.3, .3); [F(escape(), e + .25 + i * .5, -19, -.35, .06) for i in range(int((S9['A'] - e - .25) / .5))]; [U(bass(n, .4), e + .1 + i * .44, -20) for i, n in enumerate((43, 41, 40, 36, 36)) if i * .44 < 2]; V(fabric(.4), e + .5, -26); V(fabric(.3), S8['LV_'], -27)
# 9. A quiet fact, told quietly
s9 = S9['A']; M.bed(s9, S9['Z'], 90, 600, -47, .2, .2); FL = lambda t, ns, g=-19: [U(felt(n, 3.2), t + i * .02, g - 2 * (i > 0), -.2 + .1 * i, .35) for i, n in enumerate(ns)]; [FL(s9 + .1 + i * 1.25, c, -19) for i, c in enumerate(((41, 60, 64), (43, 59, 62), (45, 60, 67), (43, 62, 65))) if s9 + .1 + i * 1.25 < S9['LB'] - .2]; [U(felt(n, 1.6), s9 + .72 + i * .625, -25, .25, .4) for i, n in enumerate((76, 79, 74, 72, 76, 81, 79)) if s9 + .72 + i * .625 < S9['LB']]
[F(escape(1.05), B['head9'] - .1 + i * .4, -25, .3, .1) for i in range(3)]; [F(escape(.95), B['feet'] - .1 + i * .42, -25, -.2, .1) for i in range(2)]; V(fabric(.4), B['head9'] - .3, -27); V(fabric(.4), B['feet'] - .1, -27)
lb = S9['LB']; A(hum(S9['CN'] - lb, 100, .1, .1), lb, -40); M.bed(lb, S9['CN'], 400, 3000, -45, .1, .1); [X(blip(1500, 1500, .03), lb + .2 + i * .3, -31, -.4 + .8 * (i % 2)) for i in range(8)]; FL(lb + .1, (41, 57, 64, 67), -20); FL(lb + 1.4, (43, 59, 65, 69), -21)
cn = S9['CN']; [U(bass(n, .45), cn + o, -20) for n, o in ((36, .08), (40, .66), (43, 1.0))]; U(ep(67, .9, .4), cn + 1.34, -23, .1, .3); V(fabric(.3), cn + .05, -27); V(fabric(.3), cn + 1.2, -26)     # feet, clock, eyebrow, triumph: four small notes, one a thought
L = S9['LAND']; V(fabric(.75, .8), S9['LIE'] + .06, -20); I(thud(84), L - .1, -19, 0, .1); F(fabric(.3), L, -23); [F(escape(), L + .35 + i * .5, -25, 0, .1) for i in range(int((S9['Z'] - L - .4) / .5))]; U(bass(36, .9), B['even'] + .08, -18); V(fabric(.35), B['even'] - .1, -26)
# 10. One candle here, ten years there
c = SH['C']; M.bed(c, SH['D'], 45, 240, -36, .2, .1, .05); CH = [(41, (57, 60, 64, 69)), (43, (59, 62, 67, 71)), (45, (60, 64, 69, 72)), (40, (59, 64, 67, 71))]; [M.put(pad(n_, 2.0, .5, .6, 1300 + 250 * i), c + .1 + i * 1.6, -23 + i * .6, 0, .4, 'music') for i, n_ in enumerate(((41, 57, 60, 64), (43, 59, 62, 67), (45, 60, 64, 72)))]; [U(felt(n, 2.2), c + .2 + i * .4, -21 + .3 * i, -.3 + .06 * i, .4) for i, n in enumerate((69, 72, 76, 74, 71, 74, 79, 76, 72, 76, 81)) if c + .2 + i * .4 < SH['D'] - .2]; F(exhale(.5), SH['BLOW'] - .02, -19, 0, .05); X(glass(620), SH['BLOW'] + .12, -34, 0, .3)
k = SX['A']; fl = SX['FULL']; HM = SX['HM']; said = B['earth10']; low = lambda t, d: 0 if t > said - .05 else -d       # the narrator has the first two seconds, then the music opens up
T(whoosh(fl - k + .2, 140, 5200), k - .1, -23, 0, .3); [F(escape(1 + .05 * (i % 2)), k + (fl - k) * (i / 30) ** .85, -24 + low(k + (fl - k) * (i / 30) ** .85, 6), -.4 + .8 * (i % 2)) for i in range(30)]; [U(ep(n, .8, .4), k + .02 + i * (fl - k) / 20, -20 + .15 * i + low(k + i * (fl - k) / 20, 5), -.5 + .05 * i, .35) for i, n in enumerate((57, 60, 64, 69, 59, 62, 67, 71, 60, 64, 69, 72, 62, 67, 71, 74, 64, 69, 72, 76))]; M.put(pad((41, 53, 57, 60, 64), said - k + 1., .6, 1., 1400), k, -22, 0, .4, 'music'); M.put(pad((41, 53, 57, 60, 64, 72), HM - said + .9, .5, .9, 3200), said, -12.5, 0, .4, 'music'); [U(bass(n, .5), k + .1 + i * (fl - k) / 8, -16 + .3 * i + low(k + .1 + i * (fl - k) / 8, 5)) for i, n in enumerate((29, 29, 31, 31, 33, 33, 36, 36))]; [F(paper(.12), k + .1 + i * .13, -30, .2) for i in range(10)]; I(thud(100), fl, -12, 0, .3); A(nrm(f(noise(int((fl - k) * SR)), 250, 1400) * np.sin(np.linspace(0, np.pi, int((fl - k) * SR))) ** 2), k, -33, .3, .2)
[X(marimba(n), lp + .02, -29, .3, .15) for lp in SX['TO_'] for n in (84,)]
# home, eventually. The hopeful bit, on a piano that nobody has tuned for ten years
F(squeak(.4, 320, 260, 18), HM - .1, -31, .4); M.bed(HM, SX['LOOP'], 90, 800, -44, .2, .05); [FL(HM + .25 + i * 1.15, ch, -20) for i, ch in enumerate(((41, 57, 64, 69), (43, 59, 62, 71), (36, 55, 64, 72)))]; FL(B['but10'], (41, 60, 65, 69), -19); FL(B['but10'] + 1.6, (43, 59, 65, 74), -19); FL(B['future'] - .1, (36, 55, 64, 72), -17); [U(felt(n, 2.), HM + .8 + o, -22, .2, .45) for n, o in ((76, 0), (79, .55), (83, 1.7), (84, 2.3))]
V(shoe(.7, .6), HM + .35, -24); V(fabric(.6, .6), HM + .55, -25); V(fabric(.35, .6), HM + 1.6, -27); W = SX['WIN']; F(servo(.5), W - .55, -28, .5); F(shoe(1.6), W, -20, .5); X(marimba(84), W + .06, -20, .5, .2); X(marimba(88), W + .15, -20, .5, .2); F(shoe(1.4), W + 2.0, -27, .5); V(fabric(.7, .6), SX['US'] + 1.1, -25); V(fabric(.5, .6), SX['PU'] - .2, -27)
# and round again: the same alarm, louder as we fall into it
PU, LP = SX['PU'], SX['LOOP']; alarm(PU + .12, DUR, -29); T(whoosh(PU and LP - PU + .3, 160, 5600), PU, -19, .1, .3); M.bed(LP, DUR, 120, 1100, -45, .05, .001); F(escape(), LP + .1, -25, -.4); F(escape(), LP + .6, -25, -.4)
# the solo is silent, not quiet: 60 ms down, nothing at all, 40 ms back. Cut after the reverb, in cartoon.py
M.mute = [SILENT]
