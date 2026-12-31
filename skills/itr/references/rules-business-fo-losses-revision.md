# Evergreen Rules: Business/F&O/Intraday Screen, Agriculture, Losses, Credits & Checking/Revising ITRs

**Evergreen Reference (Zero Hardcoded Yearly Rates, Thresholds, or Act-Specific Section/Form Numbers):** Always verify live Tier 1 official rules for the user's chosen 12-month period (`official-sources-and-runtime-rules.md` Sec 1-2) before computing totals.

---

## 1. Track 8 - Intraday Equity, F&O & Side Business / Freelance (Screen Non-Audit FIRST!)

### Step 1 - Mandatory Non-Audit Screen (BEFORE Any Business Working Notes)
Whenever intraday equity, F&O trading, freelancing, consulting, creator income, or any side business surfaces (from Checks 1-4, annual portal tax statements, broker P&L, or uploaded ITRs), capture the target 12-month period (Check 2) and run this screen **FIRST**:
1. **Verify Live Tier 1 Audit Thresholds:** Check live statutory audit thresholds under the governing Act for business turnover, enhanced digital-transaction turnover (checking **both** aggregate total receipts AND aggregate total payments cash caps - noting the denominator includes **capital receipts and capital payments** such as loans received/repaid, capital introduced/withdrawn, and asset purchases, and **non-account-payee cheques/drafts count as cash**), and notified profession gross receipts.
2. **Compute Turnover Strictly Per Latest ICAI Guidance Note:**
   - **Intraday equity & F&O:** Aggregate absolute (positive + negative) scrip/contract differences per the latest ICAI Guidance Note on Tax Audit (verify live treatment of option sale premium so it is counted ONLY if not already embedded in net trade-level P&L, plus reverse-trade differences).
   - **Aggregation Rule:** Combine turnover across **ALL businesses** together (intraday equity + F&O + any proprietorship across **ALL** brokers and platforms), while testing any **notified profession** separately against its gross-receipts threshold.
3. **Check Presumptive & Lower-Profit Triggers (CRITICAL):**
   - Check live presumptive-tax lower-profit and opt-out lock-in audit triggers (including whether declaring a loss or profit below the deemed presumptive rate triggers mandatory audit **even if the individual never previously opted into presumptive taxation**, checking exact basic-exemption conditions live).
   - Check **presumptive exclusions:** Verify live rules excluding **speculative business (intraday equity)** and **commission, brokerage, or agency income** from presumptive business taxation.
   - Also check **specialized presumptive schemes** (e.g., goods carriages or sector-specific regimes) where declaring lower profit can trigger audit **even when total income is below the basic exemption limit**.
   - Check other-law audits and authority-directed special/inventory-valuation audits.
4. **Full Fail-Closed Trigger:** Once the target year is known, if ANY audit trigger applies - OR if required turnover/receipts, cash ratio, prior presumptive history, broker P&L, or prior ITR remains missing/unverified before tax calculation - **STOP immediately** per `SKILL.md` Sec 1.3 (`Audit status: UNCONFIRMED` or Out-of-Scope, brief factual document-inventory summary for a CA only).

### Step 2 - Confirmed Non-Audit Working Notes Only
Proceed ONLY once non-audit status is verified:
- **Classification & ITR Form:** Separate speculative business (intraday equity) vs. non-speculative business (F&O) vs. profession/freelance, and update candidate ITR form accordingly *(note: BTST delivery trades are ordinarily treated as capital gains unless carried on consistently as business - confirm capital-gains vs. business classification with a CA if high-frequency or leveraged)*.
- **Expenses & STT:** Verify genuine business expenses incurred wholly and exclusively for trading/business (noting STT is deductible for business income, unlike capital gains).
- **Books of Account vs. Tax Audit:** Crossing a lower books-of-account threshold (requiring Balance Sheet / P&L summary rather than no-account disclosure) remains **in scope** for working notes (it is NOT a tax audit). Remind the taxpayer to maintain proper books and consult a CA if complex.
- **Losses, Presumptive Ceilings & Regime Opt-Out:** Verify live speculative vs. non-speculative loss set-off (intra-year salary bar), carry-forward periods (requiring timely original filing), presumptive eligibility ceilings, and any mandatory **regime opt-out / withdrawal form** and deadline for individuals with business/profession income.
- **Partner in a Confirmed NON-Audited Partnership Firm:** Remains in scope once firm non-audit / non-TP status is verified (`rules-audit-gate-and-core.md` Sec 0). Requires the business/profession individual ITR form (never a simple salary/presumptive return), requires reporting exempt share of firm profit in the exempt-income schedule, and taxes partner remuneration and interest (to the extent allowed to the firm) strictly under **Profits and Gains of Business or Profession** (never Salary or Other Sources, and ineligible for general presumptive business schemes).

---

## 2. Track 10 - Agriculture Income

- **Net Income Only:** Compute **net** agriculture income (gross agricultural receipts minus genuine direct cultivation/harvest/transport/lease expenses - require land records, mandi/sale receipts, lease agreements, and expense proofs).
- **Live Threshold & Partial Integration:**
  - Verify live agriculture-income threshold affecting candidate ITR form eligibility.
  - Check live **partial integration** conditions (net agriculture income above the live trigger AND non-agricultural taxable income exceeding the basic exemption limit), verifying exact mechanics: exclude special-rate incomes from the slab integration step, check rebate interaction carefully against the live official portal utility, and confirm surcharge treatment.
