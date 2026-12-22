---
id: messenger-retest-1715
title: Messenger — test lại 1 tin sau thời gian yên lặng
enabled: true
owner: goal:ken-ai-store-resell-shop
mode: task
schedule:
  kind: runonce
  timezone: Asia/Saigon
  at: 2026-12-09T17:15:00
delivery:
  - chat_id: 2e0b97b9-ce85-41d8-89b6-0f6c67c5edf1
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"2e0b97b9-ce85-41d8-89b6-0f6c67c5edf1","origin_provider":"main","chat_kind":"direct","provider":"main","event_kind":"message","require_mention":false,"device_id":"cc779c8f-e390-4b2c-b7ba-1804d7e95298"}'
  presentation_locale: vi-VN
---
Bối cảnh: Bot Messenger Page Siêu Thị AI bị hạn chế gửi tin ngắt quãng (Meta code 10 / subcode 1893063). Lúc 16:02 ngày 09/12/2026 bot trả lời được ~6 tin liên tiếp (token vẫn tốt), rồi từ 16:03 lại bị chặn — log server có thêm 4 dòng send failed 1893063 mới. Mẫu hình: sau thời gian yên lặng bot gửi được vài tin rồi lại bị chặn khi nhắn dồn dập. Tunnel Cloudflare hiện Healthy. Ken đang thức và có thể tự test, nên lần chạy này CHỈ gửi đúng 1 tin, tuyệt đối không nhắn thêm.

Việc của lần chạy duy nhất này:
1. Gọi browser.windows list trước. Nếu có cửa sổ Messenger đang mở ở https://www.messenger.com/t/sieuthiaishop thì dùng lại đúng tab đó; nếu không còn thì mở tab mới trên trình duyệt DEVICE (Chrome của Ken) ở URL đó. KHÔNG dùng cloud browser. Nếu trang hiện ra là trang đăng nhập thì DỪNG và báo 'Chrome chưa đăng nhập Messenger' — KHÔNG đăng nhập lại, KHÔNG bấm Login with Google, KHÔNG nhập mật khẩu, KHÔNG dùng thẻ đăng nhập.
2. Gửi đúng MỘT tin nhắn 'Chào shop' rồi đợi tối đa 60 giây xem bot có trả lời không. Ghi lại nguyên văn câu trả lời hoặc 'không trả lời'.
3. Nếu mở cửa sổ MỚI thì đóng nó ngay sau khi xong; nếu dùng lại cửa sổ đã có thì ĐỂ NGUYÊN.
4. Báo kết quả về chat này: nếu bot TRẢ LỜI thì ghi rõ 'HẾT HẠN CHẾ (tạm thời) — bot đã trả lời lại' + nguyên văn câu trả lời, và DỪNG Ở ĐÓ — không làm thêm test nào trong lần chạy này (để tránh nhắn dồn dập lại kích hoạt hạn chế); nếu KHÔNG trả lời thì ghi rõ 'VẪN BỊ HẠN CHẾ' + giờ test. Không gửi thêm tin nào khác, không bấm nút thanh toán/quản trị, không chuyển tiền.
