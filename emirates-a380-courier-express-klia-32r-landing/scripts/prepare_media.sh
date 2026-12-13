#!/usr/bin/env bash
# Raw iPhone clip -> HyperFrames inputs (footage + freeze-frame + cleaned engine sound).
# Usage: scripts/prepare_media.sh /path/to/IMG_3012.MOV
#   needs: pip install noisereduce scipy soundfile numpy opencv-python-headless
set -euo pipefail
SRC="$1"; cd "$(dirname "$0")/.."; TMP="$(mktemp -d)"
mkdir -p assets/video assets/audio assets/img

# 1) Footage: HDR -> SDR, grade, virtual camera (zoom + track) -> assets/video/a380-landing.mp4 + still
scripts/prepare_video.sh "$SRC"

# 2) Engine sound (full raw length; the edit plays it from media 3.5 s):
#    road/wind rumble + steady hiss out, engine roar untouched (clean_engine.py), then EQ: less mud at 90 Hz,
#    fill the iPhone's ~165 Hz notch, body for the A380 roar (250-450 Hz), presence 1-2 kHz, exciter + high shelf
#    to rebuild the top end the phone mic lost, wider stereo; ride the level; two-pass linear loudnorm.
ffmpeg -v error -y -i "$SRC" -vn -ac 2 -ar 48000 -c:a pcm_f32le "$TMP/raw.wav"
python3 scripts/clean_engine.py "$TMP/raw.wav" "$TMP/dn.wav"
ffmpeg -v error -y -i "$TMP/dn.wav" -af "equalizer=f=85:width_type=o:w=1:g=-3,equalizer=f=165:width_type=q:w=3:g=4,equalizer=f=320:width_type=o:w=1.2:g=2.5,equalizer=f=700:width_type=o:w=1:g=-1,equalizer=f=1400:width_type=o:w=1.2:g=3.5,highshelf=f=2200:g=6,aexciter=amount=3:drive=7:blend=0:freq=2000:ceil=14000,extrastereo=m=1.3" -c:a pcm_f32le "$TMP/eq.wav"
python3 scripts/level_engine.py "$TMP/eq.wav" "$TMP/lev.wav"
# two-pass LINEAR loudnorm: single-pass loudnorm is dynamic and would flatten the level ride
M=$(ffmpeg -hide_banner -i "$TMP/lev.wav" -af "alimiter=limit=0.84:attack=5:release=80,loudnorm=I=-15:TP=-1.5:LRA=20:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
J() { echo "$M" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i "$TMP/lev.wav" -af "alimiter=limit=0.84:attack=5:release=80,loudnorm=I=-15:TP=-1.5:LRA=20:linear=true:measured_I=$(J input_i):measured_TP=$(J input_tp):measured_LRA=$(J input_lra):measured_thresh=$(J input_thresh):offset=$(J target_offset)" -ar 48000 -c:a pcm_s16le assets/audio/engine.wav
rm -rf "$TMP"
