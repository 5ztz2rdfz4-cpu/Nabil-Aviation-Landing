# Antonov AN-124 Ruslan — Night Takeoff RWY 14R, KLIA

Nabil Aviation TikTok edit (1080×1920, 60 fps, 26.5 s), built with [HyperFrames](https://hyperframes.heygen.com)
in the same house style as the Etihad 787-10 / Emirates A380 edits (HUD corners, KLIA pill, Nabil Aviation watermark,
Flight Info card, airline card with camera flash, Nabil Aviation logo ending).

| Time | Scene |
| --- | --- |
| 0–19.6 s | Footage from 2.0 s of the raw clip (HLG HDR → SDR, upscaled 720p → 1080p, night grade + denoise, slow push-in, engine-rumble shake on the roll) |
| 0.6–4.4 s | KUALA LUMPUR INTERNATIONAL AIRPORT / CLEARED FOR **TAKEOFF** · Runway 14R |
| 4.2–8.6 s | FLIGHT INFO card (Antonov AN-124 Ruslan, Antonov Airlines, 14R · KLIA, Takeoff, Heavy Cargo) |
| 9.3–11.85 s | **LIFT-OFF** callout + punch-in on the music impact (9.55 s) |
| 11.95–14.95 s | Camera flash + shutter → Nabil's still photo of the AN-124 rotating, Antonov card (4 engines · 73.3 m wingspan · 24 wheels) |
| 14.85–18.25 s | Music drops out, engines take over: SOUND ON meter + RARE VISITOR AT KLIA / **RUSLAN** |
| 18.1–26.5 s | Nabil Aviation logo ending (logo lands on the 19.2 s music boom) |

Audio
- `assets/audio/engine.wav` — real engine sound, cleaned: wind rumble cut (<42 Hz, 80 Hz dip), spectral denoise
  (noise profile = the quiet opening), EQ for body (180 Hz) and roar/whine clarity (1.2–2.5 kHz), exciter for the top end
  the phone mic lost, level riding so the roll + lift-off are loudest and the climb-away stays audible, two-pass linear
  loudnorm (`scripts/clean_engine.py`, `scripts/level_engine.py`, `scripts/prepare_media.sh`).
- `assets/audio/music.mp3` — ElevenLabs Music (dark cinematic hybrid: build → impact 9.55 s → breakdown 15–18 s → boom 19.2 s).
- SFX (ElevenLabs, from the earlier edits): whoosh, tick, camera shutter, riser, boom.

Rebuild: `scripts/prepare_media.sh <raw .mov>` then `npx hyperframes render -o renders/final.mp4 --fps 60 --quality delivery --sdr`.
Final render is in `../output/`.
