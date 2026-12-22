# Lemem

- `custom.lemem` connects Muse to Lemem through its hosted MCP server at `https://panel.lemem.dev/api/mcp`. It authenticates with the registered `api_key` credential as a Bearer header and calls only `panel.lemem.dev`.

- The helper is `~/workspace/custom-connectors/custom.lemem/bin/client.py`, an MCP Streamable HTTP client with `list-tools` and `call-tool` commands. It routes through the environment proxy and never follows redirects.

- The key created on 2026-12-12 is named "Yu MCP" with the "Client API only" MCP limit, which blocks admin API routes. Its panel permissions are narrow: only the SERVERS user group (4 permissions) plus all 101 server permissions, with no Account, API Keys, Security, SSH, Sessions or Settings permissions, no expiry and no IP restriction. Account balance, billing and buying new servers are likely outside this key scope until verified.

## Connect

- The connection was registered with `credentials.request_api_access` and these details. Reuse them to reconnect:

```json
{
  "provider": "lemem",
  "auth_scheme": "api_key",
  "placement": "bearer_header",
  "api_hosts": ["panel.lemem.dev"]
}
```

- Prove access with a harmless read before the first change in a conversation:

```text
python3 ~/workspace/custom-connectors/custom.lemem/bin/client.py list-tools
```

- Add each verified tool name to `ALLOWED_TOOLS` in the client before calling it. Tools the server adds later stay blocked until reviewed.

```text
python3 ~/workspace/custom-connectors/custom.lemem/bin/client.py call-tool --name <tool> --arguments-file <path-to-json>
```

## Credentials

- The registered connection holds the credential. Helpers import `/opt/muse/skills/custom-connector-setup/bin/dynamic_credentials.py`, which returns an `hsurr:` surrogate and places it where the provider reads the key. Muse swaps in the real credential only on an approved request to a registered host.

- Never put a key, token, password or cookie in this doc, a helper, a command argument, an environment variable or a log. Never ask the user to paste one in chat.

- Keep redirects disabled on authenticated requests.

- On a 401 or 403, check the request first. Confirm that the helper attached the credential, that the host is registered and that the placement and scopes match.

- Only when a request that carried the credential is still rejected, call `credentials.request_api_access` with the details above and `"reconnect": true`.

## Recover from errors

- HTTP 403 with `cf-mitigated: challenge` means Cloudflare challenged the request before it reached Lemem. This happened on every attempt from the Muse VM on 2026-12-12, including with a browser user agent, so the credential itself is still unverified. Do not reconnect or rotate the key for this error. The fix is Lemem exempting `/api/mcp` from the Cloudflare challenge, or reaching the endpoint from an unchallenged network.

- After a failed or timed-out change, check the current state with a read before trying again, because the first request may have completed.

## Limits

- No Lemem MCP tool has been listed or called successfully yet because of the Cloudflare challenge above. Every operation is untested until `list-tools` succeeds.

- The panel describes the scope as everything the panel API offers, limited by the key permissions. It does not confirm individual actions such as creating a VPS or topping up balance.

## Related skills

- Use `muse.skill_search` to find other skills and `muse.connector_search` to find other connectors.
