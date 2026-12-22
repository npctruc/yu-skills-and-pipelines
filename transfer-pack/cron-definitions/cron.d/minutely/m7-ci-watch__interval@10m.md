---
id: m7-ci-watch
title: Theo dõi CI Milestone 7 (iOS Widgets)
enabled: false
mode: task
schedule:
  kind: interval
  timezone: Asia/Saigon
  at: 2026-12-08T18:09:39
  every: 10m
delivery:
  - chat_id: 679218a9-f130-4e83-a7d7-b021aa986bc0
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"679218a9-f130-4e83-a7d7-b021aa986bc0","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false}'
  presentation_locale: vi-VN
---
Theo dõi lần chạy CI đầu tiên của workflow iOS Widgets cho Milestone 7 (repo npctruc/oki-nunu) sau khi push commit 792a46d + tag m7.

Cách kiểm tra (không làm phiền công việc đang chạy):
- Chạy trong ~/workspace/time-app: gh run view 48045106512 --json status,conclusion,jobs --jq '{status, conclusion, jobs: [.jobs[] | {name, conclusion}]}' (hoặc gh run list --limit 3 nếu lệnh trên lỗi).
- Nếu status vẫn là queued/in_progress/waiting/pending: kết thúc yên lặng — báo cáo cuối chỉ ghi đúng một dòng "CI M7 vẫn đang chạy." và không làm gì thêm.
- Nếu status là completed:
  - Ghi rõ kết luận từng job (ios-widget và android-widgets): success hay failure, kèm lỗi ngắn gọn nếu có (lấy bằng gh run view 48045106512 --log-failed nếu failure, chỉ lấy 30 dòng cuối liên quan).
  - Nếu tất cả success: báo "CI M7 PASS — iOS Widget Extension build được trên macOS CI, Android build qua" (chỉ khẳng định những gì log chứng minh được; không khẳng định hành vi thật trên thiết bị).
  - Nếu có job failure: báo rõ job nào fail và lỗi gì, không tự sửa code.
  - Sau khi báo cáo xong, disable chính cron này (gọi cron.update với id m7-ci-watch, enabled false) để dừng theo dõi.
- Không commit, không push, không sửa code trong job này. Chỉ đọc trạng thái CI.
