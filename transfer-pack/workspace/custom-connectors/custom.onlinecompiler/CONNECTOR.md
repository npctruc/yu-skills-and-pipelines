# OnlineCompiler.io

- `custom.onlinecompiler` connects Muse to OnlineCompiler.io, a code execution API with a Judge0 CE compatible endpoint at `https://api.onlinecompiler.io/api/judge0`. It authenticates with the registered `api_key` credential in the `X-Auth-Token` header and calls only `api.onlinecompiler.io`.

- The helper is `~/workspace/custom-connectors/custom.onlinecompiler/bin/judge0_test.py`. It submits base64 payloads and polls by token exactly the way NPCT::OJ's `judge0_client.py` does, across C++ (language 54) and Python (language 71) verdict cases.

- Ken's account is on the Free plan, which the provider describes as 100,000 runs a month with no card and commercial use allowed. One run is one test case.

## Connect

- The connection was registered with `credentials.request_api_access` and these details. Reuse them to reconnect:

```json
{
  "provider": "onlinecompiler",
  "auth_scheme": "api_key",
  "placement": "custom_header:X-Auth-Token",
  "api_hosts": ["api.onlinecompiler.io"]
}
```

- Keys are created at `https://api.onlinecompiler.io/compilers/api-keys/` after signing in with Google or an email login link. There is no GitHub sign-in.

- Prove access with the verdict test, which spends 8 runs:

```text
python3 ~/workspace/custom-connectors/custom.onlinecompiler/bin/judge0_test.py
```

## Credentials

- The registered connection holds the credential. Helpers import `/opt/muse/skills/custom-connector-setup/bin/dynamic_credentials.py`, which returns an `hsurr:` surrogate and places it where the provider reads the key. Muse swaps in the real credential only on an approved request to a registered host.

- Never put a key, token, password or cookie in this doc, a helper, a command argument, an environment variable or a log. Never ask the user to paste one in chat.

- Keep redirects disabled on authenticated requests.

- On a 401 or 403, check the request first. Confirm that the helper attached the credential, that the host is registered and that the placement and scopes match.

- Only when a request that carried the credential is still rejected, call `credentials.request_api_access` with the details above and `"reconnect": true`.

## Judge code through the Judge0 endpoint

- Post to `/submissions?base64_encoded=true` with `source_code`, `language_id`, `stdin`, `expected_output`, `cpu_time_limit`, `wall_time_limit` and `memory_limit`, all text fields base64 encoded. Poll `GET /submissions/{token}?base64_encoded=true` until `status.id` is above 2.

- Verified on 2026-12-12 with Ken's free key: C++ Accepted, Wrong Answer, Compilation Error and Time Limit Exceeded all returned the Judge0 status ids 3, 4, 6 and 5. Python returned 3, 4 and 5 for Accepted, Wrong Answer and Time Limit Exceeded.

- A Python syntax error returns status 11 Runtime Error (NZEC), not Compilation Error, because interpreted languages are checked as they run. NPCT::OJ must map that case itself if it wants a CE verdict for Python.

- The first submission took about 14 seconds end to end and later ones about 1.4 to 3 seconds including half-second polling. Reported run time and memory come back in the `time` and `memory` fields.

- NPCT::OJ needs no code change for this endpoint. Set `OJ_JUDGE_BACKEND=judge0`, `OJ_JUDGE0_URL=https://api.onlinecompiler.io/api/judge0` and `OJ_JUDGE0_AUTH_TOKEN` to the key.

## Recover from errors

- HTTP 429 means an account limit or busy servers. Retry with backoff, and check whether a batch was admitted before resubmitting it.

- After a failed or timed-out change, check the current state with a read before trying again, because the first request may have completed.

## Limits

- A `memory_limit` below 512 MB is ignored, so memory limits are not enforced as tightly as self-hosted Judge0. Reported time is wall-clock, not CPU time.

- Language ids 44, 70, 89 and 96 do not run. Older ids run on current compiler versions, so language 54 runs G++ 15 and language 71 runs Python 3.14.

- The Free plan has no SLA. Quota, concurrency and pricing are provider claims that can change.

## Related skills

- Use `muse.skill_search` to find other skills and `muse.connector_search` to find other connectors.
