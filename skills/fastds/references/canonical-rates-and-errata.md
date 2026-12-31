# Canonical Statutory Rates, Deadlines, Thresholds & Official Errata (India)

**Verified as of:** 30 December 2026  
**Scope:** Compact numeric checklist of statutory deadlines, thresholds, notified CII integers, and known official errata. Always follow the **Live Official Verification Protocol** (`SKILL.md` Sec 3), and any newer official notification, circular, or extension on `incometaxindia.gov.in`, `incometax.gov.in`, `egazette.gov.in`, or `rbi.org.in` prevails.

---

## 1. Key Statutory Deadlines (IST)

| Item | Statutory Deadline | Key Legal Conditions |
|---|---|---|
| **FAST-DS 2026 Form 1** | **31 Dec 2026** (11:59 PM IST) | Hard deadline under Rule 2(4), Notification No. 114/2026 (unextended as of 30 Dec 2026). Strictly ONE consolidated Form 1, with no additions or revisions once Form 2 issues (Q84). |
| **FAST-DS 2026 Form 2, Payment, Form 3 & Form 4** | **Form 2:** within **1 month** from end of Form 1 month (`Rule 6`)<br>**Payment & Form 3:** **2 months** interest-free from end of **Form 2 receipt month**, plus **2 extra months** at 1%/month (or part) simple interest<br>**Form 4:** within **1 month** from end of Form 3 month (`Rule 8`) | Example: Dec 2026 Form 1 -> Form 2 due by **31 Jan 2027** -> interest-free payment by **31 Mar 2027**, 4-month voiding outer limit **31 May 2027**. Paid via **Challan ITNS 289** (AY 2026-27 pre-filled, **part payments permitted** before Form 3 u/r 7). Void if full payment + Form 3 not completed within the 4-month window. Non-refundable (**FA 2026 Sec 138**). Grievance on Form 2 does NOT stay payment (Q91). |
| **AY 2026-27 Belated ITR (u/s 139(4))** | **31 Dec 2026** | Late fee u/s 234F + interest u/s 234A/B/C. Locks taxpayer into New Tax Regime (Sec 115BAC(1A)) and forfeits capital/business loss carry-forward. |
| **AY 2026-27 Free Revised ITR (u/s 139(5))** | **31 Dec 2026** | Free revision if an original/belated return was filed. E-verify within 30 days. |
| **AY 2026-27 Paid Revised ITR (u/s 139(5) + Sec 234-I)** | **1 Jan 2027 to 31 Mar 2027** | Fee u/s 234-I: **INR 1,000** (total income <= INR 5 lakh, including INR 0 income) or **INR 5,000** (> INR 5 lakh), unless regular assessment finishes earlier (143(1) intimation is not an assessment). |
| **AY 2026-27 Form 67 (FTC)** | **31 Mar 2027** | Allowed u/r 128(9) if ITR was filed within the original or belated window u/s 139(1) or 139(4) (i.e., by 31 Dec 2026), or on/before ITR-U for newly offered income. In practice, file **before** ITR to avoid CPC 143(1) disallowance. |
| **ITR-U (u/s 139(8A) / Sec 263(6))** | **48 months** from end of relevant AY | Additional tax u/s 140B: **25%** (0-12m), **50%** (12-24m), **60%** (24-36m), **70%** (36-48m), plus **+10%** u/s 140B(3A) if filed after a Sec 148 notice. **`Sec 139(8A)` 1st Proviso bar:** CANNOT be filed for nil additional tax (e.g., where Form 67 FTC wipes out Indian tax), refunds, fresh/increased loss returns (FA 2026 permits reducing a prior timely `Sec 139(3)` loss), or Schedule FA-only updates. **3rd Proviso bar:** barred if search/survey/pending proceeding applies (other than post-148 notice per FA 2026) OR AO communicated BMA/PMLA/`Sec 90/90A` (CRS/FATCA) info before filing. Gives **ZERO BMA immunity**. |

---

## 2. FAST-DS 2026 Fixed Valuation & Payment Constants

