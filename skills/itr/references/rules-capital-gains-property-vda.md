# Domestic Capital Gains, Property Exemptions & Crypto / VDAs

**Live-Lookup Reference (No Yearly Tax Rates, CII Integers, or Act-Specific Section/Form Numbers Hardcoded):** Always verify live Tier 1 official rules for the user's chosen 12-month period (`official-sources-and-runtime-rules.md` Sec 1 to 2) before calculating tax. **SEBI Boundary:** Tax computation and reporting mechanics ONLY - NEVER suggest buying, selling, holding, tax-loss harvesting trades, specific securities, funds, or brokers.

---

## 1. Track 6 - Domestic Capital Gains (Securities & Financial Assets)

- **Raw-Row & FIFO Discipline (Never Trust Summary Totals Blindly):**
  - Request **transaction-level / lot-level** statements with exact ISO buy/sell dates (`YYYY-MM-DD`), ISINs, quantities, sale values, purchase values, and transfer expenses covering the full 12-month period.
  - Apply **per-demat / per-folio FIFO** per live official guidance. Never blindly accept broker summary P&L if corporate actions, off-market transfers, or legacy holdings exist.
  - Reconcile **corporate actions** across lots: stock splits, bonus issues (including pre-grandfathering-cutoff bonuses/splits), mergers, demergers (cost apportionment ratios), rights issues, and partial redemptions.
  - **Gifted or Inherited Capital Assets (All Asset Classes):** Verify live donor cost-of-acquisition continuity, donor holding-period tacking, and grandfathering eligibility across **all** gifted/inherited assets (including listed equity shares, mutual funds, unlisted equity, gold, and property).
  - **Unexhausted Basic Exemption Limit (BEL) Adjustment:** Verify live rule allowing **resident individuals only** (NEVER NRIs, NEVER against VDA gains) to adjust unexhausted basic exemption limit against special-rate LTCG/STCG.
  - Compute exact **multi-period advance-tax breakups** required in the capital-gains schedule (splitting realized gains across live statutory installment buckets so advance-tax interest relief works accurately).
- **Asset-Class Classification Matrix (Verify Live Rates, Holding Periods & Mid-Year Splits):**
  Check live holding periods, short-term vs. long-term rates, annual long-term exemption thresholds, statutory grandfathering (FMV step-up rules), and STT deductibility bars separately for each active asset class:
  1. **STT-paid listed domestic equity shares & equity-oriented mutual funds** (check live exemption limit, special rates, grandfathering on pre-cutoff acquisitions, and non-deductibility of STT).
  2. **Off-market / non-STT equity transfers** (e.g., open offers, tender offers, delisting, private transfers where STT was not paid) and **share buybacks** (cross-check exact transaction-date treatment: domestic vs. foreign company buybacks, deemed dividend vs. capital gains, promoter vs. non-promoter rules, and belated-return capital-loss forfeiture per Track 5).
  3. **Specified debt / money-market mutual funds & debt Fund-of-Funds (FoFs)** (verify live debt/equity allocation threshold, acquisition-date grandfathering or deemed-STCG classification, and any mid-year effective-date split).
  4. **Market-Linked Debentures (MLDs)** (verify live deemed-STCG classification and any grandfathering).
  5. **Hybrid & multi-asset mutual funds** (verify exact equity/debt asset-allocation band for the target year).
  6. **Gold / silver & international ETFs vs. unlisted FoFs** (check live listed vs. unlisted holding-period and rate differences).
  7. **Listed bonds & listed non-convertible debentures** (separate capital gains from accrued interest on transfer).
  8. **Listed REITs & InvITs** (verify holding period, rate, and taxability of distributions: interest, dividend, repayment of debt / return of capital reducing cost basis, and **excess debt repayments above original issue price taxed under Other Sources**!).
  9. **High-premium ULIPs** (check live aggregate annual premium cap triggering capital-gains taxability on maturity/redemption instead of exemption).
  10. **Unlisted domestic equity shares & physical gold / jewellery** (verify holding period and flat vs. indexed rate rules).
  11. **Unlisted debentures & unlisted bonds** (verify live deemed-STCG rules).
- **Mandatory Unlisted Equity Disclosure (Even If Unsold):**
  - Check whether the taxpayer **held any unlisted domestic equity shares** at any point during the period (even with zero sales) and report opening, acquired, transferred, and closing holdings in the return's general-information schedule (this also affects candidate ITR form eligibility).

---

## 2. Track 7 - Immovable Property Capital Gains & Reinvestment Exemptions

