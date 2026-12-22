#!/usr/bin/env python3
"""Read recent updates to discover Ken's chat_id after he pressed /start.

NOTE: Do not use url_with_surrogate_path_segment here. It URL-quotes the
surrogate (hsurr: -> hsurr%3A), which breaks the authd swap and Telegram
returns 404. Build the URL with the raw surrogate instead.
"""
import argparse
import json
import sys
import urllib.parse
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import dynamic_credential_entry, read_json_response


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def main() -> int:
    parser = argparse.ArgumentParser(description="Read Telegram updates for Yu Notifier.")
    parser.add_argument("--offset", type=int, default=None,
                        help="Confirm (acknowledge) updates up to offset-1 on the server. "
                             "Omit to only peek without confirming.")
    parser.add_argument("--limit", type=int, default=None,
                        help="Max updates to return (1-100).")
    parser.add_argument("--timeout", type=int, default=0,
                        help="Long-poll timeout in seconds (0 = return immediately).")
    args = parser.parse_args()
    entry = dynamic_credential_entry("custom.telegram")
    surr = str(entry["surrogate"]).strip()
    params = {}
    if args.offset is not None:
        params["offset"] = args.offset
    if args.limit is not None:
        params["limit"] = args.limit
    if args.timeout:
        params["timeout"] = args.timeout
    query = ("?" + urllib.parse.urlencode(params)) if params else ""
    url = f"https://api.telegram.org/bot{surr}/getUpdates{query}"
    request = urllib.request.Request(url, method="GET")
    with urllib.request.build_opener(NoRedirect()).open(request, timeout=30) as response:
        result = read_json_response(response)
    # Print real JSON (not Python repr): hook scripts and other tools parse
    # this output with jq. print(result) used to emit {'ok': True, ...}
    # which jq cannot parse, so the inbound hook silently saw zero messages.
    print(json.dumps(result))
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
