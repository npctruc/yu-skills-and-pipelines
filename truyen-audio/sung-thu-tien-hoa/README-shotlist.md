# Sủng Thú Tiến Hoá Cấp SSS — chap 1–5, trạng thái sản xuất

## Kịch bản (scripts/, lời kể thuần sẵn sàng TTS HoaiMy +5% trên máy Ken)
| File | Âm tiết | Ước tính @226 âm tiết/phút | CTA cuối chap |
|---|---|---|---|
| chap-01.txt | 1197 | ~5,30 phút | 67 âm tiết ~18s |
| chap-02.txt | 1077 | ~4,77 phút | 65 âm tiết ~17s |
| chap-03.txt | 1024 | ~4,53 phút | 67 âm tiết ~18s |
| chap-04.txt | 1004 | ~4,44 phút | 69 âm tiết ~18s |
| chap-05.txt | 1025 | ~4,54 phút | 73 âm tiết ~19s |

Tổng 5327 âm tiết. CTA mọi chap ≥10s (đăng ký + bấm thích + hẹn chap sau), nằm trong file kịch bản để TTS đọc luôn.
Nội dung theo outline truyện 5: 1 tiệm sắp phá sản/hạng F/thức tỉnh SSS · 2 mèo phế → nguyệt ảnh thần thú trước khách, Bạch Linh Nhi cho mượn tinh hạch · 3 Linh Nhi đến mua tiệm, cửu vĩ hồ quỳ phục, xé hợp đồng thành đối tác · 4 giải đấu, thỏ cấp thường hạ tê giác thép cấp quân chủ, bị phong toả vật liệu · 5 tập đoàn phá giá/phong toả, tiến hoá bằng vật liệu rẻ nhất, thư mời hiệp hội xếp hạng lại + Mộ Dung thách đấu (đuôi chap 6).

## Hình
- `panels/media-generation-japanese-light-novel-illustrat-0-d9629320-4f1a-4754-bfa4-14218adf5c49.webp` — character sheet Bạch Linh Nhi 21t (tóc trắng, mắt đỏ hồng, tai hồ ly trắng, trắng–đỏ, phồng má) + Diệp Phàm + cửu vĩ hồ + nguyệt ảnh thần thú + mèo xám, nét light novel Nhật.
- `panels/grids/` — 3 lưới 3×3 cảnh chap 1–5; đã cắt thành `panels/panel-01.png` … `panel-27.png` (panel 1–9 chap1–2, 10–18 chap3–4, 19–27 chap4–5; thứ tự cảnh trong bible/shotlist dưới).
- `thumbnails/thumbnail-chap-01.png` … `05.png` — 1280×720, CHAP X + SỦNG THÚ CẤP SSS (SSS vàng to), chữ ghép font thật Noto Sans Black, đúng dấu.
- QC mắt thường: mặt/tóc/mắt Linh Nhi nhất quán 3 lưới, không chữ rác/bong bóng thoại, thú đúng cảnh (mèo bạc cánh trăng, cửu vĩ hồ quỳ, thỏ đạp trăng hạ tê giác, cá chép vàng, hoả tước, rùa núi). Lưu ý: trang phục Linh Nhi ở sheet/lưới 1 hơi hở vai/ngực hơn chuẩn kín đáo — khi tạo panel loạt tiếp theo ghi rõ modest/high neckline; thumbnail đã crop phần mặt nên không lộ.

## Shotlist panel 1–27
1 Diệp Phàm quét tiệm sắp niêm phong · 2 Mộ Dung Phong + viêm lang ép bán tiệm · 3 mèo xám phế trong lồng · 4 mèo mở mắt bạc · 5 chạm kính, sợi sáng tiến hoá · 6 Linh Nhi dưới mưa trước tiệm · 7 Linh Nhi đưa tinh hạch trăng · 8 mèo tiến hoá cánh trăng · 9 nguyệt ảnh thần thú trước đám đông · 10 hàng khách xếp dài, thần thú sau quầy · 11 rùa đá ông lão, sợi sáng · 12 Linh Nhi + cửu vĩ hồ đến tiệm · 13 Linh Nhi đặt hợp đồng, phồng má · 14 cửu vĩ hồ quỳ phục Diệp Phàm · 15 xé hợp đồng, bắt tay đối tác · 16 giải đấu, thỏ Bánh Bao gặm cà rốt · 17 tê giác thép lao vào thỏ · 18 thỏ đạp trăng hạ tê giác · 19 phản phệ, Linh Nhi đỡ ở sàn đấu · 20 Mộ Dung Phong gọi điện phong toả · 21 kệ vật liệu rẻ (vỏ sò/đá cuội/lá khô/than) · 22 cá chép trong chậu nhựa, vỏ sò · 23 kim long ngư nhảy lên · 24 chim sẻ → hoả tước · 25 rùa đá → rùa núi · 26 Linh Nhi đắp khăn lạnh, phản phệ · 27 đọc thư mời hiệp hội, thần thú + thỏ bên cạnh.

## Chưa làm (cần bước tiếp, không bịa là xong)
- TTS HoaiMy +5%: chạy trên máy Ken `D:\Projects\truyen-audio\hoaimy` (VM không gọi được Edge TTS), xuất mp3+SRT, ffprobe thời lượng thật.
- Panel hiện 27 panel khởi đầu cho 5 chap (~5–6 panel/chap), CHƯA đủ chuẩn đổi panel mỗi ~5s (~55 panel/chap): cần tạo thêm lưới 3×3 theo shotlist mở rộng trước render, nếu không panel giữ quá lâu.
- Render 1920×1080 30fps zoom ≤3% tâm cố định, phụ đề cháy, -14 LUFS; đăng chỉ khi Ken duyệt video cụ thể.

## Bổ sung chap5 2026-12-17c (1 lưới 3x3)
- Trước chap5: 9 panel (panel-21..27 + chap05-panel-44,45). Thêm 9: `panels/chap05-panel-82.png` … `chap05-panel-90.png` (506x506) từ `panels/grids-bo-sung-20261217c/grid-chap05-bo-sung.webp`. Sau: chap5 = 18 panel.
- Cảnh 82-90: bảng trống + khách tụ trước tiệm · cậu bé vỏ sò/cát + sợi sáng tiến hoá cá chép · kim long ngư quanh cậu bé · chim sẻ + lá khô -> hoả tước · rùa đá/đá cuội -> rùa núi · hàng khách vật liệu rẻ · Mộ Dung Phong đập bàn, kho tinh hạch ế · Linh Nhi phồng má từ chối điện thoại gia tộc · Linh Nhi đóng tiệm sớm, Diệp Phàm phản phệ.
- QC: Diệp Phàm/Bạch Linh Nhi 21t tai hồ ly nhất quán, cổ áo cao ngực kín (vai vẫn hở kiểu off-shoulder ở 82/84/89/90 — kín hơn loạt cũ, không hở ngực), không chữ đọc được (bảng/giấy trống hoặc vệt mờ). Contact sheet: `panels/contact-chap05-bo-sung-20261217c.jpg`.
