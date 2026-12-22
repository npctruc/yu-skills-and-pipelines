# Telegram Shop Bot

- `custom.telegram-shop-bot` connects Muse to the Ken AI Store shop bot on Telegram through the Telegram Bot API. It authenticates with the registered `api_key` credential and calls only `api.telegram.org`.

- Helpers live in `~/workspace/custom-connectors/custom.telegram-shop-bot/bin/`. `get_me.py` verifies the bot token, `get_updates.py` reads recent updates, `send_message.py` sends one message to a chat id.

- This is a different bot from Yu Notifier (`custom.telegram`, @yu_notifier_bot). Never mix their credentials or helpers.

## Connect

- The connection was registered with `credentials.request_api_access` and these details. Reuse them to reconnect. The bot is Siêu Thị AI, username `sieuthi_ai_bot`, bot id 9078196811, verified 2026-12-08.

```json
{
  "provider": "telegram-shop-bot",
  "auth_scheme": "api_key",
  "placement": "url_path_segment:/bot{}",
  "api_hosts": ["api.telegram.org"]
}
```

- Before the first change in a conversation, prove access with a harmless read:

```text
python3 ~/workspace/custom-connectors/custom.telegram-shop-bot/bin/get_me.py
```

- Verified 2026-12-08: `getMe` returns `{"ok": true, "result": {"id": 9078196811, "is_bot": true, "first_name": "Siêu Thị AI", "username": "sieuthi_ai_bot"}}`.

## Credentials

- The registered connection holds the credential. Helpers import `/opt/muse/skills/custom-connector-setup/bin/dynamic_credentials.py`, which returns an `hsurr:` surrogate and places it where the provider reads the key. Muse swaps in the real credential only on an approved request to a registered host.

- Never put a key, token, password or cookie in this doc, a helper, a command argument, an environment variable or a log. Never ask the user to paste one in chat.

- Keep redirects disabled on authenticated requests.

- On a 401 or 403, check the request first. Confirm that the helper attached the credential, that the host is registered and that the placement and scopes match.

- Only when a request that carried the credential is still rejected, call `credentials.request_api_access` with the details above and `"reconnect": true`.

## Verify the bot

- `get_me.py` calls `GET /bot<token>/getMe` and prints the bot id, name and username. It reads data only and changes nothing.

```text
python3 ~/workspace/custom-connectors/custom.telegram-shop-bot/bin/get_me.py
```

- A 404 `{"ok": false, "error_code": 404, "description": "Not Found"}` from Telegram means the token is invalid. Do not retry the same token unchanged. Ask the user to re-copy the token from @BotFather and reconnect.

## Send a message

- `send_message.py` calls `POST /bot<token>/sendMessage` with a chat id and text from stdin. It sends one message per invocation to one private chat. Ken's chat id is 7047712345 (@npctruc).

```text
printf '%s' "Exact message text" | python3 ~/workspace/custom-connectors/custom.telegram-shop-bot/bin/send_message.py --chat-id 7047712345 --text-stdin
```

- Verified 2026-12-08: getMe succeeded for this bot. A send through this bot is untested until the shop bot code is finished.

- Do not use `url_with_surrogate_path_segment` for Telegram. It URL-quotes the surrogate (`hsurr:` becomes `hsurr%3A`), the swap fails, and Telegram returns 404. Build the URL with the raw surrogate from `dynamic_credential_entry` instead. This is documented in each helper.

## Read updates

- `get_updates.py` calls `GET /bot<token>/getUpdates` and prints recent updates. Use it only to discover a chat id after the user pressed /start. It reads data only.

```text
python3 ~/workspace/custom-connectors/custom.telegram-shop-bot/bin/get_updates.py
```

## Recover from errors

- 404 `Not Found` means the token is invalid. Re-copy the token from @BotFather and reconnect.

- 400 `Bad Request: chat not found` means the chat id is wrong or the user never pressed /start on the bot. Ask the user to press /start and confirm the chat id from @userinfobot.

- 403 `Forbidden: bot was blocked by the user` means the user blocked the bot. The user must unblock it in Telegram.

- After a failed or timed-out send, check the current state with a read before trying again, because the first request may have completed.

## Limits

- The bot can only message users who pressed /start on it. It cannot message arbitrary Telegram users.

- The placement is `url_path_segment:/bot{}`, so the credential applies to Bot API paths under `/bot<token>/`. It does not cover any other host.

- This connector only proves the token and sends ad hoc messages. The shop bot itself (catalog, cart, checkout, OTP delivery) runs from the Ken AI Store backend (`backend/bot.js`), not from these helpers.

## Related skills

- Use `muse.skill_search` to find other skills and `muse.connector_search` to find other connectors.
