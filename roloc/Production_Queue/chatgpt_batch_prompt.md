# Prompt gửi ChatGPT — lô kịch bản (hộp thoại riêng trong project Youtube, mỗi lô 1 hộp thoại)

Báo cáo nhanh: pilot #001 "Ba tiếng gõ lúc 3 giờ sáng" đã sản xuất xong bản 2D (59,9s, QC đạt, đã chuyển vào D:\Projects\Youtube\Final_Videos). Ken xem xong yêu cầu nâng cấp: làm 3D thật, nhân vật đẹp hơn, giọng kể vui cuốn (không đọc kiểu chuyện ma), xây hẳn một thế giới có dàn nhân vật cố định, và sản xuất 20 video để Ken up dần.

Đã chốt với Ken:
- Thế giới: thị trấn Mười Ba. Dàn nhân vật cố định, ngoại hình không đổi: Nam (17, tóc xanh dương dựng nổi — dấu hiệu nhận diện, da trắng nhạt, áo sọc trắng-xanh, quần navy, giày trắng), Linh (17, bạn thân: tóc dài hồng, áo trắng, váy navy, giày hồng), Mẹ (tóc búi, áo xanh ngọc), ông Tư (65, hàng xóm: mũ flat cap, râu bạc, áo xanh lá). Nhân vật đơn giản, không cánh/phụ kiện rườm rà.
- MỖI TẬP LÀ MỘT VŨ TRỤ SONG SONG ĐỘC LẬP (kiểu Family Guy): tập hôm nay không ảnh hưởng tập ngày mai, không nối hậu quả, xem tập nào trước cũng hiểu. Chỉ giữ nguyên thị trấn + tên/ngoại hình nhân vật + địa điểm.
- Giọng kể: nam trung, vui, nhanh, kể như kể chuyện cho bạn nghe — không trầm buồn kiểu chuyện ma. Lời kể viết theo giọng đó: có "nè", "nha", "cơ mà" vừa phải, câu ngắn, hook 2 giây đầu.
- Sản xuất 3D bằng Three.js (nhân vật blocky bo góc, đèn/bóng thật, phụ đề karaoke từng chữ), bối cảnh dùng lại được: phố ban ngày/đêm/bình minh, phòng khách, cửa nhà, hành lang, phòng ngủ, lớp học, hành lang trường, thang máy, siêu thị, bến xe buýt, phòng tắm gương, mặt tiền nhà. Ưu tiên cảnh sáng ban ngày như kênh mẫu.
- Mẫu tham chiếu Ken chỉ định: Rô Tới Chơi (@rotoichoi, 789k sub, 676M view). Học công thức content của họ, không copy nhân vật: mở đầu "Ở thế giới này, cứ X là Y", nhân vật thấy luật có lợi nên lợi dụng, luật quay lại cắn, twist + bài học nhẹ cuối tập; tiêu đề ngắn 2-5 chữ gợi tò mò (kiểu "Vứt là mất", "Bùn quý hơn vàng"); không chỉ kinh dị — trộn hài, cảm động, kỳ ảo đời thường.
- Mỗi tập 45–58 giây, 8–9 cảnh, tổng lời kể 120–145 từ, mỗi cảnh 1 câu kể.

Nhiệm vụ của bạn: viết kịch bản sản xuất được ngay cho LÔ {BATCH} gồm 5 tập {EPS}. Tập 001 đã có (ba tiếng gõ). Ý tưởng đã có sẵn: 002 lớp học không có học sinh, 003 tầng thứ 13, 004 siêu thị không có quầy thu ngân, 005 ngôi nhà không có số, 006 chuyến xe buýt cuối cùng — dùng các ý này trước, tập còn lại tự nghĩ luật mới, không trùng luật nhau, mỗi tập một địa điểm chính khác nhau trong thị trấn, có ít nhất 2 nhân vật trong dàn xuất hiện (không phải tập nào cũng chỉ mình Nam), twist cuối tập rõ, câu kết gợi comment.

Định dạng trả lời cho MỖI tập, đúng cấu trúc này để Yu đưa thẳng vào pipeline:
TẬP {số} — {tiêu đề ngắn 2-5 chữ}
Hook: {câu hook hiện chữ đầu video}
Luật: {luật của tập, 1 câu}
Cảnh 1 | bối cảnh: {chọn trong danh sách bối cảnh trên} | nhân vật: {tên + biểu cảm: cười/sợ/buồn/trống rỗng/cười rợn + hành động: đứng yên/đi bộ/run/chỉ tay/vẫy tay/xem điện thoại/gõ cửa/quay người/lùi lại/xuất hiện/biến mất} | kể: "{câu lời kể}" | phụ đề: "{phụ đề}" | SFX: {gõ cửa/điện thoại reo/tiếng rít/tim đập/tiếng kẽo kẹt/gió/chim hót/không}
... đủ 8–9 cảnh ...
Ghi chú twist: {1 câu}

Không viết lời dẫn dài ngoài kịch bản. Nếu thấy hướng này có vấn đề lớn, nói ngắn ở đầu rồi vẫn viết kịch bản.
