# Healthcare Data - claims pipeline report

Generated 2026-12-04 01:15 UTC. All data is synthetic - no real member, patient or plan information.

**9020 claims** in store. Billed $22,034,833, paid $12,477,802, denied 1204 overall.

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
| 2026-09 | 2881 | $6,754,576 | $5,184,259 | $3,927,942 | 13.3% |
| 2026-10 | 2879 | $6,943,224 | $5,275,427 | $3,784,855 | 14.4% |
| 2026-11 | 2236 | $5,742,345 | $4,414,279 | $3,226,630 | 13.0% |
| 2026-12 | 24 | $29,366 | $24,038 | $18,828 | 25.0% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.5% |
| 2026-01 | 31 | 0.3% |
| 2026-02 | 32 | 0.4% |
| 2026-03 | 45 | 0.5% |
| 2026-04 | 48 | 0.5% |
| 2026-05 | 43 | 0.5% |
| 2026-06 | 46 | 0.5% |
| 2026-07 | 47 | 0.5% |
| 2026-08 | 646 | 7.2% |
| 2026-09 (largest) | 2881 | 31.9% |
| 2026-10 | 2879 | 31.9% |
| 2026-11 | 2236 | 24.8% |
| 2026-12 | 24 | 0.3% |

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
| 2026-09 | generated | 1283 | 45.2% | 12.4% |
| 2026-09 | regenerated | 1553 | 54.8% | 11.5% |
| 2026-10 | generated | 1274 | 44.8% | 15.1% |
| 2026-10 | regenerated | 1571 | 55.2% | 12.0% |
| 2026-11 | generated | 1195 | 53.9% | 13.6% |
| 2026-11 | regenerated | 1022 | 46.1% | 10.6% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1585 | $2,537 | $2,319,109 | 12.4% |
| R51 | Headache | 1594 | $2,481 | $2,134,695 | 13.9% |
| J06.9 | Acute upper respiratory infection | 1582 | $2,352 | $2,084,713 | 14.0% |
| Z00.00 | General adult medical exam | 1175 | $3,046 | $2,062,802 | 13.8% |
| M54.5 | Low back pain | 1577 | $2,169 | $2,008,509 | 12.9% |
| E11.9 | Type 2 diabetes without complications | 1507 | $2,216 | $1,867,974 | 13.3% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 196 | 13.3% | $11,274 |
| R51 | 80053 | 191 | 12.6% | $8,784 |
| R51 | 93000 | 188 | 10.1% | $10,934 |
| R51 | 43239 | 180 | 17.8% | $204,830 |
| M54.5 | 85025 | 177 | 14.1% | $5,421 |
| I10 | 99214 | 174 | 8.6% | $17,400 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 6935 | 76.9% | $16,633,353 | $10,926,478 |
| adjusted | 881 | 9.8% | $2,394,700 | $1,551,324 |
| denied | 1204 | 13.4% | $3,006,781 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 382 | missing prior authorization | 27.0% |
| 2026-10 | 414 | missing prior authorization | 27.3% |
| 2026-11 | 290 | out-of-network provider | 24.8% |

## Denial reasons

- missing prior authorization (286)
- out-of-network provider (281)
- not medically necessary (280)
- timely filing exceeded (266)
- duplicate claim (91)

## Plan mix

