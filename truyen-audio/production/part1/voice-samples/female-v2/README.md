# Mẫu giọng nữ v2 — thay Glad Kite (2026-12-16)

Ken chê giọng nữ Glad Kite (Measured) chán, đều đều.

**Phát hiện quan trọng:** catalog `/opt/hatch/bin/tts voices --search vietnamese`
chỉ có đúng **một** giọng nữ tiếng Việt là Glad Kite
(`avocado_v2:vd3_vd2_r8_rep5k_3492_v068_28k_g5k`, Measured, F0 ~213 Hz).
Bốn giọng Việt còn lại đều là nam. Vì vậy 4 ứng viên dưới đây là giọng nữ
tone Warm/Cheerful của accent khác, đọc văn bản tiếng Việt bằng `--language vi`.
Phát âm có thể không chuẩn như giọng Việt bản địa — Ken nghe và chấm.
Không nghe trực tiếp được nên không ghi cảm nhận, chỉ ghi mô tả catalog + số đo.

Cùng đoạn mở đầu chap 1 bản Trung, 112 từ (`sample-text.txt`), speed 110:

| File | Giọng | Mô tả catalog | Thời lượng | Từ/phút | F0 trung vị |
|---|---|---|---:|---:|---:|
| sample-aria-warm.mp3 | Aria `avocado_v2:MAI_01` | Nữ Mỹ, Warm, Friendly | 30,4s | 221 | ~190 Hz |
| sample-bright-petal-cheerful.mp3 | Bright Petal `avocado_v2:vd2_r8_rep1k_0249_v068_28k_g5k` | Nữ Anh, Cheerful | 29,7s | 227 | ~206 Hz |
| sample-considerate-bell-warm.mp3 | Considerate Bell `avocado_v2:vg_id_f32` | Nữ Indonesia, Cheerful, Warm | 27,4s | 245 | ~232 Hz |
| sample-gracious-pebble-warm.mp3 | Gracious Pebble `avocado_v2:MAI_01_ko_kr` | Nữ Hàn, Warm, Friendly | 29,5s | 228 | ~190 Hz |

**Edge TTS vi-VN-HoaiMyNeural:** đã thử lại bằng `pipeline/.venv-edge/bin/edge-tts`
ngày 2026-12-16, vẫn lỗi `ClientConnectorSSLError: Cannot connect to host
speech.platform.bing.com:443 ssl WRONG_VERSION_NUMBER` — proxy của VM chặn.
Không vòng qua chặn. Muốn đúng giọng HoaiMy/NamMinh phải chạy TTS trên máy Ken
(file lưu D:\Projects theo quy tắc của Ken).

Ken nghe 4 mẫu và chọn một giọng, hoặc chốt chạy HoaiMy trên máy Ken.
