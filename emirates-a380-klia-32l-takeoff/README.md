# Emirates Airbus A380-800 — Takeoff RWY 32L, KLIA

Nabil Aviation TikTok edit (1080×1920, 60 fps, 32 s), built with [HyperFrames](https://hyperframes.heygen.com),
in the same house style as the Etihad 787-10 edit (HUD corners, KLIA pill, Nabil Aviation watermark, Flight Info card,
airline card with camera flash, Nabil Aviation logo ending).

| Time | Scene |
| --- | --- |
| 0–24.6 s | Footage (HLG HDR → SDR, upscaled 720p → 1080p, graded, slow push-in, engine-rumble shake on the roll) |
| 0.8–5.2 s | KUALA LUMPUR INTERNATIONAL AIRPORT / CLEARED FOR **TAKEOFF** · Runway 32L |
| 4.9–9.8 s | FLIGHT INFO card (Airbus A380-800, Emirates, 32L · KLIA, Takeoff, Dubai · DXB) |
| 10–14.4 s | Camera flash + Emirates card (THE SUPERJUMBO, KUL → DXB) as the A380 passes closest |
| 14.5–17.1 s | **LIFT-OFF** callout + punch-in on the music climax |
| 17.3–23.7 s | NEXT STOP / **DUBAI** |
| 24–32 s | Nabil Aviation logo ending (logo lands on the music hit + boom) |

Audio
- `assets/audio/engine.wav` — real engine sound, cleaned: wind rumble cut (<42 Hz, 62 Hz hump), spectral denoise,
  EQ for body (150 Hz) and roar/whine clarity (1.4–2.6 kHz), exciter for the missing top end, level riding so the
  close pass is loudest and the climb-away stays audible (`scripts/clean_engine.py`, `scripts/level_engine.py`).
- `assets/audio/music.mp3` — ElevenLabs Music (cinematic hybrid with oud, climax at 15 s, final hit at 25 s), ducked under the roll.
- SFX (ElevenLabs): whoosh, tick, camera shutter, riser, boom.

Rebuild: `scripts/prepare_media.sh <raw .mov>` then `npx hyperframes render -o renders/final.mp4 --fps 60 --quality delivery --sdr`.
Final render is in `../output/`.
