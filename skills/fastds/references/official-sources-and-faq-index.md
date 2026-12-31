# Official Government Sources, Track Routing, FAQ Index, Critic Gate & Schedule FA CSV Protocol

**Verified as of:** 30 December 2026  
**Purpose:** Original MIT-licensed lookup map, runtime cache protocol, silent holistic critic gate, and latest-UI / Draft Schedule FA CSV protocol (zero copied Government text). Use this file to fetch or request **only** the official `.gov.in` / `rbi.org.in` / `fbil.org.in` / `sbi.co.in` documents and exchange/bank proofs required for the taxpayer's active tracks.

---

## 1. Track-to-Official-Document Routing Matrix (Do NOT Over-Fetch!)

| Active Track (Post-Phase 0) | Verify / Ask User For ONLY These Docs (1-3 max) | Do NOT Fetch or Ask For |
|---|---|---|
| **AY 2026-27 Schedule FA + Form 67 ONLY** *(ONLY after reviewing prior ROR-year filed ITR PDFs to confirm zero past omissions - else tag prior years `Unverified - prior ITRs not reviewed`)* | `FX-SBI-TTBR` (exact Schedule FA event dates & `Rule 115`/`26`/`128` income/FTC dates) and `ITA-2025-RULES` *(only if TY 2026-27 Form 44 prep)* | **NEVER** ask for Notification 114/2026, FAST-DS FAQs, or ITNS 289 FAQs |
| **FAST-DS 2026 Form 1 Eligibility / Valuation / Filing** *(ONLY after ITRs/facts confirm prior-year omissions)* | 1. `FASTDS-NOTIF-114`<br>2. `FASTDS-FAQ-1` (Q1-Q50)<br>3. `FASTDS-FAQ-2` (Q51-Q93) + `MKT-EXCH-31MAR26` *(if quoted foreign shares need 31 Mar 2026 quotes)* + check for any newer extension/FAQ | Do NOT pre-fetch before ITRs confirm past omissions. Skip `ITNS-289-FAQ` until Form 2 payment stage. Skip RBI compounding unless FEMA track is Yes |
| **FAST-DS Post-Form-1 (Form 2 / ITNS 289 / Form 3 / Form 4)** | 1. `ITNS-289-FAQ` (Q1-Q15)<br>2. `FASTDS-FAQ-2` *(only if Form 2 grievance Q91 or pending BMA Q89)* | Skip `FASTDS-FAQ-1` unless disputing valuation |
| **Foreign Income / CG / Reverse-Flip ESOPs** | `FX-SBI-TTBR` + `CBDT-CII` (Notif. 70/2025 = `376`, Notif. 85/2026 = `384`) | Skip FAST-DS PDFs unless prior-year ROR omissions exist |
| **FEMA / Returning NRI / LRS / Compounding** | 1. `RBI-OI-MD` (Overseas Investment MD)<br>2. `RBI-LRS-9R` (LRS MD + FEMA 9(R) 180-day rule)<br>3. `RBI-COMP-MD` *(only if contravention exists -> PRAVAAH)* | Skip FAST-DS PDFs unless Schedule FA / tax omissions exist |
| **Notices / BMA / ITR-U Defense (Check 7 = Yes)** | `FASTDS-FAQ-2` (Q64-65, Q88-89) + `FASTDS-NOTIF-114` *(only if FAST-DS eligible)* | Never repeat or store notice DINs (mask to last 4 digits only) |

---

## 2. Official Download & Proof Cheat Sheet (Verified URLs, Portal Click Paths & Fallbacks)

If automated web fetch hits HTTP 403/WAF, fails to parse a PDF, or web access is disabled, **stop guessing immediately** and give the user **only** the relevant 1-3 items below:

