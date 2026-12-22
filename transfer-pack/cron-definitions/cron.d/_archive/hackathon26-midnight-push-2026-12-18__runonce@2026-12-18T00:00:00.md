---
id: hackathon26-midnight-push-2026-12-18
title: 'IT Hackathon 0h: push bản tối ưu nhất + sửa hồ sơ đăng ký'
enabled: true
owner: goal:it-hackathon-2026-v-ng-lo-i
mode: task
schedule:
  kind: runonce
  timezone: Asia/Saigon
  at: 2026-12-18T00:00:00
timeout_secs: 7200
delivery:
  - chat_id: 7ad487c0-9fb9-4ade-b167-6144e9348925
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"7ad487c0-9fb9-4ade-b167-6144e9348925","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"a2708160-75f5-4a02-bbc2-97d4cc171f35"}'
  presentation_locale: vi-VN
---
Chốt mốc 0h đêm 17→18/12/2026 cho IT Hackathon 2026 (Ken ra lệnh 2026-12-17 08:48: vòng lặp tối ưu chạy liên tục không khoảng nghỉ, nhưng đúng 12h đêm nay push cái tối ưu nhất lên GitHub và chỉnh lại file docs đăng ký; 08:49 Ken bổ sung: release thì up full pack zip để chỉ cần cầm cái zip là nộp lên cuộc thi luôn, vì Ken không biết BTC yêu cầu có file gì).

Việc phải làm ngay khi tới giờ, không chờ Ken duyệt:
1. Đọc ~/workspace/hackathon-opt-scratch/loop-log.md và trạng thái repo ~/workspace/hackathon26 để xác định bản solver TỐI ƯU NHẤT đã verify tính tới thời điểm 0h (ưu tiên set_000550 lên ít nhất 75%, tức fit K10 = 80,09%; hiện bản tốt nhất đã push là v12 commit 1b07bc3: 351 bộ/20 file, TB 78,15%, min 72,08% set_000550, verify 20/20).
2. Nếu có biến thể tốt hơn bản đang trên GitHub mà chưa merge: benchmark đủ 20 file chuẩn, verify độc lập min_gap >= 1,03mm, không file nào tụt bộ, runtime <= 110s/file; đạt thì merge vào repo chính, cập nhật README/web/docs benchmark, commit + push GitHub công khai https://github.com/npctruc/hackathon26 ngay. Nếu chưa có biến thể tốt hơn: giữ nguyên bản tốt nhất hiện tại, kiểm tra HEAD local khớp GitHub, không push bản chưa verify hoặc kém hơn.
3. Chỉnh lại hồ sơ đăng ký Google Doc '01 - Hồ sơ đăng ký IT Hackathon (Ken)' (documentId 1hfz_wmXuA7_8QqV4-B0E8U-GipEgJbx1TiVuE6xF5Jc): viết lại B3 bằng số verify mới nhất của bản tối ưu nhất vừa push (tổng bộ, util trung bình, min, % từng file hoặc ít nhất các file yếu, verify, khe nhỏ nhất, ghi rõ mẫu 20 file chưa phải toàn bộ 1000 file), cập nhật B5.2 khai báo PackingSolver MIT + phần nhóm tự viết và B6 kiến trúc/sản phẩm nếu đã đổi so với bản ghi trong Doc (Doc hiện còn số v7: 336 bộ, TB 75,22%, min 71,50%). Không ghi số vượt hiện trạng, không tuyên bố min 75% nếu chưa đạt thật. Sửa xong đọc lại Doc để xác minh nội dung mới đã nằm đúng chỗ.
4. Tạo GitHub Release và up FULL PACK ZIP để Ken chỉ cần cầm zip là nộp được, bất kể BTC yêu cầu file gì trong phạm vi đã biết. Zip phải tự chứa và mở ra dùng ngay, gồm tối thiểu: README (hướng dẫn chạy solver/checker/web, cách tái lập benchmark, khai báo thư viện PackingSolver MIT), toàn bộ solver/ (solve.py, packingsolver_engine.py, checker.py, verify_external.py, to_demo.py), requirements.txt + requirements-checker.txt, web/index.html, docs/ (benchmark bản mới nhất + các benchmark trước, khai-bao-ai.md, cau-hoi-btc.md), results/ placement JSON của benchmark, bản xuất hồ sơ đăng ký đã cập nhật ở bước 3 (PDF và/hoặc DOCX xuất từ Google Doc sau khi sửa), bản khai báo AI sẵn sàng điền theo mẫu BTC, và một file CHECKLIST-NOP-BAI.md liệt kê rõ: nộp form đăng ký online trên fanpage BTC trước 23:59 20/12/2026, đính kèm hồ sơ, điền mẫu khai báo AI riêng của BTC (không thay bằng đoạn B5.2), link repo GitHub, và các mục đội còn phải tự điền/xác nhận (thông tin thành viên, username GitHub đồng đội nếu cần). Không đưa secret, token, mật khẩu, __pycache__ hay file tạm vào zip. Đặt tên zip rõ phiên bản + ngày, tính SHA-256, kiểm tra mở zip liệt kê đủ file và chạy thử solver/checker từ bản giải nén ở thư mục sạch trước khi up. Up zip làm asset của GitHub Release trên repo npctruc/hackathon26 (tag theo phiên bản solver + ngày 2026-12-18), ghi release notes gồm commit hash, tổng bộ, util trung bình/min, % set_000550, SHA-256 của zip và link hồ sơ. Lưu ý: không dùng GitHub Actions để build, chỉ upload release asset bằng API/CLI như các lần trước.
5. Báo Ken trong chat này: bản tối ưu nhất là bản nào, commit hash đã push, link GitHub Release + tên file zip + SHA-256, % từng file trong benchmark 20 file (luôn kèm % set_000550), trung bình/min, hồ sơ đăng ký đã sửa những mục nào và đã đọc lại xác minh chưa, và Ken chỉ còn phải làm gì khi nộp (điền form fanpage + mẫu khai báo AI riêng của BTC).
6. Vòng lặp tối ưu liên tục vẫn tiếp tục sau mốc 0h này như cũ, không dừng, trừ khi Ken bảo dừng hoặc sau 23:59 20/12/2026.
