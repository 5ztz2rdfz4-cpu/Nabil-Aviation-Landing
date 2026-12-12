#!/usr/bin/env bash
# Raw iPhone clip (HLG HDR, 3840x2160 rotated to portrait, 60 fps, midday sun) -> HyperFrames inputs.
# Usage: scripts/prepare_media.sh /path/to/IMG_2634.MOV   (needs: pip install noisereduce scipy soundfile numpy)
#        scripts/prepare_media.sh /path/to/IMG_2634.MOV audio   (engine track only)
set -euo pipefail
SRC="$(realpath "$1")"; ONLY="${2:-all}"; cd "$(dirname "$0")/.."; TMP="$(mktemp -d)"
mkdir -p assets/video assets/audio assets/img

if [ "$ONLY" = "all" ]; then
# 1) Footage: HLG -> SDR (mobius tonemap, npl 203), lanczos downscale 2160x3840 -> 1080x1920, light grade
#    (a little contrast, saturation kept modest because the roadside grass is already very green, a touch of
#    blue in the shadows for the midday sky), sharpen, keep the native 60 fps, 1 s GOP.
ffmpeg -y -i "$SRC" -map 0:v:0 -an \
  -vf "zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv:w=1080:h=1920:f=lanczos,format=yuv420p,eq=contrast=1.08:saturation=1.08:gamma=0.98,colorbalance=bs=0.03:gm=-0.02,unsharp=5:5:0.5" \
  -c:v libx264 -preset medium -crf 15 -g 60 -keyint_min 60 -r 60 -pix_fmt yuv420p \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart assets/video/ia777-takeoff.mp4
# freeze-frame for the camera-flash "CAPTURED" moment: the 777 broadside on its takeoff roll (18.5 s)
ffmpeg -y -ss 18.5 -i assets/video/ia777-takeoff.mp4 -frames:v 1 -q:v 2 assets/img/ia777-still.jpg
fi

# 2) Engine sound: wind/ambient rumble out, steady hiss out, GE90 roar untouched (clean_engine.py),
#    then EQ: less boom, body at 120 Hz, presence for the roar (700 Hz - 2.5 kHz) and the fan buzz-saw,
#    exciter to rebuild the top end the phone mic lost, wider stereo; ride the level; normalise.
ffmpeg -y -i "$SRC" -vn -ac 2 -ar 48000 -c:a pcm_f32le "$TMP/raw.wav"
python3 scripts/clean_engine.py "$TMP/raw.wav" "$TMP/dn.wav"
ffmpeg -y -i "$TMP/dn.wav" -af "equalizer=f=80:width_type=o:w=1:g=-3,equalizer=f=120:width_type=o:w=1:g=2.5,equalizer=f=350:width_type=o:w=0.8:g=-2,equalizer=f=900:width_type=o:w=1.2:g=3,highshelf=f=1500:g=5,equalizer=f=3200:width_type=o:w=1:g=3,aexciter=amount=2.5:drive=7:blend=0:freq=2200:ceil=14000,extrastereo=m=1.3" -c:a pcm_f32le "$TMP/eq.wav"
python3 scripts/level_engine.py "$TMP/eq.wav" "$TMP/lev.wav"
# two-pass LINEAR loudnorm: single-pass loudnorm is dynamic and would flatten the level ride
M=$(ffmpeg -hide_banner -i "$TMP/lev.wav" -af "alimiter=limit=0.84:attack=5:release=80,loudnorm=I=-15:TP=-1.5:LRA=20:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
J() { echo "$M" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -i "$TMP/lev.wav" -af "alimiter=limit=0.84:attack=5:release=80,loudnorm=I=-15:TP=-1.5:LRA=20:linear=true:measured_I=$(J input_i):measured_TP=$(J input_tp):measured_LRA=$(J input_lra):measured_thresh=$(J input_thresh):offset=$(J target_offset)" -ar 48000 -c:a pcm_s16le assets/audio/engine.wav
rm -rf "$TMP"
