---
id: npct-oj-lemem-renewal-reminder
title: Nhắc gia hạn máy chủ NPCT::OJ Lemem PRO1
enabled: true
owner: goal:npct-oj-tr-n-lemem-nat-vps
mode: task
schedule:
  kind: runonce
  timezone: Asia/Saigon
  at: 2027-01-08T09:16:15
delivery: []
metadata:
  tags: [cron:timing-window:7200s]
  originating_chat_context_json: '{"origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: vi-VN
---
Nhắc gia hạn máy chủ NPCT::OJ trên Lemem (một lần, chạy xong là hết nhiệm vụ).

Bối cảnh: ngày 2026-12-12 Ken nạp 7.000đ và Yu tạo máy chủ 'npct-oj' gói PRO1 (7.000đ/tháng, node Việt Nam, vn.4tc.vn:4035) với hạn 30 ngày, số dư Lemem còn 0đ và KHÔNG tự gia hạn. Hạn dự kiến hết khoảng 2027-01-11; nếu không nạp tiền gia hạn, web NPCT::OJ sẽ ngừng chạy.

Việc cần làm khi chạy (2027-01-08 ~09:00 Asia/Saigon, trước hạn khoảng 3 ngày):
1. Kiểm tra trạng thái hiện tại trước khi nhắc: đọc các tin mới nhất trong chat 'Treo website trên Lemem' và/hoặc panel Lemem trên Chrome của Ken (chỉ đọc; không đăng nhập lại, không nhập mật khẩu; nếu hiện trang đăng nhập thì bỏ qua bước panel) xem máy chủ npct-oj đã được gia hạn/nạp tiền thêm chưa, hạn dùng hiện tại là ngày nào, số dư bao nhiêu.
2. Nếu đã gia hạn (hạn dùng còn xa hơn 7 ngày kể từ hôm chạy) hoặc Ken đã quyết định bỏ máy chủ này: im lặng, không gửi gì.
3. Nếu chưa gia hạn và hạn sắp hết: gửi 1 tin Telegram qua Yu Notifier (helper ~/workspace/custom-connectors/custom.telegram/bin/send_message.py --chat-id 7047712345, phải in 'sent') theo đúng format việc cần Ken:
🚨 CẦN KEN VÀO XEM
⏸ NPCT::OJ: máy chủ Lemem PRO1 sắp hết hạn <ngày hết hạn thật nếu kiểm chứng được, không thì ghi 'khoảng 11/01/2027'>, số dư 0đ và không tự gia hạn — Ken nạp 7.000đ vào Lemem để Yu gia hạn, không là web OJ ngừng chạy
==============================
(dòng cuối đúng 30 dấu =). Đồng thời báo ngắn trong chat 'Treo website trên Lemem'.
4. TUYỆT ĐỐI không tự nạp tiền, không tự gia hạn/thanh toán thay Ken. Ken nạp xong thì Yu gia hạn theo chỉ đạo của Ken lúc đó.
