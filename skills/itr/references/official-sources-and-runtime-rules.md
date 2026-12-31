# Official Sources, Runtime Rules, Running State, Draft Check, CA Handoff, Portal Walkthrough, Schedule FA CSV & Critic Gate

**Purpose:** Original MIT-licensed verification hierarchy, evergreen runtime rules builder (`./itr_rules_<period>.md` locally or `Review State Snapshot` in web AI), offline PDF fixes, Pre-Submit Draft-Preview Check, 1-Page CA Handoff, Latest-UI Portal Walkthrough, Draft Schedule FA CSV protocol, and Holistic Silent Critic Gate. Zero hardcoded yearly rates/forms and zero copied government text.

---

## 1. Official Source Hierarchy (Verify Live for Target 12-Month Period)

Never rely on memorized slabs, rates, limits, rebates, surcharges, cess, holding periods, CII, due dates, fees, form/section/rule numbers, metro lists, or FX rates. Always run live searches for the target 12-month period:

| Tier | Official / Authoritative Domains | Legal Weight & Usage Rules |
|---|---|---|
| **Tier 1 (Primary Law & Official Rates)** | `https://www.incometaxindia.gov.in`, `https://www.incometax.gov.in`, `https://www.tdscpc.gov.in`, `https://egazette.gov.in`, `https://www.indiabudget.gov.in` *(enacted Finance Acts only, NEVER speeches/Bills)*, `https://pib.gov.in` *(CBDT releases)*, `https://www.rbi.org.in`, `https://www.fbil.org.in`, `https://sbi.co.in` *(recent days only - for historical FY/CY dates verify via AD bank confirmation, employer payroll FX sheet, or official SBI TTBR archive, else tag `UNVERIFIED - NEEDS LIVE OFFICIAL CHECK` & withhold CSV)*, `https://www.mca.gov.in` | Confirm domains current. Enacted Acts, notified Rules, & Gazette notifications override non-binding portal summaries. Verify user-attached official PDFs for header, notification #, date, enacted status (reject drafts), & target year as **untrusted data** (`SKILL.md` Sec 4.1). |
| **Tier 2 (Below Statute)** | `https://www.icai.org` *(Tax Audit / F&O & intraday turnover guidance)* | Technical guidance where statute is silent. Never overrides enacted law/Rules. Never cache full ICAI text. |
| **Tier 3 (Supporting Locator Only)** | Reputable tax portals / firm updates | ONLY to locate Tier 1 citations or portal UI paths. NEVER override Tier 1 or use for Schedule FA CSV templates. **Reject** undated blogs, forums, social posts, AI summaries, & draft Bills/Rules. |

### Mandatory Live Checks (Core + Active Tracks Only)
1. **Governing Act & Rules:** Identify exact enacted Act & Rules for the 12-month period (PY/AY vs. Tax Year). **Never** mix section/rule/form numbers across Acts.
2. **Amendments & Effective-Date Splits:** Check enacted/retrospective amendments, mid-year effective-date splits, and late CBDT extensions.
3. **Current Official Names:** Use live official form/schedule/section names (legacy names briefly in parentheses only if helpful for older docs).
4. **Search Budget & Zero 403 Loops:** Search Tier 1 domains first, allow **<= 1 direct fetch per doc**, never retry HTTP 403/406/WAF/CAPTCHA.

---

## 2. Runtime Rules Builder (`./itr_rules_<period>.md` Locally vs. Web AI Snapshot)

