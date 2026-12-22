# Pipeline truyện audio dài kỳ — kênh mới

Template render video panel 1920×1080 theo cơ chế đóng gói rút ra từ phân tích
Thỏ Ngọc Studio (`~/workspace/youtube-roblox/Production_Queue/tho-ngoc-studio-analysis.md`):
panel tĩnh giữ vài giây + Ken Burns zoom/pan chậm + nền mờ hai bên khi ảnh dọc +
phụ đề cháy ở đáy + logo góc trên phải + TTS tiếng Việt + loudnorm −14 LUFS.
Chỉ lấy cơ chế, không lấy panel/truyện/nội dung của kênh khác. Truyện là IP gốc của Ken.

## File trong thư mục này

| File | Việc |
|---|---|
| `tts_chapter.py` | Kịch bản chap `.txt` → audio TTS `.mp3` + phụ đề `.srt` khớp thời gian |
| `render_panel.py` | Panel + audio + SRT + logo → video Phần `.mp4` 1920×1080 |
| `merge_full.py` | Gộp các Phần thành FULL BỘ (stream-copy) + file mốc chap cho description |
| `make_test_assets.py` | Tạo panel/logo/kịch bản placeholder tự vẽ để test |
| `test_assets/` | Asset placeholder đã tạo (panel dọc/ngang/vuông, logo, kịch bản mẫu) |
| `output/` | Kết quả test thật (xem mục Test) |

## Tái sử dụng từ pipeline Roloc

Đã kiểm tra `~/workspace/youtube-roblox/pipeline/`, `pipeline3d/` và
`Production_Queue/pipeline_v2_notes.md`:

| Hạng mục | Dùng lại | Nguồn |
|---|---|---|
| TTS tiếng Việt | `/opt/hatch/bin/tts speak --language vi --voice avocado_v2:vd3_qvd_00052 --speed 108` (Sprightly Sprinkler, giọng 1 Ken chọn 2026-12-13), cache đoạn theo hash, bỏ qua nếu file đã có và >4KB | `pipeline3d/produce3d.py` hàm `tts()`, `pipeline3d/config.json` |
| Loudnorm | `loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000`, AAC 160k, faststart | `pipeline3d/mux_final.sh`, `produce3d.py` hàm `mux()` |
| Đo thời lượng | `ffprobe format=duration` | `produce3d.py` hàm `dur_of()` |
| SFX/ambience tự tổng hợp | Có sẵn nếu sau này muốn thêm nhạc nền/SFX không bản quyền (drone, wind, ding, whoosh…) | `pipeline/audio.py` |
| Phụ đề | Roloc vẽ karaoke trong `pipeline3d/player.js` (three.js), không tái sử dụng trực tiếp được cho video panel; kênh mới dùng SRT + libass (`subtitles` filter) cháy ở đáy | — |
| Hình ảnh | three.js nhân vật hộp của Roloc không dùng ở đây; panel là ảnh tĩnh do khâu truyện/branding cung cấp | — |

Tốc độ kể đo được ở giọng này, speed 108: kịch bản mẫu 104 từ → 27,6 giây
= **226 từ/phút**, gần nhịp 244–256 âm tiết/phút của format tham chiếu.
Muốn nhanh hơn thì `--speed 112` đến `122`, nhưng nghe thử trước khi chốt cho cả truyện.

## Repo/thư viện có sẵn đã xét

Theo quy tắc ưu tiên đồ có sẵn, đã xét ở mức đọc README/kiến trúc trong bản phân tích:

- **AniFlow** (github.com/aashish254/Aniflow, MIT): pipeline manhwa recap tự động —
  YOLOv8 cắt panel, OCR bong bóng thoại, LLM viết lời kể, Edge TTS/Kokoro/ElevenLabs,
  render Ken Burns + phụ đề. Gần format nhất, nhưng nó giả định đầu vào là truyện tranh
  có sẵn của người khác và mang theo cả stack tải truyện/OCR/model YOLO.
  Kênh của Ken là IP gốc, panel tự tạo, nên phần giá trị nhất của AniFlow (cắt panel + OCR)
  không dùng, phần còn lại (TTS + Ken Burns + phụ đề) chỉ là FFmpeg template.
