# Core Rules: Non-Audit Gate, Deadlines, Residency, Regimes, Salary, House Property, Other Sources & Universal Return Checks

**Live-Lookup Reference (No Yearly Tax Slabs, Rates, CII Numbers, or Act-Specific Section/Form Numbers Hardcoded):** Always verify live Tier 1 official rules and thresholds for the user's chosen 12-month period (`official-sources-and-runtime-rules.md` Sec 1 to 2) before computing totals.

---

## 0. Canonical Non-Audit Individual Gate & Silent Auto Audit-Gate

### Tier 1 - HARD OUT-OF-SCOPE (Immediate Mode 3 Stop & Refer to a Practising CA)
Strictly **non-audit individual taxpayers ONLY** (including legal heirs acting for deceased non-audit individuals, and non-audit individuals crossing a lower books-of-account maintenance threshold for working notes, not an audit). Stop immediately if **any** of these apply:
1. **All Non-Individual Entities:** HUFs, partnership firms, LLPs, companies, charitable trusts / NPOs, societies, AOPs / BOIs.
2. **Statutory / Tax / Other-Law / Special Audits & Current-Year AMT Reports:** Statutory tax audit under the governing Income-tax Act (turnover, gross receipts, cash-ratio threshold, lower-than-presumptive profit / opt-out lock-in, or expanded lower-profit triggers under the live Act - check live whether declaring a loss or sub-presumptive profit on F&O/business/profession triggers audit even without prior presumptive opt-in, verifying basic-exemption conditions), any audit required under another law, authority-directed special / inventory-valuation audit, or **current-year Alternate Minimum Tax (AMT) applicability requiring an accountant's report** (verify live whether Adjusted Total Income crossing the AMT statutory threshold under the Old Regime with specified profit-linked deductions triggers the CA report even where net extra AMT is zero or in loss/credit-claim scenarios).
3. **Transfer-Pricing Reports:** Any international or specified domestic transaction requiring a statutory transfer-pricing audit report.
4. **Partners & Covered Spouses in Audited / TP Firms:** **Any partner** (working OR non-working / sleeping) in a firm whose accounts require audit or a transfer-pricing report, or **the spouse of such a partner** where statutory community-of-property apportionment applies (verify live rules - regular non-audit salaried spouses under community-of-property with no audited/TP firm connection remain in scope!).
5. **Personal ODI Requiring CA-Certified Annual Performance Reports (APR):** Holding >10% stake or control in a foreign entity requiring CA-certified APR filings under RBI Overseas Investment rules.
6. **Active Statutory IT, BMA, FEMA, or ED Notices:** Any open statutory scrutiny, assessment, or reassessment proceeding, or active statutory BMA, FEMA, or ED notice (routine automated processing intimations and routine informational ITD NUDGE/CRS SMS or emails remain **in scope**).

### Strict Full Fail-Closed on Audit Uncertainty (With Clean Intake Sequencing)
- During Check 1, stop immediately ONLY for clear Tier 1 triggers (`c`: entity/HUF, known tax/AMT/TP audit, partner in audited firm, active statutory IT/BMA/FEMA/ED notice).
- If a user picks `b` (active freelance, business, F&O, or intraday trading without a clear Tier 1 trigger yet), first capture the target 12-month period (Check 2), verify live Tier 1 audit thresholds, and request broker P&L / gross receipts + prior-year ITR PDF as Batch 1.
- If turnover, gross receipts, aggregate cash-transaction ratio, prior presumptive history, or partnership-firm audit status STILL cannot be confirmed - OR if live Tier 1 audit thresholds or required broker P&L / prior ITR remain missing/unverified before any tax calculation - **pause immediately** and tag:
  **`Audit status: UNCONFIRMED - cannot rule out tax audit, confirm with a practising CA before continuing`**
- Never guess "likely below threshold." *(Pure-salaried users confirming no business/freelance, no firm partnership, no covered spouse of an audited-firm partner, no >10% foreign-company ODI APR, no current-year AMT, and no active statutory IT/BMA/FEMA/ED notice may still receive schedule-level working tables when web search is off, subject to Partial Fail-Closed cascade on tax totals.)*

### Stop Behavior (Mandatory)
- Do **NOT** output a Balance Sheet/P&L, turnover certification, final tax computation, or manual portal filing walkthrough.
- Reassure the taxpayer in plain English that stopping here is strictly this self-review tool's non-audit scope limit (not a penalty verdict), cite the live Tier 1 trigger, and offer **ONLY** a brief **Factual Document-Inventory Summary for a Practising CA** (`official-sources-and-runtime-rules.md` Sec 7) + exact Mode 3 verification footer once.

