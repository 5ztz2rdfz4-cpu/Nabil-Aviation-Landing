#!/usr/bin/env bash
# Raw iPhone clip (HLG HDR, 3840x2160 with a -90 deg display matrix = 2160x3840 portrait, 60 fps) -> HyperFrames footage.
# Usage: scripts/prepare_video.sh /path/to/IMG_2982.MOV   (needs: pip install opencv-python-headless scipy numpy)
# HLG -> SDR (mobius tonemap, npl 203) at full 2160x3840, light grade, gentle sharpen, then scripts/reframe.py
# (zoom/track) -> 1080x1920, 60 fps, 1 s GOP. Four chunks run in parallel and are joined without re-encoding.
set -euo pipefail
SRC="$(realpath "$1")"; cd "$(dirname "$0")/.."
mkdir -p assets/video assets/img; TMP="$(mktemp -d)"
chunk() { # name start duration
  ffmpeg -v error -ss $2 -i "$SRC" -t $3 -map 0:v:0 -an \
    -vf "fps=60,zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.08:saturation=1.08:gamma=0.93,colorbalance=bs=0.03:gm=-0.015:rh=0.01,unsharp=5:5:0.45,format=rgb24" \
    -f rawvideo - \
  | python3 scripts/reframe.py $2 60 2160 3840 \
  | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 60 -i - \
    -c:v libx264 -preset medium -crf 15 -g 60 -keyint_min 60 -pix_fmt yuv420p \
    -color_primaries bt709 -color_trc bt709 -colorspace bt709 "$TMP/$1.mp4"
  echo "file '$TMP/$1.mp4'" > "$TMP/$1.txt"
}
chunk a 0 7 & chunk b 7 7 & chunk c 14 6 & chunk d 20 6.1 & wait
cat "$TMP"/{a,b,c,d}.txt > "$TMP/list.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$TMP/list.txt" -c copy -movflags +faststart assets/video/pal-777-takeoff.mp4
# freeze-frame for the camera-flash "CAPTURED" moment (raw 20.1 s)
ffmpeg -v error -y -ss 20.1 -i assets/video/pal-777-takeoff.mp4 -frames:v 1 -q:v 2 assets/img/rp-c7773-still.jpg
rm -rf "$TMP"
