# Virtual camera for the Emirates A380 clip: reads graded 1440x2560 RGB frames on stdin, writes 1080x1920
# frames on stdout. The 4K source has 2x headroom over the 1080x1920 output, so the far approach is pushed in
# (zoom 1.35) and the camera eases out to 1.12 while the A380 is closest (its wingspan fills ~70 % of the frame),
# then back in as it sinks behind the palm trees. The crop follows a smoothed track of the aircraft
# (hand-picked plane centres, 1 s apart) and keeps it a little below the middle, leaving sky above it for titles.
# Usage: reframe.py <start media time s> <fps>  (times below are media times in the raw clip)
import sys, numpy as np, cv2
from scipy.ndimage import gaussian_filter1d

T0, FPS = float(sys.argv[1]), float(sys.argv[2])
IW, IH, OW, OH = 1440, 2560, 1080, 1920

# plane centre (fraction of frame width), raw media time 0..36 s, read off 1 s contact sheets
px = [.55, .52, .52, .50, .50, .54, .54, .54, .52, .54, .55, .54, .54, .54, .56, .59, .57, .56, .52, .54,
      .54, .52, .52, .52, .56, .57, .56, .56, .54, .48, .46, .50, .50, .44, .43, .41, .37, .35, .35, .35]
py = 0.50
# zoom keyframes (raw media time, zoom)
zk = [(0, 1.35), (11.5, 1.35), (16.5, 1.2), (18.5, 1.12), (24.0, 1.12), (27.5, 1.28), (40, 1.3)]

tt = np.arange(0, 40, 1 / FPS)
pxs = gaussian_filter1d(np.interp(tt, np.arange(len(px)), px), 1.4 * FPS)
def smooth_keys(t):
    for (a, za), (b, zb) in zip(zk, zk[1:]):
        if a <= t <= b:
            u = (t - a) / (b - a); u = u * u * (3 - 2 * u)
            return za + (zb - za) * u
    return zk[-1][1]

n = 0
fsz = IW * IH * 3
out = sys.stdout.buffer
while True:
    buf = sys.stdin.buffer.read(fsz)
    if len(buf) < fsz: break
    img = np.frombuffer(buf, np.uint8).reshape(IH, IW, 3)
    t = T0 + n / FPS
    k = min(int(round(t * FPS)), len(tt) - 1)
    z = smooth_keys(t) * (1 + 0.035 * (t - T0) / 33.5)      # + a slow cinematic push-in
    cw, ch = 1 / z, 1 / z                                    # crop size as a fraction of the frame
    cx = np.clip(pxs[k], cw / 2, 1 - cw / 2)
    cy = np.clip(py - 0.05 / z, ch / 2, 1 - ch / 2)           # aircraft sits ~5 % below centre
    s = OW / (IW * cw)                                       # source px -> output px
    M = np.array([[s, 0, OW / 2 - s * cx * IW], [0, s, OH / 2 - s * cy * IH]], np.float32)
    o = cv2.warpAffine(img, M, (OW, OH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    out.write(o.tobytes())
    n += 1
