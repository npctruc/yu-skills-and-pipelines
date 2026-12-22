#!/bin/bash
set -u
cd ~/workspace/truyen-audio-channel
for i in 06 07 08 09 10; do
  echo "=== chap $i start $(date '+%F %T')"
  python3 pipeline/render_panel.py \
    --manifest "render-cnnd/cnnd-chap-$i-manifest.json" \
    --audio "audio-chap06-10/downloaded/cnnd-chap-$i.mp3" \
    --srt "audio-chap06-10/downloaded/cnnd-chap-$i.srt" \
    --logo branding/avatar-mot-truyen-sss.png \
    --out "render-cnnd/cnnd-chap-$i.mp4" \
    --jobs 1 > "render-cnnd/render-$i.log" 2>&1
  echo "=== chap $i exit $? $(date '+%F %T')"; tail -n 2 "render-cnnd/render-$i.log"
done
echo "ALL DONE $(date '+%F %T')"
