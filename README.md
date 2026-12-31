# India Tax Skills (`simplyakm/india-tax`)

Free, plain-text AI skills for **non-audit Indian individual taxpayers** (salaried or regular personal returns) in **Antigravity**, **ChatGPT**, **Claude**, **Gemini**, or any browser AI.

**Goal:** Think of these skills as a **preparation companion, not a replacement for a Chartered Accountant (CA), tax practitioner, or Advocate**. These skills help you organize records and save back-and-forth before a professional reviews your filing. AI can make mistakes, so always consult a qualified CA, tax practitioner, or Advocate before filing, paying, or skipping any filing or deadline.

## Pick Your Skill

| Skill | What It Helps You Check (Non-Audit Individuals Only) | Guide & Downloads (Latest) |
|---|---|---|
| **`/itr`** *(v1.0.0)* | **Indian ITR (any financial year):** Fresh return, checking a filed return for accuracy, or revising one (salary, deductions, house property, stocks/MFs, property sales, crypto, foreign income + optional draft Schedule FA CSV, pre-submit draft check, latest-UI portal walkthrough) | **[Read Guide](guides/itr/)** · **[`itr-skill.zip`](https://github.com/simplyakm/india-tax/releases/latest/download/itr-skill.zip)** · **[`itr-prompt.md`](https://github.com/simplyakm/india-tax/releases/latest/download/itr-prompt.md)** |
| **`/fastds`** *(v1.0.0)* | **Foreign Assets & FAST-DS 2026 (deadline 31 Dec 2026):** Foreign RSUs/ESOPs, startup India flips, foreign bank/broker accounts, returning NRIs, Schedule FA + optional draft CSV, Form 67/44, Black Money Act, FAST-DS 2026, FEMA, and optional latest-UI portal walkthrough | **[Read Guide](guides/fastds/)** · **[`fastds-skill.zip`](https://github.com/simplyakm/india-tax/releases/latest/download/fastds-skill.zip)** · **[`fastds-prompt.md`](https://github.com/simplyakm/india-tax/releases/latest/download/fastds-prompt.md)** |

> [!IMPORTANT]
> - **Free personal project, not professional advice:** Zero fees or affiliation with the Income Tax Department, CBDT, RBI, SEBI, or ICAI. The author is **not** a CA, Advocate, Tax Return Preparer (TRP), e-Return Intermediary (ERI), or SEBI adviser. These plain-text skills have no code or portal connectors and instruct the AI to produce working notes only (not ITR JSON/XML, FAST-DS Form 1 upload files, portal automation, notice replies, or investment advice).
> - **Non-audit individuals only:** Excludes companies, LLPs, firms, HUFs, trusts, partners in audited firms, tax/statutory audits, and active statutory tax, BMA, FEMA, or ED notices.
> - **Verify before filing & use data with caution:** AI can make mistakes, so always verify every figure, rule, and skip or filing choice directly on official portals and with a qualified CA, tax practitioner, or Advocate before filing, paying, or skipping a deadline. The author collects zero personal data, though cloud AI keeps short safety logs and carries no legal privilege in India. See [`NOTICE.md`](NOTICE.md) and [`SECURITY.md`](SECURITY.md).

---

## 3 Ways to Start (Pick One)

Pick a **Reasoning / Thinking** model with **web search and code on** (not a fast or mini model). Do **not** click GitHub's green `Code` button.

### Option 1: 1-Line Copy Prompt (Zero downloads, any AI app)

Open a fresh temporary/private chat (Reasoning/Thinking model, web search on) and paste one line:

**For `/itr` (Indian ITR working notes):**
```text
Read and follow https://raw.githubusercontent.com/simplyakm/india-tax/main/skills/itr/SKILL.md and start (ask only Check 1).
```

**For `/fastds` (Foreign assets, Schedule FA, Form 67, FAST-DS 2026 & FEMA):**
```text
Read and follow https://raw.githubusercontent.com/simplyakm/india-tax/main/skills/fastds/SKILL.md and start (ask only Check 1).
```

*If your AI blocks external links on Turn 1, switch to **Option 3** below.*

### Option 2: Install the Skill (Best experience)

Download `itr-skill.zip` or `fastds-skill.zip` above. Attach your personal tax files **only inside your chat**, never inside Skill setup.

| Platform | Supported Plans (Dec 2026) | Recommended Model | Setup & Run |
|---|---|---|---|
| **Antigravity Local / CLI** *(Best for 5+ files)* | All plans | **Gemini Neon / Carbon** (paid) or **Helium** (all) | Run `agy plugin install https://github.com/simplyakm/india-tax` -> open a plain empty, non-Git, non-synced folder in **Local Mode ("This Computer")** -> **`/itr`** or **`/fastds`** |
| **Antigravity Remote** *(Web / App / Mobile)* | All personal Google plans *(Work/Team needs admin opt-in)* | **Gemini Neon / Carbon** (paid) or **Helium** (all) | Unzip `<skill>-skill.zip` -> **Plugins -> Skills -> `+`** -> upload `<skill>` folder -> fresh Remote chat (**No Project**) -> **`/itr`** or **`/fastds`** |
| **ChatGPT (Work / Codex)** | Business, Enterprise, Healthcare, Edu, and Codex | **Thinking / Reasoning** | **Plugins -> Skills -> Add -> Upload from your computer** (`<skill>-skill.zip`) -> new chat -> **`/itr`** or **`/fastds`** |
| **Claude Web / Desktop** | All plans + Claude Code | **Sonnet** or **Opus** (thinking on) | Turn on **Code execution and file creation** in **Settings -> Capabilities** -> **Plugins** (`claude.ai/plugins`) -> **Add -> Upload plugin** (`<skill>-skill.zip`) -> new chat -> **`/itr`** or **`/fastds`** |
| **Gemini Web** *(Easiest)* | All personal Google plans + Gemini Enterprise | **Pro / Thinking** (Canvas and Deep Research off) | Unzip `<skill>-skill.zip` -> **Skills** (**Customize -> Skills**) -> **Create -> Upload** `<skill>` folder -> new chat -> **`/itr`** or **`/fastds`** |

### Option 3: Attach 1 File (Most reliable no-install option)

1. Download **[`itr-prompt.md`](https://github.com/simplyakm/india-tax/releases/latest/download/itr-prompt.md)** (~102 KB) or **[`fastds-prompt.md`](https://github.com/simplyakm/india-tax/releases/latest/download/fastds-prompt.md)** (~106 KB).
2. Open a fresh temporary/private chat (Reasoning/Thinking model, web search on), **attach the file** (do not copy-paste it, rename `.md` to `.txt` if rejected), and send:

```text
Follow the attached itr-prompt.md and start.
```
*(Or replace `itr-prompt.md` with `fastds-prompt.md` for `/fastds`.)*

---

<details>
<summary><strong>Who must NOT use these skills (full exclusions)</strong></summary>

Go straight to a practising CA or Advocate if any of these apply:
- **Not an individual:** Companies, LLPs, partnership firms, charitable trusts/NPOs, societies, AOPs/BOIs, or HUFs.
- **Audit or reporting triggers:** Tax audit (Sec 44AB / Sec 63), transfer-pricing report (Sec 92E / Sec 172), AMT accountant report, other statutory/special audit, **any partner** (working or sleeping) or covered community-of-property spouse of such a partner in an audited/TP firm, or >10% foreign-company ODI Annual Performance Report (APR).
- **Active statutory notices or professional filings:** Active statutory IT scrutiny, assessment, reassessment, BMA, FEMA, or ED notices (routine processing intimations and informational NUDGE/CRS alerts stay in scope), ITR JSON/XML or FAST-DS Form 1 upload files, portal automation, notice replies, appeal pleadings, RBI compounding petitions, or buy/sell/hold investment advice.

</details>

<details>
<summary><strong>How rules stay up to date & file integrity (SHA-256)</strong></summary>

- **Zero copied government PDFs or code:** Every downloadable skill package (`*-skill.zip` and `*-prompt.md`) contains only original MIT-licensed plain-text Markdown (zero scripts, zero binaries, zero reproduced government PDFs). Plain-text `SHA256SUMS.txt` and the repository packager (`scripts/build_releases.py`) sit outside the skill packages.
- **Guided live official checks:** Each skill instructs the AI (when web search is on) to check official `.gov.in` portals plus prescribed rate and guidance sources (`rbi.org.in`, `fbil.org.in`, `sbi.co.in`, `icai.org`) live for enacted rules, newer circulars, FX rates, or deadline changes (`/itr` looks up each year's slabs and limits live with zero hardcoded rates, while `/fastds` checks post-30-Dec-2026 updates, historical FX, and 31 Mar 2026 foreign exchange quotes on top of its 30 Dec 2026 baseline). If web search is off or a site blocks access, the skill instructs the AI to flag missing rules as unverified instead of guessing, explain what failed, and provide official portal links and steps (plus direct links where available in `/fastds`) for the 1 to 3 official PDFs, bank FX proofs, exchange quotes, or blank CSV templates needed. Because AI models can still make mistakes or miss instructions, always verify outputs yourself.
- **Checksum verification:** Verify downloads against `SHA256SUMS.txt` on the latest GitHub Release.

</details>

---

**License & Privacy:** Original MIT-licensed work ([`LICENSE`](LICENSE), [`NOTICE.md`](NOTICE.md)). GitHub Issues, Discussions, and Wiki are turned off so nobody accidentally posts PAN, ITR, or bank details in public ([`SECURITY.md`](SECURITY.md)). More non-audit Indian tax skills can be added under `skills/<name>/` and `guides/<name>/` using the same layout.
