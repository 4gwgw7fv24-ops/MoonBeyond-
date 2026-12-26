"""Pass/fail gate for a finished Short. usage: qa.py video.mp4 [--dur 13.5] [--words words.json --asr MODELDIR --lines lines.json] [--sheet out.jpg]
Measures the file itself: format, exact frame count, full decode, loudness and true peak, unplanned black, frozen picture, and (optional) whether every line is understood by a speech recogniser."""
import sys, json, re, subprocess as sp, argparse, os, tempfile
ap = argparse.ArgumentParser(); ap.add_argument('v'); ap.add_argument('--dur', type=float, default=13.5); ap.add_argument('--asr'); ap.add_argument('--lines'); ap.add_argument('--sheet'); ap.add_argument('--black-from', type=float, default=99); a = ap.parse_args(); R = []
def ck(n, ok, v): R.append(ok); print(f"{'PASS' if ok else 'FAIL'}  {n:<34} {v}")
run = lambda *c: sp.run(c, capture_output=True, text=True)
j = json.loads(run('ffprobe', '-v', 'error', '-count_frames', '-show_streams', '-show_format', '-of', 'json', a.v).stdout); V = next(s for s in j['streams'] if s['codec_type'] == 'video'); A = next((s for s in j['streams'] if s['codec_type'] == 'audio'), None); n = round(a.dur * 30)
ck('1080x1920', (V['width'], V['height']) == (1080, 1920), f"{V['width']}x{V['height']}"); ck('H.264 yuv420p', V['codec_name'] == 'h264' and V['pix_fmt'] in ('yuv420p', 'yuvj420p'), V['codec_name'] + ' ' + V['pix_fmt']); ck('30 fps constant', V['r_frame_rate'] == V['avg_frame_rate'] == '30/1', V['avg_frame_rate'])
ck('frame count', int(V['nb_read_frames']) == n, f"{V['nb_read_frames']} (want {n})"); ck('AAC 48 kHz stereo', bool(A) and A['codec_name'] == 'aac' and A['sample_rate'] == '48000' and A['channels'] == 2, A and f"{A['codec_name']} {A['sample_rate']} {A['channels']}ch"); ck('audio/video length differ < 60 ms', bool(A) and abs(float(A['duration']) - float(V['duration'])) < .06, f"{float(A['duration']) - float(V['duration']):+.3f} s")
e = run('ffmpeg', '-v', 'error', '-xerror', '-i', a.v, '-f', 'null', '-').stderr.strip(); ck('decodes without errors', not e, e[:80] or 'clean')
e = run('ffmpeg', '-hide_banner', '-i', a.v, '-af', 'ebur128=peak=true', '-vf', 'scale=270:-2,blackdetect=d=0.2:pix_th=0.06:pic_th=0.985,freezedetect=n=0.0008:d=0.5', '-f', 'null', '-').stderr
I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]); P = float(re.findall(r'Peak:\s+(-?[\d.]+)', e)[-1]); ck('loudness -16..-13 LUFS', -16 <= I <= -13, I); ck('true peak <= -1 dBTP', P <= -1, P)
b = [(float(x), float(y)) for x, y in re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', e)]; ck('no unplanned black', all(x >= a.black_from - .05 for x, _ in b), b or 'none')
f = [float(x) for x in re.findall(r'freeze_start: ([\d.]+)', e)]; ck('picture never stalls >= 0.5 s', all(x >= a.black_from - .05 for x in f), f or 'none')
if a.asr:
    t = tempfile.mkdtemp(); run('ffmpeg', '-y', '-i', a.v, '-ac', '1', '-ar', '48000', t + '/m.wav'); o = sp.run([sys.executable, os.path.dirname(os.path.abspath(__file__)) + '/../audio/words.py', t + '/m.wav', a.lines, t + '/w.json', a.asr], capture_output=True, text=True).stdout; L = [x for x in o.splitlines() if 'heard' in x]; bad = [x for x in L if not x.rstrip().endswith('ok')]; ck('every line understood over the mix', bool(L) and not bad, f'{len(L) - len(bad)}/{len(L)} ' + ' '.join(bad)[:120])
if a.sheet: run('ffmpeg', '-y', '-i', a.v, '-vf', f"fps=2,scale=216:-2,tile=9x{-(-int(a.dur * 2) // 9)}", '-frames:v', '1', '-q:v', '3', a.sheet)
print(f'{sum(R)}/{len(R)} passed'); sys.exit(not all(R))
