# Healthcare Data - claims pipeline report

Generated 2026-12-20 08:19 UTC. All data is synthetic - no real member, patient or plan information.

**13700 claims** in store. Billed $34,534,453, paid $19,309,138, denied 1869 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-20). Do not compare that total with a full month.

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
| 2026-09 | 3781 | $9,172,824 | $7,051,836 | $5,332,118 | 13.2% |
| 2026-10 | 4499 | $11,190,374 | $8,495,634 | $6,041,525 | 14.6% |
| 2026-11 | 3810 | $10,002,323 | $7,632,266 | $5,605,235 | 13.6% |
| 2026-12 | 610 | $1,603,611 | $1,199,159 | $810,714 | 13.4% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%. The date count shows calendar dates with at least one stored claim, not extract completeness or enrollment. Claims with invalid service dates are counted separately and included in the share denominator.

| Month | Claims | Share | Dates with claims / calendar days |
| --- | ---: | ---: | ---: |
| 2025-11 | 18 | 0.1% | 9 / 30 |
| 2025-12 | 44 | 0.3% | 23 / 31 |
| 2026-01 | 31 | 0.2% | 20 / 31 |
| 2026-02 | 32 | 0.2% | 18 / 28 |
| 2026-03 | 45 | 0.3% | 24 / 31 |
| 2026-04 | 48 | 0.4% | 25 / 30 |
| 2026-05 | 43 | 0.3% | 26 / 31 |
| 2026-06 | 46 | 0.3% | 22 / 30 |
| 2026-07 | 47 | 0.3% | 24 / 31 |
| 2026-08 | 646 | 4.7% | 29 / 31 |
| 2026-09 | 3781 | 27.6% | 30 / 30 |
| 2026-10 (largest) | 4499 | 32.8% | 31 / 31 |
| 2026-11 | 3810 | 27.8% | 30 / 30 |
| 2026-12 | 610 | 4.5% | 20 / 31 |

## Service months by data origin

Claims and denial rate per month split by data-origin family (months under 30 claims omitted). Origins differ in base rate, so a change in a monthly rate can come from the mix of batches rather than from time. The mix shifts a lot across these months. Historical rows are preserved as ingested.

Excluded claims: 0 with invalid service dates, 117 tagged based on denial outcome, and 17 in months below the volume floor.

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
| 2026-09 | generated | 2183 | 58.4% | 12.6% |
| 2026-09 | regenerated | 1553 | 41.6% | 11.5% |
| 2026-10 | generated | 2894 | 64.8% | 15.1% |
| 2026-10 | regenerated | 1571 | 35.2% | 12.0% |
| 2026-11 | generated | 2769 | 73.0% | 14.1% |
| 2026-11 | regenerated | 1022 | 27.0% | 10.6% |
| 2026-12 | generated | 610 | 100.0% | 13.4% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2426 | $2,588 | $3,574,644 | 13.0% |
| Z00.00 | General adult medical exam | 1852 | $3,097 | $3,270,792 | 13.9% |
| M54.5 | Low back pain | 2417 | $2,340 | $3,257,995 | 13.3% |
| J06.9 | Acute upper respiratory infection | 2345 | $2,441 | $3,157,774 | 14.3% |
| E11.9 | Type 2 diabetes without complications | 2300 | $2,419 | $3,085,924 | 13.3% |
| R51 | Headache | 2360 | $2,363 | $2,962,009 | 14.1% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2426 | 13.0% | 11.7% to 14.4% | no |
| M54.5 | 2417 | 13.3% | 12.0% to 14.7% | no |
| R51 | 2360 | 14.1% | 12.8% to 15.6% | no |
| J06.9 | 2345 | 14.3% | 12.9% to 15.8% | no |
| E11.9 | 2300 | 13.3% | 12.0% to 14.8% | no |
| Z00.00 | 1852 | 13.9% | 12.4% to 15.6% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 271 | 16.6% | $314,805 |
| R51 | 80053 | 269 | 11.9% | $12,616 |
| R51 | 93000 | 265 | 12.8% | $15,138 |
| J06.9 | 93000 | 263 | 12.9% | $15,204 |
| I10 | 93000 | 260 | 15.0% | $14,733 |
| I10 | 70450 | 259 | 12.0% | $99,222 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 10512 | 76.7% | $26,279,873 | $17,201,579 |
| adjusted | 1319 | 9.6% | $3,262,240 | $2,107,558 |
| denied | 1869 | 13.6% | $4,992,340 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 499 | missing prior authorization | 26.1% |
| 2026-10 | 659 | missing prior authorization | 25.0% |
| 2026-11 | 517 | timely filing exceeded | 23.8% |
| 2026-12 | 82 | not medically necessary | 30.5% |

