# Mẫu giọng nữ chắc khỏe, rõ ràng — female-strong (2026-12-16)

Ken muốn giọng nữ chắc khỏe, rõ ràng cho kênh Mọt Truyện SSS. Đã quét
catalog `/opt/hatch/bin/tts voices` theo tone Strong/Confident/Clear/Bold/
Resolute/Commanding/Steady/Assertive/Powerful/Authoritative/Firm.

Kết quả quét: tone Strong, Bold, Commanding, Steady, Powerful, Firm không có
giọng nữ nào; Authoritative chỉ có giọng nam. Tone chắc khỏe khả dụng cho
giọng nữ là Confident, Clear, Resolute, Assertive. Không giọng nào trong
nhóm này có accent châu Á, nên bổ sung một giọng châu Á tone Direct
(rõ ràng, thẳng) để so sánh phát âm. Giọng nữ Vietnamese duy nhất vẫn là
Glad Kite đã loại. Sáu giọng dưới đây đều mới, chưa thử ở các đợt trước.
Phát âm tiếng Việt có thể không chuẩn bản địa — Ken nghe và chấm. Không
nghe trực tiếp được nên không ghi cảm nhận, chỉ ghi mô tả catalog + số đo.

Cùng đoạn mở đầu chap 1 bản Trung (`sample-text.txt`, 109 từ),
`--language vi`, speed 105:

| File | Giọng | Accent | Mô tả catalog | Thời lượng | Từ/phút | F0 trung vị |
|---|---|---|---|---:|---:|---:|
| sample-resolute-sparkler-american-resolute.mp3 | Resolute Sparkler `avocado_v2:vd2_r8_rep1k_a011_v068_28k_g5k` | American | Mid-Low, Resolute | 26,3s | 249 | ~189 Hz |
| sample-staunch-blossom-british-resolute.mp3 | Staunch Blossom `avocado_v2:vd2_r8_rep5k_2868_v068_28k_g5k` | British | Mid-range, Resolute | 35,0s | 187 | ~229 Hz |
| sample-valiant-star-british-confident.mp3 | Valiant Star `avocado_v2:vd3_vd2_r8_rep1k_a001_v068_28k_g5k` | British | Mid-range, Confident | 24,8s | 264 | ~213 Hz |
| sample-hopeful-tidepool-scottish-assertive.mp3 | Hopeful Tidepool `avocado_v2:vd3_vd2_coaxing_seashell` | Scottish | Mid-Low, Assertive | 31,0s | 211 | ~222 Hz |
| sample-peppery-flare-american-clear.mp3 | Peppery Flare `avocado_v2:qvd_00203` | American | Mid-range, Clear | 28,5s | 229 | ~211 Hz |
| sample-uplifting-chime-indonesian-direct.mp3 | Uplifting Chime `avocado_v2:vg_id_f44` | Indonesian | Flat, Direct | 27,3s | 239 | ~225 Hz |

Lưu ý tốc độ thật ở speed 105: Valiant Star (264 từ/phút) và Resolute
Sparkler (249 từ/phút) đọc nhanh hơn mặt bằng truyện audio, Staunch Blossom
(187 từ/phút) chậm hơn hẳn; dùng thật có thể chỉnh speed theo giọng chốt.

F0 đo bằng tự tương quan trên khung 128ms, chỉ tính khung có tiếng và hệ số
tương quan > 0,3; là số đo thô để so sánh tương đối.

Ken nghe 6 mẫu và chốt một giọng, hoặc chốt chạy HoaiMy trên máy Ken như đã
ghi ở female-v2/README.md.
