# Healthcare Data - claims pipeline report

Generated 2026-12-11 23:46 UTC. All data is synthetic - no real member, patient or plan information.

**11300 claims** in store. Billed $27,590,145, paid $15,520,496, denied 1528 overall.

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
| 2026-09 | 3386 | $8,080,229 | $6,208,931 | $4,701,758 | 13.3% |
| 2026-10 | 3693 | $8,763,099 | $6,676,203 | $4,788,711 | 14.3% |
| 2026-11 | 3028 | $7,664,077 | $5,881,319 | $4,277,878 | 13.4% |
| 2026-12 | 193 | $517,417 | $387,901 | $232,603 | 17.1% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.4% |
| 2026-01 | 31 | 0.3% |
| 2026-02 | 32 | 0.3% |
| 2026-03 | 45 | 0.4% |
| 2026-04 | 48 | 0.4% |
| 2026-05 | 43 | 0.4% |
| 2026-06 | 46 | 0.4% |
| 2026-07 | 47 | 0.4% |
| 2026-08 | 646 | 5.7% |
| 2026-09 | 3386 | 30.0% |
| 2026-10 (largest) | 3693 | 32.7% |
| 2026-11 | 3028 | 26.8% |
| 2026-12 | 193 | 1.7% |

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
| 2026-09 | generated | 1788 | 53.5% | 12.6% |
| 2026-09 | regenerated | 1553 | 46.5% | 11.5% |
| 2026-10 | generated | 2088 | 57.1% | 14.7% |
| 2026-10 | regenerated | 1571 | 42.9% | 12.0% |
| 2026-11 | generated | 1987 | 66.0% | 14.0% |
| 2026-11 | regenerated | 1022 | 34.0% | 10.6% |
| 2026-12 | generated | 193 | 100.0% | 17.1% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1995 | $2,479 | $2,834,455 | 12.5% |
| J06.9 | Acute upper respiratory infection | 1942 | $2,423 | $2,621,488 | 14.2% |
| M54.5 | Low back pain | 1998 | $2,222 | $2,578,851 | 13.3% |
| R51 | Headache | 1986 | $2,374 | $2,551,753 | 14.0% |
| Z00.00 | General adult medical exam | 1493 | $2,955 | $2,515,609 | 13.9% |
| E11.9 | Type 2 diabetes without complications | 1886 | $2,318 | $2,418,340 | 13.3% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 1998 | 13.3% | 11.9% to 14.9% | no |
| I10 | 1995 | 12.5% | 11.2% to 14.1% | no |
| R51 | 1986 | 14.0% | 12.5% to 15.5% | no |
| J06.9 | 1942 | 14.2% | 12.7% to 15.8% | no |
| E11.9 | 1886 | 13.3% | 11.8% to 14.9% | no |
| Z00.00 | 1493 | 13.9% | 12.3% to 15.8% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 239 | 12.6% | $11,043 |
| R51 | 93000 | 233 | 12.0% | $13,397 |
| M54.5 | 85025 | 223 | 13.0% | $6,811 |
| R51 | 43239 | 223 | 16.1% | $258,869 |
| M54.5 | 43239 | 220 | 14.5% | $248,632 |
| M54.5 | 93000 | 219 | 12.3% | $12,586 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 8664 | 76.7% | $21,040,164 | $13,793,052 |
| adjusted | 1108 | 9.8% | $2,692,897 | $1,727,444 |
| denied | 1528 | 13.5% | $3,857,084 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 449 | missing prior authorization | 26.3% |
| 2026-10 | 529 | missing prior authorization | 26.7% |
| 2026-11 | 405 | out-of-network provider | 24.4% |
| 2026-12 | 33 | not medically necessary | 27.3% |

## Denial reasons

- out-of-network provider (358)
- not medically necessary (354)
- missing prior authorization (349)
- timely filing exceeded (326)
- duplicate claim (141)

## Plan mix

