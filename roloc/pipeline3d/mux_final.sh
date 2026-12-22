#!/bin/bash
# mux_final.sh <rendered_mp4_or_webm> <slug> -> Final_Videos/<slug>.mp4 (video copy/re-encode + mix.wav)
set -e
IN="$1"; SLUG="$2"
mkdir -p ../Final_Videos
ffmpeg -y -v error -i "$IN" -i "work/$SLUG/mix.wav" -map 0:v -map 1:a -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -r 30 -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" -c:a aac -b:a 160k -shortest -movflags +faststart "../Final_Videos/$SLUG.mp4"
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate -of compact "../Final_Videos/$SLUG.mp4"
sha256sum "../Final_Videos/$SLUG.mp4"
