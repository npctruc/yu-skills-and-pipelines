# Render 021–030 — handoff cho browser task (Chrome máy Ken, WAC)
Trạng thái 2026-12-13 ~08:48: prepare/TTS giọng 1/mix XONG 10/10, manifest+bundle+mux sẵn. Chưa render, chưa có final 021–030 (chưa verify trên máy Ken).
Durations: 021 138.941, 022 137.497, 023 135.904, 024 140.830, 025 140.719, 026 148.756, 027 152.163, 028 151.311, 029 152.052, 030 153.571 (20 scene/tập).
Files VM: pipeline3d/render-bundle.zip (525,822 B), mixes_021_030.zip (110,730,135 B, 10 wav), mux_all.ps1 (loudnorm -14 LUFS, chỉ 021–030, không ghi đè, ffprobe verify), server.ps1.
Bước browser (reuse tab, đóng tab ngay khi xong, không cloud, không đăng nhập lại; WAC https://ken-laptop:6600):
1. Kiểm tra D:\Projects\Youtube\Final_Videos đã có 021–030 chưa (có thì báo size, không ghi đè); render\out có webm 021–030 chưa.
2. Upload qua WAC Files (xóa file cũ trước, verify size): render-bundle.zip + mixes_021_030.zip + mux_all.ps1 + server.ps1 vào D:\Projects\Youtube\.
3. Giải nén bundle -> D:\Projects\Youtube\render\bundle (manifest 021–030), mixes -> D:\Projects\Youtube\mixes\ (021_*.wav...030_*.wav).
4. Chạy server.ps1 (localhost:8123) nếu chưa chạy; mở Chrome profile chrome-rtx (RTX 4060) http://localhost:8123/play.html?queue=1 — realtime ~24 phút tổng 10 tập, theo dõi render.log RENDERING/DONE từng tập, QUEUE_DONE cuối.
5. Chạy mux_all.ps1 -> Final_Videos\021_*.mp4...030_*.mp4; chạy phần VERIFY ffprobe (1080x1920, duration 120–170s, size) + liệt kê FINAL.
6. Báo nguyên văn log verify; đóng tab render/WAC khi xong. Không đăng YouTube.
