# Healthcare Data - claims pipeline report

Generated 2026-12-20 13:19 UTC. All data is synthetic - no real member, patient or plan information.

**13760 claims** in store. Billed $34,713,624, paid $19,415,786, denied 1876 overall.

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
| 2026-09 | 3787 | $9,173,458 | $7,052,306 | $5,332,469 | 13.2% |
| 2026-10 | 4514 | $11,232,355 | $8,531,403 | $6,058,681 | 14.7% |
| 2026-11 | 3831 | $10,073,562 | $7,687,498 | $5,652,257 | 13.5% |
| 2026-12 | 628 | $1,668,928 | $1,248,344 | $852,833 | 13.4% |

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
| 2026-09 | 3787 | 27.5% | 30 / 30 |
| 2026-10 (largest) | 4514 | 32.8% | 31 / 31 |
| 2026-11 | 3831 | 27.8% | 30 / 30 |
| 2026-12 | 628 | 4.6% | 20 / 31 |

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
| 2026-09 | generated | 2189 | 58.5% | 12.7% |
| 2026-09 | regenerated | 1553 | 41.5% | 11.5% |
| 2026-10 | generated | 2909 | 64.9% | 15.1% |
| 2026-10 | regenerated | 1571 | 35.1% | 12.0% |
| 2026-11 | generated | 2790 | 73.2% | 14.0% |
| 2026-11 | regenerated | 1022 | 26.8% | 10.6% |
| 2026-12 | generated | 628 | 100.0% | 13.4% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2434 | $2,582 | $3,579,420 | 13.0% |
| Z00.00 | General adult medical exam | 1860 | $3,104 | $3,295,328 | 13.9% |
| M54.5 | Low back pain | 2428 | $2,350 | $3,291,898 | 13.3% |
| J06.9 | Acute upper respiratory infection | 2362 | $2,427 | $3,163,476 | 14.2% |
| E11.9 | Type 2 diabetes without complications | 2306 | $2,429 | $3,108,873 | 13.3% |
| R51 | Headache | 2370 | $2,369 | $2,976,792 | 14.2% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| I10 | 2434 | 13.0% | 11.7% to 14.4% | no |
| M54.5 | 2428 | 13.3% | 12.0% to 14.7% | no |
| R51 | 2370 | 14.2% | 12.8% to 15.6% | no |
| J06.9 | 2362 | 14.2% | 12.8% to 15.7% | no |
| E11.9 | 2306 | 13.3% | 12.0% to 14.8% | no |
| Z00.00 | 1860 | 13.9% | 12.4% to 15.5% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 271 | 16.6% | $314,805 |
| R51 | 80053 | 269 | 11.9% | $12,616 |
| J06.9 | 93000 | 266 | 12.8% | $15,443 |
| R51 | 93000 | 266 | 12.8% | $15,185 |
| I10 | 93000 | 262 | 14.9% | $14,841 |
| M54.5 | 93000 | 261 | 12.3% | $15,080 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 10559 | 76.7% | $26,416,653 | $17,291,490 |
| adjusted | 1325 | 9.6% | $3,286,323 | $2,124,297 |
| denied | 1876 | 13.6% | $5,010,648 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 500 | missing prior authorization | 26.0% |
| 2026-10 | 662 | missing prior authorization | 24.9% |
| 2026-11 | 518 | timely filing exceeded | 23.8% |
| 2026-12 | 84 | not medically necessary | 30.9% |

## Denial reasons

- not medically necessary (441)
- out-of-network provider (431)
- missing prior authorization (415)
- timely filing exceeded (399)
- duplicate claim (190)

## Plan mix

