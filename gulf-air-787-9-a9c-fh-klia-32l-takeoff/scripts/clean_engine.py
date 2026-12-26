# Engine-focused cleanup for the Gulf Air 787-9 A9C-FH takeoff clip (iPhone, KLIA 32L fence).
# The raw track: steady ambient rumble and hiss while the 787 rolls far away (0-10 s), the two Trent 1000s build
# (11-15 s), buzz-saw roar as it passes (16-17 s), deep jet roar through lift-off (18-21 s), fading climb-out.
# 1) high-pass 35 Hz
# 2) low band (<250 Hz): gentle stationary denoise against the pre-roll ambience (2.2-5.8 s) -> rumble down, roar kept
# 3) upper band (>250 Hz): stronger stationary denoise with the same profile, so the steady hiss / insects go
import sys, numpy as np, soundfile as sf, noisereduce as nr
from scipy.signal import butter, sosfiltfilt
inp, out = sys.argv[1], sys.argv[2]
y, sr = sf.read(inp)
y = sosfiltfilt(butter(4, 35, 'highpass', fs=sr, output='sos'), y, axis=0)
lo = sosfiltfilt(butter(6, 250, 'lowpass', fs=sr, output='sos'), y, axis=0)
hi = y - lo
a, b = int(2.2 * sr), int(5.8 * sr)
def dn(x, prop, th, n):
    return np.stack([nr.reduce_noise(y=x[:, c], sr=sr, y_noise=x[a:b, c], stationary=True, prop_decrease=prop,
                                     n_std_thresh_stationary=th, n_fft=n) for c in range(x.shape[1])], 1)
y = 0.95 * dn(lo, 0.55, 2.0, 8192) + dn(hi, 0.85, 1.5, 4096)
y = y / (np.max(np.abs(y)) + 1e-9) * 0.89
sf.write(out, y.astype(np.float32), sr)
