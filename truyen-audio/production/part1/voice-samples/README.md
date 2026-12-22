# Mẫu giọng đọc — demo chap 1 v2 (2026-12-15)

Ken yêu cầu đổi sang giọng hay dùng trong truyện audio YouTube.
Giọng cũ Sprightly Sprinkler là nam Mỹ, tone cheerful — không hợp truyện Việt.

Edge TTS vi-VN-NamMinhNeural / vi-VN-HoaiMyNeural (giọng truyện YouTube quen thuộc nhất)
đã thử cài edge-tts trong `pipeline/.venv-edge/` nhưng không gọi được từ VM:
proxy chặn chứng chỉ của speech.platform.bing.com (SSL wrong version / cert verify failed).
Chỉ dùng được nếu chạy trên máy Ken.

Ba mẫu dưới đây là giọng tiếng Việt thật trong catalog `/opt/hatch/bin/tts voices --search vietnamese`,
cùng đoạn mở đầu chap 1 (115 từ), speed 105. Không nghe trực tiếp được nên chọn theo
mô tả giọng + đo cao độ F0 trung vị bằng autocorrelation:

| File | Giọng | Mô tả catalog | Thời lượng | F0 trung vị |
|---|---|---|---:|---:|
| sample-vi-tenacious-mooring-resolute.mp3 | Tenacious Mooring `avocado_v2:vd2_r8_rep5k_3497_v068_28k_g5k` | Nam Việt, Resolute | 31,9s | ~148 Hz (trầm nhất) |
| sample-vi-zealous-harbor-booming.mp3 | Zealous Harbor `avocado_v2:vd2_r8_rep5k_3494_v068_28k_g5k` | Nam Việt, Booming | 32,1s | ~193 Hz |
| sample-vi-glad-kite-measured-f.mp3 | Glad Kite `avocado_v2:vd3_vd2_r8_rep5k_3492_v068_28k_g5k` | Nữ Việt, Measured | 24,6s | ~213 Hz |

**Đã chọn mặc định: Tenacious Mooring, speed 105** — nam Việt trầm nhất đo được,
tone resolute hợp kể truyện, nhịp ~224 từ/phút ở chap 1 đầy đủ.
Ken nghe mẫu và muốn đổi sang Zealous Harbor hoặc Glad Kite thì chỉ cần đổi `--voice`.
