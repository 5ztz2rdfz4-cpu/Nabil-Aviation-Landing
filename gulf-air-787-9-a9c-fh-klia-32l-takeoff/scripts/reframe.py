# Virtual camera for the Gulf Air 787-9 A9C-FH clip: reads SDR RGB frames (IW x IH) on stdin, writes graded
# 1080x1920 frames on stdout. The 4K source has 2x headroom over the output, so the early roll (787 tiny on the
# horizon) is pushed in to ~3.3x, the camera eases out to 1.0x as the 787 fills the frame at rotation / lift-off,
# and pushes back in for the climb-out. The crop follows a smoothed track of the aircraft (hand-picked centres,
# 0.5 s apart). The grade deepens from the lift-off on, where the phone exposed the white 787 on a near-white sky.
# Usage: reframe.py <start media time s> <fps> <IW> <IH>   (times below are media times in the raw clip)
import sys, numpy as np, cv2
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import PchipInterpolator as P
cv2.setNumThreads(1)
T0, FPS, IW, IH = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
OW, OH = 1080, 1920
# aircraft centre every 0.5 s, read off two contact sheets
ax = [352,348,346,340,340,338,336,334,333,331,330,330,325,323,322,321,322,326,322,330,330,322,312,306,305,304,300,296]
ay = [68,70,72,73,69,69,65,64,62,61,61,62,64,63,63,61,62,66,73,70,59,52,49,47,45,45,44,41]
bx = [222,216,218,224,236,240,236,233,256,236,235,221,208,206,216,228,226,223,211,213,207,201,213,217,211,217,221,218]
by = [118,118,118,120,121,119,120,122,117,119,119,124,129,136,142,144,143,139,136,135,136,134,132,135,141,143,140,138]
X = np.r_[np.array(ax) / 644, np.array(bx) / 453.6]
Y = np.r_[(1680 + np.array(ay) / 149.4 * 500), (1250 + np.array(by) / 273 * 1300)] / 3840
tk = np.arange(len(X)) * 0.5
tt = np.arange(0, 28.0, 1 / FPS)
px = gaussian_filter1d(np.interp(tt, tk, X), 0.4 * FPS)
py = gaussian_filter1d(np.interp(tt, tk, Y), 0.4 * FPS)
def curve(k, s=0.35):
    t, v = zip(*k)
    return gaussian_filter1d(P(t, v)(np.clip(tt, t[0], t[-1])), s * FPS)
zoom = curve([(0, 3.2), (3, 3.35), (8, 3.3), (10, 3.0), (12, 2.6), (13.5, 2.25), (15, 1.75), (16.2, 1.3), (17.2, 1.06),
              (18, 1.0), (19.2, 1.0), (20.2, 1.15), (21.2, 1.5), (22.5, 1.8), (24, 1.78), (28, 1.9)])
# where the aircraft sits in the output (fraction of height)
fy = curve([(0, .57), (6, .57), (9, .59), (11, .61), (14, .60), (16, .57), (18, .55), (20, .53), (22.5, .47), (24.7, .45), (28, .45)])
# grade: tone curves for the warm early part and for the bright climb-out, blended over 17-20 s
xs = np.arange(256)
lutA = np.clip(P([0, 40, 110, 190, 235, 255], [0, 28, 94, 181, 233, 250])(xs), 0, 255)
lutB = np.clip(P([0, 40, 110, 180, 222, 255], [0, 24, 82, 146, 200, 252])(xs), 0, 255)
mix = curve([(0, 0), (16.5, 0), (20, 1), (28, 1)])

n = 0
fsz = IW * IH * 3
out = sys.stdout.buffer
while True:
    buf = sys.stdin.buffer.read(fsz)
    if len(buf) < fsz: break
    img = np.frombuffer(buf, np.uint8).reshape(IH, IW, 3)
    k = min(int(round(T0 * FPS)) + n, len(tt) - 1)
    c = 1 / max(zoom[k], 1.0)                                # crop size as a fraction of the frame
    cx = np.clip(px[k], c / 2, 1 - c / 2)
    cy = np.clip(py[k] - (fy[k] - 0.5) * c, c / 2, 1 - c / 2)
    s = OW / (IW * c)                                        # source px -> output px
    M = np.array([[s, 0, OW / 2 - s * cx * IW], [0, s, OH / 2 - s * cy * IH]], np.float32)
    if s < 0.75: img = cv2.GaussianBlur(img, (0, 0), 0.45)   # light anti-alias when the 4K frame is shrunk
    o = cv2.warpAffine(img, M, (OW, OH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    lut = lutA * (1 - mix[k]) + lutB * mix[k]
    lut3 = np.stack([lut * 1.0, lut * 0.995, np.clip(lut * 1.005 + 1, 0, 255)], 1)
    o = cv2.LUT(o, np.clip(lut3 + 0.5, 0, 255).astype(np.uint8)[:, None, :].transpose(1, 0, 2))
    g = cv2.cvtColor(o, cv2.COLOR_RGB2GRAY)[..., None].astype(np.float32)
    o = np.clip(g + (o - g) * 1.10, 0, 255)                  # a touch of saturation
    o = np.clip(o + 0.45 * (o - cv2.GaussianBlur(o, (0, 0), 1.6)), 0, 255).astype(np.uint8)   # gentle sharpen
    out.write(o.tobytes())
    n += 1
