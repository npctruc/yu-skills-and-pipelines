---
id: roloc-daily-trend-check
title: Check xu hướng kênh Roloc mỗi ngày
enabled: true
owner: goal:roblox-shorts-video-factory
mode: task
schedule:
  kind: daily
  timezone: Asia/Saigon
  time: 09:01:43
delivery:
  - chat_id: 48d22aa3-402c-49dd-a0bd-9ae1243a294d
metadata:
  tags: [cron:timing-window:3600s]
  originating_chat_context_json: '{"chat_id":"48d22aa3-402c-49dd-a0bd-9ae1243a294d","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: vi-VN
---
Mỗi ngày kiểm tra kênh YouTube Thành phố Roloc (@ThanhPhoRoloc, UCIu1YDuVgiKQhGP8rNMfJmw) xem đã dính xu hướng chưa, tiến độ các tập, và mục tiêu bật kiếm tiền (YouTube Partner Program) đang tới đâu, rồi báo cho Ken qua Telegram.

Cách làm:
1. Dùng Chrome của Ken (device browser, đã đăng nhập; không nhập mật khẩu/SĐT, không dùng cloud browser cho tài khoản Ken; reuse tab, đóng tab ngay khi xong) vào YouTube Studio kênh Thành phố Roloc, xem Analytics + Content/Shorts + mục Earn/Kiếm tiền (tiến độ điều kiện YPP). Nếu Chrome Ken không reachable/session hết hạn: dùng số liệu công khai của kênh (subscriber, views từng video) qua web search/open và ghi rõ phần Analytics/Earn chưa xem được, cần Ken mở máy/đăng nhập lại.
2. Số liệu cần lấy (chỉ số thật, không bịa, không ghi 'chưa rõ' — thiếu thì ghi rõ thiếu vì sao): subscriber hiện tại + tăng/giảm so với hôm qua (so với snapshot lưu ở ~/workspace/goals/roblox-shorts-video-factory/hidden_files/roloc-daily-snapshot.json, tự tạo/cập nhật mỗi lần chạy), tổng views, views 24h/48h, top 5 tập views cao nhất + views từng tập, tập mới public trong ngày, retention/CTR nếu Analytics có, traffic source Shorts feed nếu có.
3. Đánh giá xu hướng: dấu hiệu dính xu hướng = views/sub tăng tốc rõ rệt so với các ngày trước, một tập vượt hẳn mặt bằng (ví dụ gấp nhiều lần trung vị), traffic chủ yếu từ Shorts feed. Kết luận thẳng: chưa dính / đang nhú / đã dính, kèm số chứng minh. So sánh mặt bằng @rotoichoi chỉ khi cần.
4. Mục tiêu bật kiếm tiền YPP: 1.000 subscriber + (10 triệu Shorts views công khai hợp lệ/90 ngày HOẶC 4.000 giờ xem/12 tháng; Shorts feed không tính giờ). Mốc thấp: 500 sub + 3 video/90 ngày + (3 triệu Shorts views/90 ngày hoặc 3.000 giờ). Từ 1/2/2027 ngưỡng mới gấp đôi 20 triệu/8.000 giờ — báo ngày còn lại tới 31/1/2027 + tốc độ cần. Báo số thật từ Earn nếu xem được, %, còn thiếu, ước tính. Đạt điều kiện thì báo nổi bật, nhắc Ken đăng ký YPP+AdSense.
5. Tiến độ sản xuất: final đã verify, đã public, lô đang render — số thật, không bịa %.
6. Gửi Telegram: python3 ~/workspace/custom-connectors/custom.telegram/bin/send_message.py --chat-id 7047712345 --text-stdin (phải in 'sent'), kết thúc đúng 30 dấu '='.
7. Cập nhật snapshot JSON. Không đụng tab Ken đang dùng.
8. KHÔNG XÓA / KHÔNG PRIVATE / KHÔNG UPLOAD LẠI trong lượt check này. Việc một lần 'giữ 5 video view nhiều nhất, xóa hết còn lại, up 081-100 thế vào' ĐÃ LÀM TRƯỚC vào sáng 2026-12-14 theo lệnh Ken 'làm trước bây giờ': đã giữ đúng 5 video (Tòa nhà 12 tầng/thang máy tầng 13 — 1.090 view; Đừng trả lời nếu ai gõ cửa lúc 3 giờ sáng — 913; Chuyến xe cuối cùng — 3; Siêu thị không thu ngân — 3; 034 Tháp đồng hồ chuông thứ 14 — 2), đã xóa vĩnh viễn 55 video còn lại và verify kênh còn 5/5, đã upload public 081-090 (verify từng video). Lô 091-100 đã render xong 10/10 và Ken đã chọn file trong hộp tải lên lúc ~05:45, nhưng chưa có báo cáo verify upload xong — lượt check chỉ kiểm tra 091-100 đã public chưa và báo số thật trong Telegram; nếu chưa thấy thì báo rõ là chưa thấy, KHÔNG tự xóa bất cứ video nào và KHÔNG upload trùng 081-100. Chỉ xóa/private/upload khi Ken ra lệnh mới rõ ràng trong chat.
