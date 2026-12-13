# Ride the engine level like a mixer fader (times = media time in the raw clip):
# quiet ambience while the 747 lines up and rolls far away, the roar builds as it accelerates towards the camera
# (10-14 s), rotation / lift-off right in front of the camera (14-18 s) is the loudest moment, and the climb-away
# fades gently (19 s on) so the score carries the end without the residual wind being pumped up.
import sys, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
y, sr = sf.read(sys.argv[1]); m = y.mean(1)
rms = np.sqrt(uniform_filter1d(m ** 2, int(0.6 * sr)) + 1e-12); rms_db = 20 * np.log10(rms)
kt = [0, 3, 6, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 24, 26, 29]
kd = [-31, -30, -28, -26, -24, -21.5, -19, -16.5, -14, -13.5, -13.5, -13, -13.5, -15, -16.5, -19, -21.5, -23.5, -25]
t = np.arange(len(m)) / sr
gain_db = uniform_filter1d(np.interp(t, kt, kd) - rms_db, int(0.8 * sr))
gain_db = np.clip(gain_db, -12, 10)
y = y * (10 ** (gain_db / 20))[:, None]
pk = np.max(np.abs(y)); y = y / pk * 0.89 if pk > 0.89 else y
sf.write(sys.argv[2], y.astype(np.float32), sr)
