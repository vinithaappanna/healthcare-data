# Healthcare Data - claims pipeline report

Generated 2026-12-15 03:03 UTC. All data is synthetic - no real member, patient or plan information.

**12200 claims** in store. Billed $30,369,452, paid $16,970,599, denied 1652 overall.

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
| 2026-09 | 3555 | $8,595,408 | $6,598,574 | $4,994,147 | 13.3% |
| 2026-10 | 3983 | $9,869,943 | $7,527,807 | $5,342,954 | 14.4% |
| 2026-11 | 3348 | $8,530,398 | $6,527,195 | $4,767,253 | 13.4% |
| 2026-12 | 314 | $808,381 | $595,918 | $346,699 | 14.0% |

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
| 2026-08 | 646 | 5.3% |
| 2026-09 | 3555 | 29.1% |
| 2026-10 (largest) | 3983 | 32.6% |
| 2026-11 | 3348 | 27.4% |
| 2026-12 | 314 | 2.6% |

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
| 2026-09 | generated | 1957 | 55.8% | 12.8% |
| 2026-09 | regenerated | 1553 | 44.2% | 11.5% |
| 2026-10 | generated | 2378 | 60.2% | 14.8% |
| 2026-10 | regenerated | 1571 | 39.8% | 12.0% |
| 2026-11 | generated | 2307 | 69.3% | 14.0% |
| 2026-11 | regenerated | 1022 | 30.7% | 10.6% |
| 2026-12 | generated | 314 | 100.0% | 14.0% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2143 | $2,516 | $3,112,370 | 12.5% |
| M54.5 | Low back pain | 2160 | $2,347 | $2,922,703 | 13.5% |
| Z00.00 | General adult medical exam | 1620 | $3,030 | $2,799,120 | 13.8% |
| J06.9 | Acute upper respiratory infection | 2096 | $2,410 | $2,792,475 | 14.0% |
| R51 | Headache | 2138 | $2,398 | $2,715,131 | 14.1% |
| E11.9 | Type 2 diabetes without complications | 2043 | $2,360 | $2,628,801 | 13.4% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2160 | 13.5% | 12.1% to 15.0% | no |
| I10 | 2143 | 12.5% | 11.2% to 14.0% | no |
| R51 | 2138 | 14.1% | 12.7% to 15.7% | no |
| J06.9 | 2096 | 14.0% | 12.6% to 15.6% | no |
| E11.9 | 2043 | 13.4% | 12.0% to 15.0% | no |
| Z00.00 | 1620 | 13.8% | 12.2% to 15.5% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 252 | 12.7% | $11,669 |
| R51 | 93000 | 246 | 12.2% | $14,116 |
| M54.5 | 43239 | 239 | 14.6% | $271,368 |
| R51 | 43239 | 237 | 15.6% | $276,148 |
| J06.9 | 93000 | 233 | 12.0% | $13,490 |
| M54.5 | 85025 | 233 | 12.9% | $7,110 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 9364 | 76.8% | $23,005,567 | $15,052,232 |
| adjusted | 1184 | 9.7% | $2,970,887 | $1,918,366 |
| denied | 1652 | 13.5% | $4,392,998 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 473 | missing prior authorization | 26.2% |
| 2026-10 | 574 | missing prior authorization | 26.7% |
| 2026-11 | 449 | timely filing exceeded | 23.8% |
| 2026-12 | 44 | not medically necessary | 27.3% |

## Denial reasons

- out-of-network provider (384)
- not medically necessary (381)
- missing prior authorization (377)
- timely filing exceeded (350)
- duplicate claim (160)

## Plan mix

