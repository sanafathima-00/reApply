# Reapply

Reapply is a local, agent-assisted job-search workspace. It discovers and checks openings, prepares applications for review, drafts outreach, and tracks verified outcomes in Google Sheets. The user submits applications and sends messages.

## Architecture

```mermaid
## Reapply — Daily Operational Workflow

```mermaid
flowchart TD
    A["⏰ Daily Trigger — 7 PM IST"] --> B["🔎 Discover Jobs"]
    B --> C["Analyse Job Description"]
    C --> D{"Eligibility and<br/>duplicate checks passed?"}

    D -->|No| E["Skip and record reason"]
    D -->|Yes| F["Compare JD with resume<br/>and profile.md"]

    F --> G{"Resume fits JD?"}
    G -->|Yes| H["Use existing resume"]
    G -->|No| I["Tailor resume in MS Word Online"]
    I --> J["Verify facts against profile.md"]
    J --> K["Export tailored PDF"]
    K --> L["Sana Resume (CompanyName).pdf"]

    H --> M["Fill application form"]
    L --> M

    M --> N{"Written answers required?"}
    N -->|No| S["Application ready for review"]
    N -->|Yes| O["Draft application content"]
    O --> P["HumanizeAI"]
    P --> Q["ZeroGPT verification"]
    Q --> R{"AI score below 10%?"}
    R -->|No| O
    R -->|Yes| T["Verify facts and enter content"]
    T --> S

    S --> U["👤 Sana reviews application"]
    U --> V["Sana submits application"]

    S --> W["Find relevant LinkedIn contacts"]
    W --> X["Send connection request without note"]

    S --> Y["Select up to five best opportunities"]
    Y --> Z["Identify most relevant recipient"]
    Z --> AA["Find professional email using ContactOut"]
    AA --> AB["Draft personalized cold email"]
    AB --> AC["HumanizeAI"]
    AC --> AD["ZeroGPT verification"]
    AD --> AE{"AI score below 10%?"}
    AE -->|No| AB
    AE -->|Yes| AF["Verify facts and save Gmail draft"]

    AF --> AG["👤 Sana reviews email"]
    AG --> AH["Sana sends email"]
    AH --> AI["Confirm sending"]
    AI --> AJ["☁️ Request Cloudy reminder"]
    AJ --> AK["Wait 3–4 calendar days"]
    AK --> AL{"Response received?"}
    AL -->|Yes| AM["Cancel follow-up"]
    AL -->|No| AN["Remind Sana to follow up"]

    E --> DB[("📊 Google Sheets")]
    S --> DB
    V --> DB
    X --> DB
    AF --> DB
    AH --> DB
    AM --> DB
    AN --> DB

    DB --> REPORT["📋 Daily Consolidated Report"]

    classDef trigger fill:#312e81,stroke:#818cf8,color:#fff
    classDef automated fill:#172554,stroke:#60a5fa,color:#fff
    classDef decision fill:#422006,stroke:#fbbf24,color:#fff
    classDef human fill:#14532d,stroke:#4ade80,color:#fff
    classDef storage fill:#3b0764,stroke:#c084fc,color:#fff
    classDef blocked fill:#450a0a,stroke:#f87171,color:#fff

    class A trigger
    class B,C,F,H,I,J,K,L,M,O,P,Q,T,S,W,X,Y,Z,AA,AB,AC,AD,AF,AI,AJ,AK,AM,AN,REPORT automated
    class D,G,N,R,AE,AL decision
    class U,V,AG,AH human
    class DB storage
    class E blocked
```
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
