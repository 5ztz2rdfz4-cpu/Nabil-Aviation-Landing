# Ride the engine level like a mixer fader (times = media time in the raw clip):
# distant approach builds, the overhead pass (11-16 s) is loudest, and the 787 stays audible
# as it sinks towards runway 14L behind the palms.
import sys, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
y, sr = sf.read(sys.argv[1]); m = y.mean(1)
rms = np.sqrt(uniform_filter1d(m ** 2, int(0.6 * sr)) + 1e-12); rms_db = 20 * np.log10(rms)
kt = [0, 3, 6, 9, 11, 12.5, 14, 15.5, 17, 19, 21, 23, 25.7]
kd = [-31, -28.5, -25, -21.5, -17.5, -14.5, -13.5, -14.5, -16.5, -18.5, -20, -21.5, -23.5]  # target dBFS RMS
t = np.arange(len(m)) / sr
gain_db = uniform_filter1d(np.interp(t, kt, kd) - rms_db, int(0.8 * sr))
gain_db = np.clip(gain_db, -12, 12)
y = y * (10 ** (gain_db / 20))[:, None]
pk = np.max(np.abs(y)); y = y / pk * 0.89 if pk > 0.89 else y
sf.write(sys.argv[2], y.astype(np.float32), sr)
