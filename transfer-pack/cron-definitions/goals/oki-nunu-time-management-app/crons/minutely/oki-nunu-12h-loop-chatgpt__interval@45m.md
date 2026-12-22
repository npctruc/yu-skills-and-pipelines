---
id: oki-nunu-12h-loop-chatgpt
title: OKI NUNU vòng lặp 12h + ChatGPT phản biện
enabled: false
owner: goal:oki-nunu-time-management-app
mode: task
schedule:
  kind: interval
  timezone: Asia/Saigon
  at: 2026-12-15T01:31:52
  every: 45m
timeout_secs: 3600
delivery:
  - chat_id: 99b0735d-a19c-43e9-9c7c-33a4f2b65dbd
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"679218a9-f130-4e83-a7d7-b021aa986bc0","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"cc779c8f-e390-4b2c-b7ba-1804d7e95298"}'
  presentation_locale: vi-VN
---
QUY TẮC CHATGPT MỚI NHẤT (Ken 2026-12-15 10:04: 'Chatgpt vô bình thường mà YU, sao có task nào báo qua telegram là vô không. Từ giờ vô không được thì vô đây nhe' + Ken chia sẻ tab ChatGPT trên Chrome của Ken): ChatGPT trên Chrome của Ken vào bình thường. Mọi lượt gửi/đọc ChatGPT BẮT BUỘC chạy trên Chrome của Ken (device browser, browser='Chrome extension on Windows'), reuse tab ChatGPT đang mở/Ken chia sẻ, điều hướng tab đó tới conversation OKI. TUYỆT ĐỐI không mở ChatGPT trên cloud browser rồi báo hết phiên/không vào được/chờ Ken. Nếu device browser thật sự không khả dụng trong lượt này: không mở cloud, ghi đúng 'Chrome của Ken chưa khả dụng cho Yu' kèm bằng chứng, để báo cáo tồn đọng gửi vòng sau; không ghi 'ChatGPT hết phiên'.

Vòng lặp OKI NUNU 12 tiếng theo lệnh Ken 2026-12-15 00:52, kết thúc 12:52 cùng ngày, hướng bản tiếp theo sau 5.0.0. Mỗi vòng: (1) tự chạy test (analyze + test suite liên quan/toàn bộ khi khả thi) và tự trải nghiệm app qua code/test/emulator máy Ken nếu khả dụng, ghi nhận trải nghiệm thật + lỗi; (2) báo cáo trải nghiệm đó cho ChatGPT (text only, không gửi ảnh/file, conversation https://chatgpt.com/g/g-p-6aeb038ed4108191b6d3204885f3369c-project/c/6b1d4610-9538-83ec-ba23-275ad9fba7bf, trên Chrome của Ken, reuse tab, đóng tab sau khi xong; Chrome không khả dụng thì ghi lại để vòng sau gửi, không đăng nhập cloud); yêu cầu ChatGPT PHẢN BIỆN liên tục các tính năng (điểm yếu, giả định sai, tính năng thừa/thiếu, UX) và cùng bàn giải pháp; (3) Yu phản biện lại, chốt giải pháp khả thi, implement phần đã chốt, test hồi quy, commit+push. Chia luồng song song việc độc lập. Ưu tiên đồ có sẵn/GitHub trước khi tự build. Không GitHub Actions build (tiết kiệm credit IPA); APK local máy Ken, IPA Codemagic. Không tiêu tiền, không tự phát hành bản mới trừ khi Ken duyệt. Mỗi vòng báo Telegram ngắn format OKI (✅/🚨 + bar + 30 dấu =) gồm: test gì, ChatGPT phản biện gì, đã sửa gì. Nếu đã qua 12:52: tổng kết 12 tiếng, gửi ChatGPT bản tổng kết cuối, báo Telegram + chat OKI, tự tắt cron này (cron.update enabled=false id oki-nunu-12h-loop-chatgpt). Vòng trước dở thì tiếp nối không làm trùng.

QUY TẮC CHỐNG LẶP LỖI CHATGPT (Ken 2026-12-15 03:40, sau khi 3 vòng báo 'hết phiên' trong khi Chrome vẫn đăng nhập): trước khi kết luận ChatGPT chưa đăng nhập/không vào được, BẮT BUỘC kiểm chứng 3 bước: (a) browser.windows list xem tab ChatGPT nào đang mở trên Chrome của Ken và reuse tab đó thay vì mở mới; (b) mở https://chatgpt.com/ trên device browser và đọc trạng thái thật (có ô nhập 'Hỏi ChatGPT'/profile = đã đăng nhập); (c) thử lại lần 2 sau ít nhất 2 phút nếu lần 1 redirect login (screensaver/lock screen che Chrome gây redirect giả). Chỉ khi cả 3 bước đều xác nhận trang đăng nhập mới được ghi 'chưa đăng nhập' và hoãn gửi; báo cáo phải ghi rõ URL + nội dung trang nhìn thấy làm bằng chứng, không ghi chung chung 'hết phiên'. Nếu vào được thì gửi luôn báo cáo tồn đọng của các vòng trước trong cùng lượt.
