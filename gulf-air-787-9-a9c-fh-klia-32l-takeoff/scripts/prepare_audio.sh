#!/usr/bin/env bash
# Raw iPhone clip -> cleaned engine track (assets/audio/engine.wav, edit time, 27.6 s).
# Usage: scripts/prepare_audio.sh /path/to/IMG_4332.MOV   (needs: pip install noisereduce scipy soundfile numpy)
set -euo pipefail
SRC="$(realpath "$1")"; cd "$(dirname "$0")/.."; TMP="$(mktemp -d)"
mkdir -p assets/audio
# ambient rumble out, steady hiss out, Trent roar untouched (clean_engine.py), then EQ: a little weight and
# body at 60-110 Hz, less boxiness at 350 Hz, presence for the roar (1.5 - 3 kHz), exciter to rebuild the top
# end the phone mic lost, wider stereo; ride the level; normalise.
ffmpeg -v error -y -i "$SRC" -vn -ac 2 -ar 48000 -c:a pcm_f32le "$TMP/raw.wav"
python3 scripts/clean_engine.py "$TMP/raw.wav" "$TMP/dn.wav"
ffmpeg -v error -y -i "$TMP/dn.wav" -af "equalizer=f=60:width_type=o:w=1:g=2,equalizer=f=110:width_type=o:w=1:g=2.5,equalizer=f=350:width_type=o:w=0.9:g=-2.5,equalizer=f=1500:width_type=o:w=1.2:g=3,highshelf=f=1800:g=6,equalizer=f=3200:width_type=o:w=1:g=3,aexciter=amount=2.5:drive=7:blend=0:freq=2200:ceil=14000,extrastereo=m=1.3" -c:a pcm_f32le "$TMP/eq.wav"
python3 scripts/level_engine.py "$TMP/eq.wav" "$TMP/lev.wav"
# two-pass LINEAR loudnorm: single-pass loudnorm is dynamic and would flatten the level ride
M=$(ffmpeg -hide_banner -i "$TMP/lev.wav" -af "alimiter=limit=0.8:attack=5:release=80:level=false,loudnorm=I=-15.5:TP=-1:LRA=20:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
J() { echo "$M" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i "$TMP/lev.wav" -af "alimiter=limit=0.8:attack=5:release=80:level=false,loudnorm=I=-15.5:TP=-1:LRA=20:linear=true:measured_I=$(J input_i):measured_TP=$(J input_tp):measured_LRA=$(J input_lra):measured_thresh=$(J input_thresh):offset=$(J target_offset)" -ar 48000 -c:a pcm_s16le assets/audio/engine.wav
rm -rf "$TMP"
