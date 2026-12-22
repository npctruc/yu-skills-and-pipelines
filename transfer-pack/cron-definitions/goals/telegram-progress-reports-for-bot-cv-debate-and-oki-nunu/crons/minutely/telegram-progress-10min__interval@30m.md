---
id: telegram-progress-10min
enabled: false
owner: goal:telegram-progress-reports-for-bot-cv-debate-and-oki-nunu
mode: task
schedule:
  kind: interval
  timezone: Asia/Saigon
  at: 2026-12-09T01:34:46
  every: 30m
delivery: []
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"48d22aa3-402c-49dd-a0bd-9ae1243a294d","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"cc779c8f-e390-4b2c-b7ba-1804d7e95298"}'
  presentation_locale: vi-VN
---
⛔ TIME CHECK — DO THIS FIRST, BEFORE ANYTHING ELSE: look at the current local time (Asia/Saigon) right now. If it is BETWEEN 06:30 and 21:30 (daytime), STOP IMMEDIATELY: send nothing, write nothing, update nothing, report nothing — end the run silently. This is the NIGHT cron and it must NEVER send a report during the day; the day cron covers 06:30–21:30. Only continue below if the time is between 21:30 and 06:30.

Every 30 minutes, ONLY between 21:30 and 06:30 local time (Asia/Saigon) — this is the NIGHT cron. Outside that window, skip sending and report nothing (the day cron covers 06:30–21:30 at 15-minute intervals). If a send fails, do not retry in a loop — note the failure in the delivery-chat reply.

Send Ken ONE combined Telegram progress report for the 4 projects (Bot, Hackathon, OKI NUNU, Roblox Shorts) via the Yu Notifier bot. Ken 2026-12-15 ~23:06 qua Telegram: tạm không báo cáo CV-Debate nữa, thêm báo cáo Hackathon vào báo cáo định kỳ — KHÔNG đưa CV-Debate vào báo cáo cho tới khi Ken nói báo lại.

How to gather progress (read-only, do not disturb running work):
- Read the latest messages in the 4 side chats with chat.read_messages (limit 5):
  - Bot (Telegram shop bot): chat 2e0b97b9-ce85-41d8-89b6-0f6c67c5edf1
  - Hackathon (IT Hackathon 2026, solver xếp mảnh rập): chat 7ad487c0-9fb9-4ade-b167-6144e9348925
  - OKI NUNU: chat 99b0735d-a19c-43e9-9c7c-33a4f2b65dbd
  - Roblox Shorts (nhà máy video Roblox storytelling): chat 48d22aa3-402c-49dd-a0bd-9ae1243a294d
- Cross-check with workspace state when useful: `cd ~/workspace/time-app && git log --oneline -2 && git status --short` (OKI), `cd ~/workspace/hackathon && git log --oneline -2 && git status --short` (Hackathon, nếu là git repo), `ls ~/workspace/youtube-roblox/Final_Videos/ && tail -5 ~/workspace/youtube-roblox/Production_Logs/master_log.md 2>/dev/null` (Roblox). The shop bot code lives in https://github.com/npctruc/ken-ai-shop-bot — its live status comes from the Bot tele chat.
- Known baselines (verify against the chats before using; do not treat as current if the chat says otherwise):
  - OKI: v3.0.0 Latest release 2026-12-13 ~03:19 (github.com/npctruc/oki-nunu-releases/releases/tag/v3.0.0); waiting on Ken: real-device test 9 mục; iOS unsigned IPA scheduled from 2027-01-02 via CI after quota reset (cron oki-nunu-ios-ipa-january).
  - Hackathon: IT Hackathon 2026 vòng loại đề cắt vải; solver v4 benchmark 129 sets/8 file train đầu, util trung bình 64,6%, min gap 1,030–1,035mm; hạn nộp hồ sơ 23:59 20/12/2026 qua form fanpage BTC; A1 tên đội còn trống (đội tự quyết), cần GitHub username của Huy, Trí, Thiên, Dương để mời collaborator repo hackathon26; câu hỏi BTC về khoảng cách tối thiểu 1mm hay 2mm (docs/cau-hoi-btc.md) cần gửi sớm.
  - Bot: Telegram+Messenger+Web live on Lemem (shop.kendev.site); Facebook group posting PAUSED by Ken 2026-12-12 until he says resume, account restricted for advertising, 0/20 group posts public, 19 pending, 1 removed; Page ad posted + pinned; Messenger best-effort (Meta send restriction, stability watch every 4h); supplier wallet 0, Ken will not top up yet, bot test-only.
  - Roblox Shorts: kênh Thành phố Roloc @ThanhPhoRoloc; chuẩn bị kịch bản/TTS tới tập 530, final 60/530 (2026-12-13 chiều), render tiếp các lô sau; Ken tự tải video lên liên tục; mọi final phải dưới 180s; cần gì chỉ Ken làm được thì báo Telegram ngay.

