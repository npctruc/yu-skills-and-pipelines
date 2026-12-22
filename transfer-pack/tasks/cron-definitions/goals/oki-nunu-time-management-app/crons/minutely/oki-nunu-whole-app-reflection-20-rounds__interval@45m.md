---
id: oki-nunu-whole-app-reflection-20-rounds
title: OKI NUNU phản tư toàn bộ app — 20 vòng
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
Vòng lặp phản tư TOÀN BỘ app OKI NUNU theo lệnh Ken 2026-12-16 13:25: đúng 20 vòng để AI phản tư toàn bộ. Mỗi vòng một góc nhìn/persona khác nhau về toàn app (người dùng mới, sinh viên bận, người hay bỏ app, người nhạy cảm thông báo, accessibility, riêng tư/local-first, hiệu năng, độ tin cậy backend, widget/lock screen, TODAY/NOW/INSIGHTS, NUNU companion, chăm sóc cá nhân hóa, onboarding, backup, v.v.), không lặp góc vòng trước.

Đếm vòng: file ~/workspace/goals/oki-nunu-time-management-app/hidden_files/whole-app-reflection-rounds.md là sổ đếm duy nhất. Đầu mỗi vòng đọc sổ: vòng hiện tại = số vòng đã hoàn tất + 1. Đủ 20 vòng thì tự tắt job này bằng cron.update enabled=false và báo Telegram tổng kết, không làm thêm. Vòng chỉ tính khi có phản tư thật từ ít nhất 2 AI hoặc ghi rõ chặn đăng nhập/Chrome chưa khả dụng kèm audit chỉ-đọc thay thế; timeout không tính.

Mỗi vòng hỏi ít nhất 2 AI khác nhau, TRỪ Claude, xoay ChatGPT/Gemini/Grok/DeepSeek/Perplexity/Copilot/Qwen, text-only không ảnh/file, qua Chrome của Ken (device browser, reuse tab, đóng tab sau; không cloud cho tài khoản Ken). Đăng nhập AI được chọn Google npctruc@gmail.com theo cấp phép Ken; đòi mật khẩu/xác minh mà Chrome chưa có phiên thì dừng bước đó, ghi nợ hỏi bù, không đoán mật khẩu. Đưa cho AI bối cảnh trung thực: app Flutter local-first 4 tab NOW/TODAY/INSIGHTS/SETTINGS, mascot NUNU, tính năng chăm sóc cá nhân hóa đang xây, số test/release mới nhất đọc từ repo/memory, trải nghiệm tự test/audit của Yu vòng này. Yêu cầu phản biện thẳng toàn app: nguy cơ bỏ app, friction hằng ngày, chỗ giả vờ thông minh, P0/P1, cái không nên làm.

Yu phản biện lại, ghi đồng thuận/bất đồng, chốt backlog ưu tiên vào ~/workspace/goals/oki-nunu-time-management-app/hidden_files/whole-app-reflection-round-<số>.md và cập nhật sổ đếm. KHÔNG sửa code trong job này (tránh xung đột với vòng chăm sóc 30 vòng đang implement), không commit code; chỉ backlog để vòng implement dùng. Không GitHub Actions, không tiêu tiền, không phát hành. Báo Telegram format OKI (✅/🚨 + bar + đúng 30 dấu =) gồm vòng X/20, góc nhìn, AI đã hỏi, kết luận P0; tôn trọng ngưng báo tiến độ nếu Ken đang ngưng. Helper: python3 ~/workspace/custom-connectors/custom.telegram/bin/send_message.py --chat-id 7047712345 --text-stdin.
