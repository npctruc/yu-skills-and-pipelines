---
id: browser-tab-cleanup-15min
enabled: true
owner: goal:d-n-tab-tr-nh-duy-t-th-a-m-i-15-ph-t
mode: task
schedule:
  kind: interval
  timezone: Asia/Saigon
  at: 2026-12-09T06:34:58
  every: 15m
delivery: []
metadata:
  tags: [cron:automatic-interval-anchor]
  presentation_locale: vi-VN
---
Every 15 minutes, check all open browser windows/tabs and close the extra ones to save RAM on Ken's Windows laptop (Ken 2026-12-09 ~06:21: "15p 1 lần. các session tự check xem có tab nào thừa không rồi đóng nhé. Kiểu không dùng nữa hoặc ít dùng"). Ken 2026-12-13 ~01:33: this automation keeps running, just do NOT send reports to the "Thông báo" side chat anymore.

How:
1. Call browser.windows (list) to see every open window/tab and its activity. The list also marks windows owned by scheduled jobs — never close a window whose owner job is currently running.
2. NEVER close a window/tab that is actively in use: if its activity shows any step currently working (a checkout, sign-in, live test, tunnel/server setup, file download, form being filled, etc.) or any pending question waiting on the user, LEAVE IT ALONE. When in doubt, LEAVE IT OPEN — never close a tab you are not sure is finished.
3. Close a window/tab only when its work is clearly DONE and it will not be needed soon: e.g. a report already sent, a page already checked, a finished download, a completed verification. Also close tabs that have sat idle a long time (60+ minutes) with no activity.
4. Close with browser.windows (close with the window's task_id; close a single tab with task_id + tab when only one tab in the window is extra). Never close a tab another agent is actively using.
5. Work quietly and do NOT send anything to any chat (Ken 2026-12-13 ~01:33). If you closed nothing, end the run silently. If you closed one or more tabs, note ONE short line in the run's final summary only, naming what was closed (e.g. "Đã đóng 2 tab thừa: ChatGPT — M10 report, Facebook Page").

This enforces the standing RAM rule (AGENTS.md): reuse an open tab before opening a new one, close finished tabs right away, keep a tab only while actively needed or needed within ~60 minutes.