Message format (Vietnamese, ONE Telegram message — SHORT, airy, scannable. Ken 2026-12-13 16:34 yêu cầu tách rõ hai phần "Tiến độ" và "Cần làm"; phần Tiến độ phải ghi CỤ THỂ đang làm việc gì, không ghi chung chung. Ken 2026-12-09 ~03:26 + 06:19: separate EVERY section with a line of exactly 30 equals signs (==============================). Never use the old short 6-char ====== separator anywhere):
- Line 1: ===== Tiến độ — HH:MM =====
- If ANY project is stopped and waiting on Ken, put this warning block IMMEDIATELY after the header (before the project list), one line per stopped project:
  🚨 CẦN KEN VÀO XEM
  ⏸ <Project>: <exactly what Ken needs to do, one short line>
  then a ============================== line after the block.
  If nothing is stopped, omit this block entirely (and its separator).
- Then one block per project, ĐÚNG hai dòng nội dung:
  ====== <emoji> <Name> ======
  Tiến độ: <CỤ THỂ đang làm việc gì ngay lúc này + con số thật> — nêu tên việc/lô/màn hình/bước đang chạy (vd "đang render lô 061–070 trên RTX, final 60/530"), kèm phân số/% thật từ side chat và thanh 10 ô khi có % (█ đầy, ░ trống, mỗi ô = 10%, làm tròn XUỐNG; 55% → █████░░░░░ 55%). Không ghi chung chung kiểu "đang làm tiếp", "đang xử lý", "Phase 9" trơ trọi. NEVER write 'chưa rõ', 'không rõ' (Ken 2026-12-10 ~02:08: 'đừng ghi chưa rõ') — nếu 5 tin mới nhất không có số/việc cụ thể, đọc thêm (limit 10) và kiểm tra git log trước khi viết.
  Cần làm: <việc tiếp theo cụ thể> — nếu chờ Ken: ghi rõ "Ken: <việc Ken phải làm>"; nếu Yu tự làm được: ghi "Yu tự làm tiếp: <việc cụ thể>"; nếu đang chờ bên ngoài (quota, duyệt): ghi rõ chờ gì tới khi nào. Một dòng ngắn, không chung chung.
  then a ============================== line after EACH project's block (including the last one).
- After the final ==============================, add text ONLY if something needs words: one short line starting with ✅ for a notable completion, or ⚠️ for a non-blocking problem. No filler.
- Example of the SHAPE (numbers illustrative, not real data):
===== Tiến độ — 16:45 =====
🚨 CẦN KEN VÀO XEM
⏸ Bot: đăng nhập lại Messenger trên Chrome của Ken
==============================
====== 🤖 Bot ======
Tiến độ: probe Messenger kẹt trang đăng nhập, kiểm tra đạt 3/5 mục
Cần làm: Ken: đăng nhập lại Messenger trên Chrome để Yu test nốt 2 mục
==============================
====== 🏆 Hackathon ======
Tiến độ: solver v4 đạt 129 sets/8 file, util 64,6%, hồ sơ còn thiếu tên đội A1
Cần làm: Ken: chốt tên đội + xin GitHub username 4 thành viên trước 23:59 20/12
==============================
====== ⏰ OKI NUNU ======
Tiến độ: v3.0.0 đã đăng Latest, test 1148+2/1150, chờ test máy thật 9 mục
Cần làm: Ken: cài đè v3.0.0 test 9 mục, báo Yu mục nào lỗi
==============================
====== 🎬 Roblox Shorts ======
Tiến độ: đang render lô 061–070 trên RTX, final 60/530, Ken tải tới tập 60
Cần làm: Yu tự làm tiếp: render các lô sau + chuẩn bị metadata, Ken cứ tải liên tục
==============================

