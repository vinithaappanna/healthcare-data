# Healthcare Data - claims pipeline report

Generated 2026-11-30 02:03 UTC. All data is synthetic - no real member, patient or plan information.

**7760 claims** in store. Billed $18,929,192, paid $10,760,170, denied 1032 overall.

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
| 2026-09 | 2488 | $5,950,468 | $4,572,274 | $3,471,197 | 13.1% |
| 2026-10 | 2469 | $5,707,456 | $4,298,680 | $3,153,656 | 14.3% |
| 2026-11 | 1803 | $4,705,946 | $3,620,771 | $2,615,771 | 13.4% |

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
| 2026-05 | 43 | 0.5% |
| 2026-06 | 46 | 0.6% |
| 2026-07 | 47 | 0.6% |
| 2026-08 | 646 | 8.3% |
| 2026-09 (largest) | 2488 | 32.1% |
| 2026-10 | 2469 | 31.8% |
| 2026-11 | 1803 | 23.2% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1364 | $2,493 | $1,981,991 | 12.5% |
| R51 | Headache | 1393 | $2,485 | $1,850,831 | 13.1% |
| Z00.00 | General adult medical exam | 999 | $3,025 | $1,804,054 | 13.9% |
| J06.9 | Acute upper respiratory infection | 1351 | $2,317 | $1,739,466 | 13.8% |
| E11.9 | Type 2 diabetes without complications | 1321 | $2,299 | $1,701,500 | 13.8% |
| M54.5 | Low back pain | 1332 | $2,160 | $1,682,328 | 12.9% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 170 | 11.8% | $7,863 |
| R51 | 93000 | 166 | 8.4% | $9,933 |
| J06.9 | 93000 | 165 | 13.3% | $9,541 |
| R51 | 43239 | 157 | 16.6% | $180,810 |
| M54.5 | 80053 | 156 | 11.5% | $6,971 |
| M54.5 | 85025 | 149 | 13.4% | $4,654 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 5977 | 77.0% | $14,373,252 | $9,447,307 |
| adjusted | 751 | 9.7% | $2,056,586 | $1,312,863 |
| denied | 1032 | 13.3% | $2,499,355 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 327 | missing prior authorization | 26.3% |
| 2026-10 | 352 | missing prior authorization | 28.7% |
| 2026-11 | 241 | timely filing exceeded | 24.9% |

## Denial reasons

- missing prior authorization (248)
- timely filing exceeded (238)
- out-of-network provider (237)
- not medically necessary (237)
- duplicate claim (72)

## Plan mix

- EPO: 1979
- HDHP: 1944
- HMO: 1935
- PPO: 1902

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 1979 | 13.9% | 55.3% |
| HDHP | 1944 | 13.2% | 60.0% |
| HMO | 1935 | 13.5% | 56.7% |
| PPO | 1902 | 12.7% | 54.9% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1661 | 23.2% | 15.8% |
| EPO | 1705 | 23.8% | 15.2% |
| HMO | 1674 | 23.0% | 15.2% |
| HDHP | 1688 | 21.7% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,499,354.75 | 13.2% |
| Network discount | $3,751,769.70 | 19.8% |
| Member share | $1,917,897.25 | 10.1% |
| Plan paid | $10,760,170.23 | 56.8% |
| Total billed | $18,929,191.93 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| HDHP | 1944 | $149.48 | $2,831.46 | $32,680.52 |
| PPO | 1902 | $150.67 | $2,503.83 | $32,353.03 |
| HMO | 1935 | $147.54 | $2,511.71 | $31,918.75 |
| EPO | 1979 | $145.81 | $2,563.53 | $31,168.63 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 7760 claims: chi2 = 1.252, df = 3, p = 0.7406. Plan is a synthetic label drawn independently of denial status, so a small p-value would point to a generator or data problem, not real plan behavior. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 7760 claims: chi2 = 11.775, df = 5, p = 0.038. Age band is a synthetic label and denial status is generated independently of it, so a small p-value would point to a generator or data problem. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Claims per member: dispersion