- EPO: 2302
- HMO: 2254
- HDHP: 2232
- PPO: 2232

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2302 | 13.8% | 54.4% |
| HMO | 2254 | 13.4% | 56.5% |
| HDHP | 2232 | 13.4% | 60.0% |
| PPO | 2232 | 12.8% | 55.3% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1946 | 22.6% | 16.1% |
| EPO | 1985 | 23.5% | 15.2% |
| HMO | 1951 | 22.8% | 15.2% |
| HDHP | 1934 | 21.8% | 14.4% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $3,006,781.02 | 13.7% |
| Network discount | $4,310,268.61 | 19.6% |
| Member share | $2,239,981.94 | 10.2% |
| Plan paid | $12,477,801.52 | 56.6% |
| Total billed | $22,034,833.09 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 2232 | $148.22 | $2,667.89 | $32,686.20 |
| PPO | 2232 | $150.37 | $2,605.20 | $32,562.09 |
| HMO | 2254 | $148.61 | $2,578.78 | $31,997.02 |
| EPO | 2302 | $145.89 | $2,560.21 | $31,234.01 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 9020 claims: chi2 = 0.924, df = 3, p = 0.8196. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 9020 claims: chi2 = 10.932, df = 5, p = 0.0528. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1974 members with claims: mean 4.569, variance 4.501, variance-to-mean ratio 0.985. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B09-000001 | 80053 | 119.59 | 78.29 | 1.53x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 78.29 | 1.53x |
| CLM-61123-B06-000045 | 80053 | 119.45 | 78.29 | 1.53x |
| CLM-61123-B10-000003 | 80053 | 119.47 | 78.29 | 1.53x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 78.29 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 2302 | 13.8% | 862,584.30 | 16.1% |
| PPO | 2232 | 12.8% | 815,377.24 | 14.7% |
| HMO | 2254 | 13.4% | 715,457.55 | 13.7% |
| HDHP | 2232 | 13.4% | 613,361.93 | 10.3% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 552 | 45.9% | 1,507,142.88 |
| network / coverage | 281 | 23.3% | 673,729.70 |
| clinical review | 280 | 23.3% | 646,311.83 |
| billing error | 91 | 7.6% | 179,596.61 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 6935 | 6935 | 84.9% | 77.5% |
| adjusted | 881 | 881 | 84.5% | 78.1% |
| denied | 1204 | 1114 | 0.0% | 77.4% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 286 | $756,176 | 25.1% | $2,644 |
| timely filing exceeded | 266 | $750,967 | 25.0% | $2,823 |
| out-of-network provider | 281 | $673,730 | 22.4% | $2,398 |
| not medically necessary | 280 | $646,312 | 21.5% | $2,308 |
| duplicate claim | 91 | $179,597 | 6.0% | $1,974 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 221 (233 later claims)
- Later claims denied as duplicate: 91
- Later claims still paid: 130 ($238,798 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 111 | 5.6% | $123,413 | 1.0% |
| 2 claims | 231 | 11.7% | $573,398 | 4.6% |
| 3 claims | 316 | 16.0% | $1,159,531 | 9.3% |
| 4+ claims | 1316 | 66.7% | $10,621,459 | 85.1% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2646 | 29.3% | $102,836 | 0.8% | 13.2% |
| $100-$999 | 4202 | 46.6% | $769,929 | 6.2% | 13.3% |
| $1,000-$9,999 | 1450 | 16.1% | $1,462,660 | 11.7% | 13.7% |
| $10,000+ | 722 | 8.0% | $10,142,376 | 81.3% | 13.7% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 9,020 | 9,020 | yes |
| claims: plan mix | 9,020 | 9,020 | yes |
| claims: plan performance | 9,020 | 9,020 | yes |
| claims: age bands | 9,020 | 9,020 | yes |
| claims: cost per member | 9,020 | 9,020 | yes |
| paid $: monthly view | 12,477,801.52 | 12,477,801.52 | yes |
| paid $: age bands | 12,477,794.87 | 12,477,801.52 | yes |
| denied claims: reasons | 1,204 | 1,204 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 3883 |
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
| HDHP | 467 | 2232 | 4.78 | $7,608 |
| PPO | 500 | 2232 | 4.46 | $6,119 |
| HMO | 501 | 2254 | 4.50 | $5,889 |
| EPO | 506 | 2302 | 4.55 | $5,760 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0093 | 6 | 4 | 66.7% |
| MBR-1168 | 6 | 4 | 66.7% |
| MBR-0203 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-1416 | 8 | 4 | 50.0% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 810 | $1,680,655 | $1,298,686 | 77.3% |
| 27447 | 623 | $15,464,311 | $11,957,430 | 77.3% |
| 99214 | 792 | $133,021 | $102,894 | 77.3% |
| 93000 | 855 | $84,941 | $65,733 | 77.4% |
| 85025 | 789 | $41,655 | $32,255 | 77.4% |
| 99213 | 793 | $95,234 | $73,806 | 77.5% |

## Paid-amount concentration

Share of total paid (9020 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 91 | 17.7% |
| top 5% | 451 | 66.2% |
| top 10% | 902 | 85.3% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 286 | 70450 (13%), 85025 (12%), 97110 (12%) |
| out-of-network provider | 281 | 80053 (12%), 93000 (12%), 99285 (12%) |
| not medically necessary | 280 | 43239 (15%), 99285 (12%), 93000 (12%) |

## Data quality gates

14 of 14 checks passed on this run.

| Check | Issues | Result |
| --- | ---: | --- |
| amount consistency | 0 | pass |
| denial reasons | 0 | pass |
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
| 27447 | 722 | $24,828 | $10,142,376 | 13.7% |
| 43239 | 946 | $2,064 | $1,096,103 | 14.4% |
| 99285 | 937 | $1,054 | $565,646 | 13.3% |
| 70450 | 891 | $653 | $338,296 | 12.6% |
| 99214 | 908 | $168 | $87,469 | 12.8% |

## Member utilization

1632 of 1974 synthetic members have 3+ claims and account for 94.4% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1200 | 13 | $20,128 |
| MBR-0297 | 13 | $4,937 |
| MBR-0407 | 13 | $3,540 |
| MBR-0187 | 12 | $38,857 |
| MBR-1067 | 11 | $13,850 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 317 | not medically necessary | 79 |
| HDHP | 298 | missing prior authorization | 77 |
| HMO | 303 | not medically necessary | 75 |
| PPO | 286 | missing prior authorization | 69 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2302 | 13.8% | 12.4% to 15.2% | no |
| HMO | 2254 | 13.4% | 12.1% to 14.9% | no |
| HDHP | 2232 | 13.4% | 12.0% to 14.8% | no |
| PPO | 2232 | 12.8% | 11.5% to 14.3% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $233 | $1,368 | $1,222 | $1,632 | $1,571 | $1,666 |
| HDHP | $337 | $1,966 | $1,779 | $1,464 | $1,864 | $2,185 |
| HMO | $262 | $1,777 | $1,494 | $1,641 | $1,516 | $1,404 |
| PPO | $253 | $1,410 | $1,718 | $1,441 | $1,645 | $1,649 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1632). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 823 | 50.4% |
| 1 denial | 554 | 34.0% |
| 2+ denials | 255 | 15.6% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1574 | 185 | 11.8% | missing prior authorization |
| 18-29 | 1385 | 173 | 12.5% | out-of-network provider |
| 30-44 | 1498 | 201 | 13.4% | missing prior authorization |
| 45-59 | 1479 | 196 | 13.2% | out-of-network provider |
| 60-74 | 1562 | 212 | 13.6% | not medically necessary |
| 75+ | 1522 | 237 | 15.6% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +346.0% | +317.3% | +1.34 pp |
| 2026-10 | -0.1% | -3.6% | +1.12 pp |
| 2026-11 | -22.3% | -14.8% | -1.41 pp |

## Potential duplicate services

221 groups share a member, procedure and service date (review queue, not a quality failure).

| Member | Procedure | Date | Claims | Paid |
| --- | --- | --- | ---: | ---: |
| MBR-1973 | 27447 | 2026-10-13 | 3 | $55,302 |
| MBR-0743 | 27447 | 2026-08-29 | 2 | $54,807 |
| MBR-0327 | 27447 | 2026-11-03 | 2 | $40,452 |
| MBR-0076 | 27447 | 2026-10-19 | 2 | $35,616 |
| MBR-0200 | 27447 | 2026-11-02 | 2 | $35,600 |

## Cost by age band

![Average paid by age band](age_band_costs.png)

![Monthly billed vs paid](monthly_financials.png)

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.
