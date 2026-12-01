# Healthcare Data - claims pipeline report

Generated 2026-12-01 08:07 UTC. All data is synthetic - no real member, patient or plan information.

**8120 claims** in store. Billed $19,895,330, paid $11,284,748, denied 1088 overall.

## Monthly financials

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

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
| 2026-09 | 2607 | $6,115,524 | $4,707,168 | $3,585,847 | 13.3% |
| 2026-10 | 2589 | $6,147,132 | $4,644,732 | $3,329,410 | 14.4% |
| 2026-11 | 1923 | $5,048,514 | $3,887,983 | $2,838,580 | 13.3% |
| 2026-12 | 1 | $18,838 | $15,087 | $11,365 | 0.0% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.5% |
| 2026-01 | 31 | 0.4% |
| 2026-02 | 32 | 0.4% |
| 2026-03 | 45 | 0.5% |
| 2026-04 | 48 | 0.6% |
| 2026-05 | 43 | 0.5% |
| 2026-06 | 46 | 0.6% |
| 2026-07 | 47 | 0.6% |
| 2026-08 | 646 | 8.0% |
| 2026-09 (largest) | 2607 | 32.1% |
| 2026-10 | 2589 | 31.9% |
| 2026-11 | 1923 | 23.7% |
| 2026-12 | 1 | 0.0% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1426 | $2,525 | $2,064,383 | 12.5% |
| Z00.00 | General adult medical exam | 1052 | $3,042 | $1,885,185 | 13.9% |
| R51 | Headache | 1446 | $2,447 | $1,883,590 | 13.6% |
| J06.9 | Acute upper respiratory infection | 1422 | $2,365 | $1,881,832 | 14.1% |
| M54.5 | Low back pain | 1400 | $2,175 | $1,794,736 | 13.1% |
| E11.9 | Type 2 diabetes without complications | 1374 | $2,292 | $1,775,022 | 13.4% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| J06.9 | 93000 | 175 | 13.1% | $10,114 |
| R51 | 80053 | 173 | 12.1% | $7,978 |
| R51 | 93000 | 173 | 9.8% | $10,144 |
| R51 | 43239 | 163 | 17.2% | $186,020 |
| M54.5 | 80053 | 160 | 11.9% | $7,119 |
| J06.9 | 99213 | 158 | 11.4% | $11,018 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 6244 | 76.9% | $15,091,705 | $9,926,840 |
| adjusted | 788 | 9.7% | $2,118,156 | $1,357,908 |
| denied | 1088 | 13.4% | $2,685,469 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 346 | missing prior authorization | 27.2% |
| 2026-10 | 374 | missing prior authorization | 28.1% |
| 2026-11 | 256 | timely filing exceeded | 25.0% |

## Denial reasons

- missing prior authorization (262)
- not medically necessary (253)
- out-of-network provider (249)
- timely filing exceeded (249)
- duplicate claim (75)

## Plan mix

- EPO: 2073
- HMO: 2030
- HDHP: 2015
- PPO: 2002

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2073 | 14.0% | 54.2% |
| HMO | 2030 | 13.5% | 56.9% |
| HDHP | 2015 | 13.2% | 60.0% |
| PPO | 2002 | 12.8% | 55.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1745 | 22.8% | 15.9% |
| EPO | 1783 | 23.9% | 15.3% |
| HMO | 1756 | 22.9% | 14.9% |
| HDHP | 1748 | 21.7% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,685,469.00 | 13.5% |
| Network discount | $3,915,817.26 | 19.7% |
| Member share | $2,009,295.71 | 10.1% |
| Plan paid | $11,284,748.28 | 56.7% |
| Total billed | $19,895,330.25 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 2002 | $151.17 | $2,571.35 | $32,674.14 |
| HDHP | 2015 | $149.48 | $2,830.71 | $32,653.53 |
| HMO | 2030 | $148.19 | $2,565.83 | $31,760.57 |
| EPO | 2073 | $144.92 | $2,523.62 | $31,189.58 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 8120 claims: chi2 = 1.223, df = 3, p = 0.7476. Plan is a synthetic label drawn independently of denial status, so a small p-value would point to a generator or data problem, not real plan behavior. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 8120 claims: chi2 = 9.127, df = 5, p = 0.1041. Age band is a synthetic label and denial status is generated independently of it, so a small p-value would point to a generator or data problem. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Claims per member: dispersion