| Doc ID | Official Document / Rate Proof | Official URL / Click-by-Click Portal Path & Fallback |
|---|---|---|
| **`FASTDS-NOTIF-114`** | CBDT Notification No. 114/2026 (*FAST-DS Rules, 2026*, G.S.R. 732(E), 14 Aug 2026) | `https://www.incometaxindia.gov.in/documents/d/guest/notification-no-114-2026-pdf`<br>*Portal path:* `https://www.incometaxindia.gov.in` -> **Tax Laws & Rules** -> **Notifications** -> Year `2026` -> Search `114/2026` *(alt: `https://egazette.gov.in` -> Search `G.S.R. 732(E)` / `14-08-2026`)* |
| **`FASTDS-FAQ-1`** | CBDT FAST-DS Taxpayer FAQs (Q1-Q50, 13 Aug 2026) | `https://www.incometaxindia.gov.in/documents/81799/15520974/FAST-DS-FAQs.pdf`<br>*Portal path:* `https://www.incometaxindia.gov.in` -> Search `FAST-DS FAQs` -> Download *FAQs on FAST-DS, 2026* PDF |
| **`FASTDS-FAQ-2`** | CBDT Supplementary FAQs on FAST-DS (Q51-Q93, 20 Nov 2026) | `https://www.incometaxindia.gov.in/documents/d/guest/supplementary-faqs-fast-ds-pdf`<br>*Portal path:* `https://www.incometaxindia.gov.in` -> **Latest News / Search** -> `Supplementary FAQs FAST-DS` *(also check **Latest News** for any post-20-Nov-2026 extension/FAQ)* |
| **`ITNS-289-FAQ`** | e-Filing Portal ITNS 289 e-Pay Tax FAQs (Q1-Q15, HTML help page) | `https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/foreign-assets-small-taxpayers-disclosure-scheme-2026`<br>*Portal path:* `https://www.incometax.gov.in` -> **Help** -> **All Topics** -> **e-Filing Services** -> **Foreign Assets of Small Taxpayers Disclosure Scheme 2026** *(use Browser Print -> Save as PDF to attach in chat)* |
| **`CBDT-CII`** | CBDT Cost Inflation Index Notifications (Notif. 70/2025 FY 2025-26 = `376`, Notif. 85/2026 TY 2026-27 = `384`) | `https://www.incometaxindia.gov.in` -> **Tax Laws & Rules** -> **Notifications** -> Search `Cost Inflation Index` (`70/2025` or `85/2026`) *(alt: `https://egazette.gov.in`)* |
| **`ITA-2025-RULES`** | Income-tax Rules, 2026 (Notif. 22/2026, Forms 26, 40, 44, 45, 48, 67, 122, 146) | `https://www.incometaxindia.gov.in` -> **Tax Laws & Rules** -> **Rules / Notifications (2026)** -> `Income-tax Rules, 2026` |
| **`FX-RBI-REF`** | RBI / FBIL Reference Rates (FAST-DS 30 Mar 2026 USD = INR 94.6543) | `https://www.rbi.org.in` -> **Database / Reference Rate Archive** *(or `https://www.fbil.org.in` -> Reference Rates)* |
| **`FX-SBI-TTBR`** | SBI TT Buying Rate (Schedule FA / Rule 115 / Rule 26) | `https://sbi.co.in` -> **Forex Card Rates** *(public page keeps recent days only. For historical FY/CY dates, confirm via AD bank confirmation, employer payroll FX sheet, or official SBI TTBR archive, or tag `Provisional Proxy - CA must verify`)* |
| **`MKT-EXCH-31MAR26`** | 31 Mar 2026 Quoted Foreign Share High/Low Prices (`Rule 3(1)(c)(i)`) | Recognised foreign stock exchange historical quote or broker historical price statement for **31 Mar 2026** (or nearest preceding trading day) showing exact trading `Low` and `High` *(not a `.gov.in` PDF)* |
| **`RBI-OI-MD` / `RBI-LRS-9R` / `RBI-COMP-MD`** | RBI FEMA Master Directions (Overseas Investment, LRS, FEMA 9(R), Compounding / PRAVAAH) | `https://www.rbi.org.in` -> **Notifications** -> **Master Directions** -> **Foreign Exchange Management** (`Overseas Investment`, `Liberalised Remittance Scheme`, `Compounding of Contraventions`) & `https://pravaah.rbi.org.in` |