## Denial reasons

- not medically necessary (436)
- out-of-network provider (430)
- missing prior authorization (414)
- timely filing exceeded (399)
- duplicate claim (190)

## Plan mix

- EPO: 3508
- HMO: 3499
- PPO: 3390
- HDHP: 3303

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3508 | 13.8% | 53.8% |
| HMO | 3499 | 13.7% | 55.8% |
| PPO | 3390 | 13.2% | 55.4% |
| HDHP | 3303 | 13.8% | 58.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2942 | 22.6% | 16.2% |
| HMO | 3019 | 22.9% | 15.5% |
| EPO | 3023 | 23.2% | 15.4% |
| HDHP | 2847 | 22.3% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,992,340.35 | 14.5% |
| Network discount | $6,721,898.95 | 19.5% |
| Member share | $3,511,076.54 | 10.2% |
| Plan paid | $19,309,137.52 | 55.9% |
| Total billed | $34,534,453.36 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HMO | 3499 | $148.40 | $2,672.34 | $32,565.88 |
| PPO | 3390 | $148.93 | $2,582.80 | $32,448.66 |
| HDHP | 3303 | $152.72 | $2,733.37 | $32,229.21 |
| EPO | 3508 | $147.24 | $2,572.96 | $31,909.29 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 13700 claims: chi2 = 0.716, df = 3, p = 0.8693. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 13700 claims: chi2 = 10.457, df = 5, p = 0.0633. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1998 members with claims: mean 6.857, variance 7.114, variance-to-mean ratio 1.038. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.13 | 1.53x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.13 | 1.53x |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.13 | 1.53x |
| CLM-61121-B09-000026 | 85025 | 79.64 | 52.13 | 1.53x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.13 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3508 | 13.8% | 1,445,668.27 | 17.2% |
| HMO | 3499 | 13.7% | 1,271,455.31 | 14.4% |
| PPO | 3390 | 13.2% | 1,243,133.59 | 14.6% |
| HDHP | 3303 | 13.8% | 1,032,083.18 | 11.8% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 813 | 43.5% | 2,430,964.76 |
| clinical review | 436 | 23.3% | 1,055,315.02 |
| network / coverage | 430 | 23.0% | 1,161,347.97 |
| billing error | 190 | 10.2% | 344,712.60 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 10512 | 10512 | 84.9% | 77.5% |
| adjusted | 1319 | 1319 | 84.7% | 78.0% |
| denied | 1869 | 1680 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 399 | $1,225,596 | 24.6% | $3,072 |
| missing prior authorization | 414 | $1,205,368 | 24.1% | $2,912 |
| out-of-network provider | 430 | $1,161,348 | 23.3% | $2,701 |
| not medically necessary | 436 | $1,055,315 | 21.1% | $2,420 |
| duplicate claim | 190 | $344,713 | 6.9% | $1,814 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 385 (410 later claims)
- Later claims denied as duplicate: 190
- Later claims still paid: 204 ($412,518 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 10 | 0.5% | $19,668 | 0.1% |
| 2 claims | 58 | 2.9% | $180,988 | 0.9% |
| 3 claims | 121 | 6.1% | $425,167 | 2.2% |
| 4+ claims | 1809 | 90.5% | $18,683,315 | 96.8% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3972 | 29.0% | $153,950 | 0.8% | 13.4% |
| $100-$999 | 6372 | 46.5% | $1,162,389 | 6.0% | 13.6% |
| $1,000-$9,999 | 2223 | 16.2% | $2,246,310 | 11.6% | 13.9% |
| $10,000+ | 1133 | 8.3% | $15,746,489 | 81.5% | 14.4% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 13,700 | 13,700 | yes |
| claims: plan mix | 13,700 | 13,700 | yes |
| claims: plan performance | 13,700 | 13,700 | yes |
| claims: age bands | 13,700 | 13,700 | yes |
| claims: cost per member | 13,700 | 13,700 | yes |
| billed $: monthly view | 34,534,453.36 | 34,534,453.36 | yes |
| allowed $: monthly view | 26,356,675.34 | 26,356,675.34 | yes |
| paid $: monthly view | 19,309,137.52 | 19,309,137.52 | yes |
| paid $: age bands | 19,309,137.52 | 19,309,137.52 | yes |
| billed $: waterfall components | 34,534,453.36 | 34,534,453.36 | yes |
| paid $: waterfall | 19,309,137.52 | 19,309,137.52 | yes |
| denied claims: monthly view | 1,869 | 1,869 | yes |
| denied claims: reasons | 1,869 | 1,869 | yes |
| claims by status: adjusted | 1,319 | 1,319 | yes |
| claims by status: denied | 1,869 | 1,869 | yes |
| claims by status: paid | 10,512 | 10,512 | yes |
| paid $ by status: adjusted | 2,107,558.2 | 2,107,558.2 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 17,201,579.32 | 17,201,579.32 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 8563 |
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
| HDHP | 470 | 3303 | 7.03 | $10,924 |
| HMO | 509 | 3499 | 6.87 | $9,696 |
| PPO | 504 | 3390 | 6.73 | $9,358 |
| EPO | 515 | 3508 | 6.81 | $8,782 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0296 | 11 | 5 | 45.5% |
| MBR-0961 | 11 | 5 | 45.5% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0150 | 12 | 5 | 41.7% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 970 | $24,122,437 | $18,616,590 | 77.2% |
| 99213 | 1214 | $145,727 | $112,647 | 77.3% |
| 70450 | 1205 | $793,354 | $613,404 | 77.3% |
| 43239 | 1237 | $2,566,834 | $1,990,924 | 77.6% |
| 99214 | 1157 | $194,349 | $150,771 | 77.6% |
| 97110 | 1168 | $140,384 | $108,965 | 77.6% |

## Paid-amount concentration

Share of total paid (13700 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 137 | 17.1% |
| top 5% | 685 | 65.2% |
| top 10% | 1370 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 436 | 43239 (14%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 430 | 93000 (12%), 99285 (12%), 43239 (11%) |
| missing prior authorization | 414 | 70450 (12%), 85025 (11%), 43239 (10%) |

## Data quality gates

15 of 15 checks passed on this run.

| Check | Issues | Result |
| --- | ---: | --- |
| amount consistency | 0 | pass |
| denial reasons | 0 | pass |
| status and payment consistency | 0 | pass |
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
| 27447 | 1133 | $24,934 | $15,746,489 | 14.4% |
| 43239 | 1450 | $2,071 | $1,685,560 | 14.7% |
| 99285 | 1416 | $1,052 | $851,199 | 13.7% |
| 70450 | 1380 | $656 | $521,797 | 12.7% |
| 99214 | 1346 | $168 | $128,140 | 14.0% |

## Member utilization

1930 of 1998 synthetic members have 3+ claims and account for 99.0% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 18 | $50,008 |
| MBR-0587 | 16 | $3,875 |
| MBR-0963 | 15 | $60,406 |
| MBR-0187 | 15 | $40,279 |
| MBR-0220 | 15 | $26,832 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 485 | not medically necessary | 118 |
| HDHP | 456 | out-of-network provider | 106 |
| HMO | 480 | not medically necessary | 115 |
| PPO | 448 | not medically necessary | 110 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3508 | 13.8% | 12.7% to 15.0% | no |
| HMO | 3499 | 13.7% | 12.6% to 14.9% | no |
| PPO | 3390 | 13.2% | 12.1% to 14.4% | no |
| HDHP | 3303 | 13.8% | 12.7% to 15.0% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $244 | $1,548 | $1,476 | $1,625 | $1,368 | $1,595 |
| HDHP | $314 | $1,929 | $1,729 | $1,801 | $1,702 | $1,986 |
| HMO | $274 | $1,728 | $1,813 | $1,564 | $1,763 | $1,524 |
| PPO | $255 | $1,424 | $1,697 | $1,351 | $1,723 | $1,824 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1465 | 13.5% | 11.9% to 15.4% | no |
| 43239 | 1450 | 14.7% | 13.0% to 16.6% | no |
| 99285 | 1416 | 13.7% | 12.0% to 15.6% | no |
| 99213 | 1400 | 13.3% | 11.6% to 15.2% | no |
| 85025 | 1385 | 13.7% | 12.0% to 15.6% | no |
| 70450 | 1380 | 12.7% | 11.0% to 14.5% | no |
| 80053 | 1376 | 13.1% | 11.4% to 15.0% | no |
| 97110 | 1349 | 13.4% | 11.7% to 15.3% | no |
| 99214 | 1346 | 14.0% | 12.3% to 16.0% | no |
| 27447 | 1133 | 14.4% | 12.5% to 16.6% | no |

## Denial-reason mix by procedure

Among 1869 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 35.129, df = 36, p = 0.5098, Cramer's V = 0.0685. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 970 | 22.8% | 15.4% | $19,192 |
| 93000 | 1267 | 22.3% | 15.3% | $78 |
| 43239 | 1237 | 22.4% | 15.3% | $1,609 |
| 99285 | 1222 | 22.3% | 15.3% | $823 |
| 99213 | 1214 | 22.7% | 15.3% | $93 |
| 85025 | 1195 | 22.2% | 15.1% | $41 |
| 97110 | 1168 | 22.4% | 15.1% | $93 |
| 99214 | 1157 | 22.4% | 15.0% | $130 |
| 80053 | 1196 | 22.1% | 15.0% | $62 |
| 70450 | 1205 | 22.7% | 14.9% | $509 |

## Member denial experience

Members with 3+ claims (1930). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 742 | 38.5% |
| 1 denial | 709 | 36.7% |
| 2+ denials | 479 | 24.8% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2441 | 310 | 12.7% | out-of-network provider |
| 18-29 | 2132 | 270 | 12.7% | timely filing exceeded |
| 30-44 | 2235 | 299 | 13.4% | out-of-network provider |
| 45-59 | 2250 | 320 | 14.2% | out-of-network provider |
| 60-74 | 2344 | 316 | 13.5% | not medically necessary |
| 75+ | 2298 | 354 | 15.4% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +485.3% | +466.5% | +1.28 pp |
| 2026-10 | +19.0% | +13.3% | +1.45 pp |
| 2026-11 | -15.3% | -7.2% | -1.08 pp |

## Potential duplicate services

385 groups share a member, procedure and service date (review queue, not a quality failure).

| Member | Procedure | Date | Claims | Paid |
| --- | --- | --- | ---: | ---: |
| MBR-1973 | 27447 | 2026-10-13 | 3 | $55,302 |
| MBR-0743 | 27447 | 2026-08-29 | 2 | $54,807 |
| MBR-0327 | 27447 | 2026-11-03 | 2 | $40,452 |
| MBR-0257 | 27447 | 2026-11-30 | 2 | $40,181 |
| MBR-1833 | 27447 | 2026-10-10 | 2 | $38,295 |

## Cost by age band

![Average paid by age band](age_band_costs.png)

![Monthly billed vs paid](monthly_financials.png)

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.
