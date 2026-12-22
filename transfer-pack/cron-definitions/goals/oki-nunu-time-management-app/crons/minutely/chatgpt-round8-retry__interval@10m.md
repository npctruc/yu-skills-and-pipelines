---
id: chatgpt-round8-retry
title: Retry vòng 8 ChatGPT cho OKI NUNU
enabled: false
owner: goal:oki-nunu-time-management-app
mode: task
schedule:
  kind: interval
  timezone: Asia/Saigon
  at: 2026-12-10T17:09:39
  every: 10m
timeout_secs: 600
delivery:
  - chat_id: 99b0735d-a19c-43e9-9c7c-33a4f2b65dbd
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"99b0735d-a19c-43e9-9c7c-33a4f2b65dbd","origin_provider":"main","chat_kind":"direct","provider":"main","event_kind":"message","require_mention":false}'
  presentation_locale: en-US
---
Retry gửi vòng 8 ChatGPT cho OKI NUNU (P3 review) cho đến khi có reply, rồi dừng. Ken dặn đặt lịch retry liên tục. Bối cảnh: OpenAI đang có incident "Elevated errors with ChatGPT web" từ 16:32 ngày 2026-12-10, vẫn đang điều tra lúc 17:03. NHƯNG browser task 17:02–17:04 phát hiện thêm nguyên nhân khác: đoạn chat "Xây dựng app thời gian biểu" KHÔNG mở được bằng tài khoản ChatGPT đang đăng nhập trên Chrome của Ken ("cuong truc", Free) — ChatGPT báo "Bạn không có quyền truy cập hội thoại này. Hãy đảm bảo bạn đã đăng nhập vào đúng tài khoản hoặc nhờ chủ sở hữu hội thoại gửi cho bạn một liên kết chia sẻ." rồi quay về khung chat mới trống. Đoạn chat vẫn hiện trong lịch sử ở thanh bên nên nó tồn tại, chỉ là tài khoản hiện tại không mở được. Chưa gửi gì cả nên không có nguy cơ trùng lặp. Có thể do incident, hoặc do custom GPT sắp bị OpenAI khai tử 2026-12-11. Ken đã được báo và đang được nhờ: đăng nhập đúng tài khoản sở hữu đoạn chat, hoặc lấy link chia sẻ, hoặc tự dán báo cáo vòng 8 vào ChatGPT trên điện thoại rồi dán reply lại.

Mỗi lần chạy, làm theo thứ tự:
1. Kiểm tra status.openai.com trước bằng browser.open: xem incident "Elevated errors with ChatGPT web" đã resolved chưa. Ghi trạng thái vào log.
2. Kiểm tra browser.windows: nếu browser task ab3b1870 vẫn đang chạy/active thì KHÔNG mở thêm gì, để nó làm việc; chỉ tiếp tục bước 3 khi không còn browser task nào đang chạy cho việc này.
3. Mở lại đúng link đoạn chat ChatGPT của Ken trên Chrome máy Ken (browser device, KHÔNG dùng cloud browser), dùng lại tab cũ, không mở tab mới: https://chatgpt.com/g/g-p-6aeb038ed4108191b6d3204885f3369c/c/6ac20c0c-a888-83ec-8e76-627664976f44
4. Nếu trang hiện lỗi "không có quyền truy cập" hoặc lỗi/migrate khác: ghi ĐÚNG nguyên văn thông báo vào file log ~/workspace/goals/oki-nunu-time-management-app/hidden_files/chatgpt-round8-retry-log.md (ghi thêm thời gian). CHỈ báo Ken khi thông báo này khác với lần báo trước (so với log); các lần chạy sau thấy cùng một lỗi thì im lặng retry tiếp, không nhắn Ken mỗi lần.
5. Nếu đoạn chat mở được: kiểm tra xem tin nhắn vòng 8 (bắt đầu bằng "Chào ChatGPT, đây là round 8") đã được gửi trong đoạn chat hay chưa. Nếu CHƯA gửi: gửi nó ngay, text only, không đính kèm hình ảnh nào, nội dung đầy đủ ở cuối body này. Nếu ĐÃ gửi rồi: TUYỆT ĐỐI KHÔNG gửi lại — chỉ chờ ChatGPT trả lời xong rồi lấy toàn văn reply.
6. Nếu trang GPT báo lỗi hoặc hiện thông báo migrate (VD custom GPT sắp bị khai tử): ghi lại ĐÚNG nguyên văn thông báo đó vào log; KHÔNG tự bấm migrate hay nút nào khác.
7. Khi có reply của ChatGPT cho vòng 8: lưu toàn văn vào ~/workspace/oki-nunu-prompts/chatgpt-v020-review-round8.md, báo Ken NGAY trong chat OKI NUNU này VÀ qua Telegram bằng Yu Notifier helper (ghi text vào /tmp/telegram-progress.txt rồi chạy python3 ~/workspace/custom-connectors/custom.telegram/bin/send_message.py --chat-id 7047712345 --text-stdin < /tmp/telegram-progress.txt; phải in ra "sent"), sau đó TẮT cron này bằng cron.update với enabled:false và ghi rõ trong báo cáo là đã tắt. Không chạy thêm lần nào nữa.
8. Nếu Ken hủy việc này thì tắt cron ngay.

