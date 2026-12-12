# Engine-focused cleanup for the Singapore Airlines A350-900 9V-SMA takeoff clip (iPhone, roadside by the KLIA
# fence, midday, light breeze through the bushes). The raw track: ambient/wind rumble below ~250 Hz, a steady
# air/road hiss across the mids, and the Trent XWB roar (~150 Hz - 2 kHz) building as the A350 rolls and rotates
# (5-7.6 s), loudest as it climbs out right over the camera (9.5-12.5 s), then fading as it climbs away (15 s on).
# The phone mic kept almost nothing above ~2.5 kHz, so the EQ/exciter stage in prepare_media.sh rebuilds it.
# 1) high-pass 45 Hz (handling / wind thump)
# 2) low band (<250 Hz): stationary denoise against the pre-roll ambience (0.3-3.0 s, the A350 still far away
#    at the start of its roll) -> steady wind/ambient rumble pulled down, the Trent rumble (far above that floor
#    once the A350 is airborne) kept
# 3) upper band (>250 Hz): stationary denoise with the same profile, moderate, so steady hiss goes but the
#    engine roar is untouched
import sys, numpy as np, soundfile as sf, noisereduce as nr
from scipy.signal import butter, sosfiltfilt
inp, out = sys.argv[1], sys.argv[2]
y, sr = sf.read(inp)
y = sosfiltfilt(butter(4, 45, 'highpass', fs=sr, output='sos'), y, axis=0)
lo = sosfiltfilt(butter(6, 250, 'lowpass', fs=sr, output='sos'), y, axis=0)
hi = y - lo
a, b = int(0.3 * sr), int(3.0 * sr)
lo_d = np.stack([nr.reduce_noise(y=lo[:, c], sr=sr, y_noise=lo[a:b, c], stationary=True,
                                 prop_decrease=0.5, n_std_thresh_stationary=2.0, n_fft=8192)
                 for c in range(y.shape[1])], 1)
hi_d = np.stack([nr.reduce_noise(y=hi[:, c], sr=sr, y_noise=hi[a:b, c], stationary=True,
                                 prop_decrease=0.8, n_std_thresh_stationary=1.5, n_fft=4096)
                 for c in range(y.shape[1])], 1)
y = 0.9 * lo_d + hi_d
y = y / (np.max(np.abs(y)) + 1e-9) * 0.89
sf.write(out, y.astype(np.float32), sr)
