---
id: roloc-check-011-020-tonight
title: Kiểm tra Roloc 011–020 tối nay
enabled: true
owner: goal:roblox-shorts-video-factory
mode: task
schedule:
  kind: runonce
  timezone: Asia/Saigon
  at: 2026-12-13T19:00:00
delivery:
  - chat_id: 48d22aa3-402c-49dd-a0bd-9ae1243a294d
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"48d22aa3-402c-49dd-a0bd-9ae1243a294d","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"cc779c8f-e390-4b2c-b7ba-1804d7e95298"}'
  presentation_locale: vi-VN
---
Kiểm tra kênh YouTube Thành phố Roloc @ThanhPhoRoloc trên Chrome của Ken (device, đã đăng nhập sẵn, không dùng cloud browser, tái dùng tab đang mở nếu có và đóng tab ngay sau khi xong; không nhập mật khẩu/số điện thoại/mã SMS, không xóa video).

Bối cảnh sáng 13/12/2026: tập 001–010 đã đăng công khai; số điện thoại đã xác minh; quyền đăng nhiều video (tính năng nâng cao) đang chờ YouTube xem xét video xác minh, ước tính ~24 giờ tính từ khoảng 08:47 sáng 13/12; tập 011–020 CHƯA upload được tại thời điểm đó. File video nằm ở D:\Projects\Youtube\Final_Videos trên máy Ken.

Việc cần làm lúc 19:00:
1. Vào YouTube Studio kiểm tra trạng thái tính năng nâng cao/xác minh và trạng thái tập 011–020 (đã upload/xử lý/hẹn giờ chưa).
2. Nếu đã được duyệt và 011–020 chưa upload: báo NGAY cho Ken qua Telegram (send_message.py, chat 7047712345) vì bước chọn file trong hộp thoại Windows cần Ken takeover chọn đúng 10 file 011–020 rồi Open và trả quyền lại — Yu không tự thao tác được hộp thoại đó. Sau khi Ken chọn xong, Yu điền tiêu đề/mô tả/hashtag/khai AI/not-made-for-kids, đưa vào playlist phù hợp và hẹn giờ tối nay: ưu tiên 19:30–21:00 cách nhau 10 phút nếu còn kịp; nếu không kịp mốc 19:30 thì bắt đầu sớm nhất có thể trong tối nay, vẫn cách nhau 10 phút, và báo giờ thật đã hẹn. Chỉ báo "đã hẹn giờ" khi đã nhìn thấy trạng thái hẹn giờ trong Studio.
3. Nếu 011–020 đã upload sẵn: kiểm tra tiêu đề/mô tả/khai AI/not-made-for-kids/playlist và lịch hẹn 19:30–21:00 cách nhau 10 phút, thiếu gì tự sửa trong khả năng.
4. Nếu vẫn đang chờ duyệt hoặc bị từ chối: báo rõ trạng thái, không thử upload dồn. Tạo đúng MỘT lịch kiểm tra tiếp theo lúc 19:00 ngày hôm sau (kiểm tra danh sách lịch trước để không tạo trùng; dừng chuỗi kiểm tra khi 011–020 đã hẹn giờ/đăng công khai hoặc Ken bảo dừng), rồi báo Ken giờ kiểm tra tiếp theo đó.
5. Báo kết quả cho Ken qua Telegram + chat Roblox này: trạng thái từng tập 011–020 hoặc trạng thái xác minh nếu chưa upload được, link nếu có, việc còn kẹt và ai cần làm gì. Không bịa tiến độ. Kết thúc mỗi báo cáo Telegram bằng một dòng đúng 30 dấu =.
