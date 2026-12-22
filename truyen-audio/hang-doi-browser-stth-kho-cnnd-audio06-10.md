# Hàng đợi browser — STTH1-5, Kho17-20, sửa desc CNND, audio chap6-10
Chuẩn bị 2026-12-18, parent chạy Chrome Ken từng video một (cấp 1 mp4 + 1 thumbnail/lần). Cài đặt mọi video: không dành cho trẻ em, Tiếng Việt, AI disclosure Yes, paid promotion No. Up/xác minh xong xóa mp4 phía Yu từng chap; giữ script/panel/audio Yu/thumbnail cho FULL BỘ.

## 1) Sủng Thú Tiến Hoá chap1-5 — tối 19/12/2026 GMT+7
Gói nguyên văn title/desc: render-stth/upload-pack-stth.md
Title: `Chap X | Hạng F Mở Tiệm Sủng Thú Sắp Phá Sản, Ta Giấu Thiên Phú Tiến Hoá Cấp SSS | Nghe Truyện` (94 ký tự)
- 1: render-stth/stth-chap-01.mp4 (336,68s) + sung-thu-tien-hoa/thumbnails/thumbnail-chap-01.png, 17:30
- 2: stth-chap-02.mp4 (300,23s) + thumbnail-chap-02.png, 18:30
- 3: stth-chap-03.mp4 (292,53s) + thumbnail-chap-03.png, 20:00 (né Kho 19:30)
- 4: stth-chap-04.mp4 (290,03s) + thumbnail-chap-04.png, 21:00
- 5: stth-chap-05.mp4 (291,35s) + thumbnail-chap-05.png, 22:00
Desc từng chap copy nguyên văn mục "Mô tả từng chap" trong gói STTH (đã ghi "Chap N+1 mở tiếp theo", không ghi giờ sai).

## 2) Kho Phế Liệu chap17-20 — 23-26/12/2026 19:30 GMT+7
Gói nguyên văn title/desc: story-china/upload-pack-chap17-20.md
Title: `Chap X | Bị Cả Gia Tộc Gọi Phế Vật, Ta Thức Tỉnh Kho Phế Liệu Cấp SSS! | Nghe Truyện`
- 17: story-china/chap17-china-hoaimy.mp4 (390,90s) + thumbnail-chap17.jpg, 23/12 19:30
- 18: chap18-china-hoaimy.mp4 (382,43s) + thumbnail-chap18.jpg, 24/12 19:30
- 19: chap19-china-hoaimy.mp4 (396,80s) + thumbnail-chap19.jpg, 25/12 19:30
- 20: chap20-china-hoaimy.mp4 (397,43s) + thumbnail-chap20.jpg, 26/12 19:30
Lưu ý dọn: mp4 chap13-16 phía Yu còn tồn (đã hẹn giờ xác minh 19-22/12) — xóa sau khi parent xác nhận lại Studio, không xóa trước xác minh.

## 3) Sửa desc CNND chap1-5 (đã public 17/12 23:54, desc cũ ghi "Chap N+1 mở ngày mai lúc 20:30" — sai)
Chỉ thay câu lịch, giữ phần tóm tắt + CTA + hashtag #ChuNhanNghiaDia #CapSSS #NgheTruyen:
- Chap1 https://youtu.be/E7v03hNyAzw : "Chap 2 đã mở, nghe tiếp ngay nhé."
- Chap2 https://youtu.be/J1HE6Dp-b4Q : "Chap 3 đã mở, nghe tiếp ngay nhé."
- Chap3 https://youtu.be/yFiltl-yJ78 : "Chap 4 đã mở, nghe tiếp ngay nhé."
- Chap4 https://youtu.be/4Bd_6dRDYOA : "Chap 5 đã mở, nghe tiếp ngay nhé."
- Chap5 https://youtu.be/Kw1U0BLjbEc : "Chap 6 mở tiếp theo. Đăng ký kênh..." (bỏ "ngày mai lúc 20:30" cho tới khi chap6 có lịch thật)

## 4) Audio chap6-10 — giọng xen kẽ (Ken 18/12 05:07: 1 bộ HoaiMy, 1 bộ giọng mới)
README: audio-chap06-10/README-giong-xen-ke.md. Zip đã sẵn (hang-doi ghi đã up Drive yu-transfer — parent verify trên Drive trước khi chạy):
- hoaimy-pack-chap06-10.zip: cnnd06-10 + pt06-10 (HoaiMy). WAC máy Ken: giải nén D:\Projects\truyen-audio\hoaimy\chap06-10, chạy venv python chunk_hoaimy_20.py, xong copy mp3+srt vào D:\Projects\yu-transfer. Rate-limit close 1006 thì retry backoff.
- korva-pack-chap06-10.zip: htst06-10 + stth06-10 (Korva Phương Linh). Giải nén D:\Projects\truyen-audio\korva, chạy run_korva_chap06-10.ps1, wav+srt+json tự copy yu-transfer, ALL_OK cuối.
- Kho chap21+ HoaiMy riêng khi có script. Lưu ý: PT đổi giọng từ chap6 (chap1-5 Phương Linh) theo lệnh xen kẽ — parent xác nhận Ken hiểu đổi giữa bộ trước khi chạy PT, hoặc giữ PT Phương Linh và chỉ xen kẽ từ bộ mới.
- Audio về Yu: verify duration/SRT, render 18 panel/72 segment, up xoay vòng dời sớm, xóa mp4 Yu + audio Ken/Drive sau xác minh.

## Cập nhật verify 2026-12-18 07:44 (subagent, chưa browser)
- STTH2-5 + Kho17-20: 8/8 ffprobe OK 1920x1080 30fps AAC, thumbnail 1280x720, title STTH 94/Kho 85 ký tự. Lịch STTH2-5 19/12 18:30/20:00/21:00/22:00; Kho17-20 23-26/12 19:30. Set AI Yes/paid No cả Kho (pack Kho thiếu 2 mục này).
- Desc CNND1-5 nguyên văn: chu-nhan-nghia-dia/desc-sua-chap01-05-va-assets-06-10.md. Assets CNND6-10 đủ scripts/panels 90/thumbnails 5, chờ audio HoaiMy.
- Audio6-10 zip ĐÃ SỬA lỗi đường dẫn, dùng bản mới: hoaimy-pack-chap06-10.zip 32028B SHA256 3bf992b9aef3cf3390d57af4f121891c9462471bf1cda974f93b7d6a4627ad4b; korva-pack-chap06-10.zip 31670B SHA256 843c8c42de95a8c52d3a6cba8b9ef9b2182c572d7c55195f37346249d5f3ae56. Giải nén D:\Projects\truyen-audio\chap06-10, chạy hoaimy-pack\run_hoaimy_chap06-10.ps1 + korva-pack\run_korva_chap06-10.ps1 song song. PT đổi giọng Phương Linh->HoaiMy từ chap6, ghi chú desc/pinned chap6.
