"""The MoonBeyond mixing template: an approved voice that is never touched, and one effects bus that makes room for it.

    python engine/sound/mix.py voice.m4a cues.json OUTDIR [settings.json] [--length=144.3]     writes sfx.wav, mix.wav, report.json and prints the checks. Exits 1 if one fails.

The voice   goes in at unity gain, unprocessed. mix.wav minus sfx.wav is the voice, sample for sample: this is checked every time.
The effects are ducked while somebody speaks, with an extra dip where consonants live (pocket_hz), high-passed, and turned down wherever voice plus effects would pass the ceiling. The voice is never turned down to make room.
Settings    engine/sound/mix.json holds the defaults; an episode may override any of them with a file of its own.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.ndimage import gaussian_filter1d, maximum_filter1d, minimum_filter1d
from scipy.signal import butter, resample_poly, sosfiltfilt
sys.path.insert(0, str(Path(__file__).parent))
from sfx import LIB, SR, band, db, edge, kweight, lead, make

OWN = {'t', 'event', 'sound', 'level', 'why', 'pan', 'seed', 'duck', 'to', 'cut', 'muffle', 'hit', 'wrap'}
L = lambda p: 10 * np.log10(np.maximum(p, 1e-12))
zero = lambda x, lo, hi: sosfiltfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x, axis=0)            # no delay, so the band can be taken out and put back exactly

def read(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout; return np.frombuffer(raw, '<f4').reshape(-1, 2).astype('f8')

def short(x, win=.4, hop=.1):
    p = (kweight(x) ** 2).sum(1); c = np.cumsum(np.r_[0, p]); n, h = int(win * SR), int(hop * SR); i = np.arange(0, len(x) - n, h); return (c[i + n] - c[i]) / n

def loudness(x):
    """Integrated loudness, ITU-R BS.1770-4, gated."""
    p = short(x); q = p[-.691 + L(p) > -70]; g = q[-.691 + L(q) > -.691 + L(q.mean()) - 10] if len(q) else p; return float(-.691 + L(g.mean()))

def peak(x): return float(2 * L(np.array(max(np.abs(resample_poly(x[a:a + SR * 10], 4, 1, axis=0)).max() for a in range(0, len(x), SR * 10)))) / 1)

def speech(v, S):
    """0 to 1: is somebody speaking. Opens a little early, holds through the gaps between words."""
    e = 10 * np.log10(np.convolve(v.mean(1) ** 2, np.ones(1440) / 1440, 'same')[::48] + 1e-12); a = np.clip((e + 46) / 12, 0, 1); a = maximum_filter1d(a, int(S['duck_hold_s'] * 1000)); a = gaussian_filter1d(a, 1000 * (S['duck_attack_s'] + S['duck_release_s']) / 4); return np.interp(np.arange(len(v)), np.arange(len(a)) * 48, a)

def place(C, N):
    """Every cue rendered and put in its place. Two buses: one that makes room for the voice, one that does not (duck=0)."""
    B = {1: np.zeros((N, 2)), 0: np.zeros((N, 2))}
    for i, c in enumerate(C):
        o = {k: v for k, v in c.items() if k not in OWN}; t = c['t']
        if 'to' in c: o['d'] = c['to'] - t
        x = make(c['sound'], c.get('seed', i + 1), **o) * db(c['level'])
        if 'muffle' in c: x = band(band(x, None, c['muffle']), None, c['muffle'])
        if 'pan' in c: a = (c['pan'] + 1) * np.pi / 4; m = x.mean(1); w = min(1, abs(c['pan']) * 1.5); x = x * (1 - w) + w * np.sqrt(2) * np.stack([m * np.cos(a), m * np.sin(a)], 1)
        t0 = int(round((t - lead(c['sound'], o)) * SR))
        if 'cut' in c: n = int(round(c['cut'] * SR)) - t0; x = x[:n].copy(); k = min(len(x), int(.008 * SR)); x[-k:] *= np.linspace(1, 0, k)[:, None] if n <= len(x) + k else 1
        if t0 < 0: x, t0 = x[-t0:], 0
        b = B[int(c.get('duck', 1) != 0)]; k = min(len(x), N - t0); b[t0:t0 + k] += x[:k]
        if c.get('wrap') and k < len(x): r = x[k:k + N]; b[:len(r)] += r
    return B

def main():
    A = [a for a in sys.argv[1:] if not a.startswith('--')]; kv = dict(a[2:].split('=') for a in sys.argv[1:] if a.startswith('--')); out = Path(A[2]); out.mkdir(parents=True, exist_ok=True)
    S = json.loads((Path(__file__).parent / 'mix.json').read_text()); own = json.loads(Path(A[3]).read_text()) if len(A) > 3 else {}; lim = {**S['limits'], **own.pop('limits', {})}; S = {**S, **own}
    v = read(A[0]); N = int(round(float(kv.get('length', len(v) / SR)) * SR)); v = np.pad(v, ((0, max(0, N - len(v))), (0, 0)))[:N] * db(S['voice_gain_db']); J = json.loads(Path(A[1]).read_text()); C = [c for c in J if 'sound' in c]; MUTE = [c['mute'] for c in J if 'mute' in c]
    B = place(C, N); on = speech(v, S)[:, None]; hp = butter(2, S['highpass_hz'], 'high', fs=SR, output='sos')
    x = B[1] - zero(B[1], *S['pocket_hz']) * (1 - db(-S['pocket_db'] * on)); x = x * db(-S['duck_db'] * on) + B[0]; x = sosfiltfilt(hp, x, axis=0) * db(S['sfx_gain_db'])
    gate = np.ones(N)
    for a, b in MUTE: i, j, k = int(a * SR), int(b * SR), int(S['mute_fade_s'] * SR); gate[i:j] = 0; gate[max(0, i - k):i] *= np.linspace(1, 0, min(k, i)); gate[j:j + k] *= np.linspace(0, 1, k)[:max(0, N - j)]
    x *= gate[:, None]
    # room under the ceiling: only the effects give way
    top = db(S['ceiling_dbtp']); worst = 0.
    for _ in range(4):
        u = np.zeros(N)
        for a in range(0, N, SR * 10): p = np.abs(resample_poly((v + x)[a:a + SR * 10], 4, 1, axis=0)).max(1); u[a:a + SR * 10] = p[:len(p) // 4 * 4].reshape(-1, 4).max(1)[:N - a]
        vp = np.abs(v).max(1); over = (u > top) & (u > vp * 1.0005)
        if not over.any(): break
        g = np.where(over, np.clip((top - np.minimum(vp, top)) / np.maximum(u - vp, 1e-6), 0, 1) * .96, 1); w = int(.012 * SR); g = gaussian_filter1d(minimum_filter1d(g, 2 * w + 1), w / 3); worst = min(worst, 2 * L(np.array(g.min() ** 1))); x *= g[:, None]
    q = 2 ** 23; x = np.round(x * q) / q; m = v + x; sf.write(out / 'sfx.wav', x, SR, subtype='PCM_24'); sf.write(out / 'mix.wav', m, SR, subtype='FLOAT'); sf.write(out / 'voice.wav', v, SR, subtype='FLOAT')
    # ---- checks, on the files as written
    m2, x2, bad, rep = sf.read(out / 'mix.wav')[0], sf.read(out / 'sfx.wav')[0], [], {}
    def say(ok, name, text): print(' pass ' if ok else ' FAIL ', name + ':', text); rep[name] = dict(ok=bool(ok), text=text); ok or bad.append(name)
    d = np.abs(m2 - x2 - v).max(); say(d < 2e-7, 'voice untouched', f'mix minus effects differs from the approved voice by {d:.1e} at most (24-bit step is 1.2e-07)')
    for a, b in MUTE: r = np.abs(x2[int(a * SR):int(b * SR)]).max(); say(r == 0, f'silence {a:.2f} to {b:.2f}', f'largest effects sample {r}')
    Iv, Im, Pv, Pm = loudness(v), loudness(m2), peak(v), peak(m2); say(abs(Im - Iv) <= lim['loudness_change_lu'], 'loudness', f'{Im:.1f} LUFS with effects, {Iv:.1f} without'); say(Pm <= max(S['ceiling_dbtp'], Pv) + .1, 'true peak', f'{Pm:.1f} dBTP, voice alone {Pv:.1f}; effects turned down by {-float(worst):.1f} dB at most to stay under')
    sv, sx = (zero(q_, 300, 4000).mean(1) ** 2 for q_ in (v, x2)); n = int(.3 * SR); f = lambda p: np.add.reduceat(p, np.arange(0, N, n)) / n; a, b = f(sv), f(sx); talk = L(a) > L(np.percentile(a, 80)) - 14; r = (L(a) - L(b))[talk]; share = (r >= lim['voice_over_sfx_db']).mean(); low = [f'{i * .3:.1f} s: {q_:.0f}' for i, q_ in sorted(((i, (L(a) - L(b))[i]) for i in np.flatnonzero(talk)), key=lambda z: z[1])[:6]]
    say(share >= lim['voice_over_sfx_share'], 'voice stays in front', f'300 to 4000 Hz, while speaking: {np.median(r):.0f} dB over the effects in the middle, {share * 100:.1f}% of the time at least {lim["voice_over_sfx_db"]} dB. Closest: ' + ', '.join(low))
    seen, near = {}, []
    for c in C:
        k = (c['sound'], tuple(sorted((a_, b_) for a_, b_ in c.items() if a_ not in OWN)), c.get('seed'))
        if c.get('seed') is not None and k in seen and c['t'] - seen[k] < lim['same_sound_gap_s']: near.append(f"{c['sound']} at {c['t']:.1f}")
        seen[k] = c['t']
    say(not near, 'no exact repeats', 'no identical sound twice in a row' if not near else ', '.join(near))
    for s in ('air_pass', 'reveal'): k = sum(c['sound'] == s for c in C); say(k <= lim[s + '_per_film'], f'{s} used sparingly', f'{k}, limit {lim[s + "_per_film"]}')
    late, H = [], [c for c in C if c.get('hit')]
    for c in H:
        one = make(c['sound'], c.get('seed', C.index(c) + 1), **{k: w for k, w in c.items() if k not in OWN}).mean(1); i = int((c['t'] - lead(c['sound'], c)) * SR); seg = x2[max(0, i - 4800):i + 9600].mean(1); one = one[:9600]; k = np.correlate(np.pad(seg, (0, 9600)), one, 'valid') if len(one) == 9600 else np.correlate(np.pad(seg, (0, len(one))), one, 'valid'); o = (int(np.abs(k).argmax()) - min(4800, i)) / SR * 1000; late.append((abs(o), o, c['sound'], c['t']))
    if H: say(max(late)[0] <= lim['sync_ms'], 'sync', f'{len(H)} marked hits found again in the finished stem; furthest from its event {max(late)[1]:.1f} ms ({max(late)[2]} at {max(late)[3]:.2f} s)')
    mono = lambda y: 10 * np.log10(((y.mean(1)) ** 2).sum() / ((y ** 2).sum() / 2) + 1e-12); say(mono(x2) > -3, 'mono', f'effects lose {-mono(x2):.1f} dB when a phone adds left and right')
    ph = zero(x2, 280, 9000); say(True, 'phone speaker', f'effects above 280 Hz: {loudness(ph):.1f} LUFS, whole band {loudness(x2):.1f}')
    # is each effect there at all? In half-octave bands, does it come near the voice, or stand clear of an ordinary room (-56 dBFS), in its first .4 s? Only bands a phone can play
    W_, H_ = 2048, 480; fr = np.fft.rfftfreq(W_, 1 / SR); eb = 200 * 2 ** (np.arange(12) / 2); win = np.hanning(W_)
    def bands(y, i0, n_): k = np.stack([np.abs(np.fft.rfft(np.pad(y[max(0, i):i + W_], (0, W_ - len(y[max(0, i):i + W_]))) * win)) ** 2 for i in range(i0, i0 + n_, H_)]); return np.stack([k[:, (fr >= lo) & (fr < hi)].sum(1) for lo, hi in zip(eb, eb[1:])], 1) / (win.sum() / 2) ** 2
    vm, xm, hid = v.mean(1), x2.mean(1), []
    for c in C:
        if 'to' in c: continue
        i = max(0, int((c['t'] - .01) * SR)); a_, b_ = bands(vm, i, int(.4 * SR)), bands(xm, i, int(.4 * SR)); c['clear'] = round(float((L(b_) - np.maximum(L(a_), -56)).max()), 1)
        if c['clear'] < lim['heard_db']: hid.append(f"{c['sound']} {c['t']:.1f} ({c['clear']:.0f})")
    say(len(hid) <= lim['covered_share'] * len(C), 'effects are heard', f'{len(hid)} of {sum("to" not in c for c in C)} are probably covered by the voice' + (': ' + ', '.join(hid) if hid else ''))
    dens = np.histogram([c['t'] for c in C], np.arange(0, N / SR + 10, 10))[0]; rep['cues'] = len(C); rep['cues in each ten seconds'] = dens.tolist(); print('       cues in each ten seconds:', *dens)
    (out / 'report.json').write_text(json.dumps(rep, indent=1)); print('FAILED: ' + ', '.join(bad) if bad else 'mix ok'); sys.exit(bool(bad))

if __name__ == '__main__': main()
