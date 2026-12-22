# Kế hoạch sản xuất 200 tập Roloc (031–230)

Ngày lập: 2026-12-13. Ken chốt: sản xuất liền 200 tập, xóa dữ liệu thô sau mỗi lô, chỉ giữ final + kịch bản từng tập trên máy Ken để tiết kiệm dung lượng. Sản xuất xong toàn bộ thì vào WAC shutdown máy Ken.

## Dung lượng dự kiến
- Final: ~53MB/tập (đo 021–030: 48,6–58,3MB) × 200 ≈ **10,6GB** trong `D:\Projects\Youtube\Final_Videos\`.
- Kịch bản .md: ~5KB/tập × 200 ≈ 1MB.
- Dữ liệu thô tạm mỗi lô 10 tập (webm 67–79MB + wav ~13MB + TTS/work ~15MB/tập): ~1,0–1,1GB/lô, **xóa ngay sau khi verify final của lô** → không tích lũy.
- VM: giữ pipeline code + episodes/*.json + Scripts_Archive; xóa work/, mixes*.zip, render-bundle sau mỗi lô.

## Chia lô
20 lô × 10 tập: 031–040, 041–050, …, 221–230. Mỗi lô chạy trọn quy trình rồi mới sang lô kế (render realtime ~2,5 phút/tập ≈ 25 phút/lô + TTS/mux/upload).

## Quy trình mỗi lô
1. **Kịch bản**: ChatGPT project Youtube, hộp thoại riêng mới mỗi vòng, text only (không gửi ảnh). Công thức 150s: mở bằng hậu quả + câu đau, luật cảnh 3, ba lần thử–ba lần mất, twist 75–88%, dư âm + câu cửa miệng "Ở Mười Ba, không có gì miễn phí" + câu hỏi comment. 20 cảnh/tập, 120–170s.
2. **Convert**: episodes/NNN.json (autoShots shotLen 1.6, env/nhân vật/biểu cảm theo pipeline v2).
3. **TTS + mix**: giọng 1 `avocado_v2:vd3_qvd_00052` speed 108, loudnorm −14 LUFS.
4. **Đóng gói**: render-bundle.zip + mixes chia ≤60MB/file (giới hạn đính kèm browser ~100MB) → upload WAC vào `D:\Projects\Youtube\`, verify size.
5. **Render RTX**: server.ps1 localhost:8123, Chrome profile chrome-rtx, `play.html?queue=1`, theo render.log đủ 10/10 upload.
6. **Mux + verify**: mux_all.ps1 → Final_Videos, ffprobe từng tập 1080×1920, duration 120–170s, size; không ghi đè final cũ.
7. **Lưu kịch bản máy Ken**: xuất .md từng tập vào `D:\Projects\Youtube\Scripts\` (đồng thời giữ bản VM Scripts_Archive).
8. **Xóa raw**: VM work/ + mixes*.zip + bundle; máy Ken render\out webm + mixes wav của lô. Chỉ xóa sau khi verify final xong.
9. **Báo cáo**: Telegram khi xong lô / khi kẹt chờ Ken (separator 30 '='); cập nhật master log.

## Quy tắc cứng
- Không đăng YouTube khi chưa có lệnh Ken; không tiêu tiền/mua/subscribe.
- Browser: Chrome máy Ken, reuse tab, đóng tab ngay khi xong; session hết hạn thì dừng báo Ken, không tự đăng nhập.
- Final verify độc lập bằng ffprobe/log thật, không báo xong theo lời worker.
- Xong cả 200 tập (230 final verify đủ): vào WAC shutdown máy Ken theo lệnh Ken 2026-12-13, báo Telegram trước khi tắt.
