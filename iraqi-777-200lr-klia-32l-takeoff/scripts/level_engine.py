# Ride the engine level like a mixer fader (times = media time in the raw clip):
# quiet ambience while the camera finds the 777, the spool-up builds (11-15 s), the roll-past roar
# (15-17.5 s) is the loudest moment, the rotation / lift-off stays strong, and the climb-out fades gently
# (the 777 is far away by then) so the score carries it without the residual wind being pumped up.
import sys, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
y, sr = sf.read(sys.argv[1]); m = y.mean(1)
rms = np.sqrt(uniform_filter1d(m ** 2, int(0.6 * sr)) + 1e-12); rms_db = 20 * np.log10(rms)
kt = [0, 6, 9, 11, 12.5, 14, 15.5, 16.5, 17.5, 19, 20.5, 22, 23.5, 25, 27, 29, 31.7]
kd = [-34, -33, -31, -27, -22.5, -19, -15.5, -14, -14, -15, -16.5, -19, -23, -26, -27, -28, -29]  # target dBFS RMS
t = np.arange(len(m)) / sr
gain_db = uniform_filter1d(np.interp(t, kt, kd) - rms_db, int(0.8 * sr))
gain_db = np.clip(gain_db, -12, 12)
y = y * (10 ** (gain_db / 20))[:, None]
pk = np.max(np.abs(y)); y = y / pk * 0.89 if pk > 0.89 else y
sf.write(sys.argv[2], y.astype(np.float32), sr)
