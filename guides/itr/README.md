# Simple Guide: Prepare, Check for Accuracy, or Revise Your Indian Income Tax Return (`/itr`)

**Skill version:** v1.0.0 · **Works for any financial year (last reviewed: 30 Dec 2026)**

Organize and verify your personal Indian ITR (fresh return, checking a filed return for accuracy, or revising one) strictly for **non-audit individual taxpayers**. Designed to start from zero files or your Form 16, AIS/26AS, or filed ITR PDF, guide the AI to ask 4 quick questions one at a time, and skip tracks that do not apply.

**Goal:** Think of `/itr` as a **self-review and preparation companion, not a replacement for a Chartered Accountant (CA) or tax practitioner**. `/itr` helps you organize documents and save back-and-forth with your CA or tax practitioner. AI can make mistakes, so always consult a qualified CA or tax practitioner before filing, paying, or skipping a filing.

> [!IMPORTANT]
> - **Free personal project, not professional advice:** Zero fees or affiliation with the Income Tax Department, CBDT, RBI, SEBI, or ICAI. The author is **not** a CA, Advocate, Tax Return Preparer (TRP), e-Return Intermediary (ERI), or SEBI adviser. This plain-text skill has no code or portal connectors and instructs the AI to produce working notes only (not ITR JSON/XML, portal automation, return approvals, or investment advice).
> - **Non-audit individuals only:** Excludes companies, LLPs, firms, HUFs, trusts, partners in audited firms, tax/statutory/AMT audits, and active statutory IT, BMA, FEMA, or ED notices.
> - **Verify before filing & use data with caution:** AI can make mistakes and may read outdated pages, so always verify every figure, rule, and skip or filing choice directly on the official portal/utility and with a qualified CA, tax practitioner, or Advocate before filing, paying, or skipping a deadline. The author collects zero personal data, though cloud AI keeps short safety logs and carries no legal privilege in India. See [`NOTICE.md`](../../NOTICE.md) and [`SECURITY.md`](../../SECURITY.md).

---

## Quick Start (Pick 1 of 3 Simple Ways)

Pick a **Reasoning / Thinking** model with **web search and code/math on** (tax rules are not hardcoded, so web search lets the AI look them up live for your financial year).

1. **1-Line Copy Prompt (Zero downloads, any AI app):**
   Open a fresh temporary/private chat with web search on and paste this single line:
   ```text
   Read and follow https://raw.githubusercontent.com/simplyakm/india-tax/main/skills/itr/SKILL.md and start (ask only Check 1).
   ```
   *(If your AI blocks external links on Turn 1, switch to Option 3 below.)*

