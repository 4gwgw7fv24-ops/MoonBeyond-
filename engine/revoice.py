"""Put a voice on a finished picture without rendering the picture again: captions, mix, encode. About a minute per film.
usage: revoice.py PICTURE.mp4 STEMS_DIR VOICE_DIR OUT.mp4 --captions stage|remotion      (run from anywhere; needs FFmpeg, Node and engine/audio's Python packages)
PICTURE is a caption-free master. STEMS_DIR holds music.wav and sfx.wav. VOICE_DIR holds vo.wav, lines.json and words.json (from perform.py and words.py).
narration.wav is written into STEMS_DIR, so that folder always holds the three stems of the film as published."""
import argparse, glob, os, shutil, subprocess as sp, sys, tempfile
a = argparse.ArgumentParser(); [a.add_argument(x) for x in ('picture', 'stems', 'voice', 'out')]; a.add_argument('--captions', choices=['stage', 'remotion'], default='stage'); a.add_argument('--dur', default='13.5'); a = a.parse_args()
for k in ('picture', 'stems', 'voice', 'out'): setattr(a, k, os.path.abspath(getattr(a, k)))
E = os.path.dirname(os.path.abspath(__file__)); T = tempfile.mkdtemp(); run = lambda *c, **k: sp.run(c, check=True, **k)
run(sys.executable, E + '/audio/mix.py', a.voice + '/vo.wav', a.voice + '/lines.json', a.stems, T + '/mix.wav')
if a.captions == 'stage':
    run('node', E + '/stage/build.mjs', E + '/stage/overlay.js', T + '/cap.html', a.dur, a.voice + '/words.json', stdout=sp.DEVNULL); run('node', E + '/stage/frames.mjs', T + '/cap.html', T + '/cap', stdout=sp.DEVNULL)
else:
    shutil.copy(a.voice + '/words.json', E + '/remotion/public/words.json')
    run('npx', 'remotion', 'render', 'src/index.ts', 'MB001-C-Captions', T + '/cap', '--sequence', '--image-format=png', '--log=error', *(['--chrome-mode=headless-shell'] if os.environ.get('REMOTION_CHROME') else []), cwd=E + '/remotion')
n = len(glob.glob(T + '/cap/*.png')); assert n == round(float(a.dur) * 30), f'{n} caption frames'
run('ffmpeg', '-v', 'error', '-y', '-i', a.picture, '-framerate', '30', '-pattern_type', 'glob', '-i', T + '/cap/*.png', '-i', T + '/mix.wav', '-filter_complex', '[0:v][1:v]overlay=format=auto,format=yuv420p[v]', '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-r', '30',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-c:a', 'aac', '-b:a', '256k', '-t', a.dur, '-movflags', '+faststart', a.out); shutil.rmtree(T); print('wrote', a.out)
