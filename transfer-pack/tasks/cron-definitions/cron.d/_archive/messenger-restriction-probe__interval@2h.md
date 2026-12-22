---
id: messenger-restriction-probe
title: Messenger — thăm dò hết hạn chế gửi tin
enabled: true
owner: goal:ken-ai-store-resell-shop
mode: task
schedule:
  kind: interval
  timezone: Asia/Saigon
  at: 2026-12-09T11:21:02
  every: 2h
delivery:
  - chat_id: 2e0b97b9-ce85-41d8-89b6-0f6c67c5edf1
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"2e0b97b9-ce85-41d8-89b6-0f6c67c5edf1","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: vi-VN
---
Bối cảnh: Bot Messenger cho Page Siêu Thị AI (username sieuthiaishop) đang bị Meta trả lỗi code 10 / subcode 1893063 (Page tạm thời bị hạn chế gửi tin nhắn) một cách ngắt quãng: gửi được 3 tin lúc 10:47–10:48 ngày 09/12/2026, rồi lỗi ở tin thứ 4 lúc 10:49. Token Page mới đã kiểm chứng hợp lệ, code đã deploy đúng (be6b607), webhook khỏe. Hộp thư hỗ trợ của Page và Account Quality đều không có thông báo hạn chế nào. Ken đang ngủ và đã dặn làm mọi cách tới khi xong. Lần thăm dò đầu lúc 11:21 thất bại vì không vào được Messenger (gặp trang đăng nhập) — cửa sổ Messenger trên Chrome của Ken vẫn còn mở và đã đăng nhập, nên lần này PHẢI dùng lại đúng cửa sổ đó.

Việc của mỗi lần chạy (CHỈ 1 tin nhắn thăm dò, tuyệt đối không nhắn dồn dập):
1. Trước hết xem cron.runs của job này (id messenger-restriction-probe) để đếm đã chạy mấy lần. Nếu đây đã là lần chạy thứ 6 trở lên mà vẫn chưa có lần nào bot trả lời, thì XÓA job này (cron.remove id messenger-restriction-probe) và báo 'Vẫn bị hạn chế sau 6 lần thăm dò — cần Ken quyết định sáng mai (chờ thêm hoặc kháng nghị)' rồi dừng.
2. Mở Messenger bằng cách DÙNG LẠI cửa sổ đã mở: gọi browser.windows list trước, tìm cửa sổ Messenger có task_id browser-task:36817438-0713-57f6-821d-547e39bab828 với tab https://www.messenger.com/t/sieuthiaishop, rồi tiếp tục ĐÚNG task đó bằng browser.browse — KHÔNG mở cửa sổ mới, KHÔNG dùng cloud browser. Chỉ khi cửa sổ đó không còn thì mới mở task mới trên trình duyệt DEVICE (Chrome extension trên Windows — Chrome của Ken) ở cùng URL đó. Nếu trang hiện ra là trang đăng nhập thay vì đoạn chat thì DỪNG lần chạy này và báo 'Chrome chưa đăng nhập Messenger' — KHÔNG đăng nhập lại, KHÔNG bấm Login with Google, KHÔNG nhập mật khẩu, KHÔNG dùng thẻ đăng nhập.
3. Gửi đúng MỘT tin nhắn 'Chào shop' rồi đợi tối đa 60 giây xem bot có trả lời không. Ghi lại: bot trả lời (nguyên văn) hay không trả lời.
4. Nếu lần chạy này mở cửa sổ MỚI thì đóng nó ngay sau khi xong (tiết kiệm RAM); nếu dùng lại cửa sổ Messenger đã có thì ĐỂ NGUYÊN, không đóng.
5. Báo kết quả về chat này: nếu bot TRẢ LỜI thì ghi rõ 'HẾT HẠN CHẾ — bot đã trả lời lại' + nguyên văn câu trả lời, rồi XÓA job này (cron.remove id messenger-restriction-probe) để dừng thăm dò; nếu KHÔNG trả lời thì ghi rõ 'VẪN BỊ HẠN CHẾ' + giờ thăm dò, và giữ nguyên job cho lần sau. Không gửi thêm tin nào khác trong lần chạy này, không bấm nút thanh toán/quản trị, không chuyển tiền.
