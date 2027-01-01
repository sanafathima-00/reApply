# V2: Tracking and response management

Initiate when the user asks to review status, record a confirmed event, process a response or prepare follow-ups. The main assistant uses `reapply`, `google-sheets`, `follow-ups`, `candidate-profile` and `human-writing` as needed; no specialist agent is mandatory.

1. Read the active V2 Sheet headers and relevant records. Track only post-reset V2 records. Resolve ambiguous identities before modifying a row.
2. Verify application submission from user confirmation or reliable submission evidence, and confirm outreach sending with the user or their confirmed Sheet entry. For responses, consult the actual permitted thread or the user's account of the response; do not invent a reply or send date. Update only the relevant scoped fields and read them back. Keep resume type and filename, recipient details, status, dates, next action and notes in supported fields; do not invent column mappings.
3. On a response, cancel any outstanding follow-up and record the result. For a due or overdue follow-up, verify the confirmed initial send date, whether a reply or prior follow-up exists, and whether contact remains appropriate. Default due date is three calendar days after send, or four when appropriate. Unknown status blocks preparation. Prepare at most one follow-up.
4. Ground any substantive response in the profile and actual thread, review it with `human-writing`, and save a verified Gmail draft if appropriate. The user personally sends; do not mark SENT without confirmation. Record the next action and blockers in the Sheet and report what remains unverified.

If the Sheet, thread, scoped write or read-back is unavailable, stop the dependent update. Do not use a parallel local operational ledger or replace the workbook. Investigate partial writes from their observed state before retrying.

For every substantive professional free-text item created, edited or reviewed, including existing saved profile text, invoke `human-writing` and attempt its privacy-screened ZeroGPT check. Report actual results or explicit unavailability; retain user approval for profile changes and uploads. Factual fields and predefined selections are excluded. This is procedural, not browser runtime enforcement.

Follow the authoritative `human-writing` exact-version acceptance and records contract for eligible prose, including existing saved prose reviewed. Require a reliable score strictly below 10%, preserve attempt records, check exact text and read back saved text. Hold on failure; preserve approvals. This is procedural, not browser runtime enforcement.

After a confirmed outreach send, request one reminder from the user's ChatGPT personal agent Cloudy only if a direct authorized integration is available. Share only the company, role, recipient, confirmed send date and due date. Track confirmation in the existing Outreach row. Upon a reply, cancel any pending reminder and verify cancellation. If direct access or confirmation fails, provide a consolidated request for the user to forward to Cloudy and label it unscheduled or cancellation pending. Drafts never generate reminders.
