# Healthcare Data - claims pipeline report

Generated 2026-12-15 23:06 UTC. All data is synthetic - no real member, patient or plan information.

**12440 claims** in store. Billed $31,017,387, paid $17,307,109, denied 1686 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table). 2026-12 is month to date (latest stored service date: 2026-12-15). Do not compare that total with a full month.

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
| 2026-09 | 3607 | $8,696,018 | $6,675,688 | $5,034,422 | 13.2% |
| 2026-10 | 4068 | $10,143,087 | $7,733,131 | $5,474,679 | 14.5% |
| 2026-11 | 3422 | $8,741,052 | $6,679,101 | $4,888,927 | 13.4% |
| 2026-12 | 343 | $871,908 | $645,254 | $389,535 | 14.0% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.1% |
| 2025-12 | 44 | 0.4% |
| 2026-01 | 31 | 0.2% |
| 2026-02 | 32 | 0.3% |
| 2026-03 | 45 | 0.4% |
| 2026-04 | 48 | 0.4% |
| 2026-05 | 43 | 0.4% |
| 2026-06 | 46 | 0.4% |
| 2026-07 | 47 | 0.4% |
| 2026-08 | 646 | 5.2% |
| 2026-09 | 3607 | 29.0% |
| 2026-10 (largest) | 4068 | 32.7% |
| 2026-11 | 3422 | 27.5% |
| 2026-12 | 343 | 2.8% |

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
| 2026-09 | generated | 2009 | 56.4% | 12.6% |
| 2026-09 | regenerated | 1553 | 43.6% | 11.5% |
| 2026-10 | generated | 2463 | 61.1% | 14.9% |
| 2026-10 | regenerated | 1571 | 38.9% | 12.0% |
| 2026-11 | generated | 2381 | 70.0% | 13.9% |
| 2026-11 | regenerated | 1022 | 30.0% | 10.6% |
| 2026-12 | generated | 343 | 100.0% | 14.0% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2175 | $2,533 | $3,183,095 | 12.6% |
| M54.5 | Low back pain | 2199 | $2,333 | $2,964,525 | 13.4% |
| Z00.00 | General adult medical exam | 1655 | $3,058 | $2,876,901 | 13.7% |
| J06.9 | Acute upper respiratory infection | 2142 | $2,414 | $2,840,119 | 14.0% |
| R51 | Headache | 2177 | $2,373 | $2,734,070 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2092 | $2,379 | $2,708,399 | 13.6% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2199 | 13.4% | 12.0% to 14.9% | no |
| R51 | 2177 | 14.1% | 12.8% to 15.7% | no |
| I10 | 2175 | 12.6% | 11.2% to 14.0% | no |
| J06.9 | 2142 | 14.0% | 12.6% to 15.5% | no |
| E11.9 | 2092 | 13.6% | 12.2% to 15.1% | no |
| Z00.00 | 1655 | 13.7% | 12.1% to 15.5% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 253 | 12.7% | $11,744 |
| R51 | 93000 | 251 | 12.3% | $14,369 |
| R51 | 43239 | 244 | 16.4% | $282,261 |
| M54.5 | 43239 | 240 | 14.6% | $271,996 |
| J06.9 | 93000 | 238 | 11.8% | $13,875 |
| M54.5 | 85025 | 238 | 13.0% | $7,228 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 9543 | 76.7% | $23,512,421 | $15,376,644 |
| adjusted | 1211 | 9.7% | $2,988,701 | $1,930,464 |
| denied | 1686 | 13.6% | $4,516,264 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 477 | missing prior authorization | 26.2% |
| 2026-10 | 590 | missing prior authorization | 26.4% |
| 2026-11 | 459 | timely filing exceeded | 24.0% |
| 2026-12 | 48 | not medically necessary | 27.1% |

## Denial reasons

- out-of-network provider (393)
- not medically necessary (389)
- missing prior authorization (381)
- timely filing exceeded (357)
- duplicate claim (166)

## Plan mix

