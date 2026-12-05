# Cinematic hybrid score, 100 BPM, 16 bars (38.4 s). Dm - Bb - F - C.
import sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
sr = 48000; bpm = 100; beat = 60 / bpm; bar = 4 * beat; L = int(16 * bar * sr) + sr
rng = np.random.default_rng(7)
out = np.zeros((L, 2))
def mtof(m): return 440 * 2 ** ((m - 69) / 12)
def add(sig, t0, pan=0.0, g=1.0):
    i = int(t0 * sr); n = min(len(sig), L - i)
    if n <= 0: return
    out[i:i+n, 0] += sig[:n] * g * np.sqrt(0.5 * (1 - pan))
    out[i:i+n, 1] += sig[:n] * g * np.sqrt(0.5 * (1 + pan))
def env(n, a, r):
    e = np.ones(n); A = int(a*sr); R = int(r*sr)
    if A: e[:A] = np.linspace(0, 1, A)
    if R: e[-R:] *= np.linspace(1, 0, R)
    return e
def lp(x, fc, o=2): return sosfilt(butter(o, fc, 'lowpass', fs=sr, output='sos'), x)
def hp(x, fc, o=2): return sosfilt(butter(o, fc, 'highpass', fs=sr, output='sos'), x)
def saw(f, n, det=0.0):
    t = np.arange(n) / sr; s = 0
    for d in (-det, 0, det):
        ph = (t * f * (1 + d) + rng.random()) % 1.0; s = s + (2 * ph - 1)
    return s / 3
chords = {  # midi notes
 'Dm': [50, 57, 62, 65, 69], 'Bb': [46, 58, 62, 65, 70], 'F': [41, 57, 60, 65, 69], 'C': [48, 55, 60, 64, 67]}
roots = {'Dm': 38, 'Bb': 34, 'F': 41, 'C': 36}
prog = ['Dm', 'Bb', 'F', 'C'] * 4
# --- pad (whole piece), opening filter as energy rises
for b, ch in enumerate(prog):
    t0 = b * bar; n = int(bar * sr * 1.15)
    energy = min(1, 0.35 + b * 0.06) if b < 12 else 0.7
    for k, m in enumerate(chords[ch]):
        s = saw(mtof(m), n, 0.004)
        s = lp(s, 700 + 2600 * energy) * env(n, 0.6, 0.6)
        add(s, t0, pan=(-0.6 + 0.3 * k), g=0.05)
# --- piano motif (bars 1-8 and 13-16)
motif = [74, 69, 72, 69, 77, 74, 72, 69]
def piano(f, n):
    t = np.arange(n) / sr
    s = sum((0.6 ** h) * np.sin(2*np.pi*f*(h+1)*t) for h in range(5))
    return s * np.exp(-t * 2.2) * env(n, 0.003, 0.05)
for b in list(range(0, 8)) + list(range(12, 16)):
    shift = {'Dm': 0, 'Bb': -4, 'F': -5, 'C': -2}[prog[b]]
    for i in range(8):
        m = motif[i] + shift
        add(piano(mtof(m), int(2.0 * sr)), b * bar + i * beat / 2, pan=0.25 * np.sin(i), g=0.06)
# --- sub bass pulse (bars 5-12, 8ths), long notes bars 13-16
for b in range(4, 16):
    f = mtof(roots[prog[b]])
    if b < 12:
        for i in range(8):
            n = int(beat / 2 * sr); t = np.arange(n) / sr
            s = np.sin(2*np.pi*f*t) + 0.3*np.sin(2*np.pi*2*f*t)
            add(s * env(n, 0.005, 0.08) * (0.7 + 0.3*(i % 2 == 0)), b*bar + i*beat/2, g=0.16)
    else:
        n = int(bar * sr); t = np.arange(n)/sr
        add(np.sin(2*np.pi*f*t) * env(n, 0.05, 0.5), b*bar, g=0.15)
