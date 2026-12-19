# Healthcare Data - claims pipeline report

Generated 2026-12-19 07:16 UTC. All data is synthetic - no real member, patient or plan information.

**13400 claims** in store. Billed $33,903,791, paid $18,960,927, denied 1830 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-18). Do not compare that total with a full month.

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
| 2026-09 | 3750 | $9,125,437 | $7,018,732 | $5,304,092 | 13.2% |
| 2026-10 | 4394 | $11,028,180 | $8,373,833 | $5,947,977 | 14.7% |
| 2026-11 | 3722 | $9,772,161 | $7,474,048 | $5,484,341 | 13.5% |
| 2026-12 | 534 | $1,412,692 | $1,055,016 | $704,971 | 13.9% |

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
| 2026-09 | 3750 | 28.0% | 30 / 30 |
| 2026-10 (largest) | 4394 | 32.8% | 31 / 31 |
| 2026-11 | 3722 | 27.8% | 30 / 30 |
| 2026-12 | 534 | 4.0% | 18 / 31 |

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
| 2026-09 | generated | 2152 | 58.1% | 12.6% |
| 2026-09 | regenerated | 1553 | 41.9% | 11.5% |
| 2026-10 | generated | 2789 | 64.0% | 15.2% |
| 2026-10 | regenerated | 1571 | 36.0% | 12.0% |
| 2026-11 | generated | 2681 | 72.4% | 14.1% |
| 2026-11 | regenerated | 1022 | 27.6% | 10.6% |
| 2026-12 | generated | 534 | 100.0% | 13.9% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2358 | $2,638 | $3,552,079 | 12.8% |
| M54.5 | Low back pain | 2374 | $2,369 | $3,238,914 | 13.4% |
| Z00.00 | General adult medical exam | 1806 | $3,037 | $3,130,678 | 14.0% |
| J06.9 | Acute upper respiratory infection | 2301 | $2,444 | $3,091,526 | 14.3% |
| E11.9 | Type 2 diabetes without complications | 2250 | $2,426 | $3,020,210 | 13.4% |
| R51 | Headache | 2311 | $2,376 | $2,927,520 | 14.1% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2374 | 13.4% | 12.0% to 14.8% | no |
| I10 | 2358 | 12.8% | 11.6% to 14.3% | no |
| R51 | 2311 | 14.1% | 12.8% to 15.6% | no |
| J06.9 | 2301 | 14.3% | 12.9% to 15.8% | no |
| E11.9 | 2250 | 13.4% | 12.1% to 14.9% | no |
| Z00.00 | 1806 | 14.0% | 12.5% to 15.7% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 267 | 16.1% | $311,209 |
| R51 | 80053 | 263 | 12.2% | $12,339 |
| R51 | 93000 | 261 | 13.0% | $14,883 |
| M54.5 | 43239 | 257 | 14.8% | $290,391 |
| J06.9 | 70450 | 254 | 14.6% | $91,868 |
| M54.5 | 85025 | 254 | 13.8% | $7,638 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 10282 | 76.7% | $25,768,338 | $16,874,328 |
| adjusted | 1288 | 9.6% | $3,226,931 | $2,086,599 |
| denied | 1830 | 13.7% | $4,908,523 | $0 |

## Leading denial reason by month

Counts include denied claims with a recorded reason and a valid service date. Months with fewer than 10 such records are omitted. The synthetic generator shapes service-month volumes; older backfill is sparse.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 495 | missing prior authorization | 25.9% |
| 2026-10 | 645 | missing prior authorization | 25.3% |
| 2026-11 | 504 | timely filing exceeded | 24.0% |
| 2026-12 | 74 | not medically necessary | 29.7% |

## Denial reasons

- not medically necessary (424)
- out-of-network provider (420)
- missing prior authorization (408)
- timely filing exceeded (392)
- duplicate claim (186)

## Plan mix

