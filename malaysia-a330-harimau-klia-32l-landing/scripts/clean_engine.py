# Engine-focused cleanup for the Malaysia Airlines A330-300 landing clip (iPhone, roadside by the
# KLIA fence, light wind, birds). The raw track: wind buffeting + road rumble below ~250 Hz, a steady
# road/air hiss across the mids, and the A330's Trent 700 roar at ~300 Hz - 2.5 kHz (fan tone ~3.5-4.8 kHz)
# peaking on the overhead pass / flare (12-17.5 s) and again with reverse thrust (22.5-25.5 s).
# 1) high-pass 70 Hz (handling / wind thump)
# 2) low band (<250 Hz): non-stationary denoise, strong -> wind gusts + traffic rumble pulled down
# 3) upper band (>250 Hz): stationary denoise with the quietest stretch (4.4-5.8 s) as noise profile,
#    moderate, so steady hiss goes but the engine roar and fan whine are untouched
import sys, numpy as np, soundfile as sf, noisereduce as nr
from scipy.signal import butter, sosfiltfilt
inp, out = sys.argv[1], sys.argv[2]
y, sr = sf.read(inp)
y = sosfiltfilt(butter(4, 70, 'highpass', fs=sr, output='sos'), y, axis=0)
lo = sosfiltfilt(butter(6, 250, 'lowpass', fs=sr, output='sos'), y, axis=0)
hi = y - lo
lo_d = np.stack([nr.reduce_noise(y=lo[:, c], sr=sr, stationary=False, prop_decrease=0.8,
                                 time_mask_smooth_ms=120, freq_mask_smooth_hz=60, n_fft=8192)
                 for c in range(y.shape[1])], 1)
noise = hi[int(4.4 * sr): int(5.8 * sr)]
hi_d = np.stack([nr.reduce_noise(y=hi[:, c], sr=sr, y_noise=noise[:, c], stationary=True,
                                 prop_decrease=0.75, n_std_thresh_stationary=1.5, n_fft=4096)
                 for c in range(y.shape[1])], 1)
y = 0.5 * lo_d + hi_d
y = y / (np.max(np.abs(y)) + 1e-9) * 0.89
sf.write(out, y.astype(np.float32), sr)
