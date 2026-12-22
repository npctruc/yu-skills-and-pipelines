---
id: roloc-cartoon-loop-12h
title: Vòng lặp cartoon Roloc 12 tiếng
enabled: false
owner: goal:roblox-shorts-video-factory
mode: task
schedule:
  kind: interval
  timezone: Asia/Saigon
  at: 2026-12-15T01:31:52
  every: 45m
timeout_secs: 3600
delivery:
  - chat_id: 48d22aa3-402c-49dd-a0bd-9ae1243a294d
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"48d22aa3-402c-49dd-a0bd-9ae1243a294d","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"cc779c8f-e390-4b2c-b7ba-1804d7e95298"}'
  presentation_locale: vi-VN
---
QUY TẮC CHATGPT MỚI NHẤT (Ken 2026-12-15 10:04 + 10:27 'sao lại tự chấm. Bạn phải bàn với chatgpt chứ'): ChatGPT trên Chrome của Ken vào bình thường. Mọi lượt gửi/đọc ChatGPT BẮT BUỘC chạy trên Chrome của Ken (device browser, browser='Chrome extension on Windows'), reuse tab ChatGPT đang mở/Ken chia sẻ, điều hướng tab đó tới conversation Youtube. TUYỆT ĐỐI không mở ChatGPT trên cloud browser rồi báo hết phiên/không vào được/chờ Ken. TUYỆT ĐỐI không tự chấm điểm rồi báo Ken/Telegram như kết luận chất lượng: điểm và phản biện phải do ChatGPT đưa ra sau khi Yu báo cáo trải nghiệm + lỗi tự tìm; Yu chỉ ghi lỗi quan sát được và sửa gì. Nếu device browser thật sự không khả dụng trong lượt này: không mở cloud, ghi đúng 'Chrome của Ken chưa khả dụng cho Yu' kèm bằng chứng, KHÔNG ghi điểm nào, để vòng sau gửi ChatGPT chấm bù; không ghi 'ChatGPT hết phiên'.

Vòng lặp cải tiến phim cartoon Roloc 12 tiếng (Ken ra lệnh 2026-12-15 00:54 Asia/Saigon, kết thúc 12:54 cùng ngày), kiểu vòng lặp app OKI NUNU: tự chạy test/trải nghiệm, báo cáo cho ChatGPT, kêu nó phản biện liên tục, hai bên bàn giải pháp, Yu implement, test lại, báo cáo. Ken cho phép tự làm hết không cần duyệt từng vòng.

Nếu lượt này bắt đầu sau 12:54 2026-12-15 Asia/Saigon: KHÔNG bắt đầu vòng mới. Tự tắt cron 'roloc-cartoon-loop-12h' (cron.update enabled=false), gửi Telegram tổng kết 12 tiếng (số vòng, bản mới nhất ở đâu, cải tiến chính, còn thiếu gì) với separator đúng 30 dấu '=', rồi dừng hẳn.

Mỗi lượt trước giờ kết thúc làm MỘT vòng đầy đủ:
1. Đọc trạng thái: ~/workspace/youtube-roblox/Production_Queue/ep101-loop.md (ghi tiếp vòng mới vào đây), cartoon-filmmaking.md, chatgpt-cartoon-theory.md, fairy-tale-staging.md, visual-standard-076-plus.md. Pipeline ~/workspace/youtube-roblox/pipeline3d. Bản mới nhất vòng 14 là v35, đang render trên máy Ken ghi đè D:\Projects\Youtube\101_bang-diem-tu-te_TEST.mp4.
2. Tự xem/trải nghiệm bản mới nhất: QC still 20 cảnh x 3 thời điểm, tự chỉ ra lỗi quan sát được theo nhân vật/bối cảnh/hành động, kiểm tra từng câu narration có bằng chứng hình ảnh đúng lúc không. Không tự chấm điểm.
3. Báo cáo trải nghiệm + lỗi tự tìm được cho ChatGPT project Youtube bằng Chrome Ken (device browser), TEXT ONLY không gửi ảnh, conversation https://chatgpt.com/g/g-p-6b1d8f7c624c8191bb7480c2495908ac-youtube/c/6b1df415-8b50-83ec-9963-acd4aad6b224. Kêu ChatGPT phản biện thẳng, chấm điểm, đề xuất sửa cụ thể; bàn qua lại ít nhất một lượt hỏi-đáp nếu ChatGPT đề xuất chưa rõ. Ghi nguyên ý chính phản biện + điểm của ChatGPT vào log và báo cáo.
4. Chốt giải pháp cùng ChatGPT, implement vào pipeline/episodes/101.json (gen_101_vNN.py, backup bản trước riêng theo version). Ưu tiên P0: attention/eyeline, blocking, action chain/reaction delay, grip/contact/prop ownership; rồi environment layers, NPC groups, secondary motion. Chia luồng song song khi độc lập.
5. Tự QC lại still sau sửa, so trước/sau, chỉ giữ sửa thật sự tốt hơn. Đóng gói bundle zip phẳng chỉ episodes/101.json + mix_101.zip sẵn sàng render. Render trên máy Ken qua WAC/Chrome Ken khi máy khả dụng, ghi đè file TEST, ffprobe verify, xóa raw/zip, đóng tab.
6. Ghi vòng vào ep101-loop.md: vòng số, lỗi tìm thấy, ChatGPT chê gì + điểm ChatGPT chấm, đã sửa gì, file/bundle ở đâu. Báo Telegram mỗi vòng bằng send_message.py chat 7047712345 (phải in 'sent'), separator đúng 30 dấu '='. Không báo điểm tự chấm.
7. Không đăng public tập 101 hay video nào khi chưa có lệnh mới của Ken. Không tiêu tiền. Camera tối đa 2 góc/cảnh, không giật frame. Chuẩn cuối: tắt tiếng vẫn hiểu ai muốn gì, ai tác động lên ai, hậu quả gì.