---

## 3. FAST-DS Topic-to-Rule & FAQ Lookup Map (Jump Directly Inside Fetched/Attached PDFs)

| Topic / Edge Case | Target Doc ID | Exact Rule / Question # |
|---|---|---|
| Core legal rules, valuation methods (Rule 3), caps (Rule 4-5), 20% tolerance (Rule 5(2)), Forms 1-4, DSC/EVC (Rule 9) | `FASTDS-NOTIF-114` | Rules 1-9 & Appended Forms |
| Eligibility, Cat A vs. Cat B definitions, INR 1 Cr / INR 5 Cr limits, valuation basics, bank account deposit rule, quoted shares | `FASTDS-FAQ-1` | Q1-Q30 (esp. Q15-19, Q25) |
| Anti-double-counting (Q34), Form 1-4 filing steps, payment windows, interest, confidentiality, immunity, voiding | `FASTDS-FAQ-1` | Q31-Q50 (esp. Q34, Q36) |
| Partial declarations (Q53-54), RBI FX rate INR 94.6543 (Q55), joint accounts & signing authority (Q56-61), passport/RNOR proof (Q63), concluded vs. pending BMA (Q64-65), BMA comparison (Q66), INR 20L proviso (Q67), AY 2026-27 revision (Q68), Cat A/B overlap (Q69), mixed-source cliff (Q70), combined Form 1 (Q71), reinvestment (Q72), fractional shares (Q73), scrutiny & ITA 1961 Sec 138 sharing (Q74-75) | `FASTDS-FAQ-2` | Q51-Q75 |
| Rule 5(2) 20% safe harbour & bank/property scope (Q76-78), indexed cost finality & CII=380 typo (Q79, Q80, Q92), gift/inheritance donor cost (Q80), loan to NR (Q81), single INR 1L fee across assets/years (Q82-83), ONE Form 1 / no post-Form-2 revision (Q84-86), zero FTC in Cat A (Q87), search/survey (Q88), pending BMA pre-order payment (Q89), entities/legal heirs (Q90), no payment stay on Form 2 grievance (Q91), pre-2001 base cost (Q92), single entry with earliest FY (Q93) | `FASTDS-FAQ-2` | Q76-Q93 |
| Challan ITNS 289 Major/Minor heads (`0021`/`116` non-corp, `0020`/`115` corp), AY `2026-27` lock, wrong minor head non-refundable/non-correctable (Q13) | `ITNS-289-FAQ` | Q1-Q15 (esp. Q2, Q13, Q14) |

---

## 4. Local Cache Schema & Compliance Rules (`./official_refs_cache.md`)

