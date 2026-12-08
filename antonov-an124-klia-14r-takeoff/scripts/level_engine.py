# Ride the engine level like a mixer fader (times are media time in the raw clip):
# the spool-up builds, the full-thrust roll + rotation (8-12 s) is loudest, and the climb-away
# rumble is lifted so the four D-18Ts stay audible as the AN-124 disappears into the night.
import sys, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
y, sr = sf.read(sys.argv[1]); m = y.mean(1)
win = int(0.6 * sr)
rms = np.sqrt(uniform_filter1d(m ** 2, win) + 1e-12); rms_db = 20 * np.log10(rms)
kt = [0, 2, 4, 6, 8, 10, 11.5, 13, 15, 17, 19, 21, 22.2]
kd = [-33, -29, -25.5, -20.5, -15.5, -13.5, -13, -14.5, -15.5, -17, -19, -21.5, -24]  # target loudness (dBFS RMS)
t = np.arange(len(m)) / sr
gain_db = np.interp(t, kt, kd) - rms_db
gain_db = uniform_filter1d(gain_db, int(0.8 * sr))
gain_db = np.clip(gain_db, -12, 15)
y = y * (10 ** (gain_db / 20))[:, None]
pk = np.max(np.abs(y)); y = y / pk * 0.89 if pk > 0.89 else y
sf.write(sys.argv[2], y.astype(np.float32), sr)
