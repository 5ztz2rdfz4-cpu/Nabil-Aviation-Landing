# Engine-focused cleanup for the Iraqi Airways 777-200LR takeoff clip (iPhone, roadside by the KLIA fence,
# midday, light wind through the grass). The raw track: wind buffeting + ambient rumble below ~250 Hz, a steady
# air/road hiss across the mids, and the GE90-110B roar at ~150 Hz - 2.5 kHz (fan buzz ~3-5 kHz) building as the
# 777 spools up (11 s), peaking as it rolls past (15-17.5 s), then fading as it climbs away (21 s on).
# 1) high-pass 60 Hz (handling / wind thump)
# 2) low band (<250 Hz): stationary denoise against the same pre-roll ambience -> steady wind/ambient rumble
#    pulled down while the GE90 rumble (far above that floor once the 777 spools up) is kept
# 3) upper band (>250 Hz): stationary denoise with the quietest stretch before the roll (4.0-6.0 s) as noise
#    profile, moderate, so steady hiss goes but the engine roar and fan buzz are untouched
import sys, numpy as np, soundfile as sf, noisereduce as nr
from scipy.signal import butter, sosfiltfilt
inp, out = sys.argv[1], sys.argv[2]
y, sr = sf.read(inp)
y = sosfiltfilt(butter(4, 60, 'highpass', fs=sr, output='sos'), y, axis=0)
lo = sosfiltfilt(butter(6, 250, 'lowpass', fs=sr, output='sos'), y, axis=0)
hi = y - lo
a, b = int(4.0 * sr), int(6.0 * sr)
lo_d = np.stack([nr.reduce_noise(y=lo[:, c], sr=sr, y_noise=lo[a:b, c], stationary=True,
                                 prop_decrease=0.8, n_std_thresh_stationary=1.5, n_fft=8192)
                 for c in range(y.shape[1])], 1)
noise = hi[a:b]
hi_d = np.stack([nr.reduce_noise(y=hi[:, c], sr=sr, y_noise=noise[:, c], stationary=True,
                                 prop_decrease=0.8, n_std_thresh_stationary=1.5, n_fft=4096)
                 for c in range(y.shape[1])], 1)
y = 0.85 * lo_d + hi_d
y = y / (np.max(np.abs(y)) + 1e-9) * 0.89
sf.write(out, y.astype(np.float32), sr)