- **OpenManga** (github.com/pr0h0/OpenManga): tự sáng tác comic/webtoon/video kể chuyện
  bằng AI, giữ nhất quán nhân vật bằng reference, Kokoro TTS local. Hợp khâu tạo panel
  nhất quán nhân vật về sau, nhưng là cả một studio self-hosted nặng; chưa cần cho Phần đầu.
  Xét lại khi nút thắt chuyển sang sản xuất panel hàng loạt.
- **mangaEasy** (github.com/tawhidUnhappy/mangaEasy): CLI recap theo batch 12 chap,
  contact sheet chọn thumbnail. Cùng lý do như AniFlow: đầu vào là truyện có sẵn.

Kết luận: template FFmpeg tự viết vẫn cần cho bước đầu vì nó khớp đúng đầu vào của Ken
(panel IP gốc + kịch bản tự viết), không kéo theo dependency/model, chạy được ngay trên VM,
và mọi thông số (fps, crf, phụ đề, loudnorm) kiểm soát được. Khi sản xuất panel thành
nút thắt, xét OpenManga cho khâu panel; khi cần OCR truyện được cấp phép, xét AniFlow.

## Quy trình sản xuất một Phần

### 1. Kịch bản chap → TTS + phụ đề

Kịch bản là file `.txt` tiếng Việt, kể ngôi thứ ba, mỗi chap một file hoặc gộp cả Phần
một file. Ước lượng: 226 từ/phút, một chap 6–8 phút ≈ 1.350–1.800 từ;
Phần 1 gồm 6 chap ≈ 8.000–11.000 từ ≈ 36–48 phút audio.

```bash
cd ~/workspace/truyen-audio-channel/pipeline
python3 tts_chapter.py --script ../story/phan1.txt --out output/phan1
# -> output/phan1.mp3 + output/phan1.srt
# tuỳ chọn: --speed 115 --pad 0.35
```

Script cắt text theo câu thành đoạn tối đa ~150 ký tự (mỗi đoạn 1 cue phụ đề,
khoảng 5 giây/cue), gọi TTS từng đoạn, cache trong `output/phan1.tts-cache/`
theo hash giọng+speed+text nên sửa một câu chỉ phải TTS lại đoạn đó.
Giữa các đoạn chèn 0,35 giây lặng. Thời gian TTS đo thật: 5 đoạn/27,6 giây audio
mất khoảng 30 giây wall (gọi dịch vụ TTS), tức xấp xỉ 1× thời gian thực;
Phần 40 phút ước tính 30–45 phút, chạy nền được.

### 2. Panel

Đặt panel vào một thư mục, đặt tên có số thứ tự để sort đúng thứ tự kể
(`001.png`, `002.png`, …). Nhận png/jpg/webp, mọi tỉ lệ:

- Panel ngang 16:9: phủ kín khung.
- Panel dọc/vuông: panel chính giữ nguyên nội dung ở giữa, hai bên là chính panel đó
  phóng to + blur + tối đi (nền mờ).
- Không cắt mất nội dung panel ở bất kỳ tỉ lệ nào.

Hai cách chia thời gian panel:

```bash
# a) Chia đều theo độ dài audio
python3 render_panel.py --panels panels/phan1 --audio output/phan1.mp3 \
    --srt output/phan1.srt --logo ../branding/logo.png --out output/phan1.mp4

# b) Mỗi panel một thời lượng riêng bằng manifest JSON
# manifest.json: [{"image": "panels/001.png", "duration": 4.5}, ...]
python3 render_panel.py --manifest manifest.json --audio output/phan1.mp3 \
    --srt output/phan1.srt --logo ../branding/logo.png --out output/phan1.mp4
```