Across 1962 members with claims: mean 4.139, variance 3.95, variance-to-mean ratio 0.954. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B11-000031 | 80053 | 119.76 | 77.95 | 1.54x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 77.95 | 1.54x |
| CLM-00007-000110 | 80053 | 119.06 | 77.95 | 1.53x |
| CLM-61120-B08-000041 | 80053 | 119.15 | 77.95 | 1.53x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 77.95 | 1.53x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 2002 | 12.8% | 752,049.97 | 14.8% |
| EPO | 2073 | 14.0% | 749,635.87 | 15.9% |
| HMO | 2030 | 13.5% | 603,851.19 | 13.3% |
| HDHP | 2015 | 13.2% | 579,931.97 | 10.4% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 511 | 47.0% | 1,346,784.31 |
| clinical review | 253 | 23.2% | 615,735.85 |
| network / coverage | 249 | 22.9% | 571,363.37 |
| billing error | 75 | 6.9% | 151,585.47 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 6244 | 6244 | 84.9% | 77.5% |
| adjusted | 788 | 788 | 84.6% | 78.0% |
| denied | 1088 | 1014 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 262 | $697,222 | 26.0% | $2,661 |
| timely filing exceeded | 249 | $649,563 | 24.2% | $2,609 |
| not medically necessary | 253 | $615,736 | 22.9% | $2,434 |
| out-of-network provider | 249 | $571,363 | 21.3% | $2,295 |
| duplicate claim | 75 | $151,585 | 5.6% | $2,021 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 194 (204 later claims)
- Later claims denied as duplicate: 75
- Later claims still paid: 117 ($219,496 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 152 | 7.8% | $200,546 | 1.8% |
| 2 claims | 289 | 14.7% | $597,227 | 5.3% |
| 3 claims | 371 | 18.9% | $1,445,038 | 12.8% |
| 4+ claims | 1150 | 58.6% | $9,041,936 | 80.1% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2386 | 29.4% | $92,827 | 0.8% | 13.2% |
| $100-$999 | 3774 | 46.5% | $684,025 | 6.1% | 13.4% |
| $1,000-$9,999 | 1306 | 16.1% | $1,308,379 | 11.6% | 13.8% |
| $10,000+ | 654 | 8.1% | $9,199,518 | 81.5% | 13.5% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 8,120 | 8,120 | yes |
| claims: plan mix | 8,120 | 8,120 | yes |
| claims: plan performance | 8,120 | 8,120 | yes |
| claims: age bands | 8,120 | 8,120 | yes |
| claims: cost per member | 8,120 | 8,120 | yes |
| paid $: monthly view | 11,284,748.28 | 11,284,748.28 | yes |
| paid $: age bands | 11,284,756.78 | 11,284,748.28 | yes |
| denied claims: reasons | 1,088 | 1,088 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 2983 |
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
| HDHP | 466 | 2015 | 4.32 | $7,162 |
| PPO | 495 | 2002 | 4.04 | $5,663 |
| HMO | 500 | 2030 | 4.06 | $5,173 |
| EPO | 501 | 2073 | 4.14 | $5,106 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-0093 | 5 | 4 | 80.0% |
| MBR-1168 | 5 | 4 | 80.0% |
| MBR-0203 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-0961 | 9 | 4 | 44.4% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 43239 | 723 | $1,497,125 | $1,155,248 | 77.2% |
| 27447 | 566 | $14,023,352 | $10,829,231 | 77.2% |
| 85025 | 702 | $37,321 | $28,872 | 77.4% |
| 99285 | 727 | $772,928 | $597,987 | 77.4% |
| 97110 | 667 | $80,277 | $62,199 | 77.5% |
| 99213 | 719 | $86,235 | $66,816 | 77.5% |

## Paid-amount concentration

Share of total paid (8120 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 82 | 17.7% |
| top 5% | 406 | 65.9% |
| top 10% | 812 | 85.5% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 262 | 70450 (13%), 85025 (12%), 97110 (11%) |
| not medically necessary | 253 | 43239 (15%), 99285 (13%), 93000 (12%) |
| out-of-network provider | 249 | 80053 (13%), 93000 (12%), 99285 (12%) |

## Data quality gates

12 of 12 checks passed on this run.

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
| data origin tags | 0 | pass |

## Top procedures by paid amount

| Code | Claims | Avg billed | Paid | Denial rate |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 654 | $24,794 | $9,199,518 | 13.5% |
| 43239 | 845 | $2,061 | $975,210 | 14.4% |
| 99285 | 843 | $1,056 | $506,398 | 13.8% |
| 70450 | 800 | $649 | $301,201 | 12.5% |
| 99214 | 817 | $168 | $78,753 | 13.0% |

## Member utilization

1521 of 1962 synthetic members have 3+ claims and account for 92.9% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0187 | 12 | $38,857 |
| MBR-0407 | 12 | $3,409 |
| MBR-1200 | 12 | $1,453 |
| MBR-0297 | 11 | $4,897 |
| MBR-0844 | 11 | $3,866 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 290 | not medically necessary | 74 |
| HDHP | 267 | missing prior authorization | 69 |
| HMO | 274 | timely filing exceeded | 67 |
| PPO | 257 | missing prior authorization | 66 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2073 | 14.0% | 12.6% to 15.6% | no |
| HMO | 2030 | 13.5% | 12.1% to 15.0% | no |
| HDHP | 2015 | 13.2% | 11.8% to 14.8% | no |
| PPO | 2002 | 12.8% | 11.4% to 14.4% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $223 | $1,275 | $1,307 | $1,606 | $1,453 | $1,597 |
| HDHP | $345 | $2,054 | $1,723 | $1,549 | $1,914 | $2,410 |
| HMO | $264 | $1,813 | $1,590 | $1,533 | $1,380 | $1,298 |
| PPO | $258 | $1,318 | $1,804 | $1,505 | $1,691 | $1,709 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1521). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 790 | 51.9% |
| 1 denial | 517 | 34.0% |
| 2+ denials | 214 | 14.1% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1397 | 164 | 11.7% | missing prior authorization |
| 18-29 | 1246 | 161 | 12.9% | not medically necessary |
| 30-44 | 1344 | 183 | 13.6% | not medically necessary |
| 45-59 | 1345 | 177 | 13.2% | out-of-network provider |
| 60-74 | 1411 | 189 | 13.4% | not medically necessary |
| 75+ | 1377 | 214 | 15.5% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +303.6% | +281.0% | +1.35 pp |
| 2026-10 | -0.7% | -7.1% | +1.18 pp |
| 2026-11 | -25.7% | -14.7% | -1.14 pp |

## Potential duplicate services

194 groups share a member, procedure and service date (review queue, not a quality failure).

| Member | Procedure | Date | Claims | Paid |
| --- | --- | --- | ---: | ---: |
| MBR-1973 | 27447 | 2026-10-13 | 3 | $55,302 |
| MBR-0743 | 27447 | 2026-08-29 | 2 | $54,807 |
| MBR-0076 | 27447 | 2026-10-19 | 2 | $35,616 |
| MBR-0200 | 27447 | 2026-11-02 | 2 | $35,600 |
| MBR-1150 | 27447 | 2026-08-30 | 2 | $33,395 |

## Cost by age band

![Average paid by age band](age_band_costs.png)

![Monthly billed vs paid](monthly_financials.png)

![Denial reasons](denial_reasons.png)

Synthetic data generated by `healthdata.claims.ClaimGenerator`. Codes, plan types and payment rules are illustrative examples, not authoritative coding or adjudication logic. Not medical, financial or insurance advice.