- **Core Verification:**
  - Verify live holding period separating short-term vs. long-term immovable property.
  - Inspect purchase and sale deeds (never nag the user to redact files, silently keep individual buyer/seller PII masked in replies/state per `SKILL.md` Sec 4.2), exact transfer date, possession/allotment dates (flag recognized CA grey areas on under-construction **allotment letter vs. possession/conveyance date** and installment-wise CII base year, plus **inherited/gifted property donor CII base year vs. year first held by taxpayer**), and **joint-ownership split** (watch out for annual portal statements showing 100% of sale value under a single co-owner's PAN).
- **Flat-Rate vs. Indexed Tax Option (Verify Live Eligibility & Unindexed Base Traps):**
  - Check live eligibility for any statutory choice between a lower flat long-term rate (without indexation) vs. a higher indexed rate (based on residency status, acquisition date, and transfer date).
  - Verify live **official notified CII** for acquisition and transfer years (from Tier 1 CBDT notification, never from memory), base-year FMV cap (capped at stamp-duty value on the statutory base date where applicable), whether the option acts purely as a **tax cap** (cannot generate or increase a capital loss), and exact display mechanics on the live ITR schedule.
  - **Unindexed Base Traps (Where Live Law Makes Indexation Apply Only as a Tax Cap - verify exact rules for older years):** (a) **Reinvestment exemptions & CGAS:** Full reinvestment exemption requires reinvesting the **unindexed** capital gain (NOT the lower indexed figure - on partial reinvestment, check live official utility / CA view on how any residual tax cap applies), and (b) **Total Income base:** The **unindexed** capital gain enters Total Income for **surcharge slab tiers, Schedule AL threshold, and rebate eligibility ceilings**, even when actual tax is capped using the indexed calculation.
- **Consideration, Costs & Stamp-Duty Rules (Seller AND Buyer Sides):**
  - Check live **stamp-duty valuation tolerance band** and the **agreement-date rule** (requiring non-cash part-payment on or before the agreement date to lock stamp-duty value to agreement date instead of registration date).
  - **Buyer-Side Below-SDV Deemed Income:** Also check if the taxpayer **bought** immovable property below stamp-duty value beyond the live tolerance band (applying the same agreement-date non-cash part-payment rule - the difference is taxable under Other Sources and steps up cost of acquisition for future sale).
  - Verify allowable **transfer expenses** (brokerage, legal fees directly tied to sale), **purchase stamp duty and registration charges** added to cost of acquisition, and **documented improvement costs** (invoices and payment proofs, never estimate).
- **Property-Sale TDS Reconciliation:**
  - Reconcile property-sale TDS across all co-buyers and co-sellers (checking live statutory threshold tested on **aggregate** consideration vs. stamp-duty value, higher of the two, AND verifying live **proportionate TDS-credit allocation** so one co-seller never claims 100% TDS credit against a partial ownership share).
  - **Buying From a Non-Resident Seller:** Flag separately! Non-resident withholding applies **from Rupee 1** (no resident aggregate threshold), requires a buyer TAN, checks lower-deduction certificate rules, and flags **outward-remittance CA certificates** (`SKILL.md` Sec 1.4) when remitting proceeds abroad.
- **Reinvestment Exemptions & Capital Gains Account Scheme (CGAS):**
  - Verify live conditions, monetary caps, holding/construction timelines, lock-in periods, and revocation triggers for:
    - **Residential house to residential house** reinvestment (including any once-in-a-lifetime two-house option below the live capital-gain ceiling).
    - **Non-residential asset (plot/commercial/shares) to residential house** reinvestment (**proportionate to net sale consideration**, not just capital gain, plus live residential-house ownership limits).
    - **Specified capital-gains exemption bonds** (live per-FY and per-transaction caps, **live statutory investment window from transfer date**, lock-in period - **CGAS is NOT available for specified capital-gains exemption bonds**!).
  - **CGAS Deadline & Bank Schedule Trap:** Verify CGAS deposit (for residential-house reinvestment only, computed against the unindexed gain where applicable) was made on or before the taxpayer's live **non-audit original return due date** (check deposit proof). Remind the user that an active CGAS account must be listed in the return's required bank-details section and **never nominated as the refund credit account**.

---

## 3. Track 11 - Crypto / Virtual Digital Assets (VDAs)

- **Raw-Row Reconciliation & Live Tax Mechanics:**
  - Verify live flat VDA tax rate, cess, surcharge cap, and **resident rebate / BEL exclusion** on VDA gains.
  - Check **allowed deductions** strictly per live statute (cost of acquisition ONLY - verify whether transaction fees/gas/mining electricity/brokerage are disallowed or debated, presenting conservative baseline first).
  - Enforce **strict VDA loss bars:** Verify live rules barring VDA losses from setting off against any other income (including intra-VDA set-off bars if restricted under live law) and barring carry-forward of VDA losses.
- **Non-Sale VDA Events:**
  - **Crypto-to-crypto swaps:** Each swap is a separate taxable disposal + new acquisition at fair market value on the swap timestamp.
  - **Staking, mining, airdrops, & crypto gifts:** Verify live taxability on receipt (Other Sources vs. exempt relative gift rules) AND exact cost basis upon subsequent sale.
- **VDA TDS & Offshore / Self-Custody Holdings:**
  - Reconcile transaction-level VDA TDS credits across exchange reports and annual portal tax statements. Note that VDA TDS is deducted on **gross sale consideration** (even on loss trades or crypto-to-crypto swaps), so 3-way tie-out expects gross sale value in portal statements vs. net gain in the VDA schedule, and **VDA TDS deducted on loss trades or swaps remains claimable as TDS credit** despite the loss bar.
  - If any crypto/VDAs are held on an **offshore exchange or foreign custodial platform**, also activate `rules-foreign-income-and-assets.md` (Track 9) for foreign-asset disclosure and FEMA red-flag screening. Note that foreign-asset situs of **self-custody hardware wallets** is a recognized CA/Advocate grey area.
