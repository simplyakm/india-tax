# Simple Guide: Prepare, Check for Accuracy, or Revise Your Indian Income Tax Return (`/itr`)

**Skill version:** v1.0.0 · **Designed for recent and upcoming Indian financial years (last reviewed: 31 Dec 2026)**

Organize and double-check working notes for your personal Indian ITR (fresh return, checking a filed return for accuracy, or revising one) strictly for **non-audit individual taxpayers**. Start with zero files or attach your Form 16, AIS/26AS, or filed ITR PDF anytime. The skill guides the AI to ask 4 quick questions one at a time and skip sections that do not apply.

**Goal:** Think of `/itr` as a **self-review and preparation companion, not a replacement for a Chartered Accountant (CA), tax practitioner, or Advocate**. `/itr` helps you organize documents and save back-and-forth before a professional reviews your filing. AI can make mistakes, so always consult a qualified CA, tax practitioner, or Advocate before filing, paying, or skipping a filing.

> [!IMPORTANT]
> - **Free skill files, not professional advice:** Shared free (INR 0 from the author, your AI app's own plan limits apply) with zero affiliation with the Income Tax Department, CBDT, RBI, SEBI, or ICAI. The author is **not** a CA, Advocate, registered tax preparer (TRP/ERI), or SEBI adviser. This plain-text skill has zero bundled scripts or portal connectors and instructs the AI to produce working notes only (not ITR JSON/XML, portal automation, return approvals, or investment advice).
> - **Non-audit individuals only:** Excludes companies, LLPs, firms, HUFs, trusts, partners in audited firms, tax/statutory/AMT audits, and active statutory IT, Black Money Act, FEMA, or ED notices.
> - **Verify before filing & use data with caution:** AI can make mistakes and may read outdated pages, so always verify every figure, rule, and skip or filing choice directly on the official portal/utility and with a qualified CA, tax practitioner, or Advocate before filing, paying, or skipping a deadline. This repo collects zero personal data, but the AI app you use sees whatever you upload (consumer defaults may keep or train on chats unless you turn off history/training or use a temporary chat, and AI chats carry no legal privilege in India). See [`NOTICE.md`](../../NOTICE.md) and [`SECURITY.md`](../../SECURITY.md).

---

## Quick Start (Pick 1 of 3 Simple Ways)

Pick a **Reasoning / Thinking** model with **web search on** (and code/math execution on if your app has that toggle, so the AI can check official rules live for your financial year).

1. **1-Line Copy Prompt (Zero downloads, for AI apps that can read GitHub links directly):**
   Open a fresh temporary/private chat with web search on and paste this single line:
   ```text
   Read and follow https://raw.githubusercontent.com/simplyakm/india-tax/main/skills/itr/SKILL.md and start (ask only Check 1).
   ```
   *(If your AI blocks external links on Turn 1, switch to Option 3 below.)*

2. **Install the Skill (Full folder setup for Antigravity, ChatGPT Work/Codex, Claude, Gemini):**
   Download **[`itr-skill.zip`](https://github.com/simplyakm/india-tax/releases/latest/download/itr-skill.zip)** (do not click GitHub's green `Code` button) and follow the setup table in the **[main README](../../README.md#option-2-install-the-skill-full-folder-setup)**. Attach your personal tax files **only inside your chat**, never inside Skill setup.

3. **Attach 1 File (Single-file upload, no install, works on compatible browser AIs):**
   Download **[`itr-prompt.md`](https://github.com/simplyakm/india-tax/releases/latest/download/itr-prompt.md)** (~107 KB), **attach** it in a fresh chat (do not copy-paste it, rename to `itr-prompt.txt` if `.md` uploads are rejected), and send:
   ```text
   Follow the attached file and start.
   ```

---

## How It Works

1. **4 short questions, 1 at a time:** Reply in plain English (`Not sure` is always welcome). Upload your Form 16, AIS/26AS, or filed ITR PDF anytime and `/itr` helps the AI skip questions your files already answer (sections skipped based on your answers are listed clearly at exit so you can confirm them with a CA or tax practitioner).
2. **1 to 3 documents at a time:** Covers salary, multiple employers, deductions, house property, stocks/MFs/bonds, property sales, crypto, non-audit F&O/intraday screening, foreign income/Schedule FA, and farming income. Sections you confirm do not apply are skipped.
3. **Clear summary + optional extras:** Instructs the AI to reconcile your source docs vs AIS/26AS vs your return, compare tax regimes using live `.gov.in` rules, and offer extras (like a **step-by-step `incometax.gov.in` portal filing checklist**, **uncertified draft Schedule FA CSV**, **pre-submit draft-preview check**, or **1-page CA summary**) only when applicable and if you ask.
4. **Pause and continue anytime:** If a review gets long or you hit a chat quota, ask the AI to **"save progress"**. In a new chat (or the same local folder), paste that saved progress note and the AI will offer to continue where you left off.

---

## 3 Things to Keep in Mind

- **One person per chat & basic privacy:** Do not mix family members' files in one chat. Never paste PDF passwords (`PAN+DOB`), OTPs, EVC, unmasked Aadhaar (yours or a property buyer/seller/co-owner's), or digital-signature PINs. Use a personal device and mask IDs if you prefer (remember cloud AI chats carry no legal privilege in India).
- **Upload only untouched originals to `incometax.gov.in`:** Official Form 16 and TDS PDFs carry digital signatures that break if edited or re-printed. Keep untouched originals in a separate folder for the tax portal, and never upload edited copies or AI-generated scratch files to `incometax.gov.in`. If you request an optional draft Schedule FA CSV, inspect it in a plain text editor (not a spreadsheet app) and verify every figure inside the official portal preview before importing.
- **Watch key portal rules:** Check live due dates for your financial year, file any required foreign tax credit statement (such as Form 67 or Form 44) **before** filing or revising your ITR, and e-verify within the live portal window (currently 30 days).

---

## Typical Documents (Only What Applies to You)

| Section | Typical Documents Asked Later (1 to 3 at a Time) |
|---|---|
| **Fresh Return Core** | Form 16 (or newer salary TDS certificate, all parts), perquisites statement, payslip, and AIS / 26AS |
| **Check / Revise Core** | Full filed ITR PDF (not the 1-page acknowledgement) or portal draft preview PDF, AIS / 26AS, and processing intimation (if issued) |
| **Investments & Property** | Lot-level broker/MF tax P&L (with buy dates and ISINs), dividend/interest certificates, property deeds, stamp-duty pages, Capital Gains Account (CGAS) receipts, crypto trade & TDS reports |
| **Other Active Sections** | Home-loan certificates, private insurance/donation proofs, prior-year filed ITR PDFs or IT computation sheets (for carried-forward losses or Schedule FA continuity), foreign statements & tax-paid proofs, or non-audit trading P&L |

---

<details>
<summary><strong>Who must NOT use `/itr` (full exclusions)</strong></summary>

Go straight to a practising CA or Advocate if any of these apply:
- **Not an individual:** Companies, LLPs, partnership firms, charitable trusts or NPOs, societies, AOPs/BOIs, or HUFs. *(Legal heirs acting for a deceased non-audit individual stay in scope.)*
- **Audit, transfer-pricing, or AMT triggers:** Statutory tax audit, other-law audit, special or inventory-valuation audit, transfer-pricing report, current-year AMT accountant report, **any partner** (working or sleeping) or covered community-of-property spouse of such a partner in an audited or transfer-pricing firm, or >10% foreign-company ODI Annual Performance Report (APR). *(A partner in a confirmed non-audited firm stays in scope for personal ITR notes.)*
- **Active statutory notices or professional filings:** Active statutory IT scrutiny, assessment, reassessment, Black Money Act, FEMA, or ED notices *(routine processing intimations and informational NUDGE/CRS alerts stay in scope)*. This plain-text skill contains zero bundled scripts or portal connectors and instructs the AI never to create ITR JSON/XML or CA/valuer/merchant-banker certificates, call a return "approved" or "ready to submit", automate portals, or give buy/sell/hold, ELSS, or tax-loss-harvesting advice.

</details>

<details>
<summary><strong>Optional built-in extras (offered only if relevant)</strong></summary>

Whenever relevant, `/itr` instructs the AI to offer these in a short numbered list at the end of your summary:
- **3-Way Tie-Out:** Reconciles source docs vs annual portal statements vs your return/draft, separating expected differences (like joint/duplicate portal rows or rounding) from real errors.
- **Step-by-Step Portal Filing Checklist:** When an actionable, verified non-audit filing or payment applies (and zero hard stops exist), generates a strict-order `incometax.gov.in` guide (pre-ITR forms first, `e-Pay Tax` challan, schedule entry, draft preview pause, e-verification) to review with your CA or tax practitioner. Because post-login portal screens cannot always be read live, confirm exact button labels on screen.
- **Uncertified Draft Schedule FA CSV:** For confirmed non-audit RORs with foreign assets (and no FEMA hard stop or active statutory notice), once you attach the portal's blank CSV template and FX proofs, helps format source-checked Schedule FA rows into an uncertified draft CSV (filling account details from your statements or keeping them masked if redacted).
- **Pre-Submit Draft-Preview PDF Check:** After you manually enter numbers on the official portal/utility and export the draft preview PDF, compares it line by line against your working notes before you click Submit.
- **Crisp 1-Page CA Summary:** Zero-PII executive notes with verified totals, discrepancies, open judgment calls, and the active official rule citations.

</details>

<details>
<summary><strong>How `/itr` checks each year's rules live (no hardcoded yearly slabs or rates)</strong></summary>

No yearly tax slabs, tax rates, CII numbers, or Act-specific statutory section or form numbers are hardcoded inside `/itr` (everyday names like Form 16 or AIS are matched to live official form names for your chosen financial year, and all thresholds are verified live).
1. **Guided live lookup:** Once you pick your financial year, `/itr` instructs the AI (when web search is on) to check official `.gov.in` portals plus prescribed rate and guidance sources (`rbi.org.in`, `fbil.org.in`, `sbi.co.in`, and `icai.org` for F&O/business turnover only) live for the governing Act, slabs, rates, and non-audit deadlines.
2. **Saved for your session:** Local desktop AIs save compact verified rules inside your private working folder (never inside the skill folder), while browser AIs keep them in your saved progress note.
3. **No guessing if a government site blocks access:** Official `.gov.in` websites occasionally block automated web searches. If web search is off or a rule cannot be confirmed live, `/itr` instructs the AI to finish verified sections, mark only the missing rule as needing an official check, mark dependent totals incomplete, and give official portal links and steps so you can attach the 1 to 2 official PDFs, AD bank FX proofs, or blank CSV template needed. *(Non-audit status stays strictly full fail-closed. Because AI models can still slip, always verify on `incometax.gov.in`.)*

</details>

<details>
<summary><strong>Privacy tips, local cleanup & official portals</strong></summary>

- **Password-locked PDFs (like AIS, 26AS, CAS, or bank statements):** Never paste `PAN+DOB` passwords into chat and never use online "unlock PDF" or "merge PDF" websites. Keep the untouched original PDF separate for `incometax.gov.in`. For AI review only, either download the portal/broker CSV/Excel version if available, or open the PDF locally offline with your password and save a separate AI-only working copy (delete it when done).
- **True offline redaction:** If you want to hide PAN, Aadhaar, or account numbers in a PDF copy, use a true offline Redact tool or flatten pages to images (drawing black boxes and clicking normal Print to PDF leaves selectable text underneath).
- **Clean up when done (especially for local desktop AI folders):** Delete your temporary folder (including any saved progress file `itr_review_state.md`, session rule notes `itr_rules_<period>.md`, draft CSVs `draft_schedule_fa_*.csv`, draft previews, and unlocked working copies), empty Trash / Recycle Bin, and delete the AI chat.
- **Official portals & prescribed rate/guidance sources:**
  - CBDT Laws, Rules, Notifications & Circulars: `https://www.incometaxindia.gov.in`
  - Income Tax e-Filing Portal & Offline Utility: `https://www.incometax.gov.in`
  - TRACES (TDS / Tax Credit Portal): `https://www.tdscpc.gov.in`
  - Official Gazette of India: `https://egazette.gov.in`
  - Enacted Union Finance Acts: `https://www.indiabudget.gov.in`
  - CBDT Press Releases (PIB): `https://pib.gov.in`
  - RBI / FBIL / SBI Reference FX Rates: `https://www.rbi.org.in` / `https://www.fbil.org.in` / `https://sbi.co.in` *(SBI public card rates show recent days only, confirm historical dates via AD bank or employer payroll FX sheet)*
  - ICAI Tax Audit Turnover Guidance (F&O / Intraday): `https://www.icai.org`

</details>
