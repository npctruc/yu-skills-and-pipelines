# Social Publishing Group Safety

## Correction to Social Publishing

- Apply this correction alongside [Social Publishing](/opt/muse/skills/social-publishing/SKILL.md) whenever posting into groups or communities, or posting the same content to several destinations in one run. The base skill supplies everything else.

- Treat a user instruction to pause, wait or be careful after a block, checkpoint or restriction as a stop, not as permission to continue more slowly. Resume only when the user explicitly says to resume, even if the block appears lifted or the account signs in cleanly again.

- Stop the whole run at the first warning, checkpoint, human confirmation prompt, ad or account restriction, or post that fails to submit. Report what happened and wait, instead of retrying, switching destination or probing whether the next post goes through.

- Verify the signed-in account name on the page itself before preparing, uploading or posting anything, and stop if it is not the account the user named for this run. A clean session under the wrong account is still the wrong account, and posting from a personal or admin account by mistake is not recoverable by deleting later.

- Preflight the session well before a scheduled group run, early enough for the user to fix it. Discovering a missing session at run time, run after run, wastes the slot and leaves pending posts unchecked.

- Treat a login page that appears after the user says they signed in or switched account as an unverified session mismatch, not proof they are logged out. Recheck once after a wait, confirm the browser itself is reachable, record the page address and what it showed, then stop the run and report it promptly in the same run. Never skip the run silently, and never attempt a password or social sign in the user has not authorised for that service and account.

- Carry every pending approval destination forward to the next run by name, and check those pending posts first when a session works again, before any new post. A group with a post still pending approval never gets a second copy.

- Post only at hours when the audience is normally awake in their timezone, unless the user names another window. A resumed run that fires in the middle of the night looks automated even with randomised gaps.

- Vary the wait between posts in a multi-destination run with randomised, human paced gaps, and never post in fixed intervals or rapid bursts. Repeated identical timing across many groups is what gets accounts flagged.

- Report a group post by its real state. Submitted, pending admin approval, approved and live are different states, and a post sitting in a pending queue is not published, however clean the submission looked.

- Verify each group post in the group itself after posting. Name any destination that is still pending, rejected or unverified when you report the run.

## Available connectors

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for Group posts and for reading a group's pending post queue where the user moderates.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Post to fewer groups per run and spread a campaign across days when an account has been flagged recently, since account standing matters more than finishing the list in one run.

- Start a resumed run with a single post whose live state you verify before continuing.
