# Cron và việc đang chạy — chụp thật 22/12/2026 (cron.list + hooks.list)

Quota tài khoản cũ hết kỳ 19/12, reset 13:10 22/12/2026; các lượt định kỳ bị bỏ qua không bù.

## Đang bật — dựng lại ở tài khoản mới (tạo ở trạng thái tắt, chạy thử 1 lần, rồi mới bật)
- yu-notifier-inbound — mỗi 1 phút — nhận tin Telegram của Ken, trả lời trực tiếp qua Telegram.
- browser-tab-cleanup-15min — mỗi 15 phút — đóng tab trình duyệt xong/idle 60+ phút.
- duolingo-daily-farm — hằng ngày ~19:15 — Duolingo Pháp review giữ chuỗi/cày điểm, không bài mới, không tiêu gem.
- duolingo-streak-safety-check — hằng ngày ~22:49 — kiểm tra an toàn chuỗi; bị chặn thì không Telegram.
- fb-groups-daily — hằng ngày ~20:13 — đăng group Facebook theo điều kiện Ken 14/12, dừng ngay khi cảnh báo.
- oki-nunu-loop-open-ended — mỗi 45 phút — vòng lặp cải tiến OKI NUNU, đa AI phản biện, không Claude.
- roloc-daily-trend-check — hằng ngày ~09:01 — check xu hướng kênh Thành phố Roloc.
- heartbeat — mỗi 30 phút (hệ thống/tài khoản mới tự có).
- Một lần: hackathon26-btc-result-checkin-2026-12-22 — 20:13 22/12 hỏi kết quả BTC.
- Một lần: roloc-next-batch-check-2026-12-23 — 09:56 23/12 chốt lô Roloc tiếp.
- Một lần: roloc-remind-3-days-left — 09:00 28/12 nhắc Roloc còn 3 ngày video.
- Một lần: npct-oj-lemem-renewal-reminder — 09:16 08/01/2027 nhắc gia hạn Lemem PRO1.

Cron hệ thống feed-pulse/profile-image là của Muse, tài khoản mới tự có, không dựng tay.

## Đang tắt — KHÔNG tự bật lại
hackathon26-optimize-loop (Ken dừng chờ kết quả BTC), chatgpt-round8-retry, lemem-crisp-reply-watch, m7-ci-watch, messenger-stability-watch, milestone-*-progress-check, oki-nunu-10h/12h/care-30/whole-app-20 (đã xong), oki-nunu-ios-ipa-january (không bật lại), roloc-*-loop (đã xong/tạm dừng sản xuất), telegram-progress-* (báo cáo định kỳ tạm dừng vô hạn từ 16/12), telegram-shop-bot-progress-check, yu-notifier-watch. Hook yu-notifier-inbound cũ đã tắt, bỏ hẳn.

Định nghĩa nguyên văn mọi cron trong thư mục cron-definitions/ của pack.

## Việc treo tại 22/12
- Khai báo AI Hệ Thống Sinh Tồn chap 1 trên Mọt Truyện SSS: Ken duyệt sửa tối 19/12, quota chặn, chưa làm.
- Kết quả BTC Hackathon 22/12; không đụng repo đã nộp/lịch sử repo trước khi Ken nói.
- Roloc sản xuất tạm dừng, lịch đăng tới 31/12; Mọt Truyện sản xuất chap 6–10 các bộ + Kho Phế Liệu tiếp.
