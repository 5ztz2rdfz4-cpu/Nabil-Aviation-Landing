# Ride the engine level like a mixer fader (times = media time in the raw clip):
# quiet ambience while the A350 rolls far away, the takeoff roar builds through rotation / lift-off (6-7.6 s),
# the climb-out right over the camera (9.5-12.5 s) is the loudest moment, and the climb-away fades gently
# (15 s on) so the score carries it without the residual wind being pumped up.
import sys, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
y, sr = sf.read(sys.argv[1]); m = y.mean(1)
rms = np.sqrt(uniform_filter1d(m ** 2, int(0.6 * sr)) + 1e-12); rms_db = 20 * np.log10(rms)
kt = [0, 3, 4.5, 6, 7, 8, 9, 10, 11, 12.5, 13.5, 15, 16.5, 18, 19.5, 21.6]
kd = [-32, -31, -28, -24.5, -21, -19, -16.5, -14, -13.5, -14, -16, -18.5, -21.5, -24, -26, -28]  # target dBFS RMS
t = np.arange(len(m)) / sr
gain_db = uniform_filter1d(np.interp(t, kt, kd) - rms_db, int(0.8 * sr))
gain_db = np.clip(gain_db, -12, 12)
y = y * (10 ** (gain_db / 20))[:, None]
pk = np.max(np.abs(y)); y = y / pk * 0.89 if pk > 0.89 else y
sf.write(sys.argv[2], y.astype(np.float32), sr)
