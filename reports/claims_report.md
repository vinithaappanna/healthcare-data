# Healthcare Data - claims pipeline report

Generated 2026-12-17 05:09 UTC. All data is synthetic - no real member, patient or plan information.

**12800 claims** in store. Billed $32,177,157, paid $17,970,145, denied 1737 overall.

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
| 2026-09 | 3673 | $8,907,013 | $6,828,404 | $5,162,411 | 13.2% |
| 2026-10 | 4193 | $10,391,325 | $7,921,238 | $5,601,894 | 14.5% |
| 2026-11 | 3527 | $9,152,464 | $7,001,155 | $5,115,767 | 13.5% |
| 2026-12 | 407 | $1,161,032 | $858,792 | $570,527 | 14.0% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.1% |
| 2025-12 | 44 | 0.3% |
| 2026-01 | 31 | 0.2% |
| 2026-02 | 32 | 0.2% |
| 2026-03 | 45 | 0.4% |
| 2026-04 | 48 | 0.4% |
| 2026-05 | 43 | 0.3% |
| 2026-06 | 46 | 0.4% |
| 2026-07 | 47 | 0.4% |
| 2026-08 | 646 | 5.1% |
| 2026-09 | 3673 | 28.7% |
| 2026-10 (largest) | 4193 | 32.8% |
| 2026-11 | 3527 | 27.6% |
| 2026-12 | 407 | 3.2% |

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
| 2026-09 | generated | 2075 | 57.2% | 12.5% |
| 2026-09 | regenerated | 1553 | 42.8% | 11.5% |
| 2026-10 | generated | 2588 | 62.2% | 14.9% |
| 2026-10 | regenerated | 1571 | 37.8% | 12.0% |
| 2026-11 | generated | 2486 | 70.9% | 14.1% |
| 2026-11 | regenerated | 1022 | 29.1% | 10.6% |
| 2026-12 | generated | 407 | 100.0% | 14.0% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 2252 | $2,582 | $3,362,251 | 12.6% |
| M54.5 | Low back pain | 2261 | $2,332 | $3,040,697 | 13.4% |
| Z00.00 | General adult medical exam | 1712 | $3,078 | $3,011,681 | 13.7% |
| J06.9 | Acute upper respiratory infection | 2203 | $2,444 | $2,942,242 | 14.1% |
| R51 | Headache | 2228 | $2,399 | $2,838,889 | 14.2% |
| E11.9 | Type 2 diabetes without complications | 2144 | $2,374 | $2,774,385 | 13.5% |

## Diagnosis denial rates with intervals

6 diagnosis codes with 30+ claims, 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. The intervals treat claims from the same member as independent, and the screen does not adjust for checking multiple codes. Flags are prompts to look, not findings. Codes are illustrative. Up to 10 codes shown, ordered by claim count.

| Diagnosis | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| M54.5 | 2261 | 13.4% | 12.0% to 14.8% | no |
| I10 | 2252 | 12.6% | 11.3% to 14.1% | no |
| R51 | 2228 | 14.2% | 12.8% to 15.7% | no |
| J06.9 | 2203 | 14.1% | 12.7% to 15.6% | no |
| E11.9 | 2144 | 13.5% | 12.1% to 15.0% | no |
| Z00.00 | 1712 | 13.7% | 12.2% to 15.4% | no |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 258 | 12.4% | $12,043 |
| R51 | 93000 | 254 | 13.0% | $14,470 |
| R51 | 43239 | 250 | 16.4% | $288,463 |
| M54.5 | 43239 | 246 | 14.6% | $277,117 |
| M54.5 | 85025 | 245 | 13.5% | $7,424 |
| J06.9 | 93000 | 244 | 12.3% | $14,062 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 9823 | 76.7% | $24,412,626 | $15,965,828 |
| adjusted | 1240 | 9.7% | $3,100,534 | $2,004,317 |
| denied | 1737 | 13.6% | $4,663,996 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 483 | missing prior authorization | 26.1% |
| 2026-10 | 608 | missing prior authorization | 26.0% |
| 2026-11 | 477 | timely filing exceeded | 23.7% |
| 2026-12 | 57 | not medically necessary | 33.3% |

## Denial reasons

