# Engine-focused cleanup for the Philippine Airlines 777-300ER RP-C7773 takeoff clip (iPhone, KLIA 32L fence).
# The raw track: steady wind/ambient rumble and hiss while the 777 rolls far away (0-9 s), the two GE90 roar
# building (10-13 s), loudest at rotation / lift-off (13-16 s), fading as it climbs away (17 s on). The GE90 fan
# whine (~1 kHz, dropping to ~0.7 kHz as it passes) is audible all through and is kept.
# 1) repair the handling taps at 1.1 / 2.6 / 3.1 / 4.1 s, high-pass 40 Hz
# 2) low band (<250 Hz): gentle stationary denoise against the pre-roll ambience (0.3-2.2 s) -> wind down, roar kept
# 3) upper band (>250 Hz): stronger stationary denoise with the same profile, so the steady hiss goes
import sys, numpy as np, soundfile as sf, noisereduce as nr
from scipy.signal import butter, sosfiltfilt
inp, out = sys.argv[1], sys.argv[2]
y, sr = sf.read(inp)
# click repair: crossfade in clean ambience from shortly after each handling tap
for c0, c1, off in [(1.03, 1.16, 0.25), (2.50, 2.64, -0.30), (3.02, 3.14, 0.25), (4.05, 4.30, 0.35)]:
    a, b, d, x = int(c0 * sr), int(c1 * sr), int(off * sr), int(0.04 * sr)
    w = np.ones(b - a); w[:x] = np.linspace(0, 1, x); w[-x:] = np.linspace(1, 0, x)
    y[a:b] = y[a:b] * (1 - w[:, None]) + y[a + d:b + d].copy() * w[:, None]
y = sosfiltfilt(butter(4, 40, 'highpass', fs=sr, output='sos'), y, axis=0)
lo = sosfiltfilt(butter(6, 250, 'lowpass', fs=sr, output='sos'), y, axis=0)
hi = y - lo
a, b = int(0.3 * sr), int(2.2 * sr)
lo_d = np.stack([nr.reduce_noise(y=lo[:, c], sr=sr, y_noise=lo[a:b, c], stationary=True,
                                 prop_decrease=0.55, n_std_thresh_stationary=2.0, n_fft=8192)
                 for c in range(y.shape[1])], 1)
hi_d = np.stack([nr.reduce_noise(y=hi[:, c], sr=sr, y_noise=hi[a:b, c], stationary=True,
                                 prop_decrease=0.85, n_std_thresh_stationary=1.5, n_fft=4096)
                 for c in range(y.shape[1])], 1)
y = 0.9 * lo_d + hi_d
y = y / (np.max(np.abs(y)) + 1e-9) * 0.89
sf.write(out, y.astype(np.float32), sr)