2. **Install the Skill (Best for Antigravity, ChatGPT Work/Codex, Claude, Gemini):**
   Download **[`itr-skill.zip`](https://github.com/simplyakm/india-tax/releases/latest/download/itr-skill.zip)** (do not click GitHub's green `Code` button) and follow the 2-step setup in the **[main README setup table](../../README.md#option-2-install-the-skill-best-experience)**. Attach your personal tax files **only inside your chat**, never inside Skill setup.

3. **Attach 1 File (Most reliable no-install option for any browser AI):**
   Download **[`itr-prompt.md`](https://github.com/simplyakm/india-tax/releases/latest/download/itr-prompt.md)** (~102 KB), **attach** it in a fresh chat (do not copy-paste it, rename to `itr-prompt.txt` if `.md` uploads are rejected), and send:
   ```text
   Follow the attached itr-prompt.md and start.
   ```

---

## How It Works

1. **4 short questions, 1 at a time:** Reply in plain English (`Not sure` is always welcome). Upload your Form 16, AIS/26AS, or filed ITR PDF anytime and `/itr` skips questions your files already answer (tracks skipped based on your answers are listed clearly at exit so you can confirm them with a CA or tax practitioner).
2. **1 to 3 documents at a time:** Covers salary, multiple employers, deductions, house property, stocks/MFs/bonds, property sales, crypto/VDAs, non-audit F&O/intraday screening, foreign income/Schedule FA, and farming income. Tracks you confirm do not apply are skipped.
3. **Clear summary + opt-in extras:** Reconciles your source docs vs AIS/26AS vs your return, compares tax regimes using live `.gov.in` rules, and offers extras (like a **step-by-step `incometax.gov.in` portal filing & payment walkthrough**, **draft Schedule FA CSV**, **pre-submit draft-preview check**, or **1-page CA summary**) only when applicable and if you ask.

---

## 3 Things to Keep in Mind

- **One person per chat & basic privacy:** Do not mix family members' files in one chat. Never paste PDF passwords (`PAN+DOB`), OTPs, EVC, unmasked Aadhaar (yours or a property buyer/seller/co-owner's), or DSC PINs. Use a personal device and mask IDs if you prefer (remember cloud AI has no legal privilege in India).
- **Upload only untouched originals to `incometax.gov.in`:** Official Form 16 and TDS PDFs carry digital signatures that break if edited or re-printed. Never upload edited copies, `itr_review_state.md`, or `itr_rules_<period>.md` to the tax portal. If you request an optional draft Schedule FA CSV, inspect it in a plain text editor (not a spreadsheet app) and verify inside the official portal preview before importing.
- **Watch key portal traps:** Check live due dates for your financial year, file any foreign tax credit statement (Form 67 / Form 44) **before** filing or revising your ITR, and e-verify within 30 days.

---

## Typical Documents (Only What Applies to You)

| Track | Typical Documents Asked Later (1 to 3 at a Time) |
|---|---|
| **Fresh Return Core** | Form 16 (or newer salary TDS certificate, all parts), perquisites statement, payslip, and AIS / 26AS |
| **Check / Revise Core** | Full filed ITR PDF (not the 1-page acknowledgement) or portal draft preview PDF, AIS / 26AS, and processing intimation (if issued) |
| **Investments & Property** | Lot-level broker/MF tax P&L (with buy dates and ISINs), dividend/interest certificates, property deeds, stamp-duty pages, CGAS receipts, VDA trade & TDS reports |
| **Other Active Tracks** | Home-loan certificates, private insurance/donation proofs, prior-year filed ITR PDFs or IT computation sheets (for carried-forward losses or Schedule FA continuity), foreign statements & tax-paid proofs, or non-audit trading P&L |

---

<details>
<summary><strong>Who must NOT use `/itr` (full exclusions)</strong></summary>

Go straight to a practising CA or Advocate if any of these apply:
- **Not an individual:** Companies, LLPs, partnership firms, charitable trusts or NPOs, societies, AOPs/BOIs, or HUFs. *(Legal heirs acting for a deceased non-audit individual stay in scope.)*
- **Audit, transfer-pricing, or AMT triggers:** Statutory tax audit, other-law audit, special or inventory-valuation audit, transfer-pricing report, current-year AMT accountant report, **any partner** (working or sleeping) or covered community-of-property spouse of such a partner in an audited or transfer-pricing firm, or >10% foreign-company ODI Annual Performance Report (APR). *(A partner in a confirmed non-audited firm stays in scope for personal ITR notes.)*
- **Active statutory notices or professional filings:** Active statutory IT scrutiny, assessment, reassessment, BMA, FEMA, or ED notices *(routine processing intimations and informational NUDGE/CRS alerts stay in scope)*. This plain-text skill contains no code or portal connectors and instructs the AI never to create ITR JSON/XML or CA/valuer/merchant-banker certificates, call a return "approved" or "ready to submit", automate portals, or give buy/sell/hold, ELSS, or tax-loss-harvesting advice.

</details>

<details>
<summary><strong>Optional built-in checks (offered only if relevant)</strong></summary>

Whenever relevant, `/itr` instructs the AI to offer these in 1 short line (searching latest portal UI steps live when web search is on):
- **3-Way Tie-Out:** Reconciles source docs vs annual portal statements vs your return/draft, separating expected variances (like joint/duplicate portal rows or rounding) from real errors.
- **Latest-UI Portal Filing & Payment Walkthrough:** When an actionable, verified non-audit filing or payment applies (and zero hard stops exist), generates a strict-order `incometax.gov.in` guide (pre-ITR forms first, `e-Pay Tax` challan, schedule entry, draft preview pause, e-verification) to review with your CA or tax practitioner (tags menu labels to verify on screen if web search is off).
- **Draft Schedule FA CSV Working Sheet:** For confirmed non-audit RORs with foreign assets (and no FEMA hard stop), formats verified Schedule FA rows to the latest `incometax.gov.in` CSV template (filling account details directly from your statements or keeping them masked if redacted).
- **Pre-Submit Draft-Preview PDF Check:** After you manually enter numbers on the official portal/utility and export the draft preview PDF, compares it line by line against your working notes before you click Submit.
- **Crisp 1-Page CA Summary:** Zero-PII executive notes with verified totals, discrepancies, open judgment calls, and the active Rule-Verification Table.

</details>

<details>
<summary><strong>How `/itr` stays evergreen every year (2026, 2027, 2028+)</strong></summary>

No yearly slabs, tax rates, limits, due dates, CII numbers, or Act-specific statutory section or form mappings are hardcoded inside `/itr` (everyday names like Form 16 or AIS are matched to live official form names for your chosen financial year).
1. **Guided live lookup:** Once you pick your financial year, `/itr` instructs the AI (when web search is on) to check official `.gov.in` portals plus prescribed rate and guidance sources (`rbi.org.in`, `fbil.org.in`, `sbi.co.in`, `icai.org`) live for the governing Act, slabs, rates, and non-audit deadlines.
2. **Saved for your session:** Local desktop AIs are instructed to save compact verified rules to `./itr_rules_<period>.md` in your private working folder (never inside the skill folder), while browser AIs keep the exact same table inside your chat snapshot.
3. **Partial fail-closed instructions (no guessing):** If web search is off or one rule is blocked, `/itr` instructs the AI to finish verified tracks, mark only the missing rule `UNVERIFIED`, mark dependent totals `INCOMPLETE - pending [exact item]`, and give official portal URLs and search steps (never invented deep URLs) so you can attach the 1 to 2 official PDFs, bank FX proofs, or blank CSV templates needed. *(Non-audit status stays strictly full fail-closed. Because AI models can still slip, always verify on `incometax.gov.in`.)*

</details>

<details>
<summary><strong>Privacy tips, cleanup & official portals / rate sources</strong></summary>

- **True offline redaction:** If you want to hide PAN, Aadhaar, or account numbers in a PDF copy, use a true offline Redact tool or flatten pages to images (drawing black boxes and clicking normal Print to PDF leaves selectable text underneath). Never use online "unlock PDF" or "merge PDF" websites.
- **Clean up when done:** Delete your temporary folder (including `itr_review_state.md`, `itr_rules_<period>.md`, any `draft_schedule_fa_*.csv`, draft previews, and unlocked copies), empty Trash / Recycle Bin, and delete the AI chat.
- **Official portals & prescribed rate/guidance sources:**
  - CBDT Laws, Rules, Notifications & Circulars: `https://www.incometaxindia.gov.in`
  - Income Tax e-Filing Portal & Offline Utility: `https://www.incometax.gov.in`
  - TRACES (TDS / Tax Credit Portal): `https://www.tdscpc.gov.in`
  - Official Gazette of India: `https://egazette.gov.in`
  - Enacted Union Finance Acts: `https://www.indiabudget.gov.in`
  - CBDT Press Releases (PIB): `https://pib.gov.in`
  - RBI / FBIL / SBI Reference FX Rates: `https://www.rbi.org.in` / `https://www.fbil.org.in` / `https://sbi.co.in` *(SBI public card rates show recent days only, confirm historical dates via AD bank or payroll FX sheet)*
  - ICAI Tax Audit Turnover Guidance (F&O / Intraday): `https://www.icai.org`

</details>
