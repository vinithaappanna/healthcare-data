# Healthcare Data - claims pipeline report

Generated 2026-12-19 17:17 UTC. All data is synthetic - no real member, patient or plan information.

**13520 claims** in store. Billed $34,177,215, paid $19,124,116, denied 1845 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-19). Do not compare that total with a full month.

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
| 2026-09 | 3759 | $9,130,104 | $7,021,945 | $5,306,210 | 13.2% |
| 2026-10 | 4433 | $11,090,756 | $8,423,174 | $5,990,504 | 14.7% |
| 2026-11 | 3760 | $9,873,750 | $7,558,670 | $5,549,980 | 13.6% |
| 2026-12 | 568 | $1,517,283 | $1,135,373 | $757,877 | 13.4% |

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
| 2026-07 | 47 | 0.4% | 24 / 31 |
| 2026-08 | 646 | 4.8% | 29 / 31 |
| 2026-09 | 3759 | 27.8% | 30 / 30 |
| 2026-10 (largest) | 4433 | 32.8% | 31 / 31 |
| 2026-11 | 3760 | 27.8% | 30 / 30 |
| 2026-12 | 568 | 4.2% | 19 / 31 |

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
| 2026-09 | generated | 2161 | 58.2% | 12.6% |
| 2026-09 | regenerated | 1553 | 41.8% | 11.5% |
| 2026-10 | generated | 2828 | 64.3% | 15.1% |
| 2026-10 | regenerated | 1571 | 35.7% | 12.0% |
| 2026-11 | generated | 2719 | 72.7% | 14.1% |
| 2026-11 | regenerated | 1022 | 27.3% | 10.6% |
| 2026-12 | generated | 568 | 100.0% | 13.4% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2385 | $2,615 | $3,560,521 | 13.0% |
| M54.5 | Low back pain | 2390 | $2,362 | $3,252,219 | 13.4% |
| Z00.00 | General adult medical exam | 1824 | $3,077 | $3,198,936 | 14.0% |
| J06.9 | Acute upper respiratory infection | 2322 | $2,450 | $3,138,524 | 14.2% |
| E11.9 | Type 2 diabetes without complications | 2272 | $2,419 | $3,041,146 | 13.3% |
| R51 | Headache | 2327 | $2,364 | $2,932,770 | 14.1% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2390 | 13.4% | 12.0% to 14.8% | no |
| I10 | 2385 | 13.0% | 11.7% to 14.4% | no |
| R51 | 2327 | 14.1% | 12.7% to 15.6% | no |
| J06.9 | 2322 | 14.2% | 12.9% to 15.7% | no |
| E11.9 | 2272 | 13.3% | 12.0% to 14.8% | no |
| Z00.00 | 1824 | 14.0% | 12.5% to 15.7% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 269 | 16.0% | $314,805 |
| R51 | 80053 | 266 | 12.0% | $12,499 |
| R51 | 93000 | 261 | 13.0% | $14,883 |
| J06.9 | 70450 | 257 | 14.4% | $93,179 |
| M54.5 | 43239 | 257 | 14.8% | $290,391 |
| M54.5 | 85025 | 257 | 14.0% | $7,701 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 10374 | 76.7% | $26,006,885 | $17,034,588 |
| adjusted | 1301 | 9.6% | $3,231,564 | $2,089,528 |
| denied | 1845 | 13.7% | $4,938,766 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 496 | missing prior authorization | 26.0% |
| 2026-10 | 650 | missing prior authorization | 25.2% |
| 2026-11 | 511 | timely filing exceeded | 24.1% |
| 2026-12 | 76 | not medically necessary | 28.9% |

## Denial reasons

- not medically necessary (427)
- out-of-network provider (426)
- missing prior authorization (410)
- timely filing exceeded (394)
- duplicate claim (188)

## Plan mix

