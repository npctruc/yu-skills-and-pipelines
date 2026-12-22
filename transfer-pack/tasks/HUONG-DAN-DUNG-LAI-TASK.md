# Dựng lại task ở tài khoản mới

Giới hạn thật: cron đang chạy và tracked item ở tài khoản cũ không tự chuyển nguyên trạng. Pack mang định nghĩa nguyên văn (tasks/cron-definitions/) + GOAL.md (tasks/goals/) + danh sách tracked item (tasks/TRACKED-ITEMS.md) + trạng thái cron (02-DANH-SACH-CRON-VA-VIEC-DANG-CHAY.md) để Muse mới dựng lại tương đương.

Thứ tự dựng:
1. Tạo lại goal/tracked item đang active theo TRACKED-ITEMS.md, gắn GOAL.md tương ứng.
2. Tạo từng cron đang bật từ định nghĩa trong tasks/cron-definitions/ ở trạng thái TẮT trước, đúng lịch/giờ Asia/Saigon.
3. Nối connector + cấp secret xong mới chạy thử từng cron một lần bằng tay, kiểm tra kết quả.
4. Bật cron ở tài khoản mới, chạy song song vài ngày, rồi tắt cron tài khoản cũ tránh trùng (nhất là yu-notifier-inbound, Duolingo, fb-groups).
5. Cron đang tắt trong danh sách 02-... không tự bật lại.
