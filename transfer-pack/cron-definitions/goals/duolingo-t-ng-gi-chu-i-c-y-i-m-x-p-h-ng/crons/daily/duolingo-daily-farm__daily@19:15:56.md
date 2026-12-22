---
id: duolingo-daily-farm
title: 'Duolingo: giữ chuỗi + cày điểm xếp hạng mỗi ngày'
enabled: true
owner: goal:duolingo-t-ng-gi-chu-i-c-y-i-m-x-p-h-ng
mode: task
schedule:
  kind: daily
  timezone: Asia/Saigon
  time: 19:15:56
timeout_secs: 5400
delivery:
  - chat_id: 85909855-8043-4f69-b63f-76a4e582abda
metadata:
  tags: [cron:timing-window:3600s]
  originating_chat_context_json: '{"chat_id":"85909855-8043-4f69-b63f-76a4e582abda","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"a2708160-75f5-4a02-bbc2-97d4cc171f35"}'
  presentation_locale: vi-VN
---
Tự động học Duolingo tiếng Pháp cho Ken (Ken yêu cầu 15/12/2026: "tự động đi", "có đủ năng lượng là cứ vô, không cần hỏi", "không học bài mới, chủ yếu cày điểm xếp hạng"; bật lại 17/12/2026).

## Cách làm
1. Dùng Chrome của Ken (Chrome extension on Windows) — không bao giờ dùng cloud browser. Trước khi mở, kiểm tra browser.windows: có tab Duolingo đang mở thì dùng lại tab đó, không mở thêm. Xong việc đóng tab ngay.
2. Mở https://www.duolingo.com/learn, xem trạng thái: streak, năng lượng, hạng + điểm giải đấu, nhiệm vụ hằng ngày.
3. KHÔNG học bài mới (không đi tiếp node chưa học). Chỉ làm bài ôn/luyện tập lặp lại được ("Ôn lại" node đã học, mục luyện tập, hoặc học lại bài đã hoàn thành) — chọn loại cho nhiều XP nhất mỗi bài. Bài ôn cũng giữ chuỗi.
4. Còn đủ năng lượng để bắt đầu bài tiếp theo là cứ học tiếp, không hỏi Ken. Dừng khi: hết năng lượng, hoặc đã làm 10 bài trong lượt này, hoặc bị chặn.
5. Trả lời đúng mọi câu (trắc nghiệm, xếp từ đúng thứ tự, nối cặp, gõ đáp án). Bài nghe bấm "Không nghe được lúc này", bài nói bấm "Không nói được lúc này". Sai thì đi tiếp, không học lại từ đầu.
6. Qua các màn hình hoàn thành bằng "Tiếp tục", từ chối mọi lời mời Super/Max ("Không, cảm ơn" / đóng X). Tuyệt đối không mua/đăng ký gì, không tiêu đá quý (không mua năng lượng, không đóng băng chuỗi, không thử thách tốn đá quý). Popup đòi mua năng lượng bằng đá quý thì từ chối và dừng.

## Khi bị chặn
- Chrome của Ken không khả dụng (máy tắt/Chrome đóng), hoặc Duolingo hiện chưa đăng nhập: tải lại /learn một lần rồi kiểm tra lại (màn hình khóa có thể gây redirect giả). Vẫn chưa đăng nhập thì DỪNG — không nhập mật khẩu, không "Login with Google".
- KHÔNG gửi Telegram kêu Ken mở Chrome/đăng nhập (Ken dặn rõ 17/12/2026: "đừng báo kêu mở chrome qua telegram"). Chỉ báo lý do bị chặn trong báo cáo cuối lượt ở chat này.

## Báo cáo cuối lượt (tiếng Việt, ngắn, gửi về chat này)
Số bài ôn đã làm, tổng XP kiếm được, streak hiện tại, hạng + điểm giải đấu trước/sau nếu thấy, năng lượng còn lại, lý do dừng. Không bịa số — chỉ báo số nhìn thấy trên màn hình.
