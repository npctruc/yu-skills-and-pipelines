---
id: yu-notifier-inbound
title: Yu Notifier — nhận tin nhắn Telegram của Ken
enabled: false
owner: goal:yu-notifier-telegram-b-o-khi-yu-tr-l-i
mode: task
schedule:
  kind: interval
  timezone: Asia/Saigon
  at: 2026-12-08T17:47:12
  every: 2m
delivery:
  - chat_id: 679218a9-f130-4e83-a7d7-b021aa986bc0
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"679218a9-f130-4e83-a7d7-b021aa986bc0","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"cc779c8f-e390-4b2c-b7ba-1804d7e95298"}'
  presentation_locale: vi-VN
---
Nhận tin nhắn Ken gửi cho bot Telegram Yu Notifier (@yu_notifier_bot) và chuyển nguyên văn về Main chat để Yu trả lời; Yu trả lời xong, cron yu-notifier-watch sẽ gửi toàn bộ câu trả lời lại cho Ken qua bot.

Cách kiểm tra (không làm phiền công việc đang chạy, không khởi động lại gì):
- Đọc state tại ~/workspace/yu-notifier/inbound.json: {"last_update_id": N, "pending_full_reply": bool}. Nếu file chưa có, coi last_update_id = 0.
- Xem trước (chưa xác nhận): chạy python3 ~/workspace/custom-connectors/custom.telegram/bin/get_updates.py — in ra JSON các update chưa xác nhận (tối đa 100).
- Chỉ nhận các update có update_id > last_update_id, và message.chat.id == 7047712345 và message.from.id == 7047712345 (chỉ Ken). Bỏ qua mọi update khác (chat khác, tin của bot, callback, v.v.).
- Với mỗi update đủ điều kiện, theo thứ tự update_id tăng dần:
  - Nếu message có "text": chuyển nguyên văn text đó.
  - Nếu không có text (ảnh, voice, sticker, ...): chuyển một dòng mô tả loại, ví dụ "[Ken gửi ảnh qua Telegram]", "[Ken gửi voice qua Telegram]".
  - Ghi nhớ update_id lớn nhất đã xử lý.
- Nếu không có tin mới đủ điều kiện: kết thúc yên lặng — báo cáo cuối chỉ ghi đúng một dòng "Không có tin nhắn Telegram mới." và không chạm vào state file.
- Nếu có tin mới:
  - Cập nhật ~/workspace/yu-notifier/inbound.json một cách nguyên tử (ghi file tạm rồi đổi tên): last_update_id = update_id lớn nhất đã xử lý, pending_full_reply = true. Giữ nguyên các trường khác nếu có.
  - Sau đó xác nhận với máy chủ Telegram để các update đó không trả lại nữa: chạy python3 ~/workspace/custom-connectors/custom.telegram/bin/get_updates.py --offset <last_update_id + 1> --limit 1. Nếu bước xác nhận này lỗi thì không sao — lần chạy sau sẽ xem lại cùng update nhưng lọc theo last_update_id trong file nên không chuyển trùng.
  - Báo cáo cuối (được chuyển về Main chat), mỗi tin mới một khối, theo thứ tự cũ tới mới:
    Ken nhắn qua Telegram (@yu_notifier_bot) lúc HH:MM DD/MM (giờ Asia/Saigon):
    <nội dung nguyên văn, đầy đủ, không cắt ngắn, không tóm tắt>
    Giữ nguyên cách Ken viết, kể cả lỗi chính tả. Không tự trả lời thay Yu, không tự làm gì với nội dung tin.
- Không bao giờ gửi tin Telegram nào từ job này (chiều gửi đi là việc của cron yu-notifier-watch). Không bao giờ ghi token vào file hay log. Chỉ dùng helper get_updates.py ở trên, không gọi trực tiếp Telegram API.
- Nếu get_updates.py lỗi (exit code khác 0, JSON không hợp lệ, ok:false): ghi lỗi vào ~/workspace/yu-notifier/last_error.txt (ghi đè), không cập nhật inbound.json, kết thúc với báo cáo lỗi ngắn.
