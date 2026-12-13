# Healthcare Data - claims pipeline report

Generated 2026-12-13 20:54 UTC. All data is synthetic - no real member, patient or plan information.

**11840 claims** in store. Billed $29,496,164, paid $16,479,010, denied 1610 overall.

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
| 2026-09 | 3501 | $8,485,562 | $6,514,440 | $4,921,213 | 13.3% |
| 2026-10 | 3857 | $9,469,659 | $7,225,434 | $5,125,389 | 14.5% |
| 2026-11 | 3222 | $8,275,729 | $6,334,231 | $4,607,832 | 13.5% |
| 2026-12 | 260 | $699,892 | $516,481 | $305,030 | 15.4% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.1% |
| 2025-12 | 44 | 0.4% |
| 2026-01 | 31 | 0.3% |
| 2026-02 | 32 | 0.3% |
| 2026-03 | 45 | 0.4% |
| 2026-04 | 48 | 0.4% |
| 2026-05 | 43 | 0.4% |
| 2026-06 | 46 | 0.4% |
| 2026-07 | 47 | 0.4% |
| 2026-08 | 646 | 5.5% |
| 2026-09 | 3501 | 29.6% |
| 2026-10 (largest) | 3857 | 32.6% |
| 2026-11 | 3222 | 27.2% |
| 2026-12 | 260 | 2.2% |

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
| 2026-09 | generated | 1903 | 55.1% | 12.8% |
| 2026-09 | regenerated | 1553 | 44.9% | 11.5% |
| 2026-10 | generated | 2252 | 58.9% | 14.9% |
| 2026-10 | regenerated | 1571 | 41.1% | 12.0% |
| 2026-11 | generated | 2181 | 68.1% | 14.1% |
| 2026-11 | regenerated | 1022 | 31.9% | 10.6% |
| 2026-12 | generated | 260 | 100.0% | 15.4% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2079 | $2,491 | $2,965,571 | 12.6% |
| M54.5 | Low back pain | 2098 | $2,312 | $2,790,933 | 13.6% |
| J06.9 | Acute upper respiratory infection | 2030 | $2,455 | $2,755,507 | 14.1% |
| Z00.00 | General adult medical exam | 1577 | $3,054 | $2,753,203 | 13.8% |
| R51 | Headache | 2073 | $2,384 | $2,621,569 | 14.2% |
| E11.9 | Type 2 diabetes without complications | 1983 | $2,383 | $2,592,228 | 13.3% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2098 | 13.6% | 12.2% to 15.2% | no |
| I10 | 2079 | 12.6% | 11.2% to 14.1% | no |
| R51 | 2073 | 14.2% | 12.8% to 15.8% | no |
| J06.9 | 2030 | 14.1% | 12.7% to 15.7% | no |
| E11.9 | 1983 | 13.3% | 11.9% to 14.9% | no |
| Z00.00 | 1577 | 13.8% | 12.2% to 15.6% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 245 | 12.7% | $11,296 |
| R51 | 93000 | 239 | 11.7% | $13,807 |
| R51 | 43239 | 232 | 16.0% | $270,018 |
| M54.5 | 43239 | 231 | 14.3% | $261,352 |
| M54.5 | 85025 | 229 | 13.1% | $6,983 |
| E11.9 | 93000 | 225 | 13.3% | $12,602 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 9080 | 76.7% | $22,390,032 | $14,648,751 |
| adjusted | 1150 | 9.7% | $2,836,483 | $1,830,259 |
| denied | 1610 | 13.6% | $4,269,649 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 466 | missing prior authorization | 26.4% |
| 2026-10 | 558 | missing prior authorization | 27.1% |
| 2026-11 | 434 | out-of-network provider | 23.7% |
| 2026-12 | 40 | not medically necessary | 30.0% |

## Denial reasons

- out-of-network provider (374)
- not medically necessary (374)
- missing prior authorization (371)
- timely filing exceeded (339)
- duplicate claim (152)

## Plan mix

