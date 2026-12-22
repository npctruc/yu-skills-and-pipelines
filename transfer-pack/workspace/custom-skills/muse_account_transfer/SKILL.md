# Muse Account Transfer

## Say what does and does not move

- Read `~/docs/memory.md` and the data export section of `~/docs/privacy-and-credentials.md` before describing the move, and ground every claim about import and export in those pages. Product controls change, and a remembered menu path can be wrong by the time the user follows it.

- Tell the user plainly at the start that there is no whole account move. Chat history as chats, app settings, connected accounts, saved logins, browser sessions, paired devices and running schedules do not travel on their own, while memory, files, custom skills and connector docs, goals and schedule definitions can be packed and restored by hand.

- Name the work only the user can do on the new account before packing, covering reconnecting accounts, re-entering secrets through the secure entry flow, pairing devices and browsers again, and approving schedules. A pack that hides this list reads as a one-step move and strands the user halfway.

## Build the pack

- Inventory the live state first, covering core identity and preference files, memory and its topic, people and group files, custom skills and connector docs, goal files, open tracked commitments, and every active schedule and hook with its full definition. Record counts as you go so the delivery can prove completeness instead of asserting it.

- Write a portable memory profile for the import memory flow, leading with who the assistant is, who the user is, the standing rules and the current state of running work. State inside it that schedules and connections from the old account are not live on the new one until rebuilt, so the new assistant does not report them as running.

- Scan the whole pack for secrets before zipping, covering tokens, API keys, private keys, password files and signed links, and list each secret the user must re-provide by name and purpose only. Copy material into the pack, never move or delete the originals.

- Verify the finished archive by listing its contents and checking the file count and size against the inventory, and give the user a checksum. An archive that was never opened after writing is an unverified claim, not a deliverable.

## Deliver the steps, not only the archive

- Deliver a standalone readme file beside the archive, and put the full numbered steps in the delivery message itself. Instructions buried inside a zip are instructions the user has to go digging for, and the first question back will be what to do with the pack.

- Answer the obvious question directly in that message. Handing the pack to the new assistant is one step of several, not the whole move, and the message says which steps come before and after it.

- Order the steps so nothing runs twice and nothing is lost. Export a backup from the old account first, import memory on the new account, hand over the pack and have the new assistant restore files, skills and goals, reconnect accounts and re-enter secrets, recreate schedules in a disabled state, verify, and only then disable the old account schedules.

- Keep the old account untouched until the new one passes verification. Disabling the old schedules early to tidy up leaves a gap where neither account is doing the work.

## Verify the new account before closing the old one

- Test memory with a few questions whose answers live in the packed files, covering identity, a standing rule and one active project. Importing a profile does not prove the new assistant can recall or apply it.

- Test one harmless read per reconnected account and run each recreated schedule once by hand before enabling it. A schedule recreated from its definition can still point at a connection, file or device that does not exist on the new account.

- Close with a checklist that separates done, still to do by the user, and deliberately not moved. The transfer is finished when that list is empty of surprises, not when the archive was sent.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Use the built-in data export as the backup layer beside the hand-built pack. The export preserves the account record, while the pack carries the working state the new assistant needs to restore.

- Restore in two passes when the pack is large, with identity, memory and standing rules first and project files second. The new assistant becomes usable early, and a failure in the second pass does not block the first.
