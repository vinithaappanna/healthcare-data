# Healthcare Data - claims pipeline report

Generated 2026-11-30 17:04 UTC. All data is synthetic - no real member, patient or plan information.

**7940 claims** in store. Billed $19,361,370, paid $10,983,543, denied 1060 overall.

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
| 2026-09 | 2540 | $5,995,653 | $4,610,709 | $3,500,993 | 13.3% |
| 2026-10 | 2535 | $5,934,471 | $4,478,722 | $3,249,909 | 14.3% |
| 2026-11 | 1865 | $4,865,924 | $3,738,807 | $2,713,095 | 13.4% |

## Service-date distribution

Share of stored claims per service month. Generator-shaped: new batches spread dates over 90 days and older single-date batches were redistributed, so months before the spread are thin backfill. A quality gate caps any month at 50%.

| Month | Claims | Share |
| --- | ---: | ---: |
| 2025-11 | 18 | 0.2% |
| 2025-12 | 44 | 0.5% |
| 2026-01 | 31 | 0.4% |
| 2026-02 | 32 | 0.4% |
| 2026-03 | 45 | 0.6% |
| 2026-04 | 48 | 0.6% |
| 2026-05 | 43 | 0.5% |
| 2026-06 | 46 | 0.6% |
| 2026-07 | 47 | 0.6% |
| 2026-08 | 646 | 8.1% |
| 2026-09 (largest) | 2540 | 32.0% |
| 2026-10 | 2535 | 31.9% |
| 2026-11 | 1865 | 23.5% |

## Top diagnoses by paid amount

Illustrative code list, not authoritative coding; synthetic data.

| Diagnosis | Description | Claims | Avg billed | Paid | Denial rate |
| --- | --- | ---: | ---: | ---: | ---: |
| I10 | Essential hypertension | 1397 | $2,548 | $2,033,566 | 12.6% |
| R51 | Headache | 1418 | $2,451 | $1,857,639 | 13.3% |
| Z00.00 | General adult medical exam | 1020 | $3,040 | $1,850,826 | 13.6% |
| J06.9 | Acute upper respiratory infection | 1386 | $2,320 | $1,793,104 | 14.0% |
| E11.9 | Type 2 diabetes without complications | 1353 | $2,279 | $1,733,257 | 13.6% |
| M54.5 | Low back pain | 1366 | $2,142 | $1,715,152 | 13.1% |

## Most common diagnosis/procedure pairs

Pairs come from independent synthetic draws: this shows the generator's mix, not clinical practice. Illustrative codes.

| Diagnosis | Procedure | Claims | Denial rate | Paid |
| --- | --- | ---: | ---: | ---: |
| R51 | 80053 | 171 | 11.7% | $7,920 |
| R51 | 93000 | 169 | 8.9% | $10,005 |
| J06.9 | 93000 | 168 | 13.1% | $9,723 |
| R51 | 43239 | 160 | 16.9% | $183,176 |
| M54.5 | 80053 | 158 | 11.4% | $7,091 |
| M54.5 | 85025 | 156 | 14.1% | $4,821 |

## Claim status breakdown

| Status | Claims | Share | Billed | Paid |
| --- | ---: | ---: | ---: | ---: |
| paid | 6103 | 76.9% | $14,669,417 | $9,630,529 |
| adjusted | 777 | 9.8% | $2,111,216 | $1,353,014 |
| denied | 1060 | 13.4% | $2,580,737 | $0 |

## Leading denial reason by month

Months with fewer than 10 denials are omitted. Most synthetic claims fall in the latest service month, so older months are sparse. Synthetic data.

| Month | Denials | Leading reason | Share of denials |
| --- | ---: | --- | ---: |
| 2026-08 | 77 | timely filing exceeded | 28.6% |
| 2026-09 | 337 | missing prior authorization | 26.4% |
| 2026-10 | 362 | missing prior authorization | 28.2% |
| 2026-11 | 249 | out-of-network provider | 24.9% |

## Denial reasons

- missing prior authorization (252)
- not medically necessary (246)
- timely filing exceeded (245)
- out-of-network provider (243)
- duplicate claim (74)

## Plan mix

- EPO: 2031
- HMO: 1982
- HDHP: 1978
- PPO: 1949

