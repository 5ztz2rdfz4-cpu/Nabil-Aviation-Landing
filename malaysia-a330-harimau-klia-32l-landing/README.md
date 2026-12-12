# Malaysia Airlines Airbus A330-300 "Harimau Malaya" — Landing RWY 32L, KLIA

Nabil Aviation TikTok edit (1080×1920, 60 fps, 31.5 s), built with [HyperFrames](https://hyperframes.heygen.com)
in the same house style as the Etihad 787-10 McLaren / Emirates A380 / Antonov AN-124 / Lufthansa 787-9 edits
(HUD corners, KLIA pill, Nabil Aviation watermark, Flight Info card, special-livery card with camera flash,
Nabil Aviation logo ending).

Aircraft: Malaysia Airlines Airbus A330-300 **9M-MTG**, Harimau Malaya special livery (yellow tiger-stripe forward
fuselage, Jalur Gemilang aft) — the registration is on the rear fuselage in the footage.

| Time | Scene |
| --- | --- |
| 0–26.0 s | Raw footage (HLG HDR → SDR, upscaled 720p → 1080p, light grade, slow push-in) |
| 0.6–4.7 s | KUALA LUMPUR INTERNATIONAL AIRPORT / FINAL **APPROACH** · Runway 32L |
| 4.9–9.7 s | FLIGHT INFO card (A330-300, 9M-MTG, 32L · KLIA, Malaysia Airlines, Harimau Malaya) |
| 11.3–14.3 s | **HARIMAU MALAYA** on the 11.6 s music drop: three claw slashes, riser + boom, punch-in, engine-rumble shake |
| 14.7–17.5 s | RADIO ALTITUDE countdown 50 → 10 FT into the flare (ticks) |
| 17.6–19.7 s | Camera flash + shutter on touchdown → freeze-frame, SPECIAL LIVERY card (Malaysia Airlines logo, Harimau Malaya crest, 9M-MTG · A330-300) |
| 19.7–25.6 s | WELCOME TO **KUALA LUMPUR** on the 19.7 s music crash · Landing Runway 32L |
| 22.4–25.4 s | Score dips, reverse thrust takes over: SOUND ON · REVERSE THRUST meter |
| 25.9–31.5 s | Nabil Aviation logo ending (music cut + boom at 26.0 s), FOLLOW FOR MORE LANDINGS |

Audio
- `assets/audio/engine.wav` — the real engine sound, cleaned: wind buffeting + road rumble below 250 Hz pulled down
  with a non-stationary denoise, steady hiss removed above it with the quietest stretch (4.4–5.8 s) as noise profile,
  Trent 700 roar (0.8–2.6 kHz) and fan whine (~3.6 kHz) brought forward with EQ, exciter for the top end the phone
  mic lost, level riding so the flare/touchdown and the reverse-thrust roar are loudest, two-pass linear loudnorm
  (`scripts/clean_engine.py`, `scripts/level_engine.py`, `scripts/prepare_media.sh`).
- `assets/audio/music.mp3` — ElevenLabs Music v2.5 (epic cinematic hybrid with taiko + kompang-style drums, 33 s),
  played from its 4.5 s mark so the drop, a crash and the final cut land on the edit; volume automation keeps it
  under the engines and dips it for the reverse-thrust SOUND ON beat.
- SFX (ElevenLabs, from the earlier edits): whoosh, tick, camera shutter, riser, boom; `outro-pad.mp3` (new ElevenLabs
  SFX with a reverb tail) carries the logo ending after the music cut.

Images: `mas-logo.png` and `harimau-crest.png` were cut from the two images in the job's Drive folder;
`mh330-still.jpg` is the touchdown frame (17.6 s) of the prepared footage.

Rebuild: `scripts/prepare_media.sh <raw .mov>` then
`npx hyperframes render -o renders/final.mp4 --fps 60 --quality delivery --sdr`. Final render is in `../output/`.
