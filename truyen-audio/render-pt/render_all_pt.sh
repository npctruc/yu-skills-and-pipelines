#!/bin/bash
set -u
cd ~/workspace/truyen-audio-channel
for i in 01 02 03 04 05; do
  srt="audio-pt/pt-chap-$i.srt"
  [ "$i" = "01" ] && srt="audio-pt/pt-chap-01-aligned.srt"
  echo "=== chap $i start $(date '+%F %T') srt=$srt"
  python3 pipeline/render_panel.py \
    --manifest "render-pt/pt-chap-$i-manifest.json" \
    --audio "audio-pt/pt-chap-$i.wav" \
    --srt "$srt" \
    --logo branding/avatar-mot-truyen-sss.png \
    --out "render-pt/pt-chap-$i.mp4" \
    --jobs 1 > "render-pt/render-$i.log" 2>&1
  echo "=== chap $i exit $? $(date '+%F %T')"; tail -n 2 "render-pt/render-$i.log"
done
echo "ALL DONE $(date '+%F %T')"
