"""Finds black strips at the edge of the picture: a camera that sees past the end of a set.

    python engine/qa/edges.py film.mp4 [allow=12.7-13.1,...]

Looks at every third frame. Exits 1 if a strip appears outside the allowed (deliberately dark) times.
"""
import subprocess, sys
import numpy as np

def main(path, *opts):
    allow = [tuple(map(float, r.split('-'))) for o in opts if o.startswith('allow=') for r in o[6:].split(',')]
    w, h = 90, 160
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', f"select='not(mod(n,3))',scale={w}:{h}", '-fps_mode', 'vfr',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).max(3)
    bad = 0
    for name, strip in (('top', a[:, :2]), ('bottom', a[:, -2:]), ('left', a[:, :, :2]), ('right', a[:, :, -2:])):
        dark = (strip < 14).reshape(len(a), -1).mean(1) > .4
        t = [float(i) / 10 for i in np.where(dark)[0]]
        t = [x for x in t if not any(p <= x <= q for p, q in allow)]
        bad += len(t)
        print(f"{'FAIL' if t else 'pass'}  {name}: " + (f'{len(t)} frames, {t[0]} to {t[-1]} s' if t else 'none'))
    return bad > 0

if __name__ == '__main__': sys.exit(main(*sys.argv[1:]))
