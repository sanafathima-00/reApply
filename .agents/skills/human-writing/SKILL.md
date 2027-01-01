---
name: human-writing
description: Mandatory review of generated or substantially revised professional prose for candidate-specific voice, factual accuracy, relevance and clarity; required privacy-screened ZeroGPT diagnostic.
---

# Human-writing

Invoke this skill whenever Reapply creates, edits or reviews substantive professional prose: application answers, summaries, about-me and job-board profiles, work or project descriptions, career aspirations, motivations, lessons, challenges, company-specific answers, cover letters, resume bullets, cold emails, LinkedIn messages, follow-ups and professional replies. Apply it to every substantive paragraph or bullet, including text entered into browser forms or account profiles. Names, dates, URLs, contact details and other simple factual fields do not require stylistic rewriting. This is a required procedure, not a code-enforced guarantee.

## Grounding, privacy and candidate voice

- Read `profile.md` and use `candidate-profile` for candidate claims. The profile is authoritative; supporting evidence may clarify context or corroborate a claim but cannot silently override or add candidate facts. Never create a competing candidate-fact database. Ask the user when a necessary fact is missing or conflicting; block only the dependent claim.
- Never fabricate achievements, metrics, responsibilities, dates, experience, decisions, qualifications, company facts, personal motivations or opinions. Do not infer personal motivation from a company or job description. Ask the user for a genuine reason, lesson, preference or trade-off when essential.
- Trace material claims to the profile. Preserve individual versus team contribution, employment and technical context, metric scope, denominators and dates. Distinguish production, research, projects, prototypes, simulations and mock-tested implementations. A target is not an achieved result. Use verified metrics where meaningful; otherwise describe concrete responsibilities and scope without invented outcomes.
- Respect confidentiality. Never disclose confidential employer information or sensitive candidate information to a third party. Do not name the user's employer or college in newly generated prose, answers or forms without permission; the existing master resume retains names already present.
- When current employment, outside engagements, availability, disclosure or conflicts are relevant, inspect verified terms and any existing assessment. Preserve required approvals and disclosures; ask and block the dependent representation when terms are unknown. Never soften a restriction or propose a false attestation.
- Use genuine user-approved writing samples and expressed preferences when available. Do not invent a personality profile or imitate a sample wholesale. Adapt tone to the reader and genre. If samples are essential, ask the user. Do not create a style-reference file unless genuinely useful and proposed to the user with its purpose beforehand.

## Writing and review process

1. Understand the question, reader, purpose, channel, employer AI-use policies and constraints.
2. Select relevant profile-backed evidence; consult the role or company sources when needed. Distinguish verified source facts from inference.
3. Identify missing facts and unconfirmed opinions. Ask before using them; never invent a personal reason from company information.
4. Draft a direct, candidate-specific answer appropriate to the genre. Select the strongest relevant evidence, explain how it connects to the opportunity and provide a credible reason to continue the conversation without exaggeration or promised hiring outcomes.
5. Review relevance, specificity, persuasive value and scope. Remove details that obscure the main point. Demonstrated capabilities generally communicate more than unsupported claims of personality or competence.
6. Review voice, readability, naturalness and concision. Choose precise familiar words, retaining technical terms when useful. Let sentence structure and length follow meaning; use purposeful paragraph breaks and transitions that express a real connection. Match emotional expression to the candidate's actual feelings and context. Use a narrative only when it clarifies a real event; do not force a story or a fixed formula.
7. Inspect generic openings or conclusions, unsupported enthusiasm, buzzwords, repeated ideas or sentence structures, excessive transitions or hedging, unnecessary adjectives, artificial symmetry, template language, unwarranted self-promotion and polished wording that hides meaning. These are editorial prompts, not proof of AI authorship or a prohibited-word list. Never insert grammatical errors, awkward punctuation, slang, random variation or synonym churn to appear human.
8. Recheck every material candidate and company claim after every substantive rewrite, preserving the profile's context and privacy safeguards. Attempt the privacy-screened diagnostic below and recheck again after any resulting edit.
9. Record the actual detector result, or explicitly report unavailable, rate-limited, too short or otherwise unreliable. If the score is 10% or higher, revise and recheck until it is below 10%, while preserving factual accuracy, privacy and readability. If a truthful acceptable revision or reliable check cannot be obtained, stop and report the blocker. For existing saved prose, present the original, result, proposed revision and revised result. Present the final draft for user review. The user personally sends or submits; never send, submit, publish, schedule, pay, register or make a commitment.

Keep the process lightweight. Save draft artifacts only when the workflow requires them; capture factual-review outcome and unresolved blockers alongside the existing draft or in the normal operational record where appropriate. Do not require a separate review file, comprehensive metadata, local ledger, delegation or additional detector metadata. Do not alter Google Sheets unless the particular workflow and user authorization permit it.

## Genre guidance

