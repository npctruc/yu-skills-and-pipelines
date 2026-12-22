# Phong Thần chap 1–5 — sản xuất 2026-12-17

## Tiêu đề duy nhất (chỉ đổi số chap)
Chap X | Tu Tiên 40 Năm Bị Sư Phụ Đuổi Xuống Núi, Ta Cầm Phong Thần Bảng Cấp SSS | Nghe Truyện

Thumbnail chữ (font thật Noto Sans Black ghép bằng PIL, không để model viết chữ):
CHAP X / PHONG THẦN / BẢNG SSS / TU 40 NĂM BỊ ĐUỔI XUỐNG NÚI — art Đát Kỷ trưởng thành (cover v3 sẵn có, áo đỏ vàng kín đáo, chín đuôi trắng), chỉ đổi số chap.

## Script (scripts/chap-01..05.txt)
- Chap 1: 1023 âm tiết (bản cũ 969 + CTA), backup scripts/backup-20261217/chap-01.txt
- Chap 2: 1088 âm tiết (bản cũ 1034 + CTA), backup scripts/backup-20261217/chap-02.txt
- Chap 3: 1179 âm tiết (bản cũ 1195, cắt 2 đoạn ~70 âm tiết + CTA), backup scripts/backup-20261217/chap-03.txt
- Chap 4: 978 âm tiết (mới: vào cung, Đát Kỷ thử quẻ, phong Hạ đại phu, cliffhanger Lộc Đài)
- Chap 5: 964 âm tiết (mới: can Lộc Đài, bỏ quan trốn, vợ bỏ đi, hướng sông Vị)
- CTA mỗi chap: 54 âm tiết cuối chap (đăng ký + bấm thích + hẹn chap sau), ước tính 13,5–14,3 giây ở 226–240 âm tiết/phút, trên chuẩn 10 giây. Thời lượng thật chỉ xác nhận sau TTS HoaiMy trên máy Ken.
- Lưu ý mạch: script cũ chap 2 đã gồm bán bột/bán trâu/bói quẻ, chap 3 đã là đốt Ngọc Thạch Tỳ Bà Tinh (series-plan xếp ở chap 3–4), nên chap 4–5 nối tiếp vào cung/Lộc Đài thay vì lặp lại.

## Panel
- 4 lưới 3x3 trong panels/grids/ (2560x1440), cắt 36 panel panels/ch01..ch05/ (8/7/6/6/9 panel), mỗi panel ~839x466.
- Nét: light novel painterly mềm, tóc sợi, mắt sáng; Khương Tử Nha áo vải xám xanh râu tóc bạc nhất quán; Đát Kỷ trưởng thành ~25 tuổi, mặt thon đẹp dễ thương, mắt hổ phách đỏ, áo đỏ vàng kín đáo, quạt đỏ, chín đuôi trắng (tai hồ ly theo character reference sẵn có).
- QC mắt thường: không chữ đọc được trong panel (ấn quan/quạt chỉ hoa văn), không bong bóng thoại/logo.
- CHƯA đủ mật độ render chuẩn ~5 giây/panel: 6–9 panel/chap ≈ 33–52 giây/panel nếu render ngay. Cần thêm lượt tạo lưới (khoảng 6 lưới/chap cho ~54 panel/chap) trước khi render, hoặc Ken duyệt ngoại lệ. Lượt này bị giới hạn 4 lần tạo hình nên chỉ dựng panel cảnh chính.

## Chưa làm / bước sau
- TTS HoaiMy +5% chạy trên máy Ken (D:\Projects\truyen-audio\hoaimy), lấy mp3/srt về rồi mới render 1920x1080 30fps, phụ đề cháy, loudnorm -14 LUFS. Audio cũ chap 1–3 trong audio/ là giọng tạm và script đã đổi, không dùng lại.
- Thumbnail dùng art Đát Kỷ cho cả 5 chap theo yêu cầu một tên duy nhất đổi số chap; Đát Kỷ xuất hiện thật từ chap 3, chap 1 chỉ nhắc tên, chap 2 chưa xuất hiện — Ken quyết giữ series art hay đổi art chap 1–2.
- Chưa đăng gì.
