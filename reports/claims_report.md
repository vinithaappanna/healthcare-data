# Healthcare Data - claims pipeline report

Generated 2026-12-18 21:15 UTC. All data is synthetic - no real member, patient or plan information.

**13280 claims** in store. Billed $33,478,426, paid $18,714,056, denied 1813 overall.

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
| 2026-09 | 3741 | $9,101,485 | $6,998,577 | $5,287,599 | 13.2% |
| 2026-10 | 4354 | $10,831,480 | $8,230,850 | $5,838,228 | 14.7% |
| 2026-11 | 3680 | $9,690,187 | $7,412,378 | $5,432,882 | 13.5% |
| 2026-12 | 505 | $1,289,952 | $962,825 | $635,801 | 14.1% |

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
| 2026-06 | 46 | 0.4% | 22 / 30 |
| 2026-07 | 47 | 0.4% | 24 / 31 |
| 2026-08 | 646 | 4.9% | 29 / 31 |
| 2026-09 | 3741 | 28.2% | 30 / 30 |
| 2026-10 (largest) | 4354 | 32.8% | 31 / 31 |
| 2026-11 | 3680 | 27.7% | 30 / 30 |
| 2026-12 | 505 | 3.8% | 18 / 31 |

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
| 2026-09 | generated | 2143 | 58.0% | 12.7% |
| 2026-09 | regenerated | 1553 | 42.0% | 11.5% |
| 2026-10 | generated | 2749 | 63.6% | 15.2% |
| 2026-10 | regenerated | 1571 | 36.4% | 12.0% |
| 2026-11 | generated | 2639 | 72.1% | 13.9% |
| 2026-11 | regenerated | 1022 | 27.9% | 10.6% |
| 2026-12 | generated | 505 | 100.0% | 14.1% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2333 | $2,632 | $3,507,068 | 12.8% |
| M54.5 | Low back pain | 2349 | $2,354 | $3,189,389 | 13.3% |
| Z00.00 | General adult medical exam | 1793 | $3,028 | $3,098,432 | 14.1% |
| J06.9 | Acute upper respiratory infection | 2281 | $2,432 | $3,050,801 | 14.2% |
| E11.9 | Type 2 diabetes without complications | 2227 | $2,404 | $2,950,282 | 13.5% |
| R51 | Headache | 2297 | $2,384 | $2,918,085 | 14.1% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2349 | 13.3% | 12.0% to 14.8% | no |
| I10 | 2333 | 12.8% | 11.5% to 14.2% | no |
| R51 | 2297 | 14.1% | 12.8% to 15.6% | no |
| J06.9 | 2281 | 14.2% | 12.9% to 15.7% | no |
| E11.9 | 2227 | 13.5% | 12.1% to 14.9% | no |
| Z00.00 | 1793 | 14.1% | 12.5% to 15.7% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 43239 | 262 | 16.4% | $303,405 |
| R51 | 80053 | 262 | 12.2% | $12,273 |
| R51 | 93000 | 261 | 13.0% | $14,883 |
| M54.5 | 43239 | 255 | 14.5% | $288,641 |
| M54.5 | 85025 | 252 | 13.9% | $7,567 |
| I10 | 70450 | 251 | 12.3% | $95,719 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 10191 | 76.7% | $25,390,738 | $16,634,369 |
| adjusted | 1276 | 9.6% | $3,215,266 | $2,079,687 |
| denied | 1813 | 13.7% | $4,872,422 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 494 | missing prior authorization | 25.9% |
| 2026-10 | 641 | missing prior authorization | 25.3% |
| 2026-11 | 495 | out-of-network provider | 23.6% |
| 2026-12 | 71 | not medically necessary | 31.0% |

## Denial reasons

- not medically necessary (422)
- out-of-network provider (416)
- missing prior authorization (405)
- timely filing exceeded (385)
- duplicate claim (185)

## Plan mix

