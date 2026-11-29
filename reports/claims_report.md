# Healthcare Data - claims pipeline report

Generated 2026-11-29 21:02 UTC. All data is synthetic - no real member, patient or plan information.

**7700 claims** in store. Billed $18,737,139, paid $10,635,809, denied 1026 overall.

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
| 2026-09 | 2463 | $5,922,289 | $4,548,246 | $3,449,497 | 13.2% |
| 2026-10 | 2455 | $5,673,012 | $4,275,913 | $3,149,381 | 14.3% |
| 2026-11 | 1782 | $4,576,516 | $3,514,023 | $2,517,385 | 13.4% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.6% |
| 2026-01 | 31 | 0.4% |
| 2026-02 | 32 | 0.4% |
| 2026-03 | 45 | 0.6% |
| 2026-04 | 48 | 0.6% |
| 2026-05 | 43 | 0.6% |
| 2026-06 | 46 | 0.6% |
| 2026-07 | 47 | 0.6% |
| 2026-08 | 646 | 8.4% |
| 2026-09 (largest) | 2463 | 32.0% |
| 2026-10 | 2455 | 31.9% |
| 2026-11 | 1782 | 23.1% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1354 | $2,489 | $1,956,578 | 12.6% |
| R51 | Headache | 1382 | $2,486 | $1,830,496 | 13.2% |
| Z00.00 | General adult medical exam | 990 | $3,031 | $1,785,991 | 13.9% |
| J06.9 | Acute upper respiratory infection | 1342 | $2,308 | $1,716,808 | 13.9% |
| M54.5 | Low back pain | 1323 | $2,172 | $1,680,423 | 12.9% |
| E11.9 | Type 2 diabetes without complications | 1309 | $2,260 | $1,665,513 | 13.6% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 169 | 11.8% | $7,827 |
| R51 | 93000 | 164 | 8.5% | $9,794 |
| J06.9 | 93000 | 162 | 13.6% | $9,347 |
| M54.5 | 80053 | 155 | 11.6% | $6,904 |
| R51 | 43239 | 153 | 17.0% | $175,037 |
| M54.5 | 85025 | 149 | 13.4% | $4,654 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 5931 | 77.0% | $14,216,905 | $9,327,414 |
| adjusted | 743 | 9.7% | $2,049,577 | $1,308,395 |
| denied | 1026 | 13.3% | $2,470,657 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 325 | missing prior authorization | 26.2% |
| 2026-10 | 350 | missing prior authorization | 28.6% |
| 2026-11 | 239 | timely filing exceeded | 24.7% |

## Denial reasons

- missing prior authorization (246)
- timely filing exceeded (237)
- out-of-network provider (236)
- not medically necessary (235)
- duplicate claim (72)

## Plan mix

- EPO: 1969
- HDHP: 1926
- HMO: 1916
- PPO: 1889

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 1969 | 13.8% | 55.3% |
| HDHP | 1926 | 13.2% | 59.9% |
| HMO | 1916 | 13.5% | 56.8% |
| PPO | 1889 | 12.7% | 54.6% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1649 | 23.4% | 16.0% |
| HMO | 1657 | 23.0% | 15.3% |
| EPO | 1697 | 23.8% | 15.2% |
| HDHP | 1671 | 21.7% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,470,656.87 | 13.2% |
| Network discount | $3,723,277.25 | 19.9% |
| Member share | $1,907,395.93 | 10.2% |
| Plan paid | $10,635,808.91 | 56.8% |
| Total billed | $18,737,138.96 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 1926 | $148.75 | $2,829.95 | $32,689.04 |
| PPO | 1889 | $150.51 | $2,473.48 | $32,390.67 |
| HMO | 1916 | $147.85 | $2,499.89 | $31,959.82 |
| EPO | 1969 | $145.56 | $2,563.53 | $31,169.10 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 7700 claims: chi2 = 1.11, df = 3, p = 0.7747. Plan is a synthetic label drawn independently of denial status, so a small p-value would point to a generator or data problem, not real plan behavior. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 7700 claims: chi2 = 11.267, df = 5, p = 0.0463. Age band is a synthetic label and denial status is generated independently of it, so a small p-value would point to a generator or data problem. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Claims per member: dispersion

