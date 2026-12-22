#!/bin/bash
# QC mp4: probe, volume, blackdetect, frame sheet
f="$1"
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate -of default=noprint_wrappers=1 "$f"
ffmpeg -i "$f" -af volumedetect -f null - 2>&1 | grep -E "mean_volume|max_volume"
ffmpeg -i "$f" -vf "blackdetect=d=0.5:pix_th=0.10" -f null - 2>&1 | grep -c black_start || true