- EPO: 2905
- HMO: 2866
- PPO: 2802
- HDHP: 2727

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2905 | 13.9% | 54.4% |
| HMO | 2866 | 13.5% | 56.4% |
| PPO | 2802 | 13.0% | 55.1% |
| HDHP | 2727 | 13.7% | 58.9% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2438 | 22.6% | 16.3% |
| HMO | 2479 | 22.6% | 15.6% |
| EPO | 2501 | 23.5% | 15.2% |
| HDHP | 2354 | 22.2% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,857,084.21 | 14.0% |
| Network discount | $5,385,695.87 | 19.5% |
| Member share | $2,826,868.51 | 10.2% |
| Plan paid | $15,520,496.04 | 56.2% |
| Total billed | $27,590,144.63 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2727 | $151.22 | $2,689.57 | $32,397.35 |
| HMO | 2866 | $149.38 | $2,626.60 | $32,397.19 |
| PPO | 2802 | $148.85 | $2,517.52 | $32,189.25 |
| EPO | 2905 | $146.23 | $2,528.82 | $31,463.85 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 11300 claims: chi2 = 1.102, df = 3, p = 0.7765. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 11300 claims: chi2 = 12.938, df = 5, p = 0.024. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1995 members with claims: mean 5.664, variance 5.807, variance-to-mean ratio 1.025. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.45 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.45 | 1.52x |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.45 | 1.52x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.89 | 1.52x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.89 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2905 | 13.9% | 1,076,645.81 | 16.2% |
| PPO | 2802 | 13.0% | 1,002,054.89 | 14.9% |
| HMO | 2866 | 13.5% | 959,237.27 | 13.7% |
| HDHP | 2727 | 13.7% | 819,146.24 | 11.3% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 675 | 44.2% | 1,929,959.64 |
| network / coverage | 358 | 23.4% | 855,518.36 |
| clinical review | 354 | 23.2% | 827,727.40 |
| billing error | 141 | 9.2% | 243,878.81 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 8664 | 8664 | 84.9% | 77.5% |
| adjusted | 1108 | 1108 | 84.6% | 78.1% |
| denied | 1528 | 1388 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 326 | $993,963 | 25.8% | $3,049 |
| missing prior authorization | 349 | $935,997 | 24.3% | $2,682 |
| out-of-network provider | 358 | $855,518 | 22.2% | $2,390 |
| not medically necessary | 354 | $827,727 | 21.5% | $2,338 |
| duplicate claim | 141 | $243,879 | 6.3% | $1,730 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 306 (327 later claims)
- Later claims denied as duplicate: 141
- Later claims still paid: 170 ($317,336 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 41 | 2.1% | $100,550 | 0.7% |
| 2 claims | 124 | 6.2% | $319,130 | 2.1% |
| 3 claims | 217 | 10.9% | $844,464 | 5.4% |
| 4+ claims | 1613 | 80.8% | $14,256,352 | 91.9% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3298 | 29.2% | $128,226 | 0.8% | 13.4% |
| $100-$999 | 5260 | 46.6% | $962,109 | 6.2% | 13.5% |
| $1,000-$9,999 | 1842 | 16.3% | $1,861,455 | 12.0% | 13.5% |
| $10,000+ | 900 | 8.0% | $12,568,706 | 81.0% | 14.0% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 11,300 | 11,300 | yes |
| claims: plan mix | 11,300 | 11,300 | yes |
| claims: plan performance | 11,300 | 11,300 | yes |
| claims: age bands | 11,300 | 11,300 | yes |
| claims: cost per member | 11,300 | 11,300 | yes |
| paid $: monthly view | 15,520,496.04 | 15,520,496.04 | yes |
| paid $: age bands | 15,520,491.24 | 15,520,496.04 | yes |
| denied claims: monthly view | 1,528 | 1,528 | yes |
| denied claims: reasons | 1,528 | 1,528 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 6163 |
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
| HDHP | 470 | 2727 | 5.80 | $9,074 |
| HMO | 508 | 2866 | 5.64 | $7,744 |
| PPO | 504 | 2802 | 5.56 | $7,367 |
| EPO | 513 | 2905 | 5.66 | $7,034 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 9 | 5 | 55.6% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0093 | 8 | 4 | 50.0% |
| MBR-0296 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 774 | $19,236,469 | $14,861,702 | 77.3% |
| 43239 | 1023 | $2,122,917 | $1,643,619 | 77.4% |
| 99214 | 978 | $164,026 | $127,016 | 77.4% |
| 93000 | 1053 | $105,043 | $81,370 | 77.5% |
| 70450 | 987 | $648,781 | $502,671 | 77.5% |
| 99213 | 988 | $118,524 | $91,873 | 77.5% |

## Paid-amount concentration

Share of total paid (11300 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 113 | 17.5% |
| top 5% | 565 | 66.2% |
| top 10% | 1130 | 85.1% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 358 | 99285 (13%), 93000 (12%), 80053 (11%) |
| not medically necessary | 354 | 43239 (13%), 99285 (12%), 99213 (11%) |
| missing prior authorization | 349 | 70450 (11%), 85025 (11%), 97110 (11%) |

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
| 27447 | 900 | $24,887 | $12,568,706 | 14.0% |
| 43239 | 1194 | $2,069 | $1,388,393 | 14.3% |
| 99285 | 1184 | $1,056 | $719,094 | 13.3% |
| 70450 | 1126 | $654 | $426,578 | 12.3% |
| 99214 | 1133 | $168 | $107,850 | 13.7% |

## Member utilization

1830 of 1995 synthetic members have 3+ claims and account for 97.3% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0297 | 15 | $5,095 |
| MBR-0963 | 14 | $60,406 |
| MBR-1693 | 13 | $43,506 |
| MBR-0187 | 13 | $40,104 |
| MBR-1583 | 13 | $33,790 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 404 | not medically necessary | 100 |
| HDHP | 373 | missing prior authorization | 93 |
| HMO | 387 | not medically necessary | 90 |
| PPO | 364 | not medically necessary | 88 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2905 | 13.9% | 12.7% to 15.2% | no |
| HMO | 2866 | 13.5% | 12.3% to 14.8% | no |
| PPO | 2802 | 13.0% | 11.8% to 14.3% | no |
| HDHP | 2727 | 13.7% | 12.4% to 15.0% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $246 | $1,480 | $1,407 | $1,547 | $1,349 | $1,533 |
| HDHP | $322 | $1,926 | $1,940 | $1,609 | $1,703 | $1,968 |
| HMO | $268 | $1,867 | $1,769 | $1,480 | $1,594 | $1,491 |
| PPO | $248 | $1,363 | $1,659 | $1,275 | $1,716 | $1,640 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.5%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1213 | 13.2% | 11.4% to 15.2% | no |
| 43239 | 1194 | 14.3% | 12.4% to 16.4% | no |
| 99285 | 1184 | 13.3% | 11.5% to 15.4% | no |
| 80053 | 1157 | 13.5% | 11.6% to 15.6% | no |
| 85025 | 1144 | 13.6% | 11.7% to 15.7% | no |
| 99213 | 1144 | 13.6% | 11.8% to 15.8% | no |
| 99214 | 1133 | 13.7% | 11.8% to 15.8% | no |
| 70450 | 1126 | 12.3% | 10.5% to 14.4% | no |
| 97110 | 1105 | 13.8% | 11.8% to 15.9% | no |
| 27447 | 900 | 14.0% | 11.9% to 16.4% | no |

## Denial-reason mix by procedure

Among 1528 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 31.088, df = 36, p = 0.7012, Cramer's V = 0.0713. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1023 | 22.6% | 15.5% | $1,607 |
| 27447 | 774 | 22.7% | 15.4% | $19,201 |
| 93000 | 1053 | 22.5% | 15.3% | $77 |
| 99213 | 988 | 22.5% | 15.3% | $93 |
| 70450 | 987 | 22.5% | 15.1% | $509 |
| 97110 | 953 | 22.4% | 15.1% | $94 |
| 99285 | 1026 | 22.3% | 15.1% | $826 |
| 99214 | 978 | 22.6% | 15.1% | $130 |
| 85025 | 989 | 22.2% | 15.0% | $41 |
| 80053 | 1001 | 21.9% | 14.9% | $62 |

## Member denial experience

Members with 3+ claims (1830). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 817 | 44.6% |
| 1 denial | 644 | 35.2% |
| 2+ denials | 369 | 20.2% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2003 | 251 | 12.5% | out-of-network provider |
| 18-29 | 1770 | 218 | 12.3% | out-of-network provider |
| 30-44 | 1841 | 236 | 12.8% | out-of-network provider |
| 45-59 | 1832 | 253 | 13.8% | out-of-network provider |
| 60-74 | 1940 | 269 | 13.9% | not medically necessary |
| 75+ | 1914 | 301 | 15.7% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +424.2% | +399.6% | +1.34 pp |
| 2026-10 | +9.1% | +1.8% | +1.06 pp |
| 2026-11 | -18.0% | -10.7% | -0.95 pp |

## Potential duplicate services

306 groups share a member, procedure and service date (review queue, not a quality failure).

| Member | Procedure | Date | Claims | Paid |
| --- | --- | --- | ---: | ---: |
| MBR-1973 | 27447 | 2026-10-13 | 3 | $55,302 |
| MBR-0743 | 27447 | 2026-08-29 | 2 | $54,807 |
| MBR-0327 | 27447 | 2026-11-03 | 2 | $40,452 |
| MBR-1833 | 27447 | 2026-10-10 | 2 | $38,295 |
| MBR-0076 | 27447 | 2026-10-19 | 2 | $35,616 |

## Cost by age band

![Average paid by age band](age_band_costs.png)

![Monthly billed vs paid](monthly_financials.png)

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.
