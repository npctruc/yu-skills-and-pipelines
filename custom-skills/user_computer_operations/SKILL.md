# User Computer Operations

## Reach the machine without taking it over

- Prefer a non interactive channel such as a shell, admin console or synced folder over a remote desktop session. A remote desktop sign in can lock or disconnect the person sitting at the machine, even when they approved enabling it.

- Warn the user before any step that will take over their screen, keyboard or signed in session, and get approval for that occasion. Approval to enable a remote feature is not approval to use it whenever the work is convenient.

- Disconnect as soon as the interactive step ends and confirm the session is back with the user. Never click reconnect to win back a session the user has retaken, and never leave their desktop signed in under your control.

- Verify the account and machine identity on the page or shell itself before changing settings, syncing folders or installing anything. A reachable machine or a signed in app under the wrong account is the wrong destination, and syncing to it moves real files to the wrong place.

## Verify the session before reporting a block

- Treat a login page in a cloud browser, a guest profile or a fresh tab as evidence about that browser only. It says nothing about the session in the user's own browser, where they are usually already signed in.

- Check the user's own browser first, reusing the open tab for that site and reading the real signed in state from the profile, account name or input area on the page. Report logged out only when that check shows it.

- Retry once after a wait when a lock screen, screensaver or sleeping display could have hidden the session, since those produce false login redirects. A single redirect is not a verdict.

- Report an unresolved block with the page address and what the page actually showed, and phrase it as that browser being unavailable to you when that is the truth. Asking the user to sign in again for a session that was never lost teaches them to ignore the next real block.

- Preflight the session for scheduled browser work early enough for the user to fix a real problem before the slot. Discovering the same missing session at run time, run after run, wastes every slot and leaves the work undone.

## Keep files where the user put them

- Put everything you create on their machine in the folder the user designated for your work, including temp files, caches, model downloads and tool state. Redirect those paths before the first run, and stop and report when a tool insists on writing outside the designated area instead of quietly accepting it.

- Inventory before deleting or uninstalling anything. Separate your own project files and caches from the user's personal files, leave personal files untouched, and ask about ambiguous toolchains or apps whose removal would cost a reinstall later.

- Report cleanup by what was removed and how much space came back, verified after the delete. List what you deliberately kept and why, so the user can overrule the keep list in one reply.

## Move files through one proven route

- Settle on one transfer route and prove it with a small file before a batch depends on it. Rebuilding a route the user already abandoned, or cycling through tunnels, browser downloads and new tools mid batch, makes the user wait while nothing moves.

- Clean or archive the old contents of a sync folder before enabling sync on it. Enabling sync on a folder full of old files uploads all of them.

- Verify arrival on the receiving side by name, size and checksum where it matters, then delete the transferred copies on both sides when the user wants the route kept empty. A file listed in a sync folder is not proof the other side can open it.

- Keep production running while a transfer route is being fixed. A blocked upload path blocks delivery, not scripting, rendering or review on the side that already has the material.

## Run heavy work without cooking the machine

- Check temperature, load, power plan and the heaviest running processes before starting a long render, training run or benchmark on the user's machine. Total CPU can look low while CPU and GPU heat together pin a laptop at its thermal limit.

- Run one heavy CPU plus GPU job at a time on a shared laptop, and watch for a helper process spinning a full core with no progress. Stacked renders, sync loops and browser load add heat that no single process report explains.

- Pause or throttle your own job and report it when temperature stays at the thermal limit, recording the exact resume point first. Finishing a chapter or episode is not worth throttling everything else the user is doing, and a paused job with a checkpoint resumes cleanly.

- Verify after every restart that services, sync and background jobs actually came back, instead of assuming they did. A restarted machine silently drops manual services and half finished renders, and the next report should name what is running and what is not.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Batch the steps that truly need the user's screen, password or approval into one short session with everything prepared, instead of interrupting them once per step.

- Keep a small status file on both machines naming the current job, its checkpoint and the last verified transfer, so either side can resume after a restart without rechecking everything.
