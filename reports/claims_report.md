# Healthcare Data - claims pipeline report

Generated 2026-12-07 04:24 UTC. All data is synthetic - no real member, patient or plan information.

**9920 claims** in store. Billed $23,850,356, paid $13,505,695, denied 1328 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Billed | Allowed | Paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2025-11 | 18 | $5,840 | $4,755 | $4,019 | 11.1% |
| 2025-12 | 44 | $45,779 | $36,033 | $31,423 | 9.1% |
| 2026-01 | 31 | $69,438 | $54,037 | $43,702 | 0.0% |
| 2026-02 | 32 | $69,848 | $53,159 | $26,265 | 12.5% |
| 2026-03 | 45 | $144,754 | $103,258 | $90,177 | 11.1% |
| 2026-04 | 48 | $109,782 | $90,132 | $76,083 | 8.3% |
| 2026-05 | 43 | $161,609 | $121,321 | $113,180 | 11.6% |
| 2026-06 | 46 | $186,994 | $150,110 | $122,054 | 15.2% |
| 2026-07 | 47 | $107,464 | $88,764 | $71,460 | 8.5% |
| 2026-08 | 646 | $1,663,812 | $1,276,210 | $941,182 | 11.9% |
| 2026-09 | 3098 | $7,405,940 | $5,676,356 | $4,312,658 | 13.3% |
| 2026-10 | 3199 | $7,361,738 | $5,591,374 | $4,021,651 | 14.2% |
| 2026-11 | 2544 | $6,396,240 | $4,925,769 | $3,592,354 | 13.2% |
| 2026-12 | 79 | $121,117 | $95,220 | $59,486 | 19.0% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.4% |
| 2026-01 | 31 | 0.3% |
| 2026-02 | 32 | 0.3% |
| 2026-03 | 45 | 0.4% |
| 2026-04 | 48 | 0.5% |
| 2026-05 | 43 | 0.4% |
| 2026-06 | 46 | 0.5% |
| 2026-07 | 47 | 0.5% |
| 2026-08 | 646 | 6.5% |
| 2026-09 | 3098 | 31.2% |
| 2026-10 (largest) | 3199 | 32.2% |
| 2026-11 | 2544 | 25.7% |
| 2026-12 | 79 | 0.8% |

## Service months by data origin

Claims and denial rate per month split by data-origin family (months under 30 claims omitted). Origins differ in base rate, so a change in a monthly rate can come from the mix of batches rather than from time. The mix shifts a lot across these months. Historical rows are preserved as ingested.

