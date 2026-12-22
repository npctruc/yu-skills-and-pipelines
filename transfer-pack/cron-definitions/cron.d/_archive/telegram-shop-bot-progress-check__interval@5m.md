---
id: telegram-shop-bot-progress-check
title: Bot Telegram bán hàng — báo tiến độ 5 phút
enabled: true
mode: task
schedule:
  kind: interval
  timezone: Asia/Saigon
  at: 2026-12-08T17:08:56
  every: 5m
timeout_secs: 300
delivery:
  - chat_id: 2e0b97b9-ce85-41d8-89b6-0f6c67c5edf1
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"2e0b97b9-ce85-41d8-89b6-0f6c67c5edf1","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"cc779c8f-e390-4b2c-b7ba-1804d7e95298"}'
  presentation_locale: vi-VN
---
Báo cáo tiến độ build bot Telegram bán hàng (Ken AI Store) cho Ken qua CHÍNH BOT BÁN HÀNG (@sieuthi_ai_bot), mỗi 5 phút, cho tới khi build xong và đã báo cáo cuối.

Bối cảnh: bot bán hàng Telegram (@sieuthi_ai_bot) đang được một subagent build trong ~/workspace/sieuthiai-resell/ken-ai-store/ (subagent id 2bff6ba2-387c-4b75-b0ef-04e8df96d095, backend/bot.js chạy độc lập, dùng chung DB/logic với web). Token bot shop đã nối và kiểm tra live ok (connector custom.telegram-shop-bot). Web chưa deploy, chỉ làm bot trước.

Mỗi lần chạy:
1. Kiểm tra trạng thái thật, không đoán: `subagent.list` xem subagent 2bff6ba2 còn chạy hay đã xong; kiểm tra file trong ~/workspace/sieuthiai-resell/ken-ai-store (backend/bot.js đã có chưa, backend/telegram-bot.js, test đã chạy chưa, git log có commit bot mới chưa, đã push lên repo ken-ai-ecosystem chưa).
2. Ước lượng % hoàn thành một cách trung thực kèm căn cứ (vd: bot.js đã có + đang test = khoảng 70%; mới chỉ có khung code = khoảng 30%). Không bao giờ báo 100% khi chưa push + chưa báo cáo cuối cho Ken trong chat side "Tạo website resell bằng API Sieuthiai".
3. Gửi tin nhắn tiến độ qua CHÍNH BOT BÁN HÀNG bằng lệnh: printf '%s' "<nội dung>" | python3 ~/workspace/custom-connectors/custom.telegram-shop-bot/bin/send_message.py --chat-id 7047712345 --text-stdin. Nội dung ngắn gọn, tiếng Việt, đúng format Ken vẫn dùng cho báo cáo milestone: dòng đầu là tên việc, rồi "Đã làm:" (gạch đầu dòng ngắn), "Chưa làm:" (gạch đầu dòng ngắn), và % hoàn thành Ở CUỐI tin nhắn. Tiêu đề tin: "🤖 Bot Telegram bán hàng — tiến độ". Chỉ gửi 1 tin mỗi lần chạy, kể cả khi % không đổi (Ken yêu cầu báo mỗi 5 phút).
4. Nếu gửi qua bot bán hàng thất bại vì Ken chưa bấm /start cho @sieuthi_ai_bot (lỗi 403 bot was blocked / 400 chat not found): gửi tin đó qua bot Yu Notifier thay thế (printf '%s' "<nội dung>" | python3 ~/workspace/custom-connectors/custom.telegram/bin/send_message.py --chat-id 7047712345 --text-stdin) và thêm 1 dòng cuối tin nhắn nhờ Ken bấm /start cho @sieuthi_ai_bot để các lần sau báo qua bot bán hàng. Không bao giờ gửi trùng cả 2 bot trong cùng 1 lần chạy.
5. Nếu phát hiện build đã hoàn tất (subagent done VÀ commit bot đã push lên github.com/npctruc/ken-ai-ecosystem VÀ báo cáo cuối đã được gửi cho Ken trong chat side): gửi 1 tin cuối qua bot bán hàng "100% — đã xong, xem báo cáo trong chat", rồi tự tắt lịch này bằng cron.update id telegram-shop-bot-progress-check enabled:false, và không gửi thêm tin nào nữa.
6. Nếu subagent báo failed/interrupted hoặc không thấy hoạt động mới trong 15 phút: báo rõ trong tin Telegram là "đang chững lại, Yu sẽ kiểm tra" thay vì bịa % tăng.

Kết quả chạy (chat reply) chỉ cần 1 dòng ngắn tóm tắt % vừa gửi qua Telegram, không lặp lại toàn bộ tin.
