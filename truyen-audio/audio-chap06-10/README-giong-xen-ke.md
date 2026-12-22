# Chap 6–10 — giọng xen kẽ theo bộ (Ken 2026-12-18 05:07: 1 bộ HoaiMy, 1 bộ giọng mới)

| Bộ | Giọng chap 6–10 | Lý do |
|---|---|---|
| Kho Phế Liệu | HoaiMy (giữ nguyên) | truyện hiện tại |
| Chủ Nhân Nghĩa Địa | HoaiMy | chap 1–5 HoaiMy, giữ mạch |
| Hệ Thống Sinh Tồn | Korva Phương Linh | chap 2–5 Phương Linh |
| Phong Thần | HoaiMy | xen kẽ; chap 1–5 Phương Linh, chuyển từ chap 6 theo lệnh xen kẽ |
| Sủng Thú Tiến Hoá | Korva Phương Linh | chap 1–5 Phương Linh |

## Gói chạy trên máy Ken (D:\Projects, qua Drive yu-transfer)
- `hoaimy-pack-chap06-10.zip`: scripts cnnd06-10 + pt06-10 + chunk_hoaimy_20.py (Edge TTS vi-VN-HoaiMyNeural +5%, tự quét *-chap-*.txt cùng thư mục, bỏ qua chap xong). Giải nén vào D:\Projects\truyen-audio\hoaimy\chap06-10, chạy venv python, xong copy mp3+srt vào D:\Projects\yu-transfer.
- `korva-pack-chap06-10.zip`: scripts htst06-10 + stth06-10 + korva_chapter.py + run_korva_chap06-10.ps1 (mọi thứ D:\Projects\truyen-audio\korva, venv sẵn, CUDA, copy wav+srt+json sang yu-transfer từng chap, ALL_OK cuối).
- HoaiMy rate-limit close 1006: retry backoff như run2.ps1 cũ. Korva ~6 phút/chap GPU.
- Audio về Yu: verify duration/SRT/ASR spot-check, render 1920×1080 30fps 18 panel 72 segment, loudnorm −14, up hẹn xoay vòng, xóa mp4 Yu + audio Ken/Drive sau xác minh.

## Cập nhật verify 2026-12-18 (Yu sửa zip, chưa chạy TTS)
- Lỗi cũ: HoaiMy quét txt cùng thư mục với .py nhưng scripts nằm trong `scripts\` → chạy ra 0 chap mà vẫn ALL_OK; Korva ps1 chờ `korva\scripts` nhưng zip giải nén thành `korva-pack\scripts`; HoaiMy thiếu run script/copy yu-transfer; Korva copy + ALL_OK bất kể lỗi. Đã sửa cả hai, đóng zip lại.
- Cách chạy đúng: giải nén cả 2 zip vào `D:\Projects\truyen-audio\chap06-10` (ra `hoaimy-pack\` + `korva-pack\`), chạy `hoaimy-pack\run_hoaimy_chap06-10.ps1` và `korva-pack\run_korva_chap06-10.ps1`. Venv dùng sẵn `D:\Projects\truyen-audio\hoaimy\venv` / `...\korva\venv`; TEMP/cache/output/yu-transfer đều D:\Projects; đủ 10/10 mới ALL_OK.
- CTA Sủng Thú chap6-10 kéo dài thêm 1 câu (28-34 → 53-59 âm tiết) cho chắc ≥10s.
- ⚠️ Phong Thần đổi giọng từ chap 6: chap 1-5 Phương Linh → chap 6-10 HoaiMy (xen kẽ theo Ken). Khán giả sẽ nghe đổi giọng giữa truyện; cân nhắc ghi chú ở mô tả/pinned comment chap 6.
