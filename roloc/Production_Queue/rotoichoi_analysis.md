# Phân tích @rotoichoi (Rô Tới Chơi) — áp dụng cho Thành phố Roloc 021–030
Ngày phân tích: 2026-12-13. Phương pháp: yt-dlp lấy metadata 12 video + tải 4 video tiêu biểu về /tmp, trích frame mỗi 4s (contact sheet), đếm cắt cảnh bằng ffmpeg scene-detect (ngưỡng 0.4), đo volume. Chỉ phân tích kỹ thuật, không sao chép asset/kịch bản.

## 1. Số liệu đo trực tiếp (metadata yt-dlp, 2026-12-13)
| Video | Ngày | Dài | View | Like |
|---|---|---|---|---|
| Bản sao xám | 28/11 | 172s | 8.78M | 121k |
| Thị trấn không có màu đỏ | 02/12 | 175s | 7.96M | 100k |
| Tường hoá kính | 01/12 | 164s | 7.26M | 83k |
| Mặt trời đứng yên ba năm | 30/11 | 175s | 6.14M | 81k |
| Càng thích càng đắt | 05/12 | 164s | 5.51M | 75k |
| Càng đông càng lạnh | 03/12 | 164s | 5.49M | 72k |
| Ba tiếng gõ | 06/12 | 161s | 5.24M | 60k |
| Biển báo | 04/12 | 152s | 4.86M | 54k |
| Âm thanh tới chậm | 28/11 | 168s | 4.59M | 58k |
| Vứt là mất | 05/12 | 159s | 3.91M | 57k |
| Cánh cửa khoá bằng tin đồn | 03/12 | 160s | 2.18M | 32k |
| Thổi tắt đèn lồng (mới nhất) | 12/12 | 173s | 1.79M | 33k |

**Phát hiện lớn nhất: video của họ dài 152–175 giây (2.5–3 phút), KHÔNG phải 45–58s như Roloc.** Đây là Shorts dạng "phim ngắn", đủ chỗ cho cung cảm xúc thật (mở → leo thang → cao trào → lắng). Roloc 45–58s chỉ đủ kể luật + 1 twist; họ kể một câu chuyện có nhân vật phụ có đời sống riêng.

Tiêu đề: 2–6 từ, danh từ/cụm luật ("Vứt là mất", "Biển báo", "Bản sao xám") — tò mò bằng sự cụt, không giải thích.

## 2. Nhịp cắt cảnh (đo bằng scene-detect)
- Bản sao xám: 110 cắt / 172s ≈ **1 cắt mỗi 1.6s**
- Thị trấn không màu đỏ: 162 / 175s ≈ **1.1s**
- Ba tiếng gõ: 162 / 161s ≈ **1.0s**
- Càng thích càng đắt: 194 / 164s ≈ **0.85s**
→ Roloc hiện tại: 9 cảnh / ~50s ≈ 5.5s/cảnh. **Họ cắt nhanh gấp ~4–6 lần.** Mỗi câu thoại gần như 1–2 khung hình riêng. Đây là khác biệt cảm giác lớn nhất: video của họ "không bao giờ đứng yên".

## 3. Công thức khung hình (quan sát frame)
1. **Hook 3s đầu = hình ảnh luật đang xảy ra, không giới thiệu.** Bản sao xám mở ngay cảnh nhân vật xếp khối, bản sao xám tách ra khỏi người (frame 0–5s). Không logo, không "chào các bạn", chữ phụ đề chạy ngay từ giây 0.
2. **Luân phiên cỡ cảnh liên tục**: toàn cảnh thị trấn (establishing) → trung cảnh 2 nhân vật → **cận mặt biểu cảm** (mắt tròn xoe, khóc chảy nước mắt, nghiến răng) → **cận vật thể kể chuyện** (máy tính tiền hiện 5.000đ→10.000đ→50.000đ, biển "LỆNH CẤM", giấy ghi chú "MẶC ĐƯỢC", màn hình "1 BẢN SAO"). Vật thể có chữ/số là cách họ "show luật" thay vì nói.
3. **Góc máy kịch tính**: góc thấp nhìn lên tháp, góc cao nhìn xuống lớp học, over-shoulder, POV nhìn qua cửa sổ mưa. Ít khi máy ngang tầm mắt đứng yên.
4. **Môi trường sống**: đám đông nền (lớp học đầy học sinh, chợ, phố), thời tiết (mưa bão, sương, hoàng hôn), ngày/đêm thay đổi theo cung truyện, đạo cụ dày (bàn ghế, kệ gốm, xe đạp, ô). Mỗi tập 5–8 địa điểm khác nhau.
5. **Nhân vật phụ theo nghề + trang phục đổi theo vai** (công an, thợ rèn, chủ tiệm gốm, kiểm lâm) — thế giới có xã hội, không chỉ 2 nhân vật chính.
6. **Biểu cảm cực đoan, đổi theo từng câu**: sốc (mắt tròn, miệng O), khóc, giận, smug. Cận mặt luôn đặt đúng beat cảm xúc/twist.
7. **Phụ đề**: 2–3 từ/lần ở đáy, chữ trắng viền đen, từ đang đọc tô đỏ — giống hệt karaoke Roloc đang làm (điểm này mình đã đúng). Chữ trong thế giới (biển hiệu, giá tiền) cũng là một lớp phụ đề thứ hai.
8. **Âm thanh** (đo): mean −16.8dB, max ≈ −1dB ở cả 4 video — chuẩn hoá loudness rất đều; không khoảng lặng >0.4s dưới −35dB trong Bản sao xám → thoại/nhạc lấp kín, không dead air.

