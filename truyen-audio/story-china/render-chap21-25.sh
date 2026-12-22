#!/bin/bash
set -u
cd ~/workspace/truyen-audio-channel
for i in 21 22 23 24 25; do
  echo "=== chap $i start $(date '+%F %T %Z')"
  python3 pipeline/render_panel.py \
    --manifest "story-china/chap$i-china-hoaimy-manifest.json" \
    --audio "story-china/audio/chap$i-china-hoaimy.mp3" \
    --srt "story-china/audio/chap$i-china-hoaimy.srt" \
    --logo branding/avatar-mot-truyen-sss.png \
    --out "story-china/chap$i-china-hoaimy.mp4" \
    --jobs 1 > "story-china/render-chap$i.log" 2>&1
  rc=$?
  echo "=== chap $i exit $rc $(date '+%F %T %Z')"
  tail -n 3 "story-china/render-chap$i.log"
  if [ $rc -ne 0 ]; then echo "STOP rc=$rc chap $i"; exit $rc; fi
done
echo "ALL DONE $(date '+%F %T %Z')"
