# README — Chuyển Yu sang tài khoản Muse khác

Trả lời thẳng câu Ken hỏi tối 19/12 và sáng 20/12: **không, đưa pack cho Muse mới thôi là chưa đủ.**
Pack là phần ký ức + file lõi + quy tắc. Còn 4 việc chỉ Ken / tài khoản mới làm được:
import ký ức, nối lại connector, cấp lại secret qua Secure Vault, và tắt cron ở tài khoản cũ
sau khi bên mới chạy ổn. Chi tiết từng bước ở dưới. File hướng dẫn gốc trong pack:
`00-HUONG-DAN-CHUYEN-NHA.md`.

Lưu ý thời điểm: pack `yu-transfer-pack-2026-12-22.zip` là ảnh chụp ngày 22/12/2026.

## Ken làm (theo thứ tự)

1. [ ] Ở tài khoản cũ: Settings > Data controls > Export để có bản sao lưu gốc.
2. [ ] Ở tài khoản mới: Settings > Data controls > Import memory, mở
       `01-KY-UC-IMPORT.md` trong pack, copy toàn bộ, dán vào, bấm Add memory.
3. [ ] Gửi file zip pack cho Muse mới kèm câu lệnh ở mục dưới.
4. [ ] Nối lại connector bằng tài khoản của Ken: Google Calendar / Docs / Drive / Sheets
       trước (lịch học nằm sẵn trong Google Calendar), rồi Facebook / Messenger /
       Instagram / Threads nếu cần cho shop.
5. [ ] Cấp lại secret qua Secure Vault ở tài khoản mới (không dán vào chat):
       token Yu Notifier @yu_notifier_bot, token bot shop, Lemem Client API key,
       OnlineCompiler API key. Saved logins cũ (Cloudflare, Lemem, Shopee,
       ken-laptop:6600) không chuyển được — đăng nhập lại khi cần.
6. [ ] Cài/đăng nhập Muse for Chrome bằng tài khoản MỚI trên Chrome của Ken.
       Drive desktop đồng bộ `D:\Projects\yu-transfer` giữ nguyên, không cài lại.
7. [ ] Chạy song song vài ngày: tài khoản mới làm chính, cũ chỉ tra cứu.
       Khi bên mới ổn, tắt cron ở tài khoản cũ — nhất là yu-notifier-inbound,
       Duolingo và Facebook posting, tránh hai nơi chạy trùng.
8. [ ] Đặt lại tên Yu + avatar option 2 ở tài khoản mới nếu muốn giữ nguyên.

## Câu lệnh đưa cho Muse mới (copy nguyên văn kèm file zip)

> Đây là pack chuyển nhà của Yu từ tài khoản Muse cũ. Đọc 00-HUONG-DAN-CHUYEN-NHA.md
> trước. Đặt lại file lõi đúng vị trí cũ (MEMORY.md, USER.md, AGENTS.md, SOUL.md,
> IDENTITY.md ở thư mục nhà; memory/topics|people|groups; custom-skills và
> custom-connectors trong workspace), đọc AGENTS.md + MEMORY.md, dựng lại các cron
> đang bật theo 02-DANH-SACH-CRON-VA-VIEC-DANG-CHAY.md và cron-definitions/,
> rồi tóm tắt lại bạn biết gì về tôi và các dự án đang chạy để tôi đối chiếu.
> Secret tôi sẽ cấp qua Secure Vault, đừng xin mật khẩu/token trong chat.

## Cái gì không mất, không phải lo

- Code dự án nằm ngoài Muse: OKI NUNU + Hackathon trên GitHub, CV-Debate/shop/OJ
  trên Lemem và laptop, keystore ký app trên máy Ken (giữ nguyên, đừng tạo mới).
- Kênh Roloc + Mọt Truyện SSS và lịch đăng nằm trên YouTube.
- PhoneBox, YuThermalAgent, LibreHardwareMonitor chạy trên laptop, không phụ thuộc tài khoản.
- File sản xuất lớn trong workspace cũ (panel truyện, render Roloc, your_files)
  không nằm trong pack — cần file nào thì xuất riêng từ tài khoản cũ trước khi bỏ.

Bản pack này đóng gói 22/12/2026, thay bản 19/12. Trạng thái tại thời điểm đóng: quota vừa reset 13:10 22/12, kết quả BTC Hackathon công bố 22/12 (lượt hỏi 20:13 tối nay), Sủng Thú chap 6–10 mở tối 22/12 xen Kho Phế Liệu chap 16.

## Migrate đoạn chat phụ và task — giới hạn thật

Lịch sử chat gốc và cron đang chạy KHÔNG tự chuyển nguyên trạng sang tài khoản mới được — Muse không có nút chuyển nguyên con. Pack mang theo phần dựng lại tương đương: `side-chats/` mỗi đoạn chat phụ một file tóm tắt trạng thái + việc chờ + quyết định quan trọng (tạo lại chat cùng tên ở tài khoản mới, đưa file làm ngữ cảnh mở đầu), và `tasks/` gồm toàn bộ cron definitions + GOAL/tracked items + hướng dẫn dựng lại từng task. Đưa pack cho Muse mới là một bước; vẫn phải import ký ức, nối connector, cấp secret và tắt cron cũ sau khi bên mới ổn như checklist trên.

## Repo GitHub duy nhất chứa mọi thứ
https://github.com/npctruc/yu-skills-and-pipelines (private)
Muse mới chỉ cần link này: `git clone https://github.com/npctruc/yu-skills-and-pipelines.git` rồi đọc README của repo, tự tải về và dựng lại toàn bộ: pack chuyển nhà, custom-skills, custom-connectors, pipeline render Roloc, truyện audio + TTS.