- EPO: 3428
- HMO: 3414
- PPO: 3333
- HDHP: 3225

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3428 | 13.8% | 53.9% |
| HMO | 3414 | 13.7% | 55.6% |
| PPO | 3333 | 13.2% | 55.5% |
| HDHP | 3225 | 13.9% | 58.7% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2894 | 22.6% | 16.1% |
| HMO | 2945 | 23.0% | 15.5% |
| EPO | 2954 | 23.1% | 15.3% |
| HDHP | 2777 | 22.2% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,908,522.66 | 14.5% |
| Network discount | $6,587,434.97 | 19.4% |
| Member share | $3,446,906.27 | 10.2% |
| Plan paid | $18,960,927.33 | 55.9% |
| Total billed | $33,903,791.23 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HMO | 3414 | $148.89 | $2,701.50 | $32,559.52 |
| PPO | 3333 | $148.95 | $2,580.78 | $32,458.52 |
| HDHP | 3225 | $152.53 | $2,748.10 | $32,401.87 |
| EPO | 3428 | $147.69 | $2,575.21 | $31,888.11 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 13400 claims: chi2 = 0.92, df = 3, p = 0.8205. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 13400 claims: chi2 = 10.558, df = 5, p = 0.0609. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1997 members with claims: mean 6.71, variance 6.907, variance-to-mean ratio 1.029. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.15 | 1.53x |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.15 | 1.53x |
| CLM-61121-B09-000026 | 85025 | 79.64 | 52.15 | 1.53x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.15 | 1.53x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.15 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3428 | 13.8% | 1,415,244.11 | 17.2% |
| HMO | 3414 | 13.7% | 1,267,345.71 | 14.6% |
| PPO | 3333 | 13.2% | 1,221,599.21 | 14.6% |
| HDHP | 3225 | 13.9% | 1,004,333.63 | 11.7% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 800 | 43.7% | 2,404,305.96 |
| clinical review | 424 | 23.2% | 1,050,052.90 |
| network / coverage | 420 | 22.9% | 1,130,694.84 |
| billing error | 186 | 10.2% | 323,468.96 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 10282 | 10282 | 84.9% | 77.5% |
| adjusted | 1288 | 1288 | 84.7% | 78.0% |
| denied | 1830 | 1645 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 392 | $1,220,304 | 24.9% | $3,113 |
| missing prior authorization | 408 | $1,184,002 | 24.1% | $2,902 |
| out-of-network provider | 420 | $1,130,695 | 23.0% | $2,692 |
| not medically necessary | 424 | $1,050,053 | 21.4% | $2,477 |
| duplicate claim | 186 | $323,469 | 6.6% | $1,739 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 376 (401 later claims)
- Later claims denied as duplicate: 186
- Later claims still paid: 199 ($409,561 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 11 | 0.5% | $19,712 | 0.1% |
| 2 claims | 58 | 2.9% | $182,541 | 1.0% |
| 3 claims | 133 | 6.7% | $486,703 | 2.6% |
| 4+ claims | 1795 | 89.9% | $18,271,972 | 96.4% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3879 | 28.9% | $150,394 | 0.8% | 13.4% |
| $100-$999 | 6228 | 46.5% | $1,134,819 | 6.0% | 13.7% |
| $1,000-$9,999 | 2180 | 16.3% | $2,203,267 | 11.6% | 13.8% |
| $10,000+ | 1113 | 8.3% | $15,472,448 | 81.6% | 14.4% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 13,400 | 13,400 | yes |
| claims: plan mix | 13,400 | 13,400 | yes |
| claims: plan performance | 13,400 | 13,400 | yes |
| claims: age bands | 13,400 | 13,400 | yes |
| claims: cost per member | 13,400 | 13,400 | yes |
| billed $: monthly view | 33,903,791.23 | 33,903,791.23 | yes |
| allowed $: monthly view | 25,899,410.45 | 25,899,410.45 | yes |
| paid $: monthly view | 18,960,927.33 | 18,960,927.33 | yes |
| paid $: age bands | 18,960,927.33 | 18,960,927.33 | yes |
| billed $: waterfall components | 33,903,791.23 | 33,903,791.23 | yes |
| paid $: waterfall | 18,960,927.33 | 18,960,927.33 | yes |
| denied claims: monthly view | 1,830 | 1,830 | yes |
| denied claims: reasons | 1,830 | 1,830 | yes |
| claims by status: adjusted | 1,288 | 1,288 | yes |
| claims by status: denied | 1,830 | 1,830 | yes |
| claims by status: paid | 10,282 | 10,282 | yes |
| paid $ by status: adjusted | 2,086,599.43 | 2,086,599.43 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 16,874,327.9 | 16,874,327.9 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 8263 |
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
| HDHP | 470 | 3225 | 6.86 | $10,736 |
| HMO | 508 | 3414 | 6.72 | $9,524 |
| PPO | 504 | 3333 | 6.61 | $9,204 |
| EPO | 515 | 3428 | 6.66 | $8,616 |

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
| 27447 | 953 | $23,684,562 | $18,289,698 | 77.2% |
| 70450 | 1176 | $774,688 | $598,424 | 77.2% |
| 99213 | 1184 | $142,145 | $109,870 | 77.3% |
| 99214 | 1133 | $190,309 | $147,506 | 77.5% |
| 43239 | 1214 | $2,519,093 | $1,954,232 | 77.6% |
| 97110 | 1143 | $137,297 | $106,554 | 77.6% |

## Paid-amount concentration

Share of total paid (13400 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 134 | 17.1% |
| top 5% | 670 | 65.1% |
| top 10% | 1340 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 424 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 420 | 99285 (12%), 93000 (11%), 43239 (11%) |
| missing prior authorization | 408 | 70450 (12%), 85025 (12%), 43239 (10%) |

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
| 27447 | 1113 | $24,932 | $15,472,448 | 14.4% |
| 43239 | 1421 | $2,070 | $1,653,039 | 14.6% |
| 99285 | 1389 | $1,052 | $834,499 | 13.8% |
| 70450 | 1351 | $656 | $508,786 | 13.0% |
| 99214 | 1316 | $168 | $125,328 | 13.9% |

## Member utilization

1928 of 1997 synthetic members have 3+ claims and account for 98.9% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 18 | $50,008 |
| MBR-0963 | 15 | $60,406 |
| MBR-1200 | 15 | $20,251 |
| MBR-0297 | 15 | $5,095 |
| MBR-0587 | 15 | $3,742 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 474 | not medically necessary | 115 |
| HDHP | 448 | missing prior authorization | 103 |
| HMO | 469 | not medically necessary | 110 |
| PPO | 439 | not medically necessary | 107 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3428 | 13.8% | 12.7% to 15.0% | no |
| HMO | 3414 | 13.7% | 12.6% to 14.9% | no |
| PPO | 3333 | 13.2% | 12.1% to 14.4% | no |
| HDHP | 3225 | 13.9% | 12.7% to 15.1% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $243 | $1,561 | $1,419 | $1,666 | $1,384 | $1,614 |
| HDHP | $310 | $1,967 | $1,765 | $1,816 | $1,703 | $1,962 |
| HMO | $275 | $1,753 | $1,806 | $1,562 | $1,748 | $1,555 |
| PPO | $253 | $1,405 | $1,724 | $1,297 | $1,739 | $1,848 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1424 | 13.4% | 11.7% to 15.3% | no |
| 43239 | 1421 | 14.6% | 12.8% to 16.5% | no |
| 99285 | 1389 | 13.8% | 12.0% to 15.7% | no |
| 99213 | 1368 | 13.5% | 11.7% to 15.4% | no |
| 85025 | 1354 | 13.7% | 12.0% to 15.7% | no |
| 70450 | 1351 | 13.0% | 11.3% to 14.8% | no |
| 80053 | 1342 | 13.0% | 11.3% to 14.9% | no |
| 97110 | 1322 | 13.5% | 11.8% to 15.5% | no |
| 99214 | 1316 | 13.9% | 12.1% to 15.9% | no |
| 27447 | 1113 | 14.4% | 12.4% to 16.6% | no |

## Denial-reason mix by procedure

Among 1830 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 36.171, df = 36, p = 0.4607, Cramer's V = 0.0703. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1214 | 22.4% | 15.4% | $1,610 |
| 27447 | 953 | 22.8% | 15.4% | $19,192 |
| 99285 | 1198 | 22.4% | 15.3% | $823 |
| 93000 | 1233 | 22.4% | 15.3% | $78 |
| 99213 | 1184 | 22.7% | 15.2% | $93 |
| 97110 | 1143 | 22.4% | 15.1% | $93 |
| 85025 | 1168 | 22.3% | 15.1% | $41 |
| 99214 | 1133 | 22.5% | 15.0% | $130 |
| 80053 | 1168 | 22.0% | 15.0% | $62 |
| 70450 | 1176 | 22.8% | 15.0% | $509 |

## Member denial experience

Members with 3+ claims (1928). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 756 | 39.2% |
| 1 denial | 706 | 36.6% |
| 2+ denials | 466 | 24.2% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2383 | 305 | 12.8% | out-of-network provider |
| 18-29 | 2095 | 266 | 12.7% | timely filing exceeded |
| 30-44 | 2179 | 289 | 13.3% | out-of-network provider |
| 45-59 | 2195 | 308 | 14.0% | out-of-network provider |
| 60-74 | 2291 | 311 | 13.6% | not medically necessary |
| 75+ | 2257 | 351 | 15.6% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +480.5% | +463.6% | +1.28 pp |
| 2026-10 | +17.2% | +12.1% | +1.48 pp |
| 2026-11 | -15.3% | -7.8% | -1.14 pp |

## Potential duplicate services

376 groups share a member, procedure and service date (review queue, not a quality failure).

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
