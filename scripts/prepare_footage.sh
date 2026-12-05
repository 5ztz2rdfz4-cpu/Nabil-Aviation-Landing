#!/usr/bin/env bash
# Raw iPhone clip (4K HLG/Dolby Vision, portrait, 60fps) -> 1080x1920 SDR H.264 for the composition.
set -euo pipefail
RAW="${1:?usage: prepare_footage.sh IMG_1899.MOV}"
OUT="$(dirname "$0")/../hyperframes/assets/landing.mp4"
ffmpeg -y -i "$RAW" -an -sn -dn -vf "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv:w=1080:h=1920:f=spline36,format=yuv420p,eq=contrast=1.06:saturation=1.10:gamma=0.98,unsharp=5:5:0.4" \
  -c:v libx264 -preset slow -crf 14 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart -r 60 "$OUT"
# Engine audio: band-split clean-up that leaves the engine band untouched
ffmpeg -y -i "$RAW" -vn -ar 48000 /tmp/raw_audio.wav
python3 "$(dirname "$0")/clean_engine.py" /tmp/raw_audio.wav /tmp/engine_clean.wav
ffmpeg -y -i /tmp/engine_clean.wav -af "loudnorm=I=-15:TP=-1.5:LRA=11" -ar 48000 -c:a pcm_s16le "$(dirname "$0")/../hyperframes/assets/engine.wav"
