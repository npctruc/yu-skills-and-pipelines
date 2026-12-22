---
id: oki-nunu-ios-ipa-january
title: Build iOS IPA bản mới nhất khi quota GitHub reset (tháng 1/2027)
enabled: false
owner: goal:oki-nunu-time-management-app
mode: task
schedule:
  kind: daily
  timezone: Asia/Saigon
  time: 09:01:43
timeout_secs: 7200
delivery:
  - chat_id: 99b0735d-a19c-43e9-9c7c-33a4f2b65dbd
metadata:
  tags: [cron:timing-window:3600s]
  originating_chat_context_json: '{"chat_id":"99b0735d-a19c-43e9-9c7c-33a4f2b65dbd","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"cc779c8f-e390-4b2c-b7ba-1804d7e95298"}'
  presentation_locale: vi-VN
---
Build the OKI NUNU unsigned iOS IPA for the then-latest release via GitHub Actions and attach it to that public release. Ken asked for the latest iOS build on 2026-12-11; it could not run in December 2026 because the GitHub account's free Actions minutes were exhausted (quota resets 2027-01-01). This job retries daily until done, then disables itself. Note (updated 2026-12-14): latest release was v3.1.0 at that point, superseding the original v1.0.0 wording — always target the latest release at run time, never a hardcoded old version.

First, determine the latest release: gh release view --repo npctruc/oki-nunu-releases --json tagName,assets (no tag = Latest). Let TAG be that tagName (e.g. v3.1.0) and VER be TAG without the leading v. The IPA asset name is oki-nunu-v<VER>-unsigned.ipa.

Guards (check first, in order):
1. If today's date (Asia/Saigon) is before 2027-01-02, do nothing and finish silently (no report to Ken).
2. If an asset named oki-nunu-v<VER>-unsigned.ipa already exists on release TAG of npctruc/oki-nunu-releases, the work is done: disable this cron (id: oki-nunu-ios-ipa-january) and finish silently.
3. If today's date is after 2027-01-07 and the IPA is still not attached, send Ken a Telegram notice (format below, stopped variant) saying the iOS build is still blocked and why, disable this cron, and report in the OKI NUNU chat.

Work:
1. Trigger CI: gh workflow run ios-widget.yml --repo npctruc/oki-nunu (workflow_dispatch). The workflow's iOS job (macos-15) builds the unsigned device IPA from current main and uploads artifact oki-nunu-unsigned-ipa; the Android job also runs and verifies the release APK signature. Before triggering, confirm current main's pubspec version matches VER; if main is ahead of the latest release, still build main but attach to TAG only if versions match — otherwise report the mismatch in the OKI NUNU chat and stop without attaching.
2. Wait for the run to finish (gh run list / gh run watch; allow up to ~60 minutes).
   - If the run never starts or fails immediately with a billing/quota/spending-limit message: quota has not reset yet. Finish quietly (no report) and let tomorrow's run retry, unless guard 3 applies.
   - If the run fails for a code/build reason: read the failing step log (gh run view --log-failed), send Ken a Telegram stopped notice with the failing step in one line, report details in the OKI NUNU chat, disable this cron (do not loop on a broken build), and finish.
3. On success: download the artifact (gh run download <run-id> --repo npctruc/oki-nunu --name oki-nunu-unsigned-ipa), verify the IPA before publishing: unzip listing contains Payload/Runner.app and Payload/Runner.app/PlugIns/WidgetExtension.appex; Info.plist CFBundleIdentifier is com.okinunu.app and CFBundleShortVersionString equals VER. Rename the file to oki-nunu-v<VER>-unsigned.ipa.
4. Attach it: gh release upload <TAG> oki-nunu-v<VER>-unsigned.ipa --repo npctruc/oki-nunu-releases. Verify with gh release view (asset present with size and digest).
5. Report success: Telegram via python3 ~/workspace/custom-connectors/custom.telegram/bin/send_message.py --chat-id 7047712345 --text-stdin with exactly this shape (substituting TAG):
✅ OKI NUNU · Xong: build iOS <TAG> (IPA unsigned) + gắn vào release
██████████ 100%
Link: https://github.com/npctruc/oki-nunu-releases/releases/tag/<TAG>
==============================
(30 equals signs on the last line.) Also report in the OKI NUNU chat with IPA size and SHA-256. Then disable this cron (id: oki-nunu-ios-ipa-january).

Stopped Telegram variant:
🚨 CẦN KEN VÀO XEM
⏸ OKI NUNU: <one line: what is blocked and what Ken must do>
==============================

Notes: the IPA is unsigned (no Apple Developer account); iPhone install is sideload-only with a free Apple ID (7-day expiry, widgets/App Groups nearly won't work). Never print secrets. Source repo is private npctruc/oki-nunu (main); releases repo is public npctruc/oki-nunu-releases.
