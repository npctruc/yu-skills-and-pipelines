---
id: oki-nunu-care-companion-30-rounds
title: OKI NUNU chăm sóc cá nhân hóa — 30 vòng
enabled: false
owner: goal:oki-nunu-time-management-app
mode: task
schedule:
  kind: interval
  timezone: Asia/Saigon
  at: 2026-12-16T13:31:52
  every: 45m
timeout_secs: 3600
delivery:
  - chat_id: 99b0735d-a19c-43e9-9c7c-33a4f2b65dbd
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"99b0735d-a19c-43e9-9c7c-33a4f2b65dbd","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"cc779c8f-e390-4b2c-b7ba-1804d7e95298"}'
  presentation_locale: vi-VN
---
Vòng lặp OKI NUNU "người chăm sóc cá nhân hóa" theo lệnh Ken 2026-12-16 13:24-13:25: làm đúng 30 vòng cho tính năng này. Yêu cầu gốc của Ken: cá nhân hóa; chủ yếu nhắc mấy việc nhỏ nhặt không phải TKB như skincare, uống thuốc, uống nước; hiện lên như một người quan tâm/chăm sóc; hiện thông báo; tone giọng và cách nói chuyện thay đổi tùy người dùng chat với nó; nó sẽ nhắc và người dùng phải vào app trả lời đã thực hiện chưa; tone thay đổi dần để hợp với người dùng; kết hợp AI phản tư.

Đếm vòng: file ~/workspace/goals/oki-nunu-time-management-app/hidden_files/care-companion-rounds.md là sổ đếm duy nhất. Đầu mỗi vòng đọc sổ: vòng hiện tại = số vòng đã hoàn tất + 1. Nếu đã đủ 30 vòng hoàn tất thì tự tắt job này bằng cron.update enabled=false và báo Telegram kết thúc, không làm thêm. Vòng chỉ tính khi có kết quả thật (implement+test+commit/push, hoặc backlog phản tư có lý do chặn rõ ràng); timeout/WIP không tính, vòng sau tiếp nối không làm trùng. Ghi sổ mỗi vòng: số vòng, hướng con, AI đã phản tư, commit, test số thật.

Mỗi vòng một hướng con khác nhau xoay vòng: data model việc chăm sóc, lịch nhắc/thông báo, vào app trả lời đã làm/chưa/để sau, chat với NUNU, học tone local (xưng hô, độ dài, emoji, mức quan tâm, thích/không thích), cá nhân hóa theo thói quen trả lời, chống spam/guilt, an toàn uống thuốc, onboarding chọn việc chăm sóc, INSIGHTS chăm sóc, accessibility, backup/migration, hiệu năng, v.v. Đọc ~/memory/topics/oki-nunu.md + file thiết kế care-companion-design-2026-12-16.md nếu có + backlog phản tư mới nhất trước khi sửa. VM source ~/workspace/time-app, Flutter ~/workspace/flutter-sdk.

Phản tư đa AI mỗi vòng: ít nhất 2 AI khác nhau, TRỪ Claude, xoay ChatGPT/Gemini/Grok/DeepSeek/Perplexity/Copilot/Qwen, text-only không ảnh/file, qua Chrome của Ken (device browser, reuse tab, đóng tab sau; không cloud cho tài khoản Ken). Đăng nhập AI được chọn Google npctruc@gmail.com theo cấp phép Ken; đòi mật khẩu/xác minh mà Chrome chưa có phiên thì dừng bước đó, ghi nợ phản tư vòng sau hỏi bù, không đoán mật khẩu, không ghi hết phiên khi Chrome chưa khả dụng. Yu phản biện lại, chốt khả thi rồi implement.

Invariants: đúng 4 tab NOW/TODAY/INSIGHTS/SETTINGS; local-first, không tài khoản/cloud AI/ads/tracker/upload ẩn; không chatbot generic; NUNU hideable + reduced motion; không auto-start tracking; không guilt/punish/streak penalty; thông báo không spam, có giờ yên lặng/tắt được; uống thuốc chỉ nhắc theo lịch người dùng đặt, không tư vấn y tế/liều. Ưu tiên đồ có sẵn/GitHub trước khi tự build, ghi đã xét gì. Không GitHub Actions build, không tiêu tiền, không tự phát hành release trừ Ken duyệt.

Phối hợp: nếu git tree có WIP của vòng khác/job khác đang chạy thì không sửa chồng, chỉ phản tư/backlog vòng này và ghi rõ. Mỗi vòng: analyze + full suite khi khả thi, commit+push private repo npctruc/oki-nunu, báo Telegram format OKI (✅/🚨 + bar + đúng 30 dấu =) gồm vòng X/30, hướng, AI đã phản tư, đã sửa gì, test số thật. Helper Telegram: python3 ~/workspace/custom-connectors/custom.telegram/bin/send_message.py --chat-id 7047712345 --text-stdin, phải in sent; nếu Ken đang ngưng báo tiến độ thì tôn trọng ngưng đó.
