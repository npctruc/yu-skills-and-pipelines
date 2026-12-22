# Official Form Completion

## Read the page before filling anything

- Read the instructions and notices at the top of the form page first, before entering any answer. They carry the rules that change how answers count, such as anonymity, scale direction, required items and what happens on submit.

- Inventory every item the user must complete, such as each course, subject or section in a list, and count them before starting. Report progress against that total so neither side guesses how many remain.

- Split independent items into parallel streams and prepare them all, so the user submits in one pass instead of waiting item by item. Keep one stream only where an item depends on an earlier answer.

## Fill exactly what the user directed

- Apply the answer stance the user gave, such as neutral ratings, consistently across every item. Ask once when an item falls outside that stance instead of improvising a different position per item.

- Leave optional comment and free text fields blank unless the user dictates the words. An invented comment in the user's name is the part of the form most likely to be read by a person, and the user cannot unsend it.

- Distinguish filling from submitting. When the user will submit, prepare every item ready at the submit button and say how many await their click. When the user authorises submitting, submit and then verify.

- Treat a login page as an unverified session mismatch when the user says they are signed in, not as proof they are logged out, and recheck in the user's own browser before asking them to sign in again.

## Verify completion from the list

- Verify each submitted item from the list or status page itself, where its state changes or it disappears, rather than from the submit click. Count done against the starting total and name any item still open.

- Close the form tabs once every item verifies complete, and tell the user the final count. Tabs left open invite a duplicate submission and cost memory on their machine.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- Use `browser.browse` on the exact form address the user gave, carrying the item list, the answer stance and whether to stop at submit or submit. Verify the final state of every item there before reporting completion.

## Alternatives for better results

- Prepare a one line checklist of items with their identifiers before opening the form, so parallel streams share one count and no item is filled twice or missed.