Nhịp tham chiếu: panel đổi mỗi 3–6 giây. Phần 40 phút cần khoảng 400–800 panel
nếu đổi liên tục, hoặc ít hơn nếu giữ panel lâu ở đoạn thoại dài.
`--panel-duration 5` cố định 5 giây/panel, panel cuối tự kéo cho đủ audio —
chỉ dùng khi số panel × 5 giây xấp xỉ độ dài audio, nếu không panel cuối sẽ rất dài/ngắn.

Thông số render mặc định: 1920×1080, **15fps**, libx264 preset `veryfast`,
tune `stillimage`, crf 21, GOP 10 giây, AAC 160k 48kHz, loudnorm −14 LUFS.
15fps là chủ ý: panel gần như tĩnh, zoom 8% trong vài giây vẫn mượt,
render nhẹ hơn 24/30fps rõ rệt và file nhỏ hơn. Muốn 24fps thì `--fps 24`
(chấp nhận render lâu hơn khoảng 50%).

Render theo segment từng panel, cache trong `<out>.segments/` theo hash
(panel + thời lượng + fps + crf + logo + SRT). Render lại sau khi sửa một panel
chỉ tốn segment đó. `--jobs 2` render 2 segment song song (mặc định);
máy nhiều core thì tăng `--jobs 4`.

### 3. Gộp FULL BỘ + mốc chap

Khi đủ các Phần, gộp stream-copy (không re-encode) và xuất mốc chap:

```bash
python3 merge_full.py --out output/full-bo.mp4 \
    --part "Chap 1-6:output/phan1.mp4" \
    --part "Chap 7-12:output/phan2.mp4" \
    --part "Chap 13-18:output/phan3.mp4"
# -> output/full-bo.mp4 + output/full-bo.timestamps.txt
```

Dán `timestamps.txt` vào description theo đúng cơ chế mốc chap của format tham chiếu:

```text
Chap 1-6: 00:00:00
Chap 7-12: 00:41:23
Chap 13-18: 01:22:05
```

Điều kiện stream-copy: mọi Phần render cùng thông số (cùng script, cùng fps/crf).
Đổi thông số giữa chừng thì phải render lại Phần cũ hoặc chấp nhận re-encode khi gộp.

## Ước tính thời gian render trên VM

Đo thật ngày 2026-12-15, VM đang chạy song song các luồng khác (CPU chia sẻ):

| Việc | Đo được |
|---|---|
| TTS 27,6 giây audio (5 đoạn) | ~30 giây wall |
| Render 27,6 giây video, 5 panel, jobs=1 | 80–88 giây wall (2,9–3,2× thời gian thực), CPU user ~22 giây |
| Render như trên, jobs=2 | 59 giây wall (2,14× thời gian thực) |
| Render lại khi segment đã cache | 13,4 giây (chủ yếu loudnorm mux audio) |
| Gộp FULL BỘ stream-copy | vài giây cho video ngắn; video vài giờ chủ yếu tốn I/O copy |

Suy ra cho **1 giờ video** ở cấu hình mặc định: khoảng **2,1 giờ wall trên VM đang tải**
(jobs=2), thời gian CPU thuần khoảng 0,8 giờ nên VM rảnh hoặc máy Ken (RTX, nhiều core)
sẽ nhanh hơn đáng kể. Phần 40 phút ước tính 1,4 giờ wall trên VM hiện tại —
chạy nền qua đêm hoặc chia segment render song song nhiều máy là hợp lý.
Muốn nhanh hơn nữa: `--fps 12 --preset ultrafast --crf 23` đổi lấy file to hơn
và chất lượng thấp hơn; chưa đo cấu hình này trên video thật, chỉ nên dùng cho bản nháp.

Dung lượng ước tính từ test: 3,0MB cho 27,6 giây ở crf 21 panel placeholder ít chi tiết
≈ 390MB/giờ. Panel truyện thật nhiều chi tiết sẽ to hơn; dự trù 0,5–1GB/giờ video.

## Test đã chạy thật (2026-12-15)