- EPO: 3402
- HMO: 3389
- PPO: 3299
- HDHP: 3190

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3402 | 13.8% | 54.0% |
| HMO | 3389 | 13.8% | 55.6% |
| PPO | 3299 | 13.1% | 55.4% |
| HDHP | 3190 | 13.9% | 58.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2867 | 22.5% | 16.2% |
| HMO | 2922 | 22.9% | 15.4% |
| EPO | 2932 | 23.2% | 15.3% |
| HDHP | 2746 | 22.2% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,872,422.39 | 14.5% |
| Network discount | $6,491,352.76 | 19.4% |
| Member share | $3,400,594.98 | 10.2% |
| Plan paid | $18,714,056.12 | 55.9% |
| Total billed | $33,478,426.25 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3299 | $149.12 | $2,575.84 | $32,447.11 |
| HMO | 3389 | $148.90 | $2,690.99 | $32,434.33 |
| HDHP | 3190 | $152.39 | $2,704.25 | $32,254.96 |
| EPO | 3402 | $147.30 | $2,573.47 | $31,915.64 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 13280 claims: chi2 = 1.185, df = 3, p = 0.7566. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 13280 claims: chi2 = 10.914, df = 5, p = 0.0531. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1997 members with claims: mean 6.65, variance 6.86, variance-to-mean ratio 1.032. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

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
| EPO | 3402 | 13.8% | 1,386,339.51 | 17.0% |
| HMO | 3389 | 13.8% | 1,266,687.68 | 14.7% |
| PPO | 3299 | 13.1% | 1,216,732.52 | 14.7% |
| HDHP | 3190 | 13.9% | 1,002,662.68 | 11.9% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 790 | 43.6% | 2,374,857.57 |
| clinical review | 422 | 23.3% | 1,045,771.27 |
| network / coverage | 416 | 22.9% | 1,128,441.39 |
| billing error | 185 | 10.2% | 323,352.16 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 10191 | 10191 | 84.9% | 77.5% |
| adjusted | 1276 | 1276 | 84.7% | 78.0% |
| denied | 1813 | 1629 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 385 | $1,218,737 | 25.0% | $3,166 |
| missing prior authorization | 405 | $1,156,120 | 23.7% | $2,855 |
| out-of-network provider | 416 | $1,128,441 | 23.2% | $2,713 |
| not medically necessary | 422 | $1,045,771 | 21.5% | $2,478 |
| duplicate claim | 185 | $323,352 | 6.6% | $1,748 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 375 (398 later claims)
- Later claims denied as duplicate: 185
- Later claims still paid: 197 ($408,972 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 13 | 0.7% | $19,859 | 0.1% |
| 2 claims | 59 | 2.9% | $183,236 | 1.0% |
| 3 claims | 139 | 7.0% | $494,914 | 2.6% |
| 4+ claims | 1786 | 89.4% | $18,016,047 | 96.3% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3849 | 29.0% | $149,293 | 0.8% | 13.4% |
| $100-$999 | 6173 | 46.5% | $1,123,088 | 6.0% | 13.7% |
| $1,000-$9,999 | 2158 | 16.2% | $2,179,829 | 11.7% | 13.7% |
| $10,000+ | 1100 | 8.3% | $15,261,846 | 81.5% | 14.4% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 13,280 | 13,280 | yes |
| claims: plan mix | 13,280 | 13,280 | yes |
| claims: plan performance | 13,280 | 13,280 | yes |
| claims: age bands | 13,280 | 13,280 | yes |
| claims: cost per member | 13,280 | 13,280 | yes |
| billed $: monthly view | 33,478,426.25 | 33,478,426.25 | yes |
| allowed $: monthly view | 25,582,410.31 | 25,582,410.31 | yes |
| paid $: monthly view | 18,714,056.12 | 18,714,056.12 | yes |
| paid $: age bands | 18,714,056.12 | 18,714,056.12 | yes |
| billed $: waterfall components | 33,478,426.25 | 33,478,426.25 | yes |
| paid $: waterfall | 18,714,056.12 | 18,714,056.12 | yes |
| denied claims: monthly view | 1,813 | 1,813 | yes |
| denied claims: reasons | 1,813 | 1,813 | yes |
| claims by status: adjusted | 1,276 | 1,276 | yes |
| claims by status: denied | 1,813 | 1,813 | yes |
| claims by status: paid | 10,191 | 10,191 | yes |
| paid $ by status: adjusted | 2,079,686.68 | 2,079,686.68 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 16,634,369.44 | 16,634,369.44 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 8143 |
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
| HDHP | 470 | 3190 | 6.79 | $10,481 |
| HMO | 508 | 3389 | 6.67 | $9,449 |
| PPO | 504 | 3299 | 6.55 | $9,114 |
| EPO | 515 | 3402 | 6.61 | $8,533 |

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
| 27447 | 941 | $23,350,996 | $18,038,497 | 77.2% |
| 70450 | 1162 | $764,098 | $590,452 | 77.3% |
| 99213 | 1177 | $141,239 | $109,148 | 77.3% |
| 99214 | 1130 | $189,910 | $147,183 | 77.5% |
| 43239 | 1202 | $2,489,037 | $1,931,218 | 77.6% |
| 93000 | 1226 | $122,486 | $95,037 | 77.6% |

## Paid-amount concentration

Share of total paid (13280 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 133 | 17.2% |
| top 5% | 664 | 65.2% |
| top 10% | 1328 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 422 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 416 | 99285 (12%), 93000 (12%), 80053 (11%) |
| missing prior authorization | 405 | 70450 (12%), 85025 (12%), 99213 (10%) |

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
| 27447 | 1100 | $24,900 | $15,261,846 | 14.4% |
| 43239 | 1406 | $2,067 | $1,632,983 | 14.5% |
| 99285 | 1377 | $1,053 | $828,972 | 13.7% |
| 70450 | 1335 | $655 | $501,764 | 13.0% |
| 99214 | 1311 | $168 | $125,009 | 13.8% |

## Member utilization

1925 of 1997 synthetic members have 3+ claims and account for 98.9% of paid dollars.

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
| EPO | 470 | not medically necessary | 114 |
| HDHP | 444 | missing prior authorization | 103 |
| HMO | 467 | not medically necessary | 110 |
| PPO | 432 | not medically necessary | 106 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3402 | 13.8% | 12.7% to 15.0% | no |
| HMO | 3389 | 13.8% | 12.7% to 15.0% | no |
| PPO | 3299 | 13.1% | 12.0% to 14.3% | no |
| HDHP | 3190 | 13.9% | 12.8% to 15.2% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $244 | $1,578 | $1,399 | $1,647 | $1,388 | $1,621 |
| HDHP | $312 | $1,970 | $1,778 | $1,747 | $1,699 | $1,901 |
| HMO | $277 | $1,760 | $1,764 | $1,570 | $1,759 | $1,564 |
| PPO | $248 | $1,416 | $1,684 | $1,306 | $1,747 | $1,861 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.7%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.7%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1416 | 13.4% | 11.7% to 15.3% | no |
| 43239 | 1406 | 14.5% | 12.8% to 16.4% | no |
| 99285 | 1377 | 13.7% | 12.0% to 15.6% | no |
| 99213 | 1358 | 13.3% | 11.6% to 15.2% | no |
| 85025 | 1339 | 13.7% | 12.0% to 15.7% | no |
| 70450 | 1335 | 13.0% | 11.3% to 14.9% | no |
| 80053 | 1332 | 13.0% | 11.3% to 14.9% | no |
| 99214 | 1311 | 13.8% | 12.0% to 15.8% | no |
| 97110 | 1306 | 13.7% | 11.9% to 15.7% | no |
| 27447 | 1100 | 14.4% | 12.5% to 16.7% | no |

## Denial-reason mix by procedure

Among 1813 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 35.295, df = 36, p = 0.502, Cramer's V = 0.0698. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1202 | 22.4% | 15.4% | $1,607 |
| 27447 | 941 | 22.8% | 15.4% | $19,170 |
| 93000 | 1226 | 22.4% | 15.3% | $78 |
| 99285 | 1188 | 22.3% | 15.3% | $824 |
| 99213 | 1177 | 22.7% | 15.3% | $93 |
| 85025 | 1155 | 22.3% | 15.1% | $41 |
| 97110 | 1127 | 22.4% | 15.1% | $93 |
| 99214 | 1130 | 22.5% | 15.1% | $130 |
| 70450 | 1162 | 22.7% | 15.0% | $508 |
| 80053 | 1159 | 22.0% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1925). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 761 | 39.5% |
| 1 denial | 701 | 36.4% |
| 2+ denials | 463 | 24.1% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2364 | 303 | 12.8% | out-of-network provider |
| 18-29 | 2072 | 261 | 12.6% | not medically necessary |
| 30-44 | 2155 | 286 | 13.3% | out-of-network provider |
| 45-59 | 2177 | 304 | 14.0% | out-of-network provider |
| 60-74 | 2273 | 310 | 13.6% | not medically necessary |
| 75+ | 2239 | 349 | 15.6% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +479.1% | +461.8% | +1.29 pp |
| 2026-10 | +16.4% | +10.4% | +1.52 pp |
| 2026-11 | -15.5% | -6.9% | -1.27 pp |

## Potential duplicate services

375 groups share a member, procedure and service date (review queue, not a quality failure).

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
