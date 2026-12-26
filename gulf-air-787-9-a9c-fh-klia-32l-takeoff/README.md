# Gulf Air Boeing 787-9 Dreamliner A9C-FH — Takeoff RWY 32L, KLIA

Nabil Aviation TikTok edit (1080×1920, 60 fps, 33.9 s), built with [HyperFrames](https://hyperframes.heygen.com)
in the same house style as the earlier edits (Etihad 787-10 … Philippine Airlines 777-300ER): HUD corners, KLIA pill,
Nabil Aviation watermark, Flight Info card, airline card with camera flash, Nabil Aviation logo ending.

Aircraft: **A9C-FH** (readable on the rear fuselage, "FH" on the nose-gear door, raw 18–20 s).

| Edit time | Scene |
| --- | --- |
| 0–20.1 s | Raw footage 2.4–22.5 s (HLG HDR 4K60 → SDR, graded), reframed by a virtual camera (`scripts/reframe.py`): ~3.3× on the far take-off roll, easing out to 1.0× at lift-off, then back in for the climb-out |
| 0.6–3.6 s | KUALA LUMPUR INTERNATIONAL AIRPORT / CLEARED FOR **TAKEOFF** · Runway 32L |
| 3.85–7.0 s | FLIGHT INFO card |
| 7.85–11.4 s | The tail's falcon glides in on a sweep of gold light: **GOLDEN FALCON** · 787-9 DREAMLINER + spec chips (2× Trent 1000 · 62.8 m · MTOW 254 t) |
| 12.05–15.4 s | TAKEOFF ROLL callouts: V1 → ROTATE (nose gear up at ~14.3 s) |
| 13.4–18 s | Score ducks out: SOUND ON · 2 × TRENT 1000 · TAKEOFF THRUST |
| 16.05–18.1 s | **LIFT-OFF** with gold speed streaks (main gear off at ~16.1 s) |
| 20.1–22.3 s | Camera flash + shutter → freeze-frame past the KLIA tower, airline card (Gulf Air logo); the footage resumes from the same frame |
| 22.3–27.5 s | SELAMAT JALAN / **GULF AIR** |
| 27.2–33.9 s | Nabil Aviation logo ending, FOLLOW FOR MORE TAKEOFFS |

Audio
- `assets/audio/engine.wav` — the real engine sound, cleaned and laid out in edit time (extended by 2.2 s under the
  freeze-frame): stationary denoise (gentle on the low band, stronger above 250 Hz), EQ + exciter to bring the roar
  forward, level ride so rotation / lift-off is the loudest, limiter, two-pass linear loudnorm.
- `assets/audio/music.mp3` — ElevenLabs Music v2.5 (epic hybrid trailer with oud / ney / darbuka, 120 BPM), re-cut by
  `scripts/cut_music.py` so a hit lands every 4 s. Offset +0.1 s.
- SFX (ElevenLabs, from the earlier edits): whoosh, tick, camera shutter, riser, boom, outro pad.

Rebuild: `scripts/prepare_video.sh <raw .mov>` and `scripts/prepare_audio.sh <raw .mov>`, then
`npx hyperframes render -o renders/final.mp4 --fps 60 --video-bitrate 20M --sdr`. Final render is in `../output/`.
