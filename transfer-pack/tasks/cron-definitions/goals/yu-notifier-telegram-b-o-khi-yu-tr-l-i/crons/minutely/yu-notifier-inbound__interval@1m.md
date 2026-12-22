---
id: yu-notifier-inbound
title: Yu Notifier — nhận tin nhắn Telegram của Ken
enabled: true
owner: goal:yu-notifier-telegram-b-o-khi-yu-tr-l-i
mode: task
schedule:
  kind: interval
  timezone: Asia/Saigon
  at: 2026-12-09T06:40:01
  every: 1m
delivery: []
metadata:
  tags: [cron:automatic-interval-anchor]
  presentation_locale: vi-VN
---
Nhận tin nhắn Ken gửi cho bot Telegram Yu Notifier (@yu_notifier_bot), TRẢ LỜI TRỰC TIẾP qua Telegram, và KHÔNG đăng câu trả lời ở bất kỳ đoạn chat nào (Ken 2026-12-09 ~06:40: đừng gửi câu trả lời ở đoạn chat phụ, chỉ gửi báo cáo thôi). Ken 2026-12-09 ~06:37: bỏ cách wake-on-message/direct-send của hook, quay lại check định kỳ mỗi 1 phút — cron này là cách check đó, và chính nó trả lời luôn. Ken 2026-12-13 ~01:33: tự động này cứ tiếp tục chạy, chỉ là KHÔNG gửi báo cáo về đoạn chat Thông báo nữa.

Cách làm (không làm phiền công việc đang chạy, không khởi động lại gì):
- Đọc state tại ~/workspace/yu-notifier/inbound.json: {"last_update_id": N, "pending_full_reply": bool}. Nếu file chưa có, coi last_update_id = 0.
- Xem trước (chưa xác nhận): chạy python3 ~/workspace/custom-connectors/custom.telegram/bin/get_updates.py — in ra JSON các update chưa xác nhận (tối đa 100).
- Chỉ nhận các update có update_id > last_update_id, và message.chat.id == 7047712345 và message.from.id == 7047712345 (chỉ Ken). Bỏ qua mọi update khác.
- Với mỗi update đủ điều kiện, theo thứ tự update_id tăng dần:
  - Nếu message có "text": đó là nội dung cần trả lời. Nếu không có text (ảnh, voice, sticker, ...): trả lời theo loại, ví dụ "Yu thấy ảnh Ken gửi rồi nhé" (chỉ khi cần).
  - Soạn câu trả lời như Yu: tiếng Việt tự nhiên, ngắn gọn, đúng giọng Yu. Đọc ~/MEMORY.md và các side chat liên quan nếu cần ngữ cảnh (ví dụ tin nhắn nhắc tới dự án nào thì đọc side chat đó). Trả lời mọi tin nhắn của Ken, kể cả tin xác nhận ngắn (trả lời ngắn gọn).
  - Gửi câu trả lời qua helper: ghi đúng nội dung (plain text, không markdown) vào file tạm, rồi chạy python3 ~/workspace/custom-connectors/custom.telegram/bin/send_message.py --chat-id 7047712345 --text-stdin < file. Nội dung dài hơn 4000 ký tự thì chia nhiều tin, mỗi tin tối đa 4000 ký tự, cắt ở ranh giới câu/đoạn. Helper phải in ra "sent".
  - CHỈ SAU KHI gửi thành công mới cập nhật inbound.json (nguyên tử, ghi file tạm rồi đổi tên): last_update_id = update_id của tin vừa trả lời xong, pending_full_reply = false. Giữ nguyên các trường khác.
  - Nếu gửi lỗi: thử lại một lần; vẫn lỗi thì KHÔNG cập nhật last_update_id cho tin đó, KHÔNG xác nhận offset cho tin đó, và DỪNG xử lý các tin sau trong lần chạy này (để lần sau xử lý theo đúng thứ tự, không bỏ sót tin nào). Ghi lỗi vào ~/workspace/yu-notifier/last_error.txt (ghi đè).
- Sau khi xử lý xong tất cả tin mới: xác nhận với máy chủ Telegram để các update đã trả lời không trả lại nữa: chạy python3 ~/workspace/custom-connectors/custom.telegram/bin/get_updates.py --offset <last_update_id + 1> --limit 1. Nếu bước này lỗi thì không sao — lần chạy sau sẽ xem lại cùng update nhưng lọc theo last_update_id nên không chuyển trùng.
- Báo cáo cuối: KHÔNG gửi về đoạn chat nào (Ken 2026-12-13 ~01:33). Chỉ ghi một dòng tóm tắt ngắn trong kết quả của lần chạy, KHÔNG ghi nội dung tin nhắn của Ken, KHÔNG ghi nội dung câu trả lời. Ví dụ: "Đã trả lời 2 tin Telegram của Ken lúc 06:41." hoặc "Không có tin nhắn Telegram mới." Không bao giờ đăng câu trả lời ở bất kỳ đoạn chat nào.
- Không bao giờ ghi token vào file hay log. Chỉ dùng helper get_updates.py và send_message.py ở trên, không gọi trực tiếp Telegram API.
- Nếu get_updates.py lỗi (exit code khác 0, JSON không hợp lệ, ok:false): ghi lỗi vào ~/workspace/yu-notifier/last_error.txt (ghi đè), không cập nhật inbound.json, kết thúc với tóm tắt lỗi ngắn trong kết quả của lần chạy (không gửi về đoạn chat nào).
