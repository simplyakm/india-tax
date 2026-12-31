# Simple Guide: Foreign Assets, Schedule FA, Form 67 and FAST-DS 2026 (`/fastds`)

**Skill version:** v1.0.0 · **Last updated:** 31 December 2026

Check your foreign shares (RSUs, ESPPs, startup ESOPs and India flips), foreign bank/broker accounts, Schedule FA, Form 67/44, Black Money Act exposure, **FAST-DS 2026**, and **FEMA** rules in plain English. Strictly for **non-audit individual taxpayers** *(focuses on foreign assets, foreign income, and FEMA only, not full domestic salary or mutual-fund ITR preparation)*.

**Goal:** Think of `/fastds` as a **preparation companion, not a replacement for a Chartered Accountant (CA) or Tax/FEMA Advocate**. `/fastds` helps you organize years of foreign statements and hand cleaner working notes to your CA or Advocate. AI can make mistakes, so always consult a qualified CA or Advocate before filing, paying, or skipping a deadline.

> [!IMPORTANT]
> **Key Deadlines (IST):**
> - **31 Jan 2027 (11:59 PM):** Extended hard deadline for **FAST-DS 2026 Form 1** (extended from 31 Dec 2026 via CBDT Notification No. 169/2026, G.S.R. 1123(E), dated 30 Dec 2026). Valuation date remains **31 Mar 2026**, and you do **not** pay on filing day (payment runs after Form 2 arrives).
> - **31 Dec 2026 (11:59 PM):** Deadline for **AY 2026-27 belated ITR** or **free revised ITR** (no extension announced as of 31 Dec 2026). From **1 Jan to 31 Mar 2027**, paid AY 2026-27 ITR revisions and Form 67 stay open **only if you already filed an AY 2026-27 ITR by 31 Dec 2026**.