- not medically necessary (408)
- out-of-network provider (404)
- missing prior authorization (392)
- timely filing exceeded (363)
- duplicate claim (170)

## Plan mix

- EPO: 3288
- HMO: 3253
- PPO: 3178
- HDHP: 3081

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 3288 | 13.8% | 54.3% |
| HMO | 3253 | 13.7% | 55.4% |
| PPO | 3178 | 13.0% | 55.1% |
| HDHP | 3081 | 13.8% | 58.5% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 2765 | 22.7% | 16.3% |
| HMO | 2809 | 22.9% | 15.4% |
| EPO | 2833 | 23.1% | 15.3% |
| HDHP | 2656 | 22.3% | 14.7% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $4,663,996.38 | 14.5% |
| Network discount | $6,262,050.32 | 19.5% |
| Member share | $3,280,965.14 | 10.2% |
| Plan paid | $17,970,145.10 | 55.9% |
| Total billed | $32,177,156.94 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HMO | 3253 | $148.75 | $2,703.61 | $32,470.10 |
| PPO | 3178 | $148.85 | $2,576.67 | $32,450.74 |
| HDHP | 3081 | $151.93 | $2,705.73 | $32,194.69 |
| EPO | 3288 | $146.96 | $2,562.27 | $31,922.15 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 12800 claims: chi2 = 1.245, df = 3, p = 0.7422. Plan is a synthetic label drawn independently of denial status by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem, not real plan behavior.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 12800 claims: chi2 = 10.528, df = 5, p = 0.0616. Age band is a synthetic label and denial status is generated independently of it by design, but the store also holds regenerated and repaired batches (see origin rates), so the result describes this store, not only the design. A large p-value is not evidence of fairness or equal treatment, and a small one would point to a data or generator problem.

## Claims per member: dispersion

