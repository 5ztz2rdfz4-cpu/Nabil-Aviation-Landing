# Engine-focused cleanup for the Cargolux 747-8F LX-VCA takeoff clip (iPhone 14 Pro Max on the grassy bank by
# the KLIA 32L fence, midday, light breeze). The raw track: steady wind/ambient rumble below ~250 Hz and a light
# hiss while the 747 lines up and rolls far away (0-9 s), the four GEnx-2B roar building as it accelerates towards
# the camera (10-14 s), loudest at rotation / lift-off right in front of the camera (14-18 s), fading as it climbs
# away (19 s on). The phone mic kept almost nothing above ~2.5 kHz; the EQ/exciter stage in prepare_media.sh
# rebuilds it.
# 1) high-pass 40 Hz (handling / wind thump)
# 2) low band (<250 Hz): gentle stationary denoise against the pre-roll ambience (0.3-3.0 s, the 747 still far
#    away) -> wind rumble down, the GEnx rumble (far above that floor once it rolls) kept
# 3) upper band (>250 Hz): stronger stationary denoise with the same profile, so the steady hiss goes and the
#    engine roar is untouched
import sys, numpy as np, soundfile as sf, noisereduce as nr
from scipy.signal import butter, sosfiltfilt
inp, out = sys.argv[1], sys.argv[2]
y, sr = sf.read(inp)
y = sosfiltfilt(butter(4, 40, 'highpass', fs=sr, output='sos'), y, axis=0)
lo = sosfiltfilt(butter(6, 250, 'lowpass', fs=sr, output='sos'), y, axis=0)
hi = y - lo
a, b = int(0.3 * sr), int(3.0 * sr)
lo_d = np.stack([nr.reduce_noise(y=lo[:, c], sr=sr, y_noise=lo[a:b, c], stationary=True,
                                 prop_decrease=0.55, n_std_thresh_stationary=2.0, n_fft=8192)
                 for c in range(y.shape[1])], 1)
hi_d = np.stack([nr.reduce_noise(y=hi[:, c], sr=sr, y_noise=hi[a:b, c], stationary=True,
                                 prop_decrease=0.85, n_std_thresh_stationary=1.5, n_fft=4096)
                 for c in range(y.shape[1])], 1)
y = 0.9 * lo_d + hi_d
y = y / (np.max(np.abs(y)) + 1e-9) * 0.89
sf.write(out, y.astype(np.float32), sr)