- EPO: 3452
- HMO: 3449
- PPO: 3357
- HDHP: 3262

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3452 | 13.8% | 53.9% |
| HMO | 3449 | 13.7% | 55.6% |
| PPO | 3357 | 13.2% | 55.6% |
| HDHP | 3262 | 13.9% | 58.6% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2915 | 22.5% | 16.2% |
| HMO | 2975 | 22.9% | 15.5% |
| EPO | 2975 | 23.1% | 15.4% |
| HDHP | 2810 | 22.2% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,938,765.97 | 14.4% |
| Network discount | $6,634,276.26 | 19.4% |
| Member share | $3,480,056.78 | 10.2% |
| Plan paid | $19,124,116.28 | 56.0% |
| Total billed | $34,177,215.29 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HMO | 3449 | $148.83 | $2,678.95 | $32,544.34 |
| PPO | 3357 | $149.12 | $2,583.96 | $32,454.37 |
| HDHP | 3262 | $152.80 | $2,754.90 | $32,318.24 |
| EPO | 3452 | $147.24 | $2,573.47 | $31,862.69 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 13520 claims: chi2 = 0.892, df = 3, p = 0.8274. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 13520 claims: chi2 = 10.433, df = 5, p = 0.0639. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1998 members with claims: mean 6.767, variance 7.007, variance-to-mean ratio 1.036. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.14 | 1.53x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.14 | 1.53x |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.14 | 1.53x |
| CLM-61121-B09-000026 | 85025 | 79.64 | 52.14 | 1.53x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.14 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3452 | 13.8% | 1,416,398.94 | 17.1% |
| HMO | 3449 | 13.7% | 1,268,920.39 | 14.5% |
| PPO | 3357 | 13.2% | 1,221,870.85 | 14.5% |
| HDHP | 3262 | 13.9% | 1,031,575.79 | 11.8% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 804 | 43.6% | 2,406,823.52 |
| clinical review | 427 | 23.1% | 1,050,330.75 |
| network / coverage | 426 | 23.1% | 1,158,015.02 |
| billing error | 188 | 10.2% | 323,596.68 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 10374 | 10374 | 84.9% | 77.5% |
| adjusted | 1301 | 1301 | 84.7% | 78.0% |
| denied | 1845 | 1658 | 0.0% | 77.1% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 binomial standard errors from the rate across all claims with valid service dates. Cells under 20 claims contribute to that overall rate but are not screened. The screen treats claims as independent and does not adjust for testing many cells. Flags are prompts to investigate, not findings. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 394 | $1,220,420 | 24.7% | $3,098 |
| missing prior authorization | 410 | $1,186,403 | 24.0% | $2,894 |
| out-of-network provider | 426 | $1,158,015 | 23.4% | $2,718 |
| not medically necessary | 427 | $1,050,331 | 21.3% | $2,460 |
| duplicate claim | 188 | $323,597 | 6.6% | $1,721 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 382 (407 later claims)
- Later claims denied as duplicate: 188
- Later claims still paid: 203 ($409,881 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 12 | 0.6% | $19,767 | 0.1% |
| 2 claims | 57 | 2.9% | $182,510 | 0.9% |
| 3 claims | 128 | 6.4% | $483,570 | 2.5% |
| 4+ claims | 1801 | 90.1% | $18,438,269 | 96.4% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3922 | 29.0% | $152,055 | 0.8% | 13.4% |
| $100-$999 | 6283 | 46.5% | $1,148,653 | 6.0% | 13.6% |
| $1,000-$9,999 | 2193 | 16.2% | $2,217,058 | 11.6% | 13.8% |
| $10,000+ | 1122 | 8.3% | $15,606,350 | 81.6% | 14.3% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 13,520 | 13,520 | yes |
| claims: plan mix | 13,520 | 13,520 | yes |
| claims: plan performance | 13,520 | 13,520 | yes |
| claims: age bands | 13,520 | 13,520 | yes |
| claims: cost per member | 13,520 | 13,520 | yes |
| billed $: monthly view | 34,177,215.29 | 34,177,215.29 | yes |
| allowed $: monthly view | 26,116,943.27 | 26,116,943.27 | yes |
| paid $: monthly view | 19,124,116.28 | 19,124,116.28 | yes |
| paid $: age bands | 19,124,116.28 | 19,124,116.28 | yes |
| billed $: waterfall components | 34,177,215.29 | 34,177,215.29 | yes |
| paid $: waterfall | 19,124,116.28 | 19,124,116.28 | yes |
| denied claims: monthly view | 1,845 | 1,845 | yes |
| denied claims: reasons | 1,845 | 1,845 | yes |
| claims by status: adjusted | 1,301 | 1,301 | yes |
| claims by status: denied | 1,845 | 1,845 | yes |
| claims by status: paid | 10,374 | 10,374 | yes |
| paid $ by status: adjusted | 2,089,527.87 | 2,089,527.87 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 17,034,588.41 | 17,034,588.41 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 8383 |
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
| HDHP | 470 | 3262 | 6.94 | $10,846 |
| HMO | 509 | 3449 | 6.78 | $9,563 |
| PPO | 504 | 3357 | 6.66 | $9,315 |
| EPO | 515 | 3452 | 6.70 | $8,669 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0232 | 11 | 5 | 45.5% |
| MBR-0296 | 11 | 5 | 45.5% |
| MBR-0961 | 11 | 5 | 45.5% |
| MBR-1244 | 11 | 5 | 45.5% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 961 | $23,885,597 | $18,452,851 | 77.3% |
| 70450 | 1192 | $785,264 | $607,226 | 77.3% |
| 99213 | 1196 | $143,606 | $111,073 | 77.3% |
| 99214 | 1142 | $191,930 | $148,795 | 77.5% |
| 43239 | 1221 | $2,533,526 | $1,965,260 | 77.6% |
| 97110 | 1148 | $137,953 | $107,059 | 77.6% |

## Paid-amount concentration

Share of total paid (13520 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 136 | 17.1% |
| top 5% | 676 | 65.1% |
| top 10% | 1352 | 85.4% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 427 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 426 | 93000 (12%), 99285 (12%), 80053 (11%) |
| missing prior authorization | 410 | 70450 (12%), 85025 (11%), 43239 (10%) |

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
| 27447 | 1122 | $24,934 | $15,606,350 | 14.3% |
| 43239 | 1428 | $2,070 | $1,663,476 | 14.5% |
| 99285 | 1403 | $1,052 | $841,258 | 13.8% |
| 70450 | 1367 | $656 | $516,419 | 12.8% |
| 99214 | 1325 | $168 | $126,443 | 13.8% |

## Member utilization

1929 of 1998 synthetic members have 3+ claims and account for 98.9% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 18 | $50,008 |
| MBR-0587 | 16 | $3,875 |
| MBR-0963 | 15 | $60,406 |
| MBR-0220 | 15 | $26,832 |
| MBR-1200 | 15 | $20,251 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 477 | missing prior authorization | 115 |
| HDHP | 452 | missing prior authorization | 104 |
| HMO | 474 | not medically necessary | 112 |
| PPO | 442 | not medically necessary | 108 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3452 | 13.8% | 12.7% to 15.0% | no |
| HMO | 3449 | 13.7% | 12.6% to 14.9% | no |
| PPO | 3357 | 13.2% | 12.1% to 14.3% | no |
| HDHP | 3262 | 13.9% | 12.7% to 15.1% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $245 | $1,555 | $1,433 | $1,652 | $1,381 | $1,608 |
| HDHP | $313 | $1,941 | $1,738 | $1,799 | $1,705 | $2,011 |
| HMO | $274 | $1,747 | $1,829 | $1,540 | $1,728 | $1,541 |
| PPO | $254 | $1,437 | $1,718 | $1,341 | $1,731 | $1,834 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1439 | 13.6% | 11.9% to 15.4% | no |
| 43239 | 1428 | 14.5% | 12.8% to 16.4% | no |
| 99285 | 1403 | 13.8% | 12.1% to 15.7% | no |
| 99213 | 1380 | 13.3% | 11.6% to 15.2% | no |
| 85025 | 1368 | 13.8% | 12.1% to 15.8% | no |
| 70450 | 1367 | 12.8% | 11.1% to 14.7% | no |
| 80053 | 1361 | 13.1% | 11.4% to 15.0% | no |
| 97110 | 1327 | 13.5% | 11.8% to 15.4% | no |
| 99214 | 1325 | 13.8% | 12.1% to 15.8% | no |
| 27447 | 1122 | 14.3% | 12.4% to 16.5% | no |

## Denial-reason mix by procedure

Among 1845 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 36.368, df = 36, p = 0.4515, Cramer's V = 0.0702. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 961 | 22.7% | 15.4% | $19,202 |
| 43239 | 1221 | 22.4% | 15.4% | $1,610 |
| 99285 | 1209 | 22.4% | 15.3% | $822 |
| 93000 | 1244 | 22.3% | 15.3% | $78 |
| 99213 | 1196 | 22.7% | 15.3% | $93 |
| 97110 | 1148 | 22.4% | 15.1% | $93 |
| 85025 | 1179 | 22.2% | 15.1% | $41 |
| 99214 | 1142 | 22.5% | 15.0% | $130 |
| 80053 | 1183 | 22.1% | 15.0% | $62 |
| 70450 | 1192 | 22.7% | 14.9% | $509 |

## Member denial experience

Members with 3+ claims (1929). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 751 | 38.9% |
| 1 denial | 706 | 36.6% |
| 2+ denials | 472 | 24.5% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2399 | 305 | 12.7% | out-of-network provider |
| 18-29 | 2110 | 268 | 12.7% | timely filing exceeded |
| 30-44 | 2205 | 294 | 13.3% | out-of-network provider |
| 45-59 | 2221 | 313 | 14.1% | out-of-network provider |
| 60-74 | 2311 | 313 | 13.5% | not medically necessary |
| 75+ | 2274 | 352 | 15.5% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +481.9% | +463.8% | +1.28 pp |
| 2026-10 | +17.9% | +12.9% | +1.47 pp |
| 2026-11 | -15.2% | -7.3% | -1.07 pp |

## Potential duplicate services

382 groups share a member, procedure and service date (review queue, not a quality failure).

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