## 4. Nhịp kể chuyện (suy luận từ frame + phụ đề, không nghe thoại đầy đủ)
Mở luật bằng hình (0–10s) → nhân vật thử/lợi dụng luật, luật cho lợi ích thật (giá rẻ, bản sao làm hộ) → hệ quả leo thang, luật cắn ngược → khoảnh khắc cảm xúc (bản sao tan trong mưa, ông già khóc) → kết lắng + câu hỏi/moral nhẹ. Điểm khác Roloc: **luật có "mặt tốt" trước rồi mới trả giá** — người xem ở lại vì muốn xem cái giá. Twist của họ thường là cảm xúc, không chỉ bất ngờ.

## 5. Đối chiếu pipeline Roloc hiện tại
| Yếu tố | Họ | Roloc hiện tại | Khoảng cách |
|---|---|---|---|
| Độ dài | 152–175s | 32–57s | Lớn — quyết định của Ken |
| Cắt cảnh | ~1s/cắt | ~5.5s/cảnh (9 cảnh) | Lớn |
| Địa điểm/tập | 5–8 | 2–4 env | Trung bình |
| Đám đông nền | Có | Không (2–3 nhân vật) | Trung bình |
| Cận vật thể có chữ/số | Thường xuyên | ruleCard + text plane, ít | Trung bình |
| Cận mặt biểu cảm | Mỗi beat | Có expr nhưng máy xa | Nhỏ — chỉ cần đổi camera |
| Thời tiết/ánh sáng | Mưa, sương, hoàng hôn | Ngày/đêm/rạng đông, flicker | Trung bình |
| Phụ đề karaoke | 2–3 từ, đỏ | Đã có | Đạt |
| Loudness | −16.8dB mean đều | Chưa chuẩn hoá | Nhỏ |
| Nhân vật phụ nghề nghiệp | Nhiều | Mẹ, ông Tư cố định | Trung bình |

## 6. Đề xuất nâng cấp pipeline (Three.js hiện tại)
**P0 (làm ngay, không cần env mới):**
1. **Chia cảnh nhỏ**: mỗi scene hiện tại tách thành 3–4 "shot" (toàn → trung → cận mặt → cận vật) bằng camera keyframe trong cùng env; mục tiêu ≤2s/shot. player.js đã có camera from/to/look — thêm mảng `shots[]` trong JSON, mỗi shot có camera + expr riêng.
2. **Camera preset**: `closeup_face`, `low_angle`, `high_angle`, `over_shoulder`, `prop_closeup` — converter tự gán luân phiên, không quay tay từng tập.
3. **Chuẩn hoá loudness** mix cuối −16 LUFS-ish (ffmpeg loudnorm) trong mux.
4. **Biểu cảm theo beat**: expr đổi giữa cảnh (đã hỗ trợ expr switch) — bắt buộc 1 cận mặt sốc/khóc ở twist.
**P1:**
5. **Crowd nền**: spawn 6–12 nhân vật phụ màu ngẫu nhiên, idle/walk tại chỗ trong classroom/street/supermarket (character.js tái dùng, giảm chi tiết).
6. **Prop có chữ động**: bảng giá/màn hình/biển cấm đổi số theo thời gian (canvas texture cập nhật) — "show luật bằng số".
7. **Thời tiết**: mưa (Points), sương (fog), hoàng hôn (đổi màu đèn/nền) — rẻ trong Three.js.
8. **Trang phục theo nghề** cho nhân vật phụ: đổi màu áo + mũ (cap có sẵn) → công an/bảo vệ/bán hàng.
**P2:**
9. Env mới: chợ/quán ăn, tiệm tạp hoá, rừng/đường ray, tháp đồng hồ — mỗi env thêm địa điểm kể chuyện.
10. Thử nghiệm độ dài: 1–2 tập 90–120s dạng "phim ngắn" đo retention so với 50s (cần Ken quyết; TTS + render tăng tuyến tính).

## 7. Áp dụng ngay cho 021–030
Xem ideas_021_030.md — mỗi ý tưởng ghi rõ: luật, hook hình ảnh 3s đầu, vật thể-số kể chuyện, beat cảm xúc, comment bait; viết cho format 50–60s nhưng cấu trúc "lợi ích → trả giá → cảm xúc" của họ, shot list dày hơn.
