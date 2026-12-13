# Virtual camera for the Cargolux 747-8F clip: reads graded RGB frames (IW x IH) on stdin, writes 1080x1920
# frames on stdout. The 4K source has 2x headroom over the output, so the far line-up / early roll (747 tiny on the
# horizon, other spotters' heads filling the lower half of the phone frame) is pushed in to ~2.6x with the crop
# kept above the heads, then the camera eases out as the 747 races towards the camera and fills the whole frame at
# rotation / lift-off (1.0x), and pushes back in a little as it climbs away.
# The crop follows a smoothed track of the aircraft (hand-picked centres, 1 s apart) and holds it a little below
# the middle, leaving sky above it for the titles.
# Usage: reframe.py <start media time s> <fps> <IW> <IH>   (times below are media times in the raw clip)
import sys, numpy as np, cv2
from scipy.ndimage import gaussian_filter1d

T0, FPS, IW, IH = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
OW, OH = 1080, 1920

# aircraft centre (fraction of frame), raw media time 0..29 s, read off 1 s contact sheets
px = [.51, .49, .51, .52, .52, .50, .50, .48, .48, .47, .47, .48, .49, .50, .50, .51, .52, .50, .51, .50,
      .49, .50, .51, .50, .45, .44, .46, .46, .47, .47]
pyk = [(0, .525), (10, .527), (12, .548), (17, .545), (18.5, .53), (20, .52), (23.5, .52), (24.5, .505), (30, .505)]
# where the aircraft sits in the output (fraction of height)
fk = [(0, .545), (11, .545), (14, .55), (19, .52), (30, .5)]
# zoom keyframes (raw media time, zoom)
zk = [(0, 2.6), (9.5, 2.72), (11.5, 2.45), (12.5, 2.05), (13.5, 1.62), (14.5, 1.3), (15.5, 1.08), (16.3, 1.0),
      (18.6, 1.0), (19.6, 1.06), (21.5, 1.3), (24.0, 1.38), (30, 1.55)]
HEADS_UNTIL, HEADS_TOP = 11.8, 0.695   # keep the crop above the spotters' heads until they leave the frame

tt = np.arange(0, 30, 1 / FPS)
pxs = gaussian_filter1d(np.interp(tt, np.arange(len(px)), px), 1.2 * FPS)
def keys(k, t):
    for (a, za), (b, zb) in zip(k, k[1:]):
        if a <= t <= b:
            u = (t - a) / (b - a); u = u * u * (3 - 2 * u)
            return za + (zb - za) * u
    return k[-1][1]

n = 0
fsz = IW * IH * 3
out = sys.stdout.buffer
while True:
    buf = sys.stdin.buffer.read(fsz)
    if len(buf) < fsz: break
    img = np.frombuffer(buf, np.uint8).reshape(IH, IW, 3)
    t = T0 + n / FPS
    k = min(int(round(t * FPS)), len(tt) - 1)
    z = keys(zk, t)
    c = 1 / z                                                # crop size as a fraction of the frame
    cx = np.clip(pxs[k], c / 2, 1 - c / 2)
    cy = keys(pyk, t) - (keys(fk, t) - 0.5) * c
    if t < HEADS_UNTIL:
        cy = min(cy, HEADS_TOP - c / 2)
    cy = np.clip(cy, c / 2, 1 - c / 2)
    s = OW / (IW * c)                                        # source px -> output px
    M = np.array([[s, 0, OW / 2 - s * cx * IW], [0, s, OH / 2 - s * cy * IH]], np.float32)
    o = cv2.warpAffine(img, M, (OW, OH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    out.write(o.tobytes())
    n += 1
