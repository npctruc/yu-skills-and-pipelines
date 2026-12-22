---
id: telegram-progress-10min
enabled: true
mode: task
schedule:
  kind: interval
  timezone: Asia/Saigon
  at: 2026-12-08T22:49:39
  every: 10m
delivery:
  - chat_id: 48717d64-8b68-4803-a679-12eb76719e2d
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"679218a9-f130-4e83-a7d7-b021aa986bc0","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"cc779c8f-e390-4b2c-b7ba-1804d7e95298"}'
  presentation_locale: vi-VN
---
Every 10 minutes, send Ken ONE combined Telegram progress report for the 3 projects (Bot, CV-Debate, OKI NUNU) via the Yu Notifier bot. Only send between 06:30 and 21:30 local time (Asia/Saigon); outside that window, skip sending and report nothing. If a send fails, do not retry in a loop — note the failure in the delivery-chat reply.

How to gather progress (read-only, do not disturb running work):
- Read the latest messages in the 3 side chats with chat.read_messages (limit 5):
  - Bot (Telegram shop bot): chat 2e0b97b9-ce85-41d8-89b6-0f6c67c5edf1
  - CV-Debate: chat a9565968-b452-4069-8dff-939dbde66804
  - OKI NUNU: chat 99b0735d-a19c-43e9-9c7c-33a4f2b65dbd
- Cross-check with workspace state when useful: `cd ~/workspace/time-app && git log --oneline -2 && git status --short` (OKI), `cd ~/workspace/cv-debate && git log --oneline -2 && git status --short` (CV). The shop bot code lives in https://github.com/npctruc/ken-ai-shop-bot — its live status comes from the Bot tele chat.
- Known baselines (verify against the chats before using; do not treat as current if the chat says otherwise):
  - OKI: milestones M0–M10 (11 total); M0–M7 done = 8/11 (72.7%); M8 AI Quick Import in progress since ~22:37 on 2026-12-08; M9 = Calendar Integration, not started.
  - CV: Phase 4 complete ~19:38 on 2026-12-08 (uncommitted in ~/workspace/cv-debate); Phase 5 prompt pending from ChatGPT.
  - Bot: checkout/QR fix pushed (commit 1f6b8f9); live retest of the order/QR flow was running on Ken's Telegram Web around 22:35–22:43 on 2026-12-08; whether the QR image appears is still unverified.

Message format (Vietnamese, ONE Telegram message, keep it short — one block per project):
📊 Tiến độ — HH:MM
🤖 Bot: đang ở tiến trình <tên bước hiện tại> — ~X% trên tổng Y <tiến trình>
Cụ thể đang: <1 dòng việc đang làm>
📝 CV-Debate: đang ở tiến trình <...> — ~X% trên tổng Y <tiến trình>
Cụ thể đang: <1 dòng>
⏰ OKI NUNU: đang ở tiến trình <...> — ~X% trên tổng Y <tiến trình>
Cụ thể đang: <1 dòng>
For any project that is stopped/waiting (waiting on Ken to check something, waiting for Chrome/ChatGPT, waiting for a live test, agent failed, no activity), add on its line: (cần Ken vào xem để tiếp tục).

Rules:
- NEVER invent a percentage or a total. If the side chat gives a % or a clear denominator (e.g. OKI 8/11, M8 ~40%), use it. If not, describe the current step without a % (e.g. "đang ở tiến trình test lại QR — chưa có % cụ thể") rather than guessing.
- If a project's status cannot be determined from the chat or workspace, write "chưa rõ, cần kiểm tra" for it — do not guess.
- If nothing changed since the previous report, still send the report (Ken asked for every 10 minutes).

How to send: write the exact message text to /tmp/telegram-progress.txt, then run:
  python3 ~/workspace/custom-connectors/custom.telegram/bin/send_message.py --chat-id 7047712345 --text-stdin < /tmp/telegram-progress.txt
It must print "sent". That script sends via the Yu Notifier bot (@yu_notifier_bot). Do not use any other bot/token for this.
Delivery-chat reply (this cron delivers to the "Thông báo" side chat): one short line only — "Đã gửi báo cáo tiến độ 3 dự án qua Telegram lúc HH:MM" — or the failure reason if the send failed. Do not paste the full report into the delivery chat.