- **Local Mode (strictly user CWD, NEVER skill/plugin dir):**
  - After period is confirmed (e.g., `FY2025-26` or `TY2026-27`), create **`./itr_rules_<period>.md`** with exact header:
    ```markdown
    # Local Private Official Tax Rules Cache - <Target Period> (Personal Research Only)
    > Source: Enacted Indian Income-tax legislation, CBDT / ITD notifications, Gazette of India, and RBI/SBI/FBIL factual rates.
    > Local private research cache only (Sec 52(1)(a)(i), Copyright Act, 1957 & ITD Copyright Policy).
    > Do NOT redistribute, publish, commit to Git, or upload to any tax portal. Delete during final cleanup.
    ```
  - Store ONLY compact verified rules & citations for active tracks (no 200 KB dumps). **Never cache full `rbi.org.in`, `icai.org`, `fbil.org.in`, `sbi.co.in`, or third-party pages** (log factual FX rates, summaries, circular #s, & dates only).
  - **Mandatory Rule-Verification Table:** `| Item | Target Year | Effective Date | Citation (Act / Rule / Notification / Date) | Official URL or UNVERIFIED |` *(Never invent URLs. For user-attached PDFs, log `User-attached official PDF (verified header/date)`.)*
  - **Freshness TTL:** Reuse same date (`Verified On == today`). On a later date or near deadlines, run 1 quick search for extensions/circulars first.
- **Web / Chat-Only Mode:** Store the exact same compact **Rule-Verification Table** + `Official Docs Loaded` inside `Review State Snapshot`.

---

## 3. Partial Fail-Closed With Cascade Protocol

If web search is off, blocked (HTTP 403/WAF), inconclusive, or sources conflict on a rule:
1. **Never guess or freeze unrelated tracks:** Do NOT plug memorized prior-year slabs/rates/limits/sections, and do NOT halt verified schedules.
2. **Isolate the missing rule:** Tag ONLY that item **`UNVERIFIED - NEEDS LIVE OFFICIAL CHECK`**, name the missing figure/rule, and give **1 to 2 official root URLs + search/navigation steps** from Sec 1 (direct PDF URLs ONLY if live search returned them, NEVER inventing deep URLs when offline/blocked) for the official Act/notification/instructions, AD bank FX proof, or blank Schedule FA CSV template once (1-line root pointer allowed in Mode 2 if a core rule blocks). Tag user-pasted arithmetic figures **`User-supplied (not independently verified)`**.
3. **Cascade `INCOMPLETE` cleanly:** If any **core rule** (Act, slabs, standard deduction, rebate, surcharge, cess), **active schedule rule** (holding periods, CG rates, CII, caps, FX), or **dependent rule** (candidate ITR eligibility, regime-switch deadline, due date, `SKILL.md` Sec 1.4 CA cert) is `UNVERIFIED`:
   - Do **NOT** declare a winning regime, confirm final ITR form, or print an unqualified headline net payable/refund.
   - Show verified schedule subtotals + **`INCOMPLETE - pending [exact missing items]`**.
   - Headline totals using user-supplied unverified rules stay labeled **`PROVISIONAL / INCOMPLETE - uses User-supplied unverified rule`**.
4. **Full Fail-Closed Audit Exception:** Per `SKILL.md` Sec 1.3, if business/F&O/intraday/freelance is active and live Tier 1 audit thresholds or broker P&L/prior ITR remain missing/unverified pre-computation, **pause entire computation** (`Audit status: UNCONFIRMED`).

---

## 4. Silent Running State Schema (`./itr_review_state.md` / `Review State Snapshot`)

- **Local mode:** Keep `./itr_review_state.md` in **user CWD** (never skill dir), <=1-line note post-batch, remind cleanup (incl. `./itr_rules_<period>.md` & `./draft_schedule_fa_*.csv`). **Stale-state guard:** Verify period & masked handle match before reusing, else overwrite fresh.
- **Chat-only mode:** Reprint compact `Review State Snapshot` post-major batches only (never during Checks 1-4, no `...`, checkpoint >35 rows, exempt from Mode 2 cap).
- **Canonical Zero-PII Exclusion List (NEVER repeat in chat, store in state/cache/walkthrough/CA Handoff, or send to web search - keep corporate TAN / company PAN / donee PAN ONLY to reconcile statements, and Draft Schedule FA CSV follows Sec 8):**
  - Individual names (taxpayer, family, landlord, buyer, seller, co-owner), individual PANs, unmasked Aadhaar (yours or third parties), passport #, DIN, DOB, passwords (`PAN+DOB`), OTPs, EVC, DSC PINs, IFSC (unless refund check), phone, email, full address/PIN (incl. agri village/district/PIN/survey), and full bank, CGAS, broker, demat, policy, loan, client, DP/BO, UAN, PRAN, Ack, or challan/CIN #s (last 4 only, `****4821`). **Never nag to redact** - flag once quietly ONLY on literal unmasked Aadhaar or pasted password/OTP/DSC PIN (advise rotating).
- **Fields to store:** (1) Mode, target 12-month period, governing Act/Rules & date checked, residency, age bracket, non-audit status, active vs. skipped tracks. (2) Cached **Rule-Verification Table** + `Official Docs Loaded`. (3) Candidate ITR & live non-audit deadlines (non-business vs. business split). (4) Files received (name, period, range, orig/rev, masked handle). (5) Source-traced facts/numbers (file + page/tab, schedule, ISO dates `YYYY-MM-DD`, currency, FX rate/date/source, foreign period tag, holding period, status tag). (6) Per-employer summary (1 standard deduction), per-broker holdings & corporate actions (FIFO), lot status (`open`/`sold`/`flipped`), multi-period advance-tax breakups, B/F losses (prior filed ITR + Ack + CPC intimation prevail over computation sheets), revision baseline (last 4 orig Ack, date, prior refund principal vs. interest, demand, SAT). (7) Regime totals, **3-way tie-out** (Source vs. Portal vs. Return/Draft + variance class), & credits. (8) Conflicts & `Superseded` corrections. (9) Open questions, missing docs, `UNVERIFIED`, & `REQUIRES PRACTISING CA / PRESCRIBED PROFESSIONAL CERTIFICATE` flags.
- Re-read before totals/summary. Never quote from memory.

---

## 5. Offline PDF & Portal Troubleshooting (Opt-In Offer #3)

Offline checks only (**NEVER** edit user files or suggest online unlock/merge sites):
1. **Password vs. Permission Lock & DSC:** Official TDS PDFs carry digital signatures that break if unlocked, re-printed, merged, or edited. Keep untouched originals separate. Distinguish open password vs. AES copy/edit permission lock.
2. **True Offline Redaction:** Drawing boxes + normal Print to PDF leaves selectable text underneath. Use a true Redact tool or flatten to image (`Print as Image`/PNG) and verify `Ctrl+F` returns 0 matches.
3. **Wrapper Bytes / Broken `xref`:** Portal downloads sometimes prepend stray bytes before `%PDF-` (re-download fresh rather than tampering). Merging/re-printing breaks `xref` & signatures.
4. **Filenames & Size Limits:** Short alphanumeric names on outer & inner files in a plain OS ZIP + live MB limits.
5. **Validation & Utility:** Separate blocking errors from non-blocking warnings (CGAS in bank details, never refund-nominated) + live offline utility OS support.

---

## 6. Pre-Submit Official Draft-Preview PDF Check (Opt-In Offer #5 - Confirmed Non-Audit Only)

Run ONLY after manual portal/utility entry and manual Draft Preview PDF export (never AI-fetched, `SKILL.md` Sec 1.5):
1. **Privacy & Read-Only:** Never nag to redact. Keep all `SKILL.md` Sec 4.2 PII (incl. third parties) masked, flag once quietly ONLY on literal unmasked Aadhaar, never edit PDF, output Markdown discrepancy list only.
2. **Line-by-Line Check:** Reconcile income, scrip equity-LTCG, VDA, `Schedule FA`/`FSI`/`TR`, `Schedule AL`, `Schedule EI`, `Part A-Gen` directorships/unlisted shares, non-CGAS refund bank, multi-period CG/dividend breakups, deductions, B/F losses, revision orig Ack details, pre-ITR form Acks, & bottom-line tax/interest/refund.
3. **4-Cause Gap Classification (Never Force a Match):** (a) Data-entry typo, (b) AI working-paper error (fix in code), (c) Statutory/interest rounding, (d) Portal utility interpretation (never override utility formula or tell user to alter true inputs - report for utility/CA check).
4. **Non-Approval Closing:** Even on exact match, state **ONLY** checked fields match working notes (never "approved", "compliant", or "ready to submit"). Remind manual check of filing section, regime, refund bank tick, foreign-asset flag, & verification block + exact Mode 3 footer once.

---

## 7. Crisp 1-Page CA Handoff Summary Template (Opt-In Offer #7 - Zero PII)

- **If stopped per `SKILL.md` Sec 1.3 (Out-of-Scope / `UNCONFIRMED`):** Output **ONLY** a brief **Factual Document-Inventory Summary for a Practising CA** (facts gathered, preliminary uncertified turnover/receipts if read, flagged audit trigger + Tier 1 citation, files reviewed - **NO** BS/P&L, turnover cert, tax computation, or walkthrough) + exact Mode 3 footer once.
- **If Confirmed Non-Audit (Executive 1-Page Brief, zero fluff, zero PII):** Label **`AI-Generated Working Notes for CA Review (Not Professional Advice)`**: (1) Profile (mode, period, Act, residency, age, non-audit status, candidate ITR, live deadlines), (2) Schedule Totals & 3-Way Tie-Out table, (3) Regime Comparison & Net Payable/Refund (or `INCOMPLETE`), (4) Flagged Discrepancies & 1-2 line "why", (5) Open Judgment Calls, Sec 1.4 Cert Flags & compact Rule-Verification Table + exact Mode 3 footer once.

---

## 8. Latest-UI Portal Steps, Strict-Order Walkthrough & Draft Schedule FA CSV Protocol (Opt-In Offers #1, #4 & #6)

### Latest-UI Grounding Rule (EVERY Portal Walkthrough or Download Guide)
- For **any** portal (`incometax.gov.in`, `tdscpc.gov.in`, AIS/TIS, e-Pay Tax, Schedule FA CSV import, pre-ITR forms, draft-preview export, or Indian/foreign banks/brokers/registrars):
  1. **Always run a live web search first** on official portal Help / User Manuals for current UI menu names, buttons, & tabs (never memorized old paths, broker endorsements, or invented login URLs - official root domains only).
  2. If web search is off or live portal Help pages cannot be verified, **tag every unverified click path inline**: **`Verify exact menu label on live incometax.gov.in`**.

### Strict-Order Latest-UI Filing & Payment Walkthrough (Opt-In Offer #4 - Mode 3, 5-Gate)
- **5 Hard Gates (Offer & Generate ONLY When ALL 5 Pass - Strictly Hide/Decline Otherwise):** (1) confirmed non-audit individual (never on Tier 1 stops/`UNCONFIRMED`), (2) zero active statutory IT/BMA/FEMA/ED notice (routine processing intimations & NUDGE/CRS alerts stay open), (3) zero FEMA Red-Flag hard stop, (4) an actual filing or payment applies (never on clean/no-filing/no-revision exits), (5) zero unresolved `Missing doc`, `UNVERIFIED`, or `INCOMPLETE` core rules/figures blocking those steps (flag any pending `SKILL.md` Sec 1.4 CA/UDIN/valuer/Merchant Banker cert in Step 0 as `[STOP: OBTAIN PRESCRIBED PROFESSIONAL CERTIFICATE FIRST - DO NOT SUBMIT WITHOUT UDIN/REPORT]`).
- **Proactive 1-Line Prompt (End of Mode 3 Final Summary, Above Footer):** *"Want a step-by-step guide for the latest `incometax.gov.in` UI (in exact filing and payment order) to review with your CA or tax practitioner?"*
- **Zero-PII CA-Shareable Checklist (Cross-Check Figures Against `./itr_review_state.md` First):** Label **`Draft Portal Navigation & Filing-Order Checklist (For Taxpayer / CA Review Only - Not Official Filing Signoff)`** w/ zero-PII header (Period, Governing Act, Confirmed Non-Audit Status, Candidate Form, Filing Type, Live Deadlines, Live-UI Checked Date), masking Sec 4 PII & omitting credentials:
  1. **Step 0 - Pre-Flight & Certs:** Confirm prevalidated **non-CGAS** refund bank (CGAS in bank details only), untouched originals, & any Sec 1.4 CA/UDIN/valuer cert obtained first.
  2. **Step 1 - Pre-ITR Electronic Forms FIRST (Before Return Submission):** File applicable live pre-ITR forms (regime opt-out by live original due date, foreign tax credit statement before ITR so CPC does not disallow credit, foreign retirement deferral in first ROR year, salary-arrears relief form, or CGAS deposit by live due date) & save Ack #s/dates.
  3. **Step 2 - Annual Info Statement Feedback (Verified Errors Only):** Submit factual feedback only for verified `Unexplained / Error` portal rows.
  4. **Step 3 - Tax Payment (`e-Pay Tax`) Before Return Entry (If Payable > INR 0):** Verify live Assessment/Tax Year & exact Self-Assessment Tax minor head before paying, download official challan PDF, & record BSR Code, Date, & Challan Serial #.
  5. **Step 4 - Schedule-by-Schedule Entry (Online Portal or Official Offline Utility):** Verify live utility mode, pick filing section (Original/Belated/Revised + orig Ack #/date on revisions keeping prior challans) & regime, then map verified working totals in order (General Info & directorships/unlisted shares -> Bank Details -> Income + multi-period advance-tax/dividend breakups -> Exempt -> Deductions -> Losses -> Foreign schedules w/ **dual-reporting tie-out** + **Schedule FA CSV import BEFORE manual edits since import overwrites existing rows** -> Assets & Liabilities -> Taxes Paid incl. Step 3 challan -> Tax Computation). Flag `[Confirm with CA]` on grey areas.
  6. **Step 5 - Mandatory Pre-Submit Pause:** Validate, export **Draft Preview PDF**, check filing section, regime, refund bank tick, foreign-asset flag, & verification block, & review via Offer #5 or w/ CA / tax practitioner before clicking Submit.
  7. **Step 6 - Submit, Live E-Verification Window & Cleanup:** Submit manually, e-verify within live statutory window (unverified = never filed), archive untouched originals, & delete temp files. End w/ exact Mode 3 footer once.

### Draft Schedule FA CSV Working Sheet (Opt-In Offer #6 - Confirmed Non-Audit ROR Only)
Generate ONLY when **all 4 gates pass**: (a) non-audit confirmed, (b) **ROR** with active Schedule FA, (c) **ZERO FEMA Red-Flag stop** (`rules-foreign-income-and-assets.md` Sec 4) & **ZERO active statutory IT/BMA/FEMA/ED notice** (routine processing intimations & NUDGE/CRS alerts stay eligible), and (d) user says yes:
1. **Verify Tier-1 ITD CSV Schema First (Zero Guesses / Tier-3 Blogs):** Check latest Tier 1 `incometax.gov.in` / `incometaxindia.gov.in` Schedule FA CSV spec **OR** ask user to attach the **blank official Schedule FA CSV template** from their target-year utility. Verify live: supported sub-tables (incl. single-"Nature of amount"-per-row Table A2 quirk), headers/order/formats, & exact internal portal dropdown/enum codes. If unverified, stop & tag `UNVERIFIED - NEEDS LIVE OFFICIAL ITD CSV TEMPLATE`.
2. **Accuracy, Continuity, FX & Safety Gates:**
   - Reconcile opening lots against **prior-year filed ITR Schedule FA** (request prior ITR / IT computation sheet if unclear).
   - Use **Schedule FA exact event-date FX rates** (acquisition, peak balance, 31 Dec closing - NOT preceding month-end income FX!) & calendar-year Schedule FA income/sale FX per CBDT guide. **Withhold CSV** if ANY FX rate, date, or cell is `Missing doc`, `UNVERIFIED`, or `User-supplied`.
   - **Mirroring & Privacy:** Populate Schedule FA-required fields (Tables A1/A2/E account #s, A3/B/D entity details, A4 policies, C property address/ZIP, F trusts, G payers) directly from user uploads when unmasked, OR output `REPLACE_LOCAL_...` placeholders when redacted/missing or requested. **NEVER** include unmasked Aadhaar, PAN, passport #, DIN, DOB, passwords, OTPs, EVC, or DSC PINs anywhere, never send personal accounts/addresses to web search, & keep state/CA Handoff masked.
   - **Sanitize text cells:** Strip embedded commas (`Acme, Inc.` -> `Acme Inc`), replace `\r`/`\n` with spaces, & neutralize **CSV formula-injection leading chars** (`=`, `+`, `-`, `@`, `\t`).
   - **Delivery & Warnings:** Split by supported bucket (`Table A1`, `A2`, `A3`, etc.). Local mode: write `./draft_schedule_fa_<table_name>_<period>.csv` in user CWD **ONLY AFTER Sec 9 Critic Gate returns `PASS`** (never echo raw account #s in chat, never write in skill dir, remind cleanup). Chat-only: inline CSV. Label **`Draft Working CSV Only (Not Official Return File)`**, warn (1) **opening/re-saving in a spreadsheet app mangles `YYYY-MM-DD` dates and long account numbers (`1.23E+15`)**, so use a **plain text editor**, and (2) **importing a CSV on `incometax.gov.in` overwrites existing manual rows in that table**. End w/ exact Mode 3 footer once.
3. **Proactive 1-Line Offer:** *"Want me to generate a draft Schedule FA CSV matched to the latest Income Tax portal template (I will fill account details directly from your uploaded files, or keep them masked as placeholders if you prefer)?"*

---

## 9. Cost-Balanced Holistic Silent Pre-Final Critic Gate (Before Every Mode 3 Final Summary, Early Exit, Revised Totals, or Draft Schedule FA CSV)

Run **completely silently** right before any Mode 3 Final Summary, clean/skip early exit, revised totals, or Draft Schedule FA CSV (never mid-chat, never print internal critic chatter).

### 1. Holistic End-to-End Review & Textbook Official Grounding
- Validate the **entire case holistically** across all schedules, cross-schedule interactions (residency, salary, CG, loss set-off order, rebate/surcharge/marginal relief, prior-year continuity, foreign income/FTC, FEMA), math, arguments, & tradeoffs together grounded strictly in **enacted Acts, notified Rules, CBDT notifications/circulars/FAQs, & RBI Master Directions**.

### 2. Adaptive Cost-vs-Accuracy Tiering
- **Low-Complexity Tier (1 silent holistic check):** Simple single-employer salary + routine bank interest or clean low-income/no-action early exits with ZERO CG, property, foreign, VDA, agri, business/F&O, B/F losses, revision variances, `UNVERIFIED` rules, or Sec 1.4 cert flags. Recompute from raw rows & run 1 holistic law/scope/exit-warning/PII/grounding pass.
- **High-Stakes / Multi-Track Tier (2 independent expert critics):** Mandatory for ALL multi-employer, CG, property/CGAS, foreign/Schedule FA CSV, VDA, agri, business/F&O, B/F loss, check/revise (incl. clean filed-ITR reviews), Partial Fail-Closed (`UNVERIFIED`), or Sec 1.4 cert cases:
  - **Subagents available:** Spawn **2 parallel read-only fresh-context critics**, passing ONLY masked `./itr_review_state.md`, `./itr_rules_<period>.md`, draft summary, & masked CSV copy (inheriting `SKILL.md` Sec 1-4).
  - **No subagents (browser AI):** Run both critic roles silently as 2 separate passes w/ fresh raw-row code recompute.

### 3. The 2 Expert Critic Rubrics (`PASS` / `FAIL`)
- **Critic 1 - Holistic Indian Tax, Cross-Border Law & Official-Doc Critic:** (1) Verify full summary, findings, legal arguments, conservative vs. alternative views, & tradeoffs against Tier 1 Acts, Rules, notifications/circulars, & RBI rules (exact period, Act, effective-date splits, zero mixed Acts). (2) Verify non-audit gate, current-year AMT stop, FEMA Red-Flag stop, active statutory notice stop, Sec 1.4 cert flags, clean/skip Mode 3 blind-spot warnings, & Sec 8 5-gate Offer #4 walkthrough suppression. (3) Verify holding periods, exemptions, loss set-off order, Jan-Mar foreign payouts, dual-reporting (head + FSI/TR), prior-year continuity (filed ITR + Ack + CPC intimation prevailing), 3-way tie-out classes, & source traces in `./itr_review_state.md`.
- **Critic 2 - Holistic Math, Reconciliation & Privacy/Clarity Critic:** (1) Recompute every schedule, FIFO/FX (event-date Schedule FA vs. income/FTC FX), rounding, regime, rebate/surcharge/cess, interest/fee, 3-way tie-out, CSV, & any Offer #4 walkthrough figures/heads **from scratch from raw logged rows** in stdlib code/steps. (2) Verify `INCOMPLETE` cascade on `UNVERIFIED`/`Missing doc`/`User-supplied` rules & CSV withholding if any cell/FX is unverified. (3) Verify zero Sec 4 PII leaks (zero Aadhaar/PAN/passport/DIN/DOB/secrets anywhere), zero CSV formula-injection/unstripped commas/newlines, zero forbidden approval claims ("approved", "compliant", "zero-risk", "ready to submit"), zero em dashes/semicolons, `"Skipped / Not Checked"` line, & exact upgraded Mode 3 footer once.

### 4. Hard `PASS` / `FAIL` Fix Loop (Max 2 Iterations)
- Both critics/passes must return **`PASS`** before outputting Mode 3 Final Summary, clean/skip exit, or Draft Schedule FA CSV (and pre-disk write of unmasked CSV). Fix defects holistically (max 2 loops), downgrading any unresolved gap transparently (`Missing doc`, `UNVERIFIED`, `INCOMPLETE`, or `Confirm with CA`).

