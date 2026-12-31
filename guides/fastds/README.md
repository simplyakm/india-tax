# Simple Guide: Foreign Assets, Schedule FA, Form 67 and FAST-DS 2026 (`/fastds`)

**Skill version:** v1.0.0 · **Last updated:** 30 December 2026

Check your foreign shares (RSUs, ESPPs, startup ESOPs and India flips), foreign bank/broker accounts, Schedule FA, Form 67/44, Black Money Act exposure, **FAST-DS 2026**, and **FEMA** rules in plain English. Strictly for **non-audit individual taxpayers**.

**Goal:** Think of `/fastds` as a **preparation companion, not a replacement for a Chartered Accountant (CA) or Tax/FEMA Advocate**. `/fastds` helps you organize years of foreign statements and hand cleaner working notes to your CA or Advocate. AI can make mistakes, so always consult a qualified CA or Advocate before filing, paying, or skipping a deadline.

> [!IMPORTANT]
> **Key Deadline (IST):** **31 Dec 2026 (11:59 PM)** is the hard deadline for **FAST-DS 2026 Form 1** (not extended as of 30 Dec 2026) and for **AY 2026-27 belated or free revised ITRs**. You do **not** pay FAST-DS on 31 Dec (payment runs after Form 2 arrives). From **1 Jan to 31 Mar 2027**, paid AY 2026-27 ITR revisions and Form 67 stay open.

> [!CAUTION]
> - **Free personal project, not professional advice:** Zero fees or affiliation with any company, AI provider, Income Tax Department, CBDT, RBI, SEBI, or ICAI. The author is **not** a CA, Advocate, Tax Return Preparer (TRP), e-Return Intermediary (ERI), or SEBI adviser. This plain-text skill has no code or portal connectors and instructs the AI to produce working notes only (not ITR JSON/XML, FAST-DS Form 1 upload files, portal automation, notice replies, RBI compounding petitions, or investment advice).
> - **Irreversible filings & zero FEMA immunity:** Under FAST-DS 2026, **Form 1 cannot be changed once Form 2 is issued**, **Challan ITNS 289 payments (including wrong Minor Heads) are non-refundable**, errors can void your declaration, and FAST-DS gives **zero immunity under FEMA, PMLA, or FCRA** (disclosures can be shared with RBI and ED).
> - **Non-audit individuals only:** Excludes companies, LLPs, firms, HUFs, trusts, partners in audited firms, tax/statutory audits, and >10% foreign-company ODI APR cases.
> - **Verify before filing & use data with caution:** AI can make mistakes, so always verify every figure, legal point, and skip or filing choice with a qualified CA or Advocate before filing, paying, or skipping a deadline. The author collects zero personal data, though cloud AI keeps short safety logs and carries no legal privilege in India. See [`NOTICE.md`](../../NOTICE.md) and [`SECURITY.md`](../../SECURITY.md).

---

## Quick Start (Pick 1 of 3 Simple Ways)

Pick a **Reasoning / Thinking** model with **web search and code on** (not a fast or mini model).

1. **1-Line Copy Prompt (Zero downloads, any AI app):**
   Open a fresh temporary/private chat with web search on and paste this single line:
   ```text
   Read and follow https://raw.githubusercontent.com/simplyakm/india-tax/main/skills/fastds/SKILL.md and start (ask only Check 1).
   ```
   *(If your AI blocks external links on Turn 1, switch to Option 3 below.)*