## Plan performance

| Plan | Claims | Denial rate | Paid / billed |
| --- | ---: | ---: | ---: |
| EPO | 2031 | 13.8% | 54.8% |
| HMO | 1982 | 13.5% | 56.8% |
| HDHP | 1978 | 13.1% | 60.1% |
| PPO | 1949 | 12.9% | 54.6% |

![Denial rate by plan type](plan_denial_rates.png)

## Cost sharing by plan (non-denied claims)

Network discount = 1 - allowed/billed. Member cost share = (allowed - paid)/allowed. Illustrative synthetic rules, not real benefit design.

| Plan | Claims | Network discount | Member cost share |
| --- | ---: | ---: | ---: |
| PPO | 1697 | 23.1% | 15.9% |
| EPO | 1750 | 23.9% | 15.3% |
| HMO | 1715 | 23.0% | 15.1% |
| HDHP | 1718 | 21.6% | 14.5% |

## Where billed dollars go

Denied claims count whole as denied billed. On non-denied claims, billed splits into network discount, member share and plan paid. Synthetic data; illustrative rules, not real benefit design.

| Component | Dollars | Share of billed |
| --- | ---: | ---: |
| Denied billed | $2,580,736.89 | 13.3% |
| Network discount | $3,831,655.63 | 19.8% |
| Member share | $1,965,434.87 | 10.2% |
| Plan paid | $10,983,542.70 | 56.7% |
| Total billed | $19,361,370.09 | 100.0% |

Unreconciled difference: $0.00.

![Where billed dollars go](dollar_waterfall.png)

## Billed amount percentiles by plan

Median, 90th and 99th percentile of billed amount (plans under 20 claims skipped). Synthetic, generator-shaped amounts, not real charge patterns.

| Plan | Claims | Median | P90 | P99 |
| --- | ---: | ---: | ---: | ---: |
| PPO | 1949 | $150.97 | $2,508.10 | $32,665.21 |
| HDHP | 1978 | $149.13 | $2,828.45 | $32,664.42 |
| HMO | 1982 | $147.90 | $2,528.96 | $31,817.14 |
| EPO | 2031 | $145.21 | $2,533.31 | $31,215.51 |

## Plan vs denial: independence test

Chi-square test of plan type against denied/not denied over 7940 claims: chi2 = 0.809, df = 3, p = 0.8473. Plan is a synthetic label drawn independently of denial status, so a small p-value would point to a generator or data problem, not real plan behavior. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Age band vs denial: independence test

Chi-square test of age band against denied/not denied over 7940 claims: chi2 = 10.457, df = 5, p = 0.0633. Age band is a synthetic label and denial status is generated independently of it, so a small p-value would point to a generator or data problem. A large p-value is the expected result and is not evidence of fairness or equal treatment.

## Claims per member: dispersion

Across 1957 members with claims: mean 4.057, variance 3.906, variance-to-mean ratio 0.963. A ratio near 1 matches random assignment; well above 1 would mean claims cluster on a few members. The generator assigns members at random, so about 1 is expected. No enrollment data, so zero-claim members are invisible and this is indicative only.

## Highest billed amounts relative to procedure median

Review-queue template: claims furthest above their procedure's median billed amount (procedures under 30 claims skipped). The generator draws amounts inside fixed per-procedure ranges, so no true outliers are expected here.

| Claim | Procedure | Billed ($) | Procedure median ($) | Ratio |
| --- | --- | ---: | ---: | ---: |
| CLM-61120-B09-000001 | 80053 | 119.59 | 77.21 | 1.55x |
| CLM-61120-B11-000031 | 80053 | 119.76 | 77.21 | 1.55x |
| CLM-61123-B06-000045 | 80053 | 119.45 | 77.21 | 1.55x |
| CLM-61123-B10-000003 | 80053 | 119.47 | 77.21 | 1.55x |
| CLM-61125-B07-000038 | 80053 | 119.33 | 77.21 | 1.55x |

## Denied dollars by plan

Denial rate counts claims; denied-dollar share is billed dollars on denied claims over all billed dollars. A dollar share below the claim rate means denials fall on cheaper claims. Plan is a synthetic label only.