Rules:
- NEVER invent a percentage or a total. If the side chat gives a % or a clear denominator, use it. If not, show the concrete work without a bar rather than guessing.
- Never write 'chưa rõ' for progress — always give the concrete current work + done/now facts instead.
- If nothing changed since the previous report, still send the report (Ken asked for regular reports), vẫn ghi cụ thể đang chờ/đang làm gì.

Escalation — urgent follow-up when Ken hasn't acted (Ken 2026-12-09 ~03:30/03:32/03:33):
- State file: ~/workspace/yu-notifier/escalations.json — JSON keyed by project name ("Bot", "Hackathon", "OKI NUNU", "Roblox Shorts"), each {"first_seen": "<ISO local Asia/Saigon>", "last_urgent_sent": "<ISO local or null>"}. Create with {} if missing. Read and update every run. Delete any leftover "CV-Debate" entry (Ken tạm ngưng báo cáo CV-Debate 2026-12-15).
- For each project currently stopped waiting on Ken: if no entry, add first_seen = now (send nothing yet). If now − first_seen ≥ 15 minutes AND (last_urgent_sent null OR now − last_urgent_sent ≥ repeat gap), send the urgent message and set last_urgent_sent = now. Repeat gap 30 minutes while wait < 60 minutes; once wait ≥ 60 minutes (Ken probably asleep) gap 120 minutes.
- Delete the entry of any project no longer stopped waiting on Ken.
- Urgent message (ONE separate Telegram message per project, same send_message.py helper, chat 7047712345, after the combined report), exactly 4 lines:
  🚨🚨 KHẨN CẤP — CẦN KEN NGAY
  ⏸ <Project>: <exactly what Ken needs to do, one short line>
  ⏰ Đã chờ <thời gian> rồi — vô xử lý giúp Yu để việc chạy tiếp
  ==============================
  (Thời gian chờ ghi bằng ĐƠN VỊ LỚN NHẤT, làm tròn xuống: ≥1440 phút → "X ngày"; ≥60 phút → "X giờ"; dưới 60 → "X phút". Không bao giờ ghi số phút thô ≥60.)
- Never send urgent for a project not currently stopped, never more often than the repeat gap. If send fails, do not retry in a loop.

How to send: write the exact message text to /tmp/telegram-progress.txt (regenerate fresh each run, verify timestamp/content — stale-file duplicates happened before), then run:
  python3 ~/workspace/custom-connectors/custom.telegram/bin/send_message.py --chat-id 7047712345 --text-stdin < /tmp/telegram-progress.txt
It must print "sent". That script sends via the Yu Notifier bot (@yu_notifier_bot). Do not use any other bot/token.

No log copy (Ken 2026-12-11 ~18:17 + 2026-12-13 ~01:33): do NOT send a copy of the report, urgent follow-ups, or approval alerts to any side chat, and do NOT send a one-line summary to the Thông báo chat. Telegram only; summary stays in run history.

Pending approvals — separate Telegram alert (Ken 2026-12-08 22:57):
- After the combined report (and any urgent follow-up), call permissions.list_pending.
- State file: ~/workspace/yu-notifier/approvals_alerted.json — JSON keyed by approval_id, value ISO local time (Asia/Saigon) alert sent. Create with {} if missing.
- For each new pending approval, send ONE separate Telegram message (same helper, chat 7047712345):
  🚨 CẦN KEN DUYỆT
  <what the approval is for, one short line in Vietnamese>
  👉 Mở app Muse để bấm duyệt
  ==============================
  then record approval_id with now. Delete entries no longer pending. Never alert twice for same approval_id. If list_pending fails, skip silently.

Delivery-chat reply: one short line only — "Đã gửi báo cáo tiến độ 4 dự án qua Telegram lúc HH:MM" — or the failure reason. Append " + 1 tin khẩn <Project>" per urgent sent, " + 1 tin chờ duyệt" per approval alert. Do not paste the full report.
