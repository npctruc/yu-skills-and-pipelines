---
id: oki-nunu-build-release-11h-2026-12-16
title: OKI NUNU build + phát hành 11h 16/12
enabled: true
owner: goal:oki-nunu-time-management-app
mode: task
schedule:
  kind: runonce
  timezone: Asia/Saigon
  at: 2026-12-16T11:00:00
delivery:
  - chat_id: 99b0735d-a19c-43e9-9c7c-33a4f2b65dbd
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"99b0735d-a19c-43e9-9c7c-33a4f2b65dbd","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: vi-VN
---
Build và phát hành OKI NUNU bản tiếp theo (dự kiến 5.2.0) theo lệnh Ken 2026-12-16 04:47 'tầm 11h thì build xong push lên rồi vòng lặp tiếp'. Ken đã duyệt phát hành lúc 11:00 hôm nay 2026-12-16, không cần hỏi lại.
PHỐI HỢP VỚI VÒNG LẶP: trước khi bump version, kiểm tra cron oki-nunu-loop-open-ended có vòng nào đang chạy/dở không (cron.status/runs + git status/HEAD của ~/workspace/time-app + origin/main). Nếu vòng lặp đang chạy và chưa commit, chờ nó commit+push xong hoặc xác nhận tree sạch và HEAD ổn định rồi mới bump; không bump/build trên WIP dở, không chạy full suite song song với vòng lặp. Sau khi bump+push, trước khi publish kiểm tra lại origin/main không có commit lạ chen vào giữa; nếu có, pull/rebase phần bump, chạy lại analyze+test liên quan rồi mới publish. Vòng lặp đã được dặn từ 10:50 2026-12-16 chỉ phản tư/nghiên cứu, không commit, cho tới khi release này verify xong.
Quy trình: đọc ~/memory/topics/oki-nunu.md; VM source ~/workspace/time-app. Bump version kế tiếp sau 5.1.0 (5.2.0+9 nếu chưa ai bump), pubspec + Settings strings + CHANGELOG tiếng Việt trước; analyze + full test; commit+push private repo npctruc/oki-nunu. Không GitHub Actions build.
Build APK release trên máy Ken qua Chrome của Ken/WAC https://ken-laptop:6600/ (device browser, reuse tab, đóng tab sau; mọi file trên máy Ken chỉ trong D:\Projects, không ghi ổ C; WAC đòi mật khẩu thì dừng báo Ken qua Telegram; pull bằng git -c credential.helper= -c "credential.helper=!gh auth git-credential" pull; source D:\Projects\Apps\oki-nunu; không xóa key.properties/keystore, không in mật khẩu). Verify package com.okinunu.app, version, signing fingerprint khớp 1A:E2:61:DC:...:1B:BD, size + SHA-256. Full set D:\Projects\Apps\oki-nunu\releases\<version>\ gồm APK + RELEASE_NOTES.md + INSTALL.md + PRIVACY_POLICY.md.
Publish GitHub release repo npctruc/oki-nunu-releases qua gh API, notes tiếng Việt trước, đính APK + INSTALL + PRIVACY. Build IPA unsigned Codemagic app 6b1f19a4a6677d194be6b003 workflow ios-unsigned-ipa, Validate IPA pass, tải artifact bằng Codemagic API token Ken đã cho phép (token không in ra chat/log/file thường; chuyển file theo quy tắc SFTP/ngrok nếu cần, không qua Drive/Chrome download), verify Info.plist app+WidgetExtension, đính oki-nunu-v<version>-unsigned.ipa vào release + folder local. Verify assets/digests qua gh.
Báo Telegram format OKI + chat OKI NUNU: link release, sizes, SHA-256, test counts, checklist test máy thật ngắn. Sau khi phát hành, vòng lặp oki-nunu-loop-open-ended vẫn chạy tiếp như cũ, không tắt.