| Plan | Claims | Denial rate | Denied billed ($) | Denied-dollar share |
| --- | ---: | ---: | ---: | ---: |
| PPO | 1949 | 12.9% | 749,021.24 | 15.5% |
| EPO | 2031 | 13.8% | 693,248.56 | 14.9% |
| HMO | 1982 | 13.5% | 581,260.65 | 13.1% |
| HDHP | 1978 | 13.1% | 557,206.44 | 10.2% |

## Denials by broad category

Denial reasons grouped with a simplified teaching taxonomy (not an industry standard, not coding advice). Illustrative synthetic data: reasons are drawn by the generator, so the mix says nothing about real payers.

| Category | Denied claims | Share | Billed ($) |
| --- | ---: | ---: | ---: |
| administrative process | 497 | 46.9% | 1,341,293.78 |
| clinical review | 246 | 23.2% | 562,926.43 |
| network / coverage | 243 | 22.9% | 525,053.81 |
| billing error | 74 | 7.0% | 151,462.87 |

![Denials by broad category](denial_categories.png)

## Payment ratios by claim status

Mean claim-level paid/allowed and allowed/billed among claims with a positive allowed amount. In this synthetic generator 'adjusted' is only a status label with no separate adjustment logic, so it is expected to match 'paid'. Denied claims pay zero; most still carry a nominal allowed amount from the generator (duplicate denials carry none), so their allowed/billed is not a payer decision.

| Status | Claims | Priced | Paid/allowed | Allowed/billed |
| --- | ---: | ---: | ---: | ---: |
| paid | 6103 | 6103 | 84.9% | 77.5% |
| adjusted | 777 | 777 | 84.6% | 77.9% |
| denied | 1060 | 987 | 0.0% | 77.3% |

## Denial-rate outliers (plan x month)

Cells whose denial rate is at least 2 standard errors from the overall rate (cells under 20 claims skipped). A statistical screen on synthetic data, not a finding. Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

No plan/month cells outside the screen.

## Denied dollars by reason

Billed amount on denied claims. A reason with few claims can still carry a large share when it lands on expensive procedures. Synthetic, illustrative.

| Reason | Claims | Billed | Share | Avg billed |
| --- | ---: | ---: | ---: | ---: |
| missing prior authorization | 252 | $694,333 | 26.9% | $2,755 |
| timely filing exceeded | 245 | $646,960 | 25.1% | $2,641 |
| not medically necessary | 246 | $562,926 | 21.8% | $2,288 |
| out-of-network provider | 243 | $525,054 | 20.3% | $2,161 |
| duplicate claim | 74 | $151,463 | 5.9% | $2,047 |

## Duplicate-claim leakage screen

In each same member/procedure/date group the first claim is the original. A review queue, not proof: repeat services can be legitimate. In this synthetic data older repeats are chance collisions of random fields (mostly paid), while newer batches add deliberate repeats, most denied as duplicate and some paid. Illustrative, not real payment-integrity rates.

- Groups with repeats: 191 (201 later claims)
- Later claims denied as duplicate: 74
- Later claims still paid: 115 ($217,201 to review)
- Claims denied as duplicate with no matching original: 0

## Members by number of claims

How many claims each synthetic member has, and where paid dollars sit. Members with no claims are not visible (no enrollment data). Illustrative.

| Claims per member | Members | % of members | Paid | % of paid |
| --- | ---: | ---: | ---: | ---: |
| 1 claim | 167 | 8.5% | $223,256 | 2.0% |
| 2 claims | 299 | 15.3% | $620,986 | 5.7% |
| 3 claims | 375 | 19.2% | $1,497,468 | 13.6% |
| 4+ claims | 1116 | 57.0% | $8,641,832 | 78.7% |

## Claims by billed-amount band

Share of claims versus share of paid dollars. Band edges are illustrative; synthetic data.

![Claims vs paid by billed band](size_bands.png)

| Billed band | Claims | % of claims | Paid | % of paid | Denial rate |
| --- | ---: | ---: | ---: | ---: | ---: |
| under $100 | 2338 | 29.4% | $91,093 | 0.8% | 13.1% |
| $100-$999 | 3689 | 46.5% | $669,343 | 6.1% | 13.3% |
| $1,000-$9,999 | 1277 | 16.1% | $1,274,111 | 11.6% | 13.9% |
| $10,000+ | 636 | 8.0% | $8,948,995 | 81.5% | 13.2% |

