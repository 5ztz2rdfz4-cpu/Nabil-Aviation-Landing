# 1) Ride the engine level like a mixer fader (times = media time in the raw clip): quiet while the 787 is far
#    away, the roar builds (11-15 s), the pass and lift-off (16-20.5 s) are the loudest, the climb-away fades gently.
# 2) Lay it out in EDIT time: the edit starts at raw 2.4 s and the picture freezes for 2.2 s at the camera flash
#    (raw 22.5 s = edit 20.1 s), so the climb-out sound is extended there with a 1 s crossfade; engine.wav then runs
#    0 -> 27.7 s in edit time.
import sys, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d
y, sr = sf.read(sys.argv[1]); m = y.mean(1)
rms = np.sqrt(uniform_filter1d(m ** 2, int(0.6 * sr)) + 1e-12); rms_db = 20 * np.log10(rms)
kt = [0, 5, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22.5, 24, 26, 27.9]
kd = [-30, -29, -27, -25.5, -23.5, -21.5, -19, -16.5, -14, -11.8, -11, -11, -11.2, -11.8, -13.5, -17, -20, -23, -25]
t = np.arange(len(m)) / sr
gain_db = uniform_filter1d(np.interp(t, kt, kd) - rms_db, int(0.8 * sr))
y = y * (10 ** (np.clip(gain_db, -12, 16) / 20))[:, None]
START, END, FREEZE, XA, XB = 2.4, 27.8, 2.2, 23.0, 24.0
y = y[:int(END * sr)]
f, a, b = int(FREEZE * sr), int(XA * sr), int(XB * sr)
u = np.linspace(0, np.pi / 2, b - a)[:, None]
y = np.concatenate([y[:a], y[a:b] * np.cos(u) + y[a - f:b - f] * np.sin(u), y[b - f:]])[int(START * sr):]
# (peaks above full scale are kept in float; prepare_audio.sh limits them)
sf.write(sys.argv[2], y.astype(np.float32), sr, subtype="FLOAT")
