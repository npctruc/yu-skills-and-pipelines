# Chạy máy Ken + render chap 6–10 — handoff 2026-12-18 08:40

## Đã xong: thay zip Drive bản sửa (verify MD5 khớp local)
- hoaimy-pack-chap06-10.zip: 32.028B, MD5 0611c3f2c980d8347a8f41ab95bb4f12, SHA256 3bf992b9aef3cf3390d57af4f121891c9462471bf1cda974f93b7d6a4627ad4b — https://drive.google.com/file/d/1hoCbKh7iCI5VJNJuIdstfLsSTHdlyMCh/view?usp=drivesdk
- korva-pack-chap06-10.zip: 31.670B, MD5 f12485d394e0281a3cf803a6c1488f5a, SHA256 843c8c42de95a8c52d3a6cba8b9ef9b2182c572d7c55195f37346249d5f3ae56 — https://drive.google.com/file/d/1Y9eKXamOAOPlyl2wXh2jue7M1T8Xwfo8/view?usp=drivesdk
- Cả hai trong yu-transfer (parent 1ogF-TkSTqSVf3H3Cm3Onm3f9wEEySBCV), modified 08:40 18/12/2026. Drive lúc 08:40 chưa có audio chap 06–10 nào.

## Parent giao browser Chrome của Ken (WAC PowerShell, KHÔNG remote desktop)
Mọi thứ D:\Projects, không ghi C:. Chờ Drive desktop đồng bộ 2 zip về D:\Projects\yu-transfer (kiểm tra size 32028/31670), rồi:
1. Giải nén cả 2 zip vào D:\Projects\truyen-audio\chap06-10 (ra hoaimy-pack\ + korva-pack\).
2. Chạy nền song song: hoaimy-pack\run_hoaimy_chap06-10.ps1 (CNND+PT HoaiMy, venv D:\Projects\truyen-audio\hoaimy\venv) và korva-pack\run_korva_chap06-10.ps1 (HTST+STTH Korva Phương Linh, venv D:\Projects\truyen-audio\korva\venv, CUDA). Log ra file trong D:\Projects\truyen-audio\chap06-10\.
3. Kiểm tra không có tiến trình TTS cũ chạy trùng trước khi chạy. HoaiMy rate-limit close 1006 thì retry backoff; script chỉ ALL_OK khi đủ 10/10 mỗi pack.
4. Xong từng chap script tự copy mp3+srt (HoaiMy) / wav+srt+json (Korva) vào D:\Projects\yu-transfer. Báo log + ALL_OK thật, không báo xong khi chưa đủ.

## Render chap 6–10 (chờ audio về Drive)
Assets verify 18/12: CNND/HTST/PT/STTH chap 6–10 đều đủ 18 panel/chap + thumbnail/chap.
- CNND: chu-nhan-nghia-dia/panels/chapNN-panel-01..18.jpg, thumbnails/thumbnail-chapNN.jpg
- HTST: he-thong-sinh-ton/panels/chap-NN/chapNN-panel-01..18.jpg, thumbnails/thumbnail-chap-NN.jpg
- PT: classic-phong-than/panels/chapNN-panel-01..18.jpg, thumbnail-chapNN.jpg (đổi giọng Phương Linh→HoaiMy từ chap 6, ghi chú desc/pinned)
- STTH: sung-thu-tien-hoa/panels/chapNN-panel-*, thumbnails/thumbnail-chap-NN.png
Audio về: tải từ Drive yu-transfer, verify duration/SRT/ASR spot-check, render pipeline/render_panel.py 1920×1080 30fps, 72 segment/chap (~4s), phụ đề cháy, logo, loudnorm −14 LUFS, jobs=1 tránh race tmp. Up xoay vòng dời sớm; up/xác minh xong xóa mp4 Yu + audio Ken/Drive, giữ audio Yu cho FULL BỘ.
