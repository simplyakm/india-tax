# Official Government Sources, Track Routing, FAQ Index, Critic Gate & Schedule FA CSV Protocol

**Verified as of:** 30 December 2026  
**Purpose:** Original MIT-licensed lookup map, runtime cache protocol, silent holistic critic gate, and latest-UI / Draft Schedule FA CSV protocol (zero copied Government text). Use this file to fetch or request **only** the official `.gov.in` / `rbi.org.in` / `fbil.org.in` / `sbi.co.in` documents and exchange/bank proofs required for the taxpayer's active tracks.

---

## 1. Track-to-Official-Document Routing Matrix (Do NOT Over-Fetch!)

| Active Track (Post-Phase 0) | Verify / Ask User For ONLY These Docs (1-3 max) | Do NOT Fetch or Ask For |
|---|---|---|
| **AY 2026-27 Schedule FA + Form 67 ONLY** *(no past omissions)* | `FX-SBI-TTBR` (exact Schedule FA event dates & `Rule 115`/`26`/`128` income/FTC dates) and `ITA-2025-RULES` *(only if TY 2026-27 Form 44 prep)* | **NEVER** ask for Notification 114/2026, FAST-DS FAQs, or ITNS 289 FAQs |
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

- **Local-Folder Mode ONLY (write strictly inside user's CWD, never inside skill/plugin dir):**
  - **Cache ITD / CBDT documents ONLY** (`incometaxindia.gov.in` / `incometax.gov.in` / user-downloaded PDFs). **Never cache full `rbi.org.in`, `icai.org`, `fbil.org.in`, `sbi.co.in`, or third-party web pages** (read them live and record only factual rates, circular numbers, and dates in `review_state.md`).
  - Start `./official_refs_cache.md` with this exact header:
    ```markdown
    # Local Private Official Reference Cache (Personal Research Only)
    > Source: Income Tax Department / CBDT, Ministry of Finance, Government of India.
    > Local private research cache only (Sec 52(1)(a)(i), Copyright Act, 1957 & ITD Copyright Policy).
    > Do NOT redistribute, publish, commit to Git, or upload to any tax portal. Delete during final cleanup.
    ```
  - Store **compact verified clauses** (never raw 200 KB dumps): Doc ID, official URL, `Verified On: YYYY-MM-DD`, retrieval method (`web_search` / `direct_fetch` / `user_supplied_pdf`), and exact active-track clauses (separating any errata notes like `CII = 376 vs. 380` in `[Analysis Note]` lines).
  - **Freshness TTL:** Reuse within the same date (`Verified On == today`). On a later date (or before 31 Dec 2026 / 31 Mar 2027), run 1 quick search for newer circulars/extensions before reusing.
- **Chat-Only Mode:** User attaches the 1-3 downloaded official PDFs, printed HTML pages, or bank FX / exchange proofs **once**, and you log `Official Docs Loaded: [DOC_ID (user proof, YYYY-MM-DD)]` inside `Review State Snapshot` so you never ask for re-uploads.

---

## 5. Offline PDF & Portal Upload Troubleshooting (Opt-In Offer #3)

Walk through offline checks only (**NEVER** suggest online "unlock PDF" or "merge PDF" websites):
1. **Password vs. AES Permission Lock:** Separate an open password (ask issuer for an unprotected copy if available, keeping the untouched original separate for portal uploads) from an AES owner/copy/edit lock (opens with no password yet blocks merging/editing).
2. **Stray Wrapper Bytes Before `%PDF-`:** Portal downloads occasionally prepend stray bytes that fail strict validators. Advise re-downloading a fresh copy directly from the issuer rather than tampering with the file.
3. **Broken `xref` Tables or Altered Signatures:** Merging or re-printing PDFs inflates file size and breaks digital signatures / `xref` tables. Always upload **untouched original PDFs**.
4. **Strict Filenames:** Remove spaces, underscores, and special characters from BOTH the outer ZIP/PDF filename and every inner filename inside a ZIP (use short alphanumeric names only, e.g., `Form16FY25.pdf`).
5. **Portal Size Limits & Bundling:** Form 67 attachment limit is **5 MB** (check live Form 1 limit on `incometax.gov.in`). For multiple proofs, bundle untouched original PDFs using the built-in OS zip tool.

---

## 6. Quiet Privacy, Running State Fields & Crisp 1-Page CA Handoff Template (Zero PII)

- **Quiet Privacy & Canonical Zero-PII List:** **Never nag the user to redact files.** Silently keep all personal identifiers out of chat replies, `./review_state.md`, the 1-Page CA Handoff, and web searches: names (self/family/nominee), PAN, Aadhaar, passport #, DOB, foreign Tax IDs, TAN/Emp/Demat/UAN/EPF/PPF/PRAN, full bank/broker account #s (last 4 digits only, `****4821`, except user-requested Schedule FA CSV per Sec 8), IFSC/SWIFT/IBAN, phone, email, address/PIN, logins, Ack #/DIN, passwords (`PAN+DOB`), OTPs, and DSC PINs. Flag **once quietly ONLY** on literal unmasked Aadhaar or pasted password/OTP/DSC PIN (advise rotating passwords/OTPs).
- **Silent Running State (`./review_state.md` in user CWD, or compact chat-only `Review State Snapshot` after major doc batches - never during Checks 1-7, exempt from Mode 2's 6-10 line body cap, never elide with `...`, checkpoint >35 rows):**
  **Stale-state guard:** Before reusing an existing `./review_state.md` in CWD, verify that the masked taxpayer handle and scope match the current session, else overwrite fresh. Record silently (zero PII): `freshness_checked`, Checks 1-7 + Tax/FEMA move dates, files received (name, AY/FY/CY, original/revised, confirmed), ITR profile (`total_income`, `tax_regime` Old/New, `marginal_slab`, `surcharge_tier`, `Schedule AL` > INR 1 Cr), source-traced figures (file/page/tab, ISO dates `YYYY-MM-DD`, CY/FY tag, FX rate + date + source `Verified SBI TTBR` / `Verified RBI Ref Rate` / `Provisional Proxy - CA must verify`, lot status, tag `Verified` / `Missing doc` / `Unverified - needs official doc`), `Superseded` corrections, `Official Docs Loaded`, and open gaps. Re-read before final totals/verdict, and never quote from memory.
- **Crisp 1-Page CA Handoff Summary (Opt-In Offer #5 - ONLY if user says yes, executive & tight, zero fluff or textbook law lectures, zero PII):**
  1. **Residency & Move Dates:** Indian tax residency by year + exact FEMA move date(s) if applicable.
  2. **Verified Assets & Income Register:** Schedule FA (`A1-G`) & FAST-DS (`A1-A6`, `I1`) buckets with file/page sources, ISO dates, and FX rates/sources.
  3. **Option Cost & Risk Table:** Only applicable options with exact INR/USD cost, protection, and tradeoffs (include `CII = 376` vs. `380` sensitivity ONLY if unquoted shares near INR 1 Cr / 5 Cr cliff).
  4. **FEMA Status:** `Green` / `Amber` / `Red` with exact trigger(s) if Amber/Red.
  5. **Open Judgment Calls, Tier 2 Sign-Offs & Citations:** 5-8 crisp bullets max strictly relevant to this taxpayer's actual gaps + mandatory 1-line verification footer.

---

## 7. Cost-Balanced Holistic Silent Pre-Final Critic Gate (Before Every Mode 3 Final Analysis, Revised Totals, or Draft Schedule FA CSV)

Run this gate **completely silently** right before outputting any Mode 3 Final Analysis, revised option/Form 1 totals, or Draft Schedule FA CSV (never run mid-chat during intake or doc batches, and never print internal critic chatter to the user).

### 1. Core Mandate: Holistic End-to-End Review & Textbook Official Grounding
- **Never review in isolated pieces:** Every critic must validate the **entire case holistically** across all years, findings, calculations, statutory arguments, option comparisons, and tradeoffs together (residency, Schedule FA, Form 67/44, BMA 2015, FAST-DS 2026 Cat A/Cat B cliffs, ITR-U bars, and FEMA interaction) so no cross-year or cross-statute contradiction slips through.
- **Textbook statutory accuracy & official grounding:** Every rule, argument, valuation, immunity claim, and tradeoff must reflect accurate statutory interpretation grounded strictly in **enacted Acts (ITA 1961, ITA 2025, BMA 2015, FA 2026 Ch. IV, FEMA 1999), notified Rules (incl. Notif. 114/2026), official CBDT FAQs/circulars, and RBI Master Directions** (never loose paraphrases, forum myths, or partial readings of a proviso).

### 2. Adaptive Cost-vs-Accuracy Tiering
- **Low-Complexity Tier (1 silent holistic check - saves cost & latency):** Use ONLY for clean early exits (pure NRI/RNOR every year, unexercised ESOP options only, or zero omissions confirmed across every year with zero FEMA exposure). Verify residency/move dates, day counts, and scope holistically in 1 pass before outputting.
- **High-Stakes / Substantive Tier (2 independent expert critics - maximum accuracy):** Mandatory for ALL substantive multi-year reviews with omissions, Schedule FA/Form 67/Form 44 gaps, Draft Schedule FA CSVs, FAST-DS Cat A/Cat B/Form 1/ITNS 289 valuations, CII/cliff checks, reverse-flipped startup ESOPs, joint/signing accounts, ITR-U comparisons, or FEMA Amber/Red exposure:
  - **Where subagents are available (agentic desktop/CLI tools):** Spawn **2 independent read-only fresh-context expert critic subagents in parallel**, passing ONLY masked `./review_state.md`, `./official_refs_cache.md` (if present), and the complete draft final analysis (plus a masked-ID copy of any draft Schedule FA CSV so subagents audit headers, dates, FX, math, commas, and formula-injection without seeing raw personal identifiers). Both subagents inherit ALL `SKILL.md` Sec 1-4 boundaries (strictly read-only, zero file writes, zero web mutations, zero raw unmasked PII).
  - **Where subagents are NOT available (browser AI chats):** Run the exact same 2 holistic expert critic roles silently as two separate structured passes in internal reasoning, forcing a fresh raw-row Python/step-by-step recomputation (never copying earlier subtotals).

### 3. The 2 Respective Expert Critic Rubrics (Strict `PASS` / `FAIL`)
- **Expert Critic 1 - Holistic Indian Tax, BMA, FAST-DS, FEMA & Official-Documentation Critic:**
  1. **Holistic statutory & notification grounding:** Verify the full summary, every finding, every legal argument, every option, and every tradeoff holistically against enacted statutes, Notification 114/2026, official CBDT FAQs, and RBI FEMA rules: non-audit scope (`rules-tax-bma-fastds.md` Sec 0), Tax vs. FEMA residency/move dates, CY vs. FY splits, foreign dual-reporting (head schedule + Schedule FSI/TR), and **both** FEMA Red-Flag HARD STOP (`rules-fema-crossborder.md` Sec 5) **and** active statutory IT/BMA/FEMA/ED notice HARD STOP (`rules-tax-bma-fastds.md` Sec 0 Tier 2 item 5, excluding routine informational NUDGE/CRS SMS/emails) pre-Form 1 and pre-CSV.
  2. **Accurate statutory interpretation of traps & provisos:** Confirm exact application of FAST-DS vs. ITR-U + Form 67 legality (`Sec 139(8A)` 1st/3rd Proviso bars, zero BMA immunity), pre-Oct-2024 INR 20L/5L caveat, `Q70` mixed-source cliff, closed bank `Rule 3(2)`, `Q84`/`Q89`/`Q91`, `ITNS 289` non-refundability, `FA 2026 Sec 134(3)` voiding, and TY 2026-27 `ITA 2025`/`Form 44` Tier 2 CA cert.
  3. **Document grounding check:** Every stated asset, date, share count, and INR/USD amount traces to a logged file/page/tab in `./review_state.md` (zero misread PDF figures, skipped tabs, or invented rates/FAQs).
- **Expert Critic 2 - Holistic Independent Math, Completeness & Privacy/Clarity Critic:**
  1. **End-to-end raw-row recomputation (all 6 pass/fail gates from scratch from raw logged rows in code/steps):** (a) zero `Missing doc` / `Unverified - needs official doc` / `Provisional Proxy - CA must verify` in final Form 1 totals or Draft Schedule FA CSV, (b) ISO-date CY/FY splits exact (including Jan-Mar 2026 split clock), (c) shares reconciled (`open + vests + buys + DRIP - sales = close`), (d) `CII = 376` (`Notif. 70/2025`, NOT FAQ `380`, sensitivity checked at `380` near INR 1 Cr / 5 Cr cliffs), (e) bank redeposits excluded and `Rule 3(3)` anti-double-counting applied, (f) every FX rate tagged with exact date and source (Schedule FA event-date SBI TTBR vs. Rule 115 income SBI TTBR vs. FAST-DS RBI `INR 94.6543` never mixed), and all option cost/tradeoff tables reconcile internally with the narrative.
  2. **Privacy, wording & anti-fatigue check:** Zero `SKILL.md` Sec 4.2 PII leaks in chat, state, or CA Handoff (and zero Aadhaar/PAN/passport/DIN/DOB/secrets anywhere including CSV, while honoring Sec 8 user-doc mirroring or masking choice in the CSV), zero CSV formula-injection characters (incl. leading tabs), unstripped commas, or embedded newlines, zero directive choosing an option for the user, zero SEBI buy/sell/hold advice, zero legal notice/compounding drafts, zero em dashes or semicolons, crisp user-first tone, and exact 1-line verification footer present once.

### 4. Hard `PASS` / `FAIL` Fix Loop (Cost-Bounded: Max 2 Iterations)
- Both critics (or both silent passes) must return **`PASS`** before emitting the Mode 3 Final Analysis or Draft Schedule FA CSV (and before writing any unmasked local CSV to disk).
- If either returns **`FAIL`**, silently fix every verified defect holistically across state and draft, then re-verify (capped at **2 fix iterations** to protect cost and latency).
- Any defect still unresolved after 2 iterations or lacking source proof MUST NEVER be hidden or guessed - downgrade it transparently to `Missing doc`, `Unverified - needs official doc`, or `Confirm with CA` (and never finalize Form 1 totals or CSV unverified).

---

## 8. Latest-UI Portal Steps & Draft Schedule FA CSV Working-Sheet Protocol (Opt-In Offers #1 & #4)

### Latest-UI Grounding Rule (Applies to EVERY Portal Walkthrough or Download Guide)
- Whenever providing click-by-click steps for **any** portal (`incometax.gov.in`, `incometaxindia.gov.in`, AIS/TIS/26AS, e-Pay Tax / ITNS 289, FAST-DS Form 1/3, Schedule FA CSV import, Form 67/44, or Indian/foreign banks, brokers, and equity portals):
  1. **Always run a live web search first** for the **latest current UI menu names, button labels, and tab layout** of that specific portal (never reuse stale memorized menu paths, never endorse specific brokers, and never invent login URLs - cite official root domains only).
  2. If web search is off or live UI docs cannot be verified, state clearly: *"Exact menu labels on the live portal may vary slightly."*

### Draft Schedule FA CSV Working Sheet (Opt-In Offer #4 - Confirmed Non-Audit ROR Only)
Generate ONLY when **all 4 gates pass**: (a) non-audit status is confirmed, (b) taxpayer is **ROR** with active Schedule FA rows to file or revise (e.g., AY 2026-27 Revised ITR or TY 2026-27 ITR), (c) **ZERO active RED-tier FEMA HARD STOP** (`rules-fema-crossborder.md` Sec 5) **and ZERO active statutory IT/BMA/FEMA/ED notice** (`rules-tax-bma-fastds.md` Sec 0 Tier 2 item 5 - routine informational ITD NUDGE/CRS awareness SMS or emails are NOT statutory notices and stay eligible), and (d) the user explicitly says yes. **(NEVER generate ITR JSON/XML or FAST-DS Form 1 upload files.)**
1. **Verify Exact Latest Tier-1 ITD CSV Schema First (ZERO Guessed Headers or Tier-3 Blogs):**
   - Check the **latest official Tier 1 ITD (`incometax.gov.in` / `incometaxindia.gov.in`) Schedule FA CSV specification** for the target AY/TY - **OR** (gold standard, zero schema drift) ask the user to download and attach the **blank official Schedule FA CSV template** directly from their target-year ITR utility on `incometax.gov.in` (using latest-UI clicks). **NEVER** rely on Tier 3 blogs for CSV headers.
   - Verify live: (i) **which Schedule FA sub-tables currently support CSV import** in that year's utility (plus any single-"Nature of amount"-per-row Table A2 quirk), (ii) exact column headers, column order, date format, decimal/integer format, and (iii) **exact internal portal dropdown/enum codes** (e.g., numeric country codes, internal ownership/status codes rather than visible UI labels).
   - If the exact target-year ITD CSV schema cannot be verified from Tier 1 sources and the user has not attached the blank template, **stop and tag `Unverified - needs official ITD CSV template`** rather than guessing columns.
2. **Strict Accuracy, Continuity, FX & Safety Gates:**
   - Cross-check opening holdings/accounts against **prior-year filed ITR Schedule FA** (requesting the prior-year ITR PDF / IT computation sheet whenever continuity is in doubt).
   - Verify every asset valuation uses **Schedule FA exact event-date SBI TTBR** (acquisition date, peak balance date, and 31 Dec closing date per CBDT Schedule FA instructions - **NEVER** FAST-DS RBI `INR 94.6543` and **NEVER** preceding month-end Rule 115 income FX rates!), and verify Schedule FA calendar-year gross income/sale-proceeds columns follow Schedule FA's calendar-year SBI TTBR instruction (which legitimately creates an Expected FX variance against Schedule OS/CG/FSI).
   - **Withhold/pause CSV generation** (do NOT emit partial or placeholder rows) if ANY FX rate, date, or amount is `Missing doc`, `Unverified - needs official doc`, or `Provisional Proxy - CA must verify`. Every numeric cell must be `Verified`.
   - **User-Doc Mirroring & Strict Privacy Boundary in CSV:**
     - **Mirror unmasked Schedule FA fields when present in user uploads:** Populate Schedule FA-required fields (foreign bank/broker/signing-authority account numbers in Tables A1/A2/E, foreign equity/entity/other asset details in Tables A3/B/D, foreign insurance contract/policy details in Table A4, foreign property street address/ZIP in Table C, trust/trustee/settlor/beneficiary names & addresses in Table F, or payer details in Table G) directly from the user's uploaded files when the user left them unmasked, OR output `REPLACE_LOCAL_...` placeholders whenever those fields were redacted/missing in the uploads OR the user asks to keep them masked.
     - **Hard exclusions (NEVER anywhere):** Never include unmasked Aadhaar, PAN, passport #, DIN, DOB, passwords, OTPs, EVC, or DSC PINs in any CSV, chat reply, state file, or search query, never send personal account numbers or addresses to web search, and keep `./review_state.md` and the 1-page CA Handoff masked per `SKILL.md` Sec 4.2.
   - **Sanitize text cells:** Strip embedded commas inside foreign entity names or addresses (e.g., `Acme, Inc.` -> `Acme Inc`, since embedded commas break ITD CSV parsing), replace embedded newlines (`\r`/`\n`) with spaces, AND neutralize any **CSV formula-injection leading character** (`=`, `+`, `-`, `@`, or leading tab `\t`) on text fields before emitting a cell.
   - **Mandatory User Warnings & Delivery:** Separate tables cleanly by supported Schedule FA bucket (`Table A1`, `Table A2`, `Table A3`, etc.). In **local-folder mode**, write unmasked draft CSVs directly to `./draft_schedule_fa_<table_name>_<period>.csv` in user CWD **only AFTER the Sec 7 Critic Gate returns `PASS`** (never write unmasked CSVs to disk before read-only critic subagents finish, never echo raw account numbers inline in chat, never write inside the skill dir, and remind to delete the CSV and chat during cleanup especially if unmasked values were included). Use inline CSV output only in chat-only browser mode when local file writes are unavailable. Label strictly **`Draft Working CSV Only (Not Official Return File)`**, warn explicitly that (1) **opening and re-saving the CSV in a spreadsheet app can silently mangle `YYYY-MM-DD` dates and turn long account numbers into scientific notation (`1.23E+15`)**, so inspect or complete any placeholders offline in a **plain text editor** (or format columns as Text first), and (2) **importing a CSV on `incometax.gov.in` overwrites existing manually entered rows in that Schedule FA table**. End with the exact 1-line verification footer once.
3. **Proactive Plain-English Offer When Active:** Whenever a confirmed non-audit ROR user has verified Schedule FA rows to file or revise (and zero RED-tier FEMA hard stop and zero active statutory IT/BMA/FEMA/ED notice - routine informational NUDGE/CRS SMS/emails stay eligible), **explicitly ask them in 1 plain line** in the final analysis (or when Schedule FA figures are ready): *"Want me to generate a draft Schedule FA CSV matched to the latest Income Tax portal template (I will fill account details directly from your uploaded files, or keep them masked as placeholders if you prefer)?"*