Across 1997 members with claims: mean 6.41, variance 6.626, variance-to-mean ratio 1.034. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61119-B02-000013 | 85025 | 79.97 | 52.36 | 1.53x |
| CLM-61208-B04-000046 | 85025 | 79.86 | 52.36 | 1.53x |
| CLM-61117-B05-000033 | 85025 | 79.52 | 52.36 | 1.52x |
| CLM-61118-B03-000014 | 85025 | 79.58 | 52.36 | 1.52x |
| CLM-61121-B09-000026 | 85025 | 79.64 | 52.36 | 1.52x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| EPO | 3288 | 13.8% | 1,293,715.72 | 16.6% |
| HMO | 3253 | 13.7% | 1,235,597.88 | 14.9% |
| PPO | 3178 | 13.0% | 1,175,902.30 | 14.8% |
| HDHP | 3081 | 13.8% | 958,780.48 | 11.8% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 755 | 43.5% | 2,253,994.89 |
| clinical review | 408 | 23.5% | 1,036,582.53 |
| network / coverage | 404 | 23.3% | 1,086,426.40 |
| billing error | 170 | 9.8% | 286,992.56 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 9823 | 9823 | 84.9% | 77.5% |
| adjusted | 1240 | 1240 | 84.7% | 78.0% |
| denied | 1737 | 1568 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| timely filing exceeded | 363 | $1,162,229 | 24.9% | $3,202 |
| missing prior authorization | 392 | $1,091,766 | 23.4% | $2,785 |
| out-of-network provider | 404 | $1,086,426 | 23.3% | $2,689 |
| not medically necessary | 408 | $1,036,583 | 22.2% | $2,541 |
| duplicate claim | 170 | $286,993 | 6.2% | $1,688 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 353 (374 later claims)
- Later claims denied as duplicate: 170
- Later claims still paid: 188 ($385,735 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 20 | 1.0% | $21,433 | 0.1% |
| 2 claims | 69 | 3.5% | $297,961 | 1.7% |
| 3 claims | 155 | 7.8% | $490,609 | 2.7% |
| 4+ claims | 1753 | 87.8% | $17,160,142 | 95.5% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 3724 | 29.1% | $144,814 | 0.8% | 13.3% |
| $100-$999 | 5942 | 46.4% | $1,081,666 | 6.0% | 13.6% |
| $1,000-$9,999 | 2077 | 16.2% | $2,095,683 | 11.7% | 13.6% |
| $10,000+ | 1057 | 8.3% | $14,647,983 | 81.5% | 14.5% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 12,800 | 12,800 | yes |
| claims: plan mix | 12,800 | 12,800 | yes |
| claims: plan performance | 12,800 | 12,800 | yes |
| claims: age bands | 12,800 | 12,800 | yes |
| claims: cost per member | 12,800 | 12,800 | yes |
| billed $: monthly view | 32,177,156.94 | 32,177,156.94 | yes |
| allowed $: monthly view | 24,587,369.35 | 24,587,369.35 | yes |
| paid $: monthly view | 17,970,145.1 | 17,970,145.1 | yes |
| paid $: age bands | 17,970,145.1 | 17,970,145.1 | yes |
| billed $: waterfall components | 32,177,156.94 | 32,177,156.94 | yes |
| paid $: waterfall | 17,970,145.1 | 17,970,145.1 | yes |
| denied claims: monthly view | 1,737 | 1,737 | yes |
| denied claims: reasons | 1,737 | 1,737 | yes |
| claims by status: adjusted | 1,240 | 1,240 | yes |
| claims by status: denied | 1,737 | 1,737 | yes |
| claims by status: paid | 9,823 | 9,823 | yes |
| paid $ by status: adjusted | 2,004,316.88 | 2,004,316.88 | yes |
| paid $ by status: denied | 0.0 | 0.0 | yes |
| paid $ by status: paid | 15,965,828.22 | 15,965,828.22 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 7663 |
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
| HDHP | 470 | 3081 | 6.56 | $10,104 |
| HMO | 508 | 3253 | 6.40 | $9,037 |
| PPO | 504 | 3178 | 6.31 | $8,720 |
| EPO | 515 | 3288 | 6.38 | $8,225 |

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
| 27447 | 904 | $22,453,223 | $17,328,451 | 77.2% |
| 70450 | 1115 | $732,812 | $566,120 | 77.2% |
| 99213 | 1132 | $135,733 | $105,009 | 77.4% |
| 43239 | 1156 | $2,392,246 | $1,854,778 | 77.5% |
| 99214 | 1099 | $184,642 | $143,158 | 77.5% |
| 93000 | 1179 | $117,641 | $91,231 | 77.5% |

## Paid-amount concentration

Share of total paid (12800 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 128 | 17.1% |
| top 5% | 640 | 65.3% |
| top 10% | 1280 | 85.3% |

Gini coefficient of paid per claim: **0.872** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| not medically necessary | 408 | 43239 (13%), 99285 (12%), 99213 (11%) |
| out-of-network provider | 404 | 99285 (12%), 93000 (12%), 80053 (11%) |
| missing prior authorization | 392 | 70450 (12%), 85025 (11%), 43239 (10%) |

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
| 27447 | 1057 | $24,903 | $14,647,983 | 14.5% |
| 43239 | 1350 | $2,066 | $1,567,931 | 14.4% |
| 99285 | 1330 | $1,053 | $801,290 | 13.6% |
| 70450 | 1277 | $655 | $480,943 | 12.7% |
| 99214 | 1273 | $168 | $121,615 | 13.7% |

## Member utilization

1908 of 1997 synthetic members have 3+ claims and account for 98.2% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-1583 | 17 | $50,008 |
| MBR-1200 | 15 | $20,251 |
| MBR-0297 | 15 | $5,095 |
| MBR-0587 | 15 | $3,742 |
| MBR-0963 | 14 | $60,406 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 455 | missing prior authorization | 111 |
| HDHP | 425 | missing prior authorization | 101 |
| HMO | 444 | not medically necessary | 107 |
| PPO | 413 | not medically necessary | 102 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so a plan that sits clearly apart would point to a data or generator problem; overlap describes this store and is not evidence of fairness. Claims are treated as independent although members hold many, so the intervals are narrower than they should be. Plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 3288 | 13.8% | 12.7% to 15.1% | no |
| HMO | 3253 | 13.7% | 12.5% to 14.9% | no |
| PPO | 3178 | 13.0% | 11.9% to 14.2% | no |
| HDHP | 3081 | 13.8% | 12.6% to 15.1% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $245 | $1,600 | $1,363 | $1,655 | $1,391 | $1,605 |
| HDHP | $320 | $1,972 | $1,819 | $1,705 | $1,664 | $1,907 |
| HMO | $277 | $1,758 | $1,825 | $1,588 | $1,654 | $1,575 |
| PPO | $246 | $1,415 | $1,643 | $1,285 | $1,720 | $1,893 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.6%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Procedure denial rates with intervals

10 procedure codes with 30+ claims (0 thinner codes counted, not listed), 95% Wilson intervals against the overall denial rate (13.6%). 0 code(s) have an interval that excludes the overall rate. Claims are treated as independent although members hold many, so the intervals are narrower than they should be, and with this many codes an occasional flag arrives by chance: prompts to look, not findings. Codes are illustrative.
Top 10 by claim count.

| Procedure | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| 93000 | 1362 | 13.4% | 11.7% to 15.3% | no |
| 43239 | 1350 | 14.4% | 12.6% to 16.3% | no |
| 99285 | 1330 | 13.6% | 11.9% to 15.6% | no |
| 99213 | 1306 | 13.3% | 11.6% to 15.3% | no |
| 85025 | 1295 | 13.5% | 11.8% to 15.5% | no |
| 80053 | 1292 | 13.0% | 11.3% to 14.9% | no |
| 70450 | 1277 | 12.7% | 11.0% to 14.6% | no |
| 99214 | 1273 | 13.7% | 11.9% to 15.7% | no |
| 97110 | 1258 | 13.8% | 12.0% to 15.8% | no |
| 27447 | 1057 | 14.5% | 12.5% to 16.7% | no |

## Denial-reason mix by procedure

Among 1737 denied claims, a chi-square test of the denial-reason mix across 10 procedure codes: chi2 = 34.43, df = 36, p = 0.5433, Cramer's V = 0.0704. A small p-value says the mix differs in this store, not why; a large one is not evidence the mix is the same. Procedure codes are illustrative synthetic labels.

## Cost sharing by procedure

Non-denied claims only, dollar-weighted per procedure code (10 codes with 30+ claims; 0 thinner codes counted, not listed). Highest member cost share first, top 10 shown. Illustrative synthetic metrics, not real benefit design.

| Procedure | Claims | Network discount | Member cost share | Avg allowed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 904 | 22.8% | 15.5% | $19,169 |
| 43239 | 1156 | 22.5% | 15.5% | $1,604 |
| 93000 | 1179 | 22.4% | 15.3% | $77 |
| 99213 | 1132 | 22.6% | 15.3% | $93 |
| 99285 | 1149 | 22.4% | 15.2% | $823 |
| 97110 | 1085 | 22.4% | 15.2% | $93 |
| 85025 | 1120 | 22.3% | 15.1% | $41 |
| 70450 | 1115 | 22.8% | 15.0% | $508 |
| 99214 | 1099 | 22.5% | 15.0% | $130 |
| 80053 | 1124 | 21.9% | 14.9% | $62 |

## Member denial experience

Members with 3+ claims (1908). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 778 | 40.8% |
| 1 denial | 690 | 36.2% |
| 2+ denials | 440 | 23.1% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 2283 | 292 | 12.8% | out-of-network provider |
| 18-29 | 1996 | 250 | 12.5% | not medically necessary |
| 30-44 | 2080 | 272 | 13.1% | out-of-network provider |
| 45-59 | 2090 | 289 | 13.8% | out-of-network provider |
| 60-74 | 2191 | 299 | 13.7% | not medically necessary |
| 75+ | 2160 | 335 | 15.5% | missing prior authorization |

## Month-over-month trend (up to 6 ended months with data)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends. Months are also filled by batches from different data origins with different base rates, so a monthly rate is descriptive, not a time effect (see the origin table).

A dash means there is no comparable prior calendar month or the prior value is zero for a percent change.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +468.6% | +448.5% | +1.23 pp |
| 2026-10 | +14.2% | +8.5% | +1.35 pp |
| 2026-11 | -15.9% | -8.7% | -0.98 pp |

## Potential duplicate services

353 groups share a member, procedure and service date (review queue, not a quality failure).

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