> [!CAUTION]
> - **Free skill files, not professional advice:** Shared free (INR 0 from the author, your AI app's own plan limits apply) with zero affiliation with any company, AI provider, Income Tax Department, CBDT, RBI, SEBI, or ICAI. The author is **not** a CA, Advocate, registered tax preparer (TRP/ERI), or SEBI adviser. This plain-text skill has zero bundled scripts or portal connectors and instructs the AI to produce working notes only (not ITR JSON/XML, FAST-DS Form 1 upload files, portal automation, notice replies, RBI compounding petitions, or investment advice).
> - **Irreversible filings & zero FEMA immunity:** Under FAST-DS 2026, **Form 1 cannot be changed once Form 2 is issued**, **Challan ITNS 289 payments (including wrong Minor Heads) are non-refundable**, errors can void your declaration, and FAST-DS gives **zero immunity under FEMA, PMLA, or FCRA** (disclosures can be shared with RBI and ED).
> - **Non-audit individuals only:** Excludes companies, LLPs, firms, HUFs, trusts, partners in audited firms, tax/statutory audits, and >10% foreign-company ODI APR cases. Active statutory IT, Black Money Act, FEMA, or ED notices block DIY Form 1, CSVs, portal walkthroughs, and legal replies (you can only organize a factual timeline for your Advocate or CA).
> - **Verify before filing & use data with caution:** AI can make mistakes, so always verify every figure, legal point, and skip or filing choice with a qualified CA or Advocate before filing, paying, or skipping a deadline. This repo collects zero personal data, but the AI app you use sees whatever you upload (consumer defaults may keep or train on chats unless you turn off history/training or use a temporary chat, and AI chats carry no legal privilege in India). See [`NOTICE.md`](../../NOTICE.md) and [`SECURITY.md`](../../SECURITY.md).

---

## Quick Start (Pick 1 of 3 Simple Ways)

Pick a **Reasoning / Thinking** model with **web search on** (and code/math execution on if your app has that toggle).

1. **1-Line Copy Prompt (Zero downloads, for AI apps that can read GitHub links directly):**
   Open a fresh temporary/private chat with web search on and paste this single line:
   ```text
   Read and follow https://raw.githubusercontent.com/simplyakm/india-tax/main/skills/fastds/SKILL.md and start.
   ```
   *(If your AI blocks external links on Turn 1, switch to Option 3 below.)*

2. **Install the Skill (Full folder setup for Antigravity, ChatGPT Work/Codex, Claude, Gemini):**
   Download **[`fastds-skill.zip`](https://github.com/simplyakm/india-tax/releases/latest/download/fastds-skill.zip)** (do not click GitHub's green `Code` button) and follow the setup table in the **[main README](../../README.md#option-2-install-the-skill-full-folder-setup)**. Attach your personal tax files **only inside your chat**, never inside Skill setup.

3. **Attach 1 File (Single-file upload, no install, works on compatible browser AIs):**
   Download **[`fastds-prompt.md`](https://github.com/simplyakm/india-tax/releases/latest/download/fastds-prompt.md)** (~114 KB), **attach** it in a fresh chat (do not copy-paste it, rename to `fastds-prompt.txt` if `.md` uploads are rejected), and send:
   ```text
   Follow the attached file and start.
   ```

---

## How It Works

1. **Starts with zero files:** Guides the AI to ask **7 short plain-English questions one at a time** (`Not sure` is always welcome) and skip anything your uploaded ITRs or statements already answer.
2. **1 to 3 documents at a time:** Guides the AI to check past ITRs, foreign statements, FX rates, and valuations across all years, and to search `.gov.in`, `rbi.org.in`, `fbil.org.in`, and `sbi.co.in` live (when web search is on) for post-31 Dec 2026 updates and FX rates on top of its 31 Dec 2026 baseline. Sections that do not apply to you are skipped.
3. **Clear side-by-side options + optional extras:** Instructs the AI to compare your lawful options with INR costs and tradeoffs (you decide), plus offer an optional **1-page CA summary**, **uncertified draft Schedule FA CSV** (once you attach the blank template and FX proofs), and **step-by-step `incometax.gov.in` portal filing checklist** for the option you pick (when eligible).
4. **Pause and continue anytime:** If a multi-year review gets long or hits a chat quota, ask the AI to **"save progress"**. In a new chat (or the same local folder), paste that saved progress note and the AI will offer to continue where you left off.

---

> [!WARNING]
> **Red-Flag Stop: Check FEMA Before Filing FAST-DS Form 1**
>
> FAST-DS gives **zero immunity** under **FEMA, PMLA, or FCRA**, and tax disclosures can be shared with **RBI and ED** (CBDT FAQ Q75). **Stop and speak with a FEMA and Tax Litigation Advocate before filing Form 1** if any of these apply:
> - Foreign assets **over ₹1 crore** held in breach of FEMA (including overdue un-repatriated RSU/LRS cash past 180 days over ₹1 crore, non-compoundable seizure and criminal risk)
> - **Offshore crypto, USDT, P2P, crypto derivatives, or tokenised stocks** (especially if funded or traded from India while resident, and even pre-return offshore spot crypto needs Advocate review before filing Form 1)
> - **Foreign-currency loans or non-relative loans** to non-residents
> - **LRS margin trading, US options/futures, or leveraged derivatives**
> - **Foreign life insurance** bought while resident in India **over ₹1 crore**, or un-repatriated claim proceeds **over ₹1 crore** (policies or delayed 7-day claim proceeds under ₹1 crore still violate FEMA and usually need RBI compounding, so check with a specialist first)
> - **Non-relative foreign-citizen gifts of shares** (FCRA), or large **EOR / contractor unlisted foreign startup equity** (generally outside automatic FEMA ESOP rules without prior RBI approval, so check with a FEMA specialist even under ₹1 crore)

---

## 3 Things to Keep in Mind

- **One person per chat (joint accounts & Day-1 NRI rule):** Never mix a spouse's or family member's files in one chat. Every **Ordinarily Resident (ROR)** joint foreign account holder has an independent ITR-2 and Schedule FA duty (even with ₹0 income or ₹0 own money), and if omitted in past ROR years, CBDT's FAQ expects a separate voluntary FAST-DS Form 1 for immunity (ask your CA about legal defenses). If you return to India permanently, **FEMA residency flips on Day 1**: NRE savings accounts must be redesignated immediately (or moved to RFC), existing NRE FDs may ordinarily run to maturity upon intimating your AD bank (with no NRE renewal), **but NRE interest becomes taxable in India from Day 1** (unlike FCNR(B)/RFC during RNOR). Leaving India permanently requires redesignating resident Indian bank accounts to NRO.
- **Basic privacy & untouched originals:** Never paste PDF passwords (`PAN+DOB`), OTPs, unmasked Aadhaar, or digital-signature PINs. Always upload untouched original PDFs (or a plain OS ZIP with short alphanumeric filenames, Form 67 limit 5 MB) to `incometax.gov.in`, never edited copies or AI-generated scratch files. Inspect any optional draft Schedule FA CSV in a plain text editor (not a spreadsheet app) and verify every figure inside the portal preview before importing.
- **₹20 lakh penalty relief catch (pre- and post-Oct 2024):** From **1 Oct 2024**, aggregate movable foreign assets up to **₹20 lakh** have relief from the ₹10 lakh Black Money Act penalty (never foreign property, never untaxed foreign income, and never reporting itself). Before 1 Oct 2024, that relief covered **only foreign bank accounts up to ₹5 lakh**, and even post-Oct-2024 relief has strict conditions where any untaxed dividend or interest breaks protection, so always verify with a qualified CA or Advocate before skipping FAST-DS *(see full deadline and penalty nuances below)*.

---

<details>
<summary><strong>Full deadlines, Form 2 / ITNS 289 payment window, ₹20L nuances & TY 2026-27 rules</strong></summary>

| Deadline (IST) | What Applies | Key Traps to Know |
|---|---|---|
| **31 Jan 2027 (11:59 PM)** | **FAST-DS 2026 Form 1** *(extended from 31 Dec 2026 via CBDT Notification No. 169/2026, G.S.R. 1123(E), dated 30 Dec 2026)* | Valuation date stays **31 Mar 2026**. You do **not** pay on filing day. File **one combined Form 1** for past-year omissions (AY 2025-26 and earlier only, never pad Form 1 with FY 2025-26 newly acquired lots or income per Q68). Once Form 2 arrives (within **1 month** from the end of the Form 1 month), you cannot revise Form 1. You then get **2 months interest-free** from the end of the Form 2 receipt month (plus up to **2 extra months** at 1% simple interest **per month or part of a month**) to pay via **Challan ITNS 289** (part payments allowed if paid in full and intimated in **Form 3** within the window, Form 4 order follows within 1 month from the end of the Form 3 month). Check your challan head carefully (Non-Corporate: Major `0021`, Minor `116`, AY `2026-27`, confirm exact live `e-Pay Tax` tile on screen) because a wrong minor head **cannot be fixed or refunded**. Filing a Form 2 grievance does not pause payment. |
| **31 Dec 2026 (11:59 PM)** | **AY 2026-27 Belated ITR** or **Free Revised ITR** *(not extended as of 31 Dec 2026)* | Belated filing adds late fee and interest, locks you into the New Tax Regime, and forfeits carry-forward of **capital and business losses**. Even an Indian Ordinarily Resident (ROR) with ₹0 income on a joint foreign account must file ITR-2. E-verify within 30 days. |
| **1 Jan to 31 Mar 2027** | **AY 2026-27 Paid Revised ITR** & **Form 67** *(only if AY 2026-27 ITR was filed by 31 Dec 2026)* | Revision fee is ₹1,000 if revised income is up to ₹5 lakh (including ₹0 income) and ₹5,000 above that, unless regular assessment finishes earlier. Confirm your original ITR was e-verified first. File Form 67 **before** submitting or revising the ITR so CPC does not disallow your foreign tax credit. |
| **From 1 Apr 2026 (TY 2026-27)** | **New Income-tax Act, 2025** | Form 67 becomes **Form 44** (mandatory CA verification if foreign tax is ₹1 lakh or more). Form 10-EE becomes **Form 40**. Assets bought or vested in Jan to Mar 2026 go into next year's Schedule FA (CY 2026), while Jan to Mar 2026 income is taxed in AY 2026-27. |

- **₹20 lakh / ₹5 lakh legal nuance:** Older pre-Oct-2024 RSU/share omissions remain contested by Assessing Officers despite recent Mumbai ITAT rulings (*Leenus George* and *Vinil Venugopal* are tribunal-level rulings that AOs still contest in practice), and CBDT FAQ Q67 cites bank accounts only. Treat skipping FAST-DS solely on the ₹20 lakh threshold as a CA/Advocate-verified legal decision, not an automatic free pass.
- **Portal tip:** `incometax.gov.in` and bank payment gateways slow down on final deadline days. Do not leave filing to the final two hours.

</details>

<details>
<summary><strong>Who must NOT use `/fastds` (full exclusions)</strong></summary>

Go straight to a practising CA or Advocate if any of these apply:
- **Not an individual:** Companies, LLPs, partnership firms, charitable trusts/NPOs, societies, AOPs/BOIs, or HUFs. *(Legal heirs acting for a deceased non-audit individual stay in scope.)*
- **Audit or ODI triggers:** Business turnover over ₹1 crore (or ₹10 crore digital), profession receipts over ₹50 lakh, lower-than-presumptive profits (including F&O or intraday triggers under Sec 44AB / TY 2026-27 Sec 63), transfer pricing (Sec 92E / Sec 172), AMT reports, **any partner** (working or sleeping) or covered community-of-property spouse of such a partner in an audited or transfer-pricing firm, or >10% foreign-company stake/control (ODI Annual Performance Report).
- **Active statutory notices or professional filings:** Active statutory IT, Black Money Act, FEMA, or ED notices block DIY Form 1, CSVs, portal walkthroughs, and legal replies *(routine informational NUDGE/CRS SMS or emails stay eligible)*. This plain-text skill contains zero bundled scripts or portal connectors and instructs the AI never to create ITR JSON/XML or FAST-DS Form 1 upload files, automate portals, draft notice replies or RBI compounding petitions, or give investment advice.
- *Still okay to use:* Regular salaried or non-audit individuals who only need a one-off CA or valuer certificate (like TY 2026-27 Form 44 when foreign tax is ₹1 lakh or more, a Category-I Merchant Banker ESOP valuation, a FAST-DS foreign valuer report, or Form 15CB/146).

</details>

<details>
<summary><strong>Typical documents asked later, Portal Checklist & Draft Schedule FA CSV</strong></summary>

| Only If It Applies | Typical Documents Asked Later (1 to 3 at a Time) |
|---|---|
| **Baseline** | Full filed ITR PDFs (not 1-page ITR-V), IT computation sheets (if handy), Form 16 (with Part B) & Form 12BA, AIS & 26AS, 143(1) intimations, Form 67 (if filed) |
| **Foreign-Listed RSUs / ESPPs** | Broker vest, purchase, holding, sell-to-cover, and dividend statements, plus payslips |
| **Startup ESOPs / India Flips** | HR ESOP sheets (all tabs), exercise & TDS proofs, Merchant Banker FMV report (not just US 409A), merger/flip date, swap ratio, and allotment details |
| **Foreign Bank / Broker / LRS** | Bank statements since opening (including closed accounts if FAST-DS applies), brokerage cash/sweep statements, LRS wire & TCS proofs |
| **Foreign Income & Sales** | Foreign tax forms (like 1042-S) **plus Jan to Mar statements** (for Indian FY Apr to Mar), sale confirmations, tax-paid proof |
| **Returning NRI / Other / Notices** | Travel/passport date summary for NR/RNOR years, retirement statements (401(k)/IRA + Form 10-EE), property/crypto/loan/insurance/gift/joint records, or any notice (for a factual timeline and eligibility check only) |

- **Optional Step-by-Step Portal Filing Checklist:** After your final analysis (only when an actionable, verified non-audit filing or payment applies and zero FEMA/notice hard stops exist), `/fastds` instructs the AI to offer a strict-order `incometax.gov.in` guide for the specific lawful option you choose to review with your CA or Advocate. Because post-login portal screens cannot always be read live, confirm exact button labels on screen.
- **Optional Uncertified Draft Schedule FA CSV:** If you are a confirmed non-audit ROR with Schedule FA rows to file or revise (and no FEMA hard stop or active statutory notice), once you attach the portal's blank CSV template and verified FX proofs, `/fastds` instructs the AI to ask if you want an uncertified draft Schedule FA CSV matched to that template (filling account details from your statements or keeping them masked if redacted).

</details>

<details>
<summary><strong>Password-locked PDFs, local cleanup & official portals / rate sources</strong></summary>

- **Password-locked PDFs (like AIS, 26AS, or bank statements):** Never paste `PAN+DOB` passwords into chat and never use online "unlock PDF" websites. Keep the untouched original PDF separate for `incometax.gov.in`. For AI review only, either download the portal/broker CSV/Excel version if available, or open the PDF locally offline with your password and save a separate AI-only working copy (delete it when done).
- **Clean up when done (especially for local desktop AI folders):** Delete your temporary folder (including any saved progress file `review_state.md`, local reference cache `official_refs_cache.md`, draft CSVs `draft_schedule_fa_*.csv`, and unlocked working copies), empty Trash / Recycle Bin, and delete the AI chat.
- **Official portals & prescribed rate sources:**
  - CBDT Notifications & FAQs: `https://www.incometaxindia.gov.in` *(Notification No. 114/2026, Amendment Notification No. 169/2026 extending Form 1 to 31 Jan 2027, FAST-DS FAQs Q1 to Q50, Supplementary FAQs Q51 to Q93)*
  - Income Tax e-Filing Portal: `https://www.incometax.gov.in` *(Help -> All Topics -> e-Filing Services -> Foreign Assets of Small Taxpayers Disclosure Scheme 2026 for ITNS 289 FAQs)*
  - Official Gazette of India: `https://egazette.gov.in` *(G.S.R. 1123(E), Notification No. 169/2026 dated 30 Dec 2026: `https://egazette.gov.in/WriteReadData/2026/279178.pdf`)*
  - RBI (FEMA Master Directions & Reference Rates): `https://www.rbi.org.in`
  - FBIL & SBI Reference / TTBR FX Rates: `https://www.fbil.org.in` and `https://sbi.co.in` *(SBI public card rates show recent days only, confirm historical dates via AD bank or employer payroll FX sheet)*
  - RBI PRAVAAH Portal (Compounding): `https://pravaah.rbi.org.in`

</details>
