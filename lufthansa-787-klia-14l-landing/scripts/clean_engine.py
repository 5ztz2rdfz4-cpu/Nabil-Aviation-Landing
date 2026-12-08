# Engine-focused cleanup for the Lufthansa 787-9 landing clip (iPhone, roadside, windy).
# The raw track is dominated by wind buffeting + highway rumble below ~250 Hz; the 787's
# fan whine / roar sits at ~350 Hz - 2.5 kHz and peaks as the aircraft passes (11-17 s).
# 1) high-pass 80 Hz (handling / wind thump)
# 2) low band (<260 Hz): non-stationary denoise, strong -> wind gusts + traffic rumble pulled down
# 3) engine band (>260 Hz): stationary denoise with the quiet opening as noise profile, moderate,
#    so steady road hiss goes but the engine whine is untouched
import sys, numpy as np, soundfile as sf, noisereduce as nr
from scipy.signal import butter, sosfiltfilt
inp, out = sys.argv[1], sys.argv[2]
y, sr = sf.read(inp)
y = sosfiltfilt(butter(4, 80, 'highpass', fs=sr, output='sos'), y, axis=0)
lo = sosfiltfilt(butter(6, 260, 'lowpass', fs=sr, output='sos'), y, axis=0)
hi = y - lo
lo_d = np.stack([nr.reduce_noise(y=lo[:, c], sr=sr, stationary=False, prop_decrease=0.85,
                                 time_mask_smooth_ms=120, freq_mask_smooth_hz=60, n_fft=8192)
                 for c in range(y.shape[1])], 1)
noise = hi[int(0.2 * sr): int(2.2 * sr)]
hi_d = np.stack([nr.reduce_noise(y=hi[:, c], sr=sr, y_noise=noise[:, c], stationary=True,
                                 prop_decrease=0.7, n_std_thresh_stationary=1.5, n_fft=4096)
                 for c in range(y.shape[1])], 1)
y = 0.45 * lo_d + hi_d
y = y / (np.max(np.abs(y)) + 1e-9) * 0.89
sf.write(out, y.astype(np.float32), sr)