# --- string ostinato 16ths (bars 7-12)
for b in range(6, 12):
    ch = chords[prog[b]]
    for i in range(16):
        m = ch[2 + (i % 3)] + 12 * (i % 4 == 3)
        n = int(beat / 4 * sr * 0.95)
        s = lp(saw(mtof(m), n, 0.003), 3500) * env(n, 0.01, 0.04)
        add(s, b*bar + i*beat/4, pan=0.4*np.sin(i*0.8), g=0.05)
# --- drums
def kick(g=1.0):
    n = int(0.45*sr); t = np.arange(n)/sr
    f = 45 + 90*np.exp(-t*30); ph = 2*np.pi*np.cumsum(f)/sr
    return np.sin(ph) * np.exp(-t*7) * g
def taiko(g=1.0):
    n = int(1.2*sr); t = np.arange(n)/sr
    body = np.sin(2*np.pi*np.cumsum(70+60*np.exp(-t*20))/sr) * np.exp(-t*3.5)
    skin = lp(rng.standard_normal(n), 900) * np.exp(-t*12) * 0.6
    return (body + skin) * g
def snare(g=1.0):
    n = int(0.35*sr); t = np.arange(n)/sr
    s = hp(rng.standard_normal(n), 1200) * np.exp(-t*14) + 0.4*np.sin(2*np.pi*190*t)*np.exp(-t*20)
    return s * g
def hat(g=1.0):
    n = int(0.08*sr); t = np.arange(n)/sr
    return hp(rng.standard_normal(n), 7000) * np.exp(-t*60) * g
for b in range(4, 12):
    for k in (0, 2.5) if b < 6 else (0, 1.5, 2, 3.5):
        add(kick(), b*bar + k*beat, g=0.42)
    if b >= 6:
        for k in (1, 3): add(snare(), b*bar + k*beat, g=0.16)
        for i in range(8): add(hat(), b*bar + i*beat/2, pan=0.3, g=0.05 + 0.03*(i % 2))
    if b >= 6:
        for k in (0, 2): add(taiko(), b*bar + k*beat, pan=-0.2, g=0.28)
        if b % 2 == 1:
            for k in (3, 3.25, 3.5, 3.75): add(taiko(0.8), b*bar + k*beat, pan=0.2, g=0.25)
# --- riser into bar 7 and impacts
def riser(dur):
    n = int(dur*sr); t = np.arange(n)/sr; x = rng.standard_normal(n)
    out_ = np.zeros(n); seg = 2048
    for i in range(0, n, seg):
        fc = 300 + 7000 * (i/n)**2
        out_[i:i+seg] = sosfilt(butter(2, [fc*0.7, fc*1.3], 'bandpass', fs=sr, output='sos'), x[i:i+seg])
    return out_ * (t/dur)**2
add(riser(2*bar), 4*bar, g=0.25)
def impact():
    n = int(4*sr); t = np.arange(n)/sr
    boom = np.sin(2*np.pi*np.cumsum(30+50*np.exp(-t*8))/sr) * np.exp(-t*1.2)
    return boom + lp(rng.standard_normal(n), 2000)*np.exp(-t*4)*0.4
add(impact(), 6*bar, g=0.5)
add(riser(bar), 11*bar, g=0.2)
add(impact(), 12*bar, g=0.45)
# --- reverb (synthetic hall IR) + master
n = int(2.8*sr); t = np.arange(n)/sr
ir = np.stack([rng.standard_normal(n)*np.exp(-t*2.3) for _ in range(2)], 1); ir[:, :] = lp(ir.T, 6000).T
wet = np.stack([fftconvolve(out[:, c], ir[:, c])[:L] for c in range(2)], 1)
mix = out + 0.018 * wet
mix = hp(mix.T, 30).T
fade = int(3.0*sr); end = int(16*bar*sr)
mix = mix[:end]; mix[-fade:] *= np.linspace(1, 0, fade)[:, None]**1.5
mix = np.tanh(mix / (np.max(np.abs(mix)) + 1e-9) * 1.4) * 0.9
sf.write(sys.argv[1] if len(sys.argv)>1 else 'music_local.wav', mix.astype(np.float32), sr)
print('dur', len(mix)/sr)
