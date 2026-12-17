# Healthcare Data - claims pipeline report

Generated 2026-12-17 15:11 UTC. All data is synthetic - no real member, patient or plan information.

**12920 claims** in store. Billed $32,433,384, paid $18,132,473, denied 1757 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-17). Do not compare that total with a full month.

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
| 2026-09 | 3689 | $8,933,390 | $6,850,194 | $5,181,519 | 13.2% |
| 2026-10 | 4231 | $10,444,411 | $7,959,265 | $5,635,256 | 14.5% |
| 2026-11 | 3563 | $9,258,100 | $7,078,036 | $5,178,233 | 13.5% |
| 2026-12 | 437 | $1,232,162 | $917,334 | $617,918 | 14.6% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%. The date count shows calendar dates with at least one stored claim, not extract completeness or enrollment.

| Month | Claims | Share | Dates with claims / calendar days |
| --- | ---: | ---: | ---: |
| 2025-11 | 18 | 0.1% | 9 / 30 |
| 2025-12 | 44 | 0.3% | 23 / 31 |
| 2026-01 | 31 | 0.2% | 20 / 31 |
| 2026-02 | 32 | 0.2% | 18 / 28 |
| 2026-03 | 45 | 0.4% | 24 / 31 |
| 2026-04 | 48 | 0.4% | 25 / 30 |
| 2026-05 | 43 | 0.3% | 26 / 31 |
| 2026-06 | 46 | 0.4% | 22 / 30 |
| 2026-07 | 47 | 0.4% | 24 / 31 |
| 2026-08 | 646 | 5.0% | 29 / 31 |
| 2026-09 | 3689 | 28.5% | 30 / 30 |
| 2026-10 (largest) | 4231 | 32.8% | 31 / 31 |
| 2026-11 | 3563 | 27.6% | 30 / 30 |
| 2026-12 | 437 | 3.4% | 17 / 31 |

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
| 2026-09 | generated | 2091 | 57.4% | 12.5% |
| 2026-09 | regenerated | 1553 | 42.6% | 11.5% |
| 2026-10 | generated | 2626 | 62.6% | 15.0% |
| 2026-10 | regenerated | 1571 | 37.4% | 12.0% |
| 2026-11 | generated | 2522 | 71.2% | 14.0% |
| 2026-11 | regenerated | 1022 | 28.8% | 10.6% |
| 2026-12 | generated | 437 | 100.0% | 14.6% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2275 | $2,591 | $3,410,802 | 12.7% |
| M54.5 | Low back pain | 2283 | $2,324 | $3,059,170 | 13.4% |
| Z00.00 | General adult medical exam | 1730 | $3,069 | $3,042,018 | 13.8% |
| J06.9 | Acute upper respiratory infection | 2218 | $2,431 | $2,945,696 | 14.2% |
| R51 | Headache | 2243 | $2,399 | $2,861,223 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2171 | $2,372 | $2,813,565 | 13.5% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2283 | 13.4% | 12.0% to 14.8% | no |
| I10 | 2275 | 12.7% | 11.4% to 14.1% | no |
| R51 | 2243 | 14.1% | 12.8% to 15.6% | no |
| J06.9 | 2218 | 14.2% | 12.8% to 15.7% | no |
| E11.9 | 2171 | 13.5% | 12.1% to 14.9% | no |
| Z00.00 | 1730 | 13.8% | 12.3% to 15.5% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 260 | 12.3% | $12,164 |
| R51 | 43239 | 256 | 16.4% | $296,477 |
| R51 | 93000 | 255 | 12.9% | $14,551 |
| M54.5 | 43239 | 248 | 14.9% | $278,286 |
| M54.5 | 85025 | 247 | 13.8% | $7,465 |
| J06.9 | 93000 | 246 | 12.2% | $14,213 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 9915 | 76.7% | $24,605,820 | $16,099,813 |
| adjusted | 1248 | 9.7% | $3,149,032 | $2,032,660 |
| denied | 1757 | 13.6% | $4,678,532 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 485 | missing prior authorization | 26.0% |
| 2026-10 | 615 | missing prior authorization | 25.9% |
| 2026-11 | 481 | timely filing exceeded | 23.7% |
| 2026-12 | 64 | not medically necessary | 32.8% |

## Denial reasons

- not medically necessary (412)
- out-of-network provider (407)
- missing prior authorization (396)
- timely filing exceeded (368)
- duplicate claim (174)

## Plan mix

