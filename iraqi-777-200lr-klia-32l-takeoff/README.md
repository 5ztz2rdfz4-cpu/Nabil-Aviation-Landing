# Iraqi Airways Boeing 777-200LR YI-AQZ — Takeoff RWY 32L, KLIA

Nabil Aviation TikTok edit (1080×1920, 60 fps, 29.1 s), built with [HyperFrames](https://hyperframes.heygen.com)
in the same house style as the Etihad 787-10 / Emirates A380 / Antonov AN-124 / Lufthansa 787-9 / Malaysia A330 edits
(HUD corners, KLIA pill, Nabil Aviation watermark, Flight Info card, airline card with camera flash,
Nabil Aviation logo ending).

Aircraft: Iraqi Airways Boeing 777-200LR **YI-AQZ** (registration on the rear fuselage in the footage), standard livery.

| Time | Scene |
| --- | --- |
| 0–23.6 s | Raw footage from its 7.0 s mark (HLG HDR 4K60 → SDR 1080p60, light grade, slow push-in) |
| 0.6–4.6 s | KUALA LUMPUR INTERNATIONAL AIRPORT / CLEARED FOR **TAKEOFF** · Runway 32L (title on the score's first hit) |
| 4.7–8.3 s | FLIGHT INFO card (777-200LR, YI-AQZ, 32L · KLIA, Iraqi Airways, TAKEOFF) as the 777 starts its roll |
| 8.2–11.2 s | Score ducks out: SOUND ON · TAKEOFF THRUST meter while the 777 rolls past (loudest engine moment), rumble shake |
| 11.5–13.6 s | Camera flash + shutter on the broadside → freeze-frame, airline card (Iraqi Airways logo, BOEING 777, 200LR · WORLDLINER, YI-AQZ · RWY 32L); score re-enters on the flash |
| 13.6–15.4 s | TAKEOFF ROLL callouts: V1 → ROTATE (ticks) as the nose comes up |
| 15.5–17.5 s | **LIFT-OFF** on a music accent: boom, punch-in, rumble |
| 17.5–23.2 s | SELAMAT JALAN / IRAQI **AIRWAYS** · Departing Runway 32L over the climb-out |
| 23.4–29.1 s | Nabil Aviation logo ending (final music hit + boom at 23.5 s), FOLLOW FOR MORE TAKEOFFS |

Audio
- `assets/audio/engine.wav` — the real engine sound, cleaned: the pre-roll ambience (4–6 s) as the noise profile for a
  stationary denoise on both the low band (wind/ambient rumble, GE90 rumble kept) and the upper band (steady hiss),
  EQ that brings the roar (0.9–3.2 kHz) forward, exciter for the top end the phone mic lost, level riding so the
  roll-past is loudest and the climb-out fades gently, two-pass linear loudnorm
  (`scripts/clean_engine.py`, `scripts/level_engine.py`, `scripts/prepare_media.sh`).
- `assets/audio/music.mp3` — ElevenLabs Music v2.5 (epic cinematic hybrid with oud, ney, darbuka and frame drums,
  120 BPM, 40 s). Its groove runs flat from 1 s to a final hit at 17 s, so it plays in two takes cut on 2-second
  accents (`music-a` from 0.5 s, `music-b` from its 5.0 s mark on the 11.5 s flash) with volume automation for the
  SOUND ON duck; its decay and a low boom (27.5 s, second logo sheen) carry the ending.
- SFX (ElevenLabs, from the earlier edits): whoosh, tick, camera shutter, riser, boom, outro pad.

Images: `iraqi-logo.png` is the logo from the job's Drive folder; `ia777-still.jpg` is the broadside frame (18.5 s)
of the prepared footage.

Rebuild: `scripts/prepare_media.sh <raw .mov>` then
`npx hyperframes render -o renders/final.mp4 --fps 60 --quality delivery --sdr`. Final render is in `../output/`.