- EPO: 3043
- HMO: 3015
- PPO: 2938
- HDHP: 2844

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3043 | 14.0% | 54.5% |
| HMO | 3015 | 13.7% | 55.3% |
| PPO | 2938 | 13.1% | 54.6% |
| HDHP | 2844 | 13.6% | 58.9% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2554 | 22.6% | 16.5% |
| HMO | 2602 | 22.7% | 15.6% |
| EPO | 2616 | 23.3% | 15.2% |
| HDHP | 2458 | 22.4% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,269,649.15 | 14.5% |
| Network discount | $5,735,574.38 | 19.4% |
| Member share | $3,011,930.93 | 10.2% |
| Plan paid | $16,479,009.64 | 55.9% |
| Total billed | $29,496,164.10 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 2938 | $148.94 | $2,541.28 | $32,544.05 |
| HDHP | 2844 | $152.47 | $2,795.13 | $32,522.79 |
| HMO | 3015 | $148.67 | $2,627.11 | $32,416.97 |
| EPO | 3043 | $146.98 | $2,543.83 | $31,545.34 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 11840 claims: chi2 = 1.212, df = 3, p = 0.75. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 11840 claims: chi2 = 13.061, df = 5, p = 0.0228. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1995 members with claims: mean 5.935, variance 6.104, variance-to-mean ratio 1.029. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.34 | 1.53x |
| CLM-61126-B01-000009 | 85025 | 79.83 | 52.34 | 1.53x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.34 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.34 | 1.52x |
| CLM-61117-B05-000050 | 85025 | 79.30 | 52.34 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3043 | 14.0% | 1,146,515.75 | 16.1% |
| HMO | 3015 | 13.7% | 1,132,958.06 | 15.3% |
| PPO | 2938 | 13.1% | 1,128,954.51 | 15.5% |
| HDHP | 2844 | 13.6% | 861,220.83 | 11.2% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 710 | 44.1% | 2,117,184.15 |
| clinical review | 374 | 23.2% | 918,594.10 |
| network / coverage | 374 | 23.2% | 982,189.41 |
| billing error | 152 | 9.4% | 251,681.49 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 9080 | 9080 | 84.9% | 77.5% |
| adjusted | 1150 | 1150 | 84.6% | 78.1% |
| denied | 1610 | 1459 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 339 | $1,081,451 | 25.3% | $3,190 |
| missing prior authorization | 371 | $1,035,733 | 24.3% | $2,792 |
| out-of-network provider | 374 | $982,189 | 23.0% | $2,626 |
| not medically necessary | 374 | $918,594 | 21.5% | $2,456 |
| duplicate claim | 152 | $251,681 | 5.9% | $1,656 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 325 (346 later claims)
- Later claims denied as duplicate: 152
- Later claims still paid: 178 ($346,541 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 33 | 1.7% | $68,040 | 0.4% |
| 2 claims | 98 | 4.9% | $336,642 | 2.0% |
| 3 claims | 190 | 9.5% | $632,387 | 3.8% |
| 4+ claims | 1674 | 83.9% | $15,441,941 | 93.7% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3443 | 29.1% | $133,884 | 0.8% | 13.3% |
| $100-$999 | 5492 | 46.4% | $1,000,824 | 6.1% | 13.7% |
| $1,000-$9,999 | 1941 | 16.4% | $1,958,762 | 11.9% | 13.5% |
| $10,000+ | 964 | 8.1% | $13,385,540 | 81.2% | 14.5% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 11,840 | 11,840 | yes |
| claims: plan mix | 11,840 | 11,840 | yes |
| claims: plan performance | 11,840 | 11,840 | yes |
| claims: age bands | 11,840 | 11,840 | yes |
| claims: cost per member | 11,840 | 11,840 | yes |
| paid $: monthly view | 16,479,009.64 | 16,479,009.64 | yes |
| paid $: age bands | 16,479,016.64 | 16,479,009.64 | yes |
| denied claims: monthly view | 1,610 | 1,610 | yes |
| denied claims: reasons | 1,610 | 1,610 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 6703 |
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
| HDHP | 470 | 2844 | 6.05 | $9,666 |
| HMO | 508 | 3015 | 5.94 | $8,050 |
| PPO | 504 | 2938 | 5.83 | $7,874 |
| EPO | 513 | 3043 | 5.93 | $7,560 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 10 | 5 | 50.0% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0752 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 824 | $20,516,043 | $15,837,594 | 77.2% |
| 70450 | 1028 | $676,207 | $523,266 | 77.4% |
| 93000 | 1094 | $109,149 | $84,512 | 77.4% |
| 99214 | 1019 | $170,956 | $132,441 | 77.5% |
| 99213 | 1037 | $124,209 | $96,278 | 77.5% |
| 43239 | 1075 | $2,224,577 | $1,725,592 | 77.6% |

## Paid-amount concentration

Share of total paid (11840 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 119 | 17.4% |
| top 5% | 592 | 65.7% |
| top 10% | 1184 | 85.2% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 374 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 374 | 99285 (13%), 93000 (12%), 80053 (11%) |
| missing prior authorization | 371 | 70450 (12%), 85025 (12%), 43239 (11%) |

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
| 27447 | 964 | $24,951 | $13,385,540 | 14.5% |
| 43239 | 1254 | $2,065 | $1,457,533 | 14.3% |
| 99285 | 1244 | $1,058 | $755,626 | 13.3% |
| 70450 | 1178 | $655 | $444,340 | 12.7% |
| 99214 | 1179 | $168 | $112,518 | 13.6% |

## Member utilization

1864 of 1995 synthetic members have 3+ claims and account for 97.5% of paid dollars.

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
| EPO | 427 | not medically necessary | 106 |
| HDHP | 386 | missing prior authorization | 95 |
| HMO | 413 | not medically necessary | 98 |
| PPO | 384 | not medically necessary | 92 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3043 | 14.0% | 12.8% to 15.3% | no |
| HMO | 3015 | 13.7% | 12.5% to 15.0% | no |
| PPO | 2938 | 13.1% | 11.9% to 14.3% | no |
| HDHP | 2844 | 13.6% | 12.4% to 14.9% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $248 | $1,592 | $1,359 | $1,639 | $1,364 | $1,561 |
| HDHP | $337 | $1,950 | $1,891 | $1,773 | $1,716 | $2,031 |
| HMO | $269 | $1,806 | $1,775 | $1,450 | $1,642 | $1,437 |
| PPO | $247 | $1,389 | $1,674 | $1,294 | $1,765 | $1,687 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1261 | 13.2% | 11.5% to 15.2% | no |
| 43239 | 1254 | 14.3% | 12.4% to 16.3% | no |
| 99285 | 1244 | 13.3% | 11.6% to 15.3% | no |
| 99213 | 1203 | 13.8% | 12.0% to 15.9% | no |
| 80053 | 1202 | 13.4% | 11.6% to 15.4% | no |
| 85025 | 1191 | 13.5% | 11.7% to 15.6% | no |
| 99214 | 1179 | 13.6% | 11.7% to 15.6% | no |
| 70450 | 1178 | 12.7% | 10.9% to 14.8% | no |
| 97110 | 1164 | 13.8% | 11.9% to 15.8% | no |
| 27447 | 964 | 14.5% | 12.4% to 16.9% | no |

## Denial-reason mix by procedure

Among 1610 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 33.859, df = 36, p = 0.5708, Cramer's V = 0.0725. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1075 | 22.4% | 15.5% | $1,605 |
| 27447 | 824 | 22.8% | 15.5% | $19,220 |
| 99213 | 1037 | 22.5% | 15.4% | $93 |
| 93000 | 1094 | 22.6% | 15.3% | $77 |
| 97110 | 1004 | 22.4% | 15.2% | $93 |
| 99285 | 1078 | 22.4% | 15.2% | $826 |
| 70450 | 1028 | 22.6% | 15.1% | $509 |
| 85025 | 1030 | 22.2% | 15.0% | $41 |
| 99214 | 1019 | 22.5% | 15.0% | $130 |
| 80053 | 1041 | 21.9% | 14.9% | $62 |

## Member denial experience

Members with 3+ claims (1864). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 809 | 43.4% |
| 1 denial | 652 | 35.0% |
| 2+ denials | 403 | 21.6% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2113 | 266 | 12.6% | out-of-network provider |
| 18-29 | 1850 | 230 | 12.4% | not medically necessary |
| 30-44 | 1923 | 249 | 13.0% | out-of-network provider |
| 45-59 | 1930 | 268 | 13.9% | out-of-network provider |
| 60-74 | 2028 | 282 | 13.9% | not medically necessary |
| 75+ | 1996 | 315 | 15.8% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +442.0% | +422.9% | +1.39 pp |
| 2026-10 | +10.2% | +4.2% | +1.16 pp |
| 2026-11 | -16.5% | -10.1% | -1.00 pp |

## Potential duplicate services

325 groups share a member, procedure and service date (review queue, not a quality failure).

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