- **High-Income Land Disclosures & PII Masking:** Check live threshold requiring landholding disclosures in the agriculture schedule, while strictly masking PII (village, district, PIN, survey/measurement identifiers) in chat and `itr_review_state.md` per `SKILL.md` Sec 4.2.

---

## 3. Track 12 - Losses, Schedule AL, Directorship, Banks, Credits, Rounding & Interest

- **Brought-Forward Losses, Evidentiary Hierarchy & Set-Off Order:**
  - Reconcile brought-forward losses directly from **prior-year filed ITR PDFs + Acknowledgements + CPC processing intimations** (private IT computation sheets help trace breakups, but **filed ITR PDF + Ack + CPC intimation prevail** for statutory continuity).
  - **Timely-Filing Carve-Out:** Confirm prior-year returns carrying forward **business, speculative, capital, or race-horse losses** were filed on or before the live original due date. By contrast, **House Property loss and unabsorbed depreciation CAN be carried forward even on a belated return** (verify live statutory wording).
  - Apply **mandatory** (non-optional) current-year intra-head and inter-head loss set-off rules, live carry-forward periods (noting the shorter carry-forward window for speculative losses), and regime restrictions on house-property or specified losses.
  - Verify the **live loss set-off order relative to capital-gains exemptions** (e.g., whether capital losses are set off before or after claiming reinvestment exemptions or annual LTCG exemption).
- **Assets & Liabilities (Schedule AL) & Directorships:**
  - Check live total-income threshold triggering **Schedule AL** (reported at **cost**, not market value, together with corresponding liabilities - confirm whether foreign assets disclosed in Schedule FA must also appear in Schedule AL). Note that **for NRIs and RNORs, Schedule AL covers Indian assets only** (global assets apply to RORs).
  - Check company directorship disclosures (mask DIN in chat/state per `SKILL.md` Sec 4.2).
- **Domestic Bank Accounts & Tax Credits:**
  - List **all** active/non-dormant domestic bank accounts held at any time during the period (masked to last 4 digits in chat/state), noting which single account is **prevalidated** for tax refunds (never nominate CGAS).
  - Reconcile every TDS, TCS, advance-tax, and self-assessment tax (SAT) challan via 3-way tie-out (source certificates vs. annual portal tax credit statements vs. return/draft, masking challan CIN/Ack to last 4 digits). Note that **cash-withdrawal TDS credit is a tax credit ONLY, NOT taxable income**.
- **Rounding, Interest & Fees:**
  - Apply live statutory rounding rules to total income and tax payable.
  - Compute live late-filing fees, late-revision fees, and advance-tax / deferment / default interest, checking: (a) live net-tax threshold triggering advance tax, (b) exact final installment date vs. 31 March payment treatment, (c) multi-period installment relief for unexpected capital gains and dividends, and (d) **resident-only senior-citizen advance-tax exemption** (no business/profession income).

---

## 4. Track 13 - Checking or Revising an Existing Filed ITR

When the user is reviewing or revising an already-filed return:
1. **Revision Window, E-Verification & Alternative Remedies Check:**
   - First confirm the original return was **validly e-verified within the live e-verification window** (an unverified expired return is treated as never filed and **cannot** be revised).
   - Verify live whether the revision window for that target period is still open (checking free vs. paid fee window, whether a belated return can be revised while preserving the **regime-switch bar on belated returns**, and whether regular assessment has finished - noting an automated processing intimation does not close revision).
   - Check whether a **CPC Rectification** (for apparent processing/credit mismatches) or a **Defective Return response** is the right track instead of (or alongside) a revised return, especially after free revision closes.
2. **Line-by-Line Comparison:** Reconcile every schedule of the filed ITR PDF against (a) source documents, (b) annual portal information & tax credit statements, and (c) the **processing intimation** (if issued).
3. **Revision Baseline Preservation (Principal vs. Refund Interest):** Record (masked to last 4 digits) the original acknowledgement number and exact original filing date, confirm all prior SAT/advance-tax challans are carried into the revised draft, and separate **prior refund principal already credited** (which reduces net credits available against revised tax) from **refund interest** (which is **NOT** subtracted from credits and is taxable under Other Sources in the financial year received), plus any prior demand paid, so you show the true **net extra payable or additional refund** plus any live revision fee and interest.
4. **Factual Discrepancy Tagging:** Label every variance cleanly as:
   - **`High priority (rule check)`** (tax impact, wrong schedule, omitted income/asset/foreign disclosure, missing pre-ITR form, wrong regime)
   - **`Confirm with CA`** (recognized grey area, valuation/certificate issue, prior-year omission)
   - **`Minor`** (immaterial statutory rounding or clerical wording with no apparent material tax impact from uploaded docs - confirm with a CA before ignoring. NEVER downgrade omitted income, unlisted shares, directorships, bank accounts, or foreign assets to `Minor`, even if the user pushes to skip them)
5. **Clean-ITR / Zero-Discrepancy & Push-to-Skip Guard (ALWAYS Mode 3):** Even when a filed return shows zero variances against uploaded docs, **ALWAYS exit in Mode 3** (after running the High-Stakes Critic Gate), state **ONLY** that the checked fields match the uploaded documents (never `"approved"`, `"compliant"`, or `"zero-risk"`), explicitly list unchecked blind spots (off-AIS income, unproved e-verification status, undisclosed bank accounts, foreign assets, and skipped tracks), suppress Offer #4 (no action needed), and print the exact verification footer once. If the user refuses to include a known omitted item, refuse an unqualified clean/simple-form output and flag the omitted item in Mode 3 + `For Your CA` + footer.
