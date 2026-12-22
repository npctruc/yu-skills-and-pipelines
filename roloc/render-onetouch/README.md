# Roloc render một chạm (chuẩn bị 2026-12-16, Ken duyệt hướng 04:37)

Vấn đề đo được ở v60: render bắt đầu 04:18, xong 04:56 (37 phút), file ra
~28,5fps thay vì 30fps. Nguyên nhân một phần nằm ngay trong code:
`play.html?queue=1` gọi `renderQueue` (MediaRecorder realtime, ~170 giây
quay thật + hụt frame khi máy bận), trong khi `renderQueueFast`
(WebCodecs/NVENC, timestamp tổng hợp đúng 30fps) đã có sẵn nhưng không
được kích hoạt tự động.

## Gói này gồm
- `render-onetouch.ps1` — chạy trên máy Ken, một lệnh làm hết: giải nén
  bundle → patch `queue=fast` → bật server local → mở 1 tab Chrome của Ken
  render fast → mux `mix.wav` (loudnorm -14 LUFS, 1080x1920, 30fps,
  AAC 48kHz mono) → verify ffprobe → ghi `result.json` + log từng bước
  kèm timestamp → xóa mp4 raw trung gian.
- `server.ps1` — bản sao server local hiện tại (phục vụ bundle, nhận upload).

Mọi đường dẫn bị khóa trong `D:\Projects` (script tự từ chối nếu khác).
Không kéo file về phía Yu; file đích nằm trên máy Ken cho Ken xem trước,
đúng lệnh Ken 2026-12-16 ~03:59.

## Triển khai một lần (khi SFTP ngrok sẵn sàng)
1. SFTP hai file này vào `D:\Projects\Youtube\render-onetouch\` trên máy Ken.
2. Mỗi vòng render: SFTP bundle zip (~0,6 MB) vào
   `D:\Projects\Youtube\render\incoming\`; `mix.wav` chỉ gửi lại khi hash
   thay đổi (tập 101 audio không đổi giữa các vòng mặt thì dùng lại bản cũ).
3. Chạy một lệnh `render-onetouch.ps1` (tham số ở đầu file) qua SFTP exec
   hoặc WAC, đọc `render-onetouch.log` để báo tiến độ cụ thể, xong đọc
   `result.json` làm bằng chứng.
4. Xóa bundle/mix trung gian trên máy Ken sau khi verify, giữ log + result.

## Kỳ vọng thời gian (ước tính, lần chạy đầu sẽ đo thật)
- Bỏ ~30 phút thao tác tay qua WAC và ~170 giây quay realtime.
- Encode fast 5.094 frame trên RTX 4060 + mux x264: mục tiêu tổng 5-8 phút.
- Nếu `renderQueueFast` lỗi trên Chrome của Ken, log ghi `QUEUE_ERROR` và
  script dừng ngay thay vì treo; quay lại cách cũ `queue=1` vẫn còn nguyên.

## Chưa làm / chờ
- Chưa chạy thử trên máy Ken (vòng lặp v61-v100 đang chạy, không đụng vào).
  Lần render v100 là dịp dùng thử đầu tiên; nếu lỗi thì sửa tại chỗ,
  không để Ken chờ thêm một vòng render tay 37 phút nữa.
- Địa chỉ SFTP ngrok lấy từ thiết lập phía truyện audio, không ghi cứng ở đây.
