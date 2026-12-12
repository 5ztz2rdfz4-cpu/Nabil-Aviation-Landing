# Ride the engine level like a mixer fader (times = media time in the raw clip):
# the distant approach builds, the flare and touchdown (12-17.5 s) are loud, the rollout settles,
# and the reverse-thrust roar (22.5-25.5 s) is the loudest moment of the clip.
import sys, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
y, sr = sf.read(sys.argv[1]); m = y.mean(1)
rms = np.sqrt(uniform_filter1d(m ** 2, int(0.6 * sr)) + 1e-12); rms_db = 20 * np.log10(rms)
kt = [0, 3, 6, 9, 11, 12.5, 14, 16, 17.5, 19, 21, 22.5, 23.5, 24.5, 25.5, 28]
kd = [-31, -29.5, -27, -24, -21, -17.5, -16, -15.5, -15, -17.5, -19, -17, -14, -13, -15, -19]  # target dBFS RMS
t = np.arange(len(m)) / sr
gain_db = uniform_filter1d(np.interp(t, kt, kd) - rms_db, int(0.8 * sr))
gain_db = np.clip(gain_db, -12, 12)
y = y * (10 ** (gain_db / 20))[:, None]
pk = np.max(np.abs(y)); y = y / pk * 0.89 if pk > 0.89 else y
sf.write(sys.argv[2], y.astype(np.float32), sr)