## Aggregate reconciliation

Every view accounts for the whole store.

| Check | View | Store | Match |
| --- | ---: | ---: | :---: |
| claims: monthly view | 7,940 | 7,940 | yes |
| claims: plan mix | 7,940 | 7,940 | yes |
| claims: plan performance | 7,940 | 7,940 | yes |
| claims: age bands | 7,940 | 7,940 | yes |
| claims: cost per member | 7,940 | 7,940 | yes |
| paid $: monthly view | 10,983,542.7 | 10,983,542.7 | yes |
| paid $: age bands | 10,983,544.85 | 10,983,542.7 | yes |
| denied claims: reasons | 1,060 | 1,060 | yes |

## Data provenance

`data_origin` marks how each stored claim came to be. Rows tagged `regenerated-*` are older synthetic history that was repaired in place (one plan and age band per member, no age-implausible procedure or diagnosis, and "duplicate claim" denials without an earlier matching claim given another reason; a `+2026-11-22` suffix marks the second repair); `generated` rows were produced under the current rules. Tagged counts are conservative, not an exact count of changed rows: the whole B05 batch is tagged even if a few of its rows already matched. Plan and age band are labels only, with no plan-specific benefits or clinical realism. A `+2026-11-23` suffix marks service dates redistributed over the trailing 90 days (only service_date moved; see docs/service-date-redistribution.md). All of it is synthetic.

| Origin | Claims |
| --- | ---: |
| generated | 2803 |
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
| HDHP | 466 | 1978 | 4.24 | $7,029 |
| PPO | 493 | 1949 | 3.95 | $5,356 |
| EPO | 500 | 2031 | 4.06 | $5,102 |
| HMO | 498 | 1982 | 3.98 | $5,053 |

## Members with repeated denials

Synthetic member ids with the most denied claims. Illustrative only: the data is random, so this shows the report shape, not a real pattern.

| Member | Claims | Denied | Denial rate |
| --- | ---: | ---: | ---: |
| MBR-1168 | 5 | 4 | 80.0% |
| MBR-0203 | 7 | 4 | 57.1% |
| MBR-0296 | 8 | 4 | 50.0% |
| MBR-0961 | 9 | 4 | 44.4% |
| MBR-1067 | 9 | 4 | 44.4% |

## Allowed-to-billed ratio by procedure

Lowest ratios first (non-denied claims, procedures with enough volume). A lower ratio means a bigger gap between billed charges and the allowed amount. Synthetic and illustrative, not real contract rates.

| Procedure | Claims | Billed | Allowed | Allowed / billed |
| --- | ---: | ---: | ---: | ---: |
| 27447 | 552 | $13,672,322 | $10,544,078 | 77.1% |
| 43239 | 705 | $1,455,899 | $1,123,364 | 77.2% |
| 85025 | 693 | $36,856 | $28,515 | 77.4% |
| 99285 | 711 | $755,348 | $584,958 | 77.4% |
| 99213 | 702 | $84,180 | $65,204 | 77.5% |
| 97110 | 653 | $78,635 | $60,936 | 77.5% |

## Paid-amount concentration

Share of total paid (7940 claims) held by the largest claims. Synthetic data, illustrative.

![Paid concentration curve](paid_concentration.png)

| Top claims | Count | Share of paid |
| --- | ---: | ---: |
| top 1% | 80 | 17.7% |
| top 5% | 397 | 66.0% |
| top 10% | 794 | 85.4% |

Gini coefficient of paid per claim: **0.873** (0 = every claim paid the same, 1 = one claim holds all of it; denied claims count as 0).

## Procedures behind the top denial reasons

| Denial reason | Denials | Top procedures (share of that reason) |
| --- | ---: | --- |
| missing prior authorization | 252 | 70450 (13%), 85025 (12%), 97110 (12%) |
| not medically necessary | 246 | 43239 (15%), 99285 (13%), 93000 (12%) |
| timely filing exceeded | 245 | 93000 (13%), 85025 (11%), 97110 (11%) |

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
| 27447 | 636 | $24,794 | $8,948,995 | 13.2% |
| 43239 | 825 | $2,056 | $948,299 | 14.5% |
| 99285 | 826 | $1,055 | $495,342 | 13.9% |
| 70450 | 782 | $649 | $295,378 | 12.3% |
| 99214 | 794 | $168 | $76,216 | 13.1% |

