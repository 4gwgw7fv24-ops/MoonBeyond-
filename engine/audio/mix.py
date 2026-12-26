"""Lay any narration over the music and effects stems. This is the only audio step to repeat when a voice changes.
usage: mix.py vo.wav lines.json DIR out.wav      DIR holds the stems (any of music, ambience, foley, movement, impacts, transitions, science, or the older sfx) from stems.py or cartoon.py; '-' '-' for no voice; narration.wav at mix level is added there
Ducks music and effects under the voice, masters to about -14.5 LUFS with true peak below -1.2 dB, and reports how far the voice sits above the bed.
"""
import os, sys, json, re, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, sosfiltfilt
SR = 48000; vo_p, lines_p, STEMS, out = sys.argv[1:5]; db = lambda d: 10 ** (d / 20)
f = lambda x, lo, hi, o=2: sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
sfx = sum(sf.read(f'{STEMS}/{k}.wav')[0] for k in ('music', 'ambience', 'foley', 'movement', 'impacts', 'transitions', 'science', 'sfx') if os.path.exists(f'{STEMS}/{k}.wav')); N = len(sfx)
# --- narration + ducking
vo, sr = (np.zeros(N), SR) if vo_p == '-' else sf.read(vo_p); assert sr == SR; vo = vo if vo.ndim == 1 else vo.mean(1); v = np.zeros(N); v[:min(N, len(vo))] = vo[:N]
voiced = np.abs(v).max() > 0; env = sosfiltfilt(butter(1, 5, 'low', fs=SR, output='sos'), np.abs(v)); g = np.ones(N) if not voiced else 1 - .52 * np.clip(env / (np.percentile(env[env > env.max() * .1], 50) + 1e-9), 0, 1)
if voiced: v = v / np.sqrt((v[np.abs(v) > .02] ** 2).mean()) * db(-17.5)
sf.write(STEMS + '/narration.wav', v, SR, subtype='PCM_24'); m = sfx * g[:, None] + v[:, None]
sp = lambda x: f(x, 300, 4000, 3)
for l in (json.load(open(lines_p))['lines'] if voiced else []):
    a, b = int(l['t'] * SR), int(l['end'] * SR); q_ = 10 * np.log10((sp(v)[a:b] ** 2).mean() / (sp(sfx.mean(1) * g)[a:b] ** 2).mean()); print(f"  voice over bed (300-4000 Hz) {q_:5.1f} dB {'ok ' if q_ > 9 else 'LOW'} {l['text']}")
m[-int(.06 * SR):] *= np.linspace(1, 0, int(.06 * SR))[:, None]
sf.write(out + '.raw.wav', m / max(1, np.abs(m).max()), SR, subtype='FLOAT')
a = 'loudnorm=I=-14.5:TP=-1.8:LRA=11'; e = subprocess.run(['ffmpeg', '-hide_banner', '-i', out + '.raw.wav', '-af', a + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; q = json.loads(re.search(r'\{[^{}]+\}\s*$', e[:e.rindex('}') + 1]).group())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out + '.raw.wav', '-af', f"{a}:measured_I={q['input_i']}:measured_TP={q['input_tp']}:measured_LRA={q['input_lra']}:measured_thresh={q['input_thresh']}:offset={q['target_offset']}:linear=true,alimiter=limit=0.82:level=0", '-ar', str(SR), '-c:a', 'pcm_s24le', out], check=True)
os.remove(out + '.raw.wav')
e = subprocess.run(['ffmpeg', '-hide_banner', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr[-700:]; print(out, 'I', re.findall(r'I:\s+(-?[\d.]+)', e)[-1], 'LUFS  TP', re.findall(r'Peak:\s+(-?[\d.]+)', e)[-1], 'dBTP')
