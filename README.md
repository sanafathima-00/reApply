# Reapply

Reapply is a local, agent-assisted job-search workspace. It discovers and checks openings, prepares applications for review, drafts outreach, and tracks verified outcomes in Google Sheets. The user submits applications and sends messages.

## Architecture

```mermaid
flowchart TD
    Trigger["Local schedule or manual run"] --> Discovery["Discovery and application preparation"]
    Sources["Configured job sources and employer ATS"] --> Discovery
    Candidate["Local candidate profile and authorized resume"] --> Discovery
    Discovery --> Eligibility{"Active, eligible and nonduplicate?"}
    Eligibility -- "Yes" --> Prep["Prepare application and select resume"]
    Eligibility -- "No or uncertain" --> Report["Daily review and blockers"]
    Prep --> Review["User reviews and submits"]
    Prep --> Outreach["Select relevant contacts and draft outreach"]
    Outreach --> Gmail["Unsent Gmail drafts"]
    Gmail --> Review
    Review --> Followup["Track verified submissions, replies and follow-ups"]
    Discovery <--> Sheet["Google Sheets: V2 Opportunities and V2 Outreach"]
    Outreach <--> Sheet
    Followup <--> Sheet
    Followup --> Report
```

The [nine canonical skills](.agents/skills/) guide the [three workflows](workflows/). The Python helpers cover eligibility policy and deduplication. The optional runtime hook provides an additional safeguard on supported hosts. Google Sheets is the sole operational record.

## Setup and use

1. Install Python 3.10 or newer for the offline tests.
2. Copy [the configuration example](config/reapply.example.json) to `config/reapply.json`. Supply your own Google Sheet reference, authorized resume path and any private source links.
3. Provide your own local `profile.md`, resume and any supporting evidence needed for factual review. See the [operating guide](docs/OPERATING.md) for the expected workspace layout and safeguards.
4. Run the [discovery workflow](workflows/v2-discovery-application.md) manually or schedule it with a local Codex automation. Browser-based steps require an awake device and authenticated Chrome. Word Online and ContactOut need their own access. Gmail and Sheets require authorized connectors or browser sessions.
5. Review the prepared application forms and Gmail drafts. [Tracking](workflows/v2-tracking-responses.md) records only confirmed actions and continues follow-up management.

When a job justifies tailoring, use a separate Word Online copy and verify the exported PDF. Professional prose is grounded in verified candidate facts, screened for privacy, processed with HumanizeAI and checked as exact text in ZeroGPT. A reliable score strictly below 10% is required. Hold any field that cannot be verified.

## Tests and limitations

```powershell
python -B -m unittest discover -s tests
```

The offline suite covers policy, duplicate detection, safeguard decisions and documented contracts. It does not exercise authenticated accounts, scheduler execution, final browser actions or live Sheet writes. A fresh clone uses the sanitized example for configuration-dependent tests. Candidate records, resumes, live configuration and the device schedule stay local.