## Member utilization

1491 of 1957 synthetic members have 3+ claims and account for 92.3% of paid dollars.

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
| EPO | 281 | not medically necessary | 72 |
| HDHP | 260 | missing prior authorization | 66 |
| HMO | 267 | timely filing exceeded | 65 |
| PPO | 252 | missing prior authorization | 63 |

## Plan denial rates with 95% intervals

Wilson score intervals. The generator draws denials at the same rate for every plan, so overlap with the overall rate is expected; plan labels carry no benefit realism.

| Plan | Claims | Denial rate | 95% interval | Differs from overall |
| --- | ---: | ---: | --- | --- |
| EPO | 2031 | 13.8% | 12.4% to 15.4% | no |
| HMO | 1982 | 13.5% | 12.0% to 15.0% | no |
| HDHP | 1978 | 13.1% | 11.7% to 14.7% | no |
| PPO | 1949 | 12.9% | 11.5% to 14.5% | no |

## Average paid per claim: plan x age band

Denied claims count as 0; cells under 20 claims show '-'. Plan and age are synthetic labels with no benefit or clinical realism, so differences come from the generator (random draws, plus age-restricted procedures such as knee replacement, which lowers the 0-17 column).

| Plan | 0-17 | 18-29 | 30-44 | 45-59 | 60-74 | 75+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EPO | $223 | $1,293 | $1,338 | $1,636 | $1,474 | $1,624 |
| HDHP | $340 | $2,092 | $1,661 | $1,512 | $1,937 | $2,446 |
| HMO | $263 | $1,789 | $1,621 | $1,489 | $1,360 | $1,326 |
| PPO | $258 | $1,325 | $1,612 | $1,476 | $1,616 | $1,725 |

## Procedure denial-rate screen

10 procedure codes with 30+ claims tested against the overall denial rate (13.4%) using 95% Wilson intervals. With this many tests an occasional hit is expected by chance, and the generator uses one denial rate for every code: leads for review, not findings.

No procedure's interval excludes the overall rate.

## Member denial experience

Members with 3+ claims (1491). Denials are random draws in the generator, so this is a profile of the synthetic data, not member behavior.

| Denials | Members | Share |
| --- | ---: | ---: |
| no denials | 787 | 52.8% |
| 1 denial | 498 | 33.4% |
| 2+ denials | 206 | 13.8% |

## Denials by age band

Age band is a synthetic per-member label with no clinical or benefit realism; differences come from the generator's random draws.

| Age band | Claims | Denied | Denial rate | Top reason |
| --- | ---: | ---: | ---: | --- |
| 0-17 | 1365 | 157 | 11.5% | missing prior authorization |
| 18-29 | 1224 | 157 | 12.8% | timely filing exceeded |
| 30-44 | 1308 | 179 | 13.7% | not medically necessary |
| 45-59 | 1320 | 171 | 13.0% | out-of-network provider |
| 60-74 | 1382 | 187 | 13.5% | not medically necessary |
| 75+ | 1341 | 209 | 15.6% | missing prior authorization |

## Month-over-month trend (last 6 complete months)

Monthly counts here are shaped by the synthetic generator (daily batches spread service dates over the trailing 90 days; months before that are a sparse backfill), not evidence of utilization trends.

| Month | Claims | Paid | Denial rate |
| --- | ---: | ---: | ---: |
| 2026-05 | -10.4% | +48.8% | +3.30 pp |
| 2026-06 | +7.0% | +7.8% | +3.59 pp |
| 2026-07 | +2.2% | -41.4% | -6.71 pp |
| 2026-08 | +1274.5% | +1217.1% | +3.41 pp |
| 2026-09 | +293.2% | +272.0% | +1.35 pp |
| 2026-10 | -0.2% | -7.2% | +1.01 pp |

## Potential duplicate services

191 groups share a member, procedure and service date (review queue, not a quality failure).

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
