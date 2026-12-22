#!/usr/bin/env python3
"""Read recent updates to discover chat ids after users pressed /start.

NOTE: Do not use url_with_surrogate_path_segment here. It URL-quotes the
surrogate (hsurr: -> hsurr%3A), which breaks the authd swap and Telegram
returns 404. Build the URL with the raw surrogate instead.
"""
import sys
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import dynamic_credential_entry, read_json_response


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def main() -> int:
    entry = dynamic_credential_entry("custom.telegram-shop-bot")
    surr = str(entry["surrogate"]).strip()
    url = f"https://api.telegram.org/bot{surr}/getUpdates"
    request = urllib.request.Request(url, method="GET")
    with urllib.request.build_opener(NoRedirect()).open(request, timeout=30) as response:
        result = read_json_response(response)
    print(result)
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
