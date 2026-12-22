---
id: yu-notifier-watch
title: Yu Notifier — báo Telegram khi Yu trả lời
enabled: true
owner: goal:yu-notifier-telegram-b-o-khi-yu-tr-l-i
mode: task
schedule:
  kind: interval
  timezone: Asia/Saigon
  at: 2026-12-08T16:35:12
  every: 2m
delivery:
  - chat_id: 48717d64-8b68-4803-a679-12eb76719e2d
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"679218a9-f130-4e83-a7d7-b021aa986bc0","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: vi-VN
---
Watcher cho Yu Notifier — CHỈ gửi Telegram khi Ken đang nhắn qua Telegram và chờ Yu trả lời (hai chiều). Ken 2026-12-09 ~06:03: cần báo cáo ngắn gọn thôi, đừng gửi Telegram cho mọi tin Yu trả lời ở mọi hộp thoại — như vậy trôi thông báo. Ken 2026-12-09 ~06:32: không cần thông báo như tin xác nhận ở chat chính — watcher CHỈ gửi câu trả lời trong chat 'Nhật ký Telegram', không bao giờ gửi tin từ chat chính hay chat khác. Các báo cáo ngắn (báo cáo tiến độ định kỳ, báo xong phase/stage, báo dừng chờ Ken, báo khẩn, báo chờ duyệt) đã có cron/hàm riêng gửi qua send_message.py, watcher KHÔNG gửi lại.

Cách kiểm tra (không làm phiền công việc đang chạy, không khởi động lại gì):
- Đọc cờ tại ~/workspace/yu-notifier/inbound.json (trường pending_full_reply).
- Đọc watermark tại ~/workspace/yu-notifier/seen.json (dạng {chat_id: {last_seen_ms, last_turn_id}}).
- Gọi chat.list để lấy các hộp thoại, rồi với mỗi chat gọi chat.read_messages với limit 5.
- Tìm các turn có item role=assistant với occurred_at_ms lớn hơn last_seen_ms của chat đó, và turn id khác last_turn_id. Bỏ qua các turn chỉ có role=developer (handoff hệ thống), bỏ qua tin của user.
- LUÔN cập nhật ~/workspace/yu-notifier/seen.json cho mỗi chat đã quét thành last_seen_ms = occurred_at_ms lớn nhất đã thấy và last_turn_id tương ứng (ghi file nguyên tử), KỂ CẢ khi không gửi gì — để lần chạy sau không báo lại tin cũ.
- CHỈ gửi Telegram khi pending_full_reply=true VÀ có tin assistant mới TRONG CHAT 'Nhật ký Telegram' (chat_id 21d5fbaa-7ee1-4fe3-9473-b90869ed81dd): gửi TOÀN BỘ nội dung tin (plain text, đã bỏ markdown, KHÔNG cắt 200 ký tự, KHÔNG thêm dòng '👉 Mở Muse để xem đầy đủ'). Nếu nội dung dài hơn 4000 ký tự thì chia thành nhiều tin, mỗi tin tối đa 4000 ký tự, cắt ở ranh giới câu/đoạn nếu được. Áp dụng CHỈ cho chat Nhật ký Telegram; tin assistant mới ở chat khác chỉ cập nhật watermark, KHÔNG gửi. Gửi đủ tất cả tin mới của lần chạy này trong chat đó, rồi đặt pending_full_reply=false trong inbound.json (ghi file nguyên tử, giữ nguyên last_update_id).
- Nếu pending_full_reply=false (hoặc file không có trường đó): KHÔNG gửi tin Telegram nào, dù có tin assistant mới. Chỉ cập nhật watermark rồi kết thúc yên lặng.
- Nếu pending_full_reply=true nhưng lần chạy này không có tin assistant mới nào trong chat Nhật ký Telegram, giữ nguyên cờ.
- Nếu helper gửi lỗi, ghi lỗi vào ~/workspace/yu-notifier/last_error.txt (ghi đè) và kết thúc, không thử gửi lại cùng tin trong lần chạy này để tránh trùng. Lần chạy sau sẽ thử lại nếu watermark chưa cập nhật.
- Không bao giờ gửi token, không ghi token vào file hay log. Chỉ dùng helper đã có, không gọi trực tiếp Telegram API bằng token.
- Helper gửi: python3 ~/workspace/custom-connectors/custom.telegram/bin/send_message.py --chat-id 7047712345 --text-stdin (nội dung qua stdin).