- EPO: 3201
- HMO: 3153
- PPO: 3094
- HDHP: 2992

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3201 | 13.8% | 54.2% |
| HMO | 3153 | 13.6% | 55.1% |
| PPO | 3094 | 13.1% | 55.1% |
| HDHP | 2992 | 13.7% | 58.7% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2689 | 22.7% | 16.4% |
| HMO | 2724 | 23.0% | 15.4% |
| EPO | 2758 | 23.1% | 15.3% |
| HDHP | 2583 | 22.4% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,516,264.35 | 14.6% |
| Network discount | $6,037,815.53 | 19.5% |
| Member share | $3,156,197.71 | 10.2% |
| Plan paid | $17,307,108.97 | 55.8% |
| Total billed | $31,017,386.56 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3094 | $148.85 | $2,544.65 | $32,475.80 |
| HMO | 3153 | $148.37 | $2,645.20 | $32,470.10 |
| HDHP | 2992 | $151.37 | $2,705.57 | $32,250.44 |
| EPO | 3201 | $147.22 | $2,561.24 | $31,588.23 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 12440 claims: chi2 = 0.833, df = 3, p = 0.8416. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 12440 claims: chi2 = 12.055, df = 5, p = 0.034. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1996 members with claims: mean 6.232, variance 6.475, variance-to-mean ratio 1.039. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.38 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.38 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.38 | 1.52x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.97 | 1.52x |
| CLM-61121-B09-000026 | 85025 | 79.64 | 52.38 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3201 | 13.8% | 1,262,351.04 | 16.8% |
| HMO | 3153 | 13.6% | 1,206,818.92 | 15.4% |
| PPO | 3094 | 13.1% | 1,141,287.19 | 14.8% |
| HDHP | 2992 | 13.7% | 905,807.20 | 11.4% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 738 | 43.8% | 2,246,511.46 |
| network / coverage | 393 | 23.3% | 1,049,738.61 |
| clinical review | 389 | 23.1% | 958,877.51 |
| billing error | 166 | 9.8% | 261,136.77 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 9543 | 9543 | 84.8% | 77.5% |
| adjusted | 1211 | 1211 | 84.7% | 78.1% |
| denied | 1686 | 1521 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 357 | $1,157,544 | 25.6% | $3,242 |
| missing prior authorization | 381 | $1,088,967 | 24.1% | $2,858 |
| out-of-network provider | 393 | $1,049,739 | 23.2% | $2,671 |
| not medically necessary | 389 | $958,878 | 21.2% | $2,465 |
| duplicate claim | 166 | $261,137 | 5.8% | $1,573 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 346 (367 later claims)
- Later claims denied as duplicate: 166
- Later claims still paid: 185 ($359,628 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 24 | 1.2% | $23,317 | 0.1% |
| 2 claims | 81 | 4.1% | $316,087 | 1.8% |
| 3 claims | 166 | 8.3% | $553,077 | 3.2% |
| 4+ claims | 1725 | 86.4% | $16,414,628 | 94.8% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3623 | 29.1% | $141,104 | 0.8% | 13.3% |
| $100-$999 | 5780 | 46.5% | $1,052,426 | 6.1% | 13.5% |
| $1,000-$9,999 | 2021 | 16.2% | $2,036,540 | 11.8% | 13.7% |
| $10,000+ | 1016 | 8.2% | $14,077,040 | 81.3% | 14.6% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 12,440 | 12,440 | yes |
| claims: plan mix | 12,440 | 12,440 | yes |
| claims: plan performance | 12,440 | 12,440 | yes |
| claims: age bands | 12,440 | 12,440 | yes |
| claims: cost per member | 12,440 | 12,440 | yes |
| billed $: monthly view | 31,017,386.56 | 31,017,386.56 | yes |
| allowed $: monthly view | 23,710,955.6 | 23,710,955.6 | yes |
| paid $: monthly view | 17,307,108.97 | 17,307,108.97 | yes |
| paid $: age bands | 17,307,108.97 | 17,307,108.97 | yes |
| billed $: waterfall components | 31,017,386.56 | 31,017,386.56 | yes |
| paid $: waterfall | 17,307,108.97 | 17,307,108.97 | yes |
| denied claims: monthly view | 1,686 | 1,686 | yes |
| denied claims: reasons | 1,686 | 1,686 | yes |
| claims by status: adjusted | 1,211 | 1,211 | yes |
| claims by status: denied | 1,686 | 1,686 | yes |
| claims by status: paid | 9,543 | 9,543 | yes |
| paid $ by status: adjusted | 1,930,464.48 | 1,930,464.48 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 15,376,644.49 | 15,376,644.49 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 7303 |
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
| HDHP | 470 | 2992 | 6.37 | $9,896 |
| HMO | 508 | 3153 | 6.21 | $8,496 |
| PPO | 504 | 3094 | 6.14 | $8,456 |
| EPO | 514 | 3201 | 6.23 | $7,935 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 7 | 5 | 71.4% |
| MBR-0150 | 10 | 5 | 50.0% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-0752 | 8 | 4 | 50.0% |
| MBR-0786 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 868 | $21,581,251 | $16,648,462 | 77.1% |
| 70450 | 1082 | $710,715 | $549,807 | 77.4% |
| 99213 | 1104 | $132,366 | $102,442 | 77.4% |
| 43239 | 1122 | $2,322,882 | $1,801,140 | 77.5% |
| 93000 | 1158 | $115,648 | $89,727 | 77.6% |
| 97110 | 1062 | $127,619 | $99,023 | 77.6% |

## Paid-amount concentration

Share of total paid (12440 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 125 | 17.4% |
| top 5% | 622 | 65.7% |
| top 10% | 1244 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 393 | 99285 (12%), 93000 (12%), 80053 (11%) |
| not medically necessary | 389 | 43239 (13%), 99285 (12%), 99213 (11%) |
| missing prior authorization | 381 | 70450 (12%), 85025 (11%), 43239 (10%) |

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
| 27447 | 1016 | $24,928 | $14,077,040 | 14.6% |
| 43239 | 1310 | $2,066 | $1,521,730 | 14.3% |
| 99285 | 1298 | $1,054 | $781,420 | 13.7% |
| 70450 | 1237 | $654 | $466,844 | 12.5% |
| 99214 | 1239 | $168 | $118,508 | 13.6% |

## Member utilization

1891 of 1996 synthetic members have 3+ claims and account for 98.0% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 15 | $33,894 |
| MBR-1200 | 15 | $20,251 |
| MBR-0297 | 15 | $5,095 |
| MBR-0963 | 14 | $60,406 |
| MBR-0675 | 14 | $37,792 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 443 | not medically necessary | 109 |
| HDHP | 409 | missing prior authorization | 97 |
| HMO | 429 | out-of-network provider | 102 |
| PPO | 405 | not medically necessary | 98 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3201 | 13.8% | 12.7% to 15.1% | no |
| HMO | 3153 | 13.6% | 12.4% to 14.8% | no |
| PPO | 3094 | 13.1% | 11.9% to 14.3% | no |
| HDHP | 2992 | 13.7% | 12.5% to 14.9% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $249 | $1,562 | $1,331 | $1,684 | $1,385 | $1,555 |
| HDHP | $323 | $2,012 | $1,846 | $1,694 | $1,646 | $1,942 |
| HMO | $273 | $1,740 | $1,717 | $1,556 | $1,620 | $1,520 |
| PPO | $242 | $1,426 | $1,604 | $1,273 | $1,757 | $1,873 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1333 | 13.1% | 11.4% to 15.0% | no |
| 43239 | 1310 | 14.3% | 12.6% to 16.4% | no |
| 99285 | 1298 | 13.7% | 11.9% to 15.7% | no |
| 99213 | 1275 | 13.4% | 11.7% to 15.4% | no |
| 80053 | 1251 | 13.1% | 11.3% to 15.1% | no |
| 85025 | 1248 | 13.5% | 11.7% to 15.5% | no |
| 99214 | 1239 | 13.6% | 11.8% to 15.6% | no |
| 70450 | 1237 | 12.5% | 10.8% to 14.5% | no |
| 97110 | 1233 | 13.9% | 12.0% to 15.9% | no |
| 27447 | 1016 | 14.6% | 12.5% to 16.9% | no |

## Denial-reason mix by procedure

Among 1686 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 34.88, df = 36, p = 0.5217, Cramer's V = 0.0719. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1122 | 22.5% | 15.5% | $1,605 |
| 27447 | 868 | 22.9% | 15.4% | $19,180 |
| 93000 | 1158 | 22.4% | 15.3% | $77 |
| 99213 | 1104 | 22.6% | 15.3% | $93 |
| 99285 | 1120 | 22.4% | 15.2% | $823 |
| 97110 | 1062 | 22.4% | 15.1% | $93 |
| 70450 | 1082 | 22.6% | 15.1% | $508 |
| 85025 | 1080 | 22.3% | 15.1% | $41 |
| 99214 | 1071 | 22.4% | 15.1% | $130 |
| 80053 | 1087 | 21.9% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1891). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 791 | 41.8% |
| 1 denial | 678 | 35.9% |
| 2+ denials | 422 | 22.3% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2220 | 280 | 12.6% | out-of-network provider |
| 18-29 | 1945 | 243 | 12.5% | not medically necessary |
| 30-44 | 2015 | 260 | 12.9% | out-of-network provider |
| 45-59 | 2031 | 280 | 13.8% | out-of-network provider |
| 60-74 | 2133 | 296 | 13.9% | not medically necessary |
| 75+ | 2096 | 327 | 15.6% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +458.4% | +434.9% | +1.30 pp |
| 2026-10 | +12.8% | +8.7% | +1.28 pp |
| 2026-11 | -15.9% | -10.7% | -1.09 pp |

## Potential duplicate services

346 groups share a member, procedure and service date (review queue, not a quality failure).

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
