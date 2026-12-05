# Nabil-Aviation-Landing

Video landing **Etihad Airways Boeing 787-10 Dreamliner (A6-BMI) — McLaren Racing livery**, KLIA Runway 32R,
diedit dengan [HyperFrames](https://hyperframes.heygen.com) (HTML → MP4).

- Format: 1080×1920 (9:16, untuk TikTok / Reels / Shorts), 60 fps, ±38 s
- Footage asal: iPhone 4K HDR (HLG/Dolby Vision) → tone-map ke SDR, sedikit grade (contrast/saturation) + slow push-in
- Audio: bunyi engine dikekalkan, noise lain dibuang + muzik latar sinematik
- Grafik: intro *Final Approach*, kad Flight Info, callout livery Etihad × McLaren, *Welcome to Kuala Lumpur*,
  watermark Nabil Aviation sepanjang video, dan closing dengan logo Nabil Aviation

## Struktur

| Path | Isi |
|---|---|
| `hyperframes/index.html` | Komposisi HyperFrames (timeline GSAP) |
| `hyperframes/assets/` | Logo (transparent), font, audio engine yang dibersihkan, muzik |
| `scripts/prepare_footage.sh` | Raw `.MOV` → `assets/landing.mp4` (SDR 1080×1920) + `assets/engine.wav` |
| `scripts/clean_engine.py` | Pembersihan audio: band engine (~85 Hz–4.5 kHz) tidak diusik; rumble angin & hiss/burung dibuang |
| `scripts/bandcmp.py` | Semakan: banding tenaga band engine sebelum/selepas (pastikan engine tak hilang) |
| `scripts/music.py` | Penjana muzik sinematik 100 BPM (Dm–Bb–F–C), klimaks selari dengan saat kapal terbang paling dekat |
| `scripts/logos.py` | Buang background logo |

`assets/landing.mp4` (±220 MB) tidak di-commit — jana semula dari raw video:

```bash
pip install noisereduce scipy soundfile
scripts/prepare_footage.sh /path/to/IMG_1899.MOV
cd hyperframes && npx hyperframes check && npx hyperframes render -o renders/final.mp4 --fps 60 --sdr
```

## Timeline

| Masa | Babak |
|---|---|
| 0–6 s | Fade in, intro **FINAL APPROACH** · KLIA Runway 32R |
| 6.6–14 s | Kad **Flight Info** — 787-10 Dreamliner · A6-BMI · Etihad Airways · McLaren Racing · 32R |
| 14.8–22 s | **Special Livery** — logo Etihad × McLaren (masa kapal terbang paling dekat) |
| 23–30 s | **Welcome to Kuala Lumpur** — touchdown 32R |
| 30–38 s | Closing logo **Nabil Aviation** |

## Tukar muzik

Ganti `hyperframes/assets/music.wav` dengan track lain (contoh muzik ElevenLabs yang dah dijana), kemudian render semula.
Kuatkan/perlahankan dengan `data-volume` pada `<audio id="music">` dalam `index.html`.
