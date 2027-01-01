---
name: google-sheets
description: Read and update scoped V2 operational records in Google Sheets with duplicate checks and read-back verification.
---

# Google Sheets operational state

Only V2 Opportunities and V2 Outreach are live. Use only post-reset V2 rows for duplicate checks. Pre-reset applications can be considered again. Never replace the workbook. Local evidence, resume and draft artifacts are not operational ledgers. Never delete operational records without explicit user direction.

Read live sheet headers and relevant rows before each state-dependent action. V2 Opportunities uses stable `opportunity_id` and prefixed job/application fields, plus resume fields; V2 Outreach uses prefixed outreach/contact fields and follow-up fields. The live header mapping is authoritative. Do not guess a column, status, formula, date format, ID or record identity. `JOB-`, `APP-` and `OUT-` IDs must remain stable and unique; reconcile any ambiguous existing ID before writing. Preserve the existing schema and unrelated fields.

Before appending, compare canonical job URL and official ATS application destination, IDs, and relevant company/role details against post-reset V2 records. Preserve distinctions between verified application and site-shows-applied-unconfirmed. If a possible duplicate or record conflict remains, hold for review. Append only after a verified zero-duplicate result.

The stateless `scripts.reapply.dedupe.find_job_duplicates` helper can identify candidate matches after mapping the live Sheet's verified job ID, canonical URL, source links, company, title and status fields to its documented input. Include the application URL as an extra URL where available. The helper is advisory: manually verify relevant IDs and post-reset V2 records, and stop on ambiguity. It does not lock the Sheet or guarantee uniqueness under concurrent writers.

Use an available, verified Sheets integration or authenticated browser session for direct, narrowly scoped row or cell writes; use one writer and preserve all unrelated cells, formulas, formatting and tabs. Re-read the relevant row immediately before an update to check its identity and current values; avoid overwriting intervening changes. Write literal user content as text rather than executable formulas where supported. Read back and compare every changed field and stable ID. If access, write scope, schema, concurrency protection or read-back cannot be verified, block the update and report it; do not fall back to replacing the workbook or a local ledger. If a partial write occurs, stop, preserve evidence and reconcile from the observed Sheet state before retrying.

Record user-confirmed submission and send dates only after the user personally completes the action or edits the Sheet. Never infer SENT or SUBMITTED from a draft, form fill or tool acknowledgment.
