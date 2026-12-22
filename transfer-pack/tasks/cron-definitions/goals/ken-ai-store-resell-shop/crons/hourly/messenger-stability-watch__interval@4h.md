---
id: messenger-stability-watch
title: Theo dõi ổn định Messenger
enabled: false
owner: goal:ken-ai-store-resell-shop
mode: task
schedule:
  kind: interval
  timezone: Asia/Saigon
  at: 2026-12-11T21:49:00
  every: 4h
delivery:
  - chat_id: 2e0b97b9-ce85-41d8-89b6-0f6c67c5edf1
metadata:
  originating_chat_context_json: '{"chat_id":"2e0b97b9-ce85-41d8-89b6-0f6c67c5edf1","origin_provider":"main","chat_kind":"direct","provider":"main","event_kind":"message","require_mention":false,"device_id":"cc779c8f-e390-4b2c-b7ba-1804d7e95298"}'
  presentation_locale: vi-VN
---
Theo dõi ổn định bot Messenger (Ken dặn 11/12: fix liên tục tới khi ổn định). Mỗi lần chạy: mở https://www.messenger.com/t/sieuthiaishop trên Chrome của Ken (device browser, đã đăng nhập sẵn Messenger; KHÔNG đăng nhập lại, KHÔNG dùng Login with Google, KHÔNG nhập mật khẩu). Nếu hiện trang đăng nhập hoặc Chrome không kết nối được thì DỪNG, đóng tab, không báo cáo gì — chờ lần chạy sau. Đọc trạng thái lần trước ở ~/workspace/goals/ken-ai-store-resell-shop/hidden_files/messenger-watch-state.md (nếu có) để biết kiểm tra nào đã pass và lần trước đã báo gì. Gửi đúng 1 tin probe "Chào shop", đợi tối đa 60 giây. Nếu bot KHÔNG trả lời: kiểm tra console Lemem (https://panel.lemem.dev/server/d7072906-eb02-4fcc-a6e0-f88fee1df850, chỉ đọc) xem có dòng "[messenger warn] send failed" mới không, đóng tab, cập nhật file trạng thái; chỉ báo về chat Bot tele nếu trạng thái thay đổi so với lần báo trước (tránh spam). Nếu bot TRẢ LỜI: làm tiếp CHẬM, từng bước một, các kiểm tra còn thiếu theo thứ tự (bỏ qua kiểm tra đã pass ở lần trước), dừng ngay khi bot im lặng >60 giây. ĐÃ PASS ngày 12/12 ~17:15 (kiểm tra tay, không làm lại): carousel ChatGPT nút "Next items", gõ tay "Bỏ qua" ở bước mã giảm giá, tạo đơn test + "Đơn của tôi" + chi tiết đơn hiện đúng. Chỉ còn 2 kiểm tra sau khi bản vá deploy xong (ẩn tên nhà cung cấp OTP + tin ngắn kèm nút thao tác sau chi tiết đơn): (1) duyệt thuê sim OTP (chỉ xem dịch vụ/nhà mạng, xác nhận không còn hiện tên nhà cung cấp; TUYỆT ĐỐI KHÔNG thuê sim, không tạo đơn OTP; thuê sim chưa mở vì chưa có token là trạng thái đúng); (2) chi tiết đơn Messenger: xác nhận nút "❌ Hủy đơn này" hiện được rồi thử hủy hai bước trên đơn test do chính lần kiểm tra này tạo (Muse AI 1B giá hiện tại 13.000đ, email test@example.com, gõ tay "Bỏ qua" ở bước mã giảm giá): "🧾 Đơn của tôi" → chi tiết đơn → "❌ Hủy đơn này" → ghi lại có hỏi xác nhận 2 nút không → "⬅️ Quay lại" → chi tiết lại → "❌ Hủy đơn này" → "✅ Đồng ý hủy". TUYỆT ĐỐI KHÔNG bấm "Tôi đã chuyển khoản", không bấm nút admin Paid, không chuyển tiền, không hủy đơn nào ngoài đơn test vừa tạo ở bước (2). Cuối mỗi lần chạy: kiểm tra console Lemem xem có dòng send failed mới không, đóng hết tab, cập nhật file trạng thái (thời gian, probe pass/fail, kiểm tra nào pass, đã báo gì). Báo về chat Bot tele khi: có kiểm tra mới pass, hoặc toàn bộ kiểm tra còn lại pass và bot trả lời ổn định suốt buổi (khi đó ghi rõ "Messenger ổn định" và tắt job messenger-stability-watch bằng cron.update enabled=false).
