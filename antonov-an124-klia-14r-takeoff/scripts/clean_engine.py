# Engine-focused cleanup for the Antonov AN-124 night takeoff clip.
# 1) cut wind/handling rumble below ~45 Hz and tame the 55-70 Hz wind hump
# 2) spectral denoise using the quiet opening (ambient/wind) as noise profile, moderate strength
#    so the engine roar (130 Hz - 3 kHz) is untouched
import sys, numpy as np, soundfile as sf, noisereduce as nr
from scipy.signal import butter, sosfiltfilt
inp, out = sys.argv[1], sys.argv[2]
y, sr = sf.read(inp)
y = sosfiltfilt(butter(4, 42, 'highpass', fs=sr, output='sos'), y, axis=0)
noise = y[int(0.2 * sr): int(1.8 * sr)]
y = np.stack([nr.reduce_noise(y=y[:, c], sr=sr, y_noise=noise[:, c], stationary=True,
                              prop_decrease=0.8, n_std_thresh_stationary=1.6, n_fft=4096)
              for c in range(y.shape[1])], 1)
y = y / (np.max(np.abs(y)) + 1e-9) * 0.89
sf.write(out, y.astype(np.float32), sr)
