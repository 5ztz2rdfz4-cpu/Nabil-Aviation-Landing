# Engine-protective cleanup: keep the 787 engine band (~90 Hz - 4.5 kHz) intact,
# cut only wind rumble below it and hiss/birds above it, plus a light steady-hiss reduction.
import sys, numpy as np, soundfile as sf, noisereduce as nr
from scipy.signal import butter, sosfiltfilt
inp, out = sys.argv[1], sys.argv[2]
y, sr = sf.read(inp)
hp = butter(3, 85, 'highpass', fs=sr, output='sos')       # wind buffeting / handling rumble
y = sosfiltfilt(hp, y, axis=0)
# split: engine band kept untouched; only the high band (>4.5k: hiss, birds, insects) is denoised hard
lo = butter(6, 4500, 'lowpass', fs=sr, output='sos')
body = sosfiltfilt(lo, y, axis=0)
high = y - body
high_d = np.stack([nr.reduce_noise(y=high[:, c], sr=sr, stationary=False, prop_decrease=0.95, n_fft=2048)
                   for c in range(y.shape[1])], 1)
# very light steady-hiss reduction on the engine band (prop 0.35 -> max ~4 dB, engine stays)
noise = body[: int(1.5 * sr)]
body_d = np.stack([nr.reduce_noise(y=body[:, c], sr=sr, y_noise=noise[:, c], stationary=True,
                                   prop_decrease=0.35, n_std_thresh_stationary=2.0, n_fft=4096)
                   for c in range(y.shape[1])], 1)
y = body_d + 0.25 * high_d
lp = butter(2, 9000, 'lowpass', fs=sr, output='sos')
y = sosfiltfilt(lp, y, axis=0)
y = y / (np.max(np.abs(y)) + 1e-9) * 0.89
sf.write(out, y.astype(np.float32), sr)
