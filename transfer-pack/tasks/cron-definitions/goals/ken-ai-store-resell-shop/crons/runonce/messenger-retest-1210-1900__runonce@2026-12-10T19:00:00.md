---
id: messenger-retest-1210-1900
title: Retest Messenger sau khi hết chặn 19 giờ
enabled: true
owner: goal:ken-ai-store-resell-shop
mode: task
schedule:
  kind: runonce
  timezone: Asia/Saigon
  at: 2026-12-10T19:00:00
delivery:
  - chat_id: 2e0b97b9-ce85-41d8-89b6-0f6c67c5edf1
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"2e0b97b9-ce85-41d8-89b6-0f6c67c5edf1","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"cc779c8f-e390-4b2c-b7ba-1804d7e95298"}'
  presentation_locale: vi-VN
---
Bối cảnh: Bot Messenger Page Siêu Thị AI đã deploy bản rebuild 90943d8 (send queue giãn cách 1s, fetch timeout 8s) + giao diện mới/ví khách hàng (bdb1b66, f4f4c30) lên host vps-9241. Nhưng tài khoản Facebook của Ken bị Meta chặn gửi Messenger 19 giờ (phát hiện 23:42 ngày 09/12, dự kiến hết khoảng 18:44 ngày 10/12) nên test live tối 09/12 không gửi được tin nào. Lần chạy này test lại sau khi chặn hết. KEN ĐÃ DUYỆT TRƯỚC (05:27 ngày 10/12, đoạn chat Bot tele): "đợi hết countdown thì bạn làm messenger nhe. Không cần đợi mình đồng ý đâu. Bạn cứ tự làm luôn" — nếu probe đầu trả lời, CỨ CHẠY TIẾP FULL TEST trong lần chạy này, không dừng lại chờ Ken duyệt.

Việc của lần chạy duy nhất này:
1. Gọi browser.windows list trước. Nếu có cửa sổ Messenger đang mở ở https://www.messenger.com/t/sieuthiaishop thì dùng lại đúng tab đó; nếu không còn thì mở tab mới trên trình duyệt DEVICE (Chrome của Ken) ở URL đó. KHÔNG dùng cloud browser. Nếu trang hiện ra là trang đăng nhập hoặc vẫn còn thông báo chặn gửi tin thì DỪNG và báo rõ — KHÔNG đăng nhập lại, KHÔNG bấm Login with Google, KHÔNG nhập mật khẩu, KHÔNG dùng thẻ đăng nhập, KHÔNG cố gửi tin.
2. Gửi đúng MỘT tin nhắn 'Chào shop' rồi đợi tối đa 60 giây xem bot có trả lời không. Ghi lại nguyên văn câu trả lời hoặc 'không trả lời'. Lưu ý bản rebuild giãn cách reply ~1 giây/tin nên chờ cho tới khi đoạn chat yên hẳn.
3. Nếu bot KHÔNG trả lời thì ghi rõ 'VẪN BỊ HẠN CHẾ' + giờ test, rồi mở console Lemem (https://panel.lemem.dev/server/d7072906-eb02-4fcc-a6e0-f88fee1df850, đã đăng nhập sẵn) kiểm tra có dòng '[messenger warn] send failed' mới không và ghi code/subcode. DỪNG Ở ĐÓ, không test thêm.
4. Nếu bot TRẢ LỜI thì ghi rõ 'HẾT HẠN CHẾ (tạm thời) — bot đã trả lời lại' + nguyên văn câu trả lời, RỒI CHẠY TIẾP FULL TEST CHẬM RÃI trong cùng lần chạy này (Ken đã duyệt trước, không cần hỏi lại): làm từng bước một, mỗi bước đợi bot trả lời xong + chờ thêm vài giây mới làm bước tiếp, TUYỆT ĐỐI không nhắn dồn dập, không test song song với Ken. Các bước, theo đúng thứ tự:
   a. Menu → '🛍️ Tài khoản AI' → chọn danh mục → chọn sản phẩm rẻ nhất Muse AI 1B tokens (8.000đ) → xem chi tiết → thêm vào giỏ.
   b. Checkout với email test@example.com. Thử mã WELCOME10 (dưới mức tối thiểu nên bot phải báo không áp dụng được — đó là kết quả đúng). Xác nhận đơn, kiểm tra QR đúng số tiền + mã đơn.
   c. Kiểm tra '🧾 Đơn của tôi' (đơn phải hiện theo Messenger PSID, không cần liên kết), '🎁 Mã giảm giá', '💬 Hỗ trợ', '🔗 Liên kết tài khoản'.
   d. Kiểm tra giao diện mới/ví trên Messenger: danh mục có số lượng + phân trang, danh sách sản phẩm hiện đủ tên + giá đầy đủ + tồn kho trong nội dung tin nhắn (nút bấm vẫn gọn vì giới hạn 20 ký tự), chi tiết sản phẩm, tìm kiếm 'Muse AI 1B', màn hình '💰 Ví của tôi' (số dư + giao dịch), màn hình nạp tiền (chỉ XEM các mức tiền, KHÔNG tạo đơn nạp), '🎁 Prompt AI' (file gửi về), '📖 Chú thích & Bảo hành', '🔍 Kiểm tra thanh toán'.
   e. Xem qua dịch vụ/carrier thuê sim OTP, CHỈ XEM, KHÔNG thuê sim.
   f. TUYỆT ĐỐI KHÔNG bấm 'Tôi đã chuyển khoản', KHÔNG bấm nút quản trị Đã nhận tiền, KHÔNG chuyển tiền. Đơn test tự hủy sau 1 giờ.
   g. Nếu giữa chừng bot NGỪNG TRẢ LỜI quá 60 giây ở bất kỳ bước nào thì DỪNG NGAY, không gửi thêm, ghi rõ dừng ở bước nào + kiểm tra console Lemem có dòng send failed mới không (ghi code/subcode) — hạn chế có thể đã quay lại.
   h. Cuối cùng kiểm tra console Lemem xem có dòng '[messenger warn] send failed' mới nào trong lúc test không và ghi code/subcode.
5. Nếu mở cửa sổ MỚI thì đóng nó ngay sau khi xong; nếu dùng lại cửa sổ đã có thì ĐỂ NGUYÊN.
6. Báo kết quả đầy đủ về chat này: probe đầu (trả lời hay không + nguyên văn), từng bước full test đạt/không đạt, mã đơn test (nếu tạo được), lỗi send failed nếu có. Chỉ gọi Messenger là 'hoạt động được' khi có NHIỀU câu trả lời liên tiếp + full test an toàn xong; một câu trả lời đơn lẻ chưa đủ kết luận.
