# Lufthansa Boeing 787-9 "100 Years" — Landing RWY 14L, KLIA

Nabil Aviation TikTok edit (1080×1920, 60 fps, 30.2 s), built with [HyperFrames](https://hyperframes.heygen.com)
in the same house style as the Etihad 787-10 McLaren / Emirates A380 / Antonov AN-124 edits (HUD corners, KLIA pill,
Nabil Aviation watermark, Flight Info card, special-livery card with camera flash, Nabil Aviation logo ending).

Aircraft: Lufthansa Boeing 787-9 Dreamliner **D-ABPU**, 100th anniversary (1926–2026) livery — the registration is
readable on the rear fuselage in the footage.

| Time | Scene |
| --- | --- |
| 0–25.6 s | Raw footage (HLG HDR → SDR, upscaled 720p → 1080p, light grade, slow push-in) |
| 0.6–4.7 s | KUALA LUMPUR INTERNATIONAL AIRPORT / FINAL **APPROACH** · Runway 14L (music enters at 0.5 s) |
| 4.9–9.9 s | FLIGHT INFO card (787-9 Dreamliner, D-ABPU, 14L · KLIA, Lufthansa, 100 Years) |
| 10.9–13.05 s | CELEBRATING **100 YEARS** on the 11.2 s impact (riser + boom, punch-in, overhead-pass shake), year counter 1926 → 2026 |
| 13.0–15.45 s | Camera flash + shutter → freeze-frame of the 787 broadside, SPECIAL LIVERY card (Lufthansa crane, 100th anniversary, D-ABPU · 787-9) |
| 14.9–17.0 s | Score dips, the engines take over: SOUND ON · 787 ENGINE SOUND meter |
| 16.5–24.5 s | WELCOME TO **KUALA LUMPUR** on the 16.5 s music hit · Landing Runway 14L |
| 24.6–30.2 s | Nabil Aviation logo ending (music cut + boom at 24.7 s), FOLLOW FOR MORE LANDINGS |

Audio
- `assets/audio/engine.wav` — the real engine sound, cleaned: wind buffeting + highway rumble below 260 Hz pulled
  down with a non-stationary denoise, steady road hiss removed above it with the quiet opening as noise profile, fan
  whine/roar (700 Hz – 2.5 kHz) brought forward with EQ, exciter for the top end the phone mic lost, level riding so
  the overhead pass is loudest, two-pass linear loudnorm (`scripts/clean_engine.py`, `scripts/level_engine.py`,
  `scripts/prepare_media.sh`).
- `assets/audio/music.mp3` — ElevenLabs Music v2.5 (epic cinematic hybrid, 33 s), played from its 1.5 s mark; volume
  automation keeps it under the engines during the pass and dips it for the SOUND ON beat.
- SFX (ElevenLabs, from the earlier edits): whoosh, tick, camera shutter, riser, boom.

Rebuild: `scripts/prepare_media.sh <raw .mov>` then
`npx hyperframes render -o renders/final.mp4 --fps 60 --quality delivery --sdr`. Final render is in `../output/`.
