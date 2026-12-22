# Bàn giao: Kho 18–20, audio 6–10 máy Ken, render chap 6–10
Verify 2026-12-18 08:18 Asia/Saigon (subagent, không có live browser).

## 1) Kho Phế Liệu chap 18–20 — sẵn sàng up, chờ Chrome của Ken
ffprobe verify lại: cả 3 h264 1920×1080 30fps + AAC, thumbnail 1280×720.
- Chap 18: story-china/chap18-china-hoaimy.mp4, 382,43s, 59.959.334B + story-china/thumbnail-chap18.jpg — lịch 24/12/2026 19:30 GMT+7
- Chap 19: story-china/chap19-china-hoaimy.mp4, 396,80s, 59.405.184B + story-china/thumbnail-chap19.jpg — lịch 25/12/2026 19:30 GMT+7
- Chap 20: story-china/chap20-china-hoaimy.mp4, 397,43s, 59.459.930B + story-china/thumbnail-chap20.jpg — lịch 26/12/2026 19:30 GMT+7
Title/desc nguyên văn: story-china/upload-pack-chap17-20.md (mục chap 18/19/20).
Cài đặt: không dành cho trẻ em, Tiếng Việt, AI disclosure Yes, paid promotion No, People & Blogs, không playlist/tags.
Parent cấp 1 mp4 + 1 thumbnail/lần, kiểm tra Studio content list trước mỗi chap tránh up trùng, xác minh "Đã lên lịch" đúng ngày giờ, xong xóa mp4 phía Yu từng chap.

## 2) Audio chap 6–10 — CHƯA chạy, pack trên Drive là bản cũ
- Drive yu-transfer (kiểm tra 08:18): KHÔNG có audio chap 06–10 nào (chỉ chap 01–05). Render chap 6–10 chưa làm được vì thiếu audio.
- ⚠️ Zip trên Drive là bản CŨ lỗi đường dẫn: hoaimy-pack-chap06-10.zip 30.887B, korva-pack-chap06-10.zip 31.035B (modified 07:14 18/12).
- Bản ĐÃ SỬA local: audio-chap06-10/hoaimy-pack-chap06-10.zip 32.028B SHA256 3bf992b9aef3cf3390d57af4f121891c9462471bf1cda974f93b7d6a4627ad4b; audio-chap06-10/korva-pack-chap06-10.zip 31.670B SHA256 843c8c42de95a8c52d3a6cba8b9ef9b2182c572d7c55195f37346249d5f3ae56.
- Parent cần: thay 2 zip trên Drive yu-transfer bằng bản local đã sửa, rồi qua WAC máy Ken (không remote desktop, mọi thứ D:\Projects) chạy theo audio-chap06-10/README-giong-xen-ke.md. Giọng xen kẽ: CNND+PT HoaiMy, HTST+STTH Korva Phương Linh (PT đổi giọng từ chap 6, ghi chú desc/pinned).
- Audio xong copy về yu-transfer; Yu tải về verify duration/SRT trước render.

## 3) Render chap 6–10 — assets đủ, chỉ chờ audio
Verify 18/12: cả 4 bộ CNND/HTST/PT/STTH chap 6–10 đều đủ script + 18 panel/chap + thumbnail/chap.
- CNND: chu-nhan-nghia-dia/scripts/chap-06..10.txt, panels/chapNN-panel-01..18.jpg, thumbnails/thumbnail-chapNN.jpg
- HTST: he-thong-sinh-ton/scripts/chap-06..10.txt, panels/chap-NN/chapNN-panel-01..18.jpg, thumbnails/thumbnail-chap-NN.jpg
- PT: classic-phong-than/scripts/chap-06..10.txt, panels/chapNN-panel-01..18.jpg, thumbnail-chapNN.jpg
- STTH: sung-thu-tien-hoa/scripts, panels/chapNN-panel-*, thumbnails/thumbnail-chap-NN.*
Chuẩn render: 1920×1080 30fps, 18 panel/72 segment (~4s/segment), phụ đề cháy, logo, loudnorm −14 LUFS, audio chỉ giọng đọc, jobs=1 tránh race tmp. Xong up xoay vòng dời sớm, xóa mp4 Yu + audio Ken/Drive sau xác minh.
