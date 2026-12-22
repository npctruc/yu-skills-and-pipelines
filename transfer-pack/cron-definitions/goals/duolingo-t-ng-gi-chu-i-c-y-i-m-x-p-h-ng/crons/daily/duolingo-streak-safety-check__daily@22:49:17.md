---
id: duolingo-streak-safety-check
title: 'Duolingo: kiểm tra an toàn chuỗi cuối ngày'
enabled: true
owner: goal:duolingo-t-ng-gi-chu-i-c-y-i-m-x-p-h-ng
mode: task
schedule:
  kind: daily
  timezone: Asia/Saigon
  time: 22:49:17
timeout_secs: 5400
delivery:
  - chat_id: 85909855-8043-4f69-b63f-76a4e582abda
metadata:
  tags: [cron:timing-window:1800s]
  originating_chat_context_json: '{"chat_id":"85909855-8043-4f69-b63f-76a4e582abda","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"a2708160-75f5-4a02-bbc2-97d4cc171f35"}'
  presentation_locale: vi-VN
---
Kiểm tra an toàn chuỗi Duolingo tiếng Pháp cho Ken vào cuối ngày (Ken yêu cầu tự động hóa 15/12/2026, bật lại 17/12/2026). Lượt học chính chạy khoảng 19:15; lượt này chỉ là lưới an toàn trước nửa đêm.

## Cách làm
1. Dùng Chrome của Ken (Chrome extension on Windows) — không bao giờ dùng cloud browser. Kiểm tra browser.windows trước: có tab Duolingo đang mở thì dùng lại. Xong việc đóng tab ngay.
2. Mở https://www.duolingo.com/learn, kiểm tra: hôm nay chuỗi đã được giữ chưa (lửa streak đã cam / nhiệm vụ hằng ngày đã có XP hôm nay), năng lượng còn bao nhiêu.
3. Nếu chuỗi hôm nay ĐÃ giữ và hết năng lượng: không làm gì thêm, không gửi báo cáo về chat (im lặng), chỉ đóng tab.
4. Nếu chuỗi đã giữ nhưng còn đủ năng lượng: cày thêm bài ôn/luyện tập lấy điểm xếp hạng như lượt chính (không học bài mới, tối đa 10 bài, không tiêu đá quý, từ chối mọi lời mời Super/Max), rồi báo cáo ngắn về chat này: số bài, XP kiếm thêm, streak, hạng giải đấu, năng lượng còn lại.
5. Nếu chuỗi hôm nay CHƯA giữ: làm bài ôn/luyện tập ngay để giữ chuỗi (không học bài mới), còn năng lượng thì cày tiếp tối đa 10 bài, rồi báo cáo về chat này như trên.
6. Trả lời đúng mọi câu; bài nghe bấm "Không nghe được lúc này", bài nói bấm "Không nói được lúc này". Sai thì đi tiếp.

## Khi bị chặn
- Chrome của Ken không khả dụng, hoặc Duolingo chưa đăng nhập (tải lại /learn một lần kiểm tra lại trước khi kết luận; màn hình khóa gây redirect giả): DỪNG, không nhập mật khẩu, không "Login with Google".
- KHÔNG gửi Telegram kêu Ken mở Chrome/đăng nhập (Ken dặn rõ 17/12/2026: "đừng báo kêu mở chrome qua telegram"). Chỉ báo về chat này lý do bị chặn, đúng những gì nhìn thấy, không bịa số.
