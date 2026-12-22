# Mẫu giọng nữ v3 — thêm 6 giọng mới (2026-12-16)

Ken muốn thêm giọng nữ khác, chưa chốt 4 mẫu female-v2. Đã quét catalog
`/opt/hatch/bin/tts voices` theo tone Warm/Cheerful/Enthusiastic/Energetic/
Bright/Smooth/Friendly và accent châu Á (Japanese/Korean/Chinese/Thai/
Filipino/Malaysian/Singaporean/Indonesian/Vietnamese). Tone Expressive/
Storytelling/Young không tồn tại trong catalog. Giọng nữ Vietnamese duy nhất
vẫn là Glad Kite đã loại. Sáu giọng dưới đây đều mới, chưa thử ở v2, ưu tiên
accent châu Á gần ngữ âm tiếng Việt và tone có cảm xúc. Phát âm tiếng Việt
có thể không chuẩn bản địa — Ken nghe và chấm. Không nghe trực tiếp được nên
không ghi cảm nhận, chỉ ghi mô tả catalog + số đo.

Cùng đoạn mở đầu chap 1 bản Trung, 112 từ (`sample-text.txt`), `--language vi`,
speed 110:

| File | Giọng | Accent | Mô tả catalog | Thời lượng | Từ/phút | F0 trung vị |
|---|---|---|---|---:|---:|---:|
| sample-sparkling-kite-thai-energetic.mp3 | Sparkling Kite `avocado_v2:vd2_sparkling_kite` | Thai | Mid-range, Energetic | 22,1s | 304 | ~216 Hz |
| sample-brisk-skate-chinese-light.mp3 | Brisk Skate `avocado_v2:vd3_vd2_brittle_fan` | Chinese | Mid-range, Light | 24,6s | 273 | ~239 Hz |
| sample-affirming-bookmark-japanese-warm.mp3 | Affirming Bookmark `avocado_v2:MAI_01_ja_jp_0d7c0b58` | Japanese | Friendly, Warm | 26,2s | 256 | ~190 Hz |
| sample-thrilled-banner-indonesian-exuberant.mp3 | Thrilled Banner `avocado_v2:vg_id_f31` | Indonesian | Mid-High, Exuberant | 27,9s | 241 | ~239 Hz |
| sample-brisk-skateboard-korean-enthusiastic.mp3 | Brisk Skateboard `avocado_v2:vdc_2783_ko_kr` | Korean | Mid-range, Enthusiastic | 28,3s | 237 | ~200 Hz |
| sample-joyful-skateboard-malaysian-bright.mp3 | Joyful Skateboard `avocado_v2:vd2_r82_rep500_0205_v068_28k_g5k` | Malaysian | Joyful, Bright | 28,4s | 237 | ~260 Hz |

Lưu ý tốc độ thật: Sparkling Kite và Brisk Skate đọc nhanh hơn hẳn mặt bằng
truyện audio (304 và 273 từ/phút ở speed 110), có thể cần hạ speed khi dùng thật.

## Biến thể tốc độ

Tool chỉ hỗ trợ `--speed` (1–200), không có tham số cao độ/pitch. Đã thử
speed 100 và 120 cho hai giọng tiềm năng nhất:

| File | Giọng | Speed | Thời lượng | Từ/phút | F0 trung vị |
|---|---|---:|---:|---:|---:|
| sample-sparkling-kite-speed100.mp3 | Sparkling Kite | 100 | 24,5s | 274 | ~225 Hz |
| sample-sparkling-kite-speed120.mp3 | Sparkling Kite | 120 | 20,3s | 331 | ~219 Hz |
| sample-brisk-skateboard-speed100.mp3 | Brisk Skateboard | 100 | 32,2s | 209 | ~205 Hz |
| sample-brisk-skateboard-speed120.mp3 | Brisk Skateboard | 120 | 27,2s | 247 | ~206 Hz |

F0 đo bằng tự tương quan trên khung 128ms, chỉ tính khung có tiếng và hệ số
tương quan > 0,3; là số đo thô để so sánh tương đối.

Ken nghe 6 mẫu chính + 4 biến thể và chốt một giọng, hoặc chốt chạy
HoaiMy trên máy Ken như đã ghi ở female-v2/README.md.