- **Local-Folder Mode ONLY (strictly user CWD, never skill/plugin dir):**
  - **Cache ITD / CBDT docs ONLY** (`incometaxindia.gov.in` / `incometax.gov.in` / user-downloaded PDFs). **Never cache full `rbi.org.in`, `icai.org`, `fbil.org.in`, `sbi.co.in`, or third-party pages** (read live & log factual rates, circular #s, & dates in `review_state.md`).
  - Start `./official_refs_cache.md` with exact header:
    ```markdown
    # Local Private Official Reference Cache (Personal Research Only)
    > Source: Income Tax Department / CBDT, Ministry of Finance, Government of India.
    > Local private research cache only (Sec 52(1)(a)(i), Copyright Act, 1957 & ITD Copyright Policy).
    > Do NOT redistribute, publish, commit to Git, or upload to any tax portal. Delete during final cleanup.
    ```
  - Store **compact verified clauses** (no 200 KB dumps): Doc ID, official URL, `Verified On: YYYY-MM-DD`, method (`web_search`/`direct_fetch`/`user_supplied_pdf`), & active clauses (errata like `CII = 376 vs. 380` in `[Analysis Note]`).
  - **Freshness TTL:** Reuse same date (`Verified On == today`). On a later date (or pre-31 Dec 2026 / 31 Mar 2027), run 1 quick search for newer circulars/extensions first.
- **Chat-Only Mode:** User attaches 1-3 downloaded official PDFs, printed HTML pages, or bank FX/exchange proofs **once** -> log `Official Docs Loaded: [DOC_ID (user proof, YYYY-MM-DD)]` in `Review State Snapshot`.

---

## 5. Offline PDF & Portal Upload Troubleshooting (Opt-In Offer #3)

Offline checks only (**NEVER** suggest online unlock/merge sites):
1. **Password vs. AES Lock:** Separate open password (keep untouched original separate) vs. AES edit/copy lock (opens without password yet blocks merging).
2. **Stray Wrapper Bytes Before `%PDF-`:** Portal downloads sometimes prepend stray bytes failing validators -> re-download fresh rather than tampering.
3. **Broken `xref` / Signatures:** Merging or re-printing inflates size & breaks DSC/`xref` -> upload **untouched original PDFs**.
4. **Strict Filenames:** Short alphanumeric names only on BOTH outer ZIP/PDF & inner ZIP files (e.g., `Form16FY25.pdf`).
5. **Size Limits & Bundling:** Form 67 limit is **5 MB** (check live Form 1 limit on `incometax.gov.in`). Bundle multiple untouched originals using OS zip tool.

---

## 6. Quiet Privacy, Running State Fields & Crisp 1-Page CA Handoff Template (Zero PII)

- **Quiet Privacy & Canonical Zero-PII List:** **Never nag to redact.** Keep personal IDs out of chat, `./review_state.md`, walkthrough, 1-Page CA Handoff, & web searches: names (self/family/nominee), PAN, Aadhaar, passport #, DOB, foreign Tax IDs, TAN/Emp/Demat/UAN/EPF/PPF/PRAN, full bank/broker account #s (last 4 only, `****4821`, except opt-in CSV per Sec 8), IFSC/SWIFT/IBAN, phone, email, address/PIN, logins, Ack #/DIN, passwords (`PAN+DOB`), OTPs, & DSC PINs. Flag once quietly ONLY on literal unmasked Aadhaar or pasted password/OTP/DSC PIN (advise rotating).
- **Silent Running State (`./review_state.md` in CWD, or chat `Review State Snapshot` post-major batches - never during Checks 1-7, exempt from Mode 2 cap, no `...`, checkpoint >35 rows):**
  **Stale-state guard:** Verify masked handle & scope match before reusing, else overwrite fresh. Record silently (zero PII): `freshness_checked`, Checks 1-7 + Tax/FEMA move dates, files received (name, AY/FY/CY, orig/rev), ITR profile (`total_income`, `tax_regime`, `marginal_slab`, `surcharge_tier`, `Schedule AL` > INR 1 Cr), source-traced figures (file/page/tab, ISO dates `YYYY-MM-DD`, CY/FY tag, FX rate/date/source `Verified SBI TTBR` / `Verified RBI Ref Rate` / `Provisional Proxy - CA must verify`, lot status, tag), `Superseded` corrections, `Official Docs Loaded`, & open gaps. Re-read before totals.
- **Crisp 1-Page CA Handoff (Opt-In Offer #5 - executive & tight, zero fluff, zero PII):** (1) Residency & FEMA move dates, (2) Verified Assets & Income Register (Schedule FA `A1-G` & FAST-DS `A1-A6`/`I1` w/ sources, ISO dates, FX), (3) Option Cost & Risk Table (include `CII = 376` vs. `380` sensitivity ONLY near INR 1 Cr / 5 Cr cliff), (4) FEMA Status (`Green`/`Amber`/`Red` + triggers), (5) 5-8 crisp bullets (open judgment calls, Tier 2 sign-offs, citations) + exact Mode 3 footer once.

---

## 7. Cost-Balanced Holistic Silent Pre-Final Critic Gate (Before Every Mode 3 Final Analysis, Early Exit, Revised Totals, or Draft Schedule FA CSV)

Run **completely silently** right before any Mode 3 Final Analysis, clean/skip early exit, revised totals, or Draft Schedule FA CSV (never mid-chat, never print internal critic chatter).

### 1. Holistic End-to-End Review & Textbook Official Grounding
- Validate the **entire case holistically** across all years, findings, math, statutory arguments, option comparisons, & tradeoffs together (residency, Schedule FA, Form 67/44, BMA 2015, FAST-DS Cat A/B cliffs, ITR-U bars, FEMA) grounded strictly in **enacted Acts (ITA 1961, ITA 2025, BMA 2015, FA 2026 Ch. IV, FEMA 1999), notified Rules (Notif. 114/2026), CBDT FAQs/circulars, & RBI Master Directions**.

### 2. Adaptive Cost-vs-Accuracy Tiering
- **Low-Complexity Tier (1 silent holistic check):** ONLY verified clean early exits: pure NR every year (verified non-deemed-RNOR u/s `6(1A)` / `ITA 2025 Sec 6(4)`, non-PIO `60+365`, zero prior ROR years, zero India-workday RSUs, zero NRO breach), verified unexercised-only options (post-Checks 4-7, zero active foreign broker `Table A2`, zero `§83(b)`/cashless/foreign-bank payout), All-No Checks 3-7, or zero omissions confirmed across every ROR year w/ zero FEMA exposure. **NEVER treat RNOR as a clean early exit** (returning NRIs are Day-1 FEMA PRIIs w/ NRE interest taxability, `Sec 6(4)` commingling, `Part A-Gen`, & first-ROR `Form 10-EE`/`Form 40` cutoffs). Verify dates, day counts, blind spots, & Mode 3 skip warning in 1 pass.
- **High-Stakes / Substantive Tier (2 independent expert critics):** Mandatory for ALL returning-NRI/RNOR reviews, omissions, Schedule FA/Form 67/44 gaps, Draft Schedule FA CSVs, FAST-DS Cat A/B/Form 1/ITNS 289, CII/cliffs, reverse flips, joint/signing accounts, ITR-U, Route `(a)` post-Form-1 reviews, or FEMA Amber/Red exposure:
  - **Subagents available:** Spawn **2 parallel read-only fresh-context critics**, passing ONLY masked `./review_state.md`, `./official_refs_cache.md`, draft analysis, & masked CSV copy (inheriting `SKILL.md` Sec 1-4).
  - **No subagents (browser AI):** Run both critic roles silently as 2 separate passes w/ fresh raw-row code recompute.

### 3. The 2 Expert Critic Rubrics (`PASS` / `FAIL`)
- **Critic 1 - Holistic Tax, BMA, FAST-DS, FEMA & Official-Doc Critic:** (1) Verify full summary, findings, arguments, options, & tradeoffs against statutes, Notif. 114/2026, FAQs, & RBI rules: non-audit scope, Tax vs. FEMA dates, CY/FY splits, foreign dual-reporting (head + FSI/TR), **both** FEMA Red-Flag stop & active statutory notice stop (excl. routine NUDGE/CRS alerts) pre-Form 1/walkthrough/CSV, clean/skip Mode 3 blind-spot warnings, & Sec 8 5-gate Offer #6 suppression. (2) Verify FAST-DS vs. ITR-U + Form 67 legality (`Sec 139(8A)` 1st/3rd Proviso bars, zero BMA immunity), pre- & post-Oct-2024 INR 20L/5L caveat (`Q67`), `Q70` mixed-source cliff, closed bank `Rule 3(2)`, `Q84`/`Q89`/`Q91`, `ITNS 289` non-refundability, `FA 2026 Sec 134(3)` voiding, & TY 2026-27 `Form 44` CA cert. (3) Verify every asset/date/share/amount traces to `./review_state.md` (never concluding "no past omissions" without reviewing prior ROR ITRs).
- **Critic 2 - Holistic Math, Completeness & Privacy/Clarity Critic:** (1) Recompute all 6 gates **from scratch from raw logged rows**: (a) zero `Missing doc`/`Unverified`/`Provisional Proxy` in final Form 1, Offer #6 walkthrough figures/heads, or CSV, (b) ISO CY/FY splits (incl. Jan-Mar 2026), (c) share continuity (`open + vests + buys + DRIP - sales = close`), (d) `CII = 376` (NOT `380`, check sensitivity at `380` near 1 Cr/5 Cr cliffs), (e) redeposits excluded & `Rule 3(3)` anti-double-counting, (f) exact FX source/date tags (Schedule FA event-date SBI TTBR vs. Rule 115 income vs. RBI `INR 94.6543`), matching option tables & narrative. (2) Verify zero Sec 4.2 PII leaks (zero Aadhaar/PAN/passport/DIN/DOB/secrets anywhere), zero CSV formula-injection/unstripped commas/newlines, zero option-picking directive, zero SEBI/legal-draft breach, zero em dashes/semicolons, `"Skipped / Not Checked"` line, & exact upgraded Mode 3 footer once.

### 4. Hard `PASS` / `FAIL` Fix Loop (Max 2 Iterations)
- Both critics/passes must return **`PASS`** before emitting Mode 3 Final Analysis, clean/skip exit, or Draft Schedule FA CSV (and pre-disk write of unmasked CSV). Fix defects holistically (max 2 loops), downgrading unresolved gaps transparently (never finalizing Form 1, Offer #6 walkthrough, or CSV unverified).

---

## 8. Latest-UI Portal Steps, Strict-Order Walkthrough & Draft Schedule FA CSV Protocol (Opt-In Offers #1, #4 & #6)

### Latest-UI Grounding Rule (EVERY Portal Walkthrough or Download Guide)
- For **any** portal (`incometax.gov.in`, `incometaxindia.gov.in`, AIS/TIS/26AS, e-Pay Tax / ITNS 289, FAST-DS Form 1/3, Schedule FA CSV import, Form 67/44, or Indian/foreign banks/brokers):
  1. **Always run a live web search first** on official `incometax.gov.in` Help / User Manuals for current UI menu names, buttons, & tabs (never memorized old paths, broker endorsements, or invented login URLs - official root domains only).
  2. If web search is off or live portal Help pages cannot be verified, **tag every unverified click path inline**: **`Verify exact menu label on live incometax.gov.in`**.

### Strict-Order Latest-UI Filing & Payment Walkthrough (Opt-In Offer #6 - Mode 3, 5-Gate, User-Chosen Option Only)
- **5 Hard Gates + Neutrality Rule (Offer & Generate ONLY When ALL Pass - Strictly Hide/Decline Otherwise):** (1) confirmed non-audit individual (never on Tier 1 stops/`UNCONFIRMED`), (2) zero active statutory IT/BMA/FEMA/ED notice (routine NUDGE/CRS alerts stay open), (3) zero RED-tier FEMA stop & zero completed-BMA/PMLA bar, (4) an actual eligible filing/payment applies (never on clean/pure-NR/all-No exits, & post-31-Dec never offer closed Form 1 unless extended), (5) zero `Missing doc`, `Unverified - needs official doc`, or `Provisional Proxy - CA must verify` figures in those steps (flag any pending Tier 2 CA/UDIN `Form 44`, Merchant Banker, or valuer report in Step 0 as `[STOP: OBTAIN PRESCRIBED PROFESSIONAL CERTIFICATE FIRST - DO NOT SUBMIT WITHOUT UDIN/REPORT]`), AND **never pick an option for the user** - generate steps ONLY for the lawful option(s) the user chooses to review w/ CA or Advocate.
- **Proactive 1-Line Prompt (End of Mode 3 Final Analysis, Above Footer):** *"Want a step-by-step guide for the latest `incometax.gov.in` UI (in exact filing and payment order) for the option you pick to review with your CA or Advocate?"*
- **Zero-PII CA/Advocate-Shareable Checklist (Cross-Check Figures Against `./review_state.md` First):** Label **`Draft Portal Navigation & Filing-Order Checklist (For Taxpayer / CA / Advocate Review Only - Not Official Filing Signoff)`** w/ zero-PII header (Selected Option, Date-Gate Status, Confirmed Non-Audit Status, Active AY/TY & Deadlines, Live-UI Checked Date), masking Sec 4.2 PII & omitting credentials:
  1. **Step 0 - Hard-Stop, Tier 2 Cert & CA/Advocate Sign-Off Gate:** Confirm zero RED-tier FEMA stop, CA/Advocate sign-off obtained, untouched originals ready, & any Tier 2 cert (`Form 44` >= INR 1L CA/UDIN, Merchant Banker FMV, valuer report) completed first.
  2. **Step 1 - Pre-ITR Forms FIRST (Strictly Before ITR):** File **`Form 67`** (AY 2026-27, 5 MB OS ZIP of untouched originals, short alphanumeric names, signed `Rule 128(8)(ii)(c)` statement, zero dummy TINs) or **`Form 44`** (TY 2026-27+, CA/UDIN check >= INR 1L) **BEFORE** ITR so CPC 143(1) does not auto-disallow FTC. File **`Form 10-EE`** / **`Form 40`** pre-ITR only for eligible US/UK/Canada retirement accounts in first ROR year on/before original due date.
  3. **Step 2 - Regularise Current Year (`AY 2026-27` `ITR-2`/Non-Audit `ITR-3`) FIRST (`Q68`, Before Form 1):** Pay any AY 2026-27 tax, Sec 234F fee (by 31 Dec 2026), or **Sec 234-I** fee (`INR 1,000`/`INR 5,000`, 1 Jan to 31 Mar 2027) via `e-Pay Tax` (`Major 0021`, `Minor 300`, `AY 2026-27`) first & key BSR/serial/date in ITR. Report foreign income in **BOTH** head schedules AND `Schedule FSI`/`TR`, fill CY 2025 `Schedule FA` (**import Draft Schedule FA CSV BEFORE manual edits since import overwrites rows**), update `Part A-Gen` & `Schedule AL` (> INR 1 Cr), inspect Draft Preview, submit, & **e-Verify within 30 days**. *(CA-advised `ITR-U u/s 139(8A)` w/ zero 1st/3rd Proviso bars: Form 67 on/before ITR-U, pay Sec 140B first, submit, e-Verify, ZERO BMA immunity.)*
  4. **Step 3 - FAST-DS 2026 `Form 1` (Only If Selected & Open):** Pre-click warning (**irreversible post-Form 2, zero FEMA/PMLA/FCRA immunity, do NOT pay on 31 Dec**). Live-search `e-File -> Income Tax Forms -> File Income Tax Forms -> Forms as per other Acts -> Form 1 of FAST-DS 2026`. File **ONE consolidated Form 1** across all eligible years & Cat A/B (`Q71`, `Q84`), single entry per asset w/ earliest Indian FY (`Q93`) in `A1`-`A6`/`I1` (`CII = 376`, RBI `INR 94.6543`, `Rule 3(3)` anti-double-counting). Attach untouched originals (tax-paid proofs, **passport for NR years Note 3 + RNOR proofs Q63**, valuer report if Rule 5(2), plain OS ZIP). Every resident joint holder files separately (`Q57`-`Q58`), verify DSC/EVC (`Rule 9(1)(i)`), review preview w/ CA, & submit.
  5. **Step 4 - Post-Form-1 (`Form 2` -> `ITNS 289` -> `Form 3` -> `Form 4`):** Receive `Form 2` (within 1 month of Form 1 month-end, grievance does not pause payment per `Q91`). Pay via **`e-Pay Tax -> Income-tax Act, 1961 -> FAST-DS 2026 (ITNS 289)`** ONLY post-Form 2 - **pre-pay warning: Non-Corporate PAN MUST verify Major `0021`, Minor `116`, AY `2026-27` (locked) because wrong Minor Heads are non-correctable & non-refundable (`FA 2026 Sec 138`, `ITNS 289 Q13`)**. Finish full payment + file **`Form 3`** within 2 months interest-free from Form 2 receipt month-end (+ up to 2 extra months at 1%/month simple interest, else void w/ zero refund), & archive **`Form 4`**.
  6. **Step 5 - Separate Parallel AMBER FEMA Reminder (Never Mixed Into IT Portal):** Regularise AMBER breaches (< INR 1 Cr delayed repatriation, unconverted NRE, < INR 1 Cr EOR equity/insurance) via AD bank (purpose code + **e-FIRA/FIRC** or NRE redesignation) & consult a **FEMA specialist** on RBI **PRAVAAH** compounding (never DIY petition). End w/ exact Mode 3 footer once.

### Draft Schedule FA CSV Working Sheet (Opt-In Offer #4 - Confirmed Non-Audit ROR Only)
Generate ONLY when **all 4 gates pass**: (a) non-audit confirmed, (b) **ROR** w/ active Schedule FA rows to file/revise, (c) **ZERO RED-tier FEMA stop** (`rules-fema-crossborder.md` Sec 5) & **ZERO active statutory IT/BMA/FEMA/ED notice** (routine NUDGE/CRS alerts stay eligible), and (d) user says yes. **(NEVER generate ITR JSON/XML or FAST-DS Form 1 upload files.)**
1. **Verify Tier-1 ITD CSV Schema First (Zero Guesses / Tier-3 Blogs):** Check latest Tier 1 `incometax.gov.in` / `incometaxindia.gov.in` Schedule FA CSV spec **OR** ask user to attach the **blank official Schedule FA CSV template** from their target-year utility. Verify live: supported sub-tables (incl. single-"Nature of amount"-per-row Table A2 quirk), headers/order/formats, & exact internal portal dropdown/enum codes. If unverified, stop & tag `Unverified - needs official ITD CSV template`.
2. **Accuracy, Continuity, FX & Safety Gates:**
   - Reconcile opening lots against **prior-year filed ITR Schedule FA** (request prior ITR / IT computation sheet if unclear).
   - Use **Schedule FA exact event-date SBI TTBR** (acquisition, peak balance, 31 Dec closing - **NEVER** FAST-DS RBI `INR 94.6543` or preceding month-end Rule 115 FX!) & calendar-year Schedule FA income/sale FX per CBDT guide. **Withhold CSV** if ANY FX rate, date, or cell is `Missing doc`, `Unverified - needs official doc`, or `Provisional Proxy - CA must verify`.
   - **Mirroring & Privacy:** Populate Schedule FA-required fields (Tables A1/A2/E account #s, A3/B/D entity details, A4 policies, C property address/ZIP, F trusts, G payers) directly from user uploads when unmasked, OR output `REPLACE_LOCAL_...` placeholders when redacted/missing or requested. **NEVER** include unmasked Aadhaar, PAN, passport #, DIN, DOB, passwords, OTPs, EVC, or DSC PINs anywhere, never send personal accounts/addresses to web search, & keep state/CA Handoff masked.
   - **Sanitize text cells:** Strip embedded commas (`Acme, Inc.` -> `Acme Inc`), replace `\r`/`\n` with spaces, & neutralize **CSV formula-injection leading chars** (`=`, `+`, `-`, `@`, `\t`).
   - **Delivery & Warnings:** Split by supported bucket (`Table A1`, `A2`, `A3`, etc.). Local mode: write `./draft_schedule_fa_<table_name>_<period>.csv` in user CWD **ONLY AFTER Sec 7 Critic Gate returns `PASS`** (never echo raw account #s in chat, never write in skill dir, remind cleanup). Chat-only: inline CSV. Label **`Draft Working CSV Only (Not Official Return File)`**, warn (1) **opening/re-saving in a spreadsheet app mangles `YYYY-MM-DD` dates and long account numbers (`1.23E+15`)**, so use a **plain text editor**, and (2) **importing a CSV on `incometax.gov.in` overwrites existing manual rows in that table**. End w/ exact Mode 3 footer once.
3. **Proactive 1-Line Offer:** *"Want me to generate a draft Schedule FA CSV matched to the latest Income Tax portal template (I will fill account details directly from your uploaded files, or keep them masked as placeholders if you prefer)?"*