| Month | Origin family | Claims | Share of month | Denial rate |
| --- | --- | ---: | ---: | ---: |
| 2025-12 | generated | 1 | 2.4% | 0.0% |
| 2025-12 | regenerated | 41 | 97.6% | 4.9% |
| 2026-01 | regenerated | 31 | 100.0% | 0.0% |
| 2026-02 | regenerated | 32 | 100.0% | 12.5% |
| 2026-03 | generated | 1 | 2.3% | 0.0% |
| 2026-03 | regenerated | 43 | 97.7% | 9.3% |
| 2026-04 | generated | 2 | 4.3% | 0.0% |
| 2026-04 | regenerated | 45 | 95.7% | 6.7% |
| 2026-05 | generated | 2 | 4.8% | 50.0% |
| 2026-05 | regenerated | 40 | 95.2% | 7.5% |
| 2026-06 | regenerated | 45 | 100.0% | 13.3% |
| 2026-07 | generated | 1 | 2.2% | 100.0% |
| 2026-07 | regenerated | 45 | 97.8% | 4.4% |
| 2026-08 | generated | 100 | 15.8% | 10.0% |
| 2026-08 | regenerated | 535 | 84.2% | 10.5% |
| 2026-09 | generated | 1500 | 49.1% | 12.5% |
| 2026-09 | regenerated | 1553 | 50.9% | 11.5% |
| 2026-10 | generated | 1594 | 50.4% | 14.5% |
| 2026-10 | regenerated | 1571 | 49.6% | 12.0% |
| 2026-11 | generated | 1503 | 59.5% | 14.0% |
| 2026-11 | regenerated | 1022 | 40.5% | 10.6% |
| 2026-12 | generated | 79 | 100.0% | 19.0% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1736 | $2,465 | $2,453,024 | 12.2% |
| J06.9 | Acute upper respiratory infection | 1744 | $2,375 | $2,326,029 | 14.3% |
| R51 | Headache | 1749 | $2,357 | $2,243,302 | 13.9% |
| Z00.00 | General adult medical exam | 1289 | $2,964 | $2,188,425 | 13.6% |
| M54.5 | Low back pain | 1740 | $2,162 | $2,188,334 | 13.2% |
| E11.9 | Type 2 diabetes without complications | 1662 | $2,239 | $2,106,581 | 13.2% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 213 | 11.7% | $9,851 |
| R51 | 93000 | 208 | 11.5% | $11,983 |
| J06.9 | 93000 | 203 | 12.8% | $11,786 |
| M54.5 | 85025 | 199 | 14.1% | $6,052 |
| R51 | 43239 | 196 | 16.8% | $227,061 |
| J06.9 | 99285 | 195 | 12.3% | $117,334 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 7620 | 76.8% | $18,156,943 | $11,898,295 |
| adjusted | 972 | 9.8% | $2,489,432 | $1,607,401 |
| denied | 1328 | 13.4% | $3,203,981 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 411 | missing prior authorization | 27.0% |
| 2026-10 | 453 | missing prior authorization | 26.9% |
| 2026-11 | 337 | timely filing exceeded | 24.9% |
| 2026-12 | 15 | timely filing exceeded | 26.7% |

## Denial reasons

- missing prior authorization (310)
- out-of-network provider (307)
- not medically necessary (303)
- timely filing exceeded (293)
- duplicate claim (115)

## Plan mix

