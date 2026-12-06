#!/usr/bin/env bash
# Prepares the HyperFrames inputs from the raw iPhone clip (IMG_1903.MOV, HLG HDR 4K60 portrait).
# Usage: scripts/prepare_media.sh /path/to/IMG_1903.MOV
set -euo pipefail
SRC="$1"; cd "$(dirname "$0")/.."
mkdir -p assets/video assets/audio

# 1) Footage: HLG HDR -> SDR (mobius tonemap), 1080x1920, light grade + sharpen, 60 fps, 1 s GOP for seek-accurate rendering.
ffmpeg -y -i "$SRC" -map 0:v:0 -an \
  -vf "zscale=w=1080:h=1920:f=spline36:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.06:saturation=1.12:gamma=0.98,unsharp=5:5:0.5" \
  -c:v libx264 -preset medium -crf 15 -g 30 -keyint_min 30 -r 60 -pix_fmt yuv420p -movflags +faststart \
  assets/video/klia-qr-landing.mp4

# 2) Engine sound: remove rumble/hiss, denoise, add body (85 Hz) and whine presence (2.6 kHz), compress, normalise to -15 LUFS.
ffmpeg -y -i "$SRC" -vn -ac 2 -ar 48000 \
  -af "highpass=f=35:poles=2,afftdn=nr=10:nf=-42:tn=1,equalizer=f=85:width_type=o:w=1:g=3.5,equalizer=f=420:width_type=o:w=1:g=-2.5,equalizer=f=2600:width_type=o:w=1.4:g=2.5,equalizer=f=7000:width_type=o:w=1:g=-2,lowpass=f=15000,acompressor=threshold=-26dB:ratio=2.5:attack=25:release=300:makeup=2,extrastereo=m=1.15,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000" \
  assets/audio/engine.wav
