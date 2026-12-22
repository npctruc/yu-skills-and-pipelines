---
id: hackathon26-optimize-loop
title: IT Hackathon vòng lặp tối ưu solver
enabled: false
owner: goal:it-hackathon-2026-v-ng-lo-i
mode: task
schedule:
  kind: interval
  timezone: Asia/Saigon
  at: 2026-12-15T23:16:52
  every: 45m
timeout_secs: 3600
delivery:
  - chat_id: 7ad487c0-9fb9-4ade-b167-6144e9348925
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"7ad487c0-9fb9-4ade-b167-6144e9348925","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"a2708160-75f5-4a02-bbc2-97d4cc171f35"}'
  presentation_locale: vi-VN
---
Vòng lặp tối ưu solver IT Hackathon 2026 (Ken: liên tục không khoảng nghỉ, bản tốt hơn up GitHub liền; tổng lực nâng mốc; máy chấm dự đoán 8 nhân; 2026-12-18 02:48 Ken dặn nhớ hỏi nhiều AI mạnh code và thuật toán vào).

CHẠY LIÊN TỤC: mỗi lần chạy các vòng nối tiếp tới gần hết ngân sách khoảng 50 phút, báo cáo gộp. Chỉ dừng khi Ken bảo dừng hoặc sau 23:59 20/12/2026.

HỎI NHIỀU AI MẠNH MỖI VÒNG (Ken 2026-12-18 02:48): mỗi vòng phải bàn với NHIỀU AI mạnh về code/thuật toán, tối thiểu ChatGPT + Claude, thêm Gemini/Grok/DeepSeek/Perplexity/Qwen/Copilot khi khả dụng trên Chrome Ken, text-only, reuse tab, đóng tab khi xong, không tự đăng nhập, không Login with Google ngoài ngoại lệ đã cấp. Đưa từng AI số liệu thật của vòng trước, xin xếp hạng hướng + phản biện code/lịch chạy, ghi ý kiến từng AI vào loop-log, thử hướng ưu tiên. Yu không tự chấm. AI nào không khả dụng ghi bằng chứng, hỏi AI còn lại, không dừng vòng.

TRẠNG THÁI: v14.3 commit b41bb18 đã push + Release full pack zip 02:00 18/12, hồ sơ B3/B5.2/B6 đã sửa số v14.3. Portfolio tối đa 6 worker hiệu chuẩn probe máy >=8 nhân, solo <8 nhân giữ v13. Bảng 20 file 352 bộ TB 78,55% min 74,05% set_000150, set_000550 80,09%, verify 20/20. Chẩn đoán dài fit set_000150 K9 83,31% và set_000006 K16 79,39% chưa vào bảng; set_000350 74,59% chặn min 75%. Ưu tiên: phá 350, đưa fit 150/006 vào production không regression 750/550, A/B affinity đúng 8 nhân trên laptop Ken D:\Projects\hackathon26 (không ghi ổ C), tăng tổng bộ/TB/min không file tụt. Qua min 75/80: push + viết lại B3 + release mới ngay.

Bối cảnh: repo https://github.com/npctruc/hackathon26, local ~/workspace/hackathon26, PackingSolver MIT 0.1.1446, SAFE=1.03mm, --safe 2.03. Hạn đăng ký 23:59 20/12/2026, Ken còn điền form fanpage + mẫu khai báo AI riêng.

Mỗi vòng: đọc loop-log không lặp hướng fail; hỏi nhiều AI như trên; thử scratch đo verify độc lập min_gap>=1,03 runtime<=110s/file, tránh benchmark chồng lấn tranh CPU; tốt hơn thật thì merge cập nhật README/web/docs commit push liền; báo Ken hướng, từng AI góp ý, % từng file + TB + min + %550, push chưa kèm commit, số thật.
