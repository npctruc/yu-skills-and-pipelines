---
id: oki-nunu-10h-loop-5-0
title: OKI NUNU vòng lặp 10h lên 5.0
enabled: false
owner: goal:oki-nunu-time-management-app
mode: task
schedule:
  kind: interval
  timezone: Asia/Saigon
  at: 2026-12-14T07:31:52
  every: 45m
timeout_secs: 3600
delivery:
  - chat_id: 99b0735d-a19c-43e9-9c7c-33a4f2b65dbd
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"99b0735d-a19c-43e9-9c7c-33a4f2b65dbd","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"cc779c8f-e390-4b2c-b7ba-1804d7e95298"}'
  presentation_locale: vi-VN
---
Vòng lặp cải tiến OKI NUNU 10 tiếng theo lệnh Ken 2026-12-14 07:27, kết thúc 17:27 cùng ngày. Mỗi vòng: đọc trạng thái repo ~/workspace/time-app (git log/status), tiếp tục sửa lỗi backend/crash + cải tiến tính năng hướng tới bản 5.0.0. Ưu tiên: crash mở app/tạo task tab NOW, đồng bộ Google Calendar, crash log trong app, test hồi quy, emulator test trên máy Ken nếu khả dụng. Chia luồng song song việc độc lập. Không chạy GitHub Actions build (tiết kiệm credit IPA); APK build local máy Ken, IPA Codemagic. Không tiêu tiền. Mỗi vòng xong commit+push, báo Telegram ngắn format OKI (✅/🚨 + bar + 30 dấu =). Nếu đã qua 17:27: tổng kết, build+phát hành 5.0.0 nếu đủ điều kiện (analyze sạch, test pass, APK+IPA vào releases\5.0.0\ trên máy Ken + GitHub release), rồi tự tắt cron này (cron.update enabled=false id oki-nunu-10h-loop-5-0). Nếu vòng trước còn đang chạy dở thì tiếp nối, không làm trùng.
