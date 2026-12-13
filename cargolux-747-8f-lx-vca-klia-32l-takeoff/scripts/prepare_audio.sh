#!/usr/bin/env bash
# Raw iPhone clip -> cleaned engine track (assets/audio/engine.wav, full clip length, media time = raw time).
# Usage: scripts/prepare_audio.sh /path/to/IMG_2997.MOV   (needs: pip install noisereduce scipy soundfile numpy)
set -euo pipefail
SRC="$(realpath "$1")"; cd "$(dirname "$0")/.."; TMP="$(mktemp -d)"
mkdir -p assets/audio
# wind/ambient rumble out, steady hiss out, GEnx roar untouched (clean_engine.py), then EQ: a little less sub,
# body at 100 Hz, less boxiness at 350 Hz, presence for the roar (900 Hz - 3 kHz), exciter to rebuild the top
# end the phone mic lost, wider stereo; ride the level; normalise.
ffmpeg -v error -y -i "$SRC" -vn -ac 2 -ar 48000 -c:a pcm_f32le "$TMP/raw.wav"
python3 scripts/clean_engine.py "$TMP/raw.wav" "$TMP/dn.wav"
ffmpeg -v error -y -i "$TMP/dn.wav" -af "equalizer=f=55:width_type=o:w=1:g=-1.5,equalizer=f=100:width_type=o:w=1:g=3.5,equalizer=f=350:width_type=o:w=0.8:g=-2.5,equalizer=f=900:width_type=o:w=1.2:g=3,highshelf=f=1500:g=5,equalizer=f=3200:width_type=o:w=1:g=3,aexciter=amount=2.5:drive=7:blend=0:freq=2200:ceil=14000,extrastereo=m=1.3" -c:a pcm_f32le "$TMP/eq.wav"
python3 scripts/level_engine.py "$TMP/eq.wav" "$TMP/lev.wav"
# two-pass LINEAR loudnorm: single-pass loudnorm is dynamic and would flatten the level ride
M=$(ffmpeg -hide_banner -i "$TMP/lev.wav" -af "alimiter=limit=0.84:attack=5:release=80,loudnorm=I=-15:TP=-1.5:LRA=20:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
J() { echo "$M" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i "$TMP/lev.wav" -af "alimiter=limit=0.84:attack=5:release=80,loudnorm=I=-15:TP=-1.5:LRA=20:linear=true:measured_I=$(J input_i):measured_TP=$(J input_tp):measured_LRA=$(J input_lra):measured_thresh=$(J input_thresh):offset=$(J target_offset)" -ar 48000 -c:a pcm_s16le assets/audio/engine.wav
rm -rf "$TMP"
