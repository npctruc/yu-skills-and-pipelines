# Roblox Shorts — Master Production Log

## 2026-12-13 ~01:23 Khởi động
- Ken giao mission: nhà máy video Roblox Shorts tự động, ChatGPT supervisor (project Youtube), file cuối D:\Projects\Youtube.
- Luật Ken bổ sung: (1) hỏi ChatGPT thì tạo riêng hộp thoại trong project Youtube cho mỗi vòng; (2) ưu tiên đồ có sẵn trên mạng/GitHub, fork về chỉnh, chỉ tự làm khi không có/quá tệ; (3) cần gì báo Telegram; (4) thêm dự án vào báo cáo tiến độ Telegram.
- Môi trường: Linux VM Python 3.12 + PIL + FFmpeg 8.1, 129GB trống; không Blender/Roblox Studio native.
- Đã xét GitHub theo luật đồ-có-sẵn: MoneyPrinterTurbo ★149k, ShortGPT ★8k — pipeline stock footage + LLM, cần API key, không làm hoạt hình nhân vật Roblox kể chuyện được. Không repo nào có engine cảnh blocky → tự build engine là ngoại lệ hợp lệ; TTS/FFmpeg/PIL dùng đồ có sẵn.
- TTS: edge-tts bị chặn websocket qua proxy VM (101 Invalid connection header) → dùng Muse TTS tiếng Việt (test OK, ~4s/câu). gTTS dự phòng (test OK).
- ChatGPT (đoạn "Khảo sát môi trường Roblox Shorts") ĐỒNG Ý kiến trúc Python+PIL+FFmpeg 2.5D, giao kịch bản pilot #001 "Ba tiếng gõ lúc 3 giờ sáng" 9 cảnh ~52s + 5 ý tưởng #002–#006. Yêu cầu vertical slice cảnh 03+08 trước.
- Engine v1: pipeline/engine.py (avatar blocky, 6 bối cảnh, camera, phụ đề, hook), pipeline/audio.py (SFX/ambient tự tổng hợp), pipeline/produce.py (storyboard JSON → TTS → mix → render 1080x1920 30fps).
- 2026-12-13 ~02:10 Pilot #001 render xong bản 2 (sửa glow/bình minh), QC đạt: 59.89s, 1080x1920, SHA b5c41dd2... Báo cáo: Production_Logs/001_report.md. Chuyển sang D:\Projects\Youtube qua WAC.
- 2026-12-13 ~02:33 Ken chỉ định mẫu Rô Tới Chơi (@rotoichoi, 789k sub/676M view/97 video): nhân vật tóc màu nổi + mặt biểu cảm, content "Ở thế giới này, cứ X là Y", tiêu đề ngắn, karaoke subtitle, cảnh ngày texture. Đã áp: Nam tóc xanh dương dựng + áo sọc, Linh tóc hồng, face v2 mắt oval to, karaoke từng chữ tô đỏ, env street_day + texture đá/gỗ/caro. Render VM không GPU quá chậm (2,9s/frame ở 720x1280) → kế hoạch render bằng GPU Chrome máy Ken (bundle 151KB, server local qua WAC, queue webm, mux trên VM). Test GPU qua muse.ai bị extension chặn ERR_BLOCKED_BY_CLIENT.
- 2026-12-13 ~03:12 Ken: render dùng card RTX cho mạnh. Đã dặn browser task kiểm tra UNMASKED_RENDERER_WEBGL, iGPU thì dừng chỉnh Windows Graphics settings cho Chrome trước khi render hàng loạt.
- 2026-12-13 ~03:13 Ken: "dừng render đi" → đã đóng tab render ngay. "đổi rồi hẳn render" → kiểm tra GPU_RENDERER qua gpu.html, iGPU thì set GpuPreference=2 cho chrome.exe + profile tạm chrome-rtx, xác nhận RTX rồi mới render queue 001-006.
- 2026-12-13 ~04:04 ChatGPT lô 2 xong (hộp thoại 6b1db65a): 007 Ngủ là đổi chỗ, 008 Nói dối mọc hoa, 009 Chờ là trẻ lại, 010 Gương soi ngày mai, 011 Im lặng là vàng thật. Đã chuyển episodes/007-011.json, TTS đang chạy. Lô 3 (012-016) đã gửi ChatGPT song song. Render fast offline WebCodecs+mp4-muxer đã build (chưa test trên RTX). Ken: tăng tốc 1 tiếng, đốt token, lỗi fix ngay.

## 2026-12-13 06:10 — HOÀN THÀNH 20/20 video 3D
- Final_Videos trên máy Ken: 20 mp4 3D đúng tên 001-020 (001 bản -3d, giữ nguyên bản 2D cũ) + kiểm chứng độc lập danh sách file/size.
- Render realtime trên RTX 4060 (WebCodecs fast kẹt sau FAST_PLAYER_OK, bỏ); ffmpeg cài bằng winget Gyan.FFmpeg trên máy Ken; mux webm+mix.wav tại chỗ.
- Lưu ý: báo cáo của luồng render có tên/size sai lệch (008-018), kiểm chứng độc lập cho thấy file thật đúng kịch bản.