- EPO: 3317
- HMO: 3284
- PPO: 3209
- HDHP: 3110

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3317 | 13.8% | 54.4% |
| HMO | 3284 | 13.7% | 55.5% |
| PPO | 3209 | 13.1% | 55.2% |
| HDHP | 3110 | 13.8% | 58.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2789 | 22.6% | 16.3% |
| HMO | 2835 | 23.1% | 15.4% |
| EPO | 2859 | 23.1% | 15.3% |
| HDHP | 2680 | 22.3% | 14.7% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,678,532.20 | 14.4% |
| Network discount | $6,318,979.10 | 19.5% |
| Member share | $3,303,400.16 | 10.2% |
| Plan paid | $18,132,472.94 | 55.9% |
| Total billed | $32,433,384.40 | 100.0% |

Unreconciled difference: $-0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3209 | $148.85 | $2,570.03 | $32,439.39 |
| HMO | 3284 | $149.05 | $2,701.50 | $32,439.29 |
| HDHP | 3110 | $151.84 | $2,706.52 | $32,178.82 |
| EPO | 3317 | $146.98 | $2,562.61 | $31,951.90 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 12920 claims: chi2 = 0.987, df = 3, p = 0.8043. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 12920 claims: chi2 = 11.128, df = 5, p = 0.0489. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1997 members with claims: mean 6.47, variance 6.726, variance-to-mean ratio 1.04. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.28 | 1.53x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.28 | 1.53x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.28 | 1.53x |
| CLM-61210-B03-000056 | 85025 | 79.78 | 52.28 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.28 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3317 | 13.8% | 1,296,353.23 | 16.5% |
| HMO | 3284 | 13.7% | 1,239,202.68 | 14.8% |
| PPO | 3209 | 13.1% | 1,178,771.49 | 14.7% |
| HDHP | 3110 | 13.8% | 964,204.80 | 11.8% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 764 | 43.5% | 2,261,143.24 |
| clinical review | 412 | 23.4% | 1,040,282.74 |
| network / coverage | 407 | 23.2% | 1,088,923.37 |
| billing error | 174 | 9.9% | 288,182.85 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 9915 | 9915 | 84.9% | 77.5% |
| adjusted | 1248 | 1248 | 84.7% | 78.0% |
| denied | 1757 | 1584 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 368 | $1,166,186 | 24.9% | $3,169 |
| missing prior authorization | 396 | $1,094,958 | 23.4% | $2,765 |
| out-of-network provider | 407 | $1,088,923 | 23.3% | $2,675 |
| not medically necessary | 412 | $1,040,283 | 22.2% | $2,525 |
| duplicate claim | 174 | $288,183 | 6.2% | $1,656 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 357 (379 later claims)
- Later claims denied as duplicate: 174
- Later claims still paid: 189 ($385,852 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 19 | 0.9% | $21,372 | 0.1% |
| 2 claims | 67 | 3.4% | $295,209 | 1.6% |
| 3 claims | 150 | 7.5% | $476,306 | 2.6% |
| 4+ claims | 1761 | 88.2% | $17,339,586 | 95.6% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3755 | 29.1% | $145,974 | 0.8% | 13.3% |
| $100-$999 | 5997 | 46.4% | $1,092,071 | 6.0% | 13.6% |
| $1,000-$9,999 | 2103 | 16.3% | $2,121,865 | 11.7% | 13.7% |
| $10,000+ | 1065 | 8.2% | $14,772,563 | 81.5% | 14.4% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 12,920 | 12,920 | yes |
| claims: plan mix | 12,920 | 12,920 | yes |
| claims: plan performance | 12,920 | 12,920 | yes |
| claims: age bands | 12,920 | 12,920 | yes |
| claims: cost per member | 12,920 | 12,920 | yes |
| billed $: monthly view | 32,433,384.4 | 32,433,384.4 | yes |
| allowed $: monthly view | 24,782,609.78 | 24,782,609.78 | yes |
| paid $: monthly view | 18,132,472.94 | 18,132,472.94 | yes |
| paid $: age bands | 18,132,472.94 | 18,132,472.94 | yes |
| billed $: waterfall components | 32,433,384.4 | 32,433,384.4 | yes |
| paid $: waterfall | 18,132,472.94 | 18,132,472.94 | yes |
| denied claims: monthly view | 1,757 | 1,757 | yes |
| denied claims: reasons | 1,757 | 1,757 | yes |
| claims by status: adjusted | 1,248 | 1,248 | yes |
| claims by status: denied | 1,757 | 1,757 | yes |
| claims by status: paid | 9,915 | 9,915 | yes |
| paid $ by status: adjusted | 2,032,660.02 | 2,032,660.02 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 16,099,812.92 | 16,099,812.92 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 7783 |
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
| HDHP | 470 | 3110 | 6.62 | $10,198 |
| HMO | 508 | 3284 | 6.46 | $9,135 |
| PPO | 504 | 3209 | 6.37 | $8,769 |
| EPO | 515 | 3317 | 6.44 | $8,309 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0150 | 11 | 5 | 45.5% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0203 | 9 | 4 | 44.4% |
| MBR-0296 | 9 | 4 | 44.4% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 912 | $22,640,387 | $17,469,292 | 77.2% |
| 70450 | 1127 | $740,691 | $572,205 | 77.2% |
| 99213 | 1143 | $137,089 | $106,038 | 77.3% |
| 99214 | 1105 | $185,752 | $144,037 | 77.5% |
| 43239 | 1170 | $2,422,070 | $1,878,709 | 77.6% |
| 93000 | 1189 | $118,651 | $92,049 | 77.6% |

## Paid-amount concentration

Share of total paid (12920 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 130 | 17.2% |
| top 5% | 646 | 65.3% |
| top 10% | 1292 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 412 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 407 | 99285 (12%), 93000 (12%), 80053 (11%) |
| missing prior authorization | 396 | 70450 (12%), 85025 (12%), 43239 (10%) |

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
| 27447 | 1065 | $24,891 | $14,772,563 | 14.4% |
| 43239 | 1368 | $2,067 | $1,588,363 | 14.5% |
| 99285 | 1345 | $1,052 | $809,565 | 13.8% |
| 70450 | 1291 | $655 | $486,232 | 12.7% |
| 99214 | 1283 | $168 | $122,377 | 13.9% |

## Member utilization

1911 of 1997 synthetic members have 3+ claims and account for 98.2% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 17 | $50,008 |
| MBR-0963 | 15 | $60,406 |
| MBR-1200 | 15 | $20,251 |
| MBR-0297 | 15 | $5,095 |
| MBR-0587 | 15 | $3,742 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 458 | not medically necessary | 112 |
| HDHP | 430 | missing prior authorization | 101 |
| HMO | 449 | not medically necessary | 107 |
| PPO | 420 | not medically necessary | 103 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3317 | 13.8% | 12.7% to 15.0% | no |
| HMO | 3284 | 13.7% | 12.5% to 14.9% | no |
| PPO | 3209 | 13.1% | 12.0% to 14.3% | no |
| HDHP | 3110 | 13.8% | 12.7% to 15.1% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $244 | $1,592 | $1,372 | $1,643 | $1,385 | $1,642 |
| HDHP | $318 | $1,981 | $1,803 | $1,711 | $1,674 | $1,897 |
| HMO | $278 | $1,753 | $1,806 | $1,571 | $1,678 | $1,593 |
| PPO | $245 | $1,412 | $1,636 | $1,307 | $1,703 | $1,867 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1374 | 13.5% | 11.8% to 15.4% | no |
| 43239 | 1368 | 14.5% | 12.7% to 16.4% | no |
| 99285 | 1345 | 13.8% | 12.0% to 15.7% | no |
| 99213 | 1317 | 13.2% | 11.5% to 15.2% | no |
| 80053 | 1308 | 13.0% | 11.3% to 14.9% | no |
| 85025 | 1306 | 13.6% | 11.8% to 15.5% | no |
| 70450 | 1291 | 12.7% | 11.0% to 14.6% | no |
| 99214 | 1283 | 13.9% | 12.1% to 15.9% | no |
| 97110 | 1263 | 13.7% | 11.9% to 15.7% | no |
| 27447 | 1065 | 14.4% | 12.4% to 16.6% | no |

## Denial-reason mix by procedure

Among 1757 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 34.706, df = 36, p = 0.5301, Cramer's V = 0.0703. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1170 | 22.4% | 15.4% | $1,606 |
| 27447 | 912 | 22.8% | 15.4% | $19,155 |
| 93000 | 1189 | 22.4% | 15.3% | $77 |
| 99213 | 1143 | 22.7% | 15.3% | $93 |
| 99285 | 1160 | 22.3% | 15.2% | $823 |
| 97110 | 1090 | 22.4% | 15.2% | $93 |
| 85025 | 1129 | 22.3% | 15.1% | $41 |
| 99214 | 1105 | 22.5% | 15.0% | $130 |
| 70450 | 1127 | 22.8% | 15.0% | $508 |
| 80053 | 1138 | 22.0% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1911). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 771 | 40.4% |
| 1 denial | 697 | 36.5% |
| 2+ denials | 443 | 23.2% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2304 | 294 | 12.8% | out-of-network provider |
| 18-29 | 2009 | 250 | 12.4% | not medically necessary |
| 30-44 | 2101 | 276 | 13.1% | out-of-network provider |
| 45-59 | 2115 | 296 | 14.0% | out-of-network provider |
| 60-74 | 2212 | 303 | 13.7% | not medically necessary |
| 75+ | 2179 | 338 | 15.5% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +471.0% | +450.5% | +1.23 pp |
| 2026-10 | +14.7% | +8.8% | +1.39 pp |
| 2026-11 | -15.8% | -8.1% | -1.04 pp |

## Potential duplicate services

357 groups share a member, procedure and service date (review queue, not a quality failure).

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
