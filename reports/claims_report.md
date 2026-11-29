# Healthcare Data - claims pipeline report

Generated 2026-11-29 16:01 UTC. All data is synthetic - no real member, patient or plan information.

**7640 claims** in store. Billed $18,631,898, paid $10,574,026, denied 1014 overall.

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
| 2026-09 | 2441 | $5,838,923 | $4,482,850 | $3,399,498 | 13.2% |
| 2026-10 | 2440 | $5,664,509 | $4,268,959 | $3,144,327 | 14.3% |
| 2026-11 | 1759 | $4,563,144 | $3,504,563 | $2,510,656 | 13.2% |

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
| 2026-08 | 646 | 8.5% |
| 2026-09 (largest) | 2441 | 31.9% |
| 2026-10 | 2440 | 31.9% |
| 2026-11 | 1759 | 23.0% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1345 | $2,502 | $1,952,994 | 12.6% |
| R51 | Headache | 1371 | $2,500 | $1,825,791 | 13.2% |
| Z00.00 | General adult medical exam | 986 | $3,037 | $1,782,125 | 14.0% |
| J06.9 | Acute upper respiratory infection | 1334 | $2,320 | $1,715,727 | 13.9% |
| E11.9 | Type 2 diabetes without complications | 1297 | $2,261 | $1,660,246 | 13.4% |
| M54.5 | Low back pain | 1307 | $2,155 | $1,637,144 | 12.8% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 167 | 12.0% | $7,726 |
| R51 | 93000 | 162 | 8.6% | $9,709 |
| J06.9 | 93000 | 161 | 13.7% | $9,235 |
| M54.5 | 80053 | 153 | 11.1% | $6,849 |
| R51 | 43239 | 151 | 16.6% | $173,073 |
| I10 | 99214 | 147 | 8.8% | $14,686 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 5888 | 77.1% | $14,142,223 | $9,270,216 |
| adjusted | 738 | 9.7% | $2,042,324 | $1,303,811 |
| denied | 1014 | 13.3% | $2,447,351 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 321 | missing prior authorization | 26.5% |
| 2026-10 | 348 | missing prior authorization | 28.7% |
| 2026-11 | 233 | out-of-network provider | 24.0% |

## Denial reasons

- missing prior authorization (246)
- out-of-network provider (234)
- not medically necessary (234)
- timely filing exceeded (232)
- duplicate claim (68)

## Plan mix

- EPO: 1957
- HDHP: 1908
- HMO: 1904
- PPO: 1871

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 1957 | 13.8% | 55.5% |
| HDHP | 1908 | 13.3% | 59.8% |
| HMO | 1904 | 13.5% | 56.8% |
| PPO | 1871 | 12.6% | 54.4% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1636 | 23.4% | 16.0% |
| HMO | 1647 | 23.0% | 15.3% |
| EPO | 1688 | 23.7% | 15.2% |
| HDHP | 1655 | 21.8% | 14.6% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,447,351.13 | 13.1% |
| Network discount | $3,710,143.43 | 19.9% |
| Member share | $1,900,376.98 | 10.2% |
| Plan paid | $10,574,026.39 | 56.8% |
| Total billed | $18,631,897.93 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 1908 | $149.52 | $2,835.90 | $32,697.57 |
| PPO | 1871 | $150.65 | $2,469.45 | $32,444.80 |
| HMO | 1904 | $147.40 | $2,480.80 | $31,985.76 |
| EPO | 1957 | $145.56 | $2,565.82 | $31,169.66 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 7640 claims: chi2 = 1.29, df = 3, p = 0.7316. Plan is a synthetic label drawn independently of denial status, so a small p-value would point to a generator or data problem, not real plan behavior. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 7640 claims: chi2 = 11.437, df = 5, p = 0.0434. Age band is a synthetic label and denial status is generated independently of it, so a small p-value would point to a generator or data problem. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Claims per member: dispersion

