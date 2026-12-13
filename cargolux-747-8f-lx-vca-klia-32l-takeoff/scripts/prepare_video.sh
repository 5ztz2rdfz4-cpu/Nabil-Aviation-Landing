#!/usr/bin/env bash
# Raw iPhone clip (HLG HDR, 3840x2160 with a -90 deg display matrix = 2160x3840 portrait, 60 fps) -> HyperFrames footage.
# Usage: scripts/prepare_video.sh /path/to/IMG_2997.MOV   (needs: pip install opencv-python-headless scipy numpy)
# Uses raw media 1.0 s -> 28.85 s (27.85 s): the 747-8F lining up / rolling far down 32L, racing towards the camera,
# rotation and lift-off right in front of it, then the climb-away into the clouds.
set -euo pipefail
SRC="$1"; cd "$(dirname "$0")/.."
mkdir -p assets/video assets/img
T0=1.0; DUR=27.85

# HLG -> SDR (mobius tonemap, npl 203) at full 2160x3840 (headroom for the virtual camera), light grade: a little
# contrast, saturation kept modest (the grass bank is already very green), a touch of blue in the shadows for the
# midday sky, gentle sharpen. Then scripts/reframe.py (zoom/track) -> 1080x1920, 60 fps, 1 s GOP.
ffmpeg -v error -ss $T0 -t $DUR -i "$SRC" -map 0:v:0 -an \
  -vf "zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.07:saturation=1.12:gamma=0.97,colorbalance=bs=0.03:gm=-0.015:rh=0.01,unsharp=5:5:0.45,format=rgb24" \
  -f rawvideo - \
| python3 scripts/reframe.py $T0 60 2160 3840 \
| ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 60 -i - \
  -c:v libx264 -preset medium -crf 15 -g 60 -keyint_min 60 -pix_fmt yuv420p \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart assets/video/lx-vca-takeoff.mp4

# freeze-frame for the camera-flash "CAPTURED" moment: the 747-8F climbing away (edit 20.1 s = raw 21.1 s)
ffmpeg -v error -y -ss 20.1 -i assets/video/lx-vca-takeoff.mp4 -frames:v 1 -q:v 2 assets/img/lx-vca-still.jpg