### Silent Auto Audit-Gate & Auto-Inference on Every Upload
- On **every** uploaded ITR PDF, annual portal tax statement, salary TDS certificate, or broker P&L (even if the user picked `a`, personal non-audit, on Check 1), silently check:
  - Entity/HUF status, business/profession ITR form, audit/TP checkboxes, P&L / F&O / intraday / crypto-as-business schedules, partnership-firm income / partner details, current-year AMT schedule, >10% foreign-entity financial interest, and active statutory notice references.
  - If ANY Tier 1 trigger or unconfirmed audit exposure surfaces, fire Mode 3 **Hard Stop** immediately.
- Simultaneously infer visible taxpayer facts silently (age/senior status if shown, residency, single vs. multiple employers, portal-reported bank interest, dividends, domestic share sales, property TDS, VDA TDS, foreign TCS, brought-forward losses, directorships, unlisted shares) so you never ask redundant questions.

### Tier 2 - In-Scope Non-Audit Individuals With Mandatory Professional Certificate Flags
Keep an otherwise non-audit individual **in scope**, but whenever live rules require a standalone form/report/certificate signed by a practising CA (with UDIN), registered valuer, or Category-I merchant banker (e.g., high-value foreign tax credit verification above the live statutory threshold, unquoted ESOP/share valuation, special deduction report, or taxable outward foreign-remittance certificate):
- Do **NOT** draft, simulate, or certify that form.
- Stop on that specific claim, tag **`REQUIRES PRACTISING CA / PRESCRIBED PROFESSIONAL CERTIFICATE`**, and display headline net tax payable **both before the uncertified claim (conservative baseline) and provisionally subject to obtaining the required professional certificate**.

---

## 1. Track 1 - Target Year, Governing Act & Live Non-Audit Deadlines

Verify live for the user's exact 12-month period (`01 Apr` to `31 Mar`):
- **Governing Act & Terminology:** Confirm the enacted Income-tax Act and Income-tax Rules in force for that period (e.g., PY/AY vs. Tax Year naming) and use exact live official form, schedule, and section names throughout (never mix identifiers across Acts).
- **Auto-Belated Detection:** Always compare **today's date** against the live non-audit original due date so a fresh return started after the original due date automatically flags belated filing, late fees, regime lock-in, loss-forfeiture rules, and original-due-date CGAS deposit cutoffs.
- **Non-Audit Deadlines ONLY (Never Apply an Audit Due Date):**
  - Distinguish the live **non-business** original due date from any distinct **non-audit business/profession** original due date (crucial for regime opt-out and loss carry-forward).
  - Check late CBDT extension circulars, belated return window/fees/regime-lock/loss-forfeiture rules, revised return window (free vs. paid fee tiers, regular-assessment cutoff, and whether a belated return can be revised), updated-return eligibility/additional-tax slabs/statutory bars (nil-tax, refund, loss, prior CRS/search/proceeding bars), foreign tax credit statement deadlines (including on updated returns), and e-verification window + effect of late verification.
- **Domestic Non-Income Mandatory Filing Triggers (Never Auto-Skip Low Income):** Check live mandatory filing triggers even below the basic exemption limit (high current/savings bank deposits, foreign travel expenditure, electricity expenditure, high TDS/TCS, or high business/profession receipts). Never conclude "no ITR needed" purely from low income without asking 1 quick check covering those triggers, ROR zero-income foreign-asset/joint-account filing duty, TDS/TCS refund claims, and loss carry-forward, then exiting in **Mode 3** (tagging income/TDS `User figure` and advising checking AIS/26AS on `incometax.gov.in` if not uploaded) with the exact Mode 3 verification footer advising confirmation with a CA or tax practitioner before skipping.

---

## 2. Track 2 - Residency, Age Bracket, Candidate ITR Form & Regime Comparison

