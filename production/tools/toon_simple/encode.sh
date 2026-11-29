#!/bin/bash
# encode.sh RENDER_DIR OUT_720P_MP4 : frames + dialogue mix -> 1080p master and the 720p review copy (<= 10 MB)
set -e
R=$1; O=$2
ffmpeg -v error -y -framerate 24 -i "$R/frames/f_%04d.jpg" -i "$R/dialogue.wav" -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -shortest "$R/master-1080p.mp4"
ffmpeg -v error -y -i "$R/master-1080p.mp4" -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 21 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$O"
ls -l "$O"
