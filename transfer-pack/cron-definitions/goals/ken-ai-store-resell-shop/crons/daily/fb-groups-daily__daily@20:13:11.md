---
id: fb-groups-daily
title: 'Facebook groups: canh duyệt/comment + 3 group mới mỗi ngày'
enabled: true
owner: goal:ken-ai-store-resell-shop
mode: task
schedule:
  kind: daily
  timezone: Asia/Saigon
  time: 20:13:11
delivery:
  - chat_id: 2e0b97b9-ce85-41d8-89b6-0f6c67c5edf1
metadata:
  tags: [cron:timing-window:7200s]
  originating_chat_context_json: '{"chat_id":"2e0b97b9-ce85-41d8-89b6-0f6c67c5edf1","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"cc779c8f-e390-4b2c-b7ba-1804d7e95298"}'
  presentation_locale: vi-VN
---
Quảng cáo shop Siêu Thị AI trên Facebook theo cách bền vững (Ken đồng ý 2026-12-12: canh bài chờ duyệt/comment + mỗi ngày vài group mới, đổi nội dung, không spam liên tục, không đăng lại group cũ trừ khi có chương trình mới). Ken cho đăng lại 2026-12-14 05:12, dặn: đừng để giống bot, đăng giờ người ta thức.

Mỗi lần chạy, trên Chrome của Ken (device browser, đã đăng nhập sẵn Facebook; KHÔNG đăng nhập lại, KHÔNG nhập mật khẩu; nếu hiện trang đăng nhập hoặc Chrome không kết nối thì dừng, đóng tab, không báo cáo):
1. Đọc trạng thái ở ~/workspace/goals/ken-ai-store-resell-shop/hidden_files/fb-groups-state.md (tạo nếu chưa có): danh sách group đã đăng (20 group tối 2026-12-11 + các lượt sau), group cấm quảng cáo, bài chờ duyệt.
2. Kiểm tra bài chờ duyệt còn lại: đã duyệt/bị gỡ; kiểm tra comment mới hỏi mua/giá trên các bài đã hiện. Chỉ xem, không tự trả lời comment.
3. Chỉ đăng bài trong giờ người ta thức (07:00-23:00 Asia/Saigon); ngoài khung này chỉ canh duyệt/comment, không đăng. Đăng vào tối đa 3 group MỚI liên quan AI/phần mềm/tài khoản, tìm bằng thanh tìm kiếm Facebook, kiểm tra quy tắc trước: group cấm quảng cáo/bán hàng thì bỏ qua. Nội dung viết lại khác các lần trước (giữ thông tin thật: web https://shop.kendev.site, bot Telegram https://t.me/sieuthi_ai_bot, Messenger https://m.me/sieuthiaishop, giá từ 13k, mã WELCOME10 giảm 10.000đ đơn đầu tối thiểu 50.000đ), kèm 1-3 ảnh shop nếu phù hợp (ảnh trong ~/workspace/user/media_library/image/: image-7e2cb861.png web desktop, image-3478f5dd.png trợ lý mobile, image-21581aae.png bot Telegram). Thao tác chậm như người thật: thời gian chờ giữa các bài RANDOM (ví dụ 7-23 phút, không cố định một mốc, không nhịp đều), gõ/soạn tự nhiên, xen kẽ xem group một lúc. TUYỆT ĐỐI không đăng trang cá nhân, không đăng lại group đã đăng. Facebook cảnh báo spam/captcha/hạn chế/checkpoint/bài gửi thất bại thì DỪNG NGAY toàn bộ lượt, báo lại, không thử group khác. Sau mỗi bài, kiểm tra trạng thái thật trong group (chờ duyệt/đã hiện/bị gỡ) rồi mới tính là xong; bài chờ duyệt không phải đã đăng.
4. Cập nhật file trạng thái. Đóng hết tab.
5. Báo về chat Bot tele chỉ khi có thay đổi đáng kể: bài chờ duyệt được duyệt/bị gỡ, comment hỏi mua, hoặc đã đăng group mới (liệt kê tên + trạng thái thật). Không có gì mới thì im lặng.
