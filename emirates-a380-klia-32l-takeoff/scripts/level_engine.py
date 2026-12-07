# Ride the engine level like a mixer fader: spool-up builds, the close pass (9-12 s) is the loudest,
# and the climb-away tail is lifted so the A380 stays audible as it leaves.
import sys, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
y, sr = sf.read(sys.argv[1]); m = y.mean(1)
win = int(0.6 * sr)
rms = np.sqrt(uniform_filter1d(m ** 2, win) + 1e-12); rms_db = 20 * np.log10(rms)
kt = [0, 2, 5, 8, 10.5, 12.5, 14.5, 17, 20, 23, 24.7]
kd = [-24, -21, -18, -15.5, -13.5, -14.5, -16.5, -19, -21, -23, -26]   # target loudness curve (dBFS RMS)
t = np.arange(len(m)) / sr
gain_db = np.interp(t, kt, kd) - rms_db
gain_db = uniform_filter1d(gain_db, int(0.8 * sr))          # slow, inaudible gain riding
gain_db = np.clip(gain_db, -12, 18)
y = y * (10 ** (gain_db / 20))[:, None]
pk = np.max(np.abs(y)); y = y / pk * 0.89 if pk > 0.89 else y
sf.write(sys.argv[2], y.astype(np.float32), sr)