- EPO: 3139
- HMO: 3097
- PPO: 3028
- HDHP: 2936

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3139 | 13.8% | 54.9% |
| HMO | 3097 | 13.6% | 54.9% |
| PPO | 3028 | 13.0% | 55.0% |
| HDHP | 2936 | 13.7% | 58.6% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2633 | 22.6% | 16.5% |
| HMO | 2676 | 22.9% | 15.5% |
| EPO | 2706 | 23.1% | 15.2% |
| HDHP | 2533 | 22.4% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,392,997.84 | 14.5% |
| Network discount | $5,904,990.64 | 19.4% |
| Member share | $3,100,864.89 | 10.2% |
| Plan paid | $16,970,598.95 | 55.9% |
| Total billed | $30,369,452.32 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 3028 | $148.93 | $2,545.81 | $32,586.50 |
| HMO | 3097 | $148.52 | $2,643.66 | $32,523.52 |
| HDHP | 2936 | $151.95 | $2,721.22 | $32,377.01 |
| EPO | 3139 | $146.94 | $2,535.06 | $31,479.09 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 12200 claims: chi2 = 0.902, df = 3, p = 0.825. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 12200 claims: chi2 = 12.604, df = 5, p = 0.0274. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1995 members with claims: mean 6.115, variance 6.319, variance-to-mean ratio 1.033. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.38 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.38 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.38 | 1.52x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.93 | 1.52x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.93 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| HMO | 3097 | 13.6% | 1,203,409.45 | 15.7% |
| EPO | 3139 | 13.8% | 1,152,380.26 | 15.8% |
| PPO | 3028 | 13.0% | 1,133,885.91 | 14.9% |
| HDHP | 2936 | 13.7% | 903,322.22 | 11.6% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 727 | 44.0% | 2,192,857.74 |
| network / coverage | 384 | 23.2% | 988,508.85 |
| clinical review | 381 | 23.1% | 953,169.61 |
| billing error | 160 | 9.7% | 258,461.64 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 9364 | 9364 | 84.9% | 77.5% |
| adjusted | 1184 | 1184 | 84.6% | 78.1% |
| denied | 1652 | 1493 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 350 | $1,128,251 | 25.7% | $3,224 |
| missing prior authorization | 377 | $1,064,607 | 24.2% | $2,824 |
| out-of-network provider | 384 | $988,509 | 22.5% | $2,574 |
| not medically necessary | 381 | $953,170 | 21.7% | $2,502 |
| duplicate claim | 160 | $258,462 | 5.9% | $1,615 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 337 (358 later claims)
- Later claims denied as duplicate: 160
- Later claims still paid: 182 ($359,083 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 25 | 1.2% | $23,443 | 0.1% |
| 2 claims | 89 | 4.5% | $322,268 | 1.9% |
| 3 claims | 174 | 8.7% | $581,065 | 3.4% |
| 4+ claims | 1707 | 85.6% | $16,043,823 | 94.5% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3555 | 29.1% | $138,440 | 0.8% | 13.2% |
| $100-$999 | 5667 | 46.5% | $1,033,769 | 6.1% | 13.6% |
| $1,000-$9,999 | 1984 | 16.3% | $1,999,778 | 11.8% | 13.7% |
| $10,000+ | 994 | 8.2% | $13,798,612 | 81.3% | 14.5% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 12,200 | 12,200 | yes |
| claims: plan mix | 12,200 | 12,200 | yes |
| claims: plan performance | 12,200 | 12,200 | yes |
| claims: age bands | 12,200 | 12,200 | yes |
| claims: cost per member | 12,200 | 12,200 | yes |
| billed $: monthly view | 30,369,452.32 | 30,369,452.32 | yes |
| allowed $: monthly view | 23,227,275.17 | 23,227,275.17 | yes |
| paid $: monthly view | 16,970,598.95 | 16,970,598.95 | yes |
| paid $: age bands | 16,970,598.95 | 16,970,598.95 | yes |
| denied claims: monthly view | 1,652 | 1,652 | yes |
| denied claims: reasons | 1,652 | 1,652 | yes |
| claims by status: adjusted | 1,184 | 1,184 | yes |
| claims by status: denied | 1,652 | 1,652 | yes |
| claims by status: paid | 9,364 | 9,364 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 7063 |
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
| HDHP | 470 | 2936 | 6.25 | $9,728 |
| PPO | 504 | 3028 | 6.01 | $8,294 |
| HMO | 508 | 3097 | 6.10 | $8,282 |
| EPO | 513 | 3139 | 6.12 | $7,818 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0150 | 10 | 5 | 50.0% |
| MBR-1244 | 11 | 5 | 45.5% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0752 | 8 | 4 | 50.0% |
| MBR-0786 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 850 | $21,147,035 | $16,325,283 | 77.2% |
| 70450 | 1060 | $697,486 | $540,025 | 77.4% |
| 99213 | 1071 | $128,517 | $99,513 | 77.4% |
| 93000 | 1137 | $113,218 | $87,700 | 77.5% |
| 43239 | 1098 | $2,273,598 | $1,763,953 | 77.6% |
| 99214 | 1053 | $176,682 | $137,061 | 77.6% |

## Paid-amount concentration

Share of total paid (12200 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 122 | 17.3% |
| top 5% | 610 | 65.7% |
| top 10% | 1220 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| out-of-network provider | 384 | 99285 (12%), 93000 (12%), 80053 (11%) |
| not medically necessary | 381 | 43239 (13%), 99285 (12%), 99213 (11%) |
| missing prior authorization | 377 | 70450 (12%), 85025 (11%), 43239 (10%) |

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
| 27447 | 994 | $24,935 | $13,798,612 | 14.5% |
| 43239 | 1281 | $2,066 | $1,490,339 | 14.3% |
| 99285 | 1281 | $1,054 | $772,557 | 13.6% |
| 70450 | 1215 | $655 | $458,568 | 12.8% |
| 99214 | 1217 | $168 | $116,364 | 13.5% |

## Member utilization

1881 of 1995 synthetic members have 3+ claims and account for 98.0% of paid dollars.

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
| EPO | 433 | not medically necessary | 107 |
| HDHP | 403 | missing prior authorization | 96 |
| HMO | 421 | out-of-network provider | 99 |
| PPO | 395 | not medically necessary | 94 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3139 | 13.8% | 12.6% to 15.0% | no |
| HMO | 3097 | 13.6% | 12.4% to 14.8% | no |
| PPO | 3028 | 13.0% | 11.9% to 14.3% | no |
| HDHP | 2936 | 13.7% | 12.5% to 15.0% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $249 | $1,554 | $1,353 | $1,719 | $1,351 | $1,568 |
| HDHP | $328 | $1,910 | $1,867 | $1,714 | $1,671 | $1,983 |
| HMO | $270 | $1,755 | $1,740 | $1,514 | $1,637 | $1,450 |
| PPO | $245 | $1,450 | $1,619 | $1,272 | $1,774 | $1,835 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.5%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.5%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1310 | 13.2% | 11.5% to 15.2% | no |
| 43239 | 1281 | 14.3% | 12.5% to 16.3% | no |
| 99285 | 1281 | 13.6% | 11.8% to 15.6% | no |
| 99213 | 1240 | 13.6% | 11.8% to 15.7% | no |
| 80053 | 1237 | 13.3% | 11.5% to 15.3% | no |
| 85025 | 1225 | 13.5% | 11.7% to 15.5% | no |
| 99214 | 1217 | 13.5% | 11.7% to 15.5% | no |
| 70450 | 1215 | 12.8% | 11.0% to 14.8% | no |
| 97110 | 1200 | 13.4% | 11.6% to 15.5% | no |
| 27447 | 994 | 14.5% | 12.4% to 16.8% | no |

## Denial-reason mix by procedure

Among 1652 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 32.843, df = 36, p = 0.6195, Cramer's V = 0.0705. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 1098 | 22.4% | 15.5% | $1,607 |
| 27447 | 850 | 22.8% | 15.5% | $19,206 |
| 99213 | 1071 | 22.6% | 15.4% | $93 |
| 93000 | 1137 | 22.5% | 15.3% | $77 |
| 99285 | 1107 | 22.4% | 15.2% | $823 |
| 97110 | 1039 | 22.4% | 15.1% | $93 |
| 99214 | 1053 | 22.4% | 15.1% | $130 |
| 70450 | 1060 | 22.6% | 15.1% | $509 |
| 85025 | 1060 | 22.3% | 15.0% | $41 |
| 80053 | 1073 | 21.9% | 15.0% | $62 |

## Member denial experience

Members with 3+ claims (1881). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 800 | 42.5% |
| 1 denial | 670 | 35.6% |
| 2+ denials | 411 | 21.9% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2176 | 272 | 12.5% | out-of-network provider |
| 18-29 | 1909 | 238 | 12.5% | not medically necessary |
| 30-44 | 1981 | 256 | 12.9% | out-of-network provider |
| 45-59 | 1991 | 275 | 13.8% | out-of-network provider |
| 60-74 | 2091 | 290 | 13.9% | not medically necessary |
| 75+ | 2052 | 321 | 15.6% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +450.3% | +430.6% | +1.39 pp |
| 2026-10 | +12.0% | +7.0% | +1.11 pp |
| 2026-11 | -15.9% | -10.8% | -1.00 pp |

## Potential duplicate services

337 groups share a member, procedure and service date (review queue, not a quality failure).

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
