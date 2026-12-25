# Virtual camera for the Philippine Airlines 777-300ER clip: reads graded RGB frames (IW x IH) on stdin, writes
# 1080x1920 frames on stdout. The 4K source has 2x headroom over the output, so the early roll (777 tiny on the
# horizon, a spotter's head + phone filling the lower half) is pushed in to ~3x with the crop kept above the phone,
# then the camera eases out to 1.0x as the 777 fills the frame at rotation, and pushes back in for the climb-out.
# The crop follows a smoothed track of the aircraft (hand-picked centres, 0.5 s apart).
# Usage: reframe.py <start media time s> <fps> <IW> <IH>   (times below are media times in the raw clip)
import sys, numpy as np, cv2
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import PchipInterpolator as P

T0, FPS, IW, IH = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
OW, OH = 1080, 1920

# aircraft centre every 0.5 s, read off a gridded contact sheet (tile 284.6 x 242.6 px = full width x y 330..790 of 960)
gx = [160,156,152,149,147,146,146,147,145, 147,145,144,142,145,150,149,146,143, 148,148,141,139,137,155,160,161,162,
      160,157,156,151,155,160,160,150,148, 145,140,134,131,130,128,129,128,127, 128,123,121,123,126,127,126,126]
gy = [130,128,127,127,127,126,120,114,107, 104,104,103,102,101,98,98,98,98, 92,92,90,90,90,88,85,83,82,
      88,88,90,90,90,92,92,92,90, 93,92,92,94,95,92,90,88,88, 90,88,88,92,94,92,92,92]
tk = np.arange(len(gx)) * 0.5
tt = np.arange(0, 26.5, 1 / FPS)
px = gaussian_filter1d(np.interp(tt, tk, np.array(gx) / 284.6), 0.5 * FPS)
py = gaussian_filter1d(np.interp(tt, tk, (330 + np.array(gy) / 242.6 * 460) / 960), 0.5 * FPS)
def curve(k, s=0.35):
    t, v = zip(*k)
    return gaussian_filter1d(P(t, v)(np.clip(tt, t[0], t[-1])), s * FPS)
zoom = curve([(0, 2.9), (4, 3.05), (8, 3.0), (9, 2.75), (10, 2.25), (11, 1.62), (12, 1.25), (13, 1.02), (13.6, 1.0),
              (14.4, 1.0), (15, 1.1), (16, 1.45), (17, 1.8), (18, 1.9), (20, 1.85), (22, 2.0), (26.5, 2.45)])
# where the aircraft sits in the output (fraction of height)
fy = curve([(0, .56), (4, .56), (7, .56), (9, .56), (11, .56), (13, .56), (16, .55), (18, .53), (20, .48), (23, .47), (26.5, .46)])
# top edge of the other spotter's phone: the crop stays above it until it leaves the crop on the right
heads = curve([(0, .752), (3, .735), (4, .692), (5, .680), (6, .670), (7, .658), (7.6, .66), (8.6, .75), (9.5, 1.2), (26.5, 1.2)], 0.25)

n = 0
fsz = IW * IH * 3
out = sys.stdout.buffer
while True:
    buf = sys.stdin.buffer.read(fsz)
    if len(buf) < fsz: break
    img = np.frombuffer(buf, np.uint8).reshape(IH, IW, 3)
    k = min(int(round((T0 + n / FPS) * FPS)), len(tt) - 1)
    c = 1 / max(zoom[k], 1.0)                                # crop size as a fraction of the frame
    cx = np.clip(px[k], c / 2, 1 - c / 2)
    cy = min(py[k] - (fy[k] - 0.5) * c, heads[k] - c / 2)
    cy = np.clip(cy, c / 2, 1 - c / 2)
    s = OW / (IW * c)                                        # source px -> output px
    M = np.array([[s, 0, OW / 2 - s * cx * IW], [0, s, OH / 2 - s * cy * IH]], np.float32)
    o = cv2.warpAffine(img, M, (OW, OH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    out.write(o.tobytes())
    n += 1
