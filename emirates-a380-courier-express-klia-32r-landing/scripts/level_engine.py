# Ride the engine level like a mixer fader (times = media time in the raw clip; the edit uses 3.5 - 37.0 s):
# the far approach builds, the A380 overhead/closest pass (19 - 24 s) is loud, and the roar that reaches the
# camera as it sinks towards the runway (28.5 - 31.5 s, the SOUND ON beat) is the loudest moment.
import sys, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
y, sr = sf.read(sys.argv[1]); m = y.mean(1)
rms = np.sqrt(uniform_filter1d(m ** 2, int(0.6 * sr)) + 1e-12); rms_db = 20 * np.log10(rms)
kt = [0, 3.5, 7, 10, 13, 16, 18.5, 20, 22, 24, 26.5, 28.5, 29.5, 31, 32.5, 34.5, 37, 38.5]
kd = [-32, -31, -28, -25, -23, -21, -18.5, -16.5, -15.5, -16.5, -17.5, -15, -13.5, -13, -15.5, -19, -23, -25]  # target dBFS RMS
t = np.arange(len(m)) / sr
gain_db = uniform_filter1d(np.interp(t, kt, kd) - rms_db, int(0.9 * sr))
gain_db = np.clip(gain_db, -12, 12)
y = y * (10 ** (gain_db / 20))[:, None]
pk = np.max(np.abs(y)); y = y / pk * 0.89 if pk > 0.89 else y
sf.write(sys.argv[2], y.astype(np.float32), sr)