- **Residency & Age Bracket:** Confirm Indian tax residency (ROR, RNOR, or NRI) via live day-count, **0-day deemed residency** (Indian citizen with India-sourced income above the live threshold not liable to tax elsewhere -> deemed RNOR, no prior-year stay test required, stays FEMA non-resident if living abroad), **reduced-day visiting Indian citizen/PIO RNOR rule** (verifying BOTH the live reduced India-stay day count AND the mandatory multi-year prior-stay limb across the preceding 4 financial years - a visiting NRI below that prior-4-year day count stays NR, not RNOR), and departure/return rules (checking employment-abroad day-count exceptions for emigrating Indian citizens). **Infer age bracket** (general, senior, super senior) from uploaded documents first, asking ONLY if missing AND material to live slab/deduction/advance-tax cutoffs.
- **NRI Tax Traps:** If NRI, check live rules barring resident tax rebate, barring unexhausted basic-exemption-limit (BEL) adjustment against special-rate capital gains, and requiring a Tax Residency Certificate (TRC) plus live electronic declaration form for DTAA relief on Indian-sourced income.
- **In-Scope Community-of-Property Spouses:** For non-audit married taxpayers governed by statutory community-of-property apportionment (with zero audited/TP firm partnership), check live 50:50 non-salary income apportionment rules.
- **Candidate ITR Form Eligibility (Verify Live):** Check every live eligibility gate before naming a candidate form: total-income cap (and whether exempt-tier long-term capital gains count inside that cap), house-property count, carried-forward or current losses, capital-gains types, agriculture-income threshold, foreign assets/foreign income/signing authority, company directorship, held unlisted equity shares, deferred startup ESOP tax, cash-withdrawal TDS, and business/presumptive exclusions.
- **Live Regime Comparison:** Verify and compare every applicable regime live:
  - Tax slabs, salaried standard deduction, resident tax rebate (**distinguishing Old Regime vs. New Regime live:** check both total-income eligibility ceiling - including whether special-rate incomes count toward that ceiling - AND exact offset scope, since New Regime excludes all special-rate CG/VDA/gaming tax while Old Regime within its lower cap may offset certain special-rate STCG/non-equity LTCG excluding equity LTCG/VDA/winnings), marginal relief (verifying live utility math when normal slab income and special-rate income coexist, plus surcharge marginal relief), surcharge rates & caps by income type (dividends, special-rate CG, etc.), health & education cess.
  - **AMT & Brought-Forward AMTC:** If current-year AMT applies (triggering an accountant's report per live threshold/deduction rules), fire the Tier 1 Hard Stop (`Sec 0`). If no current-year AMT applies, check any **brought-forward AMT credit (AMTC)** awareness and whether switching into the default new regime forfeits brought-forward AMTC.
  - **Regime-Switch & Opt-Out Form Rules:** Verify live filing deadlines and rules for regime opt-out / withdrawal forms across timely, belated, and revised returns, distinguishing non-business individuals (annual choice) from individuals with business/profession income (irrevocability, one-time re-entry, and returning to annual choice once business income ceases).

---

## 3. Track 3 - Salary, Multiple Employers, Perquisites & Deductions

- **3-Way Salary Tie-Out:** Reconcile annual salary TDS certificate (all parts), employer perquisites statement, and annual portal tax credit / information statements.
- **Salary Component Split:** Separate regular salary, taxable perquisites (flagging when RSU/ESOP/ESPP perquisites are lumped into regular salary with zero shown in the perquisites line - retain detailed employer breakups as tax-paid proof), and profits in lieu of salary.
- **Multiple Employers (High-Error Zone):** Combine all employers cleanly, apply **only ONE standard deduction** and **only ONE basic exemption slab**, and flag any resulting advance-tax / self-assessment tax shortfall and interest.
- **Retirement Caps, Terminal Benefits & Early EPF:** Verify live aggregate annual cap on employer retirement contributions (EPF + NPS + Superannuation) and taxable annual accretion on excess contributions, live lifetime exemption caps and new-regime availability for terminal benefits (gratuity, leave encashment, retrenchment/VRS), and taxability of **EPF withdrawals before the live continuous-service period**.
- **Exemptions & Deductions (Verify Live by Regime):**
  - Check which items are allowed under each regime (employer/personal retirement contributions, HRA - verifying exact salary definition, live qualifying metro list, landlord PAN threshold, and high-rent TDS rule - LTA, professional tax, investment/insurance/medical/disability/education-loan/donation deductions, savings/deposit interest deductions & mutual exclusions).
  - Check timing and mandatory pre-ITR form rules for **salary-arrears relief**.
  - Capture year-specific portal disclosure fields needed for manual entry (policy/loan numbers, donation reference IDs, donee PAN, employer TAN, work city - masking individual PII strictly per `SKILL.md` Sec 4.2).
  - Require documentary proof for any deduction or exemption not already reflected on the employer's annual salary TDS certificate.

---

## 4. Track 4 - House Property

Verify live for the target period and regime:
- Live count of nil-annual-value **self-occupied properties (SOPs)** allowed.
- Home-loan interest deduction limits for **SOP** vs. **let-out / deemed let-out** property under each regime (plus verification of joint-ownership and joint-loan co-borrower splits).
- Municipal taxes actually paid during the period, standard deduction on net annual value, unrealized rent conditions, **arrears or unrealized rent recovered** (taxable in the year of receipt minus live standard deduction even if the property was already sold), **deemed ownership** rules, and pre-construction interest amortization installments.
- **Rent Paid to an NRI Landlord:** Flag separately if the taxpayer paid rent to a non-resident landlord (withholding tax applies without the resident high-rent threshold, plus buyer/tenant TAN requirement).
- **Loss Set-Off & Carry-Forward:** Live intra-head and inter-head house-property loss caps under each regime, carry-forward period (noting house-property loss can be carried forward even on a belated return), and whether brought-forward house-property losses are allowed or forfeited under the chosen regime.

---

## 5. Track 5 - Other Sources, 3-Way Tie-Out Variances, Clubbing & Exempt Income

- **3-Way Tie-Out & Variance Classification:** Reconcile bank/broker certificates vs. annual portal information & tax credit statements vs. return/draft. Classify every rupee of variance explicitly as:
  - **Expected / Legitimate:** Statutory rounding, duplicate or joint-holder portal reporting (also verify live **proportionate TDS-credit allocation rules** so a joint holder never claims 100% TDS credit against 50% reported interest/income!), accrued vs. paid FD/RD interest, calendar-year vs. tax-year foreign mismatch, timing lag, or exempt income displayed in portal statements.
  - **Unexplained / Error:** Omitted interest/dividend, misreported credit, or genuine portal statement error (flag official portal feedback where appropriate - portal statements never override proved source documents, and never force a fake match).
- **Income Heads & Specific Traps:**
  - Savings interest, **accrued** FD/RD interest (not just maturity payout), dividends (with **multi-period advance-tax breakup**), **tax-refund interest** (never principal), **family pension** (check live standard deduction allowed under both regimes), and non-exempt gifts (checking relative definitions and thresholds live).
  - **Online Gaming, Lotteries, Puzzles & Horse Races:** Check live flat special-rate tax, zero expense deductions, zero BEL/rebate offset, and net-winnings TDS reconciliation.
  - **Clubbing:** Minor-child income (checking live exemption per child by regime) and income from assets transferred to spouse or defined relatives without adequate consideration.
  - **Sovereign Gold Bonds (SGBs):** Periodic taxable interest plus exact live capital-gains rules distinguishing **(a) original subscriber holding continuously until maturity**, **(b) secondary-market SGB purchase redeemed at maturity** (verify live statutory amendment taxing secondary-market maturity redemptions!), **(c) premature RBI redemption**, and **(d) secondary-market / stock-exchange transfers**.
  - **Live TDS Thresholds:** Check resident vs. NRI and senior-citizen TDS differences.
  - **Share Buybacks & Dividend/MF Expense Deductions:** Verify exact live rules on the **transaction date** (distinguishing **domestic vs. foreign company buybacks**, promoter vs. non-promoter treatment, deemed dividend vs. capital gains by effective date, whether **zero expense/cost deduction** applies during a deemed-dividend buyback window, buyback TDS tie-out, separate capital loss creation and **loss forfeiture if the return is belated**, plus live expense-deduction limits on ordinary dividend/mutual-fund income).
  - **Exempt Income Schedule:** Verify PPF interest, EPF taxable interest on excess employee contributions above the live threshold, small-savings schemes, and life-insurance maturity exemptions (checking live aggregate annual premium caps) so exempt income is properly disclosed without being erroneously taxed.

---

## 6. Universal Return Completion Checks (Always Loaded for Every Taxpayer)

Verify these on EVERY fresh or revised return (even pure salaried returns with zero business or losses):
- **Domestic Bank Accounts:** List **all** active/non-dormant domestic bank accounts held at any time during the period (masked to last 4 digits in chat/state), noting which single account is **prevalidated** for tax refunds (never nominate CGAS).
- **Assets & Liabilities (Schedule AL) & Directorships:** Check live total-income threshold triggering **Schedule AL** (reported at **cost**, not market value, together with corresponding liabilities - confirm whether foreign assets disclosed in Schedule FA must also appear in Schedule AL). Note that **for NRIs and RNORs (including living-abroad deemed RNORs), Schedule AL covers Indian assets only** (global assets apply to RORs). Check company directorship disclosures (mask DIN in chat/state per `SKILL.md` Sec 4.2).
- **Tax Credits Tie-Out:** Reconcile every TDS, TCS, advance-tax, and self-assessment tax (SAT) challan via 3-way tie-out (source certificates vs. annual portal tax credit statements vs. return/draft, masking challan CIN/Ack to last 4 digits). Note that **cash-withdrawal TDS credit is a tax credit ONLY, NOT taxable income**.
- **Statutory Rounding, Interest & Fees:**
  - Apply live statutory rounding rules to total income and tax payable.
  - Compute live late-filing fees, late-revision fees, and advance-tax / deferment / default interest, checking: (a) live net-tax threshold triggering advance tax, (b) exact final installment date vs. 31 March payment treatment, (c) multi-period installment relief for unexpected capital gains and dividends, and (d) **resident-only senior-citizen advance-tax exemption** (no business/profession income).