```bash
python3 make_test_assets.py
python3 tts_chapter.py --script test_assets/script-mau.txt --out output/test-chap01
python3 render_panel.py --panels test_assets/panels --audio output/test-chap01.mp3 \
    --srt output/test-chap01.srt --logo test_assets/logo-placeholder.png \
    --out output/test-render.mp4
python3 merge_full.py --out output/test-full-bo.mp4 \
    --part "Chap 1-6:output/test-render.mp4" --part "Chap 7-12:output/test-render.mp4"
```

Kết quả verify bằng ffprobe/ffmpeg và xem frame trích xuất:

- `output/test-chap01.mp3`: TTS tiếng Việt thật, 5 đoạn, 27,6 giây, 226 từ/phút;
  `output/test-chap01.srt`: 5 cue khớp từng đoạn.
- `output/test-render.mp4`: **1920×1080, h264, 15fps, AAC 48kHz stereo,
  27,67 giây, 3.077.140 bytes**. Loudness đo lại bằng loudnorm:
  **input_i = −14,39 LUFS, true peak −1,39 dBTP** (mục tiêu −14/−1,5).
- Frame trích xuất (`output/test-frame.jpg`, `output/test-contact.jpg`) xác nhận:
  panel dọc và vuông có nền mờ hai bên, panel ngang phủ kín, logo placeholder
  góc trên phải, phụ đề tiếng Việt 2 dòng ở đáy trên nền đen, dấu tiếng Việt đúng.
- `output/test-full-bo.mp4`: gộp 2 Phần thành 55,35 giây, 1920×1080 h264 + AAC,
  mốc chap xuất đúng `Chap 1-6: 00:00:00` / `Chap 7-12: 00:00:28`.

Chưa test: video dài hàng giờ (segment cache và concat đã thiết kế cho việc đó,
nhưng chưa chạy thật), panel truyện thật nhiều chi tiết, logo chính thức của kênh
(test dùng placeholder), và chất lượng giọng ở speed cao hơn 108.

## Lưu ý vận hành

- Không đăng gì từ pipeline này; script chỉ tạo file local.
- Giữ nguyên thư mục `.segments/` và `.tts-cache/` của một Phần cho tới khi
  FULL BỘ gộp xong, để sửa lẻ không phải render/TTS lại từ đầu.
- Đổi giọng, speed, fps, crf hay style phụ đề giữa một truyện sẽ làm các Phần
  lệch nhau; chốt thông số trước Phần 1 rồi giữ nguyên.
- Phụ đề cháy là mặc định của format; nếu muốn thêm phụ đề mềm cho YouTube
  thì upload kèm file `.srt` mà `tts_chapter.py` đã xuất.

## Tối ưu render 2026-12-16 (không giảm chất lượng)

Đo trên segment mẫu 4 giây (120 frame, panel thật chap 2, 1920×1080 30fps,
zoom 3% tâm cố định). VM lúc đo tải rất nặng (load 12–18, CPU chia sẻ
1,5 core) nên **wall bị thổi phồng 3–5 lần; so sánh bằng CPU time**.
SSIM so với bản cũ (zoompan 3840×2160 + scale lanczos, veryfast crf 21):

| Cấu hình | CPU | Dung lượng | SSIM vs bản cũ | Kết luận |
|---|---:|---:|---:|---|
| Bản cũ: zoompan 4K + scale lanczos, veryfast crf21 | 10,7s | 542KB | 1,000 | mốc |
| Bỏ `-loop 1`, dùng `-frames:v` | 10,4s | 542KB | 1,000 | áp dụng (giống hệt) |
| superfast crf21 | 9,1s | 1.251KB | 0,988 | loại: file to 2,3× |
| superfast crf19 | 9,5s | 1.798KB | 0,988 | loại |
| ultrafast crf19 | 7,6s | 6.794KB | 0,984 | loại: file to 12,5× |
| scale bicubic thay lanczos | 9,8s | 543KB | 0,989 | không cần nữa |
| zoompan 2880×1620 + scale | 8,9s | 542KB | 0,989 | tốt nhưng thua bản dưới |
| **zoompan trực tiếp 1920×1080 từ canvas 4224×2376** | **7,2s** | **540KB** | **0,989** | **áp dụng: CPU −33%** |
| canvas ghép 1,5× + zoompan trực tiếp | 5,9s | 508KB | 0,979 | loại: SSIM tụt, rung max 2,83 |

