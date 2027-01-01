---
name: reapply
description: Coordinate discovery, preparation, outreach and tracking using the candidate profile and active Google Sheets records.
---

# Reapply

Use for Reapply requests. Read `profile.md`, `config/reapply.json`, the relevant workflow and each named skill before acting. The profile is the sole authority for candidate facts; the Sheet is the live operational record. Supporting project evidence remains available for context, but do not silently resolve conflicts. Ask the user for essential missing or contradictory facts.

## Workflows

1. Discovery and application preparation: `workflows/v2-discovery-application.md`.
2. Cold outreach: `workflows/v2-cold-outreach.md`.
3. Tracking and responses: `workflows/v2-tracking-responses.md`.

The main assistant performs these directly using the focused skills. No specialist agent is mandatory. `job-discovery`, `candidate-profile`, `job-application`, `resume-tailoring`, `human-writing`, `cold-outreach`, `follow-ups` and `google-sheets` specify safeguards.

Before a state-dependent action, read the current active V2 Sheet and verify identity, status and duplicate risk. Use only post-reset V2 records for duplicate checks. If access, authorization, eligibility, or a required mapping is uncertain, block the dependent step and explain why. Local draft and evidence files are artifacts, not an alternative operational ledger.

Apply configured exclusions and geographic rules; rank eligible opportunities High, Medium or Low using explainable evidence. Unknown eligibility is not a pass. There is no daily application quota or limit. Daily cold outreach is limited to five distinct companies and one recipient per company; company-first outreach without a vacancy counts toward that limit.

The user personally submits applications and sends messages. Never click final submit or send, publish, register, pay, or make a commitment. Leave prepared forms or Gmail drafts for the user. Record submitted or sent status only after explicit user confirmation or the user's Sheet edit, or reliable verified submission evidence for an application. Invoke `human-writing` whenever generating or substantially revising substantive professional prose, including profile text and resume bullets, and recheck facts; simple factual fields need no stylistic rewrite. Attempt privacy-screened ZeroGPT checks for eligible prose, including existing saved profile content under review; report failed or unavailable checks. Never claim an unavailable integration or unverified operation succeeded.

For every substantive professional free-text item created, edited or reviewed, including existing saved profile text, invoke `human-writing` and attempt its privacy-screened ZeroGPT check. Report actual results or explicit unavailability; retain user approval for profile changes and uploads. Factual fields and predefined selections are excluded. This is procedural, not browser runtime enforcement.

Before adding eligible professional prose to an application or platform, require an actual privacy-screened ZeroGPT score strictly below 10%. Revise and recheck higher-scoring text while preserving factual accuracy, privacy and quality; if a reliable qualifying result cannot be obtained, hold the content and report the blocker. This is a procedural requirement, not runtime enforcement.

Follow the authoritative `human-writing` exact-version acceptance and records contract: a reliable score strictly below 10% is required before use; unchanged checked text, attempt records, readback, privacy and approvals are mandatory. Hold if verification fails. This is procedural, not browser runtime enforcement.

For scheduled daily operations follow the discovery workflow's run lock, integration preflight and review report. The sole outbound exception is the authorized no-note LinkedIn invitation in that workflow. Existing browser approval gates still apply.
