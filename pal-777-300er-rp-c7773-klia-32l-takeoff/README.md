# Philippine Airlines Boeing 777-300ER RP-C7773 — Takeoff RWY 32L, KLIA

Nabil Aviation TikTok edit (1080×1920, 60 fps, 33.9 s), built with [HyperFrames](https://hyperframes.heygen.com)
in the same house style as the earlier edits (Etihad 787-10 … Cargolux 747-8F): HUD corners, KLIA pill, Nabil Aviation
watermark, Flight Info card, airline card with camera flash, Nabil Aviation logo ending.

Aircraft: **RP-C7773**, "BOEING 777-300ER" (both readable on the rear fuselage, raw 13–15 s). Standard livery.

| Edit time | Scene |
| --- | --- |
| 0–20.1 s | Raw footage 0–20.1 s (HLG HDR 4K60 → SDR, light grade), reframed by a virtual camera (`scripts/reframe.py`): ~3× on the far take-off roll with the crop kept above the other spotter's phone, easing out to 1.0× as the 777 fills the frame at rotation, then back in for the climb-out |
| 0.6–3.6 s | KUALA LUMPUR INTERNATIONAL AIRPORT / CLEARED FOR **TAKEOFF** · Runway 32L |
| 3.85–7.0 s | FLIGHT INFO card (in the open sky, so the 777 below stays visible) |
| 7.85–11.4 s | Tail sunburst + ASIA'S **FIRST** AIRLINE · 1941 with spec chips (2× GE90-115B · 73.9 m · MTOW 351.5 t) |
| 12.05–14.2 s | TAKEOFF ROLL callouts: V1 → ROTATE (nose wheel up at ~13.3 s) |
| 13.4–18 s | Score ducks out: SOUND ON · 2 × GE90-115B · TAKEOFF THRUST |
| 16.05–18.1 s | **LIFT-OFF** (main gear off at ~16.1 s) |
| 20.1–22.3 s | Camera flash + shutter → freeze-frame, airline card (Philippine Airlines logo); the footage resumes from the same frame |
| 22.3–27.5 s | SELAMAT JALAN / **PHILIPPINE AIRLINES** (raw 20.1–25.3 s; destination unknown, so none is named) |
| 27.3–33.9 s | Nabil Aviation logo ending, FOLLOW FOR MORE TAKEOFFS |

Audio
- `assets/audio/engine.wav` — the real engine sound, cleaned and laid out in edit time (extended by 2.2 s under the
  freeze-frame): handling taps repaired, stationary denoise (gentle on the low band, stronger above 250 Hz), EQ +
  exciter to bring the roar forward, level ride so rotation / lift-off is the loudest, limiter, two-pass linear loudnorm.
- `assets/audio/music.mp3` — ElevenLabs Music v2.5 (epic hybrid trailer with bronze gongs / bamboo percussion, 120 BPM,
  a hit every 4 s); 0–32 s of the take with its closing hit (40.0 s) spliced to 32.0 s. Offset +0.1 s.
- SFX (ElevenLabs, from the earlier edits): whoosh, tick, camera shutter, riser, boom, outro pad.

Rebuild: `scripts/prepare_video.sh <raw .mov>` and `scripts/prepare_audio.sh <raw .mov>`, then
`npx hyperframes render -o renders/final.mp4 --fps 60 --video-bitrate 20M --sdr`. Final render is in `../output/`.
