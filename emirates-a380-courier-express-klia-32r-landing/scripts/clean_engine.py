# Engine-focused cleanup for the Emirates A380 landing clip (iPhone, filmed on the move beside the KLIA approach
# path, light wind). The raw track: road/vehicle + wind rumble below ~180 Hz (and the iPhone's own notch at
# ~160 Hz), steady road/air hiss across the mids, and the A380's four-engine roar at ~200 Hz - 2 kHz building
# from 8 s and peaking on the overhead pass (18 - 32 s). The phone kept almost nothing above ~2.5 kHz.
# 1) high-pass 45 Hz (handling / wind thump)
# 2) low band (<180 Hz): gentle stationary denoise with the pre-roll ambience (1.0-5.0 s) as noise profile,
#    so the steady road rumble goes but the A380's low rumble stays (a non-stationary pass ate it on earlier clips)
# 3) upper band (>180 Hz): stationary denoise, same profile, moderate: hiss out, roar and fan tone untouched
import sys, numpy as np, soundfile as sf, noisereduce as nr
from scipy.signal import butter, sosfiltfilt
inp, out = sys.argv[1], sys.argv[2]
y, sr = sf.read(inp)
y = sosfiltfilt(butter(4, 45, 'highpass', fs=sr, output='sos'), y, axis=0)
lo = sosfiltfilt(butter(6, 180, 'lowpass', fs=sr, output='sos'), y, axis=0)
hi = y - lo
a, b = int(1.0 * sr), int(5.0 * sr)
den = lambda x, p, th, nfft: np.stack([nr.reduce_noise(y=x[:, c], sr=sr, y_noise=x[a:b, c], stationary=True,
                                                       prop_decrease=p, n_std_thresh_stationary=th, n_fft=nfft)
                                       for c in range(x.shape[1])], 1)
lo_d = den(lo, 0.6, 1.5, 8192)
hi_d = den(hi, 0.7, 1.5, 4096)
y = 0.7 * lo_d + hi_d
y = y / (np.max(np.abs(y)) + 1e-9) * 0.89
sf.write(out, y.astype(np.float32), sr)
