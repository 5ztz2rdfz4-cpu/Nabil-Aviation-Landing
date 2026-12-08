#!/usr/bin/env bash
# Raw iPhone clip (HLG HDR, 720x1280 portrait, 30 fps, overcast day) -> HyperFrames inputs.
# Usage: scripts/prepare_media.sh /path/to/copy_64E8D144-....mov   (needs: pip install noisereduce scipy soundfile numpy)
set -euo pipefail
SRC="$1"; cd "$(dirname "$0")/.."; TMP="$(mktemp -d)"
mkdir -p assets/video assets/audio assets/img

# 1) Footage: HLG -> SDR (mobius tonemap, npl 203), lanczos upscale to 1080x1920, light grade
#    (a touch of contrast/saturation, slightly cool sky so the navy livery pops), sharpen, 1 s GOP.
ffmpeg -y -i "$SRC" -map 0:v:0 -an \
  -vf "zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv:w=1080:h=1920:f=lanczos,format=yuv420p,eq=contrast=1.08:saturation=1.18:gamma=0.97,colorbalance=bs=0.04:bm=0.02,unsharp=5:5:0.6" \
  -c:v libx264 -preset medium -crf 15 -g 30 -keyint_min 30 -r 30 -pix_fmt yuv420p \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart assets/video/lh787-landing.mp4
# freeze-frame for the camera-flash "CAPTURED" moment (787 broadside, "100" on the fuselage)
ffmpeg -y -ss 13.0 -i assets/video/lh787-landing.mp4 -frames:v 1 -q:v 2 assets/img/lh787-still.jpg

# 2) Engine sound: wind/traffic rumble out, steady hiss out, engine whine untouched (clean_engine.py),
#    then EQ: less boom, body at 160 Hz, presence for the fan whine (700 Hz - 2.5 kHz),
#    exciter to rebuild the top end the phone mic lost, wider stereo; ride the level; normalise.
ffmpeg -y -i "$SRC" -vn -ac 2 -ar 48000 -c:a pcm_f32le "$TMP/raw.wav"
python3 scripts/clean_engine.py "$TMP/raw.wav" "$TMP/dn.wav"
ffmpeg -y -i "$TMP/dn.wav" -af "equalizer=f=90:width_type=o:w=1:g=-4,equalizer=f=160:width_type=o:w=1:g=2,equalizer=f=380:width_type=o:w=0.8:g=-1.5,equalizer=f=900:width_type=o:w=1.2:g=3,highshelf=f=1500:g=5,equalizer=f=2600:width_type=o:w=1.2:g=3,aexciter=amount=2.5:drive=7:blend=0:freq=2200:ceil=14000,extrastereo=m=1.3" -c:a pcm_f32le "$TMP/eq.wav"
python3 scripts/level_engine.py "$TMP/eq.wav" "$TMP/lev.wav"
# two-pass LINEAR loudnorm: single-pass loudnorm is dynamic and would flatten the level ride
M=$(ffmpeg -hide_banner -i "$TMP/lev.wav" -af "alimiter=limit=0.84:attack=5:release=80,loudnorm=I=-15:TP=-1.5:LRA=20:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
J() { echo "$M" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -i "$TMP/lev.wav" -af "alimiter=limit=0.84:attack=5:release=80,loudnorm=I=-15:TP=-1.5:LRA=20:linear=true:measured_I=$(J input_i):measured_TP=$(J input_tp):measured_LRA=$(J input_lra):measured_thresh=$(J input_thresh):offset=$(J target_offset)" -ar 48000 -c:a pcm_s16le assets/audio/engine.wav
rm -rf "$TMP"
