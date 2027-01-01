# Reapply operation

Start with `.agents/skills/reapply/SKILL.md` and `config/reapply.json`. The canonical workflows are:

- `workflows/v2-discovery-application.md`
- `workflows/v2-cold-outreach.md`
- `workflows/v2-tracking-responses.md`

The active operational Sheet tabs are V2 Opportunities and V2 Outreach. Read live headers and records before scoped changes; read changed fields back. Stop on ambiguous duplicates, missing data, possible concurrent edits or unverified writes. Never create a local ledger or replace the workbook.

`profile.md` is the sole candidate authority. Supporting evidence is retained and may clarify context but does not override the profile. Ask about essential contradictions. The configured Desktop PDF is the authorized default; a justified custom resume requires a separate Word Online copy and a verified local PDF. The user submits applications and sends messages. The daily workflow permits only the explicitly authorized no-note LinkedIn invitation.

The focused skills and workflows are procedural; they do not themselves provide an atomic Sheet lock, guarantee factual review, or enforce a final browser stop. The available guard hook is an additional heuristic and its activation depends on the host. A fresh read immediately before writing is not an atomic compare-and-swap; use a single writer and stop if concurrent changes are suspected.

Use only post-reset V2 rows for duplicate checks. Previously applied opportunities may be reconsidered. Do not import earlier tracking data.

Word Online access, resume editing and PDF export require an authenticated session and end-to-end validation. Directory and newsletter links are discovery sources, not proof of an open position. Apply the exact-version contract in `.agents/skills/human-writing/SKILL.md` to existing and new professional prose. Hold unverified text and any result that is unreliable or not strictly below 10%.

## Daily execution

The device-only Codex automation runs daily at 19:00 on the Windows India Standard Time clock (Asia/Kolkata). Keep this Windows device on and awake with Codex available. Browser steps require an accessible signed-in Chrome profile and working browser integration; Word Online and ContactOut require their own authenticated access. Gmail and Sheets connector access must be checked again in the scheduled session. A missed login, access gate or expired permission blocks the dependent action only.

Use the discovery workflow's machine-local lock to prevent overlapping daily runs. It does not lock the production workbook against independent edits. Follow the live Sheet read-back rules. Report unavailable tools and never claim a Cloudy reminder was scheduled without confirmation. The existing external-action hook remains an additional heuristic and may still require a runtime confirmation for LinkedIn invitations.
