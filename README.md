# India Tax Skills (`simplyakm/india-tax`)

Free, plain-text AI skills for **non-audit Indian individual taxpayers** (salaried or regular personal returns) in compatible AI apps with web search and file uploads (**Antigravity**, **ChatGPT**, **Claude**, **Gemini**, or similar browser AIs).

**Goal:** Think of these skills as a **preparation companion, not a replacement for a Chartered Accountant (CA), tax practitioner, or Advocate**. These skills help you organize records and save back-and-forth before a professional reviews your filing. AI can make mistakes, so always consult a qualified CA, tax practitioner, or Advocate before filing, paying, or skipping any filing or deadline.

## Pick Your Skill

| Skill | What It Helps You Check (Non-Audit Individuals Only) | Guide & Downloads (Latest) |
|---|---|---|
| **`/itr`** *(v1.0.0)* | **Indian ITR (recent and upcoming financial years):** Fresh return, checking a filed return for accuracy, or revising one (salary, deductions, house property, stocks/MFs, property sales, crypto, foreign income + optional draft Schedule FA CSV once you provide the blank portal template and FX proofs, pre-submit draft check, optional portal filing checklist) | **[Read Guide](guides/itr/)** · **[`itr-skill.zip`](https://github.com/simplyakm/india-tax/releases/latest/download/itr-skill.zip)** · **[`itr-prompt.md`](https://github.com/simplyakm/india-tax/releases/latest/download/itr-prompt.md)** |
| **`/fastds`** *(v1.0.0)* | **Foreign Assets, Schedule FA, FEMA & FAST-DS 2026:** Foreign RSUs/ESOPs, startup India flips, foreign bank/broker accounts, returning NRIs, Schedule FA + optional draft CSV (with blank template and FX proofs), Form 67/44, Black Money Act, FAST-DS 2026 (Form 1 extended to **31 Jan 2027**), FEMA, and optional portal filing checklist | **[Read Guide](guides/fastds/)** · **[`fastds-skill.zip`](https://github.com/simplyakm/india-tax/releases/latest/download/fastds-skill.zip)** · **[`fastds-prompt.md`](https://github.com/simplyakm/india-tax/releases/latest/download/fastds-prompt.md)** |

**Not sure which one to pick?**
- **Filing or checking your full yearly Indian ITR** (salary, mutual funds, Indian stocks, property, or routine current-year RSUs already reported properly): start with **`/itr`**.
- **Foreign-asset deep dive** (missed past-year foreign shares/accounts, startup India flip, returning NRI, FEMA check, or FAST-DS 2026, does not prepare your full domestic salary/MF ITR): start with **`/fastds`**.
- **Need both?** Run **`/fastds`** first to sort out your foreign-asset history, then run **`/itr`** for your full yearly return.

> [!IMPORTANT]
> - **Free skill files, not professional advice:** Shared free (INR 0 from the author, your AI app's own plan limits apply) with zero affiliation with the Income Tax Department, CBDT, RBI, SEBI, or ICAI. The author is **not** a CA, Advocate, registered tax preparer (TRP/ERI), or SEBI adviser. These plain-text files contain zero bundled scripts or portal connectors and instruct the AI to produce working notes only (not ITR JSON/XML, FAST-DS Form 1 upload files, portal automation, notice replies, or investment advice).
> - **Non-audit individuals only:** Excludes companies, LLPs, firms, HUFs, trusts, partners in audited firms, and tax/statutory audits. Active statutory IT, Black Money Act, FEMA, or ED notices are out of scope for DIY filings or replies (in `/fastds`, a notice can only be used to organize a factual timeline for your Advocate or CA).
> - **Verify before filing & use data with caution:** AI can make mistakes, so always verify every figure, rule, and skip or filing choice directly on official portals and with a qualified CA, tax practitioner, or Advocate before filing, paying, or skipping a deadline. This repo collects zero personal data, but the AI app you choose sees whatever you upload (consumer defaults may keep or train on chats unless you turn off history/training or use a temporary chat, and AI chats carry no legal privilege in India). See [`NOTICE.md`](NOTICE.md) and [`SECURITY.md`](SECURITY.md).

---

## 3 Ways to Start (Pick One)

Pick a **Reasoning / Thinking** model with **web search on** (and code/math execution on if your app has that toggle).

### Option 1: 1-Line Copy Prompt (Zero downloads, for AI apps that can read GitHub links directly)

Open a fresh temporary/private chat (Reasoning/Thinking model, web search on) and paste one line:

**For `/itr` (Indian ITR working notes):**
```text
Read and follow https://raw.githubusercontent.com/simplyakm/india-tax/main/skills/itr/SKILL.md and start (ask only Check 1).
```

**For `/fastds` (Foreign assets, Schedule FA, Form 67, FAST-DS 2026 & FEMA):**
```text
Read and follow https://raw.githubusercontent.com/simplyakm/india-tax/main/skills/fastds/SKILL.md and start.
```

*If your AI blocks external links on Turn 1, switch to **Option 3** below.*

### Option 2: Install the Skill (Full folder setup)

Download `itr-skill.zip` or `fastds-skill.zip` above (do **not** click GitHub's green `Code` button). Attach your personal tax files **only inside your chat**, never inside Skill setup, and turn off chat history/training (or use a temporary chat) if you prefer.

| Platform | Supported Plans (Dec 2026) | Recommended Model | Setup & Run |
|---|---|---|---|
| **Gemini Web** | All personal Google plans + Gemini Enterprise | **Pro / Thinking** (Canvas and Deep Research off) | Unzip `<skill>-skill.zip` -> **More -> Customize -> Skills** -> **Create -> Upload** `<skill>` folder -> new chat -> type `/itr`, `@itr`, or `"Use my itr skill"` (same for `fastds`) |
| **Claude Web / Desktop** | Plans with Skills enabled *(if unavailable on Free, use Option 3)* | **Sonnet** or **Opus** (thinking on) | Turn on **Create and edit files** (or **Code execution and file creation**) in **Settings -> Capabilities** -> upload `<skill>-skill.zip` under **Skills / Plugins** -> new chat -> type `"Use my itr skill"` or `/itr` |
| **ChatGPT** | Personal **Free / Plus / Pro**: use **Option 3** below.<br>Skills upload: Business, Enterprise, Healthcare, Edu, Codex *(use a personal account if you prefer, as work/school workspaces may allow admin access)* | **Thinking / Reasoning** | For Work/Codex Skills: **Plugins -> Skills -> Add -> Upload from your computer** (`<skill>-skill.zip`) -> new chat -> `/itr` or `/fastds` |
| **Antigravity App** *(Great for 5+ files)* | All personal Google plans *(Work/Team needs admin opt-in)* | **Gemini Neon / Carbon** (paid) or **Helium** (all) | Unzip `<skill>-skill.zip` -> **Plugins -> Skills -> `+`** -> upload `<skill>` folder -> fresh chat in a plain empty folder (not synced to cloud drive) -> `/itr` or `/fastds` |

<details>
<summary><strong>Developer / CLI quick install (Antigravity CLI & Claude Code)</strong></summary>

- **Antigravity CLI:** Run `agy plugin install https://github.com/simplyakm/india-tax`, open a plain empty non-Git, non-cloud-synced folder in **Local Mode ("This Computer")**, and run `/itr` or `/fastds`.
- **Claude Code:** Unzip `<skill>-skill.zip` into `~/.claude/skills/<skill>/` and invoke `/itr` or `/fastds` in a clean local working folder.

</details>

### Option 3: Attach 1 File (Single-file upload, no install)

1. Download **[`itr-prompt.md`](https://github.com/simplyakm/india-tax/releases/latest/download/itr-prompt.md)** (~107 KB) or **[`fastds-prompt.md`](https://github.com/simplyakm/india-tax/releases/latest/download/fastds-prompt.md)** (~114 KB) (do **not** click GitHub's green `Code` button).
2. Open a fresh temporary/private chat (Reasoning/Thinking model, web search on), **attach the file** (do not copy-paste it, rename `.md` to `.txt` if rejected), and send:

```text
Follow the attached file and start.
```

*Note: Free AI tiers may hit message limits on long multi-year reviews. You can ask the AI to **"save progress"** anytime and paste that summary into a new chat to continue where you left off.*

---

<details>
<summary><strong>Who must NOT use these skills (full exclusions)</strong></summary>

Go straight to a practising CA or Advocate if any of these apply:
- **Not an individual:** Companies, LLPs, partnership firms, charitable trusts/NPOs, societies, AOPs/BOIs, or HUFs.
- **Audit or reporting triggers:** Tax audit (Sec 44AB / Sec 63), transfer-pricing report (Sec 92E / Sec 172), AMT accountant report, other statutory/special audit, **any partner** (working or sleeping) or covered community-of-property spouse of such a partner in an audited/TP firm, or >10% foreign-company ODI Annual Performance Report (APR).
- **Active statutory notices or professional filings:** Active statutory IT scrutiny, assessment, reassessment, Black Money Act, FEMA, or ED notices block DIY returns, Form 1, CSVs, walkthroughs, and legal replies (routine processing intimations and informational NUDGE/CRS alerts stay in scope, and `/fastds` can only organize a factual timeline for your Advocate/CA). Never use these skills for ITR JSON/XML or FAST-DS Form 1 upload files, portal automation, notice replies, appeal pleadings, RBI compounding petitions, or buy/sell/hold investment advice.

</details>

<details>
<summary><strong>How rules stay up to date & file integrity (SHA-256)</strong></summary>

- **Zero bundled scripts or copied government PDFs:** Every downloadable skill package (`*-skill.zip` and `*-prompt.md`) contains only original MIT-licensed plain-text Markdown (zero bundled scripts, zero binaries, zero reproduced government PDFs). Your AI app's built-in calculator/code sandbox runs basic arithmetic if you enable it, never any code from this repo.
- **Guided live official checks:** Each skill instructs the AI (when web search is on) to verify rules live on official `.gov.in` portals plus prescribed rate and guidance sources (`rbi.org.in`, `fbil.org.in`, `sbi.co.in`, and `icai.org` for F&O/business turnover only). `/itr` looks up each year's slabs, limits, and due dates live, while `/fastds` checks post-31-Dec-2026 updates, historical FX, and 31 Mar 2026 exchange quotes on top of its 31 Dec 2026 baseline (including CBDT Notification No. 169/2026 extending FAST-DS Form 1 to 31 Jan 2027). Government portals occasionally block automated web fetches, in which case the AI flags missing rules as unverified instead of guessing and guides you to the exact official PDFs, AD bank FX proofs, or blank CSV template needed.
- **Checksum verification:** Verify downloads against `SHA256SUMS.txt` on the latest GitHub Release.

</details>

---

**License, Privacy & Feedback:** Original MIT-licensed work ([`LICENSE`](LICENSE), [`NOTICE.md`](NOTICE.md)). GitHub Issues, Discussions, and Wiki are turned off so nobody accidentally posts PAN, ITR, or bank details in public ([`SECURITY.md`](SECURITY.md)). Spotted a tax-rule update or typo? Pull Requests containing **zero personal data** are welcome.