Across 1947 members with claims: mean 3.955, variance 3.746, variance-to-mean ratio 0.947. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B09-000001 | 80053 | 119.59 | 77.28 | 1.55x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 77.28 | 1.55x |
| CLM-61123-B06-000045 | 80053 | 119.45 | 77.28 | 1.55x |
| CLM-61123-B10-000003 | 80053 | 119.47 | 77.28 | 1.55x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 77.28 | 1.55x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 1889 | 12.7% | 709,918.24 | 15.3% |
| EPO | 1969 | 13.8% | 658,574.30 | 14.5% |
| HDHP | 1926 | 13.2% | 554,273.99 | 10.4% |
| HMO | 1916 | 13.5% | 547,890.34 | 12.9% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 483 | 47.1% | 1,243,784.90 |
| network / coverage | 236 | 23.0% | 521,757.68 |
| clinical review | 235 | 22.9% | 555,902.37 |
| billing error | 72 | 7.0% | 149,211.92 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 5931 | 5931 | 84.9% | 77.5% |
| adjusted | 743 | 743 | 84.5% | 77.9% |
| denied | 1026 | 955 | 0.0% | 77.1% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 246 | $633,695 | 25.7% | $2,576 |
| timely filing exceeded | 237 | $610,090 | 24.7% | $2,574 |
| not medically necessary | 235 | $555,902 | 22.5% | $2,366 |
| out-of-network provider | 236 | $521,758 | 21.1% | $2,211 |
| duplicate claim | 72 | $149,212 | 6.0% | $2,072 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 185 (195 later claims)
- Later claims denied as duplicate: 72
- Later claims still paid: 113 ($216,334 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 174 | 8.9% | $232,778 | 2.2% |
| 2 claims | 316 | 16.2% | $628,923 | 5.9% |
| 3 claims | 386 | 19.8% | $1,583,230 | 14.9% |
| 4+ claims | 1071 | 55.0% | $8,190,877 | 77.0% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2267 | 29.4% | $88,474 | 0.8% | 13.1% |
| $100-$999 | 3572 | 46.4% | $647,723 | 6.1% | 13.3% |
| $1,000-$9,999 | 1246 | 16.2% | $1,241,930 | 11.7% | 14.0% |
| $10,000+ | 615 | 8.0% | $8,657,681 | 81.4% | 13.2% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 7,700 | 7,700 | yes |
| claims: plan mix | 7,700 | 7,700 | yes |
| claims: plan performance | 7,700 | 7,700 | yes |
| claims: age bands | 7,700 | 7,700 | yes |
| claims: cost per member | 7,700 | 7,700 | yes |
| paid $: monthly view | 10,635,808.91 | 10,635,808.91 | yes |
| paid $: age bands | 10,635,791.81 | 10,635,808.91 | yes |
| denied claims: reasons | 1,026 | 1,026 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 2563 |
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
| HDHP | 465 | 1926 | 4.14 | $6,837 |
| PPO | 489 | 1889 | 3.86 | $5,179 |
| EPO | 497 | 1969 | 3.96 | $5,064 |
| HMO | 496 | 1916 | 3.86 | $4,854 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 5 | 4 | 80.0% |
| MBR-0203 | 7 | 4 | 57.1% |
| MBR-0961 | 9 | 4 | 44.4% |
| MBR-1067 | 9 | 4 | 44.4% |
| MBR-1709 | 9 | 4 | 44.4% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 534 | $13,243,483 | $10,204,509 | 77.0% |
| 43239 | 687 | $1,419,357 | $1,095,503 | 77.2% |
| 85025 | 670 | $35,688 | $27,612 | 77.4% |
| 99285 | 690 | $733,311 | $567,397 | 77.4% |
| 99213 | 682 | $82,040 | $63,527 | 77.4% |
| 97110 | 631 | $75,913 | $58,792 | 77.5% |

## Paid-amount concentration

Share of total paid (7700 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 77 | 17.6% |
| top 5% | 385 | 66.1% |
| top 10% | 770 | 85.4% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 246 | 70450 (13%), 85025 (12%), 97110 (12%) |
| timely filing exceeded | 237 | 93000 (13%), 85025 (11%), 99213 (11%) |
| out-of-network provider | 236 | 80053 (13%), 93000 (13%), 99285 (12%) |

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
| 27447 | 615 | $24,789 | $8,657,681 | 13.2% |
| 43239 | 804 | $2,055 | $924,795 | 14.5% |
| 99285 | 800 | $1,057 | $480,134 | 13.8% |
| 70450 | 755 | $651 | $286,425 | 12.2% |
| 99214 | 772 | $168 | $73,967 | 13.1% |

## Member utilization

1457 of 1947 synthetic members have 3+ claims and account for 91.9% of paid dollars.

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
| EPO | 272 | not medically necessary | 67 |
| HDHP | 255 | missing prior authorization | 65 |
| HMO | 259 | timely filing exceeded | 62 |
| PPO | 240 | missing prior authorization | 61 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 1969 | 13.8% | 12.4% to 15.4% | no |
| HDHP | 1926 | 13.2% | 11.8% to 14.8% | no |
| HMO | 1916 | 13.5% | 12.1% to 15.1% | no |
| PPO | 1889 | 12.7% | 11.3% to 14.3% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $226 | $1,297 | $1,370 | $1,644 | $1,522 | $1,675 |
| HDHP | $336 | $1,923 | $1,693 | $1,550 | $1,944 | $2,516 |
| HMO | $267 | $1,735 | $1,641 | $1,461 | $1,324 | $1,336 |
| PPO | $252 | $1,346 | $1,641 | $1,320 | $1,609 | $1,759 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.3%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1457). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 781 | 53.6% |
| 1 denial | 476 | 32.7% |
| 2+ denials | 200 | 13.7% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1327 | 150 | 11.3% | missing prior authorization |
| 18-29 | 1183 | 152 | 12.8% | timely filing exceeded |
| 30-44 | 1279 | 176 | 13.8% | not medically necessary |
| 45-59 | 1281 | 168 | 13.1% | out-of-network provider |
| 60-74 | 1333 | 177 | 13.3% | not medically necessary |
| 75+ | 1297 | 203 | 15.7% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-05 | -10.4% | +48.8% | +3.30 pp |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +281.3% | +266.5% | +1.28 pp |
| 2026-10 | -0.3% | -8.7% | +1.06 pp |

## Potential duplicate services

185 groups share a member, procedure and service date (review queue, not a quality failure).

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