| Parameter | Official Value | Citation |
|---|---|---|
| **Valuation Date** | **31 March 2026** | Rule 2(1)(e), Notification No. 114/2026 |
| **RBI USD/INR Reference Rate (FAST-DS ONLY)** | **INR 94.6543 per USD** (30 Mar 2026, as RBI published no rate on 31 Mar 2026) | CBDT Supplementary FAQ Q55, Rule 3(4) *(do NOT use for Schedule FA or ITR income)* |
| **Category A (Sec 133 Table Sl. No. 1)** | **60% total** (30% tax + 30% additional amount), strict cap **<= INR 1 Crore** (aggregate undisclosed assets + income), **ZERO FTC / DTAA relief** | Sec 133, Rule 4, Rule 5(1), FAQ Q15, Q17, Q87 |
| **Category B (Sec 133 Table Sl. No. 2)** | **Flat INR 1,00,000 fee** across all eligible assets & years, strict cap **<= INR 5 Crore** (aggregate value of tax-paid / NR-acquired assets omitted from Schedule FA) | Sec 133, Rule 4, Rule 5(1), FAQ Q16, Q19, Q82, Q83 |
| **Independent Ceilings** | Cat A (<= INR 1 Cr) and Cat B (<= INR 5 Cr) are tested **separately** in one consolidated Form 1 | Rule 5(1), Form 1 Part C items 4(iii) & 4(vi), FAQ Q71 |
| **Challan ITNS 289 Heads** | **Non-Corporate PAN:** Major `0021`, Minor `116` \| **Corporate PAN:** Major `0020`, Minor `115` \| **AY:** `2026-27` (system-locked). **Wrong minor head CANNOT be corrected or refunded.** | Official e-Pay Tax ITNS 289 FAQs Q2, Q13, Q14 |
| **20% Safe Harbour Tolerance** | Applies ONLY to recognized-valuer reports (excludes bank accounts, excludes indexed-cost valuation, cannot cure exceeding INR 1 Cr / INR 5 Cr cap) | Rule 5(2), FAQs Q36, Q76-Q79 |

---

## 3. Known Official CBDT Errata & Statutory Discrepancies (MUST CHECK)

> [!CAUTION]
> **ERRATUM #1 - FY 2025-26 CII IS `376`, NOT `380`:**
> CBDT Supplementary FAQs Q79, Q80, and Q92 mistakenly use FY 2025-26 CII = `380` in their worked examples. The legally notified Cost Inflation Index for FY 2025-26 under Section 48 Explanation (v) is **`376`** (**CBDT Notification No. 70/2025** dated 1 July 2025).
> - **Rule:** ALWAYS compute indexed cost of acquisition using **`376`**.
> - **Cliff-edge check:** If an asset's aggregate Category A/B total is close to INR 1 Cr or INR 5 Cr, ALSO check the figure at `380` and escalate to a CA immediately. Always note the official CBDT FAQ typo in the "For your CA" block.

- **Discrepancy #2 - CBDT FAQ Q67 vs. BMA Statute (INR 20 Lakh Proviso):** Statute (BMA Secs 42, 43, 49, 50 eff. 1 Oct 2024) covers **all non-immovable foreign assets <= INR 20 lakh**, whereas CBDT FAQ Q67 erroneously restricts its description to foreign bank accounts only. Before 1 Oct 2024, the proviso covered **only bank accounts <= INR 5 lakh** (not shares/RSUs).
- **Discrepancy #3 - CBDT FAQ Q66 vs. BMA Sec 43:** Statutory text levies INR 10 lakh penalty **per AY**, whereas CBDT Q66 erroneously describes the INR 10 lakh penalty as applying per asset. Flag both when assessing exposure.
- **Discrepancy #4 - Finance Act, 2026 Gazette Cross-Reference Slip:** Enacted Chapter IV contains a numbering typo referencing `sections 116-119` inside Secs 131-138/143 (actually referring to `132-135`, corrected in Notification No. 114/2026).
- **Legal Weight:** CBDT FAQs are non-binding guidance (not statutory orders u/s 142). Finance Act, 2026 and Notification No. 114/2026 legally prevail, though portal validations and AOs often follow FAQs.

---

## 4. Notified Cost Inflation Index (CII) Values (Sec 48 Expl. (v), Base FY 2001-02 = 100)

| Financial Year | CII | Financial Year | CII | Financial Year | CII |
|---|---|---|---|---|---|
| 2001-02 *(Base)* | **100** | 2010-11 | **167** | 2019-20 | **289** |
| 2002-03 | **105** | 2011-12 | **184** | 2020-21 | **301** |
| 2003-04 | **109** | 2012-13 | **200** | 2021-22 | **317** |
| 2004-05 | **113** | 2013-14 | **220** | 2022-23 | **331** |
| 2005-06 | **117** | 2014-15 | **240** | 2023-24 | **348** |
| 2006-07 | **122** | 2015-16 | **254** | 2024-25 | **363** |
| 2007-08 | **129** | 2016-17 | **264** | **2025-26** *(Notif. 70/2025)* | **376** |
| 2008-09 | **137** | 2017-18 | **272** | **2026-27** *(Notif. 85/2026)* | **384** |
| 2009-10 | **148** | 2018-19 | **280** | | |