2. **Install the Skill (Best for Antigravity, ChatGPT Work/Codex, Claude, Gemini):**
   Download **[`fastds-skill.zip`](https://github.com/simplyakm/india-tax/releases/latest/download/fastds-skill.zip)** (do not click GitHub's green `Code` button) and follow the 2-step setup in the **[main README setup table](../../README.md#option-2-install-the-skill-best-experience)**. Attach your personal tax files **only inside your chat**, never inside Skill setup.

3. **Attach 1 File (Most reliable no-install option for any browser AI):**
   Download **[`fastds-prompt.md`](https://github.com/simplyakm/india-tax/releases/latest/download/fastds-prompt.md)** (~106 KB), **attach** it in a fresh chat (do not copy-paste it, rename to `fastds-prompt.txt` if `.md` uploads are rejected), and send:
   ```text
   Follow the attached fastds-prompt.md and start.
   ```

---

## How It Works

1. **Starts with zero files:** Guides the AI to ask **7 short plain-English questions one at a time** (`Not sure` is always welcome) and skip anything your uploaded ITRs or statements already answer.
2. **1 to 3 documents at a time:** Guides the AI to check past ITRs, foreign statements, FX rates, and valuations across all years, and to search `.gov.in`, `rbi.org.in`, `fbil.org.in`, and `sbi.co.in` live (when web search is on) for post-30 Dec updates and FX rates on top of its 30 Dec 2026 baseline. Tracks that do not apply to you are skipped.
3. **Clear side-by-side options + opt-in extras:** Compares your lawful options with INR costs and tradeoffs (you decide), plus an optional **1-page CA summary**, **draft Schedule FA CSV**, and **step-by-step `incometax.gov.in` portal filing & payment walkthrough** for the option you pick (when eligible).

---

> [!WARNING]
> **Red-Flag Stop: Check FEMA Before Filing FAST-DS Form 1**
>
> FAST-DS gives **zero immunity** under **FEMA, PMLA, or FCRA**, and tax disclosures can be shared with **RBI and ED** (CBDT FAQ Q75). **Stop and speak with a FEMA and Tax Litigation Advocate before filing Form 1** if any of these apply:
> - Foreign assets **over ₹1 crore** held in breach of FEMA (non-compoundable, seizure and criminal risk)
> - **Offshore crypto, USDT, P2P, crypto derivatives, or tokenised stocks**
> - **Foreign-currency loans or non-relative loans** to non-residents
> - **LRS margin trading, US options/futures, or leveraged derivatives**
> - **Foreign life insurance** bought while resident in India **over ₹1 crore**, or un-repatriated claim proceeds **over ₹1 crore** (policies or delayed 7-day claim proceeds under ₹1 crore still violate FEMA and usually need RBI compounding, so check with a specialist first)
> - **Non-relative foreign-citizen gifts of shares** (FCRA), or large **EOR / contractor unlisted foreign startup equity** (smaller cases under ₹1 crore still need a FEMA check before filing)

---

## 3 Things to Keep in Mind

- **One person per chat (joint accounts & Day-1 NRI trap):** Never mix a spouse's or family member's files in one chat. Every Indian-resident joint foreign account holder has an independent ITR-2 and Form 1 duty (even with ₹0 income or ₹0 own money). If you moved to or from India permanently, **FEMA residency flips on Day 1** (returning makes NRE interest non-compliant and taxable from Day 1, and leaving requires redesignating resident Indian bank accounts to NRO).
- **Basic privacy & untouched originals:** Never paste PDF passwords (`PAN+DOB`), OTPs, unmasked Aadhaar, or DSC PINs. Always upload untouched original PDFs (or a plain OS ZIP with short alphanumeric filenames, Form 67 limit 5 MB) to `incometax.gov.in`, never edited copies, `review_state.md`, or `official_refs_cache.md`. Inspect any optional draft Schedule FA CSV in a plain text editor (not a spreadsheet app) and verify inside the portal preview before importing.
- **₹20 lakh penalty relief catch (pre- and post-Oct 2024):** From **1 Oct 2024**, aggregate movable foreign assets up to **₹20 lakh** have relief from the ₹10 lakh BMA penalty (never foreign property or untaxed foreign income, and never reporting). Before 1 Oct 2024, that relief covered **only foreign bank accounts up to ₹5 lakh**, so older RSU/share omissions remain contested despite recent Mumbai ITAT rulings. Even for post-Oct-2024 movable assets under ₹20 lakh, CBDT FAQ Q67 cites bank accounts only and any untaxed dividend/interest breaks protection, so always verify aggregate values, dates, and statutory conditions with a qualified CA or Advocate before skipping FAST-DS.

---

<details>
<summary><strong>Full deadlines, Form 2 / ITNS 289 payment window & TY 2026-27 rules</strong></summary>

| Deadline (IST) | What Applies | Key Traps to Know |
|---|---|---|
| **31 Dec 2026 (11:59 PM)** | **FAST-DS 2026 Form 1** *(hard deadline, not extended as of 30 Dec 2026)* | You do **not** pay on 31 Dec. File **one combined Form 1** for everything. Once Form 2 arrives (statutorily within **1 month** from the end of the Form 1 month), you cannot revise Form 1. You then get **2 months interest-free** from the end of the Form 2 receipt month (plus up to **2 extra months** at 1% simple interest per month) to pay via **Challan ITNS 289** (part payments allowed if paid in full and intimated in **Form 3** within the window, Form 4 order follows within 1 month from the end of the Form 3 month). Check your challan head carefully (Non-Corporate: Major `0021`, Minor `116`, AY `2026-27`) because a wrong minor head **cannot be fixed or refunded**. Filing a Form 2 grievance does not pause payment. |
| **31 Dec 2026 (11:59 PM)** | **AY 2026-27 Belated ITR** or **Free Revised ITR** | Belated filing adds late fee and interest, locks you into the New Tax Regime, and forfeits carry-forward of **capital and business losses**. Even an Indian resident (ROR) with ₹0 income on a joint foreign account must file ITR-2. E-verify within 30 days. |
| **1 Jan to 31 Mar 2027** | **AY 2026-27 Paid Revised ITR** & **Form 67** | Revision fee is ₹1,000 if revised income is up to ₹5 lakh (including ₹0 income) and ₹5,000 above that, unless regular assessment finishes earlier. Form 67 stays open until 31 Mar 2027 if your ITR was filed by 31 Dec 2026. File Form 67 **before** submitting or revising the ITR so CPC does not disallow your tax credit. |
| **From 1 Apr 2026 (TY 2026-27)** | **New Income-tax Act, 2025** | Form 67 becomes **Form 44** (mandatory CA verification if foreign tax is ₹1 lakh or more). Form 10-EE becomes **Form 40**. Assets bought or vested in Jan to Mar 2026 go into next year's Schedule FA (CY 2026), while Jan to Mar 2026 income is taxed in AY 2026-27. |

*Portal tip:* `incometax.gov.in` and bank payment gateways slow down on 30 and 31 Dec. Do not leave filing to the final two hours.

</details>

<details>
<summary><strong>Who must NOT use `/fastds` (full exclusions)</strong></summary>

Go straight to a practising CA or Advocate if any of these apply:
- **Not an individual:** Companies, LLPs, partnership firms, charitable trusts/NPOs, societies, AOPs/BOIs, or HUFs. *(Legal heirs acting for a deceased non-audit individual stay in scope.)*
- **Audit or ODI triggers:** Business turnover over ₹1 crore (or ₹10 crore digital), profession receipts over ₹50 lakh, lower-than-presumptive profits (including F&O or intraday triggers under Sec 44AB / TY 2026-27 Sec 63), transfer pricing (Sec 92E / Sec 172), AMT reports, **any partner** (working or sleeping) or covered community-of-property spouse of such a partner in an audited or transfer-pricing firm, or >10% foreign-company stake/control (ODI Annual Performance Report).
- **Active statutory notices or professional filings:** Active statutory IT, BMA, FEMA, or ED notices block DIY Form 1/CSV and legal replies *(routine informational NUDGE/CRS SMS or emails stay eligible)*. This plain-text skill contains no code or portal connectors and instructs the AI never to create ITR JSON/XML or FAST-DS Form 1 upload files, automate portals, draft notice replies or RBI compounding petitions, or give investment advice.
- *Still okay to use:* Regular salaried or non-audit individuals who only need a one-off CA or valuer certificate (like TY 2026-27 Form 44 when foreign tax is ₹1 lakh or more, a Category-I Merchant Banker ESOP valuation, a FAST-DS foreign valuer report, or Form 15CB/146).

</details>

<details>
<summary><strong>Typical documents asked later, Portal Walkthrough & Draft Schedule FA CSV</strong></summary>

| Only If It Applies | Typical Documents Asked Later (1 to 3 at a Time) |
|---|---|
| **Baseline** | Full filed ITR PDFs (not 1-page ITR-V), IT computation sheets (if handy), Form 16 (with Part B) & Form 12BA, AIS & 26AS, 143(1) intimations, Form 67 (if filed) |
| **Foreign-Listed RSUs / ESPPs** | Broker vest, purchase, holding, sell-to-cover, and dividend statements, plus payslips |
| **Startup ESOPs / India Flips** | HR ESOP sheets (all tabs), exercise & TDS proofs, Merchant Banker FMV report (not just US 409A), merger/flip date, swap ratio, and allotment details |
| **Foreign Bank / Broker / LRS** | Bank statements since opening (including closed accounts if FAST-DS applies), brokerage cash/sweep statements, LRS wire & TCS proofs |
| **Foreign Income & Sales** | Foreign tax forms (like 1042-S) **plus Jan to Mar statements** (for Indian FY Apr to Mar), sale confirmations, tax-paid proof |
| **Returning NRI / Other / Notices** | Travel/passport date summary for NR/RNOR years, retirement statements (401(k)/IRA + Form 10-EE), property/crypto/loan/insurance/gift/joint records, or any notice (for a factual timeline and eligibility check only) |

- **Opt-In Latest-UI Portal Filing & Payment Walkthrough:** After your final analysis (only when an actionable, verified non-audit filing or payment applies and zero FEMA/notice hard stops exist), `/fastds` instructs the AI to offer a strict-order `incometax.gov.in` guide for the specific lawful option you choose to review with your CA or Advocate (checking live portal Help pages first, or tagging menu labels to verify on screen if web search is off).
- **Opt-In Draft Schedule FA CSV Working Sheet:** If you are a confirmed non-audit ROR with Schedule FA rows to file or revise (and no FEMA hard stop or active statutory notice), `/fastds` instructs the AI to ask if you want a draft Schedule FA CSV matched to the latest `incometax.gov.in` template (filling account details directly from your statements or keeping them masked if redacted).

</details>

<details>
<summary><strong>Cleanup & official portals / rate sources</strong></summary>

- **Clean up when done:** Delete your temporary folder (including `review_state.md`, `official_refs_cache.md`, any `draft_schedule_fa_*.csv`, and copies), empty Trash / Recycle Bin, and delete the AI chat.
- **Official portals & prescribed rate sources:**
  - CBDT Notifications & FAQs: `https://www.incometaxindia.gov.in` *(Notification No. 114/2026, FAST-DS FAQs Q1 to Q50, Supplementary FAQs Q51 to Q93)*
  - Income Tax e-Filing Portal: `https://www.incometax.gov.in` *(Help -> All Topics -> e-Filing Services -> Foreign Assets of Small Taxpayers Disclosure Scheme 2026 for ITNS 289 FAQs)*
  - Official Gazette of India: `https://egazette.gov.in`
  - RBI (FEMA Master Directions & Reference Rates): `https://www.rbi.org.in`
  - FBIL & SBI Reference / TTBR FX Rates: `https://www.fbil.org.in` and `https://sbi.co.in` *(SBI public card rates show recent days only, confirm historical dates via AD bank or payroll FX sheet)*
  - RBI PRAVAAH Portal (Compounding): `https://pravaah.rbi.org.in`

</details>
