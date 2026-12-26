"""Finds the blue window glass in a finished street plate and saves it as a mask, so a moving sky can be reflected in it.  usage: glass.py PLATEDIR IN OUT"""
import sys, json, numpy as np, cv2
D, a, b = sys.argv[1:4]; im = cv2.imread(f'{D}/{a}.webp', -1); J = json.load(open(f'{D}/plates.json')); h = cv2.cvtColor(im[..., :3], cv2.COLOR_BGR2HSV).astype(int)
m = ((h[..., 0] > 92) & (h[..., 0] < 112) & (h[..., 1] > 60) & (h[..., 1] < 165) & (h[..., 2] > 150) & (im[..., 3] > 200)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7))); m = cv2.resize(m * 255, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
cv2.imwrite(f'{D}/{b}.webp', np.dstack([m * 0 + 255] * 3 + [m]), [cv2.IMWRITE_WEBP_QUALITY, 60]); J[b] = {**J[a], 'k': J[a]['k'] / 2}; json.dump(J, open(f'{D}/plates.json', 'w'), indent=0); print(b, m.shape, 'glass %.1f%%' % (m.mean() / 2.55))