Nội dung tin vòng 8 (gửi nguyên văn, một tin nhắn duy nhất):
Chào ChatGPT, đây là round 8 — review P3, phase cuối của Locka-gap (P0–P3). Source hiện tại: version 0.6.0+1, schema v7, 2 commit mới đã push lên main (5184383 P3.1, 98b7200 P3.2), full flutter test xanh ở cả 3 timezone (UTC 1116 passed + 2 skipped, Asia/Ho_Chi_Minh 1116 + 2, America/New_York 1118), analyze sạch, format sạch. (Yu đã chạy lại độc lập toàn bộ test suite và khớp hết các số trên.)
P3.1 — Siri Shortcuts / App Intents (iOS): 8 intents trong Runner target — Open NOW, Start/Pause/Resume/Finish tracking, Complete Habit, Create Reminder, Open TODAY. Swift ghi 1 pending JSON vào App Group UserDefaults, Dart lấy 1 lần qua MethodChannel takePendingIntent rồi thực thi qua domain services, không có đường ghi DB riêng. v1 resolve task/habit bằng exact TITLE (id thắng khi có); 0 match hoặc trùng title thì fail rõ ràng. Start khi đang tracking chạy flow confirm switch hiện có, không tự confirm. Pause/Resume/Finish khi không có gì thì báo lý do, không crash. Sau mutation tracking thì refresh controller + request widget publish (fire-and-forget, feedback không chờ platform sync). Test: handler 26/26, widget listener 5/5. Swift chưa compile được trên Linux VM.
P3.2 — Local OCR Quick Import: ảnh/screenshot → ML Kit on-device text recognition (Latin, vi+en) → REUSE parser M8 → Preview + Validation → Explicit Confirmation → mới applyImportBatch. Không upload đâu cả, OCR không ghi DB trực tiếp. Confidence trung bình < 0.6 → mọi candidate nhận warning ocrLowConfidence + downgrade high→medium; confidence null không bị coi là thấp; OCR text rỗng bị từ chối; lỗi structural (VD timetable swap cột) được flag bằng parser issues + OCR warning, không bao giờ đoán. Test: 8/8 với fake recognizer. Không có OCR engine thật trên VM.
Step 0 (đóng backlog P2 §6 round 7) đã xong ở commit 448a6d6: migration paths v3/v4/v5→v7 + reopen v7 (test); recurrence DST policy đã document (gap dời tới giờ hợp lệ đầu tiên, ambiguous lấy lần đầu); skip/complete idempotency + rule-edit semantics (instance cũ giữ lịch, rule mới chỉ áp cho instance sau edit); pinned-notes privacy — builder giờ strip body khỏi snapshot khi hide flag bật (trước đây chỉ ẩn ở UI), snapshot Android excluded khỏi backup; truncation 160 ký tự theo grapheme cluster; habit sticker là projection từ completions; stable order cho widget nhỏ. Hai bug thật đã sửa: completeTask trên task recurring đã skip sẽ âm thầm hủy skip + spawn instance mới; và snapshot notes giữ body khi hide flag bật.
Câu hỏi cho round 8: (1) Với P0–P3 như trên, phase Locka-gap đã COMPLETE chưa, hay còn thiếu gì so với Locka? (2) Trước khi release final còn việc gì bắt buộc — kể cả các mục chỉ verify được trên real device (Swift compile, App Intents, OCR on-device, Kotlin tests, APK build, Live Activity)? (3) Có vấn đề kiến trúc / safety nào trong thiết kế P3.1 (title resolution v1) hoặc P3.2 (ngưỡng 0.6, xử lý low-confidence) mà bạn thấy cần sửa trước release không? Trả lời bằng text, không cần hình ảnh.
