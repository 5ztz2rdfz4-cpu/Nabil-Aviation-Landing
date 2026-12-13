# Emirates Airbus A380-800 "Courier Express" — Landing RWY 32R, KLIA

Nabil Aviation TikTok edit (1080×1920, 60 fps, 38.5 s), built with [HyperFrames](https://hyperframes.heygen.com)
in the same house style as the Etihad 787-10 McLaren / Emirates A380 / Antonov AN-124 / Lufthansa 787-9 / Malaysia
A330 edits (HUD corners, KLIA pill, Nabil Aviation watermark, Flight Info card, special-livery card with camera flash,
Nabil Aviation logo ending).

Aircraft: Emirates Airbus A380-800 **A6-EET**, Emirates Courier Express special livery (kraft-brown "cardboard box"
fuselage with packing tape and torn-paper edges) — the registration is on the rear fuselage in the footage.
The livery's parcel theme runs through the edit: packing tape, a shipment-tracking panel and a DELIVERED stamp.

| Time | Scene |
| --- | --- |
| 0–33.3 s | Raw footage 3.5–36.8 s (HLG HDR → SDR, grade, virtual camera: zoom 1.35 → 1.12 → 1.3 tracking the A380) |
| 0.6–4.7 s | KUALA LUMPUR INTERNATIONAL AIRPORT / FINAL **APPROACH** · Runway 32R |
| 4.9–9.7 s | FLIGHT INFO card (A380-800, A6-EET, 32R · KLIA, Emirates, Courier Express) |
| 10.6–14.3 s | **COURIER EXPRESS** on the 11.0 s music drop: packing tape rips across, EXPRESS speeds in, riser + boom, punch-in, shake |
| 14.6–18.4 s | SHIPMENT TRACKING: DEPARTED Dubai · IN TRANSIT · OUT FOR DELIVERY (final approach, RWY 32R) |
| 19.0–21.1 s | Camera flash + shutter at the closest pass → freeze-frame, SPECIAL LIVERY card (Emirates logo, Courier Express, A6-EET · A380-800) |
| 21.0–27.9 s | WELCOME TO **KUALA LUMPUR** · Landing Runway 32R |
| 25.3–28.5 s | Score dips, the engines take over: SOUND ON · 4 ENGINES meter |
| 28.8–32.8 s | **DELIVERED** rubber stamp (stamp SFX + boom) as the A380 sinks behind the palm trees |
| 32.9–38.5 s | Nabil Aviation logo ending (boom at 33.0 s as the score decays), FOLLOW FOR MORE LANDINGS |

Audio
- `assets/audio/engine.wav` — the real engine sound, cleaned: steady road/wind rumble below 180 Hz and the hiss above
  it removed with a gentle stationary denoise (pre-roll ambience 1–5 s as noise profile, so the A380 rumble stays),
  EQ for the roar (320 Hz body, 1.4 kHz presence) and the iPhone's ~165 Hz notch, exciter + high shelf for the top end
  the phone lost, level riding so the closest pass and the SOUND ON roar are loudest, two-pass linear loudnorm
  (`scripts/clean_engine.py`, `scripts/level_engine.py`, `scripts/prepare_media.sh`).
- `assets/audio/music.mp3` — ElevenLabs Music v2.5 (cinematic trailer with oud, darbuka and hybrid drums, 120 BPM,
  36 s). It plays in two takes cut on 2-second accents: `music-a` from its 5.0 s mark (drop on the 11.0 s COURIER
  EXPRESS slam, phrase hits on the 19.0 s flash and 21.0 s arrival), `music-b` from its 22.0 s mark at 23.0 s, ducked
  for SOUND ON, back on the 29.0 s stamp, decaying out on the logo.
- SFX: `tape.mp3` and `stamp.mp3` are new ElevenLabs sound effects; whoosh, tick, camera shutter, riser, boom and
  `outro-pad.mp3` come from the earlier edits.

Images: `emirates-logo.png` is the logo from the job's Drive folder (trimmed); `a380-still.jpg` is the freeze-frame
(edit 19.0 s) of the prepared footage.

Rebuild: `scripts/prepare_media.sh <raw IMG_3012.MOV>` then
`npx hyperframes render -o renders/final.mp4 --fps 60 --quality delivery --sdr`. Final render is in `../output/`.
