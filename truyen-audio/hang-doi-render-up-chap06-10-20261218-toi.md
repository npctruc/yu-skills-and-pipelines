# Audio chap6-10 + render cuốn chiếu + lịch tối 18/12/2026

Kiểm tra 19:15-19:20 18/12/2026 Asia/Saigon.

## Audio chap6-10: ĐỦ 20/20 trên Drive yu-transfer, đã tải về Yu + verify
- Máy Ken đã chạy xong sáng nay: CNND6-10 HoaiMy mp3 (09:10-09:41), PT6-10 HoaiMy mp3 (09:49-10:23), HTST6-10 Korva Phương Linh wav (09:22-10:29), STTH6-10 Korva wav (10:45-11:55). Mỗi chap đủ audio+srt (+json Korva).
- Đã tải về `audio-chap06-10/downloaded/` (50 file), size khớp Drive, ffprobe duration 287-343s/chap, SRT cue cuối khớp duration (~0.3s chênh). Giữ audio Yu cho FULL BỘ; xóa bản Ken/Drive sau up/xác minh từng chap.
- Korva wall ~960-1180s/chap (16-20 phút, RTF ~3.1-3.4, CUDA) — chậm hơn đo 6 phút/chap trước, lưu ý khi lên lịch TTS đợt sau.

## Render chap6-10: đang chạy cuốn chiếu 4 bộ song song
Chuẩn 1920x1080 30fps, 18 panel/72 segment, sub cháy, logo, loudnorm -14, jobs=1.
- HTST6-10 -> render-htst/htst-chap-06..10.mp4, pack render-htst/upload-pack-htst-chap06-10.md
- CNND6-10 -> render-cnnd/cnnd-chap-06..10.mp4, pack render-cnnd/upload-pack-cnnd-chap06-10.md
- PT6-10 -> render-pt/pt-chap-06..10.mp4, pack render-pt/upload-pack-pt-chap06-10.md (đổi giọng Phương Linh->HoaiMy từ chap6, ghi chú desc chap6)
- STTH6-10 -> render-stth/stth-chap-06..10.mp4, pack render-stth/upload-pack-stth-chap06-10.md
Parent browser Chrome Ken up từng video một khi mp4 xong + verify ffprobe, kiểm tra Studio tránh trùng, cài đặt không trẻ em/Tiếng Việt/AI Yes/paid No, up xong xóa mp4 Yu.
Lịch đề xuất chap6-10 (parent/Ken chốt, né Kho 19:30): mỗi bộ 1 tối 17:30/18:30/20:00/21:00/22:00 — HTST 19/12 (xung đột STTH1-5 dự kiến 19/12, cần chốt thứ tự), CNND 20/12, PT 21/12, STTH6-10 22/12. Hoặc xoay vòng mỗi ngày 1 chap/bộ nếu Ken muốn.

## Lịch tối nay 18/12/2026 (đã hẹn giờ, GMT+7)
- 17:30 HTST chap1 (ioRsboAbxCE), 18:00 PT chap1, 18:30 HTST chap2, 19:00 PT chap2
- 19:30 Kho Phế Liệu chap12 (AJucTOA4uLc)
- 20:00 HTST chap3, 20:30 PT chap3, 21:00 HTST chap4, 21:30 PT chap4, 22:00 HTST chap5, 22:30 PT chap5
Không cần up thêm tối nay; chỉ kiểm tra Studio các mốc trên mở đúng giờ. STTH1-5 tối 19/12, Kho13-16 19-22/12 19:30, Kho17-20 còn chờ up hẹn 23-26/12 (pack story-china/upload-pack-chap17-20.md).