- EPO: 3520
- HMO: 3512
- PPO: 3404
- HDHP: 3324

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3520 | 13.8% | 53.9% |
| HMO | 3512 | 13.8% | 55.8% |
| PPO | 3404 | 13.2% | 55.4% |
| HDHP | 3324 | 13.8% | 58.6% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2955 | 22.5% | 16.1% |
| HMO | 3029 | 22.9% | 15.5% |
| EPO | 3033 | 23.2% | 15.3% |
| HDHP | 2867 | 22.3% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $5,010,648.46 | 14.4% |
| Network discount | $6,758,546.38 | 19.5% |
| Member share | $3,528,642.70 | 10.2% |
| Plan paid | $19,415,786.33 | 55.9% |
| Total billed | $34,713,623.87 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HMO | 3512 | $148.34 | $2,669.56 | $32,560.39 |
| PPO | 3404 | $148.94 | $2,596.16 | $32,463.54 |
| HDHP | 3324 | $152.88 | $2,724.25 | $32,219.92 |
| EPO | 3520 | $147.08 | $2,573.61 | $31,950.65 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 13760 claims: chi2 = 0.769, df = 3, p = 0.8568. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 13760 claims: chi2 = 9.804, df = 5, p = 0.081. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1998 members with claims: mean 6.887, variance 7.146, variance-to-mean ratio 1.038. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.16 | 1.53x |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.16 | 1.53x |
| CLM-61121-B09-000026 | 85025 | 79.64 | 52.16 | 1.53x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.16 | 1.53x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.16 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3520 | 13.8% | 1,446,560.39 | 17.1% |
| HMO | 3512 | 13.8% | 1,271,792.13 | 14.4% |
| PPO | 3404 | 13.2% | 1,260,140.39 | 14.7% |
| HDHP | 3324 | 13.8% | 1,032,155.55 | 11.7% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 814 | 43.4% | 2,431,112.02 |
| clinical review | 441 | 23.5% | 1,073,431.40 |
| network / coverage | 431 | 23.0% | 1,161,392.44 |
| billing error | 190 | 10.1% | 344,712.60 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 10559 | 10559 | 84.9% | 77.5% |
| adjusted | 1325 | 1325 | 84.7% | 78.0% |
| denied | 1876 | 1687 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 399 | $1,225,596 | 24.5% | $3,072 |
| missing prior authorization | 415 | $1,205,516 | 24.1% | $2,905 |
| out-of-network provider | 431 | $1,161,392 | 23.2% | $2,695 |
| not medically necessary | 441 | $1,073,431 | 21.4% | $2,434 |
| duplicate claim | 190 | $344,713 | 6.9% | $1,814 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 387 (412 later claims)
- Later claims denied as duplicate: 190
- Later claims still paid: 206 ($414,665 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 10 | 0.5% | $19,668 | 0.1% |
| 2 claims | 56 | 2.8% | $180,187 | 0.9% |
| 3 claims | 120 | 6.0% | $400,269 | 2.1% |
| 4+ claims | 1812 | 90.7% | $18,815,663 | 96.9% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3989 | 29.0% | $154,732 | 0.8% | 13.4% |
| $100-$999 | 6398 | 46.5% | $1,166,310 | 6.0% | 13.6% |
| $1,000-$9,999 | 2234 | 16.2% | $2,260,088 | 11.6% | 13.8% |
| $10,000+ | 1139 | 8.3% | $15,834,657 | 81.6% | 14.4% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 13,760 | 13,760 | yes |
| claims: plan mix | 13,760 | 13,760 | yes |
| claims: plan performance | 13,760 | 13,760 | yes |
| claims: age bands | 13,760 | 13,760 | yes |
| claims: cost per member | 13,760 | 13,760 | yes |
| billed $: monthly view | 34,713,623.87 | 34,713,623.87 | yes |
| allowed $: monthly view | 26,497,330.82 | 26,497,330.82 | yes |
| paid $: monthly view | 19,415,786.33 | 19,415,786.33 | yes |
| paid $: age bands | 19,415,786.33 | 19,415,786.33 | yes |
| billed $: waterfall components | 34,713,623.87 | 34,713,623.87 | yes |
| paid $: waterfall | 19,415,786.33 | 19,415,786.33 | yes |
| denied claims: monthly view | 1,876 | 1,876 | yes |
| denied claims: reasons | 1,876 | 1,876 | yes |
| claims by status: adjusted | 1,325 | 1,325 | yes |
| claims by status: denied | 1,876 | 1,876 | yes |
| claims by status: paid | 10,559 | 10,559 | yes |
| paid $ by status: adjusted | 2,124,296.78 | 2,124,296.78 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 17,291,489.55 | 17,291,489.55 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 8623 |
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
| HDHP | 470 | 3324 | 7.07 | $10,979 |
| HMO | 509 | 3512 | 6.90 | $9,701 |
| PPO | 504 | 3404 | 6.75 | $9,446 |
| EPO | 515 | 3520 | 6.83 | $8,849 |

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
| 27447 | 975 | $24,255,376 | $18,718,194 | 77.2% |
| 70450 | 1208 | $795,252 | $614,780 | 77.3% |
| 99213 | 1219 | $146,245 | $113,075 | 77.3% |
| 99214 | 1164 | $195,519 | $151,697 | 77.6% |
| 43239 | 1244 | $2,582,453 | $2,004,255 | 77.6% |
| 97110 | 1174 | $141,165 | $109,594 | 77.6% |

## Paid-amount concentration

Share of total paid (13760 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 138 | 17.1% |
| top 5% | 688 | 65.2% |
| top 10% | 1376 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 441 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 431 | 93000 (12%), 99285 (12%), 80053 (11%) |
| missing prior authorization | 415 | 70450 (12%), 85025 (11%), 43239 (10%) |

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
| 27447 | 1139 | $24,934 | $15,834,657 | 14.4% |
| 43239 | 1457 | $2,072 | $1,696,289 | 14.6% |
| 99285 | 1423 | $1,053 | $855,236 | 13.7% |
| 70450 | 1383 | $656 | $523,001 | 12.7% |
| 99214 | 1354 | $168 | $128,880 | 14.0% |

## Member utilization

1932 of 1998 synthetic members have 3+ claims and account for 99.0% of paid dollars.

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
| EPO | 487 | not medically necessary | 120 |
| HDHP | 457 | out-of-network provider | 106 |
| HMO | 483 | not medically necessary | 116 |
| PPO | 449 | not medically necessary | 111 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3520 | 13.8% | 12.7% to 15.0% | no |
| HMO | 3512 | 13.8% | 12.7% to 14.9% | no |
| PPO | 3404 | 13.2% | 12.1% to 14.4% | no |
| HDHP | 3324 | 13.8% | 12.6% to 15.0% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $244 | $1,543 | $1,507 | $1,618 | $1,379 | $1,592 |
| HDHP | $312 | $1,916 | $1,726 | $1,826 | $1,696 | $1,976 |
| HMO | $273 | $1,721 | $1,807 | $1,561 | $1,758 | $1,520 |
| PPO | $254 | $1,416 | $1,731 | $1,351 | $1,742 | $1,824 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1474 | 13.5% | 11.8% to 15.3% | no |
| 43239 | 1457 | 14.6% | 12.9% to 16.5% | no |
| 99285 | 1423 | 13.7% | 12.0% to 15.6% | no |
| 99213 | 1405 | 13.2% | 11.6% to 15.1% | no |
| 85025 | 1389 | 13.8% | 12.0% to 15.7% | no |
| 70450 | 1383 | 12.7% | 11.0% to 14.5% | no |
| 80053 | 1380 | 13.1% | 11.4% to 15.0% | no |
| 97110 | 1356 | 13.4% | 11.7% to 15.3% | no |
| 99214 | 1354 | 14.0% | 12.3% to 16.0% | no |
| 27447 | 1139 | 14.4% | 12.5% to 16.6% | no |

## Denial-reason mix by procedure

Among 1876 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 34.583, df = 36, p = 0.536, Cramer's V = 0.0679. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 975 | 22.8% | 15.4% | $19,198 |
| 43239 | 1244 | 22.4% | 15.4% | $1,611 |
| 99285 | 1228 | 22.3% | 15.3% | $823 |
| 93000 | 1275 | 22.3% | 15.3% | $78 |
| 99213 | 1219 | 22.7% | 15.3% | $93 |
| 85025 | 1198 | 22.2% | 15.1% | $41 |
| 97110 | 1174 | 22.4% | 15.0% | $93 |
| 99214 | 1164 | 22.4% | 15.0% | $130 |
| 80053 | 1199 | 22.1% | 15.0% | $62 |
| 70450 | 1208 | 22.7% | 14.9% | $509 |

## Member denial experience

Members with 3+ claims (1932). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 740 | 38.3% |
| 1 denial | 711 | 36.8% |
| 2+ denials | 481 | 24.9% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2451 | 314 | 12.8% | out-of-network provider |
| 18-29 | 2144 | 271 | 12.6% | not medically necessary |
| 30-44 | 2243 | 299 | 13.3% | out-of-network provider |
| 45-59 | 2258 | 320 | 14.2% | out-of-network provider |
| 60-74 | 2359 | 318 | 13.5% | not medically necessary |
| 75+ | 2305 | 354 | 15.4% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +486.2% | +466.6% | +1.28 pp |
| 2026-10 | +19.2% | +13.6% | +1.46 pp |
| 2026-11 | -15.1% | -6.7% | -1.14 pp |

## Potential duplicate services

387 groups share a member, procedure and service date (review queue, not a quality failure).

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
