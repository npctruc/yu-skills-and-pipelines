---
display_name: "Khang"
first_name: "Khang"
summary: "Lemem support staff member Ken deals with via Crisp chat about hosting for his projects; the MCP endpoint thread closed 2026-12-12 when Ken dropped MCP after khang's 'tắt vpn là được' reply."
rank: 7
updated: 2026-12-13
---

# Khang

## Facts
- Lemem staff member appearing as "khang" in the Crisp support chat on Ken's Lemem panel account (memory/2026-12-12.md#L247, memory/2026-12-12.md#L276).
- Contact is through that Crisp thread; messages there are sent on Ken's behalf by Yu (memory/2026-12-11.md#L705, memory/2026-12-12.md#L266).
- Last spoke: 2026-12-12, when khang's reply to the `/api/mcp` Cloudflare-challenge request came back as "tắt vpn là được" (relayed by Ken at ~17:05 +07; window conversation, user message `message:2dc1d000-29c1-421c-819c-f60fb382f15f`).

## History
- 2026-12-11: Ken's NPCT::OJ hosting questions sat unanswered in the Crisp thread, support last active about 8 hours earlier (memory/2026-12-11.md#L780).
- 2026-12-12: khang replied that Lemem sells NAT VPS "y hệt vps của các bên khác" except for limited open ports and a shared IP, without confirming KVM/own kernel, Docker privileged mode, cgroup v1 via GRUB, Judge0 AUP compliance, MAX 3 stock, or the LEMEMMAX discount (memory/2026-12-12.md#L247). A four-point follow-up sent at Ken's direction got a terse pushback naming the Xeon E5-2686 v4 CPU and pointing to the TOS instead of answering (memory/2026-12-12.md#L266, memory/2026-12-12.md#L276).
- 2026-12-12: Ken stopped asking — first planning to test on a rented MAX 1, then settling on the free OnlineCompiler.io API for Judge0 plus a Lemem PRO1 for the Django web (window conversation, user messages `message:bb9a80ea-a901-4146-a058-780ad831f6b5`, `message:375c790b-1fd8-4b01-bcb1-8faa9fadcce1`).
- 2026-12-12: a request to lift the Cloudflare challenge on `/api/mcp` got khang's one-line reply "tắt vpn là được" (~17:05 +07), which did not fit Yu's server IP; Ken closed the matter with "Thôi, bỏ MCP" (~17:06 +07) and no further message was sent (window conversation, user messages `message:2dc1d000-29c1-421c-819c-f60fb382f15f`, `message:0b87d2af-68e7-42b4-a338-e0b6acc7f718`).

## The relationship
- Observed tie only: a hosting-provider support contact Ken reaches through the Lemem panel's Crisp chat, with Yu drafting and sending the messages on his behalf. No personal relationship is named in the evidence.
- Communication pattern: khang visibly pushed back on a long, AI-drafted multi-question message, answering tersely and pointing to the TOS (memory/2026-12-12.md#L276). His MCP reply was likewise a terse one-liner ("tắt vpn là được") that did not engage with the server-IP detail. Short, human-sounding, single-issue messages are the safer approach with him; long question lists did not get yes/no answers.

## In common
- Lemem hosting for Ken's projects: the NPCT::OJ/Judge0 NAT VPS inquiry and the Lemem MCP endpoint are the topics of their exchanges so far (memory/2026-12-12.md#L247, window conversation `message:assistant-msg-e76ae35e-8872-3a65-320c-8e5a35de2770`). Ken now runs the NPCT::OJ Django web on a Lemem PRO1 server (created 2026-12-12), so Lemem support remains the channel if hosting issues come up (window conversation, assistant message `message:assistant-msg-c41e43d8-7f8a-bddf-cdd5-b342ab1c2149`).

## Open threads
- [x] Cloudflare challenge on `/api/mcp` — khang's "tắt vpn là được" did not resolve it; Ken dropped MCP entirely on 2026-12-12.
- [x] Judge0 technical confirmations (KVM, Docker privileged, cgroup v1, AUP) — closed 2026-12-12; Ken went with OnlineCompiler.io plus a Lemem PRO1 instead.

## Strengthening
