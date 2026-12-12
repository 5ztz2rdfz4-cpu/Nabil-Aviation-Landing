# Singapore Airlines Airbus A350-900 9V-SMA — Takeoff RWY 32L, KLIA

Nabil Aviation TikTok edit (1080×1920, 60 fps, 25.3 s), built with [HyperFrames](https://hyperframes.heygen.com)
in the same house style as the Etihad 787-10 / Emirates A380 / Antonov AN-124 / Lufthansa 787-9 / Malaysia A330 /
Iraqi 777-200LR edits (HUD corners, KLIA pill, Nabil Aviation watermark, Flight Info card, airline card with camera
flash, Nabil Aviation logo ending).

Aircraft: Singapore Airlines Airbus A350-900 **9V-SMA** (registration under the left wing and on the rear fuselage in
the footage), standard livery.

| Time | Scene |
| --- | --- |
| 0–21.1 s | Raw footage from its start (HLG HDR 4K60 → SDR 1080p60, light grade, slow push-in) |
| 0.6–3.6 s | KUALA LUMPUR INTERNATIONAL AIRPORT / CLEARED FOR **TAKEOFF** · Runway 32L while the A350 rolls down 32L |
| 3.5–6.1 s | FLIGHT INFO card (Airbus A350-900, 9V-SMA, 32L · KLIA, Singapore Airlines, TAKEOFF) |
| 6.0–7.55 s | TAKEOFF ROLL callouts: V1 → ROTATE (nose comes up at ~6.9 s) |
| 7.55–9.4 s | **LIFT-OFF** (main gear off at ~7.6 s) on the score's hit: boom, punch-in, rumble |
| 9.3–12.5 s | Score ducks out: SOUND ON · TRENT XWB · CLIMB THRUST as the A350 climbs out right over the camera (loudest), rumble shake |
| 12.6–14.7 s | Camera flash + shutter → freeze-frame, airline card (Singapore Airlines logo, AIRBUS A350, -900 · XWB, 9V-SMA · RWY 32L); score re-enters on the flash |
| 14.75–20.3 s | SELAMAT JALAN / SINGAPORE **AIRLINES** · Departing Runway 32L over the climb-away, punches on the 16.6 / 18.6 s hits |
| 20.45–25.3 s | Nabil Aviation logo ending (score's last hit + boom at 20.6 s, outro pad + soft boom with the second sheen at 23.3 s), FOLLOW FOR MORE TAKEOFFS |

Audio
- `assets/audio/engine.wav` — the real engine sound, cleaned: pre-roll ambience (0.3–3.0 s) as the noise profile for a
  gentle stationary denoise on the low band (wind/ambient rumble down, Trent XWB rumble kept) and a moderate one on the
  upper band (steady hiss), EQ that adds body at 110 Hz and brings the roar (0.9–3.2 kHz) forward, exciter to rebuild
  the top end the phone mic lost (almost nothing above 2.5 kHz in the raw track), level riding so the climb-out over
  the camera is loudest and the climb-away fades gently, two-pass linear loudnorm
  (`scripts/clean_engine.py`, `scripts/level_engine.py`, `scripts/prepare_media.sh`).
- `assets/audio/music.mp3` — ElevenLabs Music v2.5 (epic cinematic hybrid with guzheng, erhu, synth bass, taiko and
  strings, 120 BPM, 30 s; hits at 0.5 / 8.5 / 16.5 / 20.5 / 22.5 / 24.5 s). It plays in two takes cut on hits:
  `music-a` from its 0.9 s mark so the 8.5 s hit lands on LIFT-OFF, ducked for SOUND ON; `music-b` from its 16.48 s
  mark so its 16.5 s hit lands on the 12.6 s flash, its 20.5 / 22.5 s hits punch SELAMAT JALAN (16.6 / 18.6 s) and
  its last hit (24.5 s) opens the logo ending at 20.6 s; an outro pad and a soft boom carry the end as it decays.
- SFX (ElevenLabs, from the earlier edits): whoosh, tick, camera shutter, riser, boom, outro pad.

Images: `sq-logo.png` is the logo from the job's Drive folder (trimmed onto white); `sq350-still.jpg` is the climb-out
frame (12.6 s) of the prepared footage.

Rebuild: `scripts/prepare_media.sh <raw .mov>` then
`npx hyperframes render -o renders/final.mp4 --fps 60 --quality delivery --sdr`. Final render is in `../output/`.