- **Application answers and profiles:** answer the question first and use relevant evidence; avoid unsupported self-descriptions.
- **Work, project and resume bullets:** state actual action, scope and a verified result when available; maintain the correct evidence and deployment labels.
- **Lessons or challenges:** explain a documented observation, decision or event; ask if the actual lesson or challenge is missing.
- **Company-specific answers and cover letters:** connect a verified role or company detail to candidate evidence and a genuine, user-confirmed motivation; do not repeat the resume or invent affinity.
- **Outreach, follow-ups and replies:** use the real recipient, company and thread context; give a relevant reason and an appropriate next step. Do not imply a vacancy or relationship that is not verified.

## Required HumanizeAI.pro workflow

1. Write the draft from verified facts and screen it for privacy before disclosure.
2. Paste eligible prose into [HumanizeAI.pro](https://www.humanizeai.pro/) and click **Humanize**.
3. Copy the returned text. Recheck it against verified facts and proofread grammar, punctuation, and capitalization.
4. Paste the exact proofread version into [ZeroGPT](https://www.zerogpt.com/) and click **Detect Text**.
5. Read and record the actual AI-content percentage and any reliability warnings. Apply the exact-version acceptance rules below. Any later edit requires a fresh detector check.

For unchanged saved prose under review, check the original directly in the detector and use the full workflow for any rewrite. The user authorized disclosure of non-confidential professional prose for this workflow. Exclude passwords, contact details, private identifiers, confidential employer or customer information, proprietary technical details and sensitive personal information. Never upload whole documents unnecessarily. Respect employer policies and any later withdrawal of consent. Other third-party humanizers and paraphrasing services remain excluded.

## Evidence and interpretation

- **Scientific findings:** [RAID, ACL 2024](https://aclanthology.org/2024.acl-long.674/) found detector performance varies across models, domains and generation settings. [Liang et al., 2023](https://arxiv.org/abs/2304.02819) observed false-positive disparities on particular non-native-English essay samples; these are not universal error rates. [Linguistic diversity, TACL 2025](https://aclanthology.org/2025.tacl-1.69/) studies lexical, syntactic and semantic diversity; no individual phrase proves authorship.
- **Professional guidance:** [Purdue OWL](https://owl.purdue.edu/owl/subject_specific_writing/professional_technical_writing/effective_workplace_writing/index.html) emphasizes audience, purpose and context; [UC San Diego](https://gradcareers.ucsd.edu/resources/guides/cover-letter.html) recommends role-specific connections and evidence.
- **Editorial recommendations:** Direct answers, purposeful detail, appropriate tone and concision are context-sensitive editing practices, not scientific authorship tests. A field experiment of algorithmic resume assistance reported an 8% hiring increase in its own online-marketplace setting; it does not guarantee a result elsewhere. [Wiles et al., 2023](https://www.nber.org/papers/w30886).
- **Detector interpretation:** A vendor score is a workflow diagnostic. It cannot establish authorship, writing quality or a calibrated probability.
- **Reapply safeguards:** Profile authority, truthful scope, confidentiality, user consent and user-controlled submission are project requirements regardless of style or detector scores.

## Coverage and enforcement boundary

Review all substantive professional free-text created, edited or reviewed, including headlines, achievements, job preferences, existing saved profile fields, application and ATS fields, resume prose and outreach across all channels. Names, dates, contact details, numerical fields, dropdowns, checkboxes and predefined selections are excluded. Attempt ZeroGPT for each eligible piece; never invent a result or label an untested item verified. Redact sensitive content or hold the check; report any missing or failed check and reason. A verified score strictly below 10% is required before adding eligible prose to an application or platform. These are procedural instructions, not a runtime guarantee. Profile updates and uploads require user approval.

## Exact-version acceptance and records

For each eligible item, submit the exact content intended for use. A reliable actual score strictly below 10% qualifies; exactly 10%, higher scores, missing or unreliable results do not. No fixed attempt limit applies. Rewrite meaningfully and check each revision until qualified; if further changes would compromise accuracy, privacy or professional quality, hold and report the blocker. Never use hidden characters or deliberate errors to manipulate detection. Any substantive modification invalidates its previous result. Before entering text into any form, field, document or message, compare it exactly with the qualifying checked version; after saving, read it back and record whether it matches. Existing saved prose under review must also be checked; do not describe it as verified without an actual reliable result.

Maintain a lightweight verification record for each item: platform and destination field; exact content checked and revision attempt number for each attempt; actual score or failure and reliability status for each attempt; final qualifying version and score; verification status; and saved-text readback confirmation where applicable. Store only where authorized and protect sensitive information. If redaction changes the text, the redacted score does not verify the unredacted original; hold the original unless an exact, privacy-permitted check is possible. Preserve approval requirements. This contract is procedural: no browser runtime gate verifies the submitted text, detector response or save.
