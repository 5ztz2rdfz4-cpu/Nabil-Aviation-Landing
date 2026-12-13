#!/usr/bin/env bash
# Raw iPhone clip (HLG HDR / Dolby Vision 8.4, 2160x3840 portrait after rotation, 60 fps) -> HyperFrames footage.
# Usage: scripts/prepare_video.sh /path/to/IMG_3012.MOV   (needs: pip install opencv-python-headless scipy numpy)
# Uses raw media 3.5 s -> 37.0 s (33.5 s): the A380 from the far approach over the trees until it sinks
# behind the palm plantation on short final.
set -euo pipefail
SRC="$1"; cd "$(dirname "$0")/.."
mkdir -p assets/video assets/img
T0=3.5; DUR=33.5

# HLG -> SDR (mobius tonemap, npl 203), lanczos to 1440x2560 (2/3 of 4K: headroom for the virtual camera),
# grade: contrast + saturation for the kraft-brown "cardboard box" livery and the blue sky, a touch of blue in
# the shadows/mids, gentle sharpen. Then scripts/reframe.py (zoom/track) -> 1080x1920, 60 fps, 1 s GOP.
ffmpeg -v error -ss $T0 -t $DUR -i "$SRC" -map 0:v:0 -an \
  -vf "zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv:w=1440:h=2560:f=lanczos,format=yuv420p,eq=contrast=1.08:saturation=1.2:gamma=0.93,colorbalance=bs=0.04:bm=0.02:rh=0.015,unsharp=5:5:0.5,format=rgb24" \
  -f rawvideo - \
| python3 scripts/reframe.py $T0 60 \
| ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 60 -i - \
  -c:v libx264 -preset medium -crf 15 -g 60 -keyint_min 60 -pix_fmt yuv420p \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart assets/video/a380-landing.mp4

# freeze-frame for the camera-flash "CAPTURED" moment: the A380 broadside at its closest (raw 22.5 s = edit 19.0 s)
ffmpeg -v error -y -ss 19.0 -i assets/video/a380-landing.mp4 -frames:v 1 -q:v 2 assets/img/a380-still.jpg
