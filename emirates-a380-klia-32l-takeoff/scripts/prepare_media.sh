#!/usr/bin/env bash
# Raw iPhone clip (HLG HDR, 720x1280 portrait, 30 fps) -> HyperFrames inputs.
# Usage: scripts/prepare_media.sh /path/to/copy_83989E77-....mov   (needs: pip install noisereduce scipy soundfile numpy)
set -euo pipefail
SRC="$1"; cd "$(dirname "$0")/.."; TMP="$(mktemp -d)"
mkdir -p assets/video assets/audio

# 1) Footage: HLG -> SDR (mobius tonemap, npl 203), lanczos upscale to 1080x1920, light grade + sharpen, 1 s GOP.
ffmpeg -y -i "$SRC" -map 0:v:0 -an \
  -vf "zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv:w=1080:h=1920:f=lanczos,format=yuv420p,eq=contrast=1.08:saturation=1.15:gamma=0.97,unsharp=5:5:0.6" \
  -c:v libx264 -preset medium -crf 15 -g 30 -keyint_min 30 -r 30 -pix_fmt yuv420p \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart assets/video/ek-takeoff.mp4

# 2) Engine sound: cut wind rumble + denoise (noise profile = quiet opening), EQ for body/clarity,
#    exciter to restore the top end the phone mic lost, ride the level, normalise.
ffmpeg -y -i "$SRC" -vn -ac 2 -ar 48000 -c:a pcm_f32le "$TMP/raw.wav"
python3 scripts/clean_engine.py "$TMP/raw.wav" "$TMP/dn.wav"
ffmpeg -y -i "$TMP/dn.wav" -af "equalizer=f=62:width_type=o:w=0.8:g=-4,equalizer=f=150:width_type=o:w=1:g=3,equalizer=f=450:width_type=o:w=1:g=-2,highshelf=f=1400:g=6,equalizer=f=2600:width_type=o:w=1.2:g=3,aexciter=amount=2:drive=6:blend=0:freq=3000:ceil=12000,extrastereo=m=1.2" -c:a pcm_f32le "$TMP/eq.wav"
python3 scripts/level_engine.py "$TMP/eq.wav" "$TMP/lev.wav"
ffmpeg -y -i "$TMP/lev.wav" -af "alimiter=limit=0.84:attack=5:release=80,loudnorm=I=-15:TP=-1.5:LRA=11" -ar 48000 -c:a pcm_s16le assets/audio/engine.wav
rm -rf "$TMP"