- EPO: 2532
- HMO: 2511
- PPO: 2454
- HDHP: 2423

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2532 | 13.7% | 54.9% |
| HMO | 2511 | 13.7% | 56.8% |
| PPO | 2454 | 12.8% | 55.1% |
| HDHP | 2423 | 13.4% | 59.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2141 | 22.8% | 16.4% |
| EPO | 2184 | 23.6% | 15.3% |
| HMO | 2168 | 22.6% | 15.2% |
| HDHP | 2099 | 22.2% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,203,981.31 | 13.4% |
| Network discount | $4,696,792.28 | 19.7% |
| Member share | $2,443,887.40 | 10.2% |
| Plan paid | $13,505,695.12 | 56.6% |
| Total billed | $23,850,356.11 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2423 | $150.20 | $2,642.68 | $32,635.84 |
| PPO | 2454 | $149.20 | $2,540.64 | $32,272.67 |
| HMO | 2511 | $148.88 | $2,586.61 | $32,170.50 |
| EPO | 2532 | $145.12 | $2,498.89 | $31,213.84 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 9920 claims: chi2 = 1.286, df = 3, p = 0.7324. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 9920 claims: chi2 = 10.901, df = 5, p = 0.0534. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1985 members with claims: mean 4.997, variance 5.132, variance-to-mean ratio 1.027. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B09-000001 | 80053 | 119.59 | 77.65 | 1.54x |
| CLM-61120-B10-000020 | 80053 | 119.28 | 77.65 | 1.54x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 77.65 | 1.54x |
| CLM-61123-B06-000045 | 80053 | 119.45 | 77.65 | 1.54x |
| CLM-61123-B10-000003 | 80053 | 119.47 | 77.65 | 1.54x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2532 | 13.7% | 871,008.81 | 15.2% |
| PPO | 2454 | 12.8% | 869,255.32 | 14.7% |
| HMO | 2511 | 13.7% | 793,603.34 | 13.5% |
| HDHP | 2423 | 13.4% | 670,113.84 | 10.6% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 603 | 45.4% | 1,603,666.08 |
| network / coverage | 307 | 23.1% | 757,174.62 |
| clinical review | 303 | 22.8% | 656,268.61 |
| billing error | 115 | 8.7% | 186,872.00 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 7620 | 7620 | 84.9% | 77.5% |
| adjusted | 972 | 972 | 84.6% | 78.0% |
| denied | 1328 | 1214 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 293 | $816,851 | 25.5% | $2,788 |
| missing prior authorization | 310 | $786,815 | 24.6% | $2,538 |
| out-of-network provider | 307 | $757,175 | 23.6% | $2,466 |
| not medically necessary | 303 | $656,269 | 20.5% | $2,166 |
| duplicate claim | 115 | $186,872 | 5.8% | $1,625 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 258 (275 later claims)
- Later claims denied as duplicate: 115
- Later claims still paid: 148 ($251,720 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 76 | 3.8% | $90,828 | 0.7% |
| 2 claims | 197 | 9.9% | $527,403 | 3.9% |
| 3 claims | 277 | 14.0% | $972,718 | 7.2% |
| 4+ claims | 1435 | 72.3% | $11,914,747 | 88.2% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2923 | 29.5% | $113,673 | 0.8% | 13.2% |
| $100-$999 | 4613 | 46.5% | $841,722 | 6.2% | 13.6% |
| $1,000-$9,999 | 1607 | 16.2% | $1,630,749 | 12.1% | 13.1% |
| $10,000+ | 777 | 7.8% | $10,919,552 | 80.8% | 13.5% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 9,920 | 9,920 | yes |
| claims: plan mix | 9,920 | 9,920 | yes |
| claims: plan performance | 9,920 | 9,920 | yes |
| claims: age bands | 9,920 | 9,920 | yes |
| claims: cost per member | 9,920 | 9,920 | yes |
| paid $: monthly view | 13,505,695.12 | 13,505,695.12 | yes |
| paid $: age bands | 13,505,689.86 | 13,505,695.12 | yes |
| denied claims: reasons | 1,328 | 1,328 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 4783 |
| regenerated-2026-11-21 | 553 |
| regenerated-2026-11-21+2026-11-22 | 12 |
| regenerated-2026-11-21+2026-11-22+2026-11-23 | 71 |
| regenerated-2026-11-21+2026-11-23 | 2667 |
| regenerated-2026-11-22 | 1 |
| regenerated-2026-11-22+2026-11-23 | 33 |
| regenerated-2026-11-23 | 1800 |

## Cost per member by plan

Distinct synthetic members, claims and paid dollars per member in the store. Not a true PMPM: there is no enrollment data. Illustrative only.

| Plan | Members | Claims | Claims / member | Paid / member |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 468 | 2423 | 5.18 | $8,076 |
| HMO | 505 | 2511 | 4.97 | $6,592 |
| PPO | 502 | 2454 | 4.89 | $6,498 |
| EPO | 510 | 2532 | 4.96 | $6,148 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 8 | 5 | 62.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0093 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-0203 | 9 | 4 | 44.4% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 672 | $16,702,519 | $12,893,510 | 77.2% |
| 99214 | 861 | $144,621 | $111,747 | 77.3% |
| 43239 | 899 | $1,863,344 | $1,441,481 | 77.4% |
| 99213 | 874 | $104,958 | $81,328 | 77.5% |
| 70450 | 854 | $561,978 | $435,643 | 77.5% |
| 93000 | 941 | $93,651 | $72,654 | 77.6% |

## Paid-amount concentration

Share of total paid (9920 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 100 | 17.9% |
| top 5% | 496 | 66.8% |
| top 10% | 992 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 310 | 85025 (13%), 70450 (12%), 97110 (11%) |
| out-of-network provider | 307 | 93000 (13%), 99285 (12%), 80053 (12%) |
| not medically necessary | 303 | 43239 (15%), 85025 (11%), 93000 (11%) |

## Data quality gates

14 of 14 checks passed on this run.

| Check | Issues | Result |
| --- | ---: | --- |
| amount consistency | 0 | pass |
| denial reasons | 0 | pass |
| one member per claim | 0 | pass |
| billed within procedure range | 0 | pass |
| known diagnosis codes | 0 | pass |
| service dates | 0 | pass |
| member consistency | 0 | pass |
| age plausibility | 0 | pass |
| duplicate denials supported | 0 | pass |
| service month concentration | 0 | pass |
| status vocabulary and ids | 0 | pass |
| plan and age vocabulary | 0 | pass |
| data origin tags | 0 | pass |
| repair tag provenance | 0 | pass |

## Top procedures by paid amount

| Code | Claims | Avg billed | Paid | Denial rate |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 777 | $24,854 | $10,919,552 | 13.5% |
| 43239 | 1045 | $2,064 | $1,216,268 | 14.0% |
| 99285 | 1034 | $1,058 | $632,609 | 12.9% |
| 70450 | 981 | $654 | $369,149 | 13.0% |
| 99214 | 995 | $168 | $94,975 | 13.5% |

## Member utilization

1712 of 1985 synthetic members have 3+ claims and account for 95.4% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 13 | $20,128 |
| MBR-0297 | 13 | $4,937 |
| MBR-0407 | 13 | $3,540 |
| MBR-0187 | 12 | $38,857 |
| MBR-0220 | 12 | $26,131 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 348 | not medically necessary | 84 |
| HDHP | 324 | missing prior authorization | 82 |
| HMO | 343 | not medically necessary | 83 |
| PPO | 313 | missing prior authorization | 75 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2532 | 13.7% | 12.5% to 15.1% | no |
| HMO | 2511 | 13.7% | 12.4% to 15.1% | no |
| PPO | 2454 | 12.8% | 11.5% to 14.1% | no |
| HDHP | 2423 | 13.4% | 12.1% to 14.8% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $233 | $1,403 | $1,175 | $1,630 | $1,488 | $1,599 |
| HDHP | $318 | $1,892 | $1,824 | $1,479 | $1,800 | $2,094 |
| HMO | $271 | $1,799 | $1,645 | $1,592 | $1,482 | $1,410 |
| PPO | $257 | $1,345 | $1,611 | $1,367 | $1,663 | $1,631 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1712). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 828 | 48.4% |
| 1 denial | 588 | 34.4% |
| 2+ denials | 296 | 17.3% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1735 | 209 | 12.0% | missing prior authorization |
| 18-29 | 1549 | 192 | 12.4% | out-of-network provider |
| 30-44 | 1626 | 214 | 13.2% | out-of-network provider |
| 45-59 | 1628 | 215 | 13.2% | out-of-network provider |
| 60-74 | 1707 | 239 | 14.0% | not medically necessary |
| 75+ | 1675 | 259 | 15.5% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +379.6% | +358.2% | +1.35 pp |
| 2026-10 | +3.3% | -6.8% | +0.89 pp |
| 2026-11 | -20.5% | -10.7% | -0.91 pp |

## Potential duplicate services

258 groups share a member, procedure and service date (review queue, not a quality failure).

| Member | Procedure | Date | Claims | Paid |
| --- | --- | --- | ---: | ---: |
| MBR-1973 | 27447 | 2026-10-13 | 3 | $55,302 |
| MBR-0743 | 27447 | 2026-08-29 | 2 | $54,807 |
| MBR-0327 | 27447 | 2026-11-03 | 2 | $40,452 |
| MBR-0076 | 27447 | 2026-10-19 | 2 | $35,616 |
| MBR-0200 | 27447 | 2026-11-02 | 2 | $35,600 |

## Cost by age band

![Average paid by age band](age_band_costs.png)

![Monthly billed vs paid](monthly_financials.png)

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.