Across 1949 members with claims: mean 3.982, variance 3.788, variance-to-mean ratio 0.951. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B09-000001 | 80053 | 119.59 | 77.34 | 1.55x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 77.34 | 1.55x |
| CLM-61125-B09-000034 | 80053 | 119.92 | 77.34 | 1.55x |
| CLM-00007-000110 | 80053 | 119.06 | 77.34 | 1.54x |
| CLM-61120-B08-000041 | 80053 | 119.15 | 77.34 | 1.54x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 1902 | 12.7% | 710,357.32 | 15.1% |
| EPO | 1979 | 13.9% | 659,289.54 | 14.5% |
| HMO | 1935 | 13.5% | 575,295.22 | 13.3% |
| HDHP | 1944 | 13.2% | 554,412.67 | 10.3% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 486 | 47.1% | 1,271,558.44 |
| clinical review | 237 | 23.0% | 556,690.88 |
| network / coverage | 237 | 23.0% | 521,893.51 |
| billing error | 72 | 7.0% | 149,211.92 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 5977 | 5977 | 84.9% | 77.5% |
| adjusted | 751 | 751 | 84.5% | 77.9% |
| denied | 1032 | 961 | 0.0% | 77.2% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 248 | $661,403 | 26.5% | $2,667 |
| timely filing exceeded | 238 | $610,155 | 24.4% | $2,564 |
| not medically necessary | 237 | $556,691 | 22.3% | $2,349 |
| out-of-network provider | 237 | $521,894 | 20.9% | $2,202 |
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
| 1 claim | 174 | 8.9% | $224,898 | 2.1% |
| 2 claims | 307 | 15.8% | $637,369 | 5.9% |
| 3 claims | 382 | 19.6% | $1,527,629 | 14.2% |
| 4+ claims | 1086 | 55.7% | $8,370,275 | 77.8% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2282 | 29.4% | $89,075 | 0.8% | 13.0% |
| $100-$999 | 3603 | 46.4% | $653,021 | 6.1% | 13.3% |
| $1,000-$9,999 | 1253 | 16.2% | $1,252,413 | 11.6% | 13.9% |
| $10,000+ | 622 | 8.0% | $8,765,660 | 81.5% | 13.2% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 7,760 | 7,760 | yes |
| claims: plan mix | 7,760 | 7,760 | yes |
| claims: plan performance | 7,760 | 7,760 | yes |
| claims: age bands | 7,760 | 7,760 | yes |
| claims: cost per member | 7,760 | 7,760 | yes |
| paid $: monthly view | 10,760,170.23 | 10,760,170.23 | yes |
| paid $: age bands | 10,760,163.75 | 10,760,170.23 | yes |
| denied claims: reasons | 1,032 | 1,032 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 2623 |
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
| HDHP | 465 | 1944 | 4.18 | $6,917 |
| PPO | 491 | 1902 | 3.87 | $5,244 |
| EPO | 497 | 1979 | 3.98 | $5,068 |
| HMO | 496 | 1935 | 3.90 | $4,939 |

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
| 27447 | 540 | $13,382,219 | $10,320,204 | 77.1% |
| 43239 | 694 | $1,435,051 | $1,107,623 | 77.2% |
| 85025 | 675 | $35,923 | $27,800 | 77.4% |
| 99285 | 694 | $736,322 | $569,925 | 77.4% |
| 99213 | 684 | $82,249 | $63,699 | 77.5% |
| 97110 | 639 | $76,861 | $59,534 | 77.5% |

## Paid-amount concentration

Share of total paid (7760 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 78 | 17.6% |
| top 5% | 388 | 66.0% |
| top 10% | 776 | 85.4% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 248 | 70450 (13%), 85025 (12%), 97110 (12%) |
| timely filing exceeded | 238 | 93000 (13%), 85025 (11%), 99213 (11%) |
| not medically necessary | 237 | 43239 (15%), 99285 (14%), 93000 (12%) |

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
| 27447 | 622 | $24,777 | $8,765,660 | 13.2% |
| 43239 | 811 | $2,057 | $935,278 | 14.4% |
| 99285 | 805 | $1,055 | $482,163 | 13.8% |
| 70450 | 761 | $650 | $287,972 | 12.2% |
| 99214 | 779 | $168 | $74,674 | 13.1% |

## Member utilization

1468 of 1949 synthetic members have 3+ claims and account for 92.0% of paid dollars.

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
| EPO | 274 | not medically necessary | 68 |
| HDHP | 256 | missing prior authorization | 65 |
| HMO | 261 | out-of-network provider | 62 |
| PPO | 241 | missing prior authorization | 62 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 1979 | 13.9% | 12.4% to 15.4% | no |
| HDHP | 1944 | 13.2% | 11.7% to 14.7% | no |
| HMO | 1935 | 13.5% | 12.0% to 15.1% | no |
| PPO | 1902 | 12.7% | 11.2% to 14.2% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $226 | $1,286 | $1,370 | $1,644 | $1,513 | $1,655 |
| HDHP | $341 | $1,966 | $1,681 | $1,531 | $1,961 | $2,509 |
| HMO | $265 | $1,778 | $1,636 | $1,523 | $1,311 | $1,321 |
| PPO | $257 | $1,343 | $1,636 | $1,353 | $1,673 | $1,753 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.3%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1468). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 783 | 53.3% |
| 1 denial | 483 | 32.9% |
| 2+ denials | 202 | 13.8% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1338 | 150 | 11.2% | missing prior authorization |
| 18-29 | 1195 | 154 | 12.9% | timely filing exceeded |
| 30-44 | 1284 | 176 | 13.7% | not medically necessary |
| 45-59 | 1289 | 168 | 13.0% | out-of-network provider |
| 60-74 | 1344 | 179 | 13.3% | not medically necessary |
| 75+ | 1310 | 205 | 15.7% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-05 | -10.4% | +48.8% | +3.30 pp |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +285.1% | +268.8% | +1.22 pp |
| 2026-10 | -0.8% | -9.2% | +1.12 pp |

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
