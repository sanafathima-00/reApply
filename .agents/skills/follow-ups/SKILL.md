---
name: follow-ups
description: Prepare at most one timely follow-up after a confirmed initial outreach and cancel it when a response arrives.
---

# Follow-ups

Use the active V2 Sheet and, when accessible, the actual Gmail thread. A draft or an inferred date is not a confirmed send. Use the user-confirmed initial send date, or the user's own Sheet update, as the anchor. Schedule one follow-up three calendar days later by default, or four calendar days when appropriate to the recipient or context; record the reason for four days. Calendar dates are not business days. If the date or sent status is uncertain, ask the user and do not set a fabricated due date.

The stateless `scripts.reapply.simple_policy.plan_followup` helper calculates due dates and cancellation from verified inputs. It does not read the Sheet or Gmail and cannot establish that a reply was received or a send occurred.

Before preparing a due or overdue follow-up, check the latest thread and Sheet for a response, prior follow-up, bounce or request not to contact. Cancel the follow-up when a response arrives or further contact is inappropriate; update and read back the V2 status. If thread or response status cannot be checked, hold and report it. Never create a second follow-up for the initial outreach.

When still appropriate, use `candidate-profile`, verified thread context and `human-writing` to prepare one useful, concise reply that preserves facts and privacy. For email, save and verify an unsent Gmail draft; for LinkedIn or an appropriate consented WhatsApp thread, prepare reviewable text for the user. The user personally sends it. Do not mark it sent without explicit user confirmation or the user's Sheet edit. The five-company daily limit applies to initial company selections, including company-first outreach; it does not authorize additional initial recipients through a follow-up.

For every substantive professional free-text item created, edited or reviewed, including existing saved profile text, invoke `human-writing` and attempt its privacy-screened ZeroGPT check. Report actual results or explicit unavailability; retain user approval for profile changes and uploads. Factual fields and predefined selections are excluded. This is procedural, not browser runtime enforcement.

Follow the authoritative `human-writing` exact-version acceptance and records contract: a reliable score strictly below 10% is required before use; unchanged checked text, attempt records, readback, privacy and approvals are mandatory. Hold if verification fails. This is procedural, not browser runtime enforcement.
