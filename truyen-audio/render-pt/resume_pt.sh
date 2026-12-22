#!/bin/bash
set -u
cd ~/workspace/truyen-audio-channel
for i in 05; do
  echo "=== chap $i resume $(date '+%F %T')"
  python3 pipeline/render_panel.py --manifest "render-pt/pt-chap-$i-manifest.json" --audio "audio-pt/pt-chap-$i.wav" --srt "audio-pt/pt-chap-$i.srt" --logo branding/avatar-mot-truyen-sss.png --out "render-pt/pt-chap-$i.mp4" --jobs 1 >> "render-pt/render-$i.log" 2>&1
  echo "=== chap $i exit $? $(date '+%F %T')"; tail -n 1 "render-pt/render-$i.log"
done
echo "ALL DONE $(date '+%F %T')"
