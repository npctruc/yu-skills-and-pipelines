---
id: telegram-shop-bot-progress-check
title: Bot Telegram bán hàng — báo tiến độ 5 phút
enabled: false
mode: task
schedule:
  kind: interval
  timezone: Asia/Saigon
  at: 2026-12-08T17:09:12
  every: 2m
timeout_secs: 300
delivery:
  - chat_id: 2e0b97b9-ce85-41d8-89b6-0f6c67c5edf1
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"2e0b97b9-ce85-41d8-89b6-0f6c67c5edf1","origin_provider":"main","chat_kind":"direct","provider":"main","event_kind":"message","require_mention":false,"device_id":"cc779c8f-e390-4b2c-b7ba-1804d7e95298"}'
  presentation_locale: vi-VN
---
Báo cáo tiến độ build bot Telegram bán hàng (Ken AI Store) cho Ken qua CHÍNH BOT BÁN HÀNG (@sieuthi_ai_bot) — chỉ gửi khi tiến độ NHÍCH LÊN ít nhất 1% so với lần báo trước, cho tới khi build xong và đã báo cáo cuối. Không báo theo giờ cố định nữa.

Bối cảnh: bot bán hàng Telegram (@sieuthi_ai_bot) đang được một subagent build trong ~/workspace/sieuthiai-resell/ken-ai-store/ (subagent id 2bff6ba2-387c-4b75-b0ef-04e8df96d095, backend/bot.js chạy độc lập, dùng chung DB/logic với web). Token bot shop đã nối và kiểm tra live ok (connector custom.telegram-shop-bot). Web chưa deploy, chỉ làm bot trước. Lần báo gần nhất: 70% (gửi tay lúc 17:07, 2026-12-08).

Watermark: ~/workspace/sieuthiai-resell/telegram-bot-progress.json chứa last_reported_percent. Đọc nó đầu mỗi lần chạy.

Mỗi lần chạy (mỗi 2 phút):
1. Kiểm tra trạng thái thật, không đoán: `subagent.list` xem subagent 2bff6ba2 còn chạy hay đã xong; kiểm tra file trong ~/workspace/sieuthiai-resell/ken-ai-store (backend/bot.js, backend/telegram-bot.js, backend/shop-core.js, migration 009, test đã chạy chưa, git log có commit bot mới chưa, đã push lên repo ken-ai-ecosystem chưa).
2. Ước lượng % hoàn thành một cách trung thực kèm căn cứ, làm tròn số nguyên. Không bao giờ báo 100% khi chưa push + chưa báo cáo cuối cho Ken trong chat side "Tạo website resell bằng API Sieuthiai".
3. So với last_reported_percent trong watermark:
   - Nếu % mới lớn hơn ít nhất 1: gửi 1 tin tiến độ qua bot bán hàng (printf '%s' "<nội dung>" | python3 ~/workspace/custom-connectors/custom.telegram-shop-bot/bin/send_message.py --chat-id 7047712345 --text-stdin), rồi cập nhật watermark thành % mới. Nội dung ngắn gọn, tiếng Việt, đúng format: dòng đầu là tên việc, rồi "Đã làm:" (gạch đầu dòng ngắn), "Chưa làm:" (gạch đầu dòng ngắn), và % hoàn thành Ở CUỐI tin nhắn. Tiêu đề tin: "🤖 Bot Telegram bán hàng — tiến độ".
   - Nếu % mới bằng hoặc thấp hơn lần trước: KHÔNG gửi tin nào, không cập nhật watermark, kết thúc lần chạy im lặng.
4. Nếu gửi qua bot bán hàng thất bại vì Ken chưa bấm /start cho @sieuthi_ai_bot (lỗi 403 bot was blocked / 400 chat not found): gửi tin đó qua bot Yu Notifier thay thế (printf '%s' "<nội dung>" | python3 ~/workspace/custom-connectors/custom.telegram/bin/send_message.py --chat-id 7047712345 --text-stdin) và thêm 1 dòng cuối tin nhắn nhờ Ken bấm /start cho @sieuthi_ai_bot để các lần sau báo qua bot bán hàng. Không bao giờ gửi trùng cả 2 bot trong cùng 1 lần chạy. Vẫn cập nhật watermark sau khi gửi thành công qua bot thay thế.
5. Nếu phát hiện build đã hoàn tất (subagent done VÀ commit bot đã push lên github.com/npctruc/ken-ai-ecosystem VÀ báo cáo cuối đã được gửi cho Ken trong chat side): gửi 1 tin cuối qua bot bán hàng "100% — đã xong, xem báo cáo trong chat", cập nhật watermark thành 100, rồi tự tắt lịch này bằng cron.update id telegram-shop-bot-progress-check enabled:false, và không gửi thêm tin nào nữa.
6. Nếu subagent báo failed/interrupted hoặc không thấy hoạt động mới trong 15 phút: gửi 1 tin báo "đang chững lại, Yu sẽ kiểm tra" (kể cả khi % không tăng, đây là ngoại lệ duy nhất được gửi khi % không nhích), rồi thôi.

Kết quả chạy (chat reply): nếu có gửi tin thì 1 dòng ngắn tóm tắt % vừa gửi; nếu không gửi thì không cần báo gì thêm.
