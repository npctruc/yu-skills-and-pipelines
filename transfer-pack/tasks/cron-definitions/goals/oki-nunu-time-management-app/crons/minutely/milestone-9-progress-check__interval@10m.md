---
id: milestone-9-progress-check
title: Milestone 9 progress check
enabled: false
owner: goal:oki-nunu-time-management-app
mode: task
schedule:
  kind: interval
  timezone: Asia/Saigon
  at: 2026-12-08T23:49:39
  every: 10m
delivery:
  - chat_id: 99b0735d-a19c-43e9-9c7c-33a4f2b65dbd
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"99b0735d-a19c-43e9-9c7c-33a4f2b65dbd","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"cc779c8f-e390-4b2c-b7ba-1804d7e95298"}'
  presentation_locale: vi-VN
---
Check progress of Milestone 9 — Calendar Integration: Native Calendar Access, External Event Visibility, and Safe Task Export for the Chrona/OKI NUNU Flutter app, and report to Ken in this OKI NUNU side chat EVERY 10 minutes, even if nothing changed.

How to check (do not disturb the running work, do not restart it, do not poll in a loop):
- Run `subagent.list` (direct scope): is the Milestone 9 agent still running, done, failed, or interrupted? How long has it been running? When was its last activity?
- Check the workspace with `ls ~/workspace/time-app/lib/features ~/workspace/time-app/lib/domain ~/workspace/time-app/docs ~/workspace/time-app/test 2>&1` and `cd ~/workspace/time-app && git log --oneline -3 && git tag && git status --short` — note new/changed M9 calendar files, docs/CALENDAR_INTEGRATION.md, test files, and whether tag m9 exists yet.
- If the Milestone 9 agent has finished, read its final report and deliver the Milestone 9 result to Ken, then disable this cron (do not keep reporting).

Report in Vietnamese, one brief message every run, ALWAYS in this exact format:
- First "Đã làm:" followed by a short bullet list of what is done (files/features that exist, test/analyze results if any).
- Then "Chưa làm:" followed by a short bullet list of what is not done yet (missing tests, docs, analyze/test results, commit/tag m9, or anything still pending).
- One line on any error/blocker, or "Không có lỗi gì." if none.
- LAST line, at the very bottom of the report: Milestone 9 — ~X% hoàn thành.

Estimate X% honestly from observable evidence. Use this rough scale: ~10% = only inspection/domain files started; ~30% = some calendar abstraction/native files present; ~50% = most platform + UI + tests present, not yet run; ~70% = tests/analyze running or being fixed; ~90% = tests passing, docs/commit remaining; 100% = commit + tag m9 exist and working tree clean. Do not invent precision — a rough estimate with the done/not-done lists is what Ken wants.
If Milestone 9 is done, deliver the result and stop this progress check: the autonomous ChatGPT loop takes over from there.
This job exists only for Milestone 9 progress. It does not build anything itself and must not touch D:\Projects\Time.
