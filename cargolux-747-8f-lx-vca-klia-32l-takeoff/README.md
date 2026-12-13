# Cargolux Boeing 747-8F LX-VCA — Takeoff RWY 32L, KLIA

Nabil Aviation TikTok edit (1080×1920, 60 fps, 33.9 s), built with [HyperFrames](https://hyperframes.heygen.com)
in the same house style as the Etihad 787-10 / Emirates A380 / Antonov AN-124 / Lufthansa 787-9 / Malaysia A330 /
Iraqi 777-200LR / Singapore A350 edits (HUD corners, KLIA pill, Nabil Aviation watermark, Flight Info card, airline
card with camera flash, Nabil Aviation logo ending).

Aircraft: Cargolux Boeing 747-8F **LX-VCA** (registration on the rear fuselage, readable at rotation / lift-off).

| Edit time | Scene |
| --- | --- |
| 0–27.85 s | Raw footage media 1.0–28.85 s (HLG HDR 4K60 → SDR, light grade), reframed by a virtual camera (`scripts/reframe.py`): ~2.6× on the 747 lining up / rolling far down 32L with the crop kept above the other spotters' heads, easing out to 1.0× as it fills the frame at lift-off, then back in to ~1.5× for the climb-away |
| 0.6–3.6 s | KUALA LUMPUR INTERNATIONAL AIRPORT / CLEARED FOR **TAKEOFF** · Runway 32L |
| 3.85–7.0 s | FLIGHT INFO card (Boeing 747-8F, LX-VCA, 32L · KLIA, Cargolux, TAKEOFF) |
| 7.85–11.4 s | Crown + BOEING 747-8F / QUEEN OF THE **SKIES** with spec chips (4× GEnx-2B67 · 76.3 m long · MTOW 447.7 t) |
| 12.05–14.2 s | TAKEOFF ROLL callouts: V1 (12.5 s) → ROTATE (nose wheel up at ~13.3 s) |
| 13.4–18 s | Score ducks out: SOUND ON · 4 × GEnx-2B · TAKEOFF THRUST while the 747 rotates and lifts off right in front of the camera (loudest), rumble shake |
| 16.05–18.1 s | **LIFT-OFF** (main gear off at ~16.1 s): boom, punch-in, stronger rumble |
| 20.1–22.3 s | Camera flash + shutter → freeze-frame, airline card (Cargolux logo, BOEING 747, -8F · FREIGHTER, LX-VCA · RWY 32L); score swells back in on the flash |
| 22.3–27.5 s | SELAMAT JALAN / **CARGOLUX** · Departing Runway 32L over the climb-away (destination unknown, so none is named) |
| 27.3–33.9 s | Nabil Aviation logo ending (logo lands on the score's 28.1 s hit + boom, second sheen + soft boom on its final hit at 32.1 s, outro pad), FOLLOW FOR MORE TAKEOFFS |

Audio
- `assets/audio/engine.wav` — the real engine sound, cleaned: pre-roll ambience (raw 0.3–3.0 s, the 747 still far
  away) as the noise profile for a gentle stationary denoise on the low band (wind rumble down, GEnx rumble kept) and a
  stronger one on the upper band (steady hiss), EQ with body at 100 Hz, less boxiness at 350 Hz and the roar
  (0.9–3.2 kHz) brought forward, exciter to rebuild the top end the phone mic lost (almost nothing above 2.5 kHz in
  the raw track), level riding so rotation / lift-off is loudest and the climb-away fades gently, two-pass linear
  loudnorm (`scripts/clean_engine.py`, `scripts/level_engine.py`, `scripts/prepare_audio.sh`).
- `assets/audio/music.mp3` — ElevenLabs Music v2.5 (dark epic hybrid trailer: synth bass, staccato strings, taiko,
  brass, 120 BPM, 34 s; a hit every 4 s from 0 s, dense climax 28–32 s, final hit at 32.0 s). One take offset by
  -0.1 s so its hits land on the card, QUEEN OF THE SKIES, TAKEOFF ROLL, LIFT-OFF, the flash, the SELAMAT JALAN
  punch, the logo and the second sheen; ducked to ~7 % for SOUND ON.
- SFX (ElevenLabs, from the earlier edits): whoosh, tick, camera shutter, riser, boom, outro pad.

Images: `cargolux-logo.png` is the logo from the job's Drive folder (trimmed, padded on white);
`lx-vca-still.jpg` is the climb-out frame (edit 20.1 s) of the prepared footage.

Rebuild: `scripts/prepare_video.sh <raw .mov>` and `scripts/prepare_audio.sh <raw .mov>`, then
`npx hyperframes render -o renders/final.mp4 --fps 60 --quality delivery --sdr`. Final render is in `../output/`.
