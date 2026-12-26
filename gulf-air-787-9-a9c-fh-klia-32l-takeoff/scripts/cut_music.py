# Re-cut the 56 s ElevenLabs take (hits every 8 s at 0, 8, 16 ... 48 s, 120 BPM) so a hit lands every 4 s: each piece
# is the first 4 s after one of the take's hits, joined right on the next hit with a 12 ms crossfade.
# Usage: cut_music.py <take.wav> <out.wav>     (score time; the edit plays it at +0.1 s)
import sys, numpy as np, soundfile as sf
y, sr = sf.read(sys.argv[1])
H = 0.0                                          # the hits sit on exact 8 s marks (attack peaks +0.04 s)
#          source start, length  -> score 0      4      8      12     16      20      24     28     32
pieces = [(0, 4), (16, 4), (24, 4), (36, 4), (40, 4), (32, 4), (24, 4), (40, 4), (48, 5.9)]
pre, x = 0.02, int(0.012 * sr)                   # cut 20 ms before each hit
out = np.zeros((int(38 * sr), 2)); pos = 0
for i, (s, d) in enumerate(pieces):
    p0 = 0 if s == 0 else pre
    a = int((s - p0) * sr); n = int((d + p0) * sr)
    seg = y[a:a + n].copy()
    start = pos - int(p0 * sr)
    w = np.ones(len(seg)); w[:x] = np.linspace(0, 1, x) if i else 1; w[-x:] = np.linspace(1, 0, x)
    seg *= w[:, None]
    out[start:start + len(seg)] += seg
    pos += int(d * sr)
out = out[:pos]
sf.write(sys.argv[2], (out / max(1, np.abs(out).max() / 0.98)).astype(np.float32), sr)
