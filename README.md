# Reapply

Reapply is a local, agent-assisted job-search workspace. It discovers and checks openings, prepares applications for review, drafts outreach, and tracks verified outcomes in Google Sheets. The user submits applications and sends messages.

## Reapply — Daily Operational Workflow

```mermaid
flowchart LR
    subgraph S1["01 · Discovery"]
        direction TB
        A["7 PM IST"] --> B["Discover jobs"]
        B --> C["Analyse JD"]
        C --> D{"Eligible and unique?"}
        D -->|No| E["Skip and log"]
    end

    subgraph S2["02 · Resume"]
        direction TB
        F["Compare JD and resume"] --> G{"Resume fits?"}
        G -->|Yes| H["Use existing PDF"]
        G -->|No| I["Tailor in Word Online"]
        I --> J["Validate with profile.md"]
        J --> K["Export company-specific PDF"]
    end

    subgraph S3["03 · Application"]
        direction TB
        L["Fill application form"] --> M["Draft required answers"]
        M --> N["HumanizeAI"]
        N --> O{"ZeroGPT < 10%?"}
        O -->|No| M
        O -->|Yes| P["Verify and enter answers"]
        P --> Q["Application ready"]
        Q --> R["Review and submit"]
    end

    subgraph S4["04 · Networking"]
        direction TB
        S["Find LinkedIn contacts"]
        S --> T["Connect without note"]
        T --> U["Select top 5 opportunities"]
        U --> V["Identify best recipient"]
        V --> W["ContactOut email discovery"]
    end

    subgraph S5["05 · Cold Outreach"]
        direction TB
        X["Draft personalized email"]
        X --> Y["HumanizeAI"]
        Y --> Z{"ZeroGPT < 10%?"}
        Z -->|No| X
        Z -->|Yes| AA["Verify and save Gmail draft"]
        AA --> AB["Review and send"]
    end

    subgraph S6["06 · Follow-ups"]
        direction TB
        AC["Notify ChatGPT Dot"]
        AC --> AD["Wait 3–4 days"]
        AD --> AE{"Response received?"}
        AE -->|Yes| AF["Cancel follow-up"]
        AE -->|No| AG["Remind"]
    end

    D -->|Yes| F
    H --> L
    K --> L
    Q --> S
    W --> X
    AB --> AC

    DB[("Google Sheets · Operational Source of Truth")]
    REPORT["Daily Review Report"]

    S1 -.-> DB
    S2 -.-> DB
    S3 -.-> DB
    S4 -.-> DB
    S5 -.-> DB
    S6 -.-> DB
    DB --> REPORT

    classDef automated fill:#172554,stroke:#60a5fa,color:#fff
    classDef decision fill:#422006,stroke:#fbbf24,color:#fff
    classDef human fill:#14532d,stroke:#4ade80,color:#fff
    classDef storage fill:#3b0764,stroke:#c084fc,color:#fff
    classDef blocked fill:#450a0a,stroke:#f87171,color:#fff

    class A,B,C,F,H,I,J,K,L,M,N,P,Q,S,T,U,V,W,X,Y,AA,AC,AD,AF,AG,REPORT automated
    class D,G,O,Z,AE decision
    class R,AB human
    class DB storage
    class E blocked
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
