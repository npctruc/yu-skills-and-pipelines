#!/usr/bin/env python3
"""Send a Telegram message via the shop bot.

Usage:
  python3 send_message.py --chat-id <CHAT_ID> --text-stdin
  (text read from stdin, one message per invocation)

NOTE: Do not use url_with_surrogate_path_segment here. It URL-quotes the
surrogate (hsurr: -> hsurr%3A), which breaks the authd swap and Telegram
returns 404. Build the URL with the raw surrogate instead.
"""
import argparse
import json
import sys
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import dynamic_credential_entry, read_json_response


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--chat-id", required=True)
    parser.add_argument("--text-stdin", action="store_true", required=True)
    args = parser.parse_args()
    text = sys.stdin.read().strip()
    if not text:
        print("empty message, nothing sent", file=sys.stderr)
        return 2
    entry = dynamic_credential_entry("custom.telegram-shop-bot")
    surr = str(entry["surrogate"]).strip()
    url = f"https://api.telegram.org/bot{surr}/sendMessage"
    payload = json.dumps({"chat_id": args.chat_id, "text": text}).encode("utf-8")
    request = urllib.request.Request(
        url, data=payload, headers={"Content-Type": "application/json"}, method="POST"
    )
    with urllib.request.build_opener(NoRedirect()).open(request, timeout=30) as response:
        result = read_json_response(response)
    if not result.get("ok"):
        print(f"telegram send failed: {result}", file=sys.stderr)
        return 1
    print("sent")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
