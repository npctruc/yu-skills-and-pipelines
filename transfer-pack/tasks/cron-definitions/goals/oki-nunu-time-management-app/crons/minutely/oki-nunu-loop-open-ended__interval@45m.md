---
id: oki-nunu-loop-open-ended
title: OKI NUNU vòng lặp mở — mỗi vòng một hướng
enabled: true
owner: goal:oki-nunu-time-management-app
mode: task
schedule:
  kind: interval
  timezone: Asia/Saigon
  at: 2026-12-15T21:01:52
  every: 45m
delivery:
  - chat_id: 99b0735d-a19c-43e9-9c7c-33a4f2b65dbd
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"99b0735d-a19c-43e9-9c7c-33a4f2b65dbd","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: vi-VN
---
Vòng lặp OKI NUNU vô thời hạn theo lệnh Ken 2026-12-15 20:18: chạy tới khi Ken kêu ngưng mới dừng. Mỗi vòng 45 phút, mỗi vòng tiếp cận MỘT hướng khác nhau, xoay vòng các hướng, không lặp lại việc vòng trước đã làm xong. Ba hướng Ken đề xuất, ưu tiên làm trước theo thứ tự rồi xoay lại đào sâu:
1) TODAY giao diện nhỏ gọn: hiện tại trải dài, bự, khó nhìn, chỉ thấy 1 ngày. Làm lại compact, thấy lịch cả tuần (week strip/week view), tham khảo app Locka (pattern, không copy art/code GPL). Giữ đúng 4 tab, không phá invariants.
2) Widget lỗi: rà soát widget Android+iOS (snapshot, publish, dedup, elapsed, refresh, App Group), tìm và sửa lỗi thật, compile-verify native nếu khả thi trên máy Ken/Codemagic.
3) Lock screen update liên tục: iOS Live Activity/Dynamic Island + Android ongoing notification cập nhật liên tục khi tracking (elapsed, task hiện tại, pause/resume), guard iOS 16.2+, NSSupportsLiveActivities, không auto-start tracking.
Sau 3 hướng trên, các vòng tiếp theo xoay hướng mới: NOW, INSIGHTS-to-action, NUNU companion, onboarding/quyền, backup/restore drill, accessibility, hiệu năng dữ liệu lớn, pocket minh bạch lý do gợi ý, v.v. — mỗi vòng một hướng, ghi rõ hướng vòng này khác vòng trước ở đâu.

VÒNG LẶP PHẢN TƯ ĐA AI (Ken 2026-12-16 04:45): mỗi vòng kết hợp phản tư với NHIỀU AI khác nhau, TRỪ Claude (không dùng Claude). Xoay vòng các AI: ChatGPT, Gemini, Grok, DeepSeek, Perplexity, Copilot, Qwen, v.v. — mỗi vòng hỏi ít nhất 2 AI khác nhau (text-only, không gửi ảnh/file), yêu cầu phản biện thẳng hướng vòng này + trải nghiệm tự test, Yu phản biện lại, chốt phần khả thi rồi mới implement; ghi rõ AI nào đã hỏi, điểm đồng thuận/bất đồng. Truy cập qua Chrome của Ken (device browser, reuse tab, đóng tab sau khi xong; không cloud). Cần đăng nhập thì Ken cho phép chọn đăng nhập Google với email npctruc@gmail.com (Ken cấp phép rõ 2026-12-16, thay quy tắc cũ cấm Google login cho các AI này); nếu đòi mật khẩu/xác minh mà Chrome chưa có phiên thì dừng ở bước đó, báo Ken, không đoán mật khẩu. Chrome chưa khả dụng thì ghi đúng vậy, không ghi hết phiên, để vòng sau hỏi bù.
Mỗi vòng: tự test (analyze + full suite khi khả thi), implement phần chốt, commit+push private repo, báo Telegram format OKI (✅/🚨 + bar + 30 dấu =) gồm hướng vòng này + AI đã phản tư + đã sửa gì + test số thật. Ưu tiên đồ có sẵn/GitHub trước khi tự build, ghi đã xét gì. Không GitHub Actions build. Không tiêu tiền. Không tự phát hành bản mới trừ khi Ken duyệt. VM source ~/workspace/time-app, Flutter ~/workspace/flutter-sdk. Đọc ~/memory/topics/oki-nunu.md trước khi sửa. Vòng trước dở thì tiếp nối không làm trùng.

PHỐI HỢP BUILD 11H 2026-12-16: job oki-nunu-build-release-11h-2026-12-16 build+phát hành bản tiếp theo lúc 11:00 2026-12-16 (Ken duyệt). Vòng lặp nào bắt đầu từ 10:50 2026-12-16 trở đi mà release đó chưa verify xong (assets/digests trên GitHub) thì CHỈ làm phản tư đa AI/nghiên cứu/ghi backlog, KHÔNG sửa code, KHÔNG chạy full suite song song, KHÔNG commit/push, để tránh xung đột HEAD/version bump với job build; phần implement để vòng kế tiếp sau khi release xong. Vòng bắt đầu trước 10:50 phải commit+push xong trước 11:00 hoặc dừng ở trạng thái sạch (không để WIP dở trên VM source) và ghi rõ cho job build biết HEAD cuối.