*For FAST-DS 2026 (valuation date 31 Mar 2026), numerator CII is FY 2025-26 = **376** (never 384, which is TY 2026-27, and never the FAQ typo 380). For pre-01 Apr 2001 acquisitions, base cost = higher of actual cost or 01 Apr 2001 FMV (in foreign currency), denominator CII = 100 (Q92).*

---

## 5. LRS TCS Rates (ITA 1961 Sec 206C(1G) -> ITA 2025 Sec 394(1))

| Remittance Purpose | Up to 31 Mar 2025 (`206C(1G)`) | FY 2025-26 (`206C(1G)`) | From 1 Apr 2026 (`Sec 394(1)` ITA 2025) |
|---|---|---|---|
| **Education via Sec 80E Bank/FI Loan** | 0.5% > INR 7L | **0%** | **0%** |
| **Education (self-funded) & Medical** | 5% > INR 7L | 5% > INR 10L | **2% > INR 10L** |
| **Overseas Tour Program Package (OTPP)** | 5% <= 7L / 20% > 7L | 5% <= 10L / 20% > 10L | **Flat 2%** (no threshold) |
| **Investments (OPI/ODI/Property/FD) & Other LRS (Gifts/Maintenance)** | 20% > INR 7L | **0% <= 10L / 20% > 10L** | **0% <= 10L / 20% > 10L** |

*Threshold is cumulative per PAN across all banks and all LRS purposes in a financial year. Salaried employees can offset LRS TCS against monthly salary TDS using **Form 122** (ITA 2025 Sec 392(4)(a) / Rule 204, merging Form 12B & Form 12BAA from 1 Apr 2026), and TCS certificates are **Form 133** (formerly Form 27D).*

---

## 6. Income-tax Act, 1961 vs. Income-tax Act, 2025 Boundary (Live Since 1 Apr 2026)

- **AY 2026-27 (FY 2025-26) and earlier:** Governed by **Income-tax Act, 1961** & **Income-tax Rules, 1962** (saved under Sec 536 of ITA 2025).
- **TY 2026-27 (1 Apr 2026 to 31 Mar 2027) onwards:** Governed by **Income-tax Act, 2025** & **Income-tax Rules, 2026** (BMA 2015 remains unrenumbered).
- **Key Renumbering Map:**
  - `Form 67 (Rule 128)` -> **`Form 44 (Rule 76)`** *(mandatory CA verification if foreign tax >= INR 1,00,000 or company, mandatory foreign TIN, new **Form 45** for settled disputed foreign tax)*
  - `Form 10-EE (Sec 89A / Rule 21AAA)` -> **`Form 40 (Sec 158 / Rule 74)`** | `Form 16` -> **`Form 130`** | `Form 12BA` -> **`Form 123`** | `Form 26AS` -> **`Form 168`**
  - `Rule 115 & Rule 26 (FX)` -> **`Rule 206 & Rule 207`**
  - `Sec 44AB (Tax Audit)` -> **`Sec 63 (Rule 47, Form 26)`** | `Sec 92E (TP)` -> **`Sec 172 (Form 48)`** | `Sec 115JC (AMT)` -> **`Sec 206 (Form 67)`**
  - `Sec 17(2)(vi)` -> `Sec 17(1)(d)` | `Sec 49(2AA)` -> `Sec 73` | `Sec 112` -> `Sec 197` | `Sec 47(vii)` -> `Sec 70(1)(f)` | `Sec 139(1)/(4)/(5)/(8A)` -> `Sec 263(1)/(4)/(5)/(6)` | `Sec 159 (legal heirs)` -> **`Sec 302`** *(note ITA 2025 `Sec 159` is DTAA relief!)* | `Sec 206C(1G)` -> `Sec 394(1)` | `ITA 1961 Sec 138 (info sharing)` -> `Sec 258` | `Form 15CA/15CB` -> `Form 145/146 (Rule 220)`
  - **Startup ESOP TDS deferral (IMB-certified eligible Indian startups ONLY):** **48 months from end of relevant AY** (`Sec 192(1C)`, allotments up to 31 Mar 2026) -> **60 months from end of relevant TY** (`Sec 392(3)` r/w `Sec 289(3)` ITA 2025, allotments from 1 Apr 2026), which is the same effective **5-year** deferral window (not a 1-year extension, earliest of that date, sale, or leaving the employer, payable within 14 days).