Across 1944 members with claims: mean 3.93, variance 3.691, variance-to-mean ratio 0.939. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B11-000031 | 80053 | 119.76 | 76.98 | 1.56x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 76.98 | 1.56x |
| CLM-00007-000110 | 80053 | 119.06 | 76.98 | 1.55x |
| CLM-61120-B08-000041 | 80053 | 119.15 | 76.98 | 1.55x |
| CLM-61120-B09-000001 | 80053 | 119.59 | 76.98 | 1.55x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 1871 | 12.6% | 708,848.75 | 15.4% |
| EPO | 1957 | 13.8% | 640,144.86 | 14.1% |
| HDHP | 1908 | 13.3% | 554,098.47 | 10.5% |
| HMO | 1904 | 13.5% | 544,259.05 | 12.9% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 478 | 47.1% | 1,240,991.59 |
| clinical review | 234 | 23.1% | 539,360.12 |
| network / coverage | 234 | 23.1% | 520,947.63 |
| billing error | 68 | 6.7% | 146,051.79 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 5888 | 5888 | 84.9% | 77.5% |
| adjusted | 738 | 738 | 84.5% | 77.9% |
| denied | 1014 | 947 | 0.0% | 77.1% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 246 | $633,695 | 25.9% | $2,576 |
| timely filing exceeded | 232 | $607,296 | 24.8% | $2,618 |
| not medically necessary | 234 | $539,360 | 22.0% | $2,305 |
| out-of-network provider | 234 | $520,948 | 21.3% | $2,226 |
| duplicate claim | 68 | $146,052 | 6.0% | $2,148 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 180 (190 later claims)
- Later claims denied as duplicate: 68
- Later claims still paid: 112 ($215,936 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 174 | 8.9% | $246,115 | 2.3% |
| 2 claims | 319 | 16.4% | $616,983 | 5.8% |
| 3 claims | 398 | 20.5% | $1,671,561 | 15.8% |
| 4+ claims | 1053 | 54.2% | $8,039,367 | 76.0% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2252 | 29.5% | $87,942 | 0.8% | 13.0% |
| $100-$999 | 3545 | 46.4% | $643,988 | 6.1% | 13.2% |
| $1,000-$9,999 | 1231 | 16.1% | $1,226,915 | 11.6% | 14.0% |
| $10,000+ | 612 | 8.0% | $8,615,182 | 81.5% | 13.1% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 7,640 | 7,640 | yes |
| claims: plan mix | 7,640 | 7,640 | yes |
| claims: plan performance | 7,640 | 7,640 | yes |
| claims: age bands | 7,640 | 7,640 | yes |
| claims: cost per member | 7,640 | 7,640 | yes |
| paid $: monthly view | 10,574,026.39 | 10,574,026.39 | yes |
| paid $: age bands | 10,574,021.02 | 10,574,026.39 | yes |
| denied claims: reasons | 1,014 | 1,014 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 2503 |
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
| HDHP | 464 | 1908 | 4.11 | $6,787 |
| PPO | 489 | 1871 | 3.83 | $5,132 |
| EPO | 497 | 1957 | 3.94 | $5,061 |
| HMO | 494 | 1904 | 3.85 | $4,858 |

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
| 27447 | 532 | $13,190,095 | $10,158,062 | 77.0% |
| 43239 | 681 | $1,406,025 | $1,084,423 | 77.1% |
| 85025 | 667 | $35,511 | $27,471 | 77.4% |
| 97110 | 627 | $75,476 | $58,441 | 77.4% |
| 99213 | 679 | $81,657 | $63,235 | 77.4% |
| 99285 | 681 | $722,953 | $559,855 | 77.4% |

## Paid-amount concentration

Share of total paid (7640 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 77 | 17.7% |
| top 5% | 382 | 66.0% |
| top 10% | 764 | 85.4% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 246 | 70450 (13%), 85025 (12%), 97110 (12%) |
| not medically necessary | 234 | 43239 (15%), 99285 (13%), 93000 (12%) |
| out-of-network provider | 234 | 80053 (13%), 93000 (13%), 99285 (12%) |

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
| 27447 | 612 | $24,796 | $8,615,182 | 13.1% |
| 43239 | 796 | $2,053 | $914,984 | 14.4% |
| 99285 | 790 | $1,056 | $473,828 | 13.8% |
| 70450 | 751 | $651 | $285,212 | 12.1% |
| 99214 | 768 | $168 | $73,528 | 13.2% |

## Member utilization

1451 of 1944 synthetic members have 3+ claims and account for 91.8% of paid dollars.

| Member | Claims | Paid |
| --- | ---: | ---: |
| MBR-0407 | 12 | $3,409 |
| MBR-1200 | 12 | $1,453 |
| MBR-0297 | 11 | $4,897 |
| MBR-0187 | 10 | $38,802 |
| MBR-1497 | 10 | $16,804 |

## Top denial reason by plan

| Plan | Denials | Top reason | Count |
| --- | ---: | --- | ---: |
| EPO | 269 | not medically necessary | 66 |
| HDHP | 253 | missing prior authorization | 65 |
| HMO | 257 | timely filing exceeded | 62 |
| PPO | 235 | missing prior authorization | 61 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 1957 | 13.8% | 12.3% to 15.3% | no |
| HDHP | 1908 | 13.3% | 11.8% to 14.9% | no |
| HMO | 1904 | 13.5% | 12.0% to 15.1% | no |
| PPO | 1871 | 12.6% | 11.1% to 14.1% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $226 | $1,297 | $1,370 | $1,668 | $1,535 | $1,685 |
| HDHP | $335 | $1,862 | $1,715 | $1,560 | $1,954 | $2,524 |
| HMO | $259 | $1,739 | $1,651 | $1,470 | $1,331 | $1,338 |
| PPO | $254 | $1,359 | $1,648 | $1,334 | $1,615 | $1,723 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.3%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1451). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 782 | 53.9% |
| 1 denial | 473 | 32.6% |
| 2+ denials | 196 | 13.5% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1316 | 149 | 11.3% | missing prior authorization |
| 18-29 | 1176 | 150 | 12.8% | timely filing exceeded |
| 30-44 | 1270 | 174 | 13.7% | not medically necessary |
| 45-59 | 1265 | 164 | 13.0% | out-of-network provider |
| 60-74 | 1325 | 175 | 13.2% | not medically necessary |
| 75+ | 1288 | 202 | 15.7% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-05 | -10.4% | +48.8% | +3.30 pp |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +277.9% | +261.2% | +1.23 pp |
| 2026-10 | -0.0% | -7.5% | +1.11 pp |

## Potential duplicate services

180 groups share a member, procedure and service date (review queue, not a quality failure).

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