Độ mượt (chênh lệch frame liên tiếp, tblend difference YAVG): bản cũ
mean 1,051 / max 1,995; zoompan trực tiếp mean 1,052 / max 1,924 — không
rung hơn, vì canvas nguồn 4224px nên bước crop 1px ≈ 0,45px đầu ra.
Preset giữ `veryfast` crf 21: nút thắt là filter zoompan/scale chứ không
phải x264, preset nhanh hơn chỉ đổi dung lượng lấy rất ít CPU.

Song song: 4 segment × 4 giây, jobs=2 wall 42,8s, jobs=4 wall 31,8s
(CPU tổng như nhau 28,5–28,8s) → mặc định `--jobs min(4, số CPU)`.

Đã áp vào `render_panel.py`:
- zoompan trực tiếp 1920×1080, bỏ bước scale 4K; bỏ `-loop 1`.
- `--jobs` mặc định `min(4, cpu_count)` (trước là 2).
- Cache segment theo hash panel+duration+fps+preset+crf+logo+**nội dung
  phụ đề của segment** (trước khóa theo seg_start và mtime SRT nên sửa
  SRT là render lại hết); cache panel đã ghép theo hash ảnh.
- Kiểm tra cache bằng ffprobe đủ thời lượng trước khi tái dùng và ghi
  segment atomic (tmp + rename): segment hỏng thiếu moov như sự cố
  chap 2 không còn bị tái dùng, ngắt render không để lại file hỏng.
- Cache audio đã loudnorm theo hash: mux lại chỉ stream-copy cả hai,
  không loudnorm/encode lại. Mux cuối vốn đã `-c:v copy`.
- Test đầu-cuối 2 panel × 4s + SRT + logo: ra đúng 1920×1080 30fps
  AAC 48kHz 8,0s; chạy lại nhờ cache 3,8s wall (lần đầu 61,1s dưới tải nặng).

Ước tính sau tối ưu: CPU render khoảng 1,8× thời lượng video (7,2s CPU
cho 4s) thay vì 2,7×; chap 5 phút khoảng 9 phút CPU thuần, wall tùy tải VM.

## Batch HoaiMy trên máy Ken (giảm thao tác lấy file)

Khâu tốn nhất không phải đọc TTS mà là thao tác qua Windows Admin Center
từng chap (chap 2 mất 54 phút chủ yếu ở lấy file). Quy trình batch:

1. Yu chuẩn bị sẵn thư mục một truyện: `scripts/chap-01.txt` … `chap-10.txt`
   (10 tập đầu) kèm một script `batch_hoaimy.py` chạy trong venv sẵn có
   `D:\Projects\truyen-audio\hoaimy\venv`: duyệt mọi `.txt` chưa có
   `.mp3`+`.srt` tương ứng, gọi edge-tts `vi-VN-HoaiMyNeural` rate +5%
   tuần tự, ghi log từng chap, bỏ qua chap đã xong (chạy lại không đọc lại).
2. Một phiên máy Ken duy nhất: Yu đưa cả thư mục script vào
   `D:\Projects\truyen-audio\hoaimy\<truyen>\`, chạy batch một lệnh,
   chờ đọc xong 10 chap (mỗi chap vài phút), rồi nén cả thư mục thành
   **một file zip** và tải về một lần qua WAC Files.
3. Phía VM giải nén vào `story-*/audio/`, kiểm tra đủ cặp mp3/srt và
   thời lượng từng chap bằng ffprobe, render tuần tự từng video.
4. Mọi file/cache/TEMP vẫn trong `D:\Projects`, không ghi ổ C.
   Máy Ken tắt giữa batch thì lần mở sau chạy lại đúng lệnh đó, chap đã
   xong được bỏ qua nhờ kiểm tra file tồn tại.
