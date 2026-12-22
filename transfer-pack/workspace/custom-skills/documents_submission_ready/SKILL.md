# Documents Submission Ready

## Correction to Documents

- Apply this correction alongside [Documents](/opt/muse/skills/documents/SKILL.md) whenever the file will be submitted to an organiser, school, employer or authority. Apply it with full force when the user says they will submit without checking, since then your check is the only check.

- Start from the user's original file or the official template and edit it in place where possible. Rebuilding a document from extracted text silently drops the cover page, table of contents, headers, footers and signature block.

- Diff the finished file against the original before delivery, comparing page count, section order, cover, contents page, tables, images and signature area. Explain every structural difference that was not requested, and restore anything lost.

- Read the submission rules before editing, covering format, font, size, margins, page limit, table of contents, file naming, deadline and any required declaration. When the rules cannot be found, say the format is unverified instead of calling the file ready to submit.

- Sync every number, version, link and date in the document with the current state of the work it describes, then re-read the whole final file as rendered pages. Search the text for placeholders, TODO markers, stale figures and drafting notes, since a clean looking first page hides all of them.

- Remove assistant meta phrasing that talks about the drafting process or addresses the user inside the document. Keep any disclosure the rules require, such as which parts used AI assistance, stated plainly and explicitly, since hiding required disclosure and leaking drafting talk are opposite errors.

- Check inserted signature and stamp images visually on the rendered page, with the background removed and the name and date beside them. A signature pasted as a white rectangle over a coloured page is a defect the user will spot at submission.

- Deliver the actual file as an attachment in the chat in the format the user asked for, and name that file as the one to submit. A cloud document link alone leaves the user hunting for the submittable copy.

- Give a plain readiness verdict with the delivery, naming what you verified and the steps only the user can still do, such as signing, filling a separate form or pressing submit. Do not call a file ready while a required declaration, signature or format rule is still open.

## Available connectors

- [Google Docs](/opt/hatch/connectors/google_docs/CONNECTOR.md) for reading the user's original document when that is where it lives.

- [Google Drive](/opt/hatch/connectors/google_drive/CONNECTOR.md) for finding the original file and the official template.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Keep a short submission checklist beside the file naming each rule and where the document satisfies it, so a late rule change touches one list instead of a fresh read of everything.
